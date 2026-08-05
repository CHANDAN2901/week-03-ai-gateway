from openai import AsyncOpenAI

from app.models.request import ChatRequest
from app.models.response import ChatResponse
from app.providers.base import BaseProvider, parse_json_response

import json
from typing import AsyncIterator, Type

from pydantic import BaseModel


class OpenAICompatibleProvider(BaseProvider):
    """
    Base class for providers exposing an OpenAI-compatible API.
    """

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str | None = None,
        provider_name: str,
    ):
        self.provider_name = provider_name

        self.client = AsyncOpenAI(
            api_key=api_key,
            base_url=base_url,
        )

    async def chat(
        self,
        request: ChatRequest,
    ) -> ChatResponse:

        response = await self.client.chat.completions.create(
            model=request.model,
            messages=[
                {
                    "role": "user",
                    "content": request.prompt,
                }
            ],
            temperature=request.temperature,
            max_tokens=request.max_tokens,
        )

        return ChatResponse(
            provider=self.provider_name,
            model=request.model,
            content=response.choices[0].message.content,
            input_tokens=response.usage.prompt_tokens,
            output_tokens=response.usage.completion_tokens,
            total_tokens=response.usage.total_tokens,
        )

    async def chat_stream(
        self,
        request: ChatRequest,
    ) -> AsyncIterator[str]:

        stream = await self.client.chat.completions.create(
            model=request.model,
            messages=[
                {
                    "role": "user",
                    "content": request.prompt,
                }
            ],
            temperature=request.temperature,
            max_tokens=request.max_tokens,
            stream=True,
        )

        async for chunk in stream:
            delta = chunk.choices[0].delta.content
            if delta:
                yield delta

    async def extract(
        self,
        request: ChatRequest,
        schema: Type[BaseModel],
    ):

        schema_json = json.dumps(
            schema.model_json_schema(),
            indent=2,
        )

        prompt = f"""
    Extract the information below.

    Return ONLY valid JSON.

    Schema:

    {schema_json}

    Text:

    {request.prompt}
    """

        response = await self.chat(
            ChatRequest(
                prompt=prompt,
                model=request.model,
                temperature=0,
                max_tokens=request.max_tokens,
            )
        )

        data = parse_json_response(response.content)

        return schema.model_validate(data)