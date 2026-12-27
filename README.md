# Claude Code templates from Euphronic

Copy-ready files for [Claude Code](https://code.claude.com/docs/en/overview): a starter `CLAUDE.md`, a critic subagent, two small safety hooks, permission settings, one skill, a few custom commands and the prompts I type most often. Every file here was published first on [euphronic.com](https://euphronic.com/en/), where each one comes with the reasoning and the mistakes behind it.

## Who writes this

I'm George. I build my own websites, automations and small tools with Claude Code. I describe what I want, check the result and make the decisions, and the agent writes the code. Euphronic is my open lab about AI at work: prompts, tools, agents, AI automation and workflows. The guides are free, and there is a small shop. George is a pseudonym.

## What's inside

| Path | What it is | Explained on |
|---|---|---|
| `templates/CLAUDE.md` | Starter rules file with six sections | [Templates](https://euphronic.com/en/vibe-coding/templates/#claude-md) |
| `templates/CLAUDE.minimal.md` | A shorter variant with the three parts that helped me most | [My setup](https://euphronic.com/en/vibe-coding/setup/#claude-md) |
| `templates/CLAUDE.cs.md` | Czech version of the starter | [Šablony](https://euphronic.com/vibe-coding/sablony/#claude-md) |
| `agents/critic.md` | Read-only subagent that checks finished work against the brief | [Templates](https://euphronic.com/en/vibe-coding/templates/#kritik) |
| `skills/reply-draft/SKILL.md` | Skill that drafts an email reply and never sends it | [Skills, MCP, plugins](https://euphronic.com/en/vibe-coding/skills-mcp-plugins/#skilly) |
| `commands/` | Custom slash commands plus a cheat sheet of built-in ones | [Slash commands](https://euphronic.com/en/vibe-coding/slash-commands/) |
| `hooks/done_guard.py` | Stop hook: no "done" without a `Verified:` line | [Templates](https://euphronic.com/en/vibe-coding/templates/#hlidac) |
| `hooks/question_guard.py` | PreToolUse hook: search the project before asking you | [My setup](https://euphronic.com/en/vibe-coding/setup/#hooky) |
| `settings/settings.example.json` | Project settings: permissions and both hooks | [Templates](https://euphronic.com/en/vibe-coding/templates/#opravneni) |
| `settings/user-settings.example.json` | Personal settings: model, effort, status line, auto mode rules | [My setup](https://euphronic.com/en/vibe-coding/setup/#settings) |
| `settings/statusline.py` | Status line with model, effort, context and weekly limit | [Context and modes](https://euphronic.com/en/vibe-coding/context-and-modes/#statusline) |
| `prompts/` | 12 proven prompts, 10 before/after prompts, a scheduled-task prompt | [Prompt examples](https://euphronic.com/en/vibe-coding/prompt-examples/) |

Czech versions sit next to the English files with a `.cs` suffix or in a `cs/` folder. A Czech README is in [README.cs.md](README.cs.md).

## How to use them

You don't have to copy files by hand. Paste a template into a Claude Code conversation and tell Claude to save it and adapt it, for example: "Save this as .claude/agents/critic.md and adapt it to my project."

If you prefer to copy files yourself, this is where they go in your project:

| From this repo | To your project |
|---|---|
| `templates/CLAUDE.md` | `CLAUDE.md` (project root) |
| `agents/critic.md` | `.claude/agents/critic.md` |
| `skills/reply-draft/` | `.claude/skills/reply-draft/` |
| `commands/*.md` | `.claude/commands/` |
| `hooks/*.py` | `.claude/hooks/` |
| `settings/settings.example.json` | `.claude/settings.json` |
| `settings/user-settings.example.json`, `settings/statusline.py` | `~/.claude/` (your personal settings) |

Add one piece at a time. In the summer of 2026 I ran more than a hundred skills and dozens of hooks, and my setup got slower and harder to debug. Start with `CLAUDE.md`, then add the hook, the critic or the permissions when you hit the problem each one solves. The full story is in [My setup](https://euphronic.com/en/vibe-coding/setup/).

## Safety

The two hooks read the JSON that Claude Code passes them on standard input and print a short message. They don't write or delete files, run other programs or touch the network. The status line script works the same way. Read any hook before you install it, including these, because Claude Code runs hooks with your user's permissions.

## Checked against the docs

I checked the syntax against the [official Claude Code documentation](https://code.claude.com/docs/en/settings) in November 2026. Claude Code changes quickly, so if something stops working, ask Claude to compare the file with the current documentation.

## Licence and citing

MIT, see [LICENSE](LICENSE). Use, change and share the files freely. If you write about them, please link the matching page on [euphronic.com](https://euphronic.com/en/) rather than this repository, because the page explains why each rule exists.

Questions, fixes or a template that saved you time: [team@euphronic.com](mailto:team@euphronic.com).
