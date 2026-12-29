from pydantic import BaseModel, Field


class PingResponse(BaseModel):
    status: str = Field(examples=["ok"])


class LLMPingResponse(BaseModel):
    status: str = Field(examples=["ok"])
    model: str = Field(examples=["openai/gpt-oss-20b"])
    reply: str = Field(examples=["pong"])


class ErrorResponse(BaseModel):
    detail: str
