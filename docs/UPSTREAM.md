# Bonner Quellstand und Pflege

Ratsatlas Hannover entstand als Fork von `daimpad/ratsatlas` auf dem Stand
`3b175bb7cb13e8830eb66bf1b64b96153fe16340`. Schriftintegration, Symbole und
Textseiten stammen aus dieser Portalbasis. Die Kartenanwendung integriert
Komponenten aus `daimpad/ratsatlas-bonn` vom Commit
`f8850008e81825ae79be49ca7f3441b928a1858b`. Die Entwicklung und die
Veröffentlichung erfolgen im bestehenden Hannover-Repository.
[Portalbasis](https://github.com/daimpad/ratsatlas/tree/3b175bb7cb13e8830eb66bf1b64b96153fe16340) ·
[Bonner Quellstand](https://github.com/daimpad/ratsatlas-bonn/tree/f8850008e81825ae79be49ca7f3441b928a1858b)

Die übernommenen Komponenten stammen von **Damian Paderta**, Copyright © 2026,
und stehen unter der **MIT-Lizenz**. Der Lizenztext im Bonner Quellstand ist
bytegleich mit dem Lizenztext dieses Forks. [Bonner Lizenz](https://github.com/daimpad/ratsatlas-bonn/blob/f8850008e81825ae79be49ca7f3441b928a1858b/LICENSE) ·
[MIT-Lizenz im Fork](../LICENSE) · [Herkunft und Lizenzen](../NOTICE.md)

## Portalbasis abgeglichen — 12. Dezember 2026

Die Portalbasis `daimpad/ratsatlas` ist bis zum Commit
[`2c7fad3596b142dfd9f19a91fc5dd76bd2c36b32`](https://github.com/daimpad/ratsatlas/commit/2c7fad3596b142dfd9f19a91fc5dd76bd2c36b32)
mit einem Merge in die Hannover-Historie übernommen. Seit dem ursprünglichen
Forkpunkt sind das zehn Commits: fünf Änderungen und deren fünf PR-Merges
(#23 bis #27). Der Merge erhält die fünf veröffentlichten Hannover-Commits
bis `437733d455bdfede122b93aa0c89accd3704dd80` als Vorfahren; ein Rebase oder
Force-Push des gemeinsamen `main` ist dafür nicht erforderlich.

Die Portalbasis und die Bonner Kartenanwendung sind getrennte Quellen. Dieser
Abgleich aktualisiert die Portalbasis; der oben dokumentierte Bonner Quellstand
der Kartenkomponenten bleibt unverändert.

| Bereich | Auflösung des Abgleichs |
|---|---|
| `staedte.json`, `scripts/kacheln.py`, `scripts/kennzahlen.py` | Neue Portal-Städtestände, Themenseiten, halbe Online-Kacheln und das Kennzahlenskript übernommen. Diese Werkzeuge gehören nicht zum Hannover-Build. |
| `site/tokens.css` | Zusätzlichen Farbwert `--text-lead` übernommen. Bestehende Werte bleiben erhalten. |
| Portal-Vorschauen, `site/og-image.png`, `scripts/og-bild.html`, `docs/startseite.webp`, `pruefung/` und `pruefung.tsv` | Aktualisierte Portalabbildungen und Prüfnachweise übernommen. Sie dokumentieren die Portalbasis und keinen Hannover-Prüflauf. Das Portal-Vorschaubild wird von der Hannover-Startseite nicht eingebunden. |
| `site/index.html`, `site/style.css` | Hannover-Kartenanwendung und Bonner Kartenstylesheet erhalten. Die neuen Portalabschnitte und Kennzahlen für andere Städte passen nicht zum Hannover-Datenvertrag. |
| `site/404.html`, `site/datenschutz.html`, `site/portal.css` | Hannover-Textseiten, Gestaltung und Projektkontakt erhalten. Die neue Kontaktadresse des Portalbetreibers wird nicht als Hannover-Betreiberkontakt übernommen. |
| `.github/workflows/veroeffentlichen.yml` | Hannover-Prüfungen und Veröffentlichung des verifizierten Datenpakets erhalten. Die Portal-Kennzahlen und deren täglicher Netzabruf werden nicht in den Hannover-Build eingefügt. |
| `README.md`, `TECHNIK.md` | Hannover-Anleitung und Technikbeschreibung erhalten; Abgrenzung der zusätzlichen Portalwerkzeuge nachgeführt. |

### Weitere Portaländerungen übernehmen

Den Portal-Remote einmalig anlegen und für jeden Abgleich einen Arbeitsbranch
vom aktuellen Hannover-`main` verwenden:

~~~bash
git remote add upstream https://github.com/daimpad/ratsatlas.git
git fetch origin main
git fetch upstream main
git switch -c pflege/portal-abgleich origin/main
git merge --no-ff --no-commit upstream/main
~~~

Bei Konflikten beide Änderungen seit dem gemeinsamen Vorfahren prüfen und die
Hannover-Anbindung gezielt erhalten. Änderungen an Portaldateien nicht pauschal
in die gleichnamigen Dateien der Kartenanwendung übertragen. Anschließend die
[Hannover-Prüfungen](../README.md#prüfen) ausführen, diesen Quellnachweis
nachführen und den Merge committen. Ein Pull Request für diesen Abgleich muss
mit **Merge-Commit** integriert werden, damit die Upstream-Commits Teil der
Hannover-Historie bleiben. Die Gegenprobe lautet:

~~~bash
git merge-base --is-ancestor upstream/main HEAD
git rev-list --count HEAD..upstream/main
~~~

Die erste Prüfung muss erfolgreich sein, die zweite `0` liefern. Künftige
inhaltliche Konflikte bleiben bei getrennten Anwendungen möglich; der bereits
abgeglichene Portalstand wird dabei nicht erneut als fehlend behandelt.

## Dateizuordnung

| Bonner Quelle | Hannover-Datei | Übernahme und örtliche Anpassung |
|---|---|---|
| `site/style.css` | [`site/style.css`](../site/style.css) | Original-Stylesheet für die vollflächige Karte, Navigation, Fenster und Zeitleiste. Hannover-spezifische Regeln stehen in [`site/hannover.css`](../site/hannover.css). |
| `site/index.html` | [`site/index.html`](../site/index.html) | Abgeleitete Struktur der Karte, Navigation, Liste, Detailansicht und Zeitleiste. Hannover ergänzt Such- und Quellenfilter, Datenstatus, Teilen und eigene Metadaten. |
| `site/app.js` | [`site/bonn-panels.js`](../site/bonn-panels.js), [`site/app.js`](../site/app.js) | Abgeleitete Fenstersteuerung für Liste, Vorgang und Zeitleiste, inklusive Fokus, mobiler Navigation und Größenänderung per Zeiger und Tastatur. Auch die Darstellung von Liste, Details und Verfahrensschritten folgt dem Bonner Aufbau. |
| `site/app.js` (Gebietsnavigation) | [`site/map-geography.js`](../site/map-geography.js) | Übernommene Flächenfarben, Gebietsansichten, Beschriftung und Legende. Die Auswahl führt für Hannover vom Stadtbezirk über den Stadtteil zu den belegten Orten. Gebietsschlüssel und Trefferzahlen stammen aus dem örtlichen SKH5-Datensatz und der ergänzten Karte. |
| `site/timeline.js` | [`site/timeline.js`](../site/timeline.js) | Bonner Zeitleiste mit Anpassungen für Tagesaggregate, verfügbare Spuren, getrennten Quellenprüfstand und Datenzeitraum, das Aufheben des Zeitfilters sowie die URL-Anbindung für Zoom und Mittelpunkt. Lade- und Fehlerzustände sperren datenabhängige Eingaben; abgeschlossene Zeitfilteränderungen werden sofort übernommen. |

[`site/app.js`](../site/app.js) bindet die übernommenen Komponenten an den
bereits vorhandenen Hannover-Datenzugriff `AtlasData` an. Der
[`site/timeline-adapter.js`](../site/timeline-adapter.js) übergibt die
Datumsverteilungen des Suchindex und die belegten Ereignisse eines geöffneten
Vorgangs. [`site/view-state.js`](../site/view-state.js) erhält die Unterstützung
für bisherige Links und ergänzt Datum, Fensterzustand sowie Zoom und
Mittelpunkt der Zeitleiste. Das frühere Hannover-Stylesheet `site/app.css`
entfällt. Die vorhandenen Klassen für Datenschutz und 404-Seite liegen in
[`site/portal.css`](../site/portal.css).

Der Gebietsschlüssel `gebiet` verbindet die Auswahl auf der Karte mit Liste
und Zeitleiste. Für ein Gebiet zählt jeder passende Vorgang einmal. Bei der
Auswahl aus der Liste oder über eine Verknüpfung hebt die Hannover-Anbindung
die Geometrien orange hervor und passt den Kartenausschnitt an. Abfragen an
Bonner Datendienste sind dafür nicht erforderlich. [Hannover-Gebietsgrundlagen](../data/geography/README.md)

Die Hannover-Anbindung erhält den Suchfokus bei verspätet geladenen Details,
reserviert beim Vergrößern der Seitenfenster Platz für die Zeitleiste und
zeigt deren Zeitvorgaben einschließlich Zurücksetzen auch auf dem Telefon.
Datumsgrenzen aus geteilten Links bleiben logisch unverändert, selbst wenn
sie außerhalb des Datenzeitraums liegen. [Prüfnachweise](QA.md)

## Datenabhängige Bonner Funktionen

Haushalt, zusätzliche statistische Gebietsmerkmale, Themenseiten, Bonner Fachdaten,
Bonner
Verfahrensmodelle und Ortsrecht, Beteiligungsfristen, Feeds, Einführungstour
und KI-Ratsassistent gehören zum Bonner Stand. Sie setzen Bonner Daten,
Regelwerke oder Dienste voraus und sind in Hannover nicht eingebunden. Die
Hannover-Zeitleiste verwendet die Vorgangsdaten der Unfallwerkbank und
überlieferte Beratungsereignisse einzelner Vorgänge. Bonner Sitzungs- und
Wahlperiodenspuren sind in Hannover deaktiviert. [Hannover-Daten und Grenzen](DATEN.md)

## Gezielt aus Bonn aktualisieren

1. Im Hannover-Repository einen Arbeitsbranch anlegen. Bei Bedarf einmalig
   einen lokalen Remote für Bonn einrichten und dessen Referenzen abrufen.

   ~~~bash
   git remote add bonn https://github.com/daimpad/ratsatlas-bonn.git
   git fetch --no-tags bonn
   git branch -r --list 'bonn/*'
   ~~~

2. Den geeigneten Bonner Commit auswählen und im folgenden Vergleich für
   `NEUER_COMMIT` dessen vollständigen Hash einsetzen. `bonn_bisher` bezeichnet
   den in diesem Dokument festgehaltenen Quellstand. Auch die Bonner Hinweise
   zu geänderten Datenabhängigkeiten prüfen.

   ~~~bash
   bonn_bisher=f8850008e81825ae79be49ca7f3441b928a1858b
   bonn_neu=NEUER_COMMIT
   git diff "$bonn_bisher" "$bonn_neu" -- \
     LICENSE README.md TECHNIK.md site/style.css site/index.html site/app.js site/timeline.js
   ~~~

3. Die geeigneten Änderungen anhand der Dateizuordnung übernehmen. Die
   Anpassungen für Hannoverer Quellen, Datenverträge, Verortung und URLs beim
   Übertragen berücksichtigen. Den verwendeten Commit und alle örtlichen
   Anpassungen hier, in [`NOTICE.md`](../NOTICE.md) und in den Herkunftsangaben
   der betroffenen Dateien nachführen. Bei unterschiedlichen Quellständen je
   Datei die jeweilige Herkunft einzeln eintragen.
4. JavaScript- und Python-Tests, Offlineprüfung sowie Browserprüfungen in
   Chromium und WebKit mit dem Hannover-Datenpaket ausführen. Besonders
   Gebiets- und Zeitfilter, undatierte Treffer, Originalgeometrien, hinzugekommene
   Ortsbelege, die Hervorhebung bei Auswahl, Verknüpfungen sowie
   die Wiederherstellung bisheriger und neuer URLs prüfen. Auf Telefon und
   Tablet auch Navigation und Fenster kontrollieren. [Prüfbefehle](../README.md#prüfen)

Die Übernahme von Bonner Code und die Aktualisierung des Hannover-Datenpakets
sind unabhängige Schritte. Für die Datenübernahme gilt das bestehende
Importverfahren der Unfallwerkbank. [Datenstand erneut übernehmen](../README.md#datenstand-erneut-übernehmen)
