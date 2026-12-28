---
name: deep-repo-test
description: Audit a repository line by line, prove issues with tests or logs, fix at source and retest the whole scope.
---

# Deep Repo Test

Audit a repository line by line, prove issues with tests or logs, fix at source and retest the whole scope.

## Workflow

1. Map entry points, data flow, auth, storage and external calls first.
2. Read code in lanes: security, correctness, UI, build and docs.
3. Prove each issue with a failing test, log or reproduction before claiming it.
4. Fix at source, add regression tests, restart the full test after each fix batch.
5. Report proven, fixed and cleared separately; never inflate counts.

## Output

State what was checked, what was proven, what was fixed and what remains unproven. Label live or test, desktop or phone, and exact versions where they matter.

## Avoid

- Claiming done without inspected proof.
- Fake data, placeholder UI or invented numbers.
- Copying another product, skill or brand asset.
