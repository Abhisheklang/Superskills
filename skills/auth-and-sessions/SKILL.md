---
name: auth-and-sessions
description: Design login, sessions, tokens, password reset and permissions without account-takeover holes.
---

# Auth and Sessions

## Workflow

1. Hash passwords with a modern KDF; never store or log plaintext.
2. Sessions: httpOnly, SameSite, expiry, rotation on login and privilege change.
3. Reset tokens are single-use, short-lived and bound to the account.
4. Rate-limit login and reset; generic errors, no account enumeration.
5. Protect cookie-authenticated writes against CSRF with SameSite plus a token where needed.
6. Check every route for authentication and authorisation separately.

## Output

State the session lifetime, token storage, reset flow and permission checks, with the account-takeover paths tested.

## Avoid

- Tokens in local storage for session auth.
- Reset links that never expire or can be reused.
