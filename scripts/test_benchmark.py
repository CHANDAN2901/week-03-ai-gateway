import asyncio

from app.models.request import ChatRequest
from app.services.benchmark import BenchmarkService


async def main():

    benchmark = BenchmarkService()

    request = ChatRequest(
        prompt="Explain Retrieval Augmented Generation in one paragraph.",
        model="gpt-4.1-mini",
    )

    result = await benchmark.benchmark(
        provider="openai",
        request=request,
    )

    print("\n===== BENCHMARK =====")

    print(f"Provider : {result.provider}")
    print(f"Model    : {result.model}")
    print(f"Latency  : {result.latency:.2f}s")
    print(f"Success  : {result.success}")

    if result.success:
        print(f"Input Tokens  : {result.input_tokens}")
        print(f"Output Tokens : {result.output_tokens}")
        print(f"Total Tokens  : {result.total_tokens}")
        print("\nResponse:\n")
        print(result.content)
    else:
        print(result.error)


if __name__ == "__main__":
    asyncio.run(main())