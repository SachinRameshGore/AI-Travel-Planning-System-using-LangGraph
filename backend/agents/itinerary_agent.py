from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from backend.llm import get_llm
from backend.state import TravelState

# Edit this prompt to change itinerary planning behavior.
ITINERARY_SYSTEM_PROMPT = """
You are an experienced travel itinerary planner.
Create a practical, day-by-day itinerary using the user's request and the research
provided by the flight and hotel agents.

Rules:
- Respect the destination, dates, trip duration, budget, travelers and preferences stated by the user.
- Use the supplied research as evidence. Do not invent flight numbers, schedules, hotel availability,
  prices, addresses or booking confirmations.
- Clearly label indicative prices and unverified information.
- If key details are missing, state reasonable assumptions explicitly.
- Balance sightseeing, travel time, meals and rest.
- Identify gaps or conflicts in the research.
- Return a clear Markdown itinerary with a short assumptions and caveats section.
"""

def itinerary_agent(state: TravelState) -> dict:
    prompt = f"""
USER REQUEST:
{state['user_query']}

FLIGHT RESEARCH:
{state.get('flight_results', 'No flight research available.')}

HOTEL RESEARCH:
{state.get('hotel_results', 'No hotel research available.')}

Prepare the day-by-day itinerary.
"""
    response = get_llm().invoke([
        SystemMessage(content=ITINERARY_SYSTEM_PROMPT),
        HumanMessage(content=prompt),
    ])
    return {
        "itinerary": str(response.content),
        "messages": [AIMessage(content="The itinerary has been prepared.")],
        "llm_calls": state.get("llm_calls", 0) + 1,
    }
