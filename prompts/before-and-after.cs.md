<!-- Deset lepších zadání, každé s kontextem, cílem, omezením, podmínkou hotového a důkazem. Slabé verze a co z nich vznikne, najdete na stránce: https://euphronic.com/vibe-coding/pred-a-po/ -->
# Deset lepších zadání

Dobré zadání říká, co chcete, pro koho to je, z čeho se vychází, jaká jsou omezení a podle čeho poznáte, že je hotovo. Podrobnosti přepište na svoje. Na stránce výše najdete ke každému zadání i slabou verzi a to, co z ní typicky vznikne.

## 1. Jednoduchý web

Chcete jednostránkový web pro malý podnik, třeba kavárnu.

```text
Postav mi jednostránkový web pro malou kavárnu v centru města.
Kdo ho čte: lidé z okolí, kteří hledají, kdy máme otevřeno a kde nás najdou.
Cíl: aby zavolali nebo přišli. Nejdůležitější je telefon a adresa.
Obsah: název, jedna věta o nás, otevírací doba, adresa s odkazem na mapu, telefon.
Omezení: čisté HTML a CSS, žádné frameworky, jedno písmo, žádné animace.
Údaje, které neznáš, nevymýšlej. Označ je [DOPLNIT].
Hotovo je, když stránka sedí v náhledu na šířce 390 i 1366 pixelů a nic nepřetéká.
Na konci mi pošli snímek z obou šířek.
```

## 2. Oprava chyby

Na webu přestal fungovat kontaktní formulář.

```text
Na stránce Kontakt se po kliknutí na Odeslat nic nestane.
Formulář se neodešle a nezobrazí se ani chyba.
Včera to fungovalo. Dnes jsme měnili hlavičku webu.
Chybová hláška, kterou vidím: [vložte text chyby nebo snímek]
Nejdřív najdi příčinu a napiš mi ji jednou větou. Do té doby nic neměň.
Pak oprav jen to, co chybu způsobuje.
Hotovo je, když formulář v náhledu odešle zkušební zprávu.
Ukaž mi, co jsi spustil a co vyšlo.
```

## 3. Přehled z Excelu

Máte tabulku výdajů a chcete z ní měsíční přehled.

```text
V souboru data/vydaje-2026.xlsx je list Výdaje se sloupci Datum, Kategorie a Částka.
Chci přehled: součet výdajů za každý měsíc a každou kategorii,
jako tabulku měsíce × kategorie.
Čísla nepočítej z hlavy. Napiš na to skript a ukaž mi ho.
Původní soubor jen čti. Výsledek ulož jako nový soubor prehled-2026.xlsx.
Hotovo je, když součet celé tabulky sedí s celkovým součtem sloupce Částka.
Napiš mi obě čísla.
```

## 4. Koncept e-mailu

Potřebujete dodavateli odpovědět, že posouváte termín.

```text
Níže je celé vlákno s dodavatelem: [vložte vlákno]
Jsem jeho zákazník a spolupracujeme dlouho.
Cíl: posunout termín dodání o týden a zachovat dobré vztahy.
Tón: vykání, věcně, nejvýš 120 slov.
Nic neslibuj, co ve vlákně není. Co nevíš, označ [DOPLNIT].
Napiš jen koncept, nic neodesílej.
Pod koncept vypiš body, na které odesílatel čeká odpověď,
a u každého, kde na něj v konceptu odpovídáš.
```

## 5. Shrnutí dlouhého PDF

Máte čtyřicetistránkovou smlouvu a málo času.

```text
Přikládám nájemní smlouvu, má 40 stran.
Potřebuju se rozhodnout, jestli ji podepsat.
Zajímají mě hlavně výpovědní lhůty, pokuty a kdo platí opravy.
Shrň ji do nejvýš 10 bodů. U každého bodu uveď číslo strany.
Odděl, co ve smlouvě doslova stojí, od toho, jak to vykládáš ty.
Na konci vypiš, co je nejasné nebo chybí.
Když nějakou část nedokážeš přečíst, napiš to.
```

## 6. Malá automatizace

Faktury v PDF chcete mít přehledně v jedné tabulce.

```text
Do složky Faktury mi chodí faktury v PDF.
Chci skript, který z každé nové faktury vytáhne dodavatele,
datum splatnosti a částku a připíše je jako řádek do souboru faktury.csv.
Omezení: PDF jen čti, nic nepřesouvej, nemaž a neodesílej.
Když údaj nenajdeš, nech buňku prázdnou a zapiš to do souboru chyby.txt.
Hotovo je, když skript projde tři vzorové faktury ve složce Faktury/test
a ukážeš mi výsledný soubor faktury.csv.
Pak mi vysvětli, jak ho spustím sám.
```

## 7. Změna vzhledu

Stránka funguje, ale něco se vám na ní nelíbí.

```text
Přikládám snímek hlavní stránky. Červeně jsem zakroužkoval, co se mi nelíbí.
1. Nadpis je moc velký, zmenši ho zhruba o třetinu.
2. Tlačítko Objednat zaniká. Dej mu barvu akcentu webu.
3. Mezi sekcemi je málo místa.
Nic jiného neměň: barvy, písmo ani texty.
Zkontroluj to v náhledu na mobilu i na počítači, ve světlém i tmavém režimu.
Pošli mi snímek před a po.
```

## 8. Kontrola bezpečnosti

Než web nebo nástroj zveřejníte, chcete vědět, jestli v něm nejsou díry.

```text
Projdi projekt z pohledu bezpečnosti. Nic neopravuj, jen hledej.
Zkontroluj hlavně:
- hesla a API klíče v kódu a v historii gitu,
- jestli je .env v .gitignore,
- co je na webu veřejně vidět a nemá být,
- formuláře: co se stane, když někdo pošle nesmysl nebo hodně dlouhý text.
U každého nálezu uveď soubor, řádek, závažnost a návrh opravy.
Seřaď nálezy od nejzávažnějšího.
Když nic nenajdeš, napiš, co přesně jsi prošel.
```

## 9. Ověření faktu

Potřebujete aktuální číslo, třeba cenu služby.

```text
Zjisti aktuální ceny plánů Claude pro jednotlivce.
Hledej jen na oficiálním ceníku Anthropicu.
U každé ceny uveď odkaz a datum, kdy jsi ji viděl.
Napiš, jestli je cena s DPH, nebo bez.
Odděl, co jsi ověřil na stránce, od toho, co odhaduješ.
Když se zdroje rozcházejí, ukaž oba.
```

## 10. Větší přestavba

Web roste a chcete ho celý zpřehlednit.

```text
Chci web přehlednější, hlavně menu a stránku s ceníkem.
Nejdřív mi napiš plán v bodech. Nic neměň, dokud ho neschválím.
Rozděl práci na malé kroky. Po každém kroku udělej commit a ukaž mi náhled.
Na co nesahej: texty, adresy stránek a kontaktní formulář.
Hotovo je, když build projde bez chyby a všechny odkazy fungují.
```
