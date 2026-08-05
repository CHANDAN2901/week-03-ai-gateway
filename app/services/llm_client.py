from app.models.request import ChatRequest
from app.models.response import ChatResponse

from app.providers import PROVIDERS
from typing import AsyncIterator, Type

from pydantic import BaseModel


class LLMClient:

    def __init__(self):

        self.providers = {
            name: provider_cls()
            for name, provider_cls in PROVIDERS.items()
        }

    async def chat(
        self,
        provider: str,
        request: ChatRequest,
    ) -> ChatResponse:

        if provider not in self.providers:
            raise ValueError(f"Unsupported provider: {provider}")

        return await self.providers[provider].chat(request)

    async def chat_stream(
        self,
        provider: str,
        request: ChatRequest,
    ) -> AsyncIterator[str]:

        if provider not in self.providers:
            raise ValueError(f"Unsupported provider: {provider}")

        async for chunk in self.providers[provider].chat_stream(request):
            yield chunk


    async def extract(
        self,
        provider: str,
        request: ChatRequest,
        schema: Type[BaseModel],
    ):
        if provider not in self.providers:
            raise ValueError(f"Unknown provider: {provider}")

        return await self.providers[provider].extract(
            request=request,
            schema=schema,
        )