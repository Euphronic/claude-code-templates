<!-- What each hook does and how to install it. Explained at https://euphronic.com/en/vibe-coding/setup/#hooky -->
# Hooks

A hook is a safeguard that Claude Code itself runs at a set moment, for example before Claude uses a tool or when it wants to stop. Claude Code runs it every time, even when the model forgets the rule. Background: [My setup](https://euphronic.com/en/vibe-coding/setup/#hooky).

| File | Event | What it does |
|---|---|---|
| `done_guard.py` | `Stop` | Sends Claude back to work once if it says "done" without a `Verified:` line |
| `question_guard.py` | `PreToolUse`, matcher `AskUserQuestion` | Lets a question through only with a `Searched:` line |
| `cs/hlidac_hotoveho.py`, `cs/hlidac_otazek.py` | same | Czech versions with `Ověřeno:` and `Hledáno:` |

Install: copy the script to `.claude/hooks/` in your project and add the matching block from `settings/settings.example.json` to `.claude/settings.json`. The hooks need Python 3 on your `PATH` as `python`. On macOS and most Linux systems the command is `python3`, so change it in the settings file.

Both scripts only read the JSON that Claude Code sends on standard input and print a message. They write no files, delete nothing, start no other programs and make no network calls.

Two lessons I paid for: a hook must not fail silently, or you'll believe it protects you long after it stopped working; and a hook that sends work back needs a loop guard, which is what `stop_hook_active` does in `done_guard.py`.
