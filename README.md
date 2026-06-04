# 🧠 AI Pair Engineer

An AI-powered coding assistant that reviews backend code like a Staff Engineer.

## 🚀 Features

- Detects design flaws
- Suggests missing test cases
- Recommends refactoring improvements
- Identifies production risks
- Highlights positive code patterns

## 🏗️ Architecture

Streamlit UI → LLM Prompt Engine → Structured Engineering Feedback

## 🧪 Example Use Case

Paste a payment processing function → get:
- Scalability issues
- Missing tests
- Refactoring suggestions
- Risk analysis

## 🧠 System Architecture (AI Pair Engineer)

```mermaid
flowchart TB

Dev[👨‍💻 Developer] --> PR[GitHub Pull Request]

PR --> WH[Webhook Listener]
WH --> API[Backend Service - FastAPI]

API --> DIFF[Diff & Code Fetcher]
DIFF --> CONTEXT[Context Builder<br/>Structuring Code Changes]

CONTEXT --> ORCH[LLM Orchestrator]

ORCH --> D1[Design Reviewer Agent]
ORCH --> D2[Test Engineer Agent]
ORCH --> D3[Refactoring Agent]
ORCH --> D4[Risk Analyzer Agent]

D1 --> AGG[Aggregator Engine]
D2 --> AGG
D3 --> AGG
D4 --> AGG

AGG --> REPORT[Structured Engineering Report]

REPORT --> GH[PR Comment Bot]
REPORT --> UI[Streamlit Dashboard]
```

## 🛠️ Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py