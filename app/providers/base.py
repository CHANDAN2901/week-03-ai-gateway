import json
import re
from abc import ABC, abstractmethod
from typing import AsyncIterator, Type

from pydantic import BaseModel

from app.models.request import ChatRequest
from app.models.response import ChatResponse


def parse_json_response(content: str) -> dict:
    """Parse JSON from an LLM response, stripping ```json ... ``` fences if present."""
    stripped = re.sub(r"^```(?:json)?\s*|\s*```$", "", content.strip())
    return json.loads(stripped)


class BaseProvider(ABC):

    @abstractmethod
    async def chat(
        self,
        request: ChatRequest,
    ) -> ChatResponse:
        pass

    async def chat_stream(
        self,
        request: ChatRequest,
    ) -> AsyncIterator[str]:
        raise NotImplementedError(f"{self.__class__.__name__} does not support streaming")
        yield  # pragma: no cover — makes this an async generator

    @abstractmethod
    async def extract(
        self,
        request: ChatRequest,
        schema: Type[BaseModel],
    ) -> BaseModel:
        pass