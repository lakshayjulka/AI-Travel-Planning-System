# ✈️ AI Travel Planning System

An intelligent Multi-Agent AI Travel Planner built using LangGraph and Llama 3.3 70B. This system utilizes multiple specialized AI agents that collaborate to generate complete travel plans, including flights, hotels, and personalized itineraries.

## 🚀 Project Overview

The AI Travel Planning System is an Agentic AI application that combines multiple AI agents into a single workflow. Each agent is responsible for a specific travel-planning task and works together through LangGraph orchestration.

The system provides:

* Real-time flight information
* Hotel recommendations
* Personalized travel itineraries
* Conversational memory
* Comprehensive travel planning assistance

---

## 🏗️ Multi-Agent Architecture

### ✈️ Flight Agent

Responsible for:

* Searching available flights
* Fetching real-time flight data
* Comparing flight options
* Providing flight recommendations

### 🏨 Hotel Agent

Responsible for:

* Searching hotels
* Comparing hotel options
* Finding accommodations based on budget and preferences
* Providing hotel recommendations

### 🗓️ Itinerary Agent

Responsible for:

* Creating day-wise travel plans
* Suggesting tourist attractions
* Organizing activities
* Optimizing travel schedules

### 🤖 Final Response Agent

Responsible for:

* Collecting outputs from all agents
* Summarizing travel information
* Generating final travel plans
* Providing a user-friendly response

---

## 🔥 Key Features

✅ Multi-Agent AI Workflow using LangGraph

✅ Llama 3.3 70B Integration via Groq

✅ Real-Time Flight Search using AviationStack API

✅ Hotel Search using Tavily Search API

✅ Conversational Memory using PostgreSQL

✅ Intelligent Travel Recommendations

✅ Personalized Travel Itineraries

✅ Streamlit Interactive UI

✅ Scalable Agentic AI Architecture

---

## 🛠️ Tech Stack

| Technology        | Purpose                  |
| ----------------- | ------------------------ |
| LangGraph         | Multi-Agent Workflow     |
| LangChain         | Agent Development        |
| Groq              | High-Speed LLM Inference |
| Llama 3.3 70B     | Language Model           |
| PostgreSQL        | Memory Storage           |
| AviationStack API | Flight Data              |
| Tavily Search API | Hotel Search             |
| Streamlit         | Web Interface            |
| Python            | Backend Development      |

---

## 📂 Project Structure

```bash
AI-Travel-Planner/
│
├── agents/
│   ├── flight_agent.py
│   ├── hotel_agent.py
│   ├── itinerary_agent.py
│   └── final_response_agent.py
│
├── memory/
│   └── postgres_memory.py
│
├── tools/
│   ├── aviationstack_tool.py
│   └── tavily_tool.py
│
├── graph/
│   └── travel_graph.py
│
├── app.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/AI-Travel-Planner.git
cd AI-Travel-Planner
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key

TAVILY_API_KEY=your_tavily_api_key

AVIATIONSTACK_API_KEY=your_aviationstack_api_key

DATABASE_URL=postgresql://username:password@localhost/travel_db
```

---

## ▶️ Run Application

```bash
streamlit run app.py
```

Open browser:

```bash
http://localhost:8501
```

---

## 🔄 Workflow

1. User enters travel requirements.
2. Flight Agent searches available flights.
3. Hotel Agent searches hotels.
4. Itinerary Agent creates a day-wise plan.
5. Final Response Agent combines all results.
6. User receives a complete travel plan.

---

## 🧠 Memory System

The system stores:

* Previous travel preferences
* Destination history
* User conversations
* Travel recommendations

Using PostgreSQL, the application can provide personalized travel planning based on past interactions.

---

## 📈 Future Improvements

* Flight price prediction
* Hotel recommendation engine
* Weather integration
* Google Maps integration
* Expense estimation
* Travel budget optimizer
* Voice-enabled travel assistant
* Multi-language support

---

## 🎯 Learning Outcomes

Through this project, you will learn:

* Agentic AI Architecture
* Multi-Agent Systems
* LangGraph Workflow Design
* LLM Orchestration
* Memory Management with PostgreSQL
* API Integration
* Real-Time Data Processing
* Streamlit Deployment
* Production-Level AI Application Development

---

## 💼 Resume Description

Built an AI-powered Multi-Agent Travel Planning System using LangGraph, Llama 3.3 70B, and Groq. Developed specialized agents for flight search, hotel recommendations, itinerary generation, and response synthesis. Integrated PostgreSQL memory, AviationStack API, and Tavily Search API to provide personalized travel planning with real-time information through an interactive Streamlit interface.

---

## 👨‍💻 Author

Lakshay Julka

Passionate about Generative AI, Agentic AI, Machine Learning, and Large Language Models.
