<!-- Prompt for a scheduled task (/schedule) that reports failures and also reports when all is well. Explained at https://euphronic.com/en/vibe-coding/routines/ -->
# Scheduled task prompt

A routine that stops running tells you nothing. Ask it to report every time, so silence can only mean it didn't run. Set it up with `/schedule` or describe the schedule to Claude in plain words.

```text
Every working day at 7:30, go through the new files in the Inputs folder
and send me a summary in five points.
If anything fails, start the message with the word ERROR and say exactly what.
If there is nothing new, just write "No changes".
Always send the message, so I know you ran.
```
