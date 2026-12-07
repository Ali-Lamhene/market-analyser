"""Shared helpers for the market-analyser hooks. Standard library only."""

import json
import os
import re
import sys

# Subagents of the study. They may write only their own draft (rule R16).
STUDY_AGENTS = {"researcher", "challenger", "creative"}


def project_root(data=None):
    root = os.environ.get("CLAUDE_PROJECT_DIR") or (data or {}).get("cwd") or os.getcwd()
    return os.path.realpath(root)


def active_project(root):
    """Name of the active project, or None. Read from projects/.active."""
    try:
        with open(os.path.join(root, "projects", ".active"), encoding="utf-8") as f:
            name = f.read().strip()
    except OSError:
        return None
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name or ""):
        return None
    if not os.path.isdir(os.path.join(root, "projects", name)):
        return None
    return name


def read_input():
    return json.load(sys.stdin)


def inside(path, base):
    return path == base or path.startswith(base.rstrip("/") + "/")
