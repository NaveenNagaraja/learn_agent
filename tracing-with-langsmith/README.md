# LangSmith Observability Tutorial

Learn how to add tracing and observability to an agent workflow so you can understand decisions, tool usage, latency, and cost.

## What This Tutorial Teaches

This folder focuses on a practical observability workflow built with LangGraph and LangSmith.

You will learn how to:

- configure tracing for an agent workflow
- inspect the flow of state through a graph
- understand when tools are called and why
- analyze latency, cost, and behavior patterns in the LangSmith dashboard

## Folder Contents

- [langsmith_basics.ipynb](langsmith_basics.ipynb) - the full notebook tutorial
- [assets](assets) - images used in the walkthrough

## Prerequisites

- Python 3.11+
- VS Code or Jupyter
- `OPENAI_API_KEY`
- `LANGCHAIN_API_KEY` for LangSmith

You will also need a LangSmith account to inspect traces in the dashboard.

## Recommended Local Setup

```powershell
uv venv
.venv\Scripts\Activate.ps1
uv pip install langchain-core langchain-openai langgraph langsmith requests python-dotenv
```

Create a local `.env` file instead of writing keys directly into notebook cells:

```env
OPENAI_API_KEY=your-key-here
LANGCHAIN_API_KEY=your-key-here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=langsmith-tutorial-demo
```

Then open [langsmith_basics.ipynb](langsmith_basics.ipynb).

## Secret Handling Note

The notebook currently demonstrates direct environment variable assignment inside the notebook. Prefer `.env`, shell variables, or notebook secrets so real keys do not end up in saved notebook outputs.

## What You Will Build

The tutorial builds a small observable research assistant that decides whether to answer directly or use a Wikipedia search tool. LangSmith captures each decision and tool step so you can inspect the execution after the run.

## Validation Checkpoint

You know the tutorial is working when:

- the notebook runs without missing import errors
- traces appear in your LangSmith project dashboard
- you can inspect at least one end-to-end run with decision and tool details

## Why This Folder Matters

Once you begin building multi-step agents, observability stops being optional. This tutorial teaches the debugging and performance lens you need for the rest of the repo.

## Next Tutorials

- [../LangGraph-agent/README.md](../LangGraph-agent/README.md)
- [../agent-evaluation-intellagent/README.md](../agent-evaluation-intellagent/README.md)
- [../fastapi-agent/README.md](../fastapi-agent/README.md)