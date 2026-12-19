# Semantic retrieval

The multilingual MiniLM model generates normalized 384-dimensional vectors on CPU. First use downloads model weights unless cached. No paid embedding API is required.

1. POST /documents with title and text.
2. POST /documents/{id}/index to generate vectors.
3. POST /search with query and optional limit.

Scores are cosine similarities, not probabilities. Exact search is intentional for small datasets. Pin EMBEDDING_MODEL_REVISION to a verified immutable model commit before deployment. Authentication, integration tests, token-aware chunking and retrieval evaluation remain pending. Local development only.
