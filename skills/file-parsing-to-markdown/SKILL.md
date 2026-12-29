---
name: file-parsing-to-markdown
description: Parse PDF, DOCX, XLSX, CSV, XML, JSON and HTML files into clean markdown with stated limits.
---

# File Parsing to Markdown

## Workflow

1. Detect format by content, not only extension.
2. Keep headings, tables and lists; drop headers, footers and page numbers.
3. Cap file size and page count; report truncation.
4. OCR only when needed and say which provider read it.
5. Never invent text for unreadable pages; mark them unreadable.

## Output

Show input and output side by side for each format, with tables, images and limits stated.

## Avoid

- Silent truncation of long documents.
- Dropping tables or footnotes without saying so.
