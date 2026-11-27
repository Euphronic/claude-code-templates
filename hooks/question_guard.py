# .claude/hooks/question_guard.py
# PreToolUse hook for Claude Code (matcher: AskUserQuestion): a question to you
# only goes through if it contains a "Searched:" line saying where Claude looked
# for the answer itself. Exit code 2 stops the question and gives Claude the
# reason. It only reads the JSON on stdin; it writes no files and uses no network.
# This is the shortened version shown on the site.
# Explained at https://euphronic.com/en/vibe-coding/setup/#hooky
import json
import sys

data = json.loads(sys.stdin.buffer.read().decode("utf-8"))
question = json.dumps(data.get("tool_input", {}), ensure_ascii=False)

if "?" in question and "Searched:" not in question:
    print("Search first. Add a line "
          "'Searched: <where> - <what you found>' to the question.", file=sys.stderr)
    sys.exit(2)  # code 2 = the question is not sent, Claude gets the reason
sys.exit(0)
