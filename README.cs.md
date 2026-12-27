# Šablony pro Claude Code od Euphronic

Soubory pro [Claude Code](https://code.claude.com/docs/en/overview), které si můžete rovnou zkopírovat: startovní `CLAUDE.md`, kritika jako subagenta, dva malé hooky jako pojistky, oprávnění, jeden skill, pár vlastních příkazů a prompty, které píšu nejčastěji. Všechno tu nejdřív vyšlo na [euphronic.com](https://euphronic.com/), kde ke každému souboru najdete i důvod, proč ho mám, a chybu, ze které vznikl.

## Kdo to píše

Jsem George. Vlastní weby, automatizace a malé nástroje si stavím s Claude Code: já popíšu, co chci, zkontroluju výsledek a rozhodnu, a kód píše agent. Euphronic je moje otevřená laboratoř o AI v práci: prompty, nástroje, agenti, AI automatizace a workflow. Návody jsou zdarma a je tu i malý obchod. George je pseudonym.

## Co tu najdete

| Cesta | Co to je | Vysvětlení na webu |
|---|---|---|
| `templates/CLAUDE.cs.md` | Startovní soubor s pravidly, šest částí | [Šablony](https://euphronic.com/vibe-coding/sablony/#claude-md) |
| `templates/CLAUDE.md`, `templates/CLAUDE.minimal.md` | Anglická verze a zkrácená varianta se třemi částmi, které se mi nejvíc osvědčily | [Moje nastavení](https://euphronic.com/vibe-coding/nastaveni/#claude-md) |
| `agents/cs/kritik.md` | Subagent, který hotovou práci jen čte a porovná se zadáním | [Šablony](https://euphronic.com/vibe-coding/sablony/#kritik) |
| `skills/cs/koncept-odpovedi/SKILL.md` | Skill na koncept odpovědi na e-mail, nikdy nic neodešle | [Co používám](https://euphronic.com/vibe-coding/co-pouzivam/#skilly) |
| `commands/` | Vlastní slash příkazy a tahák vestavěných příkazů | [Příkazy](https://euphronic.com/vibe-coding/prikazy/) |
| `hooks/cs/hlidac_hotoveho.py` | Hook pro událost Stop, nepustí „hotovo“ bez řádku `Ověřeno:` | [Šablony](https://euphronic.com/vibe-coding/sablony/#hlidac) |
| `hooks/cs/hlidac_otazek.py` | Hook pro PreToolUse, otázka projde jen s řádkem `Hledáno:` | [Moje nastavení](https://euphronic.com/vibe-coding/nastaveni/#hooky) |
| `settings/cs/settings.example.json` | Nastavení projektu s oprávněními a oběma hooky | [Šablony](https://euphronic.com/vibe-coding/sablony/#opravneni) |
| `settings/cs/user-settings.example.json` | Osobní nastavení s modelem, úsilím, stavovým řádkem a pravidly pro auto mode | [Moje nastavení](https://euphronic.com/vibe-coding/nastaveni/#settings) |
| `settings/statusline.py` | Stavový řádek s modelem, úsilím, kontextem a týdenním limitem | [Kontext a režimy](https://euphronic.com/vibe-coding/kontext-a-rezimy/#statusline) |
| `prompts/*.cs.md` | 12 osvědčených promptů, 10 zadání z Před a po a zadání plánované úlohy | [Před a po](https://euphronic.com/vibe-coding/pred-a-po/) |

## Jak je použít

Nic nemusíte kopírovat ručně. Stačí šablonu vložit do konverzace v Claude Code a říct Claudovi, ať ji uloží a upraví pro váš projekt, třeba „Ulož tohle jako .claude/agents/kritik.md a uprav to pro můj projekt.“

Když soubory kopírujete sami, `CLAUDE.cs.md` patří do kořene projektu pod názvem `CLAUDE.md`, agenti do `.claude/agents/`, skilly do `.claude/skills/`, příkazy do `.claude/commands/`, hooky do `.claude/hooks/` a `settings.example.json` do `.claude/settings.json`. Osobní nastavení a `statusline.py` patří do `~/.claude/`.

Nepřidávejte všechno najednou. V létě 2026 jsem měl přes sto skillů a desítky hooků a nastavení se tím zpomalilo a špatně se v něm hledaly chyby. Začněte souborem `CLAUDE.md` a hook, kritika nebo oprávnění přidávejte po jednom, až narazíte na problém, který řeší. Celý příběh popisuju v [Moje nastavení](https://euphronic.com/vibe-coding/nastaveni/).

## Bezpečnost

Oba hooky jen čtou JSON, který jim Claude Code pošle na standardní vstup, a vypíšou krátkou zprávu. Nic nezapisují ani nemažou, nespouštějí jiné programy a nesahají na síť, a stejně tak skript stavového řádku. Každý hook si před instalací přečtěte, i tyhle, protože Claude Code je spouští s oprávněními vašeho uživatele.

## Ověřeno proti dokumentaci

Syntaxi jsem v listopadu 2026 ověřil proti [oficiální dokumentaci Claude Code](https://code.claude.com/docs/en/settings) (anglicky). Claude Code se ale rychle mění, takže když něco přestane fungovat, řekněte Claudovi, ať soubor porovná s aktuální dokumentací.

## Licence a citace

Licence MIT, viz [LICENSE](LICENSE). Soubory můžete volně používat, upravovat i sdílet. Když o nich budete psát, odkažte prosím na příslušnou stránku na [euphronic.com](https://euphronic.com/), protože tam je vysvětlené, proč které pravidlo existuje.

Dotazy, opravy nebo šablonu, která vám ušetřila čas, pište na [team@euphronic.com](mailto:team@euphronic.com).
