from codebasics_genie.domain.services.llm import LLMClient


class HealthService:
    def __init__(self, llm: LLMClient) -> None:
        self._llm = llm

    async def check_llm(self) -> tuple[str, str]:
        """Return (model, reply) from a minimal LLM round-trip."""
        reply = await self._llm.complete("Reply with the single word: pong")
        return self._llm.model, reply
