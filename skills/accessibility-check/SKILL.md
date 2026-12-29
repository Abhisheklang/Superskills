---
name: accessibility-check
description: Check keyboard, focus, labels, contrast, motion and screen-reader behaviour before shipping UI.
---

# Accessibility Check

## Workflow

1. Tab through every control; focus must be visible and logical.
2. Every input, icon button and image needs an accessible name.
3. Check contrast, zoom to 200 percent and reduced-motion behaviour.
4. Announce errors and async results to assistive tech.
5. Fix at source with semantic HTML before adding ARIA.

6. Pass criteria: full keyboard path, visible focus, contrast thresholds met, 200 percent zoom without horizontal scroll, errors announced.

## Output

List each barrier found, the fix applied, and the keyboard, focus and screen-reader checks that passed.

## Avoid

- Colour alone carrying meaning.
- Focus outlines removed for looks.
