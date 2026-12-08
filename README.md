# Skills

## ovy-sk-dokumentacia

Skill pre Claude Code: dokumentácia školských projektov pre ovy.sk

Tento balík umožní zdokumentovať ďalšie školské projekty rovnakým spôsobom ako Hľadač piesní: jeden HTML súbor pre učiteľa v modrom štýle ovy.sk, komprimované fotky a video a text e-mailu.

## Čo je v repe

| Súbor | Čo to je |
|---|---|
| `skills/ovy-sk-dokumentacia/SKILL.md` | skill pre Claude Code: postup, štruktúra príspevku, štýl, pravidlá a vzor e-mailu |
| `skills/ovy-sk-dokumentacia/ovy_blocks.py` | knižnica, ktorá generuje bloky WordPressu v štýle ovy.sk (modrá tabuľka, tmavomodrý kód, sivý rámček, emoji nadpisy) |
| `skills/ovy-sk-dokumentacia/priklad.py` | krátky ukážkový príspevok so všetkými typmi blokov |
| `skills/ovy-sk-dokumentacia/foto_kompresia.ps1` | zmenší fotky na web a e-mail (bez sťahovania čohokoľvek) |
| `examples/ukazka-hladac-piesni-ovy.html` | hotový príspevok o Hľadači piesní, na ktorý sa dá pozrieť ako na vzor |

## Ako to nainštalovať

Skopíruj priečinok `skills/ovy-sk-dokumentacia` do `%USERPROFILE%\.claude\skills\ovy-sk-dokumentacia\` (Windows) alebo `~/.claude/skills/ovy-sk-dokumentacia/` (macOS/Linux). Python 3 stačí, žiadne ďalšie balíky netreba.

## Ako ho použiť

V Claude Code otvor priečinok s novým projektom a napíš napríklad:

> Zdokumentuj tento projekt pre ovy.sk v tom istom štýle ako Hľadač piesní. Autori: <mená>, škola: <škola>. Fotky sú v <priečinok>.

Claude si skill načíta sám. Môžeš ho zavolať aj priamo príkazom `/ovy-sk-dokumentacia`. Postup, ktorým prejde:

1. Zistí od teba autorov, školu, odkazy, fotky a video a ako vznikol nápad a kto čo robil (kvôli čestnému priznaniu použitia AI).
2. Zmenší fotky a video.
3. Z kódu a zapojenia projektu napíše príspevok v blokoch WordPressu.
4. Skontroluje, že v texte nie je API kľúč ani heslo, a zobrazí náhľad.
5. Dá ti HTML súbor, zip s médiami a text e-mailu pre učiteľa.

## Ako to vloží učiteľ

1. Nový príspevok na ovy.sk.
2. Menu ⋮ vpravo hore, voľba Kód editor (alebo Ctrl+Shift+Alt+M).
3. Vložiť celý obsah HTML súboru a prepnúť späť do vizuálneho editora.
4. Doplniť názov (napr. „02.J Projekt: ...“), kategóriu a publikovať.

## Dizajn v skratke

- Tabuľky: modrá hlavička `#00a0e3`, biele tučné písmo, sivé orámovanie.
- Kód a výpisy: tmavomodrý podklad `#172070`, biele písmo, komentáre svetlomodro.
- Sivý rámček so stredovým tmavomodrým textom pre „Dôležitú myšlienku“.
- Nadpisy sekcií majú emoji, medzi sekciami sú oddeľovače.
- Sekcie: Princíp, Hardvér, Zapojenie, Schéma, Upozornenie, Ako to funguje, Kód, Výstup, Prečo je to dobré pre výučbu, Úlohy pre žiakov, Dôležitá myšlienka, Rozšírenie, Obmedzenia, Kompetencie, Autori.

## Na čo si dať pozor

- **Tajné údaje.** API kľúče a heslá nikdy do textu. Knižnica ich pri ukladaní kontroluje, ale pozri si text aj ty.
- **Pravdivé priznanie AI.** Sekciu „Autori a ako projekt vznikol“ napíš podľa skutočnosti: čo bol váš nápad a rozhodnutia a čo pomohol robiť Claude Code.
- **Médiá.** Obrázky a video odkazujú na hosting projektu (u Hľadača piesní Vercel). Ak by stránka zanikla, na ovy.sk by zmizli. Učiteľ ich môže namiesto toho nahrať do knižnice médií.
- **Číslo príspevku a triedu** určí učiteľ. Neurčuj ich za neho.
- **Cudzie archívy** (napr. zip s názvom Gmail) neotváraj bez rozmyslu, môžu obsahovať súkromné e-maily.
- **Názov školy a mená** si po vygenerovaní skontroluj.
