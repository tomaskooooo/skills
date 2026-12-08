---
name: ovy-sk-dokumentacia
description: Vytvorí dokumentáciu školského projektu (Arduino, elektronika, programovanie) ako jeden HTML súbor pre stránku ovy.sk (WordPress, bloky Gutenberg) v štýle ovy.sk (modrá hlavička tabuliek, tmavomodrý kód, emoji nadpisy, sivý rámček s myšlienkou), ktorý učiteľ vloží do editora jedným krokom. Použi, keď používateľ chce projekt zdokumentovať pre ovy.sk, pre učiteľa, "v štýle ovy.sk", alebo chce podklady (text, HTML, komprimované fotky a video, e-mail) na pridanie na školskú stránku.
---

# Dokumentácia projektu pre ovy.sk

ovy.sk je školský web učiteľa Pavla Nemca (odborný výcvik, GDMPS). Je to WordPress s blokmi. Učiteľ pridáva príspevky tak, že vloží HTML do "Kód editora". Tento skill z projektu vyrobí taký HTML súbor.

## Čo dodať používateľovi

1. `<projekt>-ovy.html`: obsah príspevku v blokoch WordPressu (UTF-8 s BOM).
2. Komprimované fotky a video (zip do cca 5 MB, aby sa zmestil do e-mailu).
3. Hotový text e-mailu pre učiteľa.
4. Pri mediách odkaz buď na hosting projektu (napr. Vercel), alebo súbory na ručné nahratie do knižnice médií.

Nič nenahrávaj na GitHub ani nikam inam, kým o to používateľ nepožiada. Súbor aj zip ulož do Downloads používateľa a pošli ich nástrojom na posielanie súborov.

## Postup

1. **Zisti podklady.** Opýtaj sa len na to, čo nevieš zistiť z projektu: autori a škola, odkaz na GitHub alebo webstránku, fotky a video, ako vznikol nápad a ako sa používala AI. Číslo príspevku (napr. "02.J") a triedu určí učiteľ, neurčuj ich.
2. **Pozri sa na vzory.** Ak máš prístup na internet, prečítaj si 1 až 2 aktuálne príspevky z ovy.sk (napr. 02.H Hra LED Reaction, 02.I Alkohol tester) a prispôsob štruktúru. Vzor sa môže časom zmeniť.
3. **Zmenši médiá.** Fotky: `foto_kompresia.ps1` (v tomto priečinku, nič nesťahuje). Video: ffmpeg, pozri nižšie.
4. **Napíš obsah** cez `ovy_blocks.py` (pozri `priklad.py`). Kód a zapojenie čerpaj zo skutočných súborov projektu, nič nepreklepávaj z hlavy.
5. **Skontroluj.** `Doc.save()` overí vyváženosť blokov a že v texte nie je tajný údaj. Pozri si výsledok v prehliadači cez lokálny server (pozri "Náhľad").
6. **Odovzdaj** súbory a návod pre učiteľa (pozri "Návod pre učiteľa") a návrh e-mailu.

## Štruktúra príspevku (podľa vzorov ovy.sk)

Úvod (pred značkou "Čítať ďalej"): jedna veta "Cieľom ... je" a 3 až 5 odrážok. Potom sekcie, každá nadpisom h2 s emoji a oddeľovačom pred ňou:

| Sekcia | Obsah |
|---|---|
| 💡 Princíp projektu | čo zariadenie robí, v odrážkach |
| 📸 Ako to vyzerá | fotky a video |
| 🧰 Potrebný hardvér | zoznam súčiastok, podnadpis "Softvér a účty" |
| 🔌 Zapojenie obvodu | podnadpisy h3 pre každý modul, pri každom tabuľka (pin, zapojiť na) |
| 🧩 Schéma zapojenia (textová) | šípková schéma v tmavomodrom bloku |
| 🔥 Dôležité upozornenie | čo pri hodine nezabudnúť, veta s 👉 |
| ⚙️ Ako to funguje | očíslované kroky |
| 💻 Kód | celý kód v tmavomodrom bloku |
| 🖥️ Príklad výstupu | výpis z terminálu |
| 🎓 Prečo je to dobré pre výučbu | čo projekt učí |
| 📝 Úlohy pre žiakov | h3: 1. Jednoduché, 2. Stredné |
| 🧠 Dôležitá myšlienka | jedna veta v sivom rámčeku |
| ⭐ Rozšírenie (pre rýchlejších žiakov) | ťažké úlohy |
| ⚠️ Obmedzenia | čo nefunguje dokonale |
| 🎯 Kompetencie + dôvod pre školu | čo rozvíja |
| 👥 Autori a ako projekt vznikol | pozri nižšie |

Nie je potrebné použiť všetky sekcie. Vynechaj tie, ktoré projekt nepotrebuje. Texty píš po slovensky, jednoducho, v krátkych vetách.

## Vizuálny štýl (modrý dizajn ovy.sk)

Štýl nesie `ovy_blocks.py`, nemusíš ho vymýšľať:

- **Tabuľky:** modrá hlavička `#00a0e3` s bielym tučným písmom, tenké sivé orámovanie, sivý text `#555` v bunkách.
- **Kód a výpisy:** tmavomodrý podklad `#172070`, biele písmo, neproporčný font, komentáre svetlomodro `#8fb1ff`.
- **Sivý rámček:** podklad `#f0f0f0`, stredový tučný tmavomodrý text (pre "Dôležitá myšlienka").
- **Nadpisy:** bežné bloky nadpisov s emoji na začiatku h2, farbu a veľkosť dodá téma ovy.sk.
- Tabuľky, kód a rámčeky idú ako bloky "Vlastné HTML" s inline štýlmi, aby ich WordPress pri vložení nepokazil a vyzerali rovnako na každej téme.

## Pravidlá, ktoré predišli chybám

- **Žiadne tajomstvá.** API kľúče, heslá ani tokeny sa nesmú dostať do textu ani do kódu v ňom. `Doc.save(secrets=[...])` skontroluje aj konkrétne reťazce a všeobecne zablokuje 32-znakové hex kľúče. Ak projekt číta kľúč zo súboru alebo premennej, v texte to iba opíš.
- **Kódovanie.** Súbor ukladaj ako UTF-8 s BOM (robí to `save`). Bez toho prehliadač pri otvorení súboru ukáže pokazenú diakritiku.
- **Súbor je čistý fragment.** Bez `<html>`, `<head>` ani `<body>` a bez úvodných komentárov, aby sa pri vložení nič navyše neprilepilo do príspevku. Názov a kategóriu zadá učiteľ v editore, odporuč mu ich v e-maile.
- **Médiá.** Obrázky a video v príspevku odkazujú absolútnou adresou (napr. na hosting projektu). Povedz používateľovi, že keď tá stránka zanikne, obrázky na ovy.sk prestanú fungovať, a že ich učiteľ môže namiesto toho nahrať do knižnice médií.
- **Pôvodné súbory nemeň.** Pracuj s kópiami fotiek a videa.
- **Stiahnutie nástrojov** (napr. `pip install imageio-ffmpeg` pre ffmpeg) vždy najprv odsúhlas s používateľom, uveď zdroj a veľkosť.
- **Cudzie archívy** (napr. zip s názvom "Gmail") neotváraj bez potvrdenia používateľa, môžu obsahovať súkromné e-maily. Požiadaj o samostatný priečinok s fotkami.
- **Priznaj použitie AI pravdivo.** Sekcia "Autori a ako projekt vznikol" musí zodpovedať skutočnosti. Spýtaj sa, čo je ich nápad a čo robila AI, a použi ich formuláciu. Pri projektoch s Claude Code napíš napr.: nápad a rozhodnutia boli ich, kód a pomoc s ladením vznikli s Claude Code (AI asistent od Anthropic).
- **Názov školy a mená** prepíš presne tak, ako ich používateľ napísal, a na konci mu ich daj skontrolovať.

## Zmenšenie médií

Fotky (Windows, bez sťahovania):

```powershell
& "$env:USERPROFILE\.claude\skills\ovy-sk-dokumentacia\foto_kompresia.ps1" -Zdroj "C:\fotky" -Ciel "C:\vystup"
```

Video (4K na 720p, so zvukom, na web). Po povolení nainštaluj `imageio-ffmpeg` (`pip install imageio-ffmpeg`, približne 30 až 80 MB z PyPI) a spusti ffmpeg z jeho priečinka (`python -c "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())"`):

```
ffmpeg -y -i vstup.mp4 -vf scale=1280:-2 -c:v libx264 -preset slow -crf 27 -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 96k demo.mp4
```

Skúsenosť: 22-sekundové 4K video so 126 MB sa zmenšilo na 3,3 MB. Náhľad videa: `ffmpeg -ss 00:00:08 -i vstup.mp4 -frames:v 1 -vf scale=1280:-2 -q:v 4 poster.jpg`.

## Náhľad

Súbor z `file://` ukáže prehliadač bez štýlov témy. Na kontrolu použi lokálny server nad kópiou súboru v samostatnom priečinku (nie nad celým Downloads):

```
python -m http.server 8766 --directory <priecinok-s-kopiou> --bind 127.0.0.1
```

Potom otvor `http://127.0.0.1:8766/index.html`, skontroluj tabuľky, kód a diakritiku a server zastav. Písmo nadpisov a bežného textu uvidí používateľ až na ovy.sk, keďže ho dodáva téma.

## Návod pre učiteľa (pridaj do e-mailu)

1. Vytvoriť nový príspevok.
2. Prepnúť do kódového editora: menu ⋮ vpravo hore, voľba "Kód editor" (alebo Ctrl+Shift+Alt+M).
3. Vložiť celý obsah súboru a prepnúť späť do vizuálneho editora. Všetko sa zmení na bežné bloky.
4. Doplniť názov (napr. "02.J Projekt: ...") a kategóriu a publikovať.

## E-mail učiteľovi (vzor)

> Dobrý deň, pán učiteľ,
>
> posielame Vám podklady k projektu „<názov>“ na pridanie na ovy.sk: HTML súbor s príspevkom (vkladá sa v kódovom editore) a komprimované fotky a video. Nápad aj celý projekt sme vymysleli my, kód a pomoc pri projekte sme robili s pomocou Claude Code, čo je uvedené aj v texte.
>
> Zdrojový kód: <odkaz>
> Webstránka projektu: <odkaz>
>
> Ak by bolo treba niečo upraviť, dajte nám vedieť.
>
> S pozdravom <mená>, <trieda>

## Pasce pri práci na Windowse

- PowerShell 5.1: `Replace` s tromi argumentmi nefunguje a pole s jediným poľom sa "sploští", pri náhradách textu radšej použi Python alebo samostatné volania.
- Pri zápise textových súborov z PowerShellu uvádzaj kódovanie explicitne (UTF-8).
- Uprav tak, aby si nikdy nenahradil znak v celom súbore naslepo (raz sa tak pokazilo veľké "V" v README).
