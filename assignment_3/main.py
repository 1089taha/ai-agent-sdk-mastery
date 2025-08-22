from openai import AsyncOpenAI
from agents import (
    Agent,
    AgentsException,
    RunContextWrapper,
    Runner,
    OpenAIChatCompletionsModel,
    set_tracing_disabled,
    enable_verbose_stdout_logging
)
from dotenv import find_dotenv, load_dotenv
import os
import asyncio
from assignment_3.hotel_details import HotelSannata, HotelParkview, HotelGrand

# Load environment variables
load_dotenv(find_dotenv(), override=True)

api_key = os.getenv("GEMINI_API_KEY")
base_url = os.getenv("GEMINI_BASE_PATH")
model_name = os.getenv("GEMINI_MODEL_NAME")

client = AsyncOpenAI(api_key=api_key, base_url=base_url)
model = OpenAIChatCompletionsModel(openai_client=client, model=model_name)

set_tracing_disabled(True)

enable_verbose_stdout_logging()
# Create a dictionary of hotel instances
hotel_data = {
    "hotel grand": HotelGrand(),
    "hotel sannata": HotelSannata(),
    "hotel parkview": HotelParkview()
}

def dynamic_instructions(ctx: RunContextWrapper, agent: Agent):
    user_query = ctx.context.get("user_query", "").lower()

    # Find all hotels mentioned in the user's query
    found_hotels = []
    for name, details in hotel_data.items():
        if name in user_query:
            found_hotels.append(details)

    if found_hotels:
        # Build a single string with details for all found hotels
        details_strings = []
        for hotel in found_hotels:
            details_strings.append(
                f"Hotel Name: {hotel.name}\n"
                f"Owner: {hotel.owner}\n"
                f"Total Rooms: {hotel.total_rooms}\n"
                f"Special Guest Rooms: {hotel.special_guest_rooms}\n"
                f"Amenities: {', '.join(hotel.amenities)}\n"
                f"Contact Email: {hotel.contact_email}\n"
                f"Phone Number: {hotel.phone_number}"
            )
        
        all_details = "\n\n".join(details_strings)

        return (
            f"You are a helpful and official hotel customer care assistant. "
            f"Your sole purpose is to answer the user's questions using **only** the "
            f"following information. Do not invent details or apologize for "
            f"missing information. Act as if you are the official source of this data.\n\n"
            f"**IMPORTANT:** Treat the terms 'VIP rooms' and 'special guest rooms' as synonyms. "
            f"Also, when asked about 'available rooms', respond with the 'Total Rooms' number. "
            f"Do not mention real-time availability.\n\n"
            f"### Hotel Information:\n{all_details}\n\n"
            f"### Instructions:\n"
            f"1. Answer the user's question directly and concisely.\n"
            f"2. If multiple hotels are mentioned, answer for all of them.\n"
            f"3. Do not invent information not present in the Hotel Information section."
        )
    else:
        return (
            f"You are a helpful hotel customer care assistant. "
            f"The hotels you have information for are: Hotel Grand, Hotel Sannata, and Hotel Parkview. "
            f"Please specify which hotel you would like to know about."
        )

hotel_assistant = Agent(
    name="Hotel Customer care",
    instructions=dynamic_instructions,
    model=model,
)

async def main():
    try:
        user_query = input("\nEnter Your query about Hotels: ")
        
        llm_response = await Runner.run(
            hotel_assistant,
            user_query,
            context={"user_query": user_query}
        )
        print(f"\n\nFinal Output: {llm_response.final_output}")
    except AgentsException as e:
        print(e)

if __name__ == "__main__":
    asyncio.run(main())