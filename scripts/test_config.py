from app.core.config import settings

print("=" * 50)
print(settings.APP_NAME)
print("=" * 50)

print("OpenAI      :", settings.OPENAI_API_KEY[:10] + "...")
print("Gemini      :", settings.GEMINI_API_KEY[:10] + "...")
print("Groq        :", settings.GROQ_API_KEY[:10] + "...")
print("OpenRouter  :", settings.OPENROUTER_API_KEY[:10] + "...")

print("\nDefault Provider :", settings.DEFAULT_PROVIDER)
print("Default Model    :", settings.DEFAULT_MODEL)