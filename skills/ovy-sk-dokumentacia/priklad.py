"""Krátky príklad: vygeneruje ukážkový príspevok so všetkými typmi blokov.

Spustenie:  python priklad.py vystup.html
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ovy_blocks import Doc  # noqa: E402

d = Doc(media_base="https://example.vercel.app/assets")

d.p("Cieľom tohto projektu je postaviť zariadenie, ktoré:")
d.ul(["**meria** teplotu senzorom,", "**zobrazí** hodnotu na LCD displeji,", "pri vysokej teplote **zapne** bzučiak."])
d.more()

d.h2("Princíp projektu")
d.ul(["Senzor meria teplotu a posiela ju na analógový vstup.", "Arduino hodnotu prepočíta a zobrazí."])

d.hr()
d.h2("Potrebný hardvér")
d.ul(["Arduino Uno / Mega", "senzor teploty (1 ks)", "LCD displej 16×2"])

d.hr()
d.h2("Zapojenie obvodu")
d.h3("Zapojenie senzora")
d.table(["Senzor", "Arduino"], [["VCC", "5V"], ["GND", "GND"], ["OUT", "A0"]])

d.hr()
d.h2("Schéma zapojenia (textová)")
d.terminal("Arduino            Senzor\n-------            ------\n5V   ----------->  VCC\nGND  ----------->  GND\nA0   <-----------  OUT")

d.hr()
d.h2("Dôležité upozornenie")
d.p("Senzor sa po zapnutí **zahrieva 1 až 2 minúty**.")
d.p("👉 Toto je výborný moment na vysvetlenie, že reálne senzory nie sú okamžité.")

d.hr()
d.h2("Program")
d.code("const int SENZOR = A0;   // analógový vstup\n\nvoid setup() {\n  Serial.begin(9600);\n}\n\nvoid loop() {\n  Serial.println(analogRead(SENZOR));\n  delay(500);\n}", lang="c")

d.hr()
d.h2("Dôležitá myšlienka")
d.quote("Senzor nemeria teplotu priamo, meria napätie, ktoré musíme správne interpretovať.")

d.hr()
d.h2("Úlohy pre žiakov")
d.h3("1. Jednoduché")
d.ul(["zmeniť rýchlosť čítania (`delay`)", "zmeniť text na displeji"])
d.h3("2. Stredné")
d.ul(["pridať prahovú hodnotu a alarm"])

d.hr()
d.h2("Rozšírenie (pre rýchlejších žiakov)")
d.ul(["zobraziť hodnoty v Serial Plotteri", "ukladať hodnoty do súboru"])

out = sys.argv[1] if len(sys.argv) > 1 else "priklad-ovy.html"
d.save(out)
