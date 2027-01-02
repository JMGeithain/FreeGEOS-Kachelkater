# Kachelkater für FreeGEOS

**Hilfe neu gesetzt (2. Januar 2027):** Inhaltsverzeichnis mit eingerückten blauen Pfeilen, Schrift und Abstände wie in den Originalhilfen. Die Taste F1 und das Fragezeichen öffnen sie wie bisher. Am Programm ändert sich nichts, es genügt, `fertig/KACHELH.000` nach `USERDATA\HELP` zu kopieren. Der Text steht in `hilfe/kachelkater.txt`, gebaut wird mit
`python3 tools/hilfe.py hilfe/kachelkater.txt "Kachelkater Hilfe" fertig/KACHELH.000`.

Ein Legespiel am warmen Kachelofen: Bunte Kachelteile kommen auf ein Feld von
8 x 8. Volle Reihen und Spalten verschwinden, das Feuer brennt höher, und der
Kater freut sich mit.

![Aufgabe 9](bilder/kachelkater.gif)

| 1024 x 768 | VGA 640 x 480, 16 Farben |
|---|---|
| ![1024 x 768](bilder/spiel.png) | ![VGA](bilder/vga-16-farben.png) |

## Installation

`fertig/kachel.geo` in den Ordner `WORLD` kopieren und **Kachelkater** öffnen.
`kachelec.geo` ist die Fehlerprüf-Version.

## Regeln

- Im Regal liegen drei Teile. Sind alle gelegt, kommen drei neue.
- Eine volle Reihe oder Spalte verschwindet; mehrere auf einmal zählen mehr.
- Wer innerhalb von drei Teilen wieder eine Reihe schafft, bleibt in Folge:
  Die Punkte steigen bis zum Achtfachen, und das Feuer lodert.
- Drei neue Teile lassen sich immer in mindestens einer Reihenfolge legen.
- Passt keins der übrigen Teile mehr, ist das Spiel vorbei.

**Endlos-Spiel:** so viele Punkte wie möglich. Es wird beim Beenden gesichert.
**Aufgaben:** 60 Stück. Gesucht sind Kacheln mit Fisch, Wolle, Maus oder Glocke.
Drei Sterne gibt es ohne Tipp mit höchstens so vielen Teilen wie im Ziel.

## Bedienung

| Eingabe | Wirkung |
|---|---|
| Ziehen, oder Klick auf Teil und Klick auf Platz | Teil legen |
| 1, 2, 3 oder Tab | Teil nehmen |
| Pfeiltasten, Leertaste oder Eingabe | schieben und legen |
| Esc | Teil zurück ins Regal |
| Z, Rücktaste | letztes Teil zurücknehmen |
| H | Tipp |
| N, F2 | von vorn |
| E / A | Endlos-Spiel / Aufgabe auswählen |
| V / T | volle Fenstergröße / Töne ein und aus |

Rekord, Sterne und das angefangene Spiel stehen in `USERDATA\KACHEL.DAT`, nur
die Optionen in `GEOS.INI` unter `[Kachelkater]`.

## Quelltext

| Datei | Inhalt |
|---|---|
| `kachel.goc` | Klassen, Menüs, Zustand, Nachrichten – **hier anfangen** |
| `kkregel.goh` | Spielregeln ohne Bild: Teile, Abräumen, Nachschub, Tipp, Aufgaben |
| `kklogik.goh` | Spielablauf und Eingaben |
| `kkbeweg.goh` | Kater, Maus, Flammen, Schnee, Splitter |
| `kkbild.goh` | Stube, Ofen, Feld und was sich darauf geändert hat |
| `kktafel.goh` | Leiste, Knöpfe, Sprechblase und Tafeln |
| `kkmal.goh`, `kkasm.h` | Bilder im Speicher zusammensetzen |
| `kkton.goh` | Klänge |
| `kksprite.goh` | Palette und Bilder, erzeugt von `tools/make_sprites.py` |
| `kkziel.goh` | Ziele der Aufgaben, erzeugt von `tools/pruefen.sh` |
| `kkicon.goh` | Programmsymbol, erzeugt von `tools/make_icon.py` |

Alle Texte liegen in Ressourcen und lassen sich im ResEdit übersetzen. Schrift
ist die Systemschrift. Kennung `KACH`, Hersteller-ID 16506.

## Bauen

```
copy Kachel %LOCAL_ROOT%\Appl\Kachel
cd %LOCAL_ROOT%\Appl\Kachel
mkmf
pmake depend
pmake kachelec.geo
pmake kachel.geo
```

## Geprüft

In FreeGEOS (CI-latest, Dezember 2026) unter DOSBox 0.74: 1024 x 768 mit 64K
Farben, 800 x 600 mit 256 Farben und VGA 640 x 480 mit 16 Farben. Auf dem
Fehlerprüf-Kernel (1024 x 768): Ziehen, Klicken, Tastatur, Tipp, Beenden mit
Sichern und rund 700 zufällige Eingaben. Auf dem PC mit gcc: 60 x 60 Aufgaben
und 20 lange Endlos-Spiele, jeder Nachschub war legbar. Die Klänge sind
angehört und in Ordnung. Die Animation oben stammt aus dem Prüfstand auf dem PC, der
denselben Quelltext ausführt; die beiden Bildschirmfotos sind aus FreeGEOS.

## Version 1.0.2 (28. Dezember 2026)

Info-Fenster ergänzt: „Programmiert mit Hilfe von KI (Muse, ChatGPT und Claude)“. Übrige Info-Inhalte, Logo und ESC/OK unverändert; nur die Patch-Version ist erhöht. Von Johannes bestätigt und hochgeladen.

2026 © Johannes Möller, Syhra – Apache-Lizenz 2.0
