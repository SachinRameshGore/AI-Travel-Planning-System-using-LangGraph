from langchain_core.messages import AIMessage
from backend.state import TravelState
from backend.tools.tavily_tool import tavily_search


def hotel_agent(state: TravelState) -> dict:
    request = state["travel_request"]
    destination = request.get("destination")
    if not destination:
        results = "Hotel search skipped: destination is missing."
    else:
        query = (
            f"Find accommodation and hotels in {destination} "
            f"for this travel request: {state['user_query']}"
        )
        try:
            results = tavily_search(query)
        except Exception as exc:
            results = f"Hotel research unavailable: {type(exc).__name__}."

    return {
        "hotel_results": results,
        "messages": [AIMessage(content="Hotel research finished.")],
    }
