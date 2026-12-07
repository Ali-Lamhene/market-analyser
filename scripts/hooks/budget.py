#!/usr/bin/env python3
"""Token budget counter of the active project (rule R19).

Counts the tokens of the current session, subagents included, from the
session logs that Claude Code writes on this computer. This is an estimate,
not Anthropic's own figure.

Counted: input + cache creation + output tokens. Cache reads are listed
apart and not counted in the budget (they are much cheaper).

The total of each session is kept in projects/<active>/budget.json, so the
project total adds up all its sessions. A session that switches project is
counted for each project it touched (known limit).

The budget comes from the line "- **Token budget:** <number>" of state.md.
"not set" means: count, never warn.

Two uses:
- UserPromptSubmit: adds a warning to the context at 80 % and at 100 %.
- PreToolUse on Agent: at 100 % or more, asks the user before launching a
  subagent; the main agent proposes an extension (R19).
"""

import datetime
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import active_project, project_root, read_input  # noqa: E402

WARN_AT = 0.8


def file_usage(path, seen):
    counted = cache_read = 0
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                if '"usage"' not in line:
                    continue
                try:
                    entry = json.loads(line)
                except ValueError:
                    continue
                message = entry.get("message") or {}
                usage = message.get("usage")
                if not isinstance(usage, dict):
                    continue
                # One reply is often written in several lines with the same id.
                key = message.get("id") or entry.get("uuid")
                if key in seen:
                    continue
                seen.add(key)
                counted += sum(int(usage.get(k) or 0) for k in
                               ("input_tokens", "cache_creation_input_tokens", "output_tokens"))
                cache_read += int(usage.get("cache_read_input_tokens") or 0)
    except OSError:
        pass
    return counted, cache_read


def session_usage(transcript):
    if not transcript or not os.path.exists(transcript):
        return 0, 0
    files = [transcript] + sorted(glob.glob(
        os.path.join(transcript[:-len(".jsonl")], "subagents", "*.jsonl")))
    seen, counted, cache_read = set(), 0, 0
    for path in files:
        c, r = file_usage(path, seen)
        counted += c
        cache_read += r
    return counted, cache_read


def read_budget(state_path):
    try:
        with open(state_path, encoding="utf-8") as f:
            text = f.read()
    except OSError:
        return None
    found = re.search(r"\*\*Token budget:\*\*\s*([0-9][0-9 ,._]*)", text)
    if not found:
        return None
    digits = re.sub(r"[^0-9]", "", found.group(1))
    return int(digits) if digits else None


def update(data):
    """Record this session's usage; return (project, total, budget) or None."""
    root = project_root(data)
    project = active_project(root)
    if not project:
        return None
    folder = os.path.join(root, "projects", project)
    counted, cache_read = session_usage(data.get("transcript_path"))
    path = os.path.join(folder, "budget.json")
    try:
        with open(path, encoding="utf-8") as f:
            book = json.load(f)
    except (OSError, ValueError):
        book = {"sessions": {}}
    session = data.get("session_id") or "unknown"
    book.setdefault("sessions", {})[session] = {
        "tokens": counted,
        "cache_read": cache_read,
        "updated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    total = sum(int(s.get("tokens") or 0) for s in book["sessions"].values())
    book["total_tokens"] = total
    with open(path, "w", encoding="utf-8") as f:
        json.dump(book, f, indent=1)
    return project, total, read_budget(os.path.join(folder, "state.md"))


def fmt(n):
    return f"{n:,}".replace(",", " ")


def main():
    try:
        data = read_input()
        result = update(data)
    except Exception:
        return  # Counting must never block the work.
    if not result:
        return
    project, total, budget = result
    if not budget:
        return
    ratio = total / budget
    event = data.get("hook_event_name")
    message = (f"Token budget of project '{project}': about {fmt(total)} of {fmt(budget)} "
               f"tokens used ({ratio:.0%}), estimate from the session logs.")
    if event == "UserPromptSubmit" and ratio >= WARN_AT:
        if ratio >= 1:
            message += (" Budget exceeded: stop, report, and propose an extension with its"
                        " cost and what it brings; the user chooses (R19).")
        else:
            message += " Tell the user once, plainly (R19)."
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "UserPromptSubmit", "additionalContext": message}}))
    elif event == "PreToolUse" and ratio >= 1:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse", "permissionDecision": "ask",
            "permissionDecisionReason": "budget.py: " + message
            + " Launching a subagent needs your OK (R19)."}}))


if __name__ == "__main__":
    main()
