import asyncio

from app.models.request import ChatRequest
from app.services.benchmark import BenchmarkService


async def main():

    benchmark = BenchmarkService()

    prompt = (
        "Explain Retrieval-Augmented Generation "
        "in two short paragraphs."
    )

    requests = [

        (
            "openai",
            ChatRequest(
                prompt=prompt,
                model="gpt-4.1-mini",
            ),
        ),

        # (
        #     "gemini",
        #     ChatRequest(
        #         prompt=prompt,
        #         model="gemini-2.5-flash",
        #     ),
        # ),

        (
            "groq",
            ChatRequest(
                prompt=prompt,
                model="llama-3.3-70b-versatile",
            ),
        ),

        (
            "openrouter",
            ChatRequest(
                prompt=prompt,
                model="deepseek/deepseek-chat-v3.1:free",
            ),
        ),

    ]

    results = await benchmark.compare(requests)

    print("\n" + "=" * 90)
    print(
        f"{'Provider':<12}"
        f"{'Latency':<12}"
        f"{'Tokens':<12}"
        f"{'Success':<10}"
    )
    print("=" * 90)

    for result in results:

        print(
            f"{result.provider:<12}"
            f"{result.latency:<12}"
            f"{str(result.total_tokens):<12}"
            f"{str(result.success):<10}"
        )

    print("=" * 90)

    print("\n\n===== RESPONSES =====\n")

    for result in results:

        print(f"\n[{result.provider.upper()}]")
        print(result.content[:300])
        print("-" * 80)


if __name__ == "__main__":
    asyncio.run(main())