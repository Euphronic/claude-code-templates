# .claude/hooks/hlidac_otazek.py
# Hook pro PreToolUse v Claude Code (matcher: AskUserQuestion): otázka na vás
# projde, jen když v ní je řádek „Hledáno:“ s tím, kde Claude hledal odpověď sám.
# Kód 2 otázku zastaví a Claude dostane důvod. Jen čte JSON ze standardního
# vstupu, nic nezapisuje a nesahá na síť. Zkrácená verze z webu.
# Vysvětlení: https://euphronic.com/vibe-coding/nastaveni/#hooky
import json
import sys

# Česká diakritika v hlášce: na Windows jinak stderr nepíše v UTF-8.
sys.stderr.reconfigure(encoding="utf-8")

data = json.loads(sys.stdin.buffer.read().decode("utf-8"))
otazka = json.dumps(data.get("tool_input", {}), ensure_ascii=False)

if "?" in otazka and "Hledáno:" not in otazka:
    print("Nejdřív hledej. Do otázky přidej řádek "
          "'Hledáno: <kde> - <co jsi našel>'.", file=sys.stderr)
    sys.exit(2)  # kód 2 = otázka neodejde, Claude dostane důvod
sys.exit(0)
