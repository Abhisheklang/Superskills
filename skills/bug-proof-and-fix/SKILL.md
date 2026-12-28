---
name: bug-proof-and-fix
description: Prove a bug first, fix it at source, add a regression test and retest neighbouring paths.
---

# Bug Proof And Fix

Prove a bug first, fix it at source, add a regression test and retest neighbouring paths.

## Workflow

1. Reproduce with exact steps, input, expected and actual result.
2. Find root cause in code; a surface patch is not a fix.
3. Add a regression test that fails before and passes after.
4. Retest neighbouring flows that share the changed code.
5. Report proof, fix and remaining risk plainly.

## Output

Report the result, checks run and remaining limits.

## Avoid

- Skipping the checks above.
