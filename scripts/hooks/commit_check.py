#!/usr/bin/env python3
"""Check a git commit for private data (rule R10).

Used two ways:
- by guard.py, before Claude runs `git commit`;
- as a git pre-commit hook, for commits made by hand
  (enable once with: git config core.hooksPath scripts/git-hooks).

Blocks: any file under projects/ or user/, any *.local.md, PLAN.md.
Asks (git hook: blocks): a project name found in the added lines. A name
can be an ordinary word, so this may be a false alarm.
"""

import os
import re
import subprocess
import sys

PRIVATE = re.compile(r"^(projects/|user/)|(^|/)[^/]*\.local\.md$|^PLAN\.md$")


def git(root, *args):
    done = subprocess.run(["git", "-C", root, *args], capture_output=True, text=True)
    return done.stdout if done.returncode == 0 else ""


def project_names(root):
    folder = os.path.join(root, "projects")
    try:
        names = os.listdir(folder)
    except OSError:
        return []
    return [n for n in names if len(n) >= 4 and os.path.isdir(os.path.join(folder, n))]


def check(root, include_unstaged=False):
    """Return (blocking problems, doubtful problems)."""
    files = set(git(root, "diff", "--cached", "--name-only").split("\n"))
    diff = git(root, "diff", "--cached", "-U0")
    if include_unstaged:
        files |= set(git(root, "diff", "--name-only").split("\n"))
        diff += git(root, "diff", "-U0")
    files.discard("")
    blocking = sorted(f"private file in the commit: {f}" for f in files if PRIVATE.search(f))
    added = "\n".join(line[1:] for line in diff.split("\n")
                      if line.startswith("+") and not line.startswith("+++"))
    doubtful = []
    for name in project_names(root):
        words = [w for w in re.split(r"[-_]", name) if w] or [name]
        pattern = r"(?<![A-Za-z0-9])" + r"[-_ ]?".join(map(re.escape, words)) + r"(?![A-Za-z0-9])"
        if re.search(pattern, added, re.IGNORECASE):
            doubtful.append(f"the project name '{name}' appears in the added lines")
    return blocking, doubtful


def main():
    root = git(os.getcwd(), "rev-parse", "--show-toplevel").strip() or os.getcwd()
    blocking, doubtful = check(root)
    for problem in blocking + doubtful:
        print("commit_check: " + problem, file=sys.stderr)
    if blocking or doubtful:
        print("commit_check: commit refused (rule R10). Remove the private data,"
              " or use --no-verify only if you are sure.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
