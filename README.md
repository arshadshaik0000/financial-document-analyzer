# 📊 Financial Document Analyzer

An AI-powered financial document analysis system built with **CrewAI**, **FastAPI**, and **Google Gemini**. Upload PDF financial documents (10-K, 10-Q, earnings reports) and receive comprehensive investment analysis, risk assessments, and recommendations from specialized AI agents.

---

## 🏗️ Architecture

The system uses a multi-agent pipeline where each AI agent specializes in a different aspect of financial analysis:

```
Upload PDF → Document Verifier → Financial Analyst → Investment Advisor → Risk Assessor → Report
```

| Agent | Role |
|---|---|
| **Document Verifier** | Validates the document is a legitimate financial report and extracts metadata |
| **Financial Analyst** | Analyzes financial statements, extracts key metrics, identifies trends |
| **Investment Advisor** | Provides buy/hold/sell recommendations based on the financial analysis |
| **Risk Assessor** | Evaluates market, credit, operational, and liquidity risks |

---

## 🐛 Bugs Found & Fixes

### Deterministic Bugs

#### 1. `tools.py` — Wrong import statement
```diff
- from crewai_tools import tools
+ from crewai_tools import tool
```
**Issue**: Importing `tools` (plural) doesn't exist in `crewai_tools`. The correct import is the `@tool` decorator.

#### 2. `tools.py` — Undefined `Pdf` class
```diff
- docs = Pdf(file_path=path).load()
+ from langchain_community.document_loaders import PyPDFLoader
+ docs = PyPDFLoader(file_path=path).load()
```
**Issue**: `Pdf` is never imported and doesn't exist. The correct class is `PyPDFLoader` from `langchain_community`.

#### 3. `tools.py` — Async function incompatible with CrewAI
```diff
- async def read_data_tool(path='data/sample.pdf'):
+ @staticmethod
+ @tool("Read Financial Document")
+ def read_data_tool(path: str = 'data/sample.pdf') -> str:
```
**Issue**: CrewAI tools must be synchronous. Also, the method lacked the `@tool` decorator and `@staticmethod`, and had no type hints.

#### 4. `agents.py` — Wrong import path
```diff
- from crewai.agents import Agent
+ from crewai import Agent
```
**Issue**: `Agent` is not under `crewai.agents`; the correct path is `from crewai import Agent`.

#### 5. `agents.py` — Self-referencing undefined variable
```diff
- llm = llm
+ from crewai import Agent, LLM
+ llm = LLM(
+     model="gemini/gemini-2.0-flash",
+     temperature=0.5,
+     api_key=os.getenv("GOOGLE_API_KEY")
+ )
```
**Issue**: `llm = llm` references itself before being defined. Replaced with actual LLM initialization using CrewAI's built-in `LLM` class with the `gemini/` prefix required by litellm.

#### 6. `agents.py` — Wrong parameter name
```diff
- tool=[FinancialDocumentTool.read_data_tool],
+ tools=[FinancialDocumentTool.read_data_tool],
```
**Issue**: The `Agent` class expects `tools` (plural), not `tool`.

#### 7. `main.py` — Function name collision
```diff
- async def analyze_financial_document(
+ async def analyze_document_endpoint(
```
**Issue**: The endpoint function `analyze_financial_document` shadows the imported task of the same name from `task.py`, causing the crew to receive the FastAPI endpoint function instead of the CrewAI Task object.

#### 8. `main.py` — Crew uses only 1 agent
```diff
- agents=[financial_analyst],
- tasks=[analyze_financial_document],
+ agents=[financial_analyst, verifier, investment_advisor, risk_assessor],
+ tasks=[verification, analyze_financial_document, investment_analysis, risk_assessment],
```
**Issue**: The crew was configured with only 1 agent and 1 task instead of using all available agents and tasks.

#### 9. `main.py` — `file_path` never passed to crew
```diff
- result = financial_crew.kickoff({'query': query})
+ result = financial_crew.kickoff({'query': query, 'file_path': file_path})
```
**Issue**: The `run_crew` function accepts `file_path` but never passes it to the crew inputs.

#### 10. `task.py` — Wrong agent assignments
```diff
  # investment_analysis task
- agent=financial_analyst,
+ agent=investment_advisor,

  # verification task
- agent=financial_analyst,
+ agent=verifier,
```
**Issue**: `investment_analysis` and `verification` tasks were assigned to `financial_analyst` instead of their respective specialized agents.

#### 11. `requirements.txt` — Missing dependencies
```diff
+ python-dotenv
+ langchain-community
+ pypdf
+ uvicorn
+ python-multipart
+ sqlalchemy
+ celery
+ redis
```
**Issue**: Several critical packages used in the code were not listed in requirements. Also removed overly-pinned transitive dependencies that caused version conflicts with `crewai==0.130.0`.

#### 12. `README.md` — Typo in install command
```diff
- pip install -r requirement.txt
+ pip install -r requirements.txt
```
**Issue**: Filename was missing the 's' — the actual file is `requirements.txt`.

### Inefficient Prompts

All agent goals, backstories, task descriptions, and expected outputs were intentionally unprofessional and harmful — encouraging fabrication, regulatory non-compliance, and unethical behavior. These were completely rewritten to be:

- **Professional**: Reflecting genuine financial analysis expertise
- **Specific**: With clear instructions on what data to extract and how
- **Structured**: Expected outputs follow standard financial reporting formats
- **Ethical**: Including appropriate disclaimers and data-driven analysis
- **Actionable**: Producing reports with executive summaries, metrics, and recommendations

See the individual files for the complete rewritten prompts.

---

## 🚀 Setup & Installation

### Prerequisites
- Python 3.10+ (required by CrewAI 0.130.0)
- A [Google Gemini API Key](https://aistudio.google.com/apikey)
- (Optional) A [Serper API Key](https://serper.dev/) for web search functionality
- (Optional) [Redis](https://redis.io/) for the async queue worker

### Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd financial-document-analyzer

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Copy environment template and add your API keys
cp .env.example .env
# Edit .env and add your GOOGLE_API_KEY
```

### Configuration

Edit the `.env` file with your API keys:

```env
GOOGLE_API_KEY=your_google_api_key_here
SERPER_API_KEY=your_serper_api_key_here      # Optional
REDIS_URL=redis://localhost:6379/0           # Optional, for queue worker
DATABASE_URL=sqlite:///./financial_analyzer.db
```

### Running the Application

```bash
# Start the FastAPI server
python main.py
# or
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at `http://localhost:8000`.

Interactive API docs: `http://localhost:8000/docs`

---

## 📚 API Documentation

### `GET /`
Health check endpoint.

**Response:**
```json
{"message": "Financial Document Analyzer API is running"}
```

---

### `POST /analyze`
Upload and analyze a financial document synchronously.

**Parameters:**
| Parameter | Type | Required | Description |
|---|---|---|---|
| `file` | File (PDF) | Yes | Financial document to analyze |
| `query` | String | No | Custom analysis query (default: general analysis) |

**Example (curl):**
```bash
curl -X POST http://localhost:8000/analyze \
  -F "file=@data/TSLA-Q2-2025-Update.pdf" \
  -F "query=What are Tesla's key financial metrics and growth outlook?"
```

**Response:**
```json
{
  "status": "success",
  "task_id": "uuid-string",
  "query": "What are Tesla's key financial metrics?",
  "analysis": "Comprehensive analysis text...",
  "file_processed": "TSLA-Q2-2025-Update.pdf"
}
```

---

### `POST /analyze/async` *(Bonus — requires Redis + Celery)*
Submit a document for asynchronous processing via queue.

**Parameters:** Same as `/analyze`

**Response:**
```json
{
  "status": "queued",
  "task_id": "uuid-string",
  "message": "Document submitted for analysis. Poll /analysis/{task_id} for results."
}
```

---

### `GET /analysis/{task_id}`
Retrieve the result of a specific analysis.

**Response:**
```json
{
  "task_id": "uuid-string",
  "filename": "TSLA-Q2-2025-Update.pdf",
  "query": "Analyze this financial document",
  "status": "completed",
  "analysis": "Full analysis text...",
  "error": null,
  "created_at": "2025-02-24 00:00:00",
  "completed_at": "2025-02-24 00:05:00"
}
```

---

### `GET /analyses?skip=0&limit=20`
List all past analysis results with pagination.

**Response:**
```json
{
  "count": 5,
  "results": [
    {
      "task_id": "uuid",
      "filename": "report.pdf",
      "query": "...",
      "status": "completed",
      "created_at": "...",
      "completed_at": "..."
    }
  ]
}
```

---

## ⭐ Bonus Features

### 1. Queue Worker Model (Celery + Redis)

For handling concurrent requests asynchronously:

```bash
# Start Redis (must be installed)
redis-server

# Start Celery worker (in a separate terminal)
celery -A celery_worker worker --loglevel=info

# Submit documents via the async endpoint
curl -X POST http://localhost:8000/analyze/async \
  -F "file=@data/TSLA-Q2-2025-Update.pdf"
```

The async flow:
1. `POST /analyze/async` → saves document, queues a Celery task, returns `task_id`
2. Celery worker picks up the task and runs the CrewAI pipeline
3. Results are stored in the database
4. `GET /analysis/{task_id}` → poll for results (status: pending → processing → completed)

### 2. Database Integration (SQLAlchemy + SQLite)

All analysis results are automatically persisted to a SQLite database:
- **`POST /analyze`** — saves completed results to DB
- **`GET /analysis/{task_id}`** — retrieves a specific analysis
- **`GET /analyses`** — lists all past analyses with pagination
- Schema includes: task_id, filename, query, status, analysis text, error, timestamps

---

## 📁 Project Structure

```
financial-document-analyzer/
├── main.py              # FastAPI application with all endpoints
├── agents.py            # CrewAI agent definitions (4 agents)
├── task.py              # CrewAI task definitions (4 tasks)
├── tools.py             # Custom tools (PDF reader, search, analysis)
├── database.py          # SQLAlchemy models and DB session management
├── celery_worker.py     # Celery async task worker
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variable template
├── data/                # PDF documents directory
│   └── TSLA-Q2-2025-Update.pdf
└── outputs/             # Analysis output directory
```

---

## 🔧 Tech Stack

| Technology | Purpose |
|---|---|
| **CrewAI** | Multi-agent AI orchestration framework |
| **FastAPI** | High-performance async API framework |
| **Google Gemini** | Large Language Model for AI agents |
| **LangChain** | LLM integration and document loading |
| **SQLAlchemy** | ORM for database operations |
| **Celery** | Distributed task queue for async processing |
| **Redis** | Message broker for Celery |
