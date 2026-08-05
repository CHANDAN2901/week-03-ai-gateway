import json
from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse

from app.api.deps import verify_api_key
from app.models.invoice import Invoice
from app.models.request import ChatRequest, ExtractRequest
from app.models.resume import Resume
from app.models.sentiment import Sentiment
from app.services.llm_client import LLMClient
from app.providers import PROVIDERS

from app.core.model_catalog import COMPARISON_MODELS
from app.data.benchmark_prompts import BENCHMARK_PROMPTS
from app.services.benchmark import BenchmarkService
from app.services.structured_output import StructuredOutputService

benchmark = BenchmarkService()
structured_output = StructuredOutputService()

EXTRACT_SCHEMAS = {
    "invoice": Invoice,
    "resume": Resume,
    "sentiment": Sentiment,
}

BENCHMARK_RESULTS_FILE = Path("data/benchmark_results.json")

router = APIRouter(
    prefix="/v1",
    tags=["LLM"],
    dependencies=[Depends(verify_api_key)],
)

client = LLMClient()


@router.post("/chat")
async def chat(
    provider: str,
    request: ChatRequest,
    stream: bool = False,
):
    if provider not in PROVIDERS:
        raise HTTPException(status_code=400, detail=f"Unsupported provider: {provider}")

    if stream:
        return StreamingResponse(
            client.chat_stream(provider=provider, request=request),
            media_type="text/plain",
        )

    return await client.chat(
        provider=provider,
        request=request,
    )


@router.get("/providers")
async def providers():
    return {
        "providers": list(PROVIDERS.keys())
    }


@router.post("/extract")
async def extract(request: ExtractRequest):
    schema = EXTRACT_SCHEMAS[request.type]

    return await structured_output.extract(
        provider=request.provider,
        model=request.model,
        text=request.text,
        schema=schema,
    )


@router.post("/compare")
async def compare(request: ChatRequest):

    requests = [
        (provider, request.model_copy(update={"model": model}))
        for provider, model in COMPARISON_MODELS
    ]

    return await benchmark.compare(requests)


@router.post("/benchmark/run")
async def run_benchmark(limit: int | None = None):
    prompts = BENCHMARK_PROMPTS[:limit] if limit else BENCHMARK_PROMPTS

    results = await benchmark.run_suite(prompts, COMPARISON_MODELS)

    BENCHMARK_RESULTS_FILE.parent.mkdir(exist_ok=True)
    BENCHMARK_RESULTS_FILE.write_text(json.dumps(results, indent=2))

    return {"ran": len(results), "saved_to": str(BENCHMARK_RESULTS_FILE)}


@router.get("/benchmark")
async def get_benchmark():
    if not BENCHMARK_RESULTS_FILE.exists():
        return {"results": []}

    return {"results": json.loads(BENCHMARK_RESULTS_FILE.read_text())}