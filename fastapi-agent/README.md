# FastAPI Agent Tutorial

Learn how to expose an agent through a simple HTTP API with synchronous responses, streaming responses, schema validation, and interactive API docs.

## What This Tutorial Teaches

This folder is the bridge between notebook-based agent experiments and a real local service.

You will learn how to:

- build a minimal FastAPI application
- add a health check endpoint
- define request and response schemas with Pydantic
- expose both synchronous and streaming agent endpoints
- run and test the service locally

## Folder Contents

- [fastapi-agent-tutorial.ipynb](fastapi-agent-tutorial.ipynb) - the teaching walkthrough
- [run_server.py](run_server.py) - helper script that launches the local server
- [run_server.bat](run_server.bat) - Windows launcher for the same server
- [scripts/fastapi_agent.py](scripts/fastapi_agent.py) - the actual FastAPI app used by the launcher
- [tests](tests) - supporting test material for this folder

## Good News For Beginners

The example agent in this folder is simulated. You can learn the serving pattern without paying for model calls or configuring an LLM provider first.

## Recommended Local Setup

```powershell
uv venv
.venv\Scripts\Activate.ps1
uv pip install fastapi uvicorn pydantic sse-starlette requests
```

## Two Ways To Use This Folder

### Notebook Path

Open [fastapi-agent-tutorial.ipynb](fastapi-agent-tutorial.ipynb) if you want the step-by-step explanation.

### Local Runtime Path

If you want to start the API directly:

```powershell
python run_server.py
```

On Windows, you can also use:

```powershell
.\run_server.bat
```

## Local URLs

Once the server is running, use:

- `http://localhost:8000/health`
- `http://localhost:8000/docs`
- `http://localhost:8000/redoc`

## Validation Checkpoint

You know the service is working when:

- `GET /health` returns an operational status
- `/docs` opens Swagger UI
- `POST /agent` returns a JSON response
- `POST /agent/stream` streams incremental output

## Why This Folder Matters

Many tutorials end at the notebook. This one shows the next practical step: turning agent logic into something other tools and clients can actually call.

## Next Tutorials

- [../agent-with-streamlit-ui/README.md](../agent-with-streamlit-ui/README.md)
- [../tracing-with-langsmith/README.md](../tracing-with-langsmith/README.md)
- [../docker-intro/README.md](../docker-intro/README.md)