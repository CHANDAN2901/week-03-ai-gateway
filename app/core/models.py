from enum import Enum


class Provider(str, Enum):
    OPENAI = "openai"
    GEMINI = "gemini"
    GROQ = "groq"
    OPENROUTER = "openrouter"


class OpenAIModels(str, Enum):
    GPT_4_1 = "gpt-4.1"
    GPT_4_1_MINI = "gpt-4.1-mini"


class GeminiModels(str, Enum):
    GEMINI_FLASH = "gemini-2.5-flash"
    GEMINI_PRO = "gemini-2.5-pro"


class GroqModels(str, Enum):
    LLAMA_3_3_70B = "llama-3.3-70b-versatile"
    LLAMA_3_1_8B = "llama-3.1-8b-instant"
    GPT_OSS_120B = "openai/gpt-oss-120b"


class OpenRouterModels(str, Enum):
    DEEPSEEK_CHAT = "deepseek/deepseek-chat-v3.1:free"
    QWEN_3 = "qwen/qwen3-235b-a22b:free"
    GEMMA_3 = "google/gemma-3-27b-it:free"