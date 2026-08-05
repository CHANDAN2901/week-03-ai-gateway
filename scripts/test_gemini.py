import asyncio

from app.models.request import ChatRequest
from app.services.llm_client import LLMClient


async def main():
    client = LLMClient()

    request = ChatRequest(
        prompt="What is Retrieval-Augmented Generation in one paragraph?",
        model="gemini-2.5-flash",
    )

    response = await client.chat(
        provider="gemini",
        request=request,
    )

    print(response.content)


if __name__ == "__main__":
    asyncio.run(main())