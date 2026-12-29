---
name: deep-app-test
description: Test a running application deeply: every option, flow, transition, log, screenshot size and error screen.
---

# Deep App Test

## Workflow

1. Run the app and click every option and sub-option, full scroll included.
2. Check server and browser console logs per screen, not only at the end.
3. Inspect screenshots at phone, tablet, desktop and intermediate sizes.
4. Record login and transitions; inspect frames, not only settled screens.
5. Report error screens as errors; a fix batch restarts the full test.

## Output

Report every flow, option and size tested with inspected screenshots, console and server log findings, and defects by severity.

## Avoid

- Testing only the happy path on desktop.
- Calling a screen done without reading its logs.
