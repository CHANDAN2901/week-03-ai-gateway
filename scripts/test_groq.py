import asyncio

from app.models.request import ChatRequest
from app.services.llm_client import LLMClient


async def main():
    client = LLMClient()

    request = ChatRequest(
        prompt="Explain Python decorators in simple terms.",
        model="llama-3.3-70b-versatile",
    )

    response = await client.chat(
        provider="groq",
        request=request,
    )

    print("\n===== GROQ RESPONSE =====")
    print(response.content)


if __name__ == "__main__":
    asyncio.run(main())