# Document ingestion

POST /documents accepts JSON with title and text (up to 100,000 characters). The API normalizes outer whitespace, hashes content for duplicate detection, splits text into overlapping character windows and stores document and chunks in one transaction. Duplicate content returns HTTP 409.

The vector column is nullable until embeddings are generated. Dimension 384 is an initial design choice for a small embedding model; changing model dimensions requires a migration. No external embedding provider is configured yet. This endpoint is intended for local development only; authentication, upload parsing, integration tests and retrieval are pending.
