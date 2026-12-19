# KRISKO AI Assistant

Local-first document question answering with FastAPI, PostgreSQL/pgvector, multilingual MiniLM and Ollama (Qwen 2.5 3B).

## Quick start

Install Docker with Compose v2, then run `docker compose up --build`. First startup downloads model weights and may take several minutes. Allow several GB of disk and memory. Open http://localhost:3000 for the web application or http://localhost:8000/docs for interactive API documentation.

## Example workflow

1. POST `/documents` with `{"title":"Returns policy","text":"Customers may return items within 30 days."}`.
2. POST `/documents/{id}/index` using the returned document ID.
3. POST `/search` with `{"query":"Return period?"}`.
4. POST `/ask` with `{"question":"What is the return period?"}`.

## Architecture

 ```mermaid
flowchart LR
    UI[React web UI] --> API[FastAPI]
    API --> E[MiniLM embeddings]
    E --> DB[(PostgreSQL + pgvector)]
    DB --> API
    API --> G[Evidence filtering]
    G --> L[Ollama / Qwen]
    L --> V[Citation validation]
    V --> UI
```

## Tests

Install `requirements-dev.txt` in a Python 3.12 virtual environment and run `python -m pytest -q`. Unit tests mock generation; they do not establish real model quality.

## Limitations

Development only, bound to localhost. Optional API-key protection is available for API clients; the local browser demo does not implement login. No tenant isolation. Use synthetic documents only. Citation IDs are validated but factual entailment is not guaranteed. The similarity cutoff is an uncalibrated heuristic. A real-model smoke benchmark has passed; broader evaluation and production hardening remain pending.


## Measured MVP results

[Real-model evaluation](https://github.com/GkDoK/krisko-ai-assistant/actions/runs/50438609451) and [CI](https://github.com/GkDoK/krisko-ai-assistant/actions/runs/50438609449), commit `9f01a0410781cc1f9c57752df5ca873f43141935`:

| Metric | Result |
| --- | --- |
| Heuristic factual pass rate | 9/9 (100%) |
| Recall@5 | 5/5 (100%) |
| Mean end-to-end answer latency | 4,413 ms |
| CI jobs | 4/4 passed |

The evaluation uses five synthetic documents and nine questions, including cross-language retrieval, abstention and explicit instruction overrides. These results are not production accuracy or security guarantees. One Portuguese question received a factual English answer; language adherence is diagnostic only. Latency includes fast abstentions and depends on runner hardware and model warm-up.

Reproduce with a fresh disposable Compose stack and `python3 evaluation/run.py --fresh-database`. Do not run the ingestion benchmark against a database containing real user documents. See [validation notes](docs/validation.md) for the earlier failure and remediation history.
