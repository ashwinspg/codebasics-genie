from fastapi.testclient import TestClient

from codebasics_genie.api.dependencies import get_health_service
from codebasics_genie.core.exceptions import LLMError
from codebasics_genie.domain.services.health import HealthService
from codebasics_genie.main import app


class FakeLLM:
    model = "fake"

    def __init__(self, fail: bool = False) -> None:
        self.fail = fail

    async def complete(self, prompt: str) -> str:
        if self.fail:
            raise LLMError("boom")
        return "pong"


client = TestClient(app)


def test_ping() -> None:
    assert client.get("/api/v1/ping").json() == {"status": "ok"}


def test_ping_llm_ok() -> None:
    app.dependency_overrides[get_health_service] = lambda: HealthService(FakeLLM())
    r = client.get("/api/v1/ping/llm")
    app.dependency_overrides.clear()
    assert r.status_code == 200 and r.json()["reply"] == "pong"


def test_ping_llm_failure() -> None:
    app.dependency_overrides[get_health_service] = lambda: HealthService(FakeLLM(fail=True))
    r = client.get("/api/v1/ping/llm")
    app.dependency_overrides.clear()
    assert r.status_code == 502
