---
name: scroll-effects
description: Scroll reveal, parallax, sticky headers, progress and number counters, used where they earn it and never on body copy.
---

# Scroll Effects

Scroll motion guides attention to new content. It never makes reading wait.

## Workflow

1. Reveal: cards, galleries and feature blocks fade plus rise 8-24px once on entry, stagger 40-80ms. One-shot, never re-fire.
2. Never scroll-reveal body copy, headings users came to read, or form fields.
3. Parallax: hero backgrounds and marketing layers only, subtle speed difference, off under 768px and in data apps.
4. Sticky header: shrink or add shadow after scrolling, hide on scroll down and return on scroll up only in long reading pages.
5. Progress bar: long articles and multi-step flows only, tied 1:1 to scroll, no easing lag.
6. Number counters: headline stats count up 1.2-1.6s once on entry; reduced motion shows final value.
7. Marquee: logo strips only, 40-60s loop, pause on hover, static under reduced motion.
8. Use intersection observation or scroll-driven CSS. No scroll hijacking, native scroll control stays.
9. Content must be visible if scripts fail. Reveal starts from visible-safe states.

## Output

State trigger, effect, duration, mobile behaviour, reduced-motion behaviour and proof content shows without scripts.

## Avoid

- Parallax in dashboards, forms or checkout.
- Reveal animations on every paragraph.
- Scroll effects that cause layout shift or horizontal overflow.
