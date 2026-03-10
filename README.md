
# 🔍 AI Web Search Engine

An intelligent search agent built with **FastAPI**, **LangGraph**, and **Groq (Llama-3)**. This engine doesn't just find links; it analyzes multiple sources to provide a **Consensus Summary**, highlighting common facts and conflicting information from the web in real-time.

## 🚀 Key Features

* **Real-Time Web Access:** Uses DuckDuckGo Search (DDGS) to fetch the latest data from the internet.
* **Consensus Intelligence:** Instead of a single source, the agent analyzes top 5-8 results to find a Consensus.
* **Conflict Detection:** Automatically identifies and reports if different sources have conflicting information.
* **Privacy-First:** Built to run efficiently with local tools and secure API integrations.
* **API-Ready:** Fully documented with Swagger UI for easy integration with any frontend.

## 🛠️ Tech Stack

* **Language:** Python 3.10
* **Framework:** FastAPI (Backend API)
* **Orchestration:** LangGraph (AI Agentic Workflow)
* **LLM:** Groq Llama-3 (High-speed inference)
* **Search Tool:** DuckDuckGo Search API
* **Containerization:** Docker (Optimized for Hugging Face Spaces)

## 📁 Project Structure

```text
web-search/
├── app/
│   ├── core/           # Configuration & Environment settings
│   ├── models/         # Pydantic schemas for API requests/responses
│   ├── routes/         # API Endpoints (FastAPI Routers)
│   ├── services/       # AI Logic (LangGraph Agent & Web Tools)
│   └── main.py         # Application Entrypoint
├── Dockerfile          # Deployment configuration
├── requirements.txt    # Project dependencies
└── README.md           # Documentation

```

## ⚙️ Installation & Setup

1. **Clone the repository:**
```bash
git clone https://github.com/YourUsername/Search_engine.git
cd Search_engine

```


2. **Set up Environment Variables:**
Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama3-70b-8192

```


3. **Install Dependencies:**
```bash
pip install -r requirements.txt

```


4. **Run Locally:**
```bash
uvicorn app.main:app --reload

```


Visit `http://127.0.0.1:8000/docs` to test the API.



## 📖 Example Usage

**Request:**

```json
{
  "question": "Latest news about SpaceX Starship launch"
}

```

**Response:**

* **Common Points:** Progress on Booster 19, test flight targets.
* **Conflicts:** Uncertainty in NASA's moon mission timeline due to delays.
* **Consensus:** Program is moving fast but facing regulatory and technical hurdles.

---
