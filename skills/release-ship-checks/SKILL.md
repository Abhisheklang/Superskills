---
name: release-ship-checks
description: Ship releases with version, changelog, tests, CI, artefacts and rollback notes verified.
---

# Release Ship Checks

Ship releases with version, changelog, tests, CI, artefacts and rollback notes verified.

## Workflow

1. Bump version once, everywhere it appears; check drift.
2. Plain release notes: user-facing changes, no internal wording.
3. Tests and CI green before publish, never after.
4. Verify the published artefact by fresh download and install.
5. State what is live, what is draft and what needs a human step.

## Output

State what was checked, what was proven, what was fixed and what remains unproven. Label live or test, desktop or phone, and exact versions where they matter.

## Avoid

- Claiming done without inspected proof.
- Fake data, placeholder UI or invented numbers.
- Copying another product, skill or brand asset.
