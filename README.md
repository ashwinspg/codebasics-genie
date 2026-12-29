# Codebasics Genie - Learners Companion

An AI-powered companion for Codebasics learners. Genie is a FastAPI service that will answer learners' questions, explain concepts and guide them through their courses, backed by an LLM (Groq).

> **Status:** early development. The service skeleton, health checks and the Groq integration are in place. Learner-facing features (Q&A, retrieval over course content) are on the roadmap.

## Features

- FastAPI service with versioned routes (`/api/v1`) and auto-generated OpenAPI docs
- Application health check (`GET /api/v1/ping`)
- LLM connectivity check against Groq (`GET /api/v1/ping/llm`)
- Layered architecture that keeps transport, domain logic, AI orchestration and infrastructure separate
- Typed throughout (Pydantic v2, strict mypy) with unit tests

## Tech Stack

- Python 3.12+
- [FastAPI](https://fastapi.tiangolo.com/) and Uvicorn
- Pydantic v2 / pydantic-settings
- [Groq](https://groq.com/) as the LLM provider, called through `httpx`
- [uv](https://docs.astral.sh/uv/) for dependency management
- pytest, ruff and mypy for quality checks

## Getting Started

### Prerequisites

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- A Groq API key

### Setup

```bash
# Install dependencies
uv sync

# Create your local config and fill in the values
cp .env.sample .env
```

### Configuration

All settings are loaded from environment variables (or `.env`) through `core/config.py`.

| Variable | Description |
| --- | --- |
| `GROQ_API_KEY` | API key for Groq |
| `GROQ_BASE_URL` | Base URL of the Groq API |
| `GROQ_MODEL` | Model used for LLM calls |
| `GROQ_TIMEOUT_SECONDS` | Request timeout for LLM calls |

Never commit your `.env` file.

### Run the app

```bash
uv run uvicorn src.codebasics_genie.main:app --reload
```

- API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs

```bash
curl localhost:8000/api/v1/ping       # {"status":"ok"}
curl localhost:8000/api/v1/ping/llm   # calls Groq
```

`/ping/llm` returns `503` if the LLM is not configured (for example, a missing API key) and `502` if the LLM call fails.

## Development

```bash
uv run pytest -x --tb=short                          # tests
uv run ruff check --fix . && uv run ruff format .    # lint and format
uv run mypy src/                                     # type check
```

## Project Structure

```text
src/codebasics_genie/
├── api/            # Transport layer: routes (thin controllers) and schemas
├── domain/         # Business logic and abstract interfaces (framework and LLM agnostic)
├── ai/             # Agents, tools and prompts
├── rag/            # Retrieval-Augmented Generation: loaders, parsers, ingestion
├── storage/        # Vector and relational persistence adapters
├── integrations/   # Third-party clients (e.g. Groq)
├── core/           # Config, logging, custom exceptions
└── main.py         # Application entrypoint
tests/              # Mirrors src/ (unit/ and integration/)
```

Layers stay strictly separated: no database queries or LLM calls inside API routes. Domain code depends on abstractions, and providers are injected.

## Roadmap

- [ ] Learner Q&A over course content
- [ ] RAG pipeline: ingest, chunk and index course material
- [ ] Agent-based study assistance
- [ ] Persistence for learner sessions and history
