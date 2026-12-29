from typing import Annotated

from fastapi import Depends

from codebasics_genie.core.config import Settings, get_settings
from codebasics_genie.domain.services.health import HealthService
from codebasics_genie.integrations.groq_client import GroqClient


def get_health_service(
    settings: Annotated[Settings, Depends(get_settings)],
) -> HealthService:
    return HealthService(GroqClient(settings))
