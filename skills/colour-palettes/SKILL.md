---
name: colour-palettes
description: Build colour palettes with contrast ratios, light and dark pairs, accent systems and colour-blind safe checks.
---

# Colour Palettes

## Workflow

1. Start from brand or content colours, not random gradients.
2. Define surface, text, muted, border, accent, success, warning and danger roles.
3. Check WCAG contrast for text and controls in light and dark modes.
4. Test deuteranopia and protanopia simulations for charts and status colours.
5. Ship tokens with names by role, never by raw colour alone.

6. Thresholds: body text contrast at least 4.5:1, large text and controls at least 3:1, in both modes. Simulate colour blindness with a deuteranopia filter tool and re-check status colours.

## Output

Give each colour with its role, light and dark values, contrast ratios and colour-blind simulation result.

## Avoid

- Accent colours that fail contrast on their background.
- Palettes with no defined role per colour.
