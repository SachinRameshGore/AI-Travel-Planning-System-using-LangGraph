import os
from datetime import datetime
import streamlit as st
from langchain_core.messages import HumanMessage
from backend.main import get_travel_graph

AGENT_META = {
    "travel_extractor": ("🧾", "Travel Entity Extraction"),
    "flight_agent":    ("✈️", "Flight Agent"),
    "hotel_agent":     ("🏨", "Hotel Agent"),
    "itinerary_agent": ("🗓️", "Itinerary Agent"),
    "final_agent":     ("🧠", "Final Agent"),
}

def generate_travel_plan(user_query: str, thread_id: str) -> None:
    config = {"configurable": {"thread_id": thread_id}}
    collected = {"flight_results": "", "hotel_results": "",
                 "itinerary": "", "final_response": "", "llm_calls": 0}

    completed_agents = set()

    st.markdown("---")
    st.markdown("<div class='sec-head'><span>🤖 Agent Pipeline — Live</span></div>",
                unsafe_allow_html=True)

    with get_travel_graph() as app:
        for chunk in app.stream(
            {
                "messages": [HumanMessage(content=user_query)],
                "user_query": user_query,
                "travel_request": {},
                "flight_results": "",
                "hotel_results": "",
                "itinerary": "",
                "llm_calls": 0,
            },
            config=config,
            stream_mode="updates",
        ):
            for node_name, state_update in chunk.items():
                if not isinstance(state_update, dict):
                    continue
                if node_name != "travel_extractor" and node_name in AGENT_META:
                    completed_agents.add(node_name)
                icon, label = AGENT_META.get(node_name, ("🔧", node_name))

                with st.status(f"{icon}  {label}", state="complete", expanded=True):
                    if node_name == "travel_extractor":
                        st.json(state_update.get("travel_request", {}))

                    elif node_name == "flight_agent":
                        text = state_update.get("flight_results", "")
                        collected["flight_results"] = text
                        st.markdown(text or "_No flight data returned._")

                    elif node_name == "hotel_agent":
                        text = state_update.get("hotel_results", "")
                        collected["hotel_results"] = text
                        st.markdown(text or "_No hotel data returned._")

                    elif node_name == "itinerary_agent":
                        text = state_update.get("itinerary", "")
                        collected["itinerary"] = text
                        st.markdown(text or "_No itinerary generated._")

                    elif node_name == "final_agent":
                        msgs = state_update.get("messages", [])
                        text = msgs[-1].content if msgs else ""
                        collected["final_response"] = text
                        st.markdown(text or "_No final response._")

                    collected["llm_calls"] = state_update.get("llm_calls", collected["llm_calls"])

    # Metrics
    st.markdown(f"""
    <div class="metric-row">
        <div class="metric-box"><div class="metric-val">{len(completed_agents)}</div><div class="metric-lbl">Agents Run</div></div>
        <div class="metric-box"><div class="metric-val">{collected['llm_calls']}</div><div class="metric-lbl">LLM Calls</div></div>
        <div class="metric-box"><div class="metric-val">✅</div><div class="metric-lbl">Status</div></div>
    </div>
    """, unsafe_allow_html=True)

    # Final plan card
    if collected["final_response"]:
        st.markdown("<div class='sec-head'><span>🧠 Final Travel Plan</span></div>",
                    unsafe_allow_html=True)
        st.markdown(collected['final_response'])

    # Save
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"travel_plan_{timestamp}.md"
    save_dir = os.path.join(os.path.dirname(__file__), "travel_plans")
    os.makedirs(save_dir, exist_ok=True)

    file_content = f"""# Travel Plan
**Query:** {user_query}
**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**User ID:** {thread_id}

---

## ✈️ Flight Information
{collected['flight_results'] or 'N/A'}

---

## 🏨 Hotel Information
{collected['hotel_results'] or 'N/A'}

---

## 🗓️ Itinerary
{collected['itinerary'] or 'N/A'}

---

## 🧠 Final Travel Plan
{collected['final_response'] or 'N/A'}

---
*LLM Calls: {collected['llm_calls']}*
"""
    with open(os.path.join(save_dir, filename), "w", encoding="utf-8") as f:
        f.write(file_content)

    dl_col, info_col = st.columns([1, 3])
    with dl_col:
        st.download_button("⬇️ Download Plan", data=file_content,
                           file_name=filename, mime="text/markdown",
                           use_container_width=True)
    with info_col:
        st.markdown(f"<div class='save-bar'>📁 Auto-saved → <code>travel_plans/{filename}</code></div>",
                    unsafe_allow_html=True)