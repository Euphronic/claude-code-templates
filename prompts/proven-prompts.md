<!-- The 12 sentences I type to Claude most often. Each one fixes one weak spot of the agent. Explained at https://euphronic.com/en/vibe-coding/templates/#prompty -->
# Proven prompts

Copy them word for word. Each one targets one specific weak spot of an AI agent.

## 1. Plan first

When: for anything bigger than one small tweak.

```text
Before you start, write me a plan as a list. Don't change anything until I approve it.
```

## 2. Proof, not promises

When: every time Claude reports that it's done.

```text
Show me proof that it works. What exactly did you run and what came out?
```

## 3. Search, then ask

When: Claude asks about something it already has in the project.

```text
Before you ask me, search the project and the notes. In your question, say where you looked and what you found.
```

## 4. A second look

When: before handing over anything that matters.

```text
Run the critic on this. Give it only the brief and the result, not your opinion of how it went.
```

## 5. Repetition becomes a skill

When: you are explaining the same procedure for the third time.

```text
This is the third time we've done this. Turn it into a skill so you do it the same way next time.
```

## 6. A lesson into the rules

When: right after a mistake you never want to see again.

```text
Add the lesson from this mistake to CLAUDE.md. One sentence, written as a rule.
```

## 7. A safeguard instead of reminders

When: you keep reminding Claude of the same thing.

```text
I keep reminding you of this. Propose a hook that will check it for you. First describe exactly what it will do.
```

## 8. In plain words, please

When: you don't understand what actually changed.

```text
Explain what you changed as if I couldn't code. Three sentences at most.
```

## 9. Split it and run in parallel

When: a big task is made of independent parts.

```text
Split this into independent parts and run subagents on them in parallel. Give each one its own files; two agents must never edit the same file.
```

## 10. Memory clean-up

When: every few weeks, or when Claude follows outdated rules.

```text
Go through memory and CLAUDE.md and find what no longer applies or contradicts itself. Show me the list before you delete anything.
```

## 11. Handover to a new conversation

When: the context is filling up and you want a clean start.

```text
Sum up the state in five points: what is done, what is in progress, what is waiting for me and which files changed.
```

## 12. Numbers from a script

When: for every calculation that something depends on.

```text
Don't calculate this number in your head. Write a script for it and show me both the input and the result.
```
