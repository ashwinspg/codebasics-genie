from typing import Protocol


class LLMClient(Protocol):
    model: str

    async def complete(self, prompt: str) -> str: ...
