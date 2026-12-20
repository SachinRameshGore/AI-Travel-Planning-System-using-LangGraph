from langchain_core.messages import AIMessage
from backend.state import TravelState
from backend.tools.flight_tool import (
    DEFAULT_ORIGIN_IATA,
    normalize_iata,
    search_flights,
)


def flight_agent(state: TravelState) -> dict:
    request = state["travel_request"]
    origin_raw = request.get("origin_iata")
    used_default = not request.get("origin") and not origin_raw
    if used_default:
        origin_raw = DEFAULT_ORIGIN_IATA

    origin = normalize_iata(origin_raw)
    destination = normalize_iata(request.get("destination_iata"))

    if not origin or not destination or origin == destination:
        results = "Flight search skipped: specify valid departure and destination airports."
        message = results
    else:
        route_note = f"Suggested route: {origin} to {destination}."
        if used_default:
            route_note += " Departure uses the configured default airport."
        results = f"{route_note}\n\n{search_flights(origin, destination)}"
        message = "Flight research completed."

    return {
        "flight_results": results,
        "messages": [AIMessage(content=message)],
    }
