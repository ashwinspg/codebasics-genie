---
name: testing
description: Write or update pytest tests for this project. Use only when the user explicitly asks for tests. Covers mocking third-party APIs, fakes for domain protocols, FastAPI dependency overrides, and layout under tests/.
---

# Testing in this project

Only write tests when the user has asked for them. If it is unclear whether tests are wanted, ask.

## Setup
- Framework: `pytest` + `pytest-asyncio` (`asyncio_mode = "auto"`, so no `@pytest.mark.asyncio` needed).
- Run: `uv run pytest -x --tb=short`
- Layout mirrors `src/codebasics_genie/`: `tests/unit/` and `tests/integration/`. Do not create empty `__init__.py` files; test file names must be unique across `tests/` because there are no `__init__.py` files.
- Dummy env vars (e.g. `GROQ_*`) live in `tests/conftest.py`. Never use real keys, and never read or modify `.env`.

## Rule: never call real third-party services
LLM providers, webhooks, SaaS APIs and vector stores are always mocked or faked.

### API and service tests: fake the domain protocol
Write a small fake that satisfies the protocol in `domain/` and inject it with `app.dependency_overrides`:

```python
class FakeLLM:
    model = "fake"

    def __init__(self, fail: bool = False) -> None:
        self.fail = fail

    async def complete(self, prompt: str) -> str:
        if self.fail:
            raise LLMError("boom")
        return "pong"
```

Reset overrides in a fixture, never inline, so a failing assertion cannot leak state:

```python
@pytest.fixture
def override_service():
    def _set(provider, factory):
        app.dependency_overrides[provider] = factory

    yield _set
    app.dependency_overrides.clear()
```

### Integration client tests (`integrations/`): mock the HTTP layer
Exercise the client's real error mapping by mocking at the transport, with `httpx.MockTransport`:

```python
def handler(request: httpx.Request) -> httpx.Response:
    return httpx.Response(200, json={"choices": [{"message": {"content": "pong"}}]})


client = httpx.AsyncClient(transport=httpx.MockTransport(handler))
```

Cover at least: success, non-2xx status -> domain error, network error -> domain error, malformed body -> domain error, missing API key -> configuration error.

If the client under test creates its own `httpx.AsyncClient` internally and cannot accept a transport, stop and tell the user. Propose making it injectable instead of patching internals.

## Mocking libraries
Prefer the standard library (`unittest.mock`) and `httpx.MockTransport`. Do not add `respx`, `pytest-mock` or any other dependency without asking (changes to `pyproject.toml` need confirmation).

## Checklist
- Each test asserts one behaviour, with type annotations on test functions (`-> None`).
- Both the success path and the error path are covered; check HTTP status codes for routes.
- No network access, no real keys, no sleeping on real time.
- `uv run pytest -x --tb=short`, `uv run ruff check --fix . && uv run ruff format .` and `uv run mypy src/` all pass.
