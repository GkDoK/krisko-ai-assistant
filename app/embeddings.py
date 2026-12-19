from functools import lru_cache
from threading import Lock
import os

MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
DIMENSION = 384
_lock = Lock()

@lru_cache(maxsize=1)
def get_model():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(MODEL_NAME, device="cpu", revision=os.getenv("EMBEDDING_MODEL_REVISION", "main"), trust_remote_code=False)

def embed(texts: list[str]) -> list[list[float]]:
    if not texts:
        return []
    with _lock:
        vectors = get_model().encode(texts, batch_size=16, normalize_embeddings=True, show_progress_bar=False)
    if vectors.shape != (len(texts), DIMENSION):
        raise RuntimeError("Unexpected embedding dimensions")
    return vectors.tolist()
