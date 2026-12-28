---
name: database-migrations
description: Plan database migrations that are reversible, tested on real data shape and safe under load.
---

# Database Migrations

Plan database migrations that are reversible, tested on real data shape and safe under load.

## Workflow

1. Write forward and rollback steps; test both on a copy.
2. Backfill in batches; never lock a hot table for a full rewrite.
3. Add indexes concurrently where the database supports it.
4. Keep old and new code compatible during rolling deploys.
5. Verify counts, constraints and orphan rows after migration.

## Output

Report the result, checks run and remaining limits.

## Avoid

- Skipping the checks above.
