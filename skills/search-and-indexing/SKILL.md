---
name: search-and-indexing
description: Build search with crawling, inverted index, ranking, snippets and non-Latin text support.
---

# Search And Indexing

Build search with crawling, inverted index, ranking, snippets and non-Latin text support.

## Workflow

1. Crawl politely: robots, delays, caps and same-origin rules.
2. Index title, headings and body with field weighting.
3. Stem words so index, indexing and indexed match; test singular and plural queries.
4. Support phrase, exclusion and camelCase splitting.
4. Snippets highlight matches without breaking HTML safety.
5. Measure relevance on real queries, not only unit tests.

## Output

Report the result, checks run and remaining limits.

## Avoid

- Skipping the checks above.
