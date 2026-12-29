---
name: api-design-check
description: Design APIs with clear resources, errors, pagination, versioning and clear status codes.
---

# API Design Check

## Workflow

1. One resource model, consistent naming, no verb soup in paths.
2. Errors carry code, message and request id; never stack traces.
3. Pagination, filtering and sorting are bounded and documented.
4. Validate input shape and size; refuse unknown fields where safety matters.
5. OpenAPI or docs must match routes exactly; test the drift.

## Output

Show the resource map, status codes, error shape and pagination contract, with example requests and responses.

## Avoid

- 200 responses carrying error bodies.
- Breaking field changes without a version bump.
