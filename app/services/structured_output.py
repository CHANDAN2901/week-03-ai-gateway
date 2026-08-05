from typing import Type

from pydantic import BaseModel

from app.models.request import ChatRequest
from app.providers.base import parse_json_response
from app.services.llm_client import LLMClient
from app.utils.json_parser import parse_json



class StructuredOutputService:

    def __init__(self):
        self.client = LLMClient()

    async def extract(
        self,
        provider: str,
        model: str,
        text: str,
        schema: Type[BaseModel],
    ) -> BaseModel:

        schema_json = schema.model_json_schema()

        prompt = f"""
You are an information extraction system.

Your job is to convert unstructured text into structured JSON.

Rules:

- Return ONLY JSON.
- Do not explain.
- Do not use markdown.
- Every field must match the schema.
- If a value is missing, use null or an empty list.

Schema:

{schema_json}

Text:

{text}
"""

        response = await self.client.chat(
            provider=provider,
            request=ChatRequest(
                prompt=prompt,
                model=model,
                temperature=0,
            ),
        )

        try:
            data = parse_json(response.content)
            return schema.model_validate(data)

        except Exception as e:
            raise ValueError(
                f"Failed to parse structured output: {e}"
            )