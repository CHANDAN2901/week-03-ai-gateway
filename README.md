# AI Gateway — Week 3

A single FastAPI service that talks to 4 LLM providers (OpenAI, Gemini, Groq, OpenRouter)
through one unified interface, with structured-output extractors, a multi-model
benchmark, streaming chat, and a cost/latency dashboard.

## Setup

```bash
uv sync
cp .env.example .env   # fill in your API keys + a random GATEWAY_API_KEY
uv run uvicorn app.main:app --reload --port 8000
```

Every `/v1/*` route requires an `X-API-Key` header matching `GATEWAY_API_KEY` from your `.env`.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/v1/chat?provider=openai` | Single chat call. Add `&stream=true` for a streamed response. |
| POST | `/v1/extract` | Structured extraction — `{"type": "invoice"\|"resume"\|"sentiment", provider, model, text}`. |
| POST | `/v1/compare` | Runs one prompt against 5 provider/model pairs concurrently, with cost + latency. |
| POST | `/v1/benchmark/run?limit=N` | Runs the 50-prompt / 5-category benchmark suite (or first N prompts) and saves results. |
| GET | `/v1/benchmark` | Reads back the saved benchmark results. |
| GET | `/v1/providers` | Lists available providers. |

Interactive docs: `http://127.0.0.1:8000/docs`

## Reproducing the benchmark

```bash
curl -X POST -H "X-API-Key: $GATEWAY_API_KEY" \
  "http://127.0.0.1:8000/v1/benchmark/run"
```

This runs all 50 prompts (`app/data/benchmark_prompts.py`) across 5 models and
writes `data/benchmark_results.json`. Then open `http://127.0.0.1:8000/static/dashboard.html`
to view cost/latency charts and the full results table (enter your `GATEWAY_API_KEY` when prompted).

Pass `?limit=5` to run a cheap smoke-test subset instead of the full 250-call sweep.

## Project layout

- `app/providers/` — one class per provider, all implementing the same `chat()`/`extract()` interface.
- `app/services/llm_client.py` — dispatches to the right provider by name.
- `app/services/benchmark.py` — runs single comparisons and the full benchmark suite.
- `app/extractors/` — Pydantic-schema-based structured extraction (invoice, resume, sentiment).
- `app/core/model_catalog.py` — model list + per-model USD/1M-token pricing used for cost estimates.
- `app/static/dashboard.html` — client-side cost/latency dashboard, reads `/v1/benchmark`.
- `tests/` — a couple of targeted unit tests for the benchmark concurrency cap and streaming logic.

## Tests

```bash
uv run python -m unittest discover tests
```
