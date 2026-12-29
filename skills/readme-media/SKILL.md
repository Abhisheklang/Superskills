---
name: readme-media
description: Capture README screenshots and one recording from the running app, inspected and current.
---

# README Media

## Workflow

1. Recapture after any UI change; shared element change means recapture all.
2. Ship 4-6 same-size screenshots and one compressed recording.
3. Media near the front; remove redundant watch-the-recording text.
4. Inspect every capture; never ship stale or error screens.
5. Full evidence sets stay local, outside the pushed tree.

6. For non-app repos, media means a usage capture: terminal run, output file or rendered document, inspected the same way.

## Output

List each capture, the screen it shows, its size, and confirm it matches the current build.

## Avoid

- Stale screenshots after a UI change.
- Full evidence sets committed to the repo.
