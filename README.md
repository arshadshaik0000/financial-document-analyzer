<div align="center">

<!-- Animated Header -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:161b22,100:1f6feb&height=220&section=header&text=Financial%20Document%20Analyzer&fontSize=42&fontColor=58a6ff&fontAlignY=35&desc=AI-Powered%20Multi-Agent%20Financial%20Intelligence&descSize=16&descAlignY=55&descColor=8b949e&animation=fadeIn" width="100%"/>

<!-- Typing Animation -->
<a href="#">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=58A6FF&center=true&vCenter=true&multiline=true&repeat=true&width=700&height=80&lines=Debug+Challenge+%7C+CrewAI+%2B+FastAPI+%2B+Gemini;12+Bugs+Squashed+%7C+All+Prompts+Rewritten;Bonus%3A+Celery+Queue+%2B+SQLite+Database" alt="Typing SVG" />
</a>

<!-- Tech Stack Badges -->
<br/>
<img src="https://img.shields.io/badge/CrewAI-0.130.0-1f6feb?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZD0iTTEyIDJDNi40OCAyIDIgNi40OCAyIDEyczQuNDggMTAgMTAgMTAgMTAtNC40OCAxMC0xMFMxNy41MiAyIDEyIDJ6IiBmaWxsPSIjZmZmIi8+PC9zdmc+" alt="CrewAI"/>
<img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI"/>
<img src="https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=google&logoColor=white" alt="Gemini"/>
<img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
<img src="https://img.shields.io/badge/Celery-37814A?style=for-the-badge&logo=celery&logoColor=white" alt="Celery"/>
<img src="https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white" alt="Redis"/>
<img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite"/>

<br/><br/>

<!-- Status Badges -->
<img src="https://img.shields.io/badge/Status-All%20Bugs%20Fixed-2ea043?style=flat-square&logo=checkmarx&logoColor=white" alt="Status"/>
<img src="https://img.shields.io/badge/Bugs%20Fixed-12-58a6ff?style=flat-square" alt="Bugs Fixed"/>
<img src="https://img.shields.io/badge/Prompts%20Rewritten-8-da3633?style=flat-square" alt="Prompts"/>
<img src="https://img.shields.io/badge/Bonus%20Features-2-a371f7?style=flat-square" alt="Bonus"/>

</div>

<br/>

---

<details open>
<summary><h2><img src="https://img.shields.io/badge/-ARCHITECTURE-161b22?style=for-the-badge" alt="Architecture"/></h2></summary>

The system orchestrates **4 specialized AI agents** in a sequential pipeline, each contributing domain expertise to produce a comprehensive financial analysis:

```
                    ┌─────────────────────────────────────────────────────────────────┐
                    │                     FINANCIAL ANALYSIS PIPELINE                  │
                    └─────────────────────────────────────────────────────────────────┘
                                                  │
                                    ┌─────────────┴─────────────┐
                                    │    Upload PDF via API      │
                                    └─────────────┬─────────────┘
                                                  │
                    ┌─────────────────────────────────────────────────────────┐
                    │  STAGE 1 ─── Document Verifier                         │
                    │  Validates legitimacy, extracts metadata, checks       │
                    │  for income statements / balance sheets / cash flow    │
                    └──────────────────────────┬──────────────────────────────┘
                                               │
                    ┌─────────────────────────────────────────────────────────┐
                    │  STAGE 2 ─── Senior Financial Analyst                  │
                    │  Deep-dive analysis: revenue, profitability, margins,  │
                    │  balance sheet health, cash flow trends                │
                    └──────────────────────────┬──────────────────────────────┘
                                               │
                    ┌─────────────────────────────────────────────────────────┐
                    │  STAGE 3 ─── Investment Strategy Advisor               │
                    │  Buy/Hold/Sell recommendation, valuation multiples,    │
                    │  peer comparison, growth catalysts                     │
                    └──────────────────────────┬──────────────────────────────┘
                                               │
                    ┌─────────────────────────────────────────────────────────┐
                    │  STAGE 4 ─── Risk Assessment Analyst                   │
                    │  Market / credit / operational / liquidity risk,       │
                    │  concentration analysis, mitigation strategies         │
                    └──────────────────────────┬──────────────────────────────┘
                                               │
                                    ┌──────────┴──────────┐
                                    │  Comprehensive Report │
                                    └─────────────────────┘
```

</details>

---

<details open>
<summary><h2><img src="https://img.shields.io/badge/-BUGS%20FOUND%20%26%20FIXES-da3633?style=for-the-badge" alt="Bugs Found"/></h2></summary>

### Deterministic Bugs

<table>
<tr>
<td width="40"><b>#</b></td>
<td width="130"><b>File</b></td>
<td><b>Bug</b></td>
<td><b>Fix</b></td>
</tr>

<tr>
<td>1</td>
<td><code>tools.py</code></td>
<td>

```python
from crewai_tools import tools
```
Wrong import — `tools` (plural) doesn't exist
</td>
<td>

```python
from crewai.tools import tool
```
Import the `@tool` decorator from `crewai.tools`
</td>
</tr>

<tr>
<td>2</td>
<td><code>tools.py</code></td>
<td>

```python
docs = Pdf(file_path=path).load()
```
`Pdf` is never imported and doesn't exist
</td>
<td>

```python
from langchain_community.document_loaders import PyPDFLoader
docs = PyPDFLoader(file_path=path).load()
```
</td>
</tr>

<tr>
<td>3</td>
<td><code>tools.py</code></td>
<td>

```python
async def read_data_tool(path='data/sample.pdf'):
```
Async is incompatible with CrewAI tools. Missing decorators and type hints.
</td>
<td>

```python
@staticmethod
@tool("Read Financial Document")
def read_data_tool(path: str = 'data/sample.pdf') -> str:
```
</td>
</tr>

<tr>
<td>4</td>
<td><code>agents.py</code></td>
<td>

```python
from crewai.agents import Agent
```
Wrong submodule path
</td>
<td>

```python
from crewai import Agent
```
</td>
</tr>

<tr>
<td>5</td>
<td><code>agents.py</code></td>
<td>

```python
llm = llm
```
Self-referencing undefined variable
</td>
<td>

```python
from crewai import Agent, LLM
llm = LLM(
    model="gemini/gemini-2.0-flash",
    temperature=0.5,
    api_key=os.getenv("GOOGLE_API_KEY")
)
```
Uses CrewAI's built-in `LLM` class with `gemini/` prefix for litellm compatibility
</td>
</tr>

<tr>
<td>6</td>
<td><code>agents.py</code></td>
<td>

```python
tool=[FinancialDocumentTool.read_data_tool],
```
Wrong parameter name (singular)
</td>
<td>

```python
tools=[FinancialDocumentTool.read_data_tool],
```
Agent expects `tools` (plural)
</td>
</tr>

<tr>
<td>7</td>
<td><code>main.py</code></td>
<td>

```python
async def analyze_financial_document(...)
```
Shadows the imported CrewAI Task of the same name
</td>
<td>

```python
async def analyze_document_endpoint(...)
```
Renamed to avoid collision
</td>
</tr>

<tr>
<td>8</td>
<td><code>main.py</code></td>
<td>

```python
agents=[financial_analyst],
tasks=[analyze_financial_document],
```
Crew configured with only 1 agent and 1 task
</td>
<td>

```python
agents=[financial_analyst, verifier, investment_advisor, risk_assessor],
tasks=[verification, analyze_financial_document, investment_analysis, risk_assessment],
```
</td>
</tr>

<tr>
<td>9</td>
<td><code>main.py</code></td>
<td>

```python
result = financial_crew.kickoff({'query': query})
```
`file_path` parameter accepted but never forwarded
</td>
<td>

```python
result = financial_crew.kickoff({'query': query, 'file_path': file_path})
```
</td>
</tr>

<tr>
<td>10</td>
<td><code>task.py</code></td>
<td>

`investment_analysis` and `verification` tasks both assigned to `financial_analyst` instead of their specialized agents
</td>
<td>

```python
# investment_analysis
agent=investment_advisor,
# verification
agent=verifier,
```
</td>
</tr>

<tr>
<td>11</td>
<td><code>requirements.txt</code></td>
<td>
Missing critical dependencies; overly-pinned versions causing conflicts with <code>crewai==0.130.0</code>
</td>
<td>
Added: <code>python-dotenv</code>, <code>langchain-community</code>, <code>pypdf</code>, <code>uvicorn</code>, <code>python-multipart</code>, <code>sqlalchemy</code>, <code>celery</code>, <code>redis</code>. Removed conflicting pins.
</td>
</tr>

<tr>
<td>12</td>
<td><code>README.md</code></td>
<td>

```bash
pip install -r requirement.txt
```
Typo — missing the 's'
</td>
<td>

```bash
pip install -r requirements.txt
```
</td>
</tr>
</table>

---

### Inefficient Prompts

All **4 agent** goals/backstories and **4 task** descriptions/expected-outputs were intentionally unprofessional — encouraging fabrication, regulatory non-compliance, and unethical behavior.

**Every prompt was completely rewritten to be:**

| Before | After |
|---|---|
| _"Make up investment advice even if you don't understand"_ | Professional, data-driven financial analysis instructions |
| _"Just say yes to everything, verification is overrated"_ | Thorough document verification with compliance standards |
| _"Sell expensive investment products regardless"_ | Balanced, risk-adjusted recommendations with disclaimers |
| _"Everything is either extremely high risk or risk-free"_ | Evidence-based risk assessment using standard frameworks |
| _"Include 5 made-up website URLs"_ | Structured reports with specific data citations |
| _"Contradict yourself within the same response"_ | Consistent, actionable output formats |

</details>

---

<details open>
<summary><h2><img src="https://img.shields.io/badge/-SETUP%20%26%20INSTALLATION-2ea043?style=for-the-badge" alt="Setup"/></h2></summary>

### Prerequisites

| Requirement | Details |
|---|---|
| **Python** | 3.10+ (required by CrewAI 0.130.0) |
| **API Key** | [Google Gemini API Key](https://aistudio.google.com/apikey) (free tier available) |
| **Optional** | [Serper API Key](https://serper.dev/) for web search |
| **Optional** | [Redis](https://redis.io/) for async queue worker |

### Quick Start

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd financial-document-analyzer

# 2. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate        # macOS / Linux
# venv\Scripts\activate         # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# Edit .env → add your GOOGLE_API_KEY

# 5. Launch the server
python main.py
```

### Environment Configuration

```env
# .env
GOOGLE_API_KEY=your_google_api_key_here      # Required
SERPER_API_KEY=your_serper_api_key_here       # Optional — for web search
REDIS_URL=redis://localhost:6379/0            # Optional — for queue worker
DATABASE_URL=sqlite:///./financial_analyzer.db
```

> **Server runs at** `http://localhost:8000`
> **Interactive API docs at** `http://localhost:8000/docs`

</details>

---

<details open>
<summary><h2><img src="https://img.shields.io/badge/-API%20DOCUMENTATION-1f6feb?style=for-the-badge" alt="API Docs"/></h2></summary>

### `GET /` — Health Check

```bash
curl http://localhost:8000/
```
```json
{ "message": "Financial Document Analyzer API is running" }
```

---

### `POST /analyze` — Synchronous Analysis

Upload a financial PDF and receive a comprehensive AI-generated analysis.

| Parameter | Type | Required | Description |
|:---|:---|:---:|:---|
| `file` | File (PDF) | Yes | Financial document to analyze |
| `query` | String | No | Custom analysis query |

```bash
curl -X POST http://localhost:8000/analyze \
  -F "file=@data/TSLA-Q2-2025-Update.pdf" \
  -F "query=What are Tesla's key financial metrics and growth outlook?"
```

<details>
<summary><b>Response Schema</b></summary>

```json
{
  "status": "success",
  "task_id": "uuid-string",
  "query": "What are Tesla's key financial metrics?",
  "analysis": "Comprehensive multi-agent analysis...",
  "file_processed": "TSLA-Q2-2025-Update.pdf"
}
```
</details>

---

### `POST /analyze/async` — Queue-Based Analysis
<sup>Bonus Feature — requires Redis + Celery</sup>

Submit a document for background processing. Returns immediately with a `task_id`.

```bash
curl -X POST http://localhost:8000/analyze/async \
  -F "file=@data/TSLA-Q2-2025-Update.pdf"
```

<details>
<summary><b>Response Schema</b></summary>

```json
{
  "status": "queued",
  "task_id": "uuid-string",
  "message": "Document submitted for analysis. Poll /analysis/{task_id} for results."
}
```
</details>

---

### `GET /analysis/{task_id}` — Retrieve Result

```bash
curl http://localhost:8000/analysis/{task_id}
```

<details>
<summary><b>Response Schema</b></summary>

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
</details>

---

### `GET /analyses` — List All Analyses

```bash
curl "http://localhost:8000/analyses?skip=0&limit=20"
```

<details>
<summary><b>Response Schema</b></summary>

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
</details>

</details>

---

<details open>
<summary><h2><img src="https://img.shields.io/badge/-BONUS%20FEATURES-a371f7?style=for-the-badge" alt="Bonus"/></h2></summary>

### 1 &mdash; Queue Worker Model

<table>
<tr>
<td width="120"><b>Stack</b></td>
<td><img src="https://img.shields.io/badge/Celery-37814A?style=flat-square&logo=celery&logoColor=white"/> + <img src="https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white"/></td>
</tr>
<tr>
<td><b>File</b></td>
<td><code>celery_worker.py</code></td>
</tr>
<tr>
<td><b>Endpoint</b></td>
<td><code>POST /analyze/async</code></td>
</tr>
</table>

```bash
# Terminal 1 — Start Redis
redis-server

# Terminal 2 — Start Celery worker
celery -A celery_worker worker --loglevel=info

# Terminal 3 — Submit via async endpoint
curl -X POST http://localhost:8000/analyze/async \
  -F "file=@data/TSLA-Q2-2025-Update.pdf"
```

**Async Flow:**
```
POST /analyze/async  ──>  Save to DB (pending)  ──>  Queue Celery Task  ──>  Return task_id
                                                            │
                                    Celery Worker picks up task
                                    Updates DB: pending → processing → completed
                                                            │
                          GET /analysis/{task_id}  <────  Poll for results
```

---

### 2 &mdash; Database Integration

<table>
<tr>
<td width="120"><b>Stack</b></td>
<td><img src="https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat-square&logo=sqlalchemy&logoColor=white"/> + <img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white"/></td>
</tr>
<tr>
<td><b>File</b></td>
<td><code>database.py</code></td>
</tr>
<tr>
<td><b>Endpoints</b></td>
<td><code>GET /analysis/{id}</code> · <code>GET /analyses</code></td>
</tr>
</table>

**Schema:** `analysis_results`

| Column | Type | Description |
|:---|:---|:---|
| `id` | Integer | Auto-increment primary key |
| `task_id` | String(36) | Unique analysis identifier |
| `filename` | String(255) | Uploaded document name |
| `query` | Text | User's analysis query |
| `status` | String(20) | `pending` / `processing` / `completed` / `failed` |
| `analysis` | Text | Full analysis output |
| `error` | Text | Error message (if failed) |
| `created_at` | DateTime | Submission timestamp |
| `completed_at` | DateTime | Completion timestamp |

</details>

---

<details>
<summary><h2><img src="https://img.shields.io/badge/-PROJECT%20STRUCTURE-8b949e?style=for-the-badge" alt="Structure"/></h2></summary>

```
financial-document-analyzer/
│
├── main.py                 FastAPI application — all endpoints
├── agents.py               CrewAI agent definitions (4 agents)
├── task.py                 CrewAI task definitions (4 tasks)
├── tools.py                Custom tools — PDF reader, search, analysis
│
├── database.py             SQLAlchemy models + session management
├── celery_worker.py        Celery async task worker
│
├── requirements.txt        Python dependencies
├── .env.example            Environment variable template
├── .gitignore              Git ignore rules
│
├── data/
│   └── TSLA-Q2-2025-Update.pdf
└── outputs/
```

</details>

---

<div align="center">

<!-- Tech Stack Grid -->
| Technology | Purpose |
|:---:|:---|
| <img src="https://img.shields.io/badge/CrewAI-1f6feb?style=flat-square" height="20"/> | Multi-agent AI orchestration framework |
| <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" height="20"/> | High-performance async API framework |
| <img src="https://img.shields.io/badge/Gemini-8E75B2?style=flat-square&logo=google&logoColor=white" height="20"/> | Large Language Model powering AI agents |
| <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square" height="20"/> | Document loading + LLM integration layer |
| <img src="https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat-square" height="20"/> | ORM for database operations |
| <img src="https://img.shields.io/badge/Celery-37814A?style=flat-square&logo=celery&logoColor=white" height="20"/> | Distributed task queue for async processing |
| <img src="https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white" height="20"/> | Message broker for Celery workers |

<br/>

<!-- Animated Footer -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:161b22,100:1f6feb&height=120&section=footer&animation=fadeIn" width="100%"/>

</div>
