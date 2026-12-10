-- 001: first structure of a project base (projects/<project>/project.db).
-- Applied by scripts/db/store.py, the only writer. Never edit a migration
-- once it is committed: add a new numbered file instead.

-- One row: the project itself. `revision` grows at every write, so the page
-- knows when to redraw.
CREATE TABLE project (
    id           INTEGER PRIMARY KEY CHECK (id = 1),
    name         TEXT NOT NULL,
    language     TEXT NOT NULL,
    step         INTEGER NOT NULL DEFAULT 1 CHECK (step BETWEEN 0 AND 5),
    current_step TEXT NOT NULL DEFAULT '',   -- where we are, in one sentence
    created      TEXT NOT NULL,
    updated      TEXT NOT NULL,
    revision     INTEGER NOT NULL DEFAULT 0
);

-- Study progress of each module. Separate from proof level and action state.
CREATE TABLE modules (
    module   TEXT PRIMARY KEY,
    step     INTEGER NOT NULL CHECK (step BETWEEN 0 AND 5),
    position INTEGER NOT NULL,
    status   TEXT NOT NULL DEFAULT 'not_started'
             CHECK (status IN ('not_started', 'in_progress', 'studied', 'to_review', 'validated')),
    version  INTEGER NOT NULL DEFAULT 0,
    updated  TEXT NOT NULL
);

-- Sources (rule R2, sourced level): link, exact quote, page date, access date
-- and observed location of access.
CREATE TABLE sources (
    id              INTEGER PRIMARY KEY,
    url             TEXT NOT NULL,
    title           TEXT NOT NULL DEFAULT '',
    quote           TEXT NOT NULL,
    page_date       TEXT,
    accessed        TEXT NOT NULL,
    access_location TEXT NOT NULL,
    author          TEXT NOT NULL,
    created         TEXT NOT NULL
);

-- Every list of the study (competitors, keywords, personas, risks...).
-- `type` and its properties are declared in the module sheet
-- (modules/<module>.md, front matter `items:`); store.py checks them.
-- Figures never go in `props`: they go in `vals`, with their history.
CREATE TABLE items (
    id      INTEGER PRIMARY KEY,
    type    TEXT NOT NULL,
    module  TEXT NOT NULL,
    name    TEXT NOT NULL,
    props   TEXT NOT NULL DEFAULT '{}' CHECK (json_valid(props)),
    status  TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'removed')),
    author  TEXT NOT NULL,
    created TEXT NOT NULL,
    updated TEXT NOT NULL
);
CREATE INDEX items_type ON items (type, module);

-- Old descriptions of an item (rule R15: never overwrite).
CREATE TABLE item_history (
    id      INTEGER PRIMARY KEY,
    item_id INTEGER NOT NULL REFERENCES items (id),
    name    TEXT NOT NULL,
    props   TEXT NOT NULL,
    status  TEXT NOT NULL,
    author  TEXT NOT NULL,          -- who made the change that replaced it
    reason  TEXT NOT NULL,
    changed TEXT NOT NULL
);

-- Every figure: parameters chosen by the user and facts found by agents.
-- Rows are only added. One active row per (key, item_id); older ones are
-- 'superseded'; an agent value that contradicts a user value is 'conflict'
-- until the user settles it (rule R15).
CREATE TABLE vals (
    id        INTEGER PRIMARY KEY,
    key       TEXT NOT NULL,
    item_id   INTEGER REFERENCES items (id),
    kind      TEXT NOT NULL CHECK (kind IN ('param', 'fact')),
    num       REAL,                 -- numeric value, or NULL
    text      TEXT,                 -- text value (an area, a choice), or NULL
    unit      TEXT,
    currency  TEXT,
    year      INTEGER,
    area      TEXT,
    level     TEXT NOT NULL CHECK (level IN ('sourced', 'declared', 'estimate', 'hypothesis', 'unknown')),
    method    TEXT,                 -- estimate: the method; unknown: what would make it known
    source_id INTEGER REFERENCES sources (id),
    module    TEXT,
    author    TEXT NOT NULL,
    reason    TEXT NOT NULL,
    status    TEXT NOT NULL CHECK (status IN ('active', 'superseded', 'conflict', 'rejected')),
    created   TEXT NOT NULL,
    CHECK (num IS NOT NULL OR text IS NOT NULL OR level = 'unknown')
);
CREATE INDEX vals_key ON vals (key, item_id, status);

-- Conclusions. `text` may hold variables such as {price}. `inputs` keeps the
-- ids of the values used when it was written: if one of them is no longer
-- active, the page shows the conclusion as "to review".
CREATE TABLE conclusions (
    id      INTEGER PRIMARY KEY,
    module  TEXT NOT NULL,
    text    TEXT NOT NULL,
    inputs  TEXT NOT NULL DEFAULT '{}' CHECK (json_valid(inputs)),
    author  TEXT NOT NULL,
    created TEXT NOT NULL
);

-- What only the user can do (rule R7), and actions of the plan.
CREATE TABLE tasks (
    id      INTEGER PRIMARY KEY,
    title   TEXT NOT NULL,
    reason  TEXT NOT NULL DEFAULT '',
    owner   TEXT NOT NULL DEFAULT 'user' CHECK (owner IN ('user', 'agent')),
    status  TEXT NOT NULL DEFAULT 'todo' CHECK (status IN ('todo', 'in_progress', 'done', 'postponed')),
    module  TEXT,
    created TEXT NOT NULL,
    updated TEXT NOT NULL
);

-- Decisions: pending (a question for the user) or taken (the user's answer).
CREATE TABLE decisions (
    id       INTEGER PRIMARY KEY,
    question TEXT NOT NULL,
    answer   TEXT,
    status   TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'taken')),
    module   TEXT,
    created  TEXT NOT NULL,
    updated  TEXT NOT NULL
);

-- What happened, session after session.
CREATE TABLE journal (
    id      INTEGER PRIMARY KEY,
    author  TEXT NOT NULL,
    text    TEXT NOT NULL,
    created TEXT NOT NULL
);
