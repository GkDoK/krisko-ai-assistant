import pytest
from fastapi import HTTPException
from app.security import require_api_key

def test_development_without_key(monkeypatch):
    monkeypatch.setenv("KRISKO_ENV", "development")
    monkeypatch.delenv("KRISKO_API_KEY", raising=False)
    require_api_key(None)

def test_production_fails_closed(monkeypatch):
    monkeypatch.setenv("KRISKO_ENV", "production")
    monkeypatch.delenv("KRISKO_API_KEY", raising=False)
    with pytest.raises(HTTPException) as exc:
        require_api_key(None)
    assert exc.value.status_code == 503

def test_key_validation(monkeypatch):
    monkeypatch.setenv("KRISKO_API_KEY", "test-only-key")
    with pytest.raises(HTTPException) as exc:
        require_api_key("wrong")
    assert exc.value.status_code == 401
    require_api_key("test-only-key")
