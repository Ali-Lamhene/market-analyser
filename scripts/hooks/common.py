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


# Permission profiles chosen in /setup (user/settings.json). The guard
# adapts its questions to the profile; non-delegable refusals never change.
PROFILES = {"cautious", "balanced", "autonomous"}
DEFAULT_PROFILE = "balanced"


def user_settings(root):
    """The user's settings (user/settings.json), or {} when missing or unreadable."""
    try:
        with open(os.path.join(root, "user", "settings.json"), encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def permission_profile(root):
    profile = user_settings(root).get("permission_profile")
    return profile if profile in PROFILES else DEFAULT_PROFILE
