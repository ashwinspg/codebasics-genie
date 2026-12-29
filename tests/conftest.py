import os

# Mandatory settings must exist before `codebasics_genie.main` is imported.
os.environ.setdefault("GROQ_API_KEY", "test-key")
os.environ.setdefault("GROQ_BASE_URL", "https://api.groq.com/openai/v1")
os.environ.setdefault("GROQ_MODEL", "test-model")
