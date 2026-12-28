---
name: api-design-check
description: Design APIs with clear resources, errors, pagination, versioning and honest status codes.
---

# Api Design Check

Design APIs with clear resources, errors, pagination, versioning and honest status codes.

## Workflow

1. One resource model, consistent naming, no verb soup in paths.
2. Errors carry code, message and request id; never stack traces.
3. Pagination, filtering and sorting are bounded and documented.
4. Validate input shape and size; refuse unknown fields where safety matters.
5. OpenAPI or docs must match routes exactly; test the drift.

## Output

State what was checked, what was proven, what was fixed and what remains unproven. Label live or test, desktop or phone, and exact versions where they matter.

## Avoid

- Claiming done without inspected proof.
- Fake data, placeholder UI or invented numbers.
- Copying another product, skill or brand asset.
