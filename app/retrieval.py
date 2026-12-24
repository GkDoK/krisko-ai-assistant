import uuid
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db import engine
from app.models import Chunk, Document
from app.embeddings import embed

router = APIRouter(tags=["retrieval"])

class SearchInput(BaseModel):
    query: str = Field(min_length=1, max_length=2000)
    limit: int = Field(default=5, ge=1, le=20)

class SearchHit(BaseModel):
    document_id: uuid.UUID
    title: str
    position: int
    content: str
    score: float

@router.post("/documents/{document_id}/index")
def index_document(document_id: uuid.UUID):
    with Session(engine) as session:
        if session.get(Document, document_id) is None:
            raise HTTPException(404, "Document not found")
        chunks = session.scalars(select(Chunk).where(Chunk.document_id == document_id).order_by(Chunk.position)).all()
        for start in range(0, len(chunks), 16):
            batch = chunks[start:start + 16]
            vectors = embed([chunk.content for chunk in batch])
            for chunk, vector in zip(batch, vectors, strict=True):
                chunk.embedding = vector
        session.commit()
        return {"indexed_chunks": len(chunks)}

@router.post("/search", response_model=list[SearchHit])
def search(payload: SearchInput):
    query = payload.query.strip()
    if not query:
        raise HTTPException(422, "Query must not be blank")
    vector = embed([query])[0]
    distance = Chunk.embedding.cosine_distance(vector)
    stmt = (select(Chunk, Document.title, distance.label("distance"))
            .join(Document, Document.id == Chunk.document_id)
            .where(Chunk.embedding.is_not(None))
            .order_by(distance, Chunk.id).limit(payload.limit))
    with Session(engine) as session:
        return [SearchHit(document_id=chunk.document_id, title=title, position=chunk.position, content=chunk.content, score=1.0-float(dist)) for chunk, title, dist in session.execute(stmt)]
