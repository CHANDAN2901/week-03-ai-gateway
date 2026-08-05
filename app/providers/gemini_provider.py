import json
from typing import Type

from google import genai
from google.genai import types
from pydantic import BaseModel

from app.core.config import settings
from app.models.request import ChatRequest
from app.models.response import ChatResponse
from app.providers.base import BaseProvider, parse_json_response


class GeminiProvider(BaseProvider):

    def __init__(self):
        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

    async def chat(
        self,
        request: ChatRequest,
    ) -> ChatResponse:

        response = await self.client.aio.models.generate_content(
            model=request.model,
            contents=request.prompt,
            config=types.GenerateContentConfig(
                temperature=request.temperature,
                max_output_tokens=request.max_tokens,
                system_instruction=request.system_prompt,
            ),
        )

        return ChatResponse(
            provider="gemini",
            model=request.model,
            content=response.text,
        )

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