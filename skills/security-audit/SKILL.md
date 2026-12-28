---
name: security-audit
description: Audit auth, input, storage, secrets and permissions; prove findings privately and fix at source.
---

# Security Audit

Audit auth, input, storage, secrets and permissions; prove findings privately and fix at source.

## Workflow

1. Map trust boundaries: user, admin, API keys, files and webhooks.
2. Check injection, XSS, CSRF, SSRF, path traversal and broken access control.
3. Secrets live in environment or vault, never code, logs or README.
4. Prove findings on a copy; critical detail stays private, public wording generic.
5. Retest every fixed path and its neighbours.

## Output

Report the result, checks run and remaining limits.

## Avoid

- Skipping the checks above.
