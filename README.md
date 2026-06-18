# Multi-Agent Python Dev Assistant

AI-powered Python learning, code generation, and analysis. A domain-specific multi-agent system built with LangGraph orchestration.

## Live Link
https://agentic-python-assistant.onrender.com


## Overview

A domain-specific agentic AI assistant for Python developers. An LLM-powered classifier automatically routes queries to specialized agents - each optimized for a different task.

## Agents

| Agent | Handles |
|-------|---------|
| **Learn** | Concepts, explanations, tutorials, comparisons |
| **CodeGen** | Code generation, scripts, feature implementation |
| **Analyze** | Debugging, code review, optimization, refactoring |

## Architecture

```
User Query
    │
    ▼
Router Node (LLM Classifier)
    │  ├── intent:  (learn / codegen / analyze)
    │  └── retrieval:   (none / python_docs / web)
    ▼
Retrieval Node
    │  ├── Python Docs (docs.python.org scraping)
    │  └── Web Search (Serper API)
    ▼
Agent Node  (Learn / CodeGen / Analyze)
    │
    ▼
Answer (streamed via SSE)
```

## Tech Stack

- **LangGraph** - multi-agent orchestration and state graph
- **LangChain** - prompt templates and LLM chains
- **FastAPI** - backend API with SSE streaming
- **Ollama** - primary LLM
- **Gemini Flash Lite** - fallback routing model
- **Serper API** - web search retrieval
- **BeautifulSoup** - Python Docs scraping
- **Jinja2 + HTMX** - frontend templating and streaming UI

## Features

- **Auto routing** - single LLM call decides both intent and retrieval type
- **Manual routing** - user can explicitly select an agent
- **RAG** - retrieves Python Docs or web results as context
- **Fallback routing** - falls back to Gemini if primary model fails
- **Real-time streaming** - token-by-token response via Server-Sent Events (SSE)

## Project Structure

```
├── main.py               # FastAPI app, routes, SSE stream endpoint
├── graph.py              # LangGraph state graph definition
├── state.py              # Shared AssistantState TypedDict
├── classifier.py         # Auto-route and retrieval decision logic
├── docs_retriever.py     # Python Docs retrieval via BeautifulSoup
├── search_client.py      # Web search via Serper API
├── agents/
│   ├── learn.py          # Learn agent node
│   ├── codegen.py        # CodeGen agent node
│   └── analyze.py        # Analyze agent node
├── llm/
│   ├── model.py          # LLM model definitions
│   └── ollama_cloud.py   # Custom OllamaCloud LangChain integration
├── prompts/
│   ├── learn_prompt.py
│   ├── codegen_prompt.py
│   ├── analyze_prompt.py
│   └── classifier_prompt.py
└── utils/
    └── run_chain.py
```

## Setup

1. Clone the repository and install dependencies:

```bash
pip install -r requirements.txt
```

2. Create a `.env` file:

```env
OLLAMA_API_KEY=your_ollama_cloud_key
GEMINI_API_KEY=your_gemini_api_key
SERPER_API_KEY=your_serper_api_key
```

3. Run the app:

```bash
uvicorn main:app --reload
```

4. Open `http://127.0.0.1:8000/` in your browser.

## Environment Variables

| Variable | Description |
|----------|-------------|
| `OLLAMA_API_KEY` | Ollama Cloud API key for `gpt-oss:120b` & `gpt-oss:20b` |
| `GEMINI_API_KEY` | Google Gemini API key (fallback router) |
| `SERPER_API_KEY` | Serper API key for web search |