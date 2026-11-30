# Ersatz-Lampenring Miele DA 416-4 (Kurzdesign)

## Ziel
Der Kunststoffring, der das Schutzglas vor der Lampenfassung hält, ist gebrochen (etwa 1/4 fehlt). Ziel ist ein gedruckter Ersatz, der Glas und Ring wieder sicher in der Haube hält und von unten ordentlich aussieht.

- **Ziele:** Passgenaue Aufnahme des Original-Glases, Befestigung in der Haube wie beim Original (Rast-/Scharniernase), ruhiges Aussehen von unten.
- **Nicht-Ziele:** Verbesserte Konstruktion, anderes Glas, Umbau der Beleuchtung (LED ist bereits verbaut).
- **Anti-Ziele:** Ring, der beim Öffnen/Schließen erneut bricht oder das Glas klappern lässt.

## Randbedingungen
- Gerät: Miele DA 416-4, 2 Lampen G4, bereits auf LED umgerüstet. Wärme am Ring daher gering.
- Laut Anleitung wird die Lampenabdeckung "leicht nach oben gedrückt, öffnet sich und kann nach unten geklappt werden", danach "zuklappen und einrasten". Die Nase am Ring ist vermutlich Teil dieses Klapp-/Rastmechanismus.
- Drucker: Artillery Sidewinder, OrcaSlicer, bestehende PETG-Settings.

## Ansätze
1. **Nachmessen + parametrisches build123d-Modell** (gewählt): genau, Toleranzen als Parameter, 1 bis 2 Probedrucke.
2. Kontur einscannen + Messen: nur nötig, wenn die Nase eine schwer messbare Form hat. Bleibt als Ergänzung für die Nase.
3. Original-Ersatzteil: verworfen, Ziel ist der eigene Druck.

## Erkenntnisse vom intakten Ring (Fotos)
- 3 hohe Rastlaschen (gleich, alle 120°) und 3 niedrige Stege (gleich, dazwischen).
- Lasche: ca. 1 mm dick, ca. 9 bis 10 mm hoch, unten breiter als oben (trapezförmig), Knick nach innen direkt am Fuß (ca. eine Laschendicke), Haken an der Spitze zeigt nach innen (ca. 0,5 mm Überstand).
- Glas liegt lose auf der vorderen Lippe, keine Oberlippe; gehalten durch Laschen und Stege.

## Laschen-Strategie
- **Gewählt: Weg 1**, Ring am Stück, Sichtseite unten, Laschen stehen senkrecht. Biegedehnung beim Einrasten grob 1 %, für PETG quer zur Schicht knapp, aber vertretbar, da mit LED selten geöffnet wird. Laschen eher etwas länger, Haken minimal flacher, Drucktemperatur hoch für Schichthaftung. Laschendicke nicht erhöhen (mehr Dicke = mehr Dehnung).
- Fallback Weg 2: Laschen separat liegend drucken und in Schlitze kleben. Modell so parametrisieren, dass das ohne Neukonstruktion geht.
- Verworfen: Metall-Federklammern (zu weit weg vom Original).

## Entscheidungen
- **Material:** PETG (LED, kaum Wärme). Farbe: Vorschlag silber/grau passend zur Sichtseite, sonst weiß und lackieren.
- **Modell:** build123d-Skript `lampenring.py` in diesem Ordner, Venv `~/.venvs/build123d`. Ring als Rotationsprofil, Laschen und Stege als separate Features.
- **Druck:** Sichtseite auf dem Druckbett (glatte Unterseite), keine Stützen nötig.

## Maße (gemessen am intakten Ring, mm)
| | Maß | Wert |
|---|---|---|
| A | Ø Flansch außen | 53,30 |
| B | Dicke Flansch | 0,60 |
| H | Höhe Außenrand inkl. Wulst | 1,20 |
| C | Ø Kragen außen | 43,21 |
| D | Ø Lichtöffnung | 37,92 |
| E | Ø Glas | 39,86 |
| F | Dicke Glas | 1,27 |
| J | Dicke Auflage-Lippe | 0,50 |
| G | Höhe Kragen ab Sichtseite | 2,15 |
| L | Lasche: Spitze ab Sichtseite | 10,73 |
| P | Lasche: Hakenunterkante ab Sichtseite | 8,80 |
| T | Lasche: Dicke | 0,90 |
| K | Lasche: Hakenüberstand (nach innen) | 0,50 |
| Wu / Wo | Lasche: Breite unten / oben | 5,68 / 3,93 |
| M | Ø Rastkante in der Haube | nicht messbar, Geometrie der Lasche wird 1:1 übernommen |

Daraus abgeleitet: Lippe radial ca. 0,97 mm breit, Kragenwand ca. 1,6 mm, Kragen steht 0,38 mm über dem Glas.

## Annahmen (meine Calls, im Modell als Parameter)
- Glasspiel: Kragen innen = E + 0,3 mm (Ø 40,16).
- Laschen sitzen außen bündig mit dem Kragen (C/2) und knicken direkt über dem Kragen um T nach innen, sodass der Laschenfuß über den Glasrand greift (hält das Glas axial).
- Hakenform: Spitze als Schräge (Einführschräge) von P bis L, Haken nach innen.
- Stege: 1,83 mm über Kragenoberkante (nachgemessen 2026-11-30, vorher geschätzt 0,85), Breite 3,0 mm, Dicke 1,0 mm geschätzt, innen bündig mit Glasrand.
- Winkel: Laschen bei 0/120/240°, Stege bei 60/180/300°.
- Flansch wie Original 0,6 mm. Falls zu labbrig: Parameter auf z. B. 1,0 mm, dann L und P um dieselbe Differenz anheben.
- Probedruck: direkt der ganze Ring in PETG (klein, schnell, das Rastverhalten zählt).

## Offen für den Bau
- Kleine Fasen/Rundungen an der Sichtseite.
- Slicer-Feintuning (Schichthöhe, Temperatur) für die Laschen.

## Probedruck 1 (2026-11-30)
- Passung insgesamt gut.
- Stege zu niedrig gedruckt (0,75 statt 1,83 mm über Kragen), korrigiert.
- Starkes Stringing bei 240 °C, Gegenmaßnahmen im Orca-Projekt gesetzt.
- Laschen: Ring 1 beim Einsetzen mit zu viel Druck gebrochen, Ring 2 ohne Bruch eingerastet. Mit vorsichtigem Einsetzen funktioniert Weg 1, keine Geometrieänderung nötig.
- Laschenfuß verstärkt (Bruchstelle Ring 1: Übergang zum Kragen): Dicke 1,4 mm am Kragen, läuft über den Knick auf 0,9 mm aus, Verstärkung nach innen, außen bündig. Glasspiel dadurch ca. 1,1 mm.
