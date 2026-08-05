# Week 3 — API Keys + Multi-Model Engineering

| Day | Task | Status |
|-----|------|--------|
| D1 | Get API keys (OpenAI, Gemini, Groq, OpenRouter), store in `.env` | ✅ done |
| D2 | Unified `LLMClient.chat()` wrapper across providers | ✅ done |
| D3 | 3 structured extractors (invoice, resume, sentiment) + `POST /v1/extract` | ✅ done |
| D4 | 50-prompt benchmark (5 categories), persisted to `data/benchmark_results.json` | ✅ done |
| D5a | Streaming `/chat` endpoint (`?stream=true`) | ✅ done |
| D5b | Auth via `X-API-Key` header (`app/api/deps.py`) | ✅ done |
| D6 | Cost/latency dashboard (`/static/dashboard.html`) | ✅ done |
| D7 | Push to GitHub (done) + publish benchmark post (drafted, not yet posted) | 🟡 mostly done |

## Known open gaps (not blocking, documented on purpose)
- No Railway deployment — app only runs locally.
- Invoice extraction is text-only, not image→data as the original spec describes (no vision input in this project).
- Quality scores (1-5) skipped — needs a real LLM-judge, out of scope for Week 3.
- Benchmark results saved to a local JSON file, not Supabase (Supabase isn't set up in this project).

Update this file as each item is finished.
