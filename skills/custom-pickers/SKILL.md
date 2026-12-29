---
name: custom-pickers
description: Build custom dropdowns, date, time and suggestion pickers in the app design system; never native popups.
---

# Custom Pickers

## Workflow

1. One picker style across the form: trigger, panel, options, focus ring.
2. Support keyboard arrows, Enter, Escape, typing to filter and clear.
3. Keep panel inside viewport on phone; flip or clamp when near edges.
4. Show selected, hover, disabled and empty states clearly.
5. Never use OS or browser inbuilt select, date or time popups.

6. Use combobox/listbox ARIA roles, aria-expanded and aria-activedescendant; flip the panel above the trigger when space below is under 240px.

## Output

Show the picker closed, open, keyboard-navigated and on a narrow screen, in the app design system.

## Avoid

- Native select or date popups anywhere in the form.
- Pickers that trap focus or hide the selected value.
