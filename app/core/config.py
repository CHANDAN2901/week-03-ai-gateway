from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    """

    OPENAI_API_KEY: str
    GEMINI_API_KEY: str
    GROQ_API_KEY: str
    OPENROUTER_API_KEY: str

    GATEWAY_API_KEY: str

    APP_NAME: str = "AI Gateway"

    DEFAULT_PROVIDER: str = "openai"
    DEFAULT_MODEL: str = "gpt-4.1-mini"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()