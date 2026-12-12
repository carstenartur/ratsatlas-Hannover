#!/usr/bin/env python3
"""Schreibt die Kennzahlen im Abschnitt „Öffentlichkeit braucht Übersicht“ aus den Daten der Ratsatlanten in
site/index.html (Entscheidung 05.12.2026: beim Bau erzeugt, nicht von Hand).

Quelle je Stadt mit status „online“ in staedte.json (Pfade wie in den Instanzen):
  <url>/data/export/<id>/suche.json  – Zeilen (eine je Vorlage), Gebiete, Gremien
  <url>/data/export/<id>/index.json  – meta.generated_at (Stand der Daten)

Kennzahlen, über alle Städte summiert:
  Vorlagen              Zahl der Zeilen in suche.json
  davon mit Ortsbezug   Zeilen, deren Gebiet ein Stadtteil oder Stadtbezirk ist (nicht „ohne:<Jahr>“);
                        Ortsbezug teils abgeleitet, wie in den Instanzen gekennzeichnet
  Gremien               Einträge der Gremienliste in suche.json
  Stand                 ältestes meta.generated_at der drei Städte

Fehlt eine Stadt oder passt ein Format nicht, bleibt der Block unverändert (Warnung, Fehlercode 0), damit eine
gestörte Instanz die Startseite nicht blockiert; der Block nennt dann weiter seinen eigenen, älteren Stand.

Aufruf:
  python3 scripts/kennzahlen.py                  # aus dem Netz, schreibt site/index.html
  python3 scripts/kennzahlen.py --quelle ORDNER  # aus Dateien <id>-suche.json und <id>-index.json (Tests)
  python3 scripts/kennzahlen.py --trocken        # nur anzeigen

Nur Standardbibliothek. Ersetzt den Inhalt zwischen <!-- kennzahlen:anfang ... --> und <!-- kennzahlen:ende -->.
"""
import argparse
import html
import json
import re
import sys
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

WURZEL = Path(__file__).resolve().parent.parent
STAEDTE = WURZEL / "staedte.json"
INDEX = WURZEL / "site" / "index.html"
BLOCK = re.compile(r"(<!-- kennzahlen:anfang[^>]*-->\n)(.*?)(\n[ \t]*<!-- kennzahlen:ende -->)", re.S)
ZONE = ZoneInfo("Europe/Berlin")   # Stand als Datum in Bonner, Kölner und Wuppertaler Zeit
AGENT = "ratsatlas.de-kennzahlen (+https://ratsatlas.de/)"
ORTSBEZUG = ("ortsteil:", "bezirk:")
EINZUG = " " * 8


def laden(url):
    anfrage = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(anfrage, timeout=120) as r:
        return json.loads(r.read().decode("utf-8"))


def zaehlen(suche):
    """(Vorlagen, mit Ortsbezug, Gremien) aus suche.json einer Instanz."""
    zeilen, gebiete, gremien = suche["rows"], suche["areas"], suche["gremien"]
    if not isinstance(zeilen, list) or not isinstance(gebiete, list) or not isinstance(gremien, list) or not zeilen:
        raise ValueError("suche.json ohne rows, areas oder gremien")
    mit_ort = 0
    for z in zeilen:
        i = z[5]                                  # Spalte „Gebiet“ (Index in areas)
        if isinstance(i, int) and 0 <= i < len(gebiete) and gebiete[i]["key"].startswith(ORTSBEZUG):
            mit_ort += 1
    return len(zeilen), mit_ort, len(gremien)


def zahl(n):
    return f"{n:,}".replace(",", ".")


def aufzaehlung(namen):
    return namen[0] if len(namen) == 1 else ", ".join(namen[:-1]) + " und " + namen[-1]


def block(vorlagen, mit_ort, gremien, staedte, stand):
    z = [
        '<dl class="kennzahlen">',
        f'  <div><dt>Vorlagen</dt><dd>{zahl(vorlagen)}</dd></div>',
        f'  <div><dt>davon mit Ortsbezug</dt><dd>{zahl(mit_ort)}</dd></div>',
        f'  <div><dt>Gremien</dt><dd>{zahl(gremien)}</dd></div>',
        '</dl>',
        # Quellenangabe eingeklappt im Akkordeon „Quelle“ (Entscheidung 05.12.2026)
        '<details class="band-quelle">',
        '  <summary>Quelle</summary>',
        f'  <p>{html.escape(aufzaehlung(staedte))} zusammen; Stand der Daten {stand:%d.%m.%Y}, '
        f'aus den Exporten der {"drei" if len(staedte) == 3 else len(staedte)} Ratsatlanten. Ortsbezug teils abgeleitet.</p>',
        '</details>',
    ]
    return "\n".join(EINZUG + zeile for zeile in z)


def erheben(quelle=None):
    staedte = [s for s in json.loads(STAEDTE.read_text(encoding="utf-8"))["staedte"] if s["status"] == "online"]
    summe, namen, staende = [0, 0, 0], [], []
    for s in staedte:
        if quelle:
            suche = json.loads((Path(quelle) / f"{s['id']}-suche.json").read_text(encoding="utf-8"))
            index = json.loads((Path(quelle) / f"{s['id']}-index.json").read_text(encoding="utf-8"))
        else:
            basis = f"{s['url'].rstrip('/')}/data/export/{s['id']}/"
            suche, index = laden(basis + "suche.json"), laden(basis + "index.json")
        werte = zaehlen(suche)
        summe = [a + b for a, b in zip(summe, werte)]
        namen.append(s["titel"].removeprefix("Ratsatlas ").strip())
        staende.append(datetime.fromisoformat(index["meta"]["generated_at"]).astimezone(ZONE))
        print(f"{s['id']}: {zahl(werte[0])} Vorlagen, {zahl(werte[1])} mit Ortsbezug, {werte[2]} Gremien, "
              f"Stand {staende[-1]:%d.%m.%Y %H:%M}")
    return (*summe, namen, min(staende))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--quelle", help="Ordner mit <id>-suche.json und <id>-index.json statt Abruf")
    ap.add_argument("--trocken", action="store_true", help="nur anzeigen, nichts schreiben")
    a = ap.parse_args()
    text = INDEX.read_text(encoding="utf-8")
    if not BLOCK.search(text):
        sys.exit("site/index.html: Markierungen kennzahlen:anfang/kennzahlen:ende fehlen")
    try:
        vorlagen, mit_ort, gremien, namen, stand = erheben(a.quelle)
    except (OSError, ValueError, KeyError, IndexError, TypeError) as e:
        print(f"::warning::Kennzahlen nicht erneuert, Block bleibt unverändert: {e}")
        return
    neu = BLOCK.sub(lambda m: m.group(1) + block(vorlagen, mit_ort, gremien, namen, stand) + m.group(3), text, count=1)
    print(f"Summe: {zahl(vorlagen)} Vorlagen, {zahl(mit_ort)} mit Ortsbezug, {gremien} Gremien, Stand {stand:%d.%m.%Y}")
    if a.trocken:
        return
    if neu == text:
        print("site/index.html unverändert")
    else:
        INDEX.write_text(neu, encoding="utf-8")
        print("site/index.html: Kennzahlen erneuert")


if __name__ == "__main__":
    main()
