import asyncio
import time

from app.core.model_catalog import estimate_cost
from app.models.benchmark import BenchmarkResult
from app.models.request import ChatRequest
from app.services.llm_client import LLMClient


class BenchmarkService:

    def __init__(self):
        self.client = LLMClient()

    async def benchmark(
        self,
        provider: str,
        request: ChatRequest,
    ) -> BenchmarkResult:

        start = time.perf_counter()

        try:

            response = await self.client.chat(
                provider=provider,
                request=request,
            )

            latency = time.perf_counter() - start

            return BenchmarkResult(
                provider=response.provider,
                model=response.model,
                latency=round(latency, 3),
                content=response.content,
                input_tokens=response.input_tokens,
                output_tokens=response.output_tokens,
                total_tokens=response.total_tokens,
                cost=estimate_cost(
                    response.model,
                    response.input_tokens,
                    response.output_tokens,
                ),
            )

        except Exception as e:

            latency = time.perf_counter() - start

            return BenchmarkResult(
                provider=provider,
                model=request.model,
                latency=round(latency, 3),
                content="",
                success=False,
                error=str(e),
            )

    async def compare(
        self,
        requests: list[tuple[str, ChatRequest]],
    ) -> list[BenchmarkResult]:

        tasks = [
            self.benchmark(provider, request)
            for provider, request in requests
        ]

        results = await asyncio.gather(*tasks)

        return results

    async def run_suite(
        self,
        prompts: list[tuple[str, str]],
        models: list[tuple[str, str]],
        max_concurrency: int = 5,
    ) -> list[dict]:

        semaphore = asyncio.Semaphore(max_concurrency)

        async def run_one(category: str, prompt_text: str, provider: str, model: str) -> dict:
            async with semaphore:
                request = ChatRequest(prompt=prompt_text, model=model)
                result = await self.benchmark(provider, request)
                return {"category": category, "prompt": prompt_text, **result.model_dump()}

        tasks = [
            run_one(category, prompt_text, provider, model)
            for category, prompt_text in prompts
            for provider, model in models
        ]

        return await asyncio.gather(*tasks)