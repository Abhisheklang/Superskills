---
name: mcp-builder
description: Build MCP servers with well-designed tools, clear schemas, safe errors and local-first transport.
---

# Mcp Builder

Build MCP servers with well-designed tools, clear schemas, safe errors and local-first transport.

## Workflow

1. One tool, one job; names and descriptions state inputs and limits.
2. Validate arguments, cap sizes and return structured errors.
3. Stdio for local tools; no open port without auth and reason.
4. Never leak secrets, paths or stack traces in tool results.
5. Test with a real MCP client, not only unit calls.

## Output

Report the result, checks run and remaining limits.

## Avoid

- Skipping the checks above.
