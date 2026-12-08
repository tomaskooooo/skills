"""ovy_blocks.py: generátor obsahu príspevku pre ovy.sk (WordPress, bloky Gutenberg).

Výsledný súbor sa vloží do editora v režime "Kód editor" a zmení sa na bežné bloky.
Tabuľky, kód a sivé rámčeky idú ako bloky "Vlastné HTML" s vlastným štýlom, takže vyzerajú
rovnako ako na ovy.sk bez ohľadu na tému (modrá hlavička tabuľky, tmavomodrý kód, sivý rámček).

Použitie:
    from ovy_blocks import Doc
    d = Doc(media_base="https://moj-projekt.vercel.app/assets/img")
    d.p("Cieľom projektu je ...")
    d.more()
    d.h2("Princíp projektu")
    d.ul(["bod 1", "bod **tučne**", "použi `kód`"])
    d.table(["Pin", "Zapojiť na"], [["VCC", "5V"], ["GND", "GND"]])
    d.code(open("program.ino", encoding="utf8").read(), lang="c")
    d.save("projekt-ovy.html", secrets=["tajny_kluc_ak_existuje"])
"""
import html
import re

NAVY = "#172070"     # podklad kódu, text v sivom rámčeku
BLUE = "#00a0e3"     # hlavička tabuľky
GREY = "#555555"     # text v bunkách tabuľky
COMMENT = "#8fb1ff"  # komentáre v kóde

# nadpis druhej úrovne dostane emoji podľa začiatku textu (ako na ovy.sk)
EMOJI = {
    "Cieľ": "🎯",
    "Princíp": "💡",
    "Ako to vyzerá": "📸",
    "Potrebný hardvér": "🧰",
    "Potrebné": "🧰",
    "Zapojenie": "🔌",
    "Schéma zapojenia": "🧩",
    "Dôležité upozornenie": "🔥",
    "Ako to funguje": "⚙️",
    "Služba": "🌐",
    "Program": "💻",
    "Kód": "💻",
    "Príklad": "🖥️",
    "Herné": "🎮",
    "Prečo je to dobré pre výučbu": "🎓",
    "Úlohy pre žiakov": "📝",
    "Dôležitá myšlienka": "🧠",
    "Rozšírenie": "⭐",
    "Obmedzenia": "⚠️",
    "Riešenie problémov": "🛠️",
    "Kompetencie": "🎯",
    "Autori": "👥",
    "Prílohy": "📎",
}


class Doc:
    def __init__(self, media_base=None, emoji=None):
        self.out = []
        self.media_base = media_base.rstrip("/") if media_base else None
        self.emoji = dict(EMOJI, **(emoji or {}))

    # ------------------------------------------------------------ pomocné
    @staticmethod
    def inline(text):
        """Escapuje text a prevedie **tučné** a `kód` na HTML."""
        text = html.escape(text, quote=False)
        text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
        return re.sub(r"`(.+?)`", r"<code>\1</code>", text)

    def _add(self, s):
        self.out.append(s)

    def html(self, inner):
        """Vlastné HTML (bez kontroly editora, vhodné pre štýlované veci)."""
        self._add(f"<!-- wp:html -->\n{inner}\n<!-- /wp:html -->")

    def _media(self, src):
        if src.startswith("http") or not self.media_base:
            return src
        return f"{self.media_base}/{src}"

    # ------------------------------------------------------------ bežné bloky
    def p(self, text):
        self._add(f"<!-- wp:paragraph -->\n<p>{self.inline(text)}</p>\n<!-- /wp:paragraph -->")

    def h2(self, text):
        prefix = next((e for k, e in self.emoji.items() if text.startswith(k)), "")
        label = html.escape((prefix + " " + text).strip(), quote=False)
        self._add(f'<!-- wp:heading -->\n<h2 class="wp-block-heading">{label}</h2>\n<!-- /wp:heading -->')

    def h3(self, text):
        self._add(f'<!-- wp:heading {{"level":3}} -->\n<h3 class="wp-block-heading">{html.escape(text, quote=False)}</h3>\n<!-- /wp:heading -->')

    def hr(self):
        """Oddeľovač. Na ovy.sk je pred každou sekciou h2."""
        self._add('<!-- wp:separator -->\n<hr class="wp-block-separator has-alpha-channel-opacity"/>\n<!-- /wp:separator -->')

    def _list(self, items, ordered):
        tag = "ol" if ordered else "ul"
        attr = ' {"ordered":true}' if ordered else ""
        lis = "\n".join(f"<!-- wp:list-item -->\n<li>{self.inline(i)}</li>\n<!-- /wp:list-item -->" for i in items)
        self._add(f'<!-- wp:list{attr} -->\n<{tag} class="wp-block-list">{lis}</{tag}>\n<!-- /wp:list -->')

    def ul(self, items):
        self._list(items, False)

    def ol(self, items):
        self._list(items, True)

    def more(self):
        """Značka "Čítať ďalej": všetko pred ňou je úvod v zozname príspevkov."""
        self._add("<!-- wp:more -->\n<!--more-->\n<!-- /wp:more -->")

    def image(self, src, alt, caption=""):
        cap = f'<figcaption class="wp-element-caption">{html.escape(caption, quote=False)}</figcaption>' if caption else ""
        self._add(
            '<!-- wp:image {"sizeSlug":"large","linkDestination":"none"} -->\n'
            f'<figure class="wp-block-image size-large"><img src="{html.escape(self._media(src))}" alt="{html.escape(alt)}"/>{cap}</figure>\n'
            "<!-- /wp:image -->"
        )

    def video(self, src, caption="", poster=None):
        po = f' poster="{html.escape(self._media(poster))}"' if poster else ""
        cap = f'<figcaption class="wp-element-caption">{html.escape(caption, quote=False)}</figcaption>' if caption else ""
        self._add(
            f'<!-- wp:video -->\n<figure class="wp-block-video"><video controls{po} src="{html.escape(self._media(src))}"></video>{cap}</figure>\n<!-- /wp:video -->'
        )

    # ------------------------------------------------------------ štýl ovy.sk (Vlastné HTML)
    @staticmethod
    def _highlight(text, lang):
        """Zvýrazní len komentáre (svetlomodro). lang: "c" (//), "py" (#) alebo None."""
        if lang not in ("c", "py"):
            return html.escape(text, quote=False)
        lines = []
        for line in text.split("\n"):
            i, in_str, cut = 0, None, None
            while i < len(line):
                ch = line[i]
                if in_str:
                    if ch == "\\":
                        i += 2
                        continue
                    if ch == in_str:
                        in_str = None
                elif ch in "\"'":
                    in_str = ch
                elif (lang == "py" and ch == "#") or (lang == "c" and line.startswith("//", i)):
                    cut = i
                    break
                i += 1
            if cut is None:
                lines.append(html.escape(line, quote=False))
            else:
                lines.append(
                    html.escape(line[:cut], quote=False)
                    + f'<span style="color:{COMMENT}">'
                    + html.escape(line[cut:], quote=False)
                    + "</span>"
                )
        return "\n".join(lines)

    def code(self, text, lang=None):
        """Tmavomodrý blok kódu s bielym písmom (lang: "c", "py" alebo None)."""
        self.html(
            f'<pre style="background:{NAVY};color:#ffffff;padding:18px 20px;margin:20px 0;overflow-x:auto;'
            "font-family:Consolas,'Courier New',monospace;font-size:13px;line-height:1.55;white-space:pre;border-radius:0\">"
            f'<code style="background:none;color:inherit;font-family:inherit;font-size:inherit;padding:0">'
            f"{self._highlight(text.rstrip(chr(10)), lang)}</code></pre>"
        )

    def terminal(self, text):
        """Výpis z terminálu alebo textová schéma: rovnaký vzhľad ako kód, bez zvýrazňovania."""
        self.code(text, None)

    def quote(self, text):
        """Sivý rámček so stredovým tučným tmavomodrým textom (napr. "Dôležitá myšlienka")."""
        self.html(
            f'<div style="background:#f0f0f0;padding:34px 28px;margin:28px 0;text-align:center;color:{NAVY};'
            f'font-weight:700;font-size:1.3em;line-height:1.5">{self.inline(text)}</div>'
        )

    def table(self, head, rows):
        """Tabuľka s modrou hlavičkou, bielym tučným písmom a tenkým sivým orámovaním."""
        cell = "padding:13px 14px;border:1px solid #666666;vertical-align:top;text-align:left"
        th = "".join(f'<th style="{cell};background:{BLUE};color:#ffffff;font-weight:700">{self.inline(c)}</th>' for c in head)
        tr = "".join(
            "<tr>" + "".join(f'<td style="{cell};color:{GREY};background:#ffffff">{self.inline(c)}</td>' for c in r) + "</tr>"
            for r in rows
        )
        self.html(
            '<div style="overflow-x:auto;margin:20px 0"><table style="width:100%;border-collapse:collapse;border:1px solid #666666;font-size:15px">'
            f"<thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>"
        )

    # ------------------------------------------------------------ výstup
    def render(self, secrets=()):
        content = "\n\n".join(self.out) + "\n"
        opens = len(re.findall(r"<!-- wp:", content))
        closes = len(re.findall(r"<!-- /wp:", content))
        if opens != closes:
            raise ValueError(f"Nevyvážené bloky: {opens} otvorených, {closes} zatvorených")
        if re.search(r"\b[0-9a-fA-F]{32}\b", content):
            raise ValueError("V texte je reťazec podobný API kľúču (32 hex znakov). Odstráň ho.")
        for s in secrets:
            if s and s in content:
                raise ValueError("V texte sa nachádza tajný údaj, ktorý si zadal v secrets.")
        return content

    def save(self, path, secrets=()):
        """Uloží súbor ako UTF-8 s BOM, aby prehliadač aj editor hneď poznali diakritiku."""
        content = self.render(secrets)
        with open(path, "w", encoding="utf-8-sig", newline="\n") as f:
            f.write(content)
        print(f"{path}: {len(content) // 1024} kB, {len(self.out)} blokov")
        return path
