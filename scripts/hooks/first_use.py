#!/usr/bin/env python3
"""UserPromptSubmit hook: send a first-time user to /setup.

While the setup is not finished (user/settings.json missing, or without
"setup_complete": true), every message except /setup reaches the main agent
with an instruction: explain /setup and propose to run it, nothing else.
The message is not blocked, so the welcome stays friendly.
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import project_root, user_settings  # noqa: E402

INSTRUCTION = (
    "market-analyser: first use, the setup is not finished. Do not do what the message asks. "
    "In the user's language (the language of their message), greet them briefly, say in one "
    "or two sentences what the tool does, explain that /setup must run first (prerequisites, "
    "permissions, settings; a few minutes, mostly multiple choice), and offer to start it now "
    "with a multiple-choice question (start /setup now, or later). If they accept, run the "
    "setup skill."
)


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        data = {}
    prompt = (data.get("prompt") or "").strip()
    if prompt.startswith("/setup"):
        return
    if user_settings(project_root(data)).get("setup_complete") is True:
        return
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "UserPromptSubmit",
            "additionalContext": INSTRUCTION,
        }
    }))


if __name__ == "__main__":
    main()
