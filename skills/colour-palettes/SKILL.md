---
name: colour-palettes
description: Build colour palettes with contrast ratios, light and dark pairs, accent systems and colour-blind safe checks.
---

# Colour Palettes

Build colour palettes with contrast ratios, light and dark pairs, accent systems and colour-blind safe checks.

## Workflow

1. Start from brand or content colours, not random gradients.
2. Define surface, text, muted, border, accent, success, warning and danger roles.
3. Check WCAG contrast for text and controls in light and dark modes.
4. Test deuteranopia and protanopia simulations for charts and status colours.
5. Ship tokens with names by role, never by raw colour alone.

6. Thresholds: body text contrast at least 4.5:1, large text and controls at least 3:1, in both modes. Simulate colour blindness with a deuteranopia filter tool and re-check status colours.

## Output

State what was checked, what was proven, what was fixed and what remains unproven. Label live or test, desktop or phone, and exact versions where they matter.

## Avoid

- Claiming done without inspected proof.
- Fake data, placeholder UI or invented numbers.
- Copying another product, skill or brand asset.
