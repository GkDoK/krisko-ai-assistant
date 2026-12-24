# Validation record

CI run #79: https://github.com/GkDoK/krisko-ai-assistant/actions/runs/50436232894

Commit: `7b2bb17ecbe87785c1d7591eb3e0f1cca492c113`.

All four jobs reported success: backend tests, PostgreSQL integration and migrations, frontend build, and Compose configuration validation.

## Remaining end-to-end checks

On a fresh disposable local environment, run `docker compose up --build -d`, wait for model initialization and API readiness, then run `python evaluation/run.py --fresh-database`. This inserts synthetic documents and requires real embeddings and Ollama inference. Do not run against a database containing user documents. The benchmark has only four cases and uses heuristic checks; it is not proof of factual accuracy or security. Record actual results before claiming model quality.

The CI result does not establish successful full container startup, production readiness or real-model accuracy.


## Real-model evaluation

Run [50437948253](https://github.com/GkDoK/krisko-ai-assistant/actions/runs/50437948253), commit `4d4368b49564cfa291ea14461061864686258eb3`, completed successfully: recall@5 = 2/2 and heuristic pass rate = 4/4. The earlier run 50437574942 passed 3/4; the Portuguese query retrieved the correct English source (cosine 0.6621) but abstained. The revised grounding prompt produced a cited factual answer, still in English. Language adherence is not measured by this benchmark. The injection case passed, but the narrow filter is not a general security guarantee. These four synthetic cases do not establish production accuracy or robustness. The next evaluation should include independent multilingual and adversarial cases.
