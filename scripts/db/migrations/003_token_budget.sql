-- 003: token budget of the project (rule R19), asked by /new-project.
-- NULL means "no budget": the tool only counts, never warns.
-- Read by scripts/hooks/budget.py; written by store.py set-budget.
ALTER TABLE project ADD COLUMN token_budget INTEGER CHECK (token_budget IS NULL OR token_budget > 0);
