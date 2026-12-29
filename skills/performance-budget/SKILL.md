---
name: performance-budget
description: Set and prove performance budgets for load, interaction, bundle size and frame time.
---

# Performance Budget

## Workflow

1. Measure before optimising: load, largest paint, interaction and scroll frames.
2. Set budgets per page and fail the build when they break.
3. Cut images, fonts and scripts before micro-optimising code.
4. Test on throttled network and a mid phone profile, not only desktop.
5. Report median and p95, never one lucky run.

## Output

Give the budget per metric, measured values before and after, and the device and network used.

## Avoid

- Lab scores reported as real-user performance.
- Budgets with no failing check when they are exceeded.
