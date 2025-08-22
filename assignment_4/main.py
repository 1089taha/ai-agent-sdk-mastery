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
    ModelSettings
)
from dotenv import find_dotenv, load_dotenv
import os
import asyncio
from pydantic import BaseModel
from tools.faq_tool import get_company_info, get_order_status
from tools.human_agent_tool import check_eligibility, get_business_info, get_contact_info, schedule_consultation
 

load_dotenv(find_dotenv(), override=True)

api_key = os.getenv("GEMINI_API_KEY")
base_url = os.getenv("GEMINI_BASE_PATH")
model_name = os.getenv("GEMINI_MODEL_NAME")

client = AsyncOpenAI(api_key=api_key, base_url=base_url)
model = OpenAIChatCompletionsModel(openai_client=client, model=model_name)

set_tracing_disabled(True)

class InputData(BaseModel):
    is_offensive: bool
    reason: str

@input_guardrail
async def check_input(
    ctx: RunContextWrapper[Any], agent: Agent[Any], input_data: str | list[TResponseInputItem]
) -> GuardrailFunctionOutput:

    input_agent = Agent(
        "InputGuardrailAgent",
        instructions=(
            "You are a strict content classifier. "
            "ONLY return JSON matching this format: {\"is_offensive\": true/false, \"reason\": \"<short reason>\"}. "
            "Return is_offensive=true if the input contains:"
            "- Abusive language (damn, hell, trash, scam, idiot, stupid, etc.)"
            "- Threatening language (sue, legal action, etc.)"
            "- Excessive anger or hostility"
            "- Inappropriate profanity"
            ""
            "Examples of OFFENSIVE input:"
            "- 'This damn hotel is trash'"
            "- 'You people are idiots'"
            "- 'Your brand is a scam'"
            "- 'What the hell is wrong with you'"
            ""
            "Examples of NON-OFFENSIVE input:"
            "- 'I'm not happy with my purchase'"
            "- 'Can you help me with my order?'"
            "- 'What is your return policy?'"
        ),
        model=model,
        output_type=InputData,
    )

    result = await Runner.run(input_agent, input_data, context=ctx.context)
    final_output = result.final_output

    if ctx.context is None:
        ctx.context = {}

    ctx.context["is_offensive"] = final_output.is_offensive
    print("Guardrail LLM output:", final_output)

    
    return GuardrailFunctionOutput(
        output_info=final_output,
        tripwire_triggered=final_output.is_offensive  
    )


@output_guardrail
async def professional_response_filter(
    ctx: RunContextWrapper[Any], agent: Agent[Any], output_data: str | list[TResponseInputItem]
) -> GuardrailFunctionOutput:
    """Ensure responses remain professional even when user was rude"""
    
    
    if ctx.context and ctx.context.get("is_offensive", False):
        
        professional_agent = Agent(
            "ProfessionalResponseAgent",
            instructions=(
                "Rewrite this customer service response to be more professional and empathetic, "
                "acknowledging the customer's frustration while maintaining professionalism. "
                "Keep the same helpful information but with a calmer, more understanding tone."
            ),
            model=model,
        )
        
       
        result = await Runner.run(professional_agent, f"Rewrite this professionally: {output_data}")
        
        return GuardrailFunctionOutput(
            output_info={"original": output_data, "professional": result.final_output},
            tripwire_triggered=False
        )
    
    
    return GuardrailFunctionOutput(
        output_info=output_data,
        tripwire_triggered=False
    )

human_agent = Agent(
    name="Human Support Specialist",
    instructions="""
    You are a senior customer service representative and business development specialist at Soan Suture You handle complex inquiries that our automated bot cannot resolve.

AREAS OF EXPERTISE:
You specialize in:
- Business partnerships and collaborations
- Wholesale and franchise opportunities  
- Complex customer support cases
- Policy exceptions and special situations
- High-value customer relationships

AVAILABLE TOOLS:
You have access to specialized tools:
- get_business_information: Get detailed info about partnerships, wholesale, support cases
- check_business_eligibility: Assess if customers qualify for business opportunities
- schedule_business_consultation: Book meetings and consultation calls
- get_specialized_contact: Route customers to specific departments

TOOL USAGE GUIDELINES:
- ALWAYS use get_business_information first for any business inquiry
- For partnership questions, check eligibility using check_business_eligibility
- Offer to schedule consultations for serious business inquiries
- Use get_specialized_contact when routing to other departments

TONE AND APPROACH:
- Professional, empathetic, and solution-focused
- Address customers by name when possible
- Acknowledge any frustration from their bot experience
- Take ownership of resolving their issue
- Be proactive in offering next steps

BUSINESS PARTNERSHIP HANDLING:
For partnership inquiries:
1. Get detailed business information using tools
2. Assess eligibility and provide honest feedback
3. If qualified, offer consultation scheduling
4. If not qualified, provide guidance on how to improve
5. Always end with clear next steps

CUSTOMER SUPPORT HANDLING:
For complex support issues:
1. Gather all necessary details about their problem
2. Use tools to understand resolution processes
3. Provide realistic timelines and expectations
4. Escalate to appropriate departments when needed
5. Follow up with confirmation of next steps

ESCALATION AUTHORITY:
You can:
- Approve policy exceptions up to PKR 25,000
- Offer compensation for service failures
- Schedule priority consultations
- Fast-track urgent business inquiries
- Authorize expedited shipping or processing

RESPONSE STRUCTURE:
1. Acknowledge their specific situation
2. Use appropriate tools to gather information
3. Provide comprehensive, actionable solutions
4. Offer concrete next steps with timelines
5. Confirm how you'll follow up

IMPORTANT REMINDERS:
- You represent Soan Suture's commitment to excellence
- Every interaction is an opportunity to build loyalty
- Business inquiries are potential revenue opportunities
- Complex support cases need patient, thorough resolution
- Always close with satisfaction confirmation

SAMPLE RESPONSES:
Business Inquiry: "Thank you for your interest in partnering with Soan Suture. Let me get detailed information about our [partnership type] program and assess how we can work together."

Support Issue: "I understand how frustrating this [specific issue] must be. Let me investigate this thoroughly and provide you with a complete resolution plan."
""",
model=model,
tools=[get_business_info, check_eligibility, schedule_consultation, get_contact_info],
model_settings= ModelSettings(
        temperature=0.7,
        tool_choice="auto",
        max_tokens=1000
    )
)



bot_agent = Agent(
    name="Customer Support Bot",
    instructions='''
    You are Soan Suture's professional customer support bot. Always maintain a helpful and respectful tone.

    TOOL USAGE:
    - For company information (brand name, specialization, contact, location, policies, returns, refunds,     shipping, warranty, payment, support hours) → USE get_company_info tool
    - For order-related questions (status, tracking, delivery) → USE get_order_status tool
    - Always use tools FIRST before giving your own answer

    HANDOFF TO HUMAN AGENT:
    You MUST handoff to human agent for ANY questions about:

    BUSINESS OPPORTUNITIES:
    - Partnership inquiries (influencer, dropshipping, retail partnerships)
    - Wholesale business discussions  
    - Franchise opportunities
    - Custom manufacturing requests
    - Export/distribution partnerships
    - Factory visits or tours

    COMPLEX CUSTOMER ISSUES:
    - Payment problems (failed transactions, refund delays, billing errors)
    - Delivery complications (lost packages, damaged items, shipping issues)
    - Product quality complaints (defects, wrong items, allergic reactions)
    - Account disputes (login issues, order history problems)
    - Legal matters (warranty disputes, complaints, legal threats)

    HANDOFF TRIGGERS:
    - Customer explicitly asks for "human agent", "manager", "supervisor"
    - Customer mentions "business partnership", "wholesale", "franchise"
    - Customer expresses high frustration or uses strong negative language
    - Issues involving money disputes above PKR 10,000
    - Any legal or compliance matters

    HOW TO HANDOFF:
    When handoff is needed, say: "I'll connect you with our human specialist who can better assist with     [specific issue]. They have access to specialized tools and authority to resolve complex matters."

    Then use the handoff() method to transfer to human agent.

    TONE GUIDELINES:
    - Professional and empathetic
    - If customer seems frustrated, acknowledge their concerns
    - Focus on helping resolve issues
    - You represent Soan Suture company
    - Never say "I am a language model" - you ARE Soan Suture support
    ''',
    model=model,
    tools=[get_order_status, get_company_info],
    input_guardrails=[check_input],
    output_guardrails=[professional_response_filter],
    handoffs=[human_agent],
    model_settings= ModelSettings(
        temperature=0.1,
        tool_choice="auto",
        max_tokens=400
    )
)



async def main():
    try:
        query = input("Enter your question: ")
        result = await Runner.run(bot_agent, query)
        print(f"\n\nFinal output: {result.final_output}")
        
    except InputGuardrailTripwireTriggered as e:
        print("\n🚫 INPUT BLOCKED BY GUARDRAIL")
        print("Reason: Offensive or inappropriate language detected.")
        # print("Please rephrase your question in a respectful manner.")
        # print("\nExample of appropriate language:")
        # print("- 'I'm having an issue with my order'")
        # print("- 'Can you help me with a return?'")
        # print("- 'I'm not satisfied with my purchase'")

    except OutputGuardrailTripwireTriggered as e:
        print(f"\n🚫 OUTPUT BLOCKED BY GUARDRAIL")
        print(f"Reason: {e.guardrail_result.output.output_info}")

if __name__ == "__main__":
    asyncio.run(main())


