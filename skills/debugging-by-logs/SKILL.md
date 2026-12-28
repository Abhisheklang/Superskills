---
name: debugging-by-logs
description: Debug from logs and evidence: reproduce, narrow, instrument, verify, remove noise.
---

# Debugging By Logs

Debug from logs and evidence: reproduce, narrow, instrument, verify, remove noise.

## Workflow

1. Read server, browser and build logs before guessing.
2. Narrow by time, request id, user action and first error, not last.
3. Add temporary instrumentation only where the trail goes cold.
4. Verify the fix in the same logs that showed the failure.
5. Remove debug noise; keep one useful log line if it earns its place.

## Output

State what was checked, what was proven, what was fixed and what remains unproven. Label live or test, desktop or phone, and exact versions where they matter.

## Avoid

- Claiming done without inspected proof.
- Fake data, placeholder UI or invented numbers.
- Copying another product, skill or brand asset.
