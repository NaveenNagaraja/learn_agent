# Ollama Tutorial

Learn how to run local language models on your own machine and call them through a local API instead of a hosted provider.

## What This Tutorial Teaches

This folder shows how to use Ollama as a local inference runtime for agent development.

You will learn how to:

- install Ollama
- download and run a local model
- test the local REST API
- call the model from Python
- use Ollama as a drop-in replacement for cloud-backed agent experiments

## Folder Contents

- [ollama_tutorial.ipynb](ollama_tutorial.ipynb) - the main notebook
- [requirements.txt](requirements.txt) - Python dependencies for the examples
- [scripts/basic_usage.ipynb](scripts/basic_usage.ipynb) - extra usage examples
- [scripts/langchain_agent.ipynb](scripts/langchain_agent.ipynb) - extra LangChain-oriented example

## Why This Folder Matters

If you want lower marginal cost, more privacy, or fewer cloud dependencies, this is the folder that shows the local-model path.

## Prerequisites

- Ollama installed on your machine
- Python 3.11+
- Enough RAM and disk space for the model you choose

The main tutorial does not require an API key for the local Ollama path.

## Recommended Local Setup

Install Python dependencies:

```powershell
uv venv
.venv\Scripts\Activate.ps1
uv pip install -r requirements.txt
```

Install Ollama separately from [ollama.com](https://ollama.com/), then open [ollama_tutorial.ipynb](ollama_tutorial.ipynb).

## Fastest Local Validation

After installing Ollama:

```powershell
ollama pull llama3.1:8b
```

On Windows, Ollama often starts automatically after installation. If it is already running, you can test it directly:

```powershell
curl -X POST http://localhost:11434/api/chat -H "Content-Type: application/json" -d "{\"model\":\"llama3.1:8b\",\"stream\":false,\"messages\":[{\"role\":\"user\",\"content\":\"Hello!\"}]}"
```

## Validation Checkpoint

You know the tutorial is working when:

- the Ollama daemon is reachable on `http://localhost:11434`
- a local chat request returns a response
- the Python example can call the local runtime successfully

## Windows Note

If you see an error saying only one usage of a socket address is permitted, Ollama is probably already running. Skip `ollama serve` and go straight to the API test.

## Next Tutorials

- [../fastapi-agent/README.md](../fastapi-agent/README.md)
- [../docker-intro/README.md](../docker-intro/README.md)
- [../runpod-gpu-deploy/README.md](../runpod-gpu-deploy/README.md)