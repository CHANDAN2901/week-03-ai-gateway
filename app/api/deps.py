from fastapi import HTTPException, Security
from fastapi.security import APIKeyHeader

from app.core.config import settings

# Tells FastAPI to look for a header called "X-API-Key" on each request.
# auto_error=False means: if it's missing, hand us None instead of crashing —
# we decide how to respond ourselves, in verify_api_key below.
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


async def verify_api_key(api_key: str | None = Security(api_key_header)) -> None:
    if api_key != settings.GATEWAY_API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing API key")
