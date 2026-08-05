from app.core.models import (
    Provider,
    OpenAIModels,
    GeminiModels,
    GroqModels,
    OpenRouterModels,
)

MODEL_CATALOG = {
    Provider.OPENAI: list(OpenAIModels),
    Provider.GEMINI: list(GeminiModels),
    Provider.GROQ: list(GroqModels),
    Provider.OPENROUTER: list(OpenRouterModels),
}

# USD per 1M tokens: (input_price, output_price). Verify against provider pricing pages
# before relying on this for real spend tracking — rates change without notice.
MODEL_PRICING: dict[str, tuple[float, float]] = {
    OpenAIModels.GPT_4_1: (2.00, 8.00),
    OpenAIModels.GPT_4_1_MINI: (0.40, 1.60),
    GeminiModels.GEMINI_FLASH: (0.30, 2.50),
    GeminiModels.GEMINI_PRO: (1.25, 10.00),
    GroqModels.LLAMA_3_3_70B: (0.59, 0.79),
    GroqModels.LLAMA_3_1_8B: (0.05, 0.08),
    GroqModels.GPT_OSS_120B: (0.15, 0.75),
    OpenRouterModels.DEEPSEEK_CHAT: (0.0, 0.0),
    OpenRouterModels.QWEN_3: (0.0, 0.0),
    OpenRouterModels.GEMMA_3: (0.0, 0.0),
}


# The 5 provider/model pairs used for /compare and the benchmark suite.
# One source of truth so both stay in sync when a model changes.
COMPARISON_MODELS: list[tuple[str, str]] = [
    ("openai", OpenAIModels.GPT_4_1_MINI),
    ("groq", GroqModels.LLAMA_3_3_70B),
    ("groq", GroqModels.LLAMA_3_1_8B),
    ("groq", GroqModels.GPT_OSS_120B),
    ("openrouter", OpenRouterModels.DEEPSEEK_CHAT),
]


def estimate_cost(
    model: str,
    input_tokens: int | None,
    output_tokens: int | None,
) -> float | None:
    pricing = MODEL_PRICING.get(model)

    if pricing is None or input_tokens is None or output_tokens is None:
        return None

    input_price, output_price = pricing

    return round(
        (input_tokens * input_price + output_tokens * output_price) / 1_000_000,
        6,
    )