import hashlib
import uuid
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.db import engine
from app.models import Document, Chunk
from app.chunking import split_text

router = APIRouter(prefix="/documents", tags=["documents"])

class DocumentInput(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    text: str = Field(min_length=1, max_length=100_000)

class DocumentResult(BaseModel):
    id: uuid.UUID
    chunks: int

@router.post("", status_code=201, response_model=DocumentResult)
def ingest(payload: DocumentInput):
    content = payload.text.strip()
    if not content or not payload.title.strip():
        raise HTTPException(422, "Title and text must not be blank")
    parts = split_text(content)
    with Session(engine) as session:
        doc = Document(title=payload.title.strip(), content_hash=hashlib.sha256(content.encode()).hexdigest())
        try:
            session.add(doc)
            session.flush()
            doc_id = doc.id
            session.add_all([Chunk(document_id=doc_id, position=i, content=part) for i, part in enumerate(parts)])
            session.commit()
        except IntegrityError as exc:
            session.rollback()
            raise HTTPException(409, "Document conflicts with existing data") from exc
    return DocumentResult(id=doc_id, chunks=len(parts))
