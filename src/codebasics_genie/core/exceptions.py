class LLMError(Exception):
    """Raised when the LLM provider call fails."""


class LLMConfigurationError(LLMError):
    """Raised when LLM settings (e.g. API key) are missing."""
