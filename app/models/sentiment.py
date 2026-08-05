from pydantic import BaseModel, Field


class Sentiment(BaseModel):
    sentiment: str = Field(description="positive, negative, or neutral")
    confidence: float = Field(description="Confidence score between 0 and 1")
    phrases: list[str] = Field(description="Key phrases supporting the sentiment")
