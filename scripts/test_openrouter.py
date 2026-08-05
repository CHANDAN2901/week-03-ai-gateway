import asyncio

from app.models.request import ChatRequest
from app.services.llm_client import LLMClient


async def main():
    client = LLMClient()

    request = ChatRequest(
        prompt="Explain what a transformer model is in simple words.",
        model="deepseek/deepseek-chat-v3.1",
    )

    response = await client.chat(
        provider="openrouter",
        request=request,
    )

    print("\n===== OPENROUTER RESPONSE =====")
    print(response.content)


if __name__ == "__main__":
    asyncio.run(main())