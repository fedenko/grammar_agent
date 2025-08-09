# GenAI Grammar Agent

Translator + Grammar Explainer agent using LangChain, OpenRouter, and spaCy.

## Quick Start

1. Set OpenRouter API key:
```bash
export OPENROUTER_API_KEY="sk-or-v1-your-key-here"
# Optional: specify model (defaults to openai/gpt-4o-mini)
export OPENROUTER_MODEL="anthropic/claude-3-haiku"
```

2. Run with Docker Compose:
```bash
cd grammar_agent
docker-compose up --build
```

3. Access:
- Streamlit UI: http://localhost:8501
- FastAPI API: http://localhost:8000

## Features

- Translation: English to Ukrainian using OpenRouter models
- Grammar Analysis: Detailed spaCy-based linguistic analysis
- LangChain Agent: Automatic tool selection and orchestration
- Interactive UI: Streamlit interface with examples
- Multiple Models: Support for OpenAI, Anthropic, and other providers via OpenRouter

## Supported Models

Any OpenRouter-compatible model:
- `openai/gpt-4o-mini` (default)
- `anthropic/claude-3-haiku`
- `meta-llama/llama-3.1-8b-instruct`
- `google/gemini-pro`

## API

```bash
curl -X POST "http://localhost:8000/query" \
     -H "Content-Type: application/json" \
     -d '{"question": "Translate and explain: She had given him a gift"}'
```