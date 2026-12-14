# ✈️ AI Travel Planner using LangGraph

An AI-powered multi-agent travel planning application built using **Python, LangGraph, and Large Language Models (LLMs)**.

This is my first hands-on Agentic AI project, where I explored how multiple AI agents can collaborate to automate travel planning tasks.

The application uses specialized agents to search for flights, find hotels, generate travel itineraries, and combine the results into a personalized travel plan.

## 🚀 Features

- ✈️ **Flight Search Agent** – Searches for flight information using external APIs.
- 🏨 **Hotel Search Agent** – Helps find hotel options based on travel requirements.
- 🗓️ **Itinerary Planning Agent** – Generates personalized travel itineraries.
- 🤖 **Final Response Agent** – Combines information from different agents into a complete travel plan.
- 🧠 **Conversation Memory** – Uses PostgreSQL to maintain conversation state.
- 🌐 **External API Integration** – Integrates external services for travel-related information.
- 💻 **Web Interface** – Provides an interactive interface using Streamlit.

## 🏗️ Architecture & Workflow

The application follows a multi-agent architecture orchestrated using LangGraph.

### Agent Workflow

1. User enters travel requirements.
2. Flight Search Agent searches for flight information.
3. Hotel Search Agent finds relevant hotel options.
4. Itinerary Planning Agent creates a travel itinerary.
5. Final Response Agent combines the collected information.
6. PostgreSQL stores conversation state and memory.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| LangGraph | Multi-agent workflow orchestration |
| LangChain | LLM integration |
| Groq | LLM inference |
| openai/gpt-oss-120b | Language model |
| PostgreSQL | Conversation memory |
| Streamlit | User interface |
| Tavily API | Web search integration |
| AviationStack API | Flight information |

## 📁 Project Structure

```text
AI-Travel-Planner/
│
├── tools/
│   ├── tavily_tool.py
│   └── flight_tool.py
│
├── main.py
├── frontend.py
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Prerequisites

Before running the application, make sure you have:

- Python 3.10+
- PostgreSQL
- Groq API Key
- Tavily API Key
- AviationStack API Key

## 🔧 Installation & Setup

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd AI-Travel-Planner
```

### Step 2: Create a virtual environment

```bash
python -m venv langgraph_env
```

Activate the environment.

**Windows:**

```bash
langgraph_env\Scripts\activate
```

### Step 3: Install dependencies

```bash
pip install langgraph langchain langchain-openai langchain-groq langchain-community langchain-tavily "psycopg[binary]" psycopg_pool python-dotenv tavily-python requests streamlit
```

Install PostgreSQL checkpoint dependencies:

```bash
pip install -U "psycopg[binary,pool]" langgraph-checkpoint-postgres
```

### Step 4: Configure PostgreSQL

Install PostgreSQL and create a database:

```sql
CREATE DATABASE langgraph_memory_demo;
```

Update the database connection string according to your PostgreSQL configuration.

### Step 5: Configure environment variables

Create a `.env` file in the project root directory.

Add the following configuration:

```env
GROQ_API_KEY=your_groq_api_key

TAVILY_API_KEY=your_tavily_api_key

AVIATIONSTACK_API_KEY=your_aviationstack_api_key

DATABASE_URL=postgresql://postgres:your_password@localhost:5433/langgraph_memory_demo
```

**Important:** Never commit your `.env` file or expose API keys in your GitHub repository.

### Step 6: Get API Keys

- Groq: https://console.groq.com/
- Tavily: https://tavily.com/
- AviationStack: https://aviationstack.com/

### Step 7: Run the application

To execute the multi-agent workflow:

```bash
python main.py
```

To launch the Streamlit application:

```bash
streamlit run frontend.py
```

## 💡 Example User Prompt

```text
Plan a 7-day trip to Japan including flights,
hotels and sightseeing within a budget of ₹2,00,000.
```

The agents collaborate to generate a travel plan based on the user's requirements.

## 📚 What I Learned

Through this project, I gained hands-on experience with:

- Understanding Agentic AI concepts.
- Building multi-agent workflows using LangGraph.
- Understanding how agents communicate and collaborate.
- Integrating LLMs with external APIs.
- Managing conversation state using PostgreSQL.
- Building AI-powered applications using Python and Streamlit.

## 🔮 Future Enhancements

- Implement stronger AI security guardrails.
- Add LLM evaluation and response quality checks.
- Improve error handling and API reliability.
- Add human-in-the-loop approval.
- Enhance travel recommendations and personalization.
- Explore deployment using cloud infrastructure.


## 👨‍💻 Author
Built as part of my journey into **Generative AI and Agentic AI development**.
Always learning, building, and exploring new technologies! 🚀
