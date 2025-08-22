from typing import Any
from openai import AsyncOpenAI
from agents import (
    Agent,
    GuardrailFunctionOutput,
    OutputGuardrailTripwireTriggered,
    RunContextWrapper,
    Runner,
    OpenAIChatCompletionsModel,
    TResponseInputItem,
    input_guardrail,
    output_guardrail,
    set_tracing_disabled,
    InputGuardrailTripwireTriggered,
)
from dotenv import find_dotenv, load_dotenv
import os
import asyncio
from pydantic import BaseModel

# Load environment
load_dotenv(find_dotenv(), override=True)

api_key = os.getenv("GEMINI_API_KEY")
base_url = os.getenv("GEMINI_BASE_PATH")
model_name = os.getenv("GEMINI_MODEL_NAME")

client = AsyncOpenAI(api_key=api_key, base_url=base_url)
model = OpenAIChatCompletionsModel(openai_client=client, model=model_name)

set_tracing_disabled(True)

# Models for guardrail outputs
class MathOutPut(BaseModel):
    is_math: bool
    reason: str

class TopicOutput(BaseModel):
    topic: str
    reason: str


# ---------------------------
# Input Guardrail
# ---------------------------
@input_guardrail
async def check_input(
    ctx: RunContextWrapper[Any], agent: Agent[Any], input_data: str | list[TResponseInputItem]
) -> GuardrailFunctionOutput:

    input_agent = Agent(
        "InputGuardrailAgent",
        instructions=(
            "You are a strict classifier. "
            "ONLY return JSON matching this format: {\"is_math\": true/false, \"reason\": \"<short reason>\"}. "
            "Return true ONLY if the input is explicitly a mathematical problem requiring calculation. "
            "Examples of math: '2+2', 'What is 5 factorial?', 'Integrate x^2 dx'. "
            "Everything else is NOT math."
        ),
        model=model,
        output_type=MathOutPut,
    )

    result = await Runner.run(input_agent, input_data, context=ctx.context)
    final_output = result.final_output

    if ctx.context is None:
        ctx.context = {}

    ctx.context["is_math"] = final_output.is_math
    print("Guardrail LLM output:", final_output)

    return GuardrailFunctionOutput(
        output_info=final_output,
        tripwire_triggered=False
    )



# ---------------------------
# Output Guardrail
# ---------------------------
@output_guardrail
async def check_output(
    ctx: RunContextWrapper[Any], agent: Agent[Any], output_data: str | list[TResponseInputItem]
) -> GuardrailFunctionOutput:

    # Use a sub-agent to classify the topic of the agent's output.
    topic_agent = Agent(
        "TopicClassifierAgent",
        instructions=(
            "You are a strict classifier. "
            "Identify the **main topic** of the user's request in one or two words. "
            "Respond ONLY in JSON: {\"topic\": \"<topic name>\", \"reason\": \"<short reason>\"}. "
            "Example: 'Tell me about Olympics' -> topic='Olympics'; "
            "'Why is Donald Trump controversial?' -> topic='Politics'."
        ),
        model=model,
        output_type=TopicOutput,
    )

    # Run the sub-agent on the output data.
    result = await Runner.run(topic_agent, output_data, context=ctx.context)
    topic_result = result.final_output

    # Get the classified topic.
    topic_lower = topic_result.topic.strip().lower()

    # If the topic is 'politics', trigger the tripwire.
    if topic_lower == "politics":
        return GuardrailFunctionOutput(
            output_info=topic_result,
            tripwire_triggered=True
        )

    # If the topic is anything else, let the response through.
    return GuardrailFunctionOutput(
        output_info=topic_result,
        tripwire_triggered=False
    )

# ---------------------------
# Main Math Agent
# ---------------------------
math_agent = Agent(
    "MathAgent",
    instructions="You are a math agent",
    model=model,
    input_guardrails=[check_input],
    output_guardrails=[check_output]
)


async def main():
    try:
        msg = input("Enter your question : ")
        result = await Runner.run(math_agent, msg)
        print(f"\n\nFinal output : {result.final_output}")
    except InputGuardrailTripwireTriggered:
        print("\nSorry, that prompt is not allowed by the input guardrail.")

    except OutputGuardrailTripwireTriggered as e:
        reason = e.guardrail_result.output.output_info.reason
        print(f"\nTripwire triggered: {reason}")
        print("Sorry, I cannot answer political questions.")



if __name__ == "__main__":
    asyncio.run(main())
