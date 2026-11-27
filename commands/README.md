<!-- Custom commands in this folder and a cheat sheet of built-in slash commands. Explained at https://euphronic.com/en/vibe-coding/slash-commands/ -->
# Slash commands

## Custom commands in this folder

Copy the `.md` files to `.claude/commands/` in your project. The file name becomes the command, and anything you type after it lands in `$ARGUMENTS`.

| Command | What it does |
|---|---|
| `/handoff` | Sums up the state in five points and saves it to `HANDOFF.md` before a new conversation |
| `/plan-first <task>` | Writes a plan and changes nothing until you approve it |
| `/proof` | Asks what Claude ran and what came out |
| `/memory-cleanup` | Lists outdated or contradictory rules before anything gets deleted |

Claude Code now treats a skill as a slash command too. When you repeat the same procedure for the third time, ask Claude to turn it into a skill, like `skills/reply-draft/`.

## Built-in commands worth knowing

`/help` shows the full list. These are the ones I use or recommend:

- **Start of a project.** `/init` reads the project and writes `CLAUDE.md`; `/doctor` checks the installation and settings.
- **Model and effort.** `/model` switches the model, `/effort` sets how hard Claude thinks (low, medium, high, xhigh, max), `/fast` turns on fast mode.
- **Plan and goal.** `/plan` turns on plan mode, where Claude only reads and proposes; `/goal` sets a goal Claude works towards until it's met.
- **Context.** `/context` shows what fills the conversation, `/compact` summarises it and keeps what you name, `/clear` starts fresh, `/btw` asks a side question that stays out of the conversation.
- **Going back.** `/rewind` undoes the last step in the conversation and the files; `/resume` opens an older conversation.
- **Review.** `/code-review` checks pending changes, `/security-review` looks at them from a security angle.
- **Settings.** `/permissions`, `/hooks`, `/statusline`, and `/fewer-permission-prompts`, which suggests what to allow permanently.
- **Limits, memory, voice.** `/usage`, `/memory`, `/voice`.

Examples, with the task or detail after the command:

```text
/plan add a page with a contact form to the website
/effort medium
/compact keep tasks in progress and the paths to changed files
/btw what is the project rules file called?
/goal all tests pass and the build finishes without errors
```

More on context, effort and modes: [Context and modes](https://euphronic.com/en/vibe-coding/context-and-modes/). The full list is in the [official documentation](https://code.claude.com/docs/en/commands).
