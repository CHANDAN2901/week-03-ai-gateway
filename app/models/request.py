from typing import Literal

from pydantic import BaseModel, Field


class ExtractRequest(BaseModel):
    """
    Request to extract structured data from free text using one of the
    built-in schemas.
    """

    type: Literal["invoice", "resume", "sentiment"] = Field(
        ..., description="Which schema to extract into"
    )

    provider: str = Field(..., description="Provider name, e.g. 'openai'")

    model: str = Field(..., description="Model name")

    text: str = Field(..., description="Raw text to extract from")


class ChatRequest(BaseModel):
    """
    Standard request object for every LLM provider.
    """

    prompt: str = Field(..., description="User prompt")

    model: str = Field(..., description="Model name")

    system_prompt: str | None = Field(
        default=None,
        description="Optional system prompt"
    )

    temperature: float = Field(
        default=0.7,
        ge=0,
        le=2,
    )

    max_tokens: int = Field(
        default=1024,
        gt=0,
    )