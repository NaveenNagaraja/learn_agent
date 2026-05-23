# Fine-Tuning Agents Guide

Learn when supervised fine-tuning helps an agent, how to prepare training data, and how to compare a tuned model against a baseline workflow.

## What This Tutorial Teaches

This notebook uses a banking assistant example to explain how fine-tuning can improve agent behavior in specialized domains.

You will learn how to:

- prepare domain-specific training and validation data
- structure chat examples for supervised fine-tuning
- reason about when fine-tuning is better than prompt-only approaches
- evaluate tradeoffs in cost, consistency, and response quality

## Folder Contents

- [fine_tuning_agents_guide.ipynb](fine_tuning_agents_guide.ipynb) - the full notebook walkthrough

## When To Use This Tutorial

Use this folder after you already understand basic prompt-based agents and want to learn how to make them more domain-specific, more consistent, or cheaper to operate.

## Prerequisites

- Python 3.11+
- VS Code or Jupyter
- `OPENAI_API_KEY`
- Comfort with JSON, datasets, and basic model evaluation ideas

## Recommended Local Setup

```powershell
uv venv
.venv\Scripts\Activate.ps1
uv pip install openai langchain langgraph==0.3.1 tiktoken pandas scikit-learn python-dotenv
```

Then open [fine_tuning_agents_guide.ipynb](fine_tuning_agents_guide.ipynb).

## What You Will Build

This tutorial does not focus on a full app or server. Instead, it walks you through the data and workflow side of fine-tuning:

- creating JSONL-style fine-tuning examples
- building a simple banking support dataset
- comparing tuned behavior against untuned behavior

## Validation Checkpoint

You know the tutorial is working when:

- the environment loads successfully with your OpenAI key
- the training and validation files are generated without format errors
- you can inspect example conversations and explain why they are suitable for fine-tuning

## Cost Note

Fine-tuning can incur non-trivial API costs. If you are new to this topic, it is still valuable to complete the dataset preparation and evaluation sections before launching a real fine-tuning job.

## Next Tutorials

- [../LangGraph-agent/README.md](../LangGraph-agent/README.md)
- [../agent-evaluation-intellagent/README.md](../agent-evaluation-intellagent/README.md)
- [../tracing-with-langsmith/README.md](../tracing-with-langsmith/README.md)