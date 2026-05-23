# Streamlit Agent Tutorial

Learn how to turn a basic chatbot into a simple browser-based app with Streamlit using Gemini or Cohere.

## What This Tutorial Teaches

This folder is a beginner-friendly introduction to building an agent UI.

You will learn how to:

- call an LLM from Python
- switch between two hosted chat providers
- load secrets from the environment
- build a simple chat interface with Streamlit
- support file upload for lightweight document context
- run the app locally in your browser

## Folder Contents

- [building-chatbot-notebook.ipynb](building-chatbot-notebook.ipynb) - the step-by-step notebook tutorial
- [app.py](app.py) - the assembled Streamlit app
- [requirements.txt](requirements.txt) - Python dependencies for the app
- [assets](assets) - images used in the tutorial

## Who This Is For

This is a good first UI tutorial if you have already seen a basic agent notebook and want to give it a usable frontend without learning a full web framework.

## Prerequisites

- Python 3.11+
- VS Code or Jupyter
- `GOOGLE_API_KEY` or `COHERE_API_KEY`

## Recommended Local Setup

```powershell
uv venv
.venv\Scripts\Activate.ps1
uv pip install -r requirements.txt
```

Create a local `.env` file:

```env
MODEL_PROVIDER=gemini
GOOGLE_API_KEY=your-key-here
# Or switch to Cohere instead:
# MODEL_PROVIDER=cohere
# COHERE_API_KEY=your-key-here
# COHERE_MODEL=command-a-03-2025
```

## Two Ways To Use This Folder

### Notebook Path

Open [building-chatbot-notebook.ipynb](building-chatbot-notebook.ipynb) if you want the guided explanation.

### App Path

If you want to run the finished UI directly:

```powershell
streamlit run app.py
```

Then open the local URL Streamlit prints, usually `http://localhost:8501`.

## What You Will Build

The app includes:

- a chat input
- conversation history
- optional file upload
- PDF and text file handling

## Validation Checkpoint

You know the app is working when:

- Streamlit starts without import errors
- the browser UI opens locally
- the assistant answers a prompt successfully
- uploaded text or PDF content appears in the sidebar preview

## Cost Note

This folder uses hosted model calls through Gemini or Cohere, depending on the provider you choose. Expect normal API charges if you test repeatedly or upload large document content.

## Next Tutorials

- [../fastapi-agent/README.md](../fastapi-agent/README.md)
- [../LangGraph-agent/README.md](../LangGraph-agent/README.md)
- [../docker-intro/README.md](../docker-intro/README.md)