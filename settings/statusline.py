# ~/.claude/statusline.py
# Status line for Claude Code: model, effort, context fill and weekly limit,
# for example "Opus 5.5 | high | context 42% | week 18%". It only reads the JSON
# Claude Code sends on stdin and prints one line.
# Enable it with the "statusLine" block in settings/user-settings.example.json.
# Explained at https://euphronic.com/en/vibe-coding/context-and-modes/#statusline
import json, sys
d = json.load(sys.stdin)
model = d["model"]["display_name"]
effort = (d.get("effort") or {}).get("level", "-")
context = (d.get("context_window") or {}).get("used_percentage") or 0
week = ((d.get("rate_limits") or {}).get("seven_day") or {}).get("used_percentage")
line = f"{model} | {effort} | context {context:.0f}%"
if week is not None:
    line += f" | week {week:.0f}%"
print(line)
