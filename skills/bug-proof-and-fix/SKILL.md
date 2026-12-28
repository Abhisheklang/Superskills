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

State what was checked, what was proven, what was fixed and what remains unproven. Label live or test, desktop or phone, and exact versions where they matter.

## Avoid

- Claiming done without inspected proof.
- Fake data, placeholder UI or invented numbers.
- Copying another product, skill or brand asset.
