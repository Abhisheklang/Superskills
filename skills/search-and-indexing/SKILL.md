---
name: search-and-indexing
description: Build search with crawling, inverted index, ranking, snippets and non-Latin text support.
---

# Search And Indexing

## Workflow

1. Crawl politely: robots, delays, caps and same-origin rules.
2. Index title, headings and body with field weighting.
3. Stem words so index, indexing and indexed match; test singular and plural queries.
4. Support phrase, exclusion and camelCase splitting.
4. Snippets highlight matches without breaking HTML safety.
5. Measure relevance on user queries, not only unit tests.

## Output

Show index size, query examples with ranked results, and behaviour on non-Latin text.

## Avoid

- Substring matching sold as relevance ranking.
- Indexes that never drop deleted documents.
