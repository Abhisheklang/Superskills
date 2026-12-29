---
name: web-scraping-extraction
description: Extract clean content from web pages with politeness, robots respect and structured output.
---

# Web Scraping Extraction

## Workflow

1. Fetch HTML first; render JavaScript only when content is thin.
2. Remove navigation, banners and boilerplate; keep title, links and main text.
3. Respect robots, rate limits and site terms; identify the client.
4. Return structured fields against a schema when asked.
5. Match skipped boilerplate tags by name and depth; a skip counter that never closes eats the page.
6. Report fetch engine, warnings and token or size receipt.

## Output

Show the extracted output against the source page, request rate used and robots rules followed.

## Avoid

- Hammering a site with parallel requests.
- Returning navigation and ads as content.
