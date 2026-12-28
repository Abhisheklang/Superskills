---
name: custom-pickers
description: Build custom dropdowns, date, time and suggestion pickers in the app design system; never native popups.
---

# Custom Pickers

Build custom dropdowns, date, time and suggestion pickers in the app design system; never native popups.

## Workflow

1. One picker style across the form: trigger, panel, options, focus ring.
2. Support keyboard arrows, Enter, Escape, typing to filter and clear.
3. Keep panel inside viewport on phone; flip or clamp when near edges.
4. Show selected, hover, disabled and empty states clearly.
5. Never use OS or browser inbuilt select, date or time popups.

6. Use combobox/listbox ARIA roles, aria-expanded and aria-activedescendant; flip the panel above the trigger when space below is under 240px.

## Output

Report the result, checks run and remaining limits.

## Avoid

- Skipping the checks above.
