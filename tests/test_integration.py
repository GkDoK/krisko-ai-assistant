import os
from unittest.mock import patch
from uuid import uuid4, UUID
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import delete
from app.main import app
from app.db import engine
from app.models import Document

pytestmark = pytest.mark.skipif(os.getenv("RUN_DB_TESTS") != "1", reason="Requires migrated disposable database")

def test_ingest_index_search():
    client = TestClient(app)
    title = "Policy " + str(uuid4())
    payload = {"title": title, "text": title + ": returns within 30 days."}
    vector = [1.0] + [0.0] * 383
    doc_id = None
    try:
        response = client.post("/documents", json=payload)
        assert response.status_code == 201
        doc_id = UUID(response.json()["id"])
        assert client.post("/documents", json=payload).status_code == 409
        with patch("app.retrieval.embed", side_effect=lambda texts: [vector for _ in texts]):
            assert client.post(f"/documents/{doc_id}/index").status_code == 200
            result = client.post("/search", json={"query": title, "limit": 20})
            assert result.status_code == 200
            assert any(hit["document_id"] == str(doc_id) for hit in result.json())
    finally:
        if doc_id:
            with engine.begin() as conn:
                conn.execute(delete(Document).where(Document.id == doc_id))
