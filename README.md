# ✈️ AI Travel Planner using LangGraph

An AI-powered multi-agent travel planning application built using **Python, LangGraph, and Large Language Models (LLMs)**.

This is my first hands-on Agentic AI project, where I explored how multiple AI agents can collaborate to automate travel planning tasks.

The application extracts structured travel information from the user's request, uses specialized agents to search for flights and hotels in parallel, generates travel itineraries, and combines the results into a personalized travel plan.

## 🚀 Features

- 📋 **Travel Entity Extraction** – Uses an LLM and Pydantic to extract travel details such as destination, airport codes, duration, budget, dates, and number of travelers.
- ✈️ **Flight Search Agent** – Validates airport codes and searches for live flight information using AviationStack.
- 🏨 **Hotel Search Agent** – Uses Tavily to find relevant hotel options based on the extracted destination and travel requirements.
- ⚡ **Parallel Agent Execution** – Flight and Hotel Search Agents execute in parallel before generating the itinerary.
- 🗓️ **Itinerary Planning Agent** – Generates personalized travel itineraries.
- 🤖 **Final Response Agent** – Combines information from different agents into a complete travel plan.
- 🧠 **State Persistence** – Uses PostgreSQL to store LangGraph checkpoints and conversation state using a thread ID.
- 🌐 **External API Integration** – Integrates external services for travel-related information.
- 💻 **Web Interface** – Provides an interactive Streamlit interface with live agent results and LLM call metrics.
- 📥 **Travel Plan Download** – Saves generated travel plans as Markdown files and allows users to download them.

## 🏗️ Architecture & Workflow

The application follows a modular multi-agent workflow orchestrated using LangGraph, combining sequential and parallel execution. A dedicated travel extraction node prepares structured information that is shared by the Flight and Hotel Search Agents.

### Agent Workflow

1. User enters travel requirements through the Streamlit interface.
2. Travel Entity Extraction uses an LLM and Pydantic to extract structured travel information and update the shared LangGraph state.
3. Flight Search Agent and Hotel Search Agent execute in parallel using the extracted information.
4. Itinerary Planning Agent waits for both agents to complete and creates a day-wise travel itinerary.
5. Final Response Agent combines the collected information into a complete travel plan.
6. PostgreSQL stores graph state and checkpoints during execution.
7. The application displays the final travel plan and saves it as a downloadable Markdown file.

```mermaid
flowchart TD
    A[User Request] --> B[Travel Entity Extraction]
    B --> C[Flight Search Agent]
    B --> D[Hotel Search Agent]
    C --> E[Itinerary Planning Agent]
    D --> E
    E --> F[Final Response Agent]
    F --> G[Final Travel Plan]
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| LangGraph | Multi-agent workflow orchestration |
| LangChain | LLM integration |
| Groq | LLM inference |
| GPT-OSS 120B | Default language model |
| Pydantic | Structured output and data validation |
| PostgreSQL | Graph checkpoint and conversation state persistence |
| Psycopg | PostgreSQL connection pooling |
| Streamlit & CSS | User interface |
| Tavily API | Web search integration |
| AviationStack API | Live flight information |
| airportsdata | IATA airport-code validation |

## 📁 Project Structure

```text
AI-Travel-Planning-System-using-LangGraph/
│
├── backend/
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── flight_agent.py
│   │   ├── hotel_agent.py
│   │   ├── itinerary_agent.py
│   │   └── final_agent.py
│   │
│   ├── database/
│   │   ├── __init__.py
│   │   └── checkpointer.py
│   │
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── flight_tool.py
│   │   └── tavily_tool.py
│   │
│   ├── __init__.py
│   ├── config.py
│   ├── graph.py
│   ├── llm.py
│   ├── main.py
│   ├── state.py
│   └── travel_extractor.py
│
├── frontend/
│   ├── frontend.py
│   ├── travel_service.py
│   ├── styles.css
│   └── travel_plans/    # Generated at runtime
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Prerequisites

Before running the application, make sure you have:

- Python 3.13 (recommended; used in this project)
- PostgreSQL (optional for local development)
- Groq API Key
- Tavily API Key
- AviationStack API Key

## 🔧 Installation & Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/SachinRameshGore/AI-Travel-Planning-System-using-LangGraph.git
```

Navigate to the project directory:

```bash
cd AI-Travel-Planning-System-using-LangGraph
```

### Step 2: Create a virtual environment

```bash
python -m venv langgraphenv
```

Activate the environment.

**Windows:**

```bash
.\langgraphenv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

The requirements file includes the LLM, PostgreSQL checkpoint, structured output, API, and Streamlit dependencies.

### Step 4: Configure PostgreSQL

Install PostgreSQL and create a database:

```sql
CREATE DATABASE langgraph_memory_demo;
```

Update the database connection string according to your PostgreSQL configuration. LangGraph creates the required checkpoint tables automatically using `PostgresSaver.setup()`.

For local development without PostgreSQL, leave `DATABASE_URL` empty and set `ENVIRONMENT=development` to use in-memory checkpointing. This fallback does not retain state across separate graph runs.

### Step 5: Configure environment variables

Create a `.env` file in the project root directory.

Add the following configuration:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b

TAVILY_API_KEY=your_tavily_api_key

AVIATIONSTACK_API_KEY=your_aviationstack_api_key

DATABASE_URL=postgresql://postgres:your_password@localhost:5433/langgraph_memory_demo

DEFAULT_ORIGIN_IATA=PNQ
ENVIRONMENT=development
```

Adjust the database port (for example, 5432 or 5433) to match your local PostgreSQL configuration. The default departure airport is Pune (PNQ) when no origin is specified.

**Important:** Never commit your `.env` file or expose API keys in your GitHub repository.

### Step 6: Get API Keys

- Groq: https://console.groq.com/
- Tavily: https://tavily.com/
- AviationStack: https://aviationstack.com/

### Step 7: Run the application

To launch the Streamlit application, run the following command from the project root:

```bash
python -m streamlit run frontend/frontend.py
```

Open the application at http://localhost:8501.

Enter a new User ID in the sidebar when starting a new conversation or testing after a graph architecture change.

## 💡 Example User Prompt

```text
Plan a 7-day trip to Japan including flights,
hotels and sightseeing within a budget of ₹2,00,000.
```

The application extracts the travel requirements, executes flight and hotel research in parallel, and generates a personalized travel plan.

**Note:** AviationStack provides live flight/status information, not future ticket prices or confirmed booking availability. Hotel information comes from web search and should be verified before booking.

## 📚 What I Learned

Through this project, I gained hands-on experience with:

- Understanding Agentic AI concepts.
- Building multi-agent workflows using LangGraph.
- Understanding how agents communicate and collaborate using shared state.
- Extracting structured information using LLMs and Pydantic.
- Implementing parallel execution using the fan-out/fan-in pattern.
- Integrating LLMs with external APIs.
- Persisting graph state and checkpoints using PostgreSQL.
- Organizing the application into separate agents, tools, database, and frontend modules.
- Building AI-powered applications using Python and Streamlit.

## 🔮 Future Enhancements

- Implement stronger AI security guardrails.
- Add LLM evaluation and response quality checks.
- Improve error handling and API reliability.
- Add human-in-the-loop approval.
- Enhance travel recommendations and personalization.
- Implement context-aware follow-up conversations using persisted message history.
- Integrate date-specific flight pricing and hotel availability.
- Explore deployment using cloud infrastructure.


## 👨‍💻 Author
Built as part of my journey into **Generative AI and Agentic AI development**.
Always learning, building, and exploring new technologies! 🚀
