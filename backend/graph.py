from langgraph.graph import END, START, StateGraph
from backend.state import TravelState
from backend.travel_extractor import travel_extractor
from backend.agents.flight_agent import flight_agent
from backend.agents.hotel_agent import hotel_agent
from backend.agents.itinerary_agent import itinerary_agent
from backend.agents.final_agent import final_agent

def build_graph(checkpointer):
    builder = StateGraph(TravelState)
    builder.add_node("travel_extractor", travel_extractor)
    builder.add_node("flight_agent", flight_agent)
    builder.add_node("hotel_agent", hotel_agent)
    builder.add_node("itinerary_agent", itinerary_agent)
    builder.add_node("final_agent", final_agent)

    builder.add_edge(START, "travel_extractor")
    builder.add_edge("travel_extractor", "flight_agent")
    builder.add_edge("travel_extractor", "hotel_agent")
    builder.add_edge(["flight_agent", "hotel_agent"], "itinerary_agent")
    builder.add_edge("itinerary_agent", "final_agent")
    builder.add_edge("final_agent", END)

    return builder.compile(checkpointer=checkpointer)
