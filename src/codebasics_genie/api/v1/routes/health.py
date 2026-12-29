from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from codebasics_genie.api.dependencies import get_health_service
from codebasics_genie.api.v1.schemas.health import ErrorResponse, LLMPingResponse, PingResponse
from codebasics_genie.core.exceptions import LLMConfigurationError, LLMError
from codebasics_genie.domain.services.health import HealthService

router = APIRouter(tags=["health"])


@router.get(
    "/ping",
    response_model=PingResponse,
    status_code=status.HTTP_200_OK,
    summary="Application health check",
    description="Returns ok if the application is up and serving requests.",
)
async def ping() -> PingResponse:
    return PingResponse(status="ok")


@router.get(
    "/ping/llm",
    response_model=LLMPingResponse,
    status_code=status.HTTP_200_OK,
    summary="LLM connectivity check",
    description="Makes a minimal call to the configured Groq model to verify connectivity.",
    responses={
        status.HTTP_502_BAD_GATEWAY: {"model": ErrorResponse, "description": "LLM call failed"},
        status.HTTP_503_SERVICE_UNAVAILABLE: {
            "model": ErrorResponse,
            "description": "LLM not configured",
        },
    },
)
async def ping_llm(
    service: Annotated[HealthService, Depends(get_health_service)],
) -> LLMPingResponse:
    try:
        model, reply = await service.check_llm()
    except LLMConfigurationError as exc:
        raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE, str(exc)) from exc
    except LLMError as exc:
        raise HTTPException(status.HTTP_502_BAD_GATEWAY, str(exc)) from exc
    return LLMPingResponse(status="ok", model=model, reply=reply)
