# Getting Started

This guide gives you a modern local setup for working through the tutorials in this folder.

## Recommended 2026 Setup

For most of these tutorials, use:

- Python 3.11 or newer
- `uv` for local virtual environments and package installation
- VS Code with the Jupyter extension, or JupyterLab
- A local `.env` file for secrets

If a folder already includes its own `requirements.txt`, prefer that. If it does not, follow the folder README or notebook install cell.

## One-Time Tools

Install these once on your machine:

- Python 3.11+
- [uv](https://docs.astral.sh/uv/)
- VS Code or JupyterLab
- Git

Optional but useful:

- Docker Desktop for container and deployment tutorials
- Ollama for local model tutorials

## Standard Local Workflow

From a tutorial folder, use this default flow:

```powershell
uv venv
.venv\Scripts\Activate.ps1
```

If the folder has a `requirements.txt`:

```powershell
uv pip install -r requirements.txt
```

If the folder is notebook-only and does not have a requirements file, open the notebook and run the install cells after activating the virtual environment.

## Working With Notebooks

Most tutorials in this repo are still notebook-first. The recommended workflow is:

1. Create a virtual environment in the tutorial folder.
2. Activate it.
3. Open the notebook in VS Code or Jupyter.
4. Select the `.venv` kernel.
5. Run cells from top to bottom.

You know the setup is correct when:

- the notebook kernel points to the folder-local `.venv`
- import cells run without missing-package errors
- secret-loading cells do not fail

## Secret Management

Prefer one of these approaches:

1. Local `.env` file that is not committed
2. Jupyter or Colab secret storage
3. OS environment variables

Avoid these patterns:

- hard-coding API keys in notebook cells
- writing real secrets into tracked files
- using shell echo commands in notebooks to append secrets into files without checking what will be committed

Minimal `.env` example:

```env
GOOGLE_API_KEY=your-key-here
TAVILY_API_KEY=your-key-here
LANGSMITH_API_KEY=your-key-here
```

Only add the variables required by the tutorial you are running.

## Cost Awareness

Some tutorials use paid APIs, hosted vector stores, managed databases, or cloud services. Before running any notebook:

1. Check the folder README for required accounts.
2. Confirm whether the tutorial uses local, free-tier, or paid services.
3. Start with the smallest sample sizes or cheapest models.

Typical cost-sensitive areas in this repo:

- Gemini or other hosted LLM calls
- managed RAG platforms
- evaluation frameworks that generate many scenarios
- hosted vector or graph databases
- cloud deployment services

## Common Optional Services

Different tutorials may require one or more of the following:

- Gemini / Google AI Studio
- Tavily
- Bright Data
- Redis Cloud or local Redis
- Qdrant
- Neo4j
- Contextual AI
- LangSmith
- AWS services
- Ollama
- RunPod

Each folder README should tell you exactly which services are needed.

## Local App And API Tutorials

Some folders include a real runtime surface beyond a notebook. These usually fall into one of three patterns:

- Web UI: Streamlit app
- API service: FastAPI app
- Local server or model runtime: Ollama, MCP, or custom scripts

For those folders, the folder README should give you:

- the exact run command
- the local URL or endpoint
- a quick validation step

## Windows Notes

Because you are on Windows, a few tutorials need extra care:

- use PowerShell activation commands for `.venv`
- Docker and Ollama may already run background services after installation
- some notebooks show macOS or Linux shell commands first; check the folder README for Windows-friendly alternatives

## If A Tutorial Fails Early

Use this checklist before debugging the notebook logic itself:

1. Confirm the right Python interpreter is selected.
2. Re-activate the tutorial-local `.venv`.
3. Re-run the package install cell.
4. Verify required environment variables exist.
5. Check whether the tutorial expects an external account, service, or running local server.

## Suggested Next Reading

- [README.md](README.md) for the full tutorial index
- [LEARNING_PATH.md](LEARNING_PATH.md) for a recommended beginner progression