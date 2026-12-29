---
name: debugging-by-logs
description: Debug from logs and evidence: reproduce, narrow, instrument, verify, remove noise.
---

# Debugging By Logs

## Workflow

1. Read server, browser and build logs before guessing.
2. Narrow by time, request id, user action and first error, not last.
3. Add temporary instrumentation only where the trail goes cold.
4. Verify the fix in the same logs that showed the failure.
5. Remove debug noise; keep one useful log line if it earns its place.

## Output

State the reproduction, the log evidence that narrowed the cause, the fix and the clean run after it.

## Avoid

- Guessing fixes without a reproduction.
- Leaving debug logging in the shipped code.
