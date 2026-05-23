# LangGraph Tutorial

Learn the core LangGraph mental model by building a small stateful text analysis pipeline with multiple graph nodes.

## What This Tutorial Teaches

This is one of the best starting points in the repo for understanding how agent workflows are structured.

You will learn how to:

- define shared workflow state
- build multiple processing nodes
- connect them in a graph
- run a pipeline that classifies, extracts entities, and summarizes text
- visualize the graph structure

## Folder Contents

- [langgraph_tutorial.ipynb](langgraph_tutorial.ipynb) - the full tutorial notebook

## Prerequisites

- Python 3.11+
- VS Code or Jupyter
- `GOOGLE_API_KEY`
- Basic Python familiarity

## Recommended Local Setup

```powershell
uv venv
.venv\Scripts\Activate.ps1
uv pip install langgraph langchain langchain-google-genai python-dotenv
```

Create a local `.env` file with:

```env
GOOGLE_API_KEY=your-key-here
```

Then open [langgraph_tutorial.ipynb](langgraph_tutorial.ipynb).

## What You Will Build

The tutorial builds a compact but useful graph workflow that performs:

1. text classification
2. entity extraction
3. summarization

This is a good first example because the graph is small enough to understand and rich enough to show how state moves through multiple steps.

## Validation Checkpoint

You know the tutorial is working when:

- the initial model test responds successfully
- the graph compiles without errors
- the workflow returns classification, extracted entities, and a summary for the sample input

## Why This Folder Matters

Many other tutorials in this repo assume you already understand graph-based orchestration. If you are unsure where to start, start here.

## Next Tutorials

- [../agent-with-streamlit-ui/README.md](../agent-with-streamlit-ui/README.md)
- [../agent-memory-with-redis/README.md](../agent-memory-with-redis/README.md)
- [../agent-with-tavily-web-access/README.md](../agent-with-tavily-web-access/README.md)