# Project Overview
- **Stack**: Python 3.12+ using `uv` (or Poetry/venv) for dependency management, FastAPI (or equivalent) for APIs, and Pydantic v2 for data validation.
- **Architecture**: Layered / Hexagonal architecture separating transport (API), core domain logic, AI orchestration, and external infrastructure.

## Commands
- **Install/Sync**: `uv sync` (never use bare `pip install`)
- **Run App**: `uv run uvicorn src.<package_name>.main:app --reload`
- **Run Tests**: `uv run pytest -x --tb=short`
- **Lint & Format**: `uv run ruff check --fix . && uv run ruff format .`
- **Type Check**: `uv run mypy src/`

## Project Structure & Packaging Conventions
Maintain strict separation of concerns using the `src/` layout. Do not mix layers (e.g., never put database queries or LLM calls inside API routes).

```text
src/<package_name>/
├── api/                  # Transport layer & API docs (OpenAPI/Swagger schemas, tags, descriptions)
│   ├── v1/
│   │   ├── routes/       # FastAPI/API route handlers (thin controllers only)
│   │   └── schemas/      # Request/Response Pydantic models & OpenAPI examples
│   └── dependencies.py   # Dependency injection providers
├── domain/               # Core business logic, domain entities, and abstract interfaces/protocols
│   ├── models/           # Pure domain data structures
│   └── services/         # Core business rules (framework- and LLM-agnostic)
├── ai/                   # AI-specific orchestration
│   ├── agents/           # Autonomous agents, state graphs, and agent loops
│   ├── tools/            # Deterministic functions/tools exposed to agents
│   └── prompts/          # Versioned prompt templates and system instructions
├── rag/                  # Retrieval-Augmented Generation pipelines
│   ├── loaders/          # Document loading (PDF, HTML, S3, local files)
│   ├── parsers/          # Text extraction, cleaning, and chunking strategies
│   └── ingestion/        # Orchestration, metadata hashing/deduplication, and indexing
├── storage/              # Persistence and retrieval adapters
│   ├── vector/           # Vector store clients & repositories (Qdrant, pgvector, Pinecone, etc.)
│   └── relational/       # Vectorless/structured stores (Postgres, SQLite, Redis, metadata stores)
├── integrations/         # Third-party external API clients (LLM providers, webhooks, SaaS APIs)
├── core/                 # Cross-cutting concerns (config/settings, logging, custom exceptions)
└── main.py               # Application entrypoint and lifespan setup
tests/                    # Mirrors `src/<package_name>/` structure (unit/ and integration/)
```

## Python Naming & Style Conventions (PEP 8)
- **Packages & Modules**: `snake_case` (e.g., `vector_store.py`, `chunk_parser.py`). Keep module names short and noun-based.
- **Classes & Exceptions**: `PascalCase` (e.g., `DocumentIngestor`, `VectorSearchError`). Suffix custom exceptions with `Error`.
- **Functions, Methods & Variables**: `snake_case` (e.g., `fetch_embeddings()`, `chunk_size`). Use verb-noun pairs for functions.
- **Constants**: `UPPER_SNAKE_CASE` (e.g., `DEFAULT_CHUNK_OVERLAP = 128`).
- **Private Members**: Prefix internal helpers/attributes with a single leading underscore (`_validate_payload()`).
- **Type Annotations**: Mandatory on all function signatures, class attributes, and return types. Prefer `list[str]`, `dict[str, Any]`, and `X | None` over legacy `typing` equivalents.

## Clean Code & Design Principles
- **SOLID & Separation of Concerns**: Keep functions small (<30 lines) with a single responsibility. Depend on abstractions (`typing.Protocol` or `abc.ABC`) in `domain/` so storage and third-party providers can be swapped easily.
- **Composition over Inheritance**: Favor injecting dependencies (clients, repositories, parsers) via `__init__` or FastAPI `Depends` rather than deep class hierarchies.
- **Explicit Error Handling**: Never use bare `except:`. Catch specific exceptions at integration boundaries (`integrations/`, `storage/`), wrap them in domain-specific exceptions (`core/exceptions.py`), and map them cleanly to HTTP status codes in `api/`.
- **API Documentation**: Every route must declare explicit `response_model`, `summary`, `description`, and HTTP status codes so OpenAPI/Swagger docs stay self-documenting.
- **Guardrails**:
  - Never read, print, or modify `.env` files.
  - Never hardcode API keys, URLs, or model names; load all settings via `core/config.py` (Pydantic `BaseSettings`).
  - Do not add or remove dependencies in `pyproject.toml` without confirmation.
