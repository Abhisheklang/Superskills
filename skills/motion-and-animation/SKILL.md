---
name: motion-and-animation
description: Choose animation by purpose: feedback, continuity, hierarchy or delight, with duration, easing, performance and reduced-motion rules.
---

# Motion and Animation

Every animation serves feedback, continuity, hierarchy or delight. If none, cut it.

## Workflow

1. Frequency governs intensity: seen daily means short and subtle, seen once can be expressive.
2. Durations: press 50-100ms, hover and toggle 100-200ms, dropdown and tooltip 150-250ms, modal and drawer 250-400ms, page transition 300-500ms, hero entrance 500-800ms maximum.
3. Easing: ease-out entering, ease-in leaving, ease-in-out moving in place. Linear only for scroll-synced motion and spinners.
4. Exit faster than entrance, about 75 percent of enter duration.
5. Animate transform and opacity only. Never width, height, top, left, margin or padding.
6. Stagger lists 40-80ms apart, maximum 8-10 items, total under 500ms.
7. Reduced motion: replace spatial motion with opacity crossfade under 150ms, stop parallax and marquee, render final values.
8. Measure frame time on a mid phone profile. Jank means cut or simplify, never ship and hope.

## Output

State each animation purpose, duration, easing, reduced-motion behaviour and measured frame result.

## Avoid

- Fade-and-rise on every section. That is a template tell, not choreography.
- Bounce and elastic easing in product UI.
- Animation that delays the main job or hides content if scripts fail.
