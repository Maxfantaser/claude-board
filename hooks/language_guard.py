#!/usr/bin/env python3
"""Claude Code PreToolUse hook: "language guard".

If the owner reads the agent feed in one language (say Russian, Greek or Arabic), Claude tends to drift
into English when it briefs subagents or describes commands. This hook blocks such calls (exit code 2)
until the visible text is written in the owner's script.

Configure with environment variables (e.g. in .claude/settings.json "env"):
  BOARD_SCRIPT     cyrillic | greek | arabic | hebrew | devanagari | cjk | latin   (default: cyrillic)
  BOARD_MIN_SHARE  minimum share of letters in that script, 0..1                    (default: 0.45)
  BOARD_LANG_NAME  human-readable language name for the message                     (default: "the owner's language")

Code in backticks, URLs, paths and file names are ignored when counting.
"""
import json
import os
import re
import sys

SCRIPTS = {
    "cyrillic": r"[\u0400-\u04FF]",
    "greek": r"[\u0370-\u03FF]",
    "arabic": r"[\u0600-\u06FF]",
    "hebrew": r"[\u0590-\u05FF]",
    "devanagari": r"[\u0900-\u097F]",
    "cjk": r"[\u3040-\u30FF\u4E00-\u9FFF\uAC00-\uD7AF]",
    "latin": r"[A-Za-z\u00C0-\u024F]",
}
script = os.environ.get("BOARD_SCRIPT", "cyrillic").lower()
MIN_SHARE = float(os.environ.get("BOARD_MIN_SHARE", "0.45"))
LANG = os.environ.get("BOARD_LANG_NAME", "the owner's language")
TARGET = re.compile(SCRIPTS.get(script, SCRIPTS["cyrillic"]))
LETTER = re.compile(r"[^\W\d_]")

try:
    d = json.load(sys.stdin)
except Exception:
    sys.exit(0)
tool, inp = d.get("tool_name", ""), d.get("tool_input", {}) or {}

texts = []
if tool in ("Agent", "Task"):
    texts = [inp.get("description", ""), inp.get("prompt", "")]
elif tool == "Bash":
    texts = [inp.get("description", "")]
elif tool == "SendMessage":
    texts = [inp.get("message", ""), inp.get("summary", "")]
elif tool in ("TaskCreate", "TaskUpdate"):
    texts = [inp.get("subject", ""), inp.get("description", ""), inp.get("activeForm", "")]

for t in texts:
    if not t:
        continue
    plain = re.sub(r"`[^`]*`|https?://\S+|/[\w./\-]+|\b[\w-]+\.(?:py|js|ts|json|md|css|html|sh|png|webp|mp4)\b", " ", t)
    letters = LETTER.findall(plain)
    if len(letters) < 12:
        continue
    share = sum(1 for ch in letters if TARGET.match(ch)) / len(letters)
    if share < MIN_SHARE:
        print(
            f"Language guard: the owner reads this feed in {LANG}. Rewrite the description / brief in {LANG} "
            "(code, paths and names may stay as they are).",
            file=sys.stderr,
        )
        sys.exit(2)
sys.exit(0)
