# LED-Maschine für FreeGEOS

**Hilfe neu gesetzt (2. Januar 2027):** Inhaltsverzeichnis mit eingerückten blauen Pfeilen, Schrift und Abstände wie in den Originalhilfen. Die Taste F1 und das Fragezeichen öffnen sie wie bisher. Am Programm ändert sich nichts, es genügt, `fertig/LEDMASCH.000` nach `USERDATA\HELP` zu kopieren. Der Text steht in `hilfe/led-maschine.txt`, gebaut wird mit
`python3 tools/hilfe.py hilfe/led-maschine.txt "LED-Maschine Hilfe" fertig/LEDMASCH.000`.

Macht aus dem Bildschirm eine Leuchttafel. Der Text läuft langsam durch, erscheint
Wort für Wort oder wird Zeichen für Zeichen getippt.

![LED-Maschine in FreeGEOS](bilder/led-maschine.gif)

| Fenster mit Vorschau | Schreibmaschine, Regenbogen |
|---|---|
| ![Fenster](bilder/fenster.png) | ![Tafel](bilder/schreibmaschine.png) |

## Installation

`fertig/ledmas.geo` in den Ordner `WORLD` kopieren und **LED-Maschine** öffnen.
`ledmasec.geo` ist die Fehlerprüf-Version.

Die echte Hilfe `fertig/LEDMASCH.000` (Langname „LED-Maschine Hilfe“) in den
Ordner `USERDATA\HELP` kopieren; sie öffnet sich mit F1 oder dem
Fragezeichen in der Titelleiste und zeigt zuerst die Inhaltsseite (TOC)
mit anklickbaren Themen. Quelle ist `hilfe/led-maschine.txt`.

![LED-Maschine Hilfe](bilder/hilfe-f1.png)

## Einstellungen

| | |
|---|---|
| Animation | Laufschrift, Wort für Wort, Bildschirmweise, Schreibmaschine, Blinken, Hochrollen |
| Tempo | 1 (ganz langsam) bis 10 |
| Schrift | jede installierte Umriss-Schrift, auch fett, 10 bis 100 % der Höhe |
| LEDs | vier Größen, vier Formen, zehn Farben und Regenbogen, sechs Hintergründe |
| Ablauf | wiederholen oder einmal, Start nach 0 bis 10 Sekunden |

„Bildschirmweise“ zeigt so viele Wörter, wie nebeneinander passen. Ist ein Wort zu
breit, wird die Schrift dafür kleiner. Zehn Nachrichten lassen sich merken.

## Bedienung

| Eingabe | Wirkung |
|---|---|
| F5, „Anzeigen“ oder Klick auf die Vorschau | volle Größe |
| Esc, Eingabe, F5 oder Klick | zurück |
| Leertaste | Pause |
| Pfeiltasten, + und - | schneller, langsamer |
| F | nächste Farbe |
| F1 oder Fragezeichen | Hilfe |

In voller Größe bleibt der Bildschirmschoner aus. Die Texte liegen in
`USERDATA\LEDMASCH.DAT`, nur ein paar Bytes Einstellungen in `GEOS.INI` unter
`[LED-Maschine]`.

## Neu

- **1.2** Auch die Vorschau flackert nicht mehr. Die Texte liegen wie bei anderen
  GEOS-Programmen in `USERDATA`; die Datei von 1.1 zieht beim ersten Start um.
- **1.1** Texte nicht mehr in der `GEOS.INI`. Der Lader von FreeGEOS startet nicht,
  wenn sie größer als 25 000 Bytes wird. Einträge von 1.0 werden übernommen und dort
  gelöscht. Große Anzeige ohne Flackern: Das Bild wird verschoben statt neu gemalt, im
  Takt des Monitors und in gleichmäßigen Schritten.

## Quelltext

| Datei | Inhalt |
|---|---|
| `ledmas.goc` | Klassen, Menüs, Einstellungen, Nachrichten – **hier anfangen** |
| `lmschrift.goh` | aus Text werden LEDs, Aufteilung in Bildschirme |
| `lmtafel.goh` | Farben und Formen der LEDs, Zeichnen |
| `lmablauf.goh` | die Effekte |
| `lmwach.asm` | Bildschirmschoner anhalten |
| `lmicon.goh` | Programmsymbol; erzeugt von `tools/make_icon.py` |

Alle Texte liegen in Ressourcen und lassen sich im ResEdit übersetzen. Kennung
`LEDM`, Hersteller-ID 16506.

## Bauen

```
copy LEDMasch %LOCAL_ROOT%\Appl\LEDMasch
cd %LOCAL_ROOT%\Appl\LEDMasch
mkmf
pmake depend
pmake ledmasec.geo
pmake ledmas.geo
```

## Geprüft

FreeGEOS CI-latest (Dezember 2026) unter DOSBox 0.74: 1024 x 768 mit 64K Farben und
VGA 640 x 480 mit 16 Farben, Oberflächen Motif und ISUI, normaler und
Fehlerprüf-Kernel.

## Version 1.2.2 (29. Dezember 2026)

Info-Logo-GString mit `GSEndString()` beendet (Schraffur beim wiederholten Info-Öffnen behoben).

## Version 1.2.1 (28. Dezember 2026)

Info-Fenster ergänzt: „Programmiert mit Hilfe von KI (Muse, ChatGPT und Claude)“. Übrige Info-Inhalte, Logo und ESC/OK unverändert; nur die Patch-Version ist erhöht.

2026 © Johannes Möller, Syhra – Apache-Lizenz 2.0
