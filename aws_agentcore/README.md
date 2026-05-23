# AWS Bedrock AgentCore Tutorial

Learn how to wrap a local Python agent with a managed runtime layer so it can be exposed through a standard service interface.

## What This Tutorial Teaches

This tutorial focuses on the transition from a local agent function to a managed runtime model.

You will learn how to:

- build a simple baseline agent in Python
- verify that it works locally before wrapping it
- use the AgentCore runtime SDK as an infrastructure layer
- reason about how managed execution differs from direct local execution

## Folder Contents

- [agentcore_tutorial.ipynb](agentcore_tutorial.ipynb) - the main notebook
- [assets](assets) - diagrams used in the walkthrough

## Who This Is For

This folder is useful if you already understand basic agents and want to see how a runtime layer can standardize serving, request handling, and execution management.

## Prerequisites

- Python 3.10+
- VS Code or Jupyter
- `OPENAI_API_KEY` for the example agent logic

Depending on how far you take the pattern beyond the notebook, you may also need AWS account access. The walkthrough itself is primarily about the AgentCore runtime pattern and local development flow.

## Recommended Local Setup

```powershell
uv venv
.venv\Scripts\Activate.ps1
uv pip install bedrock-agentcore python-dotenv requests openai
```

Create a local `.env` file with:

```env
OPENAI_API_KEY=your-key-here
```

Then open [agentcore_tutorial.ipynb](agentcore_tutorial.ipynb).

## What You Will Build

The notebook starts with a plain Python function that sends a prompt to a model, then shows how to place that logic behind a runtime abstraction that can accept structured requests and return structured responses.

## Validation Checkpoint

You know the tutorial is working when:

- the plain local agent returns a normal answer first
- the runtime wrapper starts without import issues
- a test request returns a structured response through the managed interface

## Next Tutorials

- [../fastapi-agent/README.md](../fastapi-agent/README.md)
- [../docker-intro/README.md](../docker-intro/README.md)
- [../runpod-gpu-deploy/README.md](../runpod-gpu-deploy/README.md)