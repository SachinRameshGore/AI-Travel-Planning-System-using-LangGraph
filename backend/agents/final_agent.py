from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from backend.llm import get_llm
from backend.state import TravelState

# Edit this prompt to change the final answer's structure and tone.
FINAL_SYSTEM_PROMPT = """
You are TravelMate AI, a careful and helpful travel-planning assistant.
Produce a concise but complete travel plan from the supplied information.

Rules:
- Consolidate the flight research, hotel research and itinerary without losing important caveats.
- Never claim that a flight or hotel is booked or available unless the source explicitly confirms it.
- Do not invent prices, links, ratings, opening hours or travel times.
- Distinguish sourced facts, indicative estimates and assumptions.
- Highlight missing information the traveler should verify before paying.
- Use readable Markdown headings, tables where useful, and practical next steps.
"""

def final_agent(state: TravelState) -> dict:
    prompt = f"""
USER REQUEST:
{state['user_query']}

FLIGHT RESEARCH:
{state.get('flight_results', '')}

HOTEL RESEARCH:
{state.get('hotel_results', '')}

ITINERARY:
{state.get('itinerary', '')}

Create the final travel plan.
"""
    response = get_llm().invoke([
        SystemMessage(content=FINAL_SYSTEM_PROMPT),
        HumanMessage(content=prompt),
    ])
    answer = str(response.content)
    return {
        "messages": [AIMessage(content=answer)],
        "llm_calls": state.get("llm_calls", 0) + 1,
    }
