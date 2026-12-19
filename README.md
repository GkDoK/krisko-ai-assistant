# KRISKO AI Assistant

Local-first document question answering with FastAPI, PostgreSQL/pgvector, multilingual MiniLM and Ollama (Qwen 2.5 3B).

## Quick start

Install Docker with Compose v2, then run `docker compose up --build`. First startup downloads model weights and may take several minutes. Allow several GB of disk and memory. Open http://localhost:8000/docs for interactive API documentation.

## Example workflow

1. POST `/documents` with `{"title":"Returns policy","text":"Customers may return items within 30 days."}`.
2. POST `/documents/{id}/index` using the returned document ID.
3. POST `/search` with `{"query":"Return period?"}`.
4. POST `/ask` with `{"question":"What is the return period?"}`.

## Architecture

Client -> FastAPI -> MiniLM embeddings -> PostgreSQL/pgvector -> Ollama -> answer and source excerpts.

## Tests

Install `requirements-dev.txt` in a Python 3.12 virtual environment and run `python -m pytest -q`. Unit tests mock generation; they do not establish real model quality.

## Limitations

Development only, bound to localhost. No authentication or tenant isolation yet. Use synthetic documents only. Citation IDs are validated but factual entailment is not guaranteed. The similarity cutoff is an uncalibrated heuristic. End-to-end validation and production hardening are pending.
