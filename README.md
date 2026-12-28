# superskills

Version 1.0.0. 33 agent skills for building, testing and shipping real products. UI, colour, copy, deep testing, backend, MCP, scraping, search, docs and release checks. No ads, no copied skills, no placeholder advice.

Each skill is one folder with a `SKILL.md`: name, description, workflow, output rules and things to avoid. Copy a folder into your agent skills directory, or read it as a checklist.

## Skills

| Skill | What it does |
|---|---|
| [beautiful-ui](skills/beautiful-ui/SKILL.md) | Design distinctive, usable interfaces with clear hierarchy, spacing, typography and states instead of templated AI layouts. |
| [colour-palettes](skills/colour-palettes/SKILL.md) | Build colour palettes with contrast ratios, light and dark pairs, accent systems and colour-blind safe checks. |
| [unslop-copy](skills/unslop-copy/SKILL.md) | Rewrite AI-sounding copy into plain human text: no hype, no filler, no sales adjectives, exact claims only. |
| [deep-repo-test](skills/deep-repo-test/SKILL.md) | Audit a repository line by line, prove issues with tests or logs, fix at source and retest the whole scope. |
| [deep-app-test](skills/deep-app-test/SKILL.md) | Test a running application deeply: every option, flow, transition, log, screenshot size and error screen. |
| [responsive-proof](skills/responsive-proof/SKILL.md) | Prove layouts are fluid at any size with inspected screenshots and zero overflow. |
| [ui-reference-study](skills/ui-reference-study/SKILL.md) | Study real products and design references, choose the strongest direction, then adapt it originally. |
| [custom-pickers](skills/custom-pickers/SKILL.md) | Build custom dropdowns, date, time and suggestion pickers in the app design system; never native popups. |
| [forms-and-validation](skills/forms-and-validation/SKILL.md) | Design forms with honest validation, field states, inline help and submit behaviour that never fakes success. |
| [empty-error-loading-states](skills/empty-error-loading-states/SKILL.md) | Design empty, error and loading states that tell the truth and give the next action. |
| [charts-and-data-viz](skills/charts-and-data-viz/SKILL.md) | Build honest charts with labelled axes, safe colours, readable legends and no misleading scales. |
| [accessibility-check](skills/accessibility-check/SKILL.md) | Check keyboard, focus, labels, contrast, motion and screen-reader behaviour before shipping UI. |
| [performance-budget](skills/performance-budget/SKILL.md) | Set and prove performance budgets for load, interaction, bundle size and frame time. |
| [bug-proof-and-fix](skills/bug-proof-and-fix/SKILL.md) | Prove a bug first, fix it at source, add a regression test and retest neighbouring paths. |
| [debugging-by-logs](skills/debugging-by-logs/SKILL.md) | Debug from logs and evidence: reproduce, narrow, instrument, verify, remove noise. |
| [security-audit](skills/security-audit/SKILL.md) | Audit auth, input, storage, secrets and permissions; prove findings privately and fix at source. |
| [auth-and-sessions](skills/auth-and-sessions/SKILL.md) | Design login, sessions, tokens, password reset and permissions without account-takeover holes. |
| [api-design-check](skills/api-design-check/SKILL.md) | Design APIs with clear resources, errors, pagination, versioning and honest status codes. |
| [database-migrations](skills/database-migrations/SKILL.md) | Plan database migrations that are reversible, tested on real data shape and safe under load. |
| [realtime-websockets](skills/realtime-websockets/SKILL.md) | Build realtime features with reconnect, ordering, backpressure and honest presence. |
| [mcp-builder](skills/mcp-builder/SKILL.md) | Build MCP servers with well-designed tools, clear schemas, safe errors and local-first transport. |
| [web-scraping-extraction](skills/web-scraping-extraction/SKILL.md) | Extract clean content from web pages with politeness, robots respect and structured output. |
| [file-parsing-to-markdown](skills/file-parsing-to-markdown/SKILL.md) | Parse PDF, DOCX, XLSX, CSV, XML, JSON and HTML files into clean markdown with honest limits. |
| [search-and-indexing](skills/search-and-indexing/SKILL.md) | Build search with crawling, inverted index, ranking, snippets and non-Latin text support. |
| [docs-and-pdf](skills/docs-and-pdf/SKILL.md) | Create and edit documents and PDFs with correct structure, metadata, links and inspected pages. |
| [presentations](skills/presentations/SKILL.md) | Build slide decks with one idea per slide, readable type, honest charts and inspected renders. |
| [readme-media](skills/readme-media/SKILL.md) | Capture README screenshots and one recording from the real running app, inspected and current. |
| [release-ship-checks](skills/release-ship-checks/SKILL.md) | Ship releases with version, changelog, tests, CI, artefacts and rollback notes verified. |
| [motion-and-animation](skills/motion-and-animation/SKILL.md) | Choose animation by purpose: feedback, continuity, hierarchy or delight, with duration, easing, performance and reduced-motion rules. |
| [scroll-effects](skills/scroll-effects/SKILL.md) | Scroll reveal, parallax, sticky headers, progress and number counters, used where they earn it and never on body copy. |
| [micro-interactions](skills/micro-interactions/SKILL.md) | Click, hover, toggle, tab, modal, toast and form micro-interactions with exact timing and keyboard equivalents. |
| [information-architecture](skills/information-architecture/SKILL.md) | Place navigation, account, settings, theme and language controls by frequency and risk, keeping front screens for the main job only. |
| [fresh-download-test](skills/fresh-download-test/SKILL.md) | Download the public artefact fresh, use it like a real developer and report every error found. |

## Rules every skill follows

- Prove before claiming. Inspected screenshots, logs and tests over opinions.
- Fix at source, then retest the whole scope.
- Plain copy. No hype, no invented numbers, no fake success.
- Responsive at any size, custom pickers, honest empty, error and loading states.
- Critical security detail stays private. Public wording stays generic.

## Validate

```bash
python3 scripts/validate.py
```

Checks every skill folder has frontmatter name matching the folder, a description, workflow, output and avoid sections.

## Licence

MIT
