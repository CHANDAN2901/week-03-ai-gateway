from pydantic import BaseModel


class ChatResponse(BaseModel):
    """
    Standard response returned by every provider.
    """

    provider: str

    model: str

    content: str

    input_tokens: int | None = None

    output_tokens: int | None = None

    total_tokens: int | None = None