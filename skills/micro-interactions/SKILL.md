---
name: micro-interactions
description: Click, hover, toggle, tab, modal, toast and form micro-interactions with exact timing and keyboard equivalents.
---

# Micro Interactions

Small feedback that confirms the system heard the user.

## Workflow

1. Button press: scale 0.97-0.98 or translate down 1px, 50-100ms, colour shift on hover 150ms. Loading state on submit, never double submit.
2. Card hover: lift 2-4px plus shadow, 180ms ease-out; press drops back in 60ms. No hover-only information, touch has no hover.
3. Toggle: thumb slides 200ms ease-out, track colour changes with it, state readable without colour alone.
4. Checkbox and radio: tick draws or fades in 120-180ms, focus ring always visible.
5. Dropdown and picker: fade plus rise 4-8px, 150-250ms, exit faster, keyboard arrows and Escape work.
6. Modal: backdrop fade 200ms, panel scale 0.95 to 1 plus rise, 250-350ms; drawer slides from its anchored edge.
7. Tabs: underline or pill slides to the active tab 200ms, content crossfades 150ms, direction matches tab order.
8. Form error: field border and message appear, focus moves to first error. Shake once maximum, never under reduced motion.
9. Toast: slide plus fade in 250ms, auto-dismiss with pause on hover, action button keyboard reachable.
10. Success: check draw or brief scale once. Confetti only for rare milestones, never routine saves.

## Output

State trigger, feedback, duration, keyboard equivalent and reduced-motion behaviour per interaction.

## Avoid

- Ripple, bounce or pulse on every control.
- Hover effects with no focus equivalent.
- Feedback slower than the action it confirms.
