import asyncio

from app.models.request import ChatRequest
from app.services.llm_client import LLMClient


async def main():
    client = LLMClient()

    request = ChatRequest(
        prompt="Explain Python in one sentence.",
        model="gpt-4.1-mini",
    )

    response = await client.chat(
        provider="openai",
        request=request,
    )

    print("\n===== RESPONSE =====")
    print(f"Provider : {response.provider}")
    print(f"Model    : {response.model}")
    print(f"Content  : {response.content}")
    print(f"Input Tokens  : {response.input_tokens}")
    print(f"Output Tokens : {response.output_tokens}")
    print(f"Total Tokens  : {response.total_tokens}")


if __name__ == "__main__":
    asyncio.run(main())