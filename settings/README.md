<!-- What each settings file does. JSON allows no comments, so the notes live here. Explained at https://euphronic.com/en/vibe-coding/templates/#opravneni -->
# Settings

JSON files can't carry comments, so this file explains them.

## `settings.example.json` → `.claude/settings.json` in your project

- **permissions.** `allow` lists what Claude may do without asking, `ask` when it has to ask you first and `deny` what it may never do. The asterisk stands for anything after the command, and deny always wins, so `git push --force` stays forbidden even though a normal push only needs your approval. The rules match the command text, so a variant such as `git push -f` or `rm -fr` slips past the deny rule and falls back to `ask` or a normal prompt. Add the variants you care about. Claude may read, search, edit files and commit, but it can't read passwords and keys or edit the folder with your originals. [Templates](https://euphronic.com/en/vibe-coding/templates/#opravneni)
- **hooks.** The quotes around `${CLAUDE_PROJECT_DIR}` keep the hooks working when the project path contains spaces. Registers `done_guard.py` on the `Stop` event and `question_guard.py` on `PreToolUse` for `AskUserQuestion`. See [../hooks/README.md](../hooks/README.md).
- **cleanupPeriodDays.** Without it, Claude Code deletes conversations older than 30 days.

## `user-settings.example.json` → `~/.claude/settings.json` (personal)

- **model and modelSettings.** Opus 5.5 with high effort. Effort is stored per model under `modelSettings`, and a level saved there wins over a top-level `effortLevel` from older guides. Typing `/effort high` writes it for you. [My setup](https://euphronic.com/en/vibe-coding/setup/#settings)
- **statusLine.** Runs `statusline.py` from `~/.claude/`. [Context and modes](https://euphronic.com/en/vibe-coding/context-and-modes/#statusline)
- **autoMode.soft_deny.** Plain-language rules added to the defaults. Anything on this list makes auto mode stop and leave the decision to you. [My setup](https://euphronic.com/en/vibe-coding/setup/#opravneni)
- **cleanupPeriodDays.** 3650 days, because I come back to old conversations.

Czech versions are in `cs/`. They point to the Czech hook names and the `data/originaly/` folder from the Czech `CLAUDE.md`.
