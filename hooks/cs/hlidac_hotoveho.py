# .claude/hooks/hlidac_hotoveho.py
# Hook pro událost Stop v Claude Code: nepustí „hotovo“ bez řádku „Ověřeno:“.
# Když Claude ohlásí hotovo a důkaz chybí, hook ho jednou vrátí do práce.
# Jen čte JSON ze standardního vstupu a vypíše JSON, nic nezapisuje a nesahá na síť.
# Zapojení do .claude/settings.json: settings/cs/settings.example.json
# Vysvětlení: https://euphronic.com/vibe-coding/sablony/#hlidac
import json
import re
import sys

data = json.loads(sys.stdin.buffer.read().decode("utf-8"))

# Pojistka proti zacyklení: když už hook jednou vrátil práci, pusť dál.
if data.get("stop_hook_active"):
    sys.exit(0)

text = data.get("last_assistant_message") or ""
hlasi_hotovo = re.search(r"\b(hotovo|dokončeno|done)\b", text, re.IGNORECASE)
ma_dukaz = re.search(r"^Ověřeno:", text, re.MULTILINE)

if hlasi_hotovo and not ma_dukaz:
    print(json.dumps({
        "decision": "block",
        "reason": "Hlásíš hotovo bez důkazu. Ověř výsledek zkouškou "
                  "a přidej řádek 'Ověřeno: <co jsi spustil a co vyšlo>'.",
    }))
sys.exit(0)
