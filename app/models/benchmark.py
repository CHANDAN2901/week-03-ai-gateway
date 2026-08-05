from pydantic import BaseModel


class BenchmarkResult(BaseModel):
    provider: str
    model: str

    latency: float

    content: str

    input_tokens: int | None = None
    output_tokens: int | None = None
    total_tokens: int | None = None
    cost: float | None = None

    success: bool = True

    error: str | None = None