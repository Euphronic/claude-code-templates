# .claude/hooks/done_guard.py
# Stop hook for Claude Code: no "done" without a "Verified:" line.
# If Claude reports done and the proof line is missing, the hook sends it back
# to work once. It only reads the JSON on stdin and prints JSON; it writes no
# files and uses no network.
# Register it in .claude/settings.json (see settings/settings.example.json).
# Explained at https://euphronic.com/en/vibe-coding/templates/#hlidac
import json
import re
import sys

data = json.loads(sys.stdin.buffer.read().decode("utf-8"))

# Loop guard: if the hook already sent the work back once, let it stop.
if data.get("stop_hook_active"):
    sys.exit(0)

text = data.get("last_assistant_message") or ""
claims_done = re.search(r"\b(done|finished|complete)\b", text, re.IGNORECASE)
has_proof = re.search(r"^Verified:", text, re.MULTILINE)

if claims_done and not has_proof:
    print(json.dumps({
        "decision": "block",
        "reason": "You report done without proof. Verify the result with a test "
                  "and add a line 'Verified: <what you ran and what came out>'.",
    }))
sys.exit(0)
