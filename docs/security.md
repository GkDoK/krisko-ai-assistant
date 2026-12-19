# Security and threat model

This MVP is a single-user local demo, not a multi-tenant service. Use synthetic data only.

## Controls
- API routes support an optional X-API-Key; non-development environments fail closed if no key is configured.
- Nginx limits requests per client IP and sets browser security headers. Direct localhost API access bypasses this proxy limit.
- Documents are untrusted data in the generation prompt. Citation IDs are checked, but prompt injection and hallucination remain possible.
- PostgreSQL and Ollama are not published to host ports in Compose.

## Before public deployment
- Implement user authentication, authorization and tenant isolation.
- Add TLS, secret management, distributed rate limiting, request budgets, audit logs and dependency scanning.
- Replace development credentials and configure production environment explicitly.
- Do not embed a shared API key in frontend source. The current frontend is intended for local development without a key.
- Evaluate adversarial documents and verify claim-level grounding. Never treat prompt instructions as a security boundary.
- Verify backups and restore procedures.

No production security certification is claimed.
