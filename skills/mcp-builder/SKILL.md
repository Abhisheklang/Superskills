---
name: mcp-builder
description: Build MCP servers with tools, schemas, error handling and local transport.
---

# MCP Builder

## Workflow

1. One tool, one job; names and descriptions state inputs and limits.
2. Validate arguments, cap sizes and return structured errors.
3. Stdio for local tools; no open port without auth and reason.
4. Never leak secrets, paths or stack traces in tool results.
5. Test with a MCP client, not only unit calls.

## Output

List each tool with its schema, an example call and result, and the error returned for bad input.

## Avoid

- Tools that accept anything and fail silently.
- Write tools with no confirmation or audit trail.
