import os
import secrets
from fastapi import HTTPException, Security
from fastapi.security import APIKeyHeader

header = APIKeyHeader(name="X-API-Key", auto_error=False)

def require_api_key(key: str | None = Security(header)):
    expected = os.getenv("KRISKO_API_KEY", "")
    if os.getenv("KRISKO_ENV", "development") != "development" and not expected:
        raise HTTPException(503, "API authentication is not configured")
    if expected and (not key or not secrets.compare_digest(key.encode(), expected.encode())):
        raise HTTPException(401, "Invalid API key")
