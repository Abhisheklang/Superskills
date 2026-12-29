---
name: release-ship-checks
description: Ship releases with version, changelog, tests, CI, artefacts and rollback notes verified.
---

# Release Ship Checks

## Workflow

1. Bump version once, everywhere it appears; check drift.
2. Release notes: user-facing changes, no internal wording.
3. Tests and CI green before publish, never after.
4. Verify the published artefact by fresh download and install.
5. State what is live, what is draft and what needs a human step.

## Output

State version, changelog entry, CI result, artefacts published and the rollback step.

## Avoid

- Tagging before CI finishes.
- Release notes that promise unshipped features.
