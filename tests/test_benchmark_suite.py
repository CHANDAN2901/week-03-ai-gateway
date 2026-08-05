import asyncio
import unittest
from unittest.mock import AsyncMock

from app.models.response import ChatResponse
from app.services.benchmark import BenchmarkService


class TestRunSuite(unittest.IsolatedAsyncioTestCase):

    async def test_run_suite_covers_every_prompt_model_pair_and_caps_concurrency(self):
        service = BenchmarkService()

        in_flight = 0
        max_in_flight = 0

        async def fake_chat(provider, request):
            nonlocal in_flight, max_in_flight
            in_flight += 1
            max_in_flight = max(max_in_flight, in_flight)
            await asyncio.sleep(0.01)
            in_flight -= 1
            return ChatResponse(
                provider=provider,
                model=request.model,
                content="ok",
                input_tokens=10,
                output_tokens=5,
                total_tokens=15,
            )

        service.client.chat = AsyncMock(side_effect=fake_chat)

        prompts = [("coding", "p1"), ("writing", "p2")]
        models = [("openai", "gpt-4.1-mini"), ("groq", "llama-3.3-70b-versatile")]

        results = await service.run_suite(prompts, models, max_concurrency=2)

        self.assertEqual(len(results), len(prompts) * len(models))
        self.assertLessEqual(max_in_flight, 2)
        self.assertTrue(all("category" in r and "prompt" in r for r in results))


if __name__ == "__main__":
    unittest.main()
