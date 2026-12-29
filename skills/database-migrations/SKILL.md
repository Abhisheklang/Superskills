---
name: database-migrations
description: Plan database migrations that are reversible, checked against production-shaped data.
---

# Database Migrations

## Workflow

1. Write forward and rollback steps; test both on a copy.
2. Backfill in batches; never lock a hot table for a full rewrite.
3. Add indexes concurrently where the database supports it.
4. Keep old and new code compatible during rolling deploys.
5. Verify counts, constraints and orphan rows after migration.

## Output

Show the forward and reverse migration, row counts before and after, and the check on production-shaped data.

## Avoid

- Destructive column drops in the same release as the code change.
- Migrations tested only on an empty database.
