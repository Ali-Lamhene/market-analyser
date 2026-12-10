-- 002: readable label of each figure key, in the project's language.
-- Written once per key (add-key) before its first value; the page shows the
-- label, never the technical key.
CREATE TABLE keys (
    key     TEXT PRIMARY KEY,
    label   TEXT NOT NULL,
    module  TEXT,
    help    TEXT NOT NULL DEFAULT '',   -- short plain-language explanation
    created TEXT NOT NULL,
    updated TEXT NOT NULL
);
