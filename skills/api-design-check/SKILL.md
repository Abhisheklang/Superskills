---
name: api-design-check
description: Design APIs with clear resources, errors, pagination, versioning and clear status codes.
---

# Api Design Check

Design APIs with clear resources, errors, pagination, versioning and clear status codes.

## Workflow

1. One resource model, consistent naming, no verb soup in paths.
2. Errors carry code, message and request id; never stack traces.
3. Pagination, filtering and sorting are bounded and documented.
4. Validate input shape and size; refuse unknown fields where safety matters.
5. OpenAPI or docs must match routes exactly; test the drift.

## Output

Report the result, checks run and remaining limits.

## Avoid

- Skipping the checks above.
