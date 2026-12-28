---
name: empty-error-loading-states
description: Design empty, error and loading states that tell the truth and give the next action.
---

# Empty, Error and Loading States

## Workflow

1. Empty state: what is missing, why, and the one action to fill it.
2. Error state: cause, retry action, and what data is safe.
3. Loading: skeleton matching layout, no layout shift, timeout message.
4. Never show fake data, dummy rows or coming-soon placeholders.
5. Test slow network, empty account and server failure paths.

6. Loading over 10 seconds shows a timeout message with retry; never spin forever.

## Output

Report empty error loading states changes, checks run and remaining limits.

## Avoid

- Skipping empty error loading states checks.
