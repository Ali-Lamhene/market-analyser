#!/usr/bin/env python3
"""PreToolUse guard for market-analyser.

Claude Code runs this script before every file tool and every shell command.
It asks the user for confirmation before:

1. any access outside the project folder, even a read, by a file tool
   (Read, Edit, Write, Grep, Glob...) or by a shell command;
2. any shell command that deletes files or discards work
   (rm, git clean, git reset --hard, mv or cp over an existing file,
   a script calling os.remove...);
3. a browser batch (several Claude in Chrome actions in one call) that
   runs code in the page. A batch that fills a form or uploads a file
   is refused, as these actions are refused when called alone.

Allowed outside the project without asking: /dev/null and the standard
streams, Claude's own temporary folders (/tmp/claude...), Claude's memory
folder for this project, and system programs (/usr/bin/...) when they are run,
not read.

Limit: this is a safety net, not a wall. It reads the text of the command, so
a path built at run time (a variable, a script written earlier, `cd` in an
earlier command) can escape it. Deny and ask rules in .claude/settings.json
still apply on top of it.
"""

import json
import os
import re
import shlex
import sys

EXEC_DIRS = ("/usr/bin/", "/bin/", "/usr/local/bin/", "/usr/sbin/", "/sbin/")
COMMAND_PREFIXES = {
    "sudo", "env", "exec", "nice", "nohup", "time", "timeout", "xargs", "command",
}
DEV_FILES = {"/dev/null", "/dev/stdout", "/dev/stderr", "/dev/stdin", "/dev/tty"}

# Text that ends a path inside a shell command.
PATH_CHARS = r"[^\s'\"`;|&<>()]*"
# A path-like word: absolute, home-relative, or going up with "..".
# The look-behind skips paths inside words (a/b, s/x/y/), URLs (https://)
# and e-mail-like strings (git@host:...).
PATH_RE = re.compile(
    r"(?<![\w.:/$@%+-])"
    r"(~(?=/|\s|$|['\"])" + PATH_CHARS
    + r"|\$\{?HOME\}?" + PATH_CHARS
    + r"|\.\.(?=/|\s|$|['\"])" + PATH_CHARS
    + r"|/" + PATH_CHARS + r")"
)

# Commands or code that delete files or discard work. A match asks the user.
SEGMENT = r"[^\n;|&]*"
DELETE_PATTERNS = [
    (r"(?<![\w.-])(rm|rmdir|unlink|shred|srm|truncate)(?![\w.-])",
     "deletes or empties files"),
    (r"\bgit\b" + SEGMENT + r"\bclean\b", "git clean deletes untracked files"),
    (r"\bgit\b" + SEGMENT + r"\breset\b" + SEGMENT + r"--hard",
     "git reset --hard discards uncommitted work"),
    (r"\bgit\b" + SEGMENT + r"\bcheckout\b" + SEGMENT + r"\s--(\s|$)",
     "git checkout -- discards changes to files"),
    (r"\bgit\b" + SEGMENT + r"\brestore\b(?!" + SEGMENT + r"--staged)",
     "git restore discards changes to files"),
    (r"\bgit\b" + SEGMENT + r"\bstash\s+(drop|clear)\b",
     "git stash drop/clear deletes saved work"),
    (r"\bgit\b" + SEGMENT + r"\bbranch\b" + SEGMENT + r"\s(-D|-d|--delete)\b",
     "deletes a git branch"),
    (r"\bfind\b" + SEGMENT + r"\s-delete\b", "find -delete deletes files"),
    (r"\bos\.(remove|unlink|rmdir|removedirs)\b|\bshutil\.rmtree\b"
     r"|\.unlink\(|\.rmdir\(|\bfs\.(rm|rmdir|unlink)(Sync)?\b|\brimraf\b",
     "a script deletes files"),
]


BROWSER_BATCH = "mcp__claude-in-chrome__browser_batch"
# Browser actions that send data to a site. Also denied in .claude/settings.json.
BROWSER_DENIED = {"form_input", "file_upload", "upload_image"}
BROWSER_ASK = {"javascript_tool"}
# Clicking and typing in the user's browser: the main session only.
# Claude Code sends agent_type when the call comes from a subagent
# (checked on 2026-12-07) and leaves it out for the main session.
BROWSER_COMPUTER = "mcp__claude-in-chrome__computer"


def decide(decision, reason):
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": decision,
            "permissionDecisionReason": "guard.py: " + reason,
        }
    }))
    sys.exit(0)


def ask(reason):
    decide("ask", reason)


def deny_subagent_clicks(data):
    if data.get("agent_type"):
        decide("deny", "only the main session may click or type in the browser"
               f" (called by subagent {data.get('agent_type')})")


def check_browser_batch(data, tool_input):
    """A batch runs several browser actions in one call. Apply the same
    rules to each action as to the action called alone."""
    names = [str(item.get("name", "")).split("__")[-1]
             for item in tool_input.get("actions") or [] if isinstance(item, dict)]
    if "computer" in names:
        deny_subagent_clicks(data)
    denied = sorted(set(names) & BROWSER_DENIED)
    if denied:
        decide("deny", "browser batch contains a forbidden action: " + ", ".join(denied))
    asked = sorted(set(names) & BROWSER_ASK)
    if asked:
        ask("browser batch runs code in the page: " + ", ".join(asked))


def inside(path, base):
    return path == base or path.startswith(base.rstrip("/") + "/")


class Context:
    def __init__(self, data):
        self.cwd = os.path.realpath(data.get("cwd") or os.getcwd())
        root = os.environ.get("CLAUDE_PROJECT_DIR") or self.cwd
        self.root = os.path.realpath(root)
        slug = re.sub(r"[^A-Za-z0-9]", "-", self.root)
        self.memory = os.path.realpath(
            os.path.join(os.path.expanduser("~"), ".claude", "projects", slug, "memory"))

    def resolve(self, word):
        word = re.sub(r"^\$\{?HOME\}?", "~", word)
        word = os.path.expanduser(word)
        if not os.path.isabs(word):
            word = os.path.join(self.cwd, word)
        return os.path.realpath(word)

    def allowed(self, path):
        if inside(path, self.root) or inside(path, self.memory):
            return True
        if path in DEV_FILES:
            return True
        return re.match(r"^/tmp/claude(-[^/]+)?(/|$)", path) is not None


def check_file_tool(ctx, tool, tool_input):
    keys = {
        "Read": ["file_path"], "Edit": ["file_path"], "MultiEdit": ["file_path"],
        "Write": ["file_path"], "NotebookEdit": ["notebook_path"],
        "Grep": ["path"], "Glob": ["path", "pattern"],
    }.get(tool, [])
    for key in keys:
        value = tool_input.get(key)
        if not value:
            continue
        if key == "pattern":
            # Keep the fixed part of a glob pattern, before the first wildcard.
            value = re.split(r"[*?\[{]", value, maxsplit=1)[0] or "."
        path = ctx.resolve(value)
        if not ctx.allowed(path):
            ask(f"{tool} outside the project folder: {path}")


def at_command_position(command, start):
    before = command[:start].rstrip()
    if not before or before[-1] in ";&|(`\n" or before.endswith("$("):
        return True
    words = before.split()
    return bool(words) and words[-1] in COMMAND_PREFIXES


OVERWRITE_START = re.compile(
    r"^\s*(?:(?:" + "|".join(sorted(COMMAND_PREFIXES)) + r")\s+)*(mv|cp)(?=\s)")


def check_overwrite(ctx, command):
    """Ask when mv or cp would replace an existing file.

    Only segments that start with mv or cp count, so code that merely
    mentions these words (a heredoc, a string) does not ask.
    """
    for segment in re.split(r"&&|\|\||[;|\n]", command):
        found = OVERWRITE_START.match(segment)
        if not found:
            continue
        name = found.group(1)
        try:
            words = shlex.split(segment)
        except ValueError:
            ask(f"{name} may overwrite a file (command could not be parsed)")
        while words and words[0] in COMMAND_PREFIXES:
            words = words[1:]
        options = [w for w in words[1:] if w.startswith("-")]
        args = [w for w in words[1:] if not w.startswith("-")]
        if any(o in ("-n", "--no-clobber") for o in options):
            continue
        if any(o.startswith(("-t", "--target-directory")) for o in options) or len(args) < 2:
            ask(f"{name} may overwrite a file")
        dest = ctx.resolve(args[-1])
        if os.path.isdir(dest):
            for src in args[:-1]:
                target = os.path.join(dest, os.path.basename(src.rstrip("/")))
                if os.path.exists(target):
                    ask(f"{name} overwrites an existing file: {target}")
        elif os.path.exists(dest):
            ask(f"{name} overwrites an existing file: {dest}")


def check_bash(ctx, command):
    for pattern, reason in DELETE_PATTERNS:
        if re.search(pattern, command):
            ask(reason)
    check_overwrite(ctx, command)
    for match in PATH_RE.finditer(command):
        word = match.group(1)
        start, end = match.span(1)
        # A lone "/" between quotes is usually a string in code, not a path.
        if word == "/" and 0 < start and end < len(command) \
                and command[start - 1] in "'\"" and command[end] == command[start - 1]:
            continue
        if word.startswith(EXEC_DIRS) and at_command_position(command, start):
            continue
        path = ctx.resolve(word)
        if not ctx.allowed(path):
            ask(f"shell command touches a path outside the project folder: {path}")


def main():
    try:
        data = json.load(sys.stdin)
        ctx = Context(data)
        tool = data.get("tool_name", "")
        tool_input = data.get("tool_input") or {}
        if tool == "Bash":
            check_bash(ctx, tool_input.get("command", ""))
        elif tool == BROWSER_BATCH:
            check_browser_batch(data, tool_input)
        elif tool == BROWSER_COMPUTER:
            deny_subagent_clicks(data)
        else:
            check_file_tool(ctx, tool, tool_input)
    except SystemExit:
        raise
    except Exception as error:  # Never let a bug in the guard open the door.
        ask(f"the guard failed ({error!r}), so it asks instead")
    sys.exit(0)


if __name__ == "__main__":
    main()
