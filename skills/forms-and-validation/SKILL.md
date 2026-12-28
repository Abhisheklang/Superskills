---
name: forms-and-validation
description: Design forms with clear validation, field states, inline help and submit behaviour that shows success only after the server confirms.
---

# Forms And Validation

Design forms with clear validation, field states, inline help and submit behaviour that shows success only after the server confirms.

## Workflow

1. Label every field; placeholder is never the label.
2. Validate on blur and submit; show the exact fix beside the field.
3. Disable submit only with a visible reason; show progress while sending.
4. Preserve user input after errors; never clear a failed form.
5. Success means server confirmation, not a button click.

6. On failed submit, move focus to the first invalid field and summarise errors at the top for screen readers.

## Output

Report the result, checks run and remaining limits.

## Avoid

- Skipping the checks above.
