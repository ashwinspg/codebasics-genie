import httpx

from codebasics_genie.core.config import Settings
from codebasics_genie.core.exceptions import LLMConfigurationError, LLMError


class GroqClient:
    def __init__(self, settings: Settings) -> None:
        self._key = settings.groq_api_key.get_secret_value()
        self._base_url = settings.groq_base_url.rstrip("/")
        self._timeout = settings.groq_timeout_seconds
        self.model = settings.groq_model

    async def complete(self, prompt: str) -> str:
        if not self._key:
            raise LLMConfigurationError("GROQ_API_KEY is not configured")
        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 256,
        }
        try:
            async with httpx.AsyncClient(timeout=self._timeout) as client:
                resp = await client.post(
                    f"{self._base_url}/chat/completions",
                    headers={"Authorization": f"Bearer {self._key}"},
                    json=payload,
                )
                resp.raise_for_status()
                content = resp.json()["choices"][0]["message"]["content"]
        except httpx.HTTPStatusError as exc:
            raise LLMError(f"Groq returned HTTP {exc.response.status_code}") from exc
        except httpx.HTTPError as exc:
            raise LLMError(f"Groq request failed: {type(exc).__name__}") from exc
        except (KeyError, IndexError, ValueError) as exc:
            raise LLMError("Unexpected Groq response format") from exc
        return str(content or "").strip()
