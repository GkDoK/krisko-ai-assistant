from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from app.db import engine
from app.documents import router as documents_router
from app.retrieval import router as retrieval_router
from app.rag import router as rag_router

app = FastAPI(title="KRISKO AI Assistant", version="0.1.0")
app.include_router(documents_router)
app.include_router(retrieval_router)
app.include_router(rag_router)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/ready")
def ready():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except SQLAlchemyError:
        raise HTTPException(status_code=503, detail="Database unavailable")
    return {"status": "ready"}
