# Learning Path

This repo covers more than one skill track. If you try to do everything in folder order, you will end up jumping between unrelated concepts.

Use one of the paths below instead.

## Recommended Beginner Path

This path teaches the core shapes of modern agents before moving into memory, security, evaluation, and deployment.

1. [LangGraph-agent](LangGraph-agent) - learn graph-based agent structure
2. [agent-with-streamlit-ui](agent-with-streamlit-ui) - wrap a simple agent in a UI
3. [fastapi-agent](fastapi-agent) - expose an agent behind an API
4. [agent-memory-with-redis](agent-memory-with-redis) - add state and memory
5. [agent-with-tavily-web-access](agent-with-tavily-web-access) - add web access and tool use
6. [agent-security-with-llamafirewall](agent-security-with-llamafirewall) - add safety guardrails
7. [agent-evaluation-intellagent](agent-evaluation-intellagent) - evaluate behavior systematically
8. [tracing-with-langsmith](tracing-with-langsmith) - trace and debug runtime behavior
9. [docker-intro](docker-intro) - package your work
10. [runpod-gpu-deploy](runpod-gpu-deploy) - understand production deployment tradeoffs

## Path By Goal

### I want to understand agent architecture

1. [LangGraph-agent](LangGraph-agent)
2. [agent-with-mcp](agent-with-mcp)
3. [a2a](a2a)
4. [kotlin-agent-with-koog](kotlin-agent-with-koog)

### I want to build tool-using and web-enabled agents

1. [agent-with-tavily-web-access](agent-with-tavily-web-access)
2. [agent-with-brightdata](agent-with-brightdata)
3. [arcade-secure-tool-calling](arcade-secure-tool-calling)
4. [agent-with-mcp](agent-with-mcp)

### I want memory and retrieval patterns

1. [agent-memory-with-redis](agent-memory-with-redis)
2. [agent-memory-with-mem0](agent-memory-with-mem0)
3. [ai-memory-with-cognee](ai-memory-with-cognee)
4. [agent-RAG-with-Contextual](agent-RAG-with-Contextual)

### I want security, testing, and observability

1. [agent-security-apex](agent-security-apex)
2. [agent-security-with-llamafirewall](agent-security-with-llamafirewall)
3. [agent-evaluation-intellagent](agent-evaluation-intellagent)
4. [tracing-with-langsmith](tracing-with-langsmith)

### I want deployment and local inference

1. [fastapi-agent](fastapi-agent)
2. [docker-intro](docker-intro)
3. [on-prem-llm-ollama](on-prem-llm-ollama)
4. [aws_agentcore](aws_agentcore)
5. [runpod-gpu-deploy](runpod-gpu-deploy)

## Fastest Practical Route

If your only goal is to get from tutorial notebooks to something deployable as quickly as possible:

1. [LangGraph-agent](LangGraph-agent)
2. [agent-with-streamlit-ui](agent-with-streamlit-ui)
3. [fastapi-agent](fastapi-agent)
4. [docker-intro](docker-intro)
5. [runpod-gpu-deploy](runpod-gpu-deploy)

## Notes On Difficulty

- Easiest entry points: [agent-with-streamlit-ui](agent-with-streamlit-ui), [fastapi-agent](fastapi-agent), [LangGraph-agent](LangGraph-agent)
- Intermediate workflows: [agent-memory-with-redis](agent-memory-with-redis), [agent-with-tavily-web-access](agent-with-tavily-web-access), [on-prem-llm-ollama](on-prem-llm-ollama)
- More advanced integrations: [agent-with-mcp](agent-with-mcp), [agent-memory-with-mem0](agent-memory-with-mem0), [agent-evaluation-intellagent](agent-evaluation-intellagent), [runpod-gpu-deploy](runpod-gpu-deploy)

## How To Use This Path

For each folder:

1. Read the folder README first.
2. Confirm prerequisites and paid services.
3. Choose the notebook path or local runtime path.
4. Stop after the validation checkpoint before moving on.