#!/usr/bin/env python3
"""PreToolUse guard for market-analyser.

Claude Code runs this script before every file tool and every shell command.
It asks the user for confirmation before:

1. any write outside the project folder, by a file tool (Write, Edit...)
   or by a shell command that writes (redirection, tee, sed -i, touch,
   mkdir, a script opening a file for writing...). Reading outside the
   project is allowed without asking (user decision 2026-12-08);
2. any shell command that deletes files or discards work
   (rm, git clean, git reset --hard, mv or cp over an existing file,
   a script calling os.remove...);
3. a browser batch (several Claude in Chrome actions in one call) that
   runs code in the page. A batch that fills a form or uploads a file
   is refused, as these actions are refused when called alone;
4. a file tool write (Write, Edit...) that leaves the active project:
   into another project, or into a shared file of the tool while a
   project is active (rule R10: project data never goes to shared files);
5. a new file in projects/<project>/inputs/. Changing or replacing a file
   there is refused: the user's documents stay as they were dropped;
6. a shell command that sends data to another machine: curl or wget
   with data or an upload, scp, sftp, ssh, rsync to a host, nc, gh,
   a package upload, mail. Plain web reading (curl GET) and `git push`
   are allowed without asking (user decisions 2026-12-08);
7. a `git commit` with a project name in its added lines. A commit with a
   file of projects/, user/, *.local.md or PLAN.md is refused (R10).

Permission profile (user/settings.json, chosen in /setup; default balanced):
- balanced: the rules above;
- cautious: also asks before any file write, any shell command that writes,
  and any click or typing in the browser;
- autonomous: asks only before deleting (point 2); no question for a write
  outside the project folder (point 1) or for sending data (point 6).
  Questions that protect privacy (points 4, 5, 7) and browser code still ask.
Refusals (deny) are the same in every profile.

The study subagents (researcher, challenger, creative) may write only their
own draft: projects/<active>/research/<module>/v<n>[-<part>].md, for the
latest version n of that module (rule R16), or Claude's temporary folders.
Any other write by them is refused.

Allowed outside the project without asking: /dev/null and the standard
streams, Claude's own temporary folders (/tmp/claude...), Claude's memory
folder for this project, and system programs (/usr/bin/...) when they are run,
not read. A file tool (Read, Grep, Glob) may also read, without asking, the
files saved by tools in the current session (~/.claude/projects/<project
folder>/<session id>/tool-results/, for example a fetched PDF), so that a
subagent does not wait for an answer and lose its cache. Writing there, a
shell command there, or another session's folder still asks.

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

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    from common import STUDY_AGENTS, active_project, permission_profile
    import commit_check
    IMPORT_ERROR = None
except Exception as error:  # A missing helper must not open the door.
    IMPORT_ERROR = error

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


# Shell commands that send data to another machine. A match asks the user.
SEND_PATTERNS = [
    (r"\bcurl\b" + SEGMENT + r"\s(-d|--data[\w-]*|-F|--form[\w-]*|-T|--upload-file|--json)(\s|=|$)",
     "curl sends data to a site"),
    (r"\bcurl\b" + SEGMENT + r"\s(-X|--request)\s*['\"]?(POST|PUT|PATCH|DELETE)\b",
     "curl sends a request that changes data on a site"),
    (r"\bwget\b" + SEGMENT + r"--(post|body|method)", "wget sends data to a site"),
    (r"(?<![\w.-])(scp|sftp|ssh|nc|ncat|netcat|telnet|ftp|sendmail|mail|mutt)(?![\w.-])",
     "the command connects to or sends data to another machine"),
    (r"(?<![\w.-])rsync(?![\w.-])" + SEGMENT + r"\S+:", "rsync sends files to another machine"),
    (r"(?<![\w.-])gh(?![\w.-])\s", "gh acts on GitHub (issue, pull request, release...)"),
    (r"\b(npm|pnpm|yarn)\s+publish\b|\btwine\s+upload\b|\bdocker\s+push\b",
     "the command publishes a package or an image"),
]
# Signs that a shell command writes to a path. With a path outside the
# project, a match asks the user; without one, reading outside is allowed.
WRITE_SIGNS = re.compile(
    r"(?<![0-9&])>{1,2}(?!&)\s*(?!/dev/null)"
    r"|(?<![\w.-])(tee|touch|mkdir|chmod|chown|ln|install|dd|cp|mv|truncate|patch|unzip)(?![\w.-])"
    r"|\b(sed|perl)\s+(-\w*\s+)*-i"
    r"|\btar\b" + SEGMENT + r"\s-?\w*x"
    r"|open\([^)]*['\"][wax]\+?b?['\"]|\.write_(text|bytes)\(|\bwriteFile(Sync)?\b"
)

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


PROFILE = "balanced"
# Questions that the autonomous profile does not ask.
AUTONOMOUS_SKIPS = {"outside_write", "send"}


def ask(reason, kind="other"):
    if PROFILE == "autonomous" and kind in AUTONOMOUS_SKIPS:
        return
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
        # Files saved by tools in this session only (a fetched PDF, a long
        # result). Other sessions may hold another project's data (R10).
        session = re.sub(r"[^A-Za-z0-9-]", "", data.get("session_id") or "")
        self.session_results = os.path.realpath(os.path.join(
            os.path.expanduser("~"), ".claude", "projects", slug, session,
            "tool-results")) if session else None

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


WRITE_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}
READ_TOOLS = {"Read", "Grep", "Glob"}
DRAFT_RE = re.compile(r"^research/([a-z-]+)/v([0-9]+)(-[a-z0-9-]+)?\.md$")


def is_temp(ctx, path):
    """Claude's temporary folders, outside the project folder."""
    return re.match(r"^/tmp/claude(-[^/]+)?(/|$)", path) is not None \
        and not inside(path, ctx.root)


def latest_version(folder):
    numbers = [int(m.group(1)) for name in os.listdir(folder)
               if (m := re.match(r"^v([0-9]+)", name))] if os.path.isdir(folder) else []
    return max(numbers, default=0)


def check_subagent_write(ctx, agent, path):
    if is_temp(ctx, path):
        return
    active = active_project(ctx.root)
    if active:
        base = os.path.join(ctx.root, "projects", active)
        if inside(path, base):
            found = DRAFT_RE.match(os.path.relpath(path, base))
            if found and os.path.exists(os.path.join(ctx.root, "modules", found.group(1) + ".md")):
                folder = os.path.join(base, "research", found.group(1))
                if int(found.group(2)) >= latest_version(folder):
                    return
                decide("deny", f"subagent {agent} may not change an older draft: {path}")
    decide("deny", f"subagent {agent} may write only its own draft"
           f" projects/<active>/research/<module>/v<n>.md (rule R16), not {path}")


def check_write(ctx, data, tool, path):
    projects = os.path.join(ctx.root, "projects")
    rel = os.path.relpath(path, projects) if inside(path, projects) else None
    parts = rel.split(os.sep) if rel else []
    if len(parts) >= 3 and parts[1] == "inputs":
        if tool != "Write" or os.path.exists(path):
            decide("deny", "inputs/ is read-only: the user's documents are never changed")
        ask(f"new file in inputs/ (the user's documents): {path}")
    agent = data.get("agent_type")
    if agent in STUDY_AGENTS:
        check_subagent_write(ctx, agent, path)
        return
    active = active_project(ctx.root)
    if parts and parts[0] not in (".active",) and len(parts) >= 2 and parts[0] != active:
        ask(f"write into another project than the active one ({active}): {path} (rule R10)")
    if active and not rel and not is_temp(ctx, path) and not inside(path, ctx.memory) \
            and not inside(path, os.path.join(ctx.root, "user")):
        ask(f"write into a shared file while project '{active}' is active: {path}."
            " Project data never goes into shared files (rule R10)")


def check_file_tool(ctx, tool, tool_input, data):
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
        if tool in READ_TOOLS and ctx.session_results \
                and inside(path, ctx.session_results):
            continue
        if tool in WRITE_TOOLS and not ctx.allowed(path):
            ask(f"{tool} outside the project folder: {path}", "outside_write")
        if tool in WRITE_TOOLS:
            check_write(ctx, data, tool, path)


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


GIT_COMMIT = re.compile(r"\bgit\b" + SEGMENT + r"\bcommit\b")


def check_commit(ctx, command):
    found = GIT_COMMIT.search(command)
    if not found:
        return
    rest = command[found.end():].split("&&")[0]
    include_unstaged = re.search(r"(^|\s)(-[a-zA-Z]*a[a-zA-Z]*|--all)(\s|$)", rest) is not None
    blocking, doubtful = commit_check.check(ctx.root, include_unstaged)
    if blocking:
        decide("deny", "; ".join(blocking) + " (rule R10)")
    if doubtful:
        ask("; ".join(doubtful) + ". Check it is not private data (rule R10)")


def check_bash(ctx, command):
    check_commit(ctx, command)
    for pattern, reason in DELETE_PATTERNS:
        if re.search(pattern, command):
            ask(reason)
    for pattern, reason in SEND_PATTERNS:
        if re.search(pattern, command):
            ask(reason, "send")
    check_overwrite(ctx, command)
    if not WRITE_SIGNS.search(command):
        return  # Reading outside the project is allowed (user decision 2026-12-08).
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
            ask(f"shell command may write outside the project folder: {path}", "outside_write")


def check_cautious(tool, tool_input):
    """Cautious profile: ask before anything that is not reading."""
    if tool in WRITE_TOOLS:
        ask(f"cautious profile: {tool} writes a file")
    if tool == "Bash" and WRITE_SIGNS.search(tool_input.get("command", "")):
        ask("cautious profile: the shell command writes")
    if tool in (BROWSER_COMPUTER, BROWSER_BATCH):
        ask("cautious profile: action in the browser")


def main():
    try:
        data = json.load(sys.stdin)
        if IMPORT_ERROR:
            ask(f"the guard could not load its helpers ({IMPORT_ERROR!r}), so it asks")
        ctx = Context(data)
        global PROFILE
        PROFILE = permission_profile(ctx.root)
        tool = data.get("tool_name", "")
        tool_input = data.get("tool_input") or {}
        if tool == "Bash":
            check_bash(ctx, tool_input.get("command", ""))
        elif tool == BROWSER_BATCH:
            check_browser_batch(data, tool_input)
        elif tool == BROWSER_COMPUTER:
            deny_subagent_clicks(data)
        else:
            check_file_tool(ctx, tool, tool_input, data)
        if PROFILE == "cautious":
            check_cautious(tool, tool_input)
    except SystemExit:
        raise
    except Exception as error:  # Never let a bug in the guard open the door.
        ask(f"the guard failed ({error!r}), so it asks instead")
    sys.exit(0)


if __name__ == "__main__":
    main()
