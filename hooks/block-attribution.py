"""PreToolUse hook: block a Bash command that contains model attribution (Co-Authored-By trailer or Generated-with line)."""

import json
import re
import sys

ATTRIBUTION = re.compile(r"co-authored-by:[^\n]*(claude|anthropic)|generated with \[?claude code", re.IGNORECASE)

command = json.load(sys.stdin).get("tool_input", {}).get("command", "")
if ATTRIBUTION.search(command):
    print("Blocked: the command contains model attribution. Remove the Co-Authored-By or Generated-with line and run it again.", file=sys.stderr)
    sys.exit(2)
