#!/usr/bin/env python3
"""The only writer of a project base (projects/<project>/project.db).

The main agent calls it on the command line; the local page server
(scripts/page/serve.py) imports it. Every write is checked here, so the
base never holds a figure without unit, level or source (rules R2, R14),
and nothing is overwritten (rule R15).

Usage (one JSON object on standard input for the commands that need data):
  python3 scripts/db/store.py init <project> --language French
  python3 scripts/db/store.py <command> [--project P] <<'EOF'
  {...}
  EOF
  python3 scripts/db/store.py show [--project P]
  python3 scripts/db/store.py activate <project>

init creates projects/<project>/ with its base and the inputs/ folder (the
user's own documents). activate makes an existing project the active one
(projects/.active).

Commands: init, show, activate, set-budget, add-key, add-source, add-value, settle, add-item, update-item,
remove-item, set-module, set-step, add-conclusion, add-task, set-task,
add-decision, take-decision, add-journal.
Each prints one JSON object: {"ok": true, ...} or {"ok": false, "error": ...}.
"""

import argparse
import glob
import json
import os
import re
import sqlite3
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
PROJECTS = os.path.join(ROOT, "projects")
MODULES_DIR = os.path.join(ROOT, "modules")
MIGRATIONS = os.path.join(HERE, "migrations")
BACKUPS_KEPT = 3

# The linear path (CLAUDE.md, section 4): steps 2, 3 and 5 are made of modules.
PATH = {
    2: ["competitors", "demand", "personas", "market", "risks"],
    3: ["offer", "costs", "income"],
    5: ["positioning", "naming", "channels", "plan", "visibility", "creatives"],
}
LEVELS = {"sourced", "declared", "estimate", "hypothesis", "unknown"}
MODULE_STATUS = {"not_started", "in_progress", "studied", "to_review", "validated"}
TASK_STATUS = {"todo", "in_progress", "done", "postponed"}
NAME_RE = re.compile(r"[a-z0-9][a-z0-9-]*")
KEY_RE = re.compile(r"[a-z0-9][a-z0-9_.-]*")
USER = "user"


class StoreError(Exception):
    """A write refused by a check. The message says what to fix."""


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def need(data, *fields):
    for f in fields:
        v = data.get(f)
        if v is None or (isinstance(v, str) and not v.strip()):
            raise StoreError(f"missing field: {f}")


# ---------------------------------------------------------------- opening

def project_dir(project):
    if not NAME_RE.fullmatch(project or ""):
        raise StoreError(f"bad project name: {project!r} (lowercase letters, digits, dashes)")
    return os.path.join(PROJECTS, project)


def db_path(project):
    return os.path.join(project_dir(project), "project.db")


def active_project():
    try:
        with open(os.path.join(PROJECTS, ".active"), encoding="utf-8") as f:
            return f.read().strip() or None
    except OSError:
        return None


def migrations():
    """[(number, path)] sorted, from scripts/db/migrations/NNN_*.sql."""
    found = []
    for path in glob.glob(os.path.join(MIGRATIONS, "[0-9][0-9][0-9]_*.sql")):
        found.append((int(os.path.basename(path)[:3]), path))
    return sorted(found)


def backup(con, path, version):
    """Copy the base before a migration; keep the last BACKUPS_KEPT copies."""
    target = f"{path}.bak-{version}"
    dest = sqlite3.connect(target)
    with dest:
        con.backup(dest)
    dest.close()
    copies = sorted(glob.glob(path + ".bak-*"),
                    key=lambda p: int(p.rsplit("-", 1)[1]) if p.rsplit("-", 1)[1].isdigit() else -1)
    for old in copies[:-BACKUPS_KEPT]:
        os.remove(old)


def migrate(con, path):
    current = con.execute("PRAGMA user_version").fetchone()[0]
    todo = [(n, p) for n, p in migrations() if n > current]
    if not todo:
        return
    if current > 0:
        backup(con, path, current)
    for number, script in todo:
        with open(script, encoding="utf-8") as f:
            sql = f.read()
        try:
            con.executescript("BEGIN;\n" + sql + f"\nPRAGMA user_version = {number};\nCOMMIT;")
        except sqlite3.Error as e:
            con.rollback()
            raise StoreError(f"migration {os.path.basename(script)} failed: {e}")


def connect(path):
    con = sqlite3.connect(path, timeout=10, isolation_level=None)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    con.execute("PRAGMA journal_mode = WAL")
    return con


def open_project(project):
    """Open an existing project base, applying missing migrations first."""
    path = db_path(project)
    if not os.path.isfile(path):
        raise StoreError(f"no base for project {project}: run init first")
    con = connect(path)
    migrate(con, path)
    return con


def init(project, language):
    if not language or not str(language).strip():
        raise StoreError("missing language")
    folder = project_dir(project)
    path = db_path(project)
    if os.path.exists(path):
        raise StoreError(f"project {project} already has a base")
    os.makedirs(os.path.join(folder, "inputs"), exist_ok=True)
    con = connect(path)
    migrate(con, path)
    t = now()
    with Tx(con):
        con.execute("INSERT INTO project (id, name, language, created, updated) VALUES (1, ?, ?, ?, ?)",
                    (project, language, t, t))
        for step, modules in PATH.items():
            for pos, module in enumerate(modules, 1):
                con.execute("INSERT INTO modules (module, step, position, updated) VALUES (?, ?, ?, ?)",
                            (module, step, pos, t))
    return con


class Tx:
    """One write transaction; bumps project.revision so the page redraws."""

    def __init__(self, con):
        self.con = con

    def __enter__(self):
        self.con.execute("BEGIN IMMEDIATE")
        return self.con

    def __exit__(self, kind, exc, tb):
        if kind is None:
            self.con.execute("UPDATE project SET revision = revision + 1, updated = ? WHERE id = 1", (now(),))
            self.con.execute("COMMIT")
        else:
            self.con.execute("ROLLBACK")
        return False


# ---------------------------------------------------------------- item types

def item_types(module):
    """Item types declared in modules/<module>.md, front matter key `items:`.

    Example:
      items:
        competitor:
          required: [circle, offer, url]
          optional: [platforms, launch_date]
    """
    path = os.path.join(MODULES_DIR, f"{module}.md")
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except OSError:
        raise StoreError(f"no module sheet: modules/{module}.md")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    import yaml  # prerequisite checked by /setup (requirements.txt)
    meta = yaml.safe_load(m.group(1)) or {}
    types = meta.get("items") or {}
    return types if isinstance(types, dict) else {}


def check_props(module, kind, props):
    types = item_types(module)
    if kind not in types:
        raise StoreError(f"item type {kind!r} is not declared in modules/{module}.md (front matter items:)")
    spec = types[kind] or {}
    required = list(spec.get("required") or [])
    allowed = set(required) | set(spec.get("optional") or [])
    if not isinstance(props, dict):
        raise StoreError("props must be a JSON object")
    missing = [p for p in required if props.get(p) in (None, "", [])]
    if missing:
        raise StoreError(f"missing properties for {kind}: {', '.join(missing)}")
    unknown = sorted(set(props) - allowed)
    if unknown:
        raise StoreError(f"undeclared properties for {kind}: {', '.join(unknown)}")
    for p, v in props.items():
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            raise StoreError(f"property {p} is a figure: record it with add-value (item_id), not in props")


# ---------------------------------------------------------------- writes

def add_key(con, d):
    """Create a key, or change its label or help (presentation, not data)."""
    need(d, "key", "label")
    if not KEY_RE.fullmatch(d["key"]):
        raise StoreError("bad key (lowercase letters, digits, _ . -)")
    t = now()
    with Tx(con):
        con.execute(
            "INSERT INTO keys (key, label, module, help, created, updated) VALUES (?, ?, ?, ?, ?, ?)"
            " ON CONFLICT (key) DO UPDATE SET label = excluded.label, module = COALESCE(excluded.module, module),"
            " help = CASE WHEN ? IS NULL THEN help ELSE excluded.help END, updated = excluded.updated",
            (d["key"], d["label"], d.get("module"), d.get("help") or "", t, t, d.get("help")))
    return {"key": d["key"]}


def add_source(con, d):
    need(d, "url", "quote", "accessed", "access_location", "author")
    if not re.match(r"https?://", d["url"]):
        raise StoreError("url must start with http:// or https://")
    with Tx(con):
        cur = con.execute(
            "INSERT INTO sources (url, title, quote, page_date, accessed, access_location, author, created)"
            " VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (d["url"], d.get("title", ""), d["quote"], d.get("page_date"), d["accessed"],
             d["access_location"], d["author"], now()))
    return {"id": cur.lastrowid}


def check_value(con, d):
    need(d, "key", "kind", "level", "author", "reason")
    if not KEY_RE.fullmatch(d["key"]):
        raise StoreError("bad key (lowercase letters, digits, _ . -)")
    if not con.execute("SELECT 1 FROM keys WHERE key = ?", (d["key"],)).fetchone():
        raise StoreError(f"unknown key {d['key']}: give its label first with add-key")
    if d["kind"] not in ("param", "fact"):
        raise StoreError("kind must be param or fact")
    if d["kind"] == "param" and d["author"] != USER:
        raise StoreError("a parameter is the user's choice: author must be user")
    if d["level"] not in LEVELS:
        raise StoreError(f"level must be one of {sorted(LEVELS)}")
    num, text = d.get("num"), d.get("text")
    if num is not None and (isinstance(num, bool) or not isinstance(num, (int, float))):
        raise StoreError("num must be a number")
    if num is None and text in (None, "") and d["level"] != "unknown":
        raise StoreError("give num or text (only an unknown value may have neither)")
    if num is not None and not d.get("unit"):
        raise StoreError("a figure needs its unit (rule R14)")
    unit = d.get("unit") or ""
    if re.search(r"[€$£¥]|\b[A-Z]{3}\b", unit):
        code = re.search(r"\b[A-Z]{3}\b", unit)
        if not d.get("currency") or not re.fullmatch(r"[A-Z]{3}", d["currency"]):
            raise StoreError("an amount of money needs its currency as an ISO code, e.g. EUR (rule R14)")
        if code and code.group(0) != d["currency"]:
            raise StoreError(f"unit {unit!r} and currency {d['currency']!r} disagree")
    if d["kind"] == "fact" and num is not None:
        need(d, "year", "area")
    if d["level"] == "sourced":
        need(d, "source_id")
        if not con.execute("SELECT 1 FROM sources WHERE id = ?", (d["source_id"],)).fetchone():
            raise StoreError(f"unknown source_id {d['source_id']}")
    if d["level"] in ("estimate", "unknown"):
        need(d, "method")
    if d["level"] == "declared" and d["author"] != USER:
        raise StoreError("only the user declares (level declared needs author user)")
    if d.get("item_id") is not None and not con.execute(
            "SELECT 1 FROM items WHERE id = ?", (d["item_id"],)).fetchone():
        raise StoreError(f"unknown item_id {d['item_id']}")


def same(a, d):
    return a["num"] == d.get("num") and (a["text"] or None) == (d.get("text") or None) \
        and (a["unit"] or None) == (d.get("unit") or None)


def add_value(con, d):
    """Add a value. A user value becomes active at once (their choice).
    An agent value that differs from an active user value is recorded as
    'conflict': the user settles it with settle (rule R15).
    Unit, currency, year and area left out are taken from the active value."""
    d = dict(d)
    prev = con.execute("SELECT * FROM vals WHERE key = ? AND item_id IS ? AND status = 'active'",
                       (d.get("key"), d.get("item_id"))).fetchone()
    if prev is not None:
        for f in ("unit", "currency", "year", "area"):
            if d.get(f) in (None, ""):
                d[f] = prev[f]
    check_value(con, d)
    item = d.get("item_id")
    with Tx(con):
        active = con.execute(
            "SELECT * FROM vals WHERE key = ? AND item_id IS ? AND status = 'active'",
            (d["key"], item)).fetchone()
        status = "active"
        if active is not None and d["author"] != USER and active["author"] == USER and not same(active, d):
            status = "conflict"
        elif active is not None:
            con.execute("UPDATE vals SET status = 'superseded' WHERE id = ?", (active["id"],))
        if status == "active":
            # a user choice also closes any open conflict on this value
            con.execute("UPDATE vals SET status = 'rejected' WHERE key = ? AND item_id IS ? AND status = 'conflict'",
                        (d["key"], item))
        cur = con.execute(
            "INSERT INTO vals (key, item_id, kind, num, text, unit, currency, year, area, level, method,"
            " source_id, module, author, reason, status, created)"
            " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (d["key"], item, d["kind"], d.get("num"), d.get("text"), d.get("unit"), d.get("currency"),
             d.get("year"), d.get("area"), d["level"], d.get("method"), d.get("source_id"),
             d.get("module"), d["author"], d["reason"], status, now()))
    return {"id": cur.lastrowid, "status": status}


def settle(con, d):
    """The user picks one value of a conflict; the others are kept, marked."""
    need(d, "id", "reason")
    with Tx(con):
        row = con.execute("SELECT * FROM vals WHERE id = ?", (d["id"],)).fetchone()
        if row is None:
            raise StoreError(f"unknown value id {d['id']}")
        others = con.execute(
            "SELECT id, status FROM vals WHERE key = ? AND item_id IS ? AND id != ? AND status IN ('active', 'conflict')",
            (row["key"], row["item_id"], row["id"])).fetchall()
        if row["status"] != "conflict" and not any(o["status"] == "conflict" for o in others):
            raise StoreError("no open conflict on this value")
        for o in others:
            con.execute("UPDATE vals SET status = ? WHERE id = ?",
                        ("superseded" if o["status"] == "active" else "rejected", o["id"]))
        con.execute("UPDATE vals SET status = 'active' WHERE id = ?", (row["id"],))
    # The journal line is written by the main agent, in the project's language.
    return {"id": row["id"], "status": "active", "key": row["key"]}


def add_item(con, d):
    need(d, "type", "module", "name", "author")
    props = d.get("props") or {}
    check_props(d["module"], d["type"], props)
    t = now()
    with Tx(con):
        cur = con.execute(
            "INSERT INTO items (type, module, name, props, author, created, updated) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (d["type"], d["module"], d["name"], json.dumps(props, ensure_ascii=False), d["author"], t, t))
    return {"id": cur.lastrowid}


def _change_item(con, d, status=None):
    need(d, "id", "author", "reason")
    row = con.execute("SELECT * FROM items WHERE id = ?", (d["id"],)).fetchone()
    if row is None:
        raise StoreError(f"unknown item id {d['id']}")
    name = d.get("name") or row["name"]
    props = json.loads(row["props"])
    if "props" in d:
        props.update(d["props"] or {})
        check_props(row["module"], row["type"], props)
    t = now()
    with Tx(con):
        con.execute("INSERT INTO item_history (item_id, name, props, status, author, reason, changed)"
                    " VALUES (?, ?, ?, ?, ?, ?, ?)",
                    (row["id"], row["name"], row["props"], row["status"], d["author"], d["reason"], t))
        con.execute("UPDATE items SET name = ?, props = ?, status = ?, updated = ? WHERE id = ?",
                    (name, json.dumps(props, ensure_ascii=False), status or row["status"], t, row["id"]))
    return {"id": row["id"]}


def update_item(con, d):
    return _change_item(con, d)


def remove_item(con, d):
    """Mark an item removed; it stays in the base with its history."""
    return _change_item(con, d, status="removed")


def set_module(con, d):
    need(d, "module")
    row = con.execute("SELECT * FROM modules WHERE module = ?", (d["module"],)).fetchone()
    if row is None:
        raise StoreError(f"unknown module {d['module']}")
    status = d.get("status", row["status"])
    if status not in MODULE_STATUS:
        raise StoreError(f"status must be one of {sorted(MODULE_STATUS)}")
    version = d.get("version", row["version"])
    with Tx(con):
        con.execute("UPDATE modules SET status = ?, version = ?, updated = ? WHERE module = ?",
                    (status, version, now(), d["module"]))
    return {"module": d["module"], "status": status, "version": version}


def set_step(con, d):
    need(d, "step")
    if d["step"] not in range(0, 6):
        raise StoreError("step must be 0 to 5")
    with Tx(con):
        con.execute("UPDATE project SET step = ?, current_step = ? WHERE id = 1",
                    (d["step"], d.get("current_step", "")))
    return {"step": d["step"]}


def add_conclusion(con, d):
    """`inputs` maps each variable of the text to the key of a value; the
    ids of the values active now are stored with it."""
    need(d, "module", "text", "author")
    snapshot = {}
    for var, key in (d.get("inputs") or {}).items():
        item = None
        if isinstance(key, dict):
            key, item = key.get("key"), key.get("item_id")
        row = con.execute("SELECT id FROM vals WHERE key = ? AND item_id IS ? AND status = 'active'",
                          (key, item)).fetchone()
        if row is None:
            raise StoreError(f"no active value for {key} (variable {var})")
        snapshot[var] = row["id"]
    with Tx(con):
        cur = con.execute("INSERT INTO conclusions (module, text, inputs, author, created) VALUES (?, ?, ?, ?, ?)",
                          (d["module"], d["text"], json.dumps(snapshot), d["author"], now()))
    return {"id": cur.lastrowid, "inputs": snapshot}


def add_task(con, d):
    need(d, "title")
    owner = d.get("owner", "user")
    if owner not in ("user", "agent"):
        raise StoreError("owner must be user or agent")
    t = now()
    with Tx(con):
        cur = con.execute("INSERT INTO tasks (title, reason, owner, module, created, updated) VALUES (?, ?, ?, ?, ?, ?)",
                          (d["title"], d.get("reason", ""), owner, d.get("module"), t, t))
    return {"id": cur.lastrowid}


def set_task(con, d):
    need(d, "id", "status")
    if d["status"] not in TASK_STATUS:
        raise StoreError(f"status must be one of {sorted(TASK_STATUS)}")
    with Tx(con):
        cur = con.execute("UPDATE tasks SET status = ?, updated = ? WHERE id = ?", (d["status"], now(), d["id"]))
        if cur.rowcount == 0:
            raise StoreError(f"unknown task id {d['id']}")
    return {"id": d["id"], "status": d["status"]}


def add_decision(con, d):
    need(d, "question")
    t = now()
    with Tx(con):
        cur = con.execute("INSERT INTO decisions (question, module, created, updated) VALUES (?, ?, ?, ?)",
                          (d["question"], d.get("module"), t, t))
    return {"id": cur.lastrowid}


def take_decision(con, d):
    need(d, "id", "answer")
    with Tx(con):
        row = con.execute("SELECT status FROM decisions WHERE id = ?", (d["id"],)).fetchone()
        if row is None:
            raise StoreError(f"unknown decision id {d['id']}")
        if row["status"] == "taken":
            raise StoreError("decision already taken: add a new decision to change it (rule R15)")
        con.execute("UPDATE decisions SET answer = ?, status = 'taken', updated = ? WHERE id = ?",
                    (d["answer"], now(), d["id"]))
    return {"id": d["id"]}


def set_budget(con, d):
    """Token budget of the project (R19): a positive integer, or null for none."""
    if "token_budget" not in d:
        raise StoreError("missing field: token_budget (a number, or null for no budget)")
    b = d["token_budget"]
    if b is not None and (isinstance(b, bool) or not isinstance(b, int) or b <= 0):
        raise StoreError("token_budget must be a positive whole number, or null")
    with Tx(con):
        con.execute("UPDATE project SET token_budget = ? WHERE id = 1", (b,))
    return {"token_budget": b}


def activate(project):
    """Make an existing project the active one."""
    if not os.path.isfile(db_path(project)):
        raise StoreError(f"no base for project {project}")
    with open(os.path.join(PROJECTS, ".active"), "w", encoding="utf-8") as f:
        f.write(project + "\n")
    return {"active": project}


def add_journal(con, d):
    need(d, "author", "text")
    with Tx(con):
        cur = con.execute("INSERT INTO journal (author, text, created) VALUES (?, ?, ?)",
                          (d["author"], d["text"], now()))
    return {"id": cur.lastrowid}


# ---------------------------------------------------------------- reads

def rows(con, sql, *args):
    return [dict(r) for r in con.execute(sql, args).fetchall()]


def revision(con):
    return con.execute("SELECT revision FROM project WHERE id = 1").fetchone()[0]


def snapshot(con):
    """Everything the page needs, in one JSON-ready object. No computed
    result is stored: the page computes from these inputs."""
    items = rows(con, "SELECT * FROM items ORDER BY module, type, id")
    for it in items:
        it["props"] = json.loads(it["props"])
    conclusions = rows(con, "SELECT * FROM conclusions ORDER BY id")
    active = {r["id"] for r in con.execute("SELECT id FROM vals WHERE status = 'active'")}
    for c in conclusions:
        c["inputs"] = json.loads(c["inputs"])
        c["to_review"] = any(v not in active for v in c["inputs"].values())
    return {
        "schema": con.execute("PRAGMA user_version").fetchone()[0],
        "project": dict(con.execute("SELECT * FROM project WHERE id = 1").fetchone()),
        "modules": rows(con, "SELECT * FROM modules ORDER BY step, position"),
        "keys": {r["key"]: dict(r) for r in con.execute("SELECT * FROM keys")},
        "values": rows(con, "SELECT * FROM vals ORDER BY key, item_id, id"),
        "sources": rows(con, "SELECT * FROM sources ORDER BY id"),
        "items": items,
        "conclusions": conclusions,
        "tasks": rows(con, "SELECT * FROM tasks ORDER BY id"),
        "decisions": rows(con, "SELECT * FROM decisions ORDER BY id"),
        "journal": rows(con, "SELECT * FROM journal ORDER BY id DESC LIMIT 50"),
    }


COMMANDS = {
    "add-key": add_key, "add-source": add_source, "add-value": add_value, "settle": settle,
    "add-item": add_item, "update-item": update_item, "remove-item": remove_item,
    "set-module": set_module, "set-step": set_step, "add-conclusion": add_conclusion,
    "add-task": add_task, "set-task": set_task, "add-decision": add_decision,
    "take-decision": take_decision, "add-journal": add_journal, "set-budget": set_budget,
}


def main(argv=None):
    p = argparse.ArgumentParser(description="Only writer of a project base.")
    p.add_argument("command", choices=["init", "show", "activate"] + sorted(COMMANDS))
    p.add_argument("name", nargs="?", help="project name (init and activate only)")
    p.add_argument("--project")
    p.add_argument("--language")
    a = p.parse_args(argv)
    try:
        if a.command == "init":
            init(a.name, a.language).close()
            out = {"project": a.name, "path": os.path.relpath(db_path(a.name), ROOT)}
        elif a.command == "activate":
            out = activate(a.name)
        else:
            project = a.project or active_project()
            if not project:
                raise StoreError("no active project: give --project")
            con = open_project(project)
            if a.command == "show":
                out = snapshot(con)
            else:
                try:
                    data = json.load(sys.stdin)
                except ValueError as e:
                    raise StoreError(f"standard input is not valid JSON: {e}")
                if not isinstance(data, dict):
                    raise StoreError("standard input must be one JSON object")
                out = COMMANDS[a.command](con, data)
            con.close()
    except (StoreError, sqlite3.Error) as e:
        print(json.dumps({"ok": False, "error": str(e)}, ensure_ascii=False))
        return 1
    print(json.dumps({"ok": True, **out}, ensure_ascii=False, indent=1 if a.command == "show" else None))
    return 0


if __name__ == "__main__":
    sys.exit(main())
