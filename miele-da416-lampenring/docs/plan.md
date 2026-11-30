# Lampenring Miele DA 416-4 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Parametrisches build123d-Modell des Lampenrings, exportiert als STL/STEP und in OrcaSlicer druckfertig in PETG gesliced.

**Architecture:** Ein Skript `lampenring.py` mit einem Parameter-Dataclass `Params` und einer Funktion `build_ring(p) -> Part`. Der Grundkörper ist ein rotiertes Profil, Laschen und Stege werden als einzelne Features erzeugt und polar verteilt. Tests prüfen Maße über Bounding-Box, Querschnitte und Volumen.

**Tech Stack:** Python 3.12, build123d 0.11.1 (Venv `~/.venvs/build123d`), pytest, OrcaSlicer (MCP).

**Spec:** `docs/design.md`

## Global Constraints

- Alle Pfade relativ zum Projektordner. (Ursprünglich ohne Git-Repo umgesetzt.)
- Python immer `~/.venvs/build123d/bin/python`, Pakete mit `uv pip install --python ~/.venvs/build123d/bin/python`.
- Koordinaten: z = 0 ist die Sichtseite (liegt auf dem Druckbett), z wächst Richtung Haube. Achse = Z.
- Maße (mm): A 53,30 · B 0,60 · H 1,20 · C 43,21 · D 37,92 · E 39,86 · F 1,27 · J 0,50 · G 2,15 · L 10,73 · P 8,80 · T 0,90 · K 0,50 · Wu 5,68 · Wo 3,93.
- Annahmen (Parameter): Glasspiel 0,30 auf Ø · Randwulst-Breite 1,0 · Steg Höhe 3,0 / Breite 3,0 / Dicke 1,0 · Laschen bei 0/120/240°, Stege bei 60/180/300°.
- Material PETG, Sichtseite unten, keine Stützen.

## Review Focus

1. Lasche hängt nicht am Grundkörper (Lücke zwischen Laschenfuß und Kragenoberkante) und wird als loses Teil gedruckt: Test, dass das Ergebnis genau ein Solid ist.
2. Etwas ragt in den Glasraum (r < r_collar_in, z ∈ [J, J + F]) und das Glas liegt nicht plan: `test_glass_space_free`. Der Knick übergreift den Glasrand absichtlich nur um ca. 0,13 mm (Laschen federn beim Einlegen kurz auf).
3. Haken zeigt nach außen statt nach innen: Test auf den kleinsten Radius im Bereich z ∈ [P, P + 0,2].
4. Dünne Bereiche (0,5 Lippe, 0,6 Flansch) werden vom Slicer verschluckt: Slice-Check auf Schichtanzahl bei 0,1 mm Schichthöhe.
5. Lasche mit T = 0,9 wird nur einbahnig oder mit Lücke gedruckt: Linienbreite 0,45 im Slicer, Check über describe_plate.

---

### Task 1: Grundkörper (Flansch, Wulst, Lippe, Kragen)

**Files:**
- Create: `lampenring.py`
- Test: `test_lampenring.py`

**Interfaces:**
- Produces: `@dataclass Params` mit den Feldern aus Global Constraints (Namen: `A, B, H, C, D, E, F, J, G, L, P, T, K, Wu, Wo, glass_clearance=0.30, rim_width=1.0, web_h=3.0, web_w=3.0, web_t=1.0`), Property `r_collar_in = (E + glass_clearance) / 2`.
- Produces: `build_base(p: Params) -> Part`, `build_ring(p: Params) -> Part` (in Task 1 nur Grundkörper, Task 2 ergänzt).

- [ ] **Step 1: pytest installieren**
Run: `uv pip install --python ~/.venvs/build123d/bin/python pytest`

- [ ] **Step 2: Failing tests schreiben**

```python
def test_base_outer_diameter():      # bbox x/y size == A ± 0.01
def test_base_height_is_collar():    # bbox z: 0 .. G ± 0.01
def test_light_opening():            # Schnitt bei z=0.25: kleinster Innenradius == D/2 ± 0.01
def test_collar_inner():             # Schnitt bei z=1.0: Innenradius == r_collar_in ± 0.01
def test_flange_and_rim():           # Schnitt bei z=0.9: Material nur r ∈ [A/2-rim_width, A/2] und Kragen; bei z=0.3 Material von D/2 bis A/2
def test_base_single_valid_solid():  # is_valid und len(solids())==1
```

- [ ] **Step 3: Test laufen lassen, FAIL erwarten**
Run: `~/.venvs/build123d/bin/python -m pytest test_lampenring.py -q` → ImportError/FAIL

- [ ] **Step 4: `build_base` implementieren**
Profil in XZ als Polygon, `revolve` um Z. Profilpunkte (r, z): (D/2, 0) → (A/2, 0) → (A/2, H) → (A/2 − rim_width, H) → (A/2 − rim_width, B) → (C/2, B) → (C/2, G) → (r_collar_in, G) → (r_collar_in, J) → (D/2, J).

- [ ] **Step 5: Tests PASS**
Run: wie Step 3 → alle grün

### Task 2: Laschen und Stege

**Files:**
- Modify: `lampenring.py`
- Test: `test_lampenring.py`

**Interfaces:**
- Consumes: `Params`, `build_base`
- Produces: `build_tab(p) -> Part` (eine Lasche bei 0°, auf +X), `build_web(p) -> Part` (ein Steg bei 0°), `build_ring(p)` = Base ∪ 3 Laschen (0/120/240°) ∪ 3 Stege (60/180/300°).

Laschen-Geometrie (Radialprofil in XZ, x = r), danach in Y symmetrisch extrudiert mit Breite Wu und mit einem Trapez in YZ (Wu bei z = G, Wo bei z = L) geschnitten:
- Fuß: r ∈ [C/2 − T, C/2], z ∈ [G − 0,3, G + 1,0] (0,3 Überlappung mit dem Kragen für sichere Verbindung)
- Knick: schräg von z = G + 1,0 bis G + 2,0, Versatz nach innen um T
- Schaft: r ∈ [C/2 − 2T, C/2 − T], z bis L
- Haken nach innen: Innenkante springt bei z = P auf r = C/2 − 2T − K, bleibt bis z = P + 0,3, dann Schräge bis zur Spitze (C/2 − T, L)

Steg: Quader r ∈ [r_collar_in, r_collar_in + web_t], Breite web_w, z ∈ [0, web_h].

- [ ] **Step 1: Failing tests schreiben**

```python
def test_total_height():           # bbox z max == L ± 0.01
def test_three_tabs():             # Schnitt bei z=6.0 ergibt genau 3 Flächen, Schwerpunkte bei 0/120/240° (± 2°)
def test_hook_points_inward():     # Schnitt bei z=P+0.15: kleinster Radius == C/2-2T-K ± 0.02
def test_tab_width_taper():        # Schnitt bei z=L-0.5 Breite < Schnitt bei z=G+0.5 Breite; unten ≈ Wu ± 0.15
def test_three_webs():             # Schnitt bei z=2.6 (über Kragen G, unter web_h): genau 3 Steg-Flächen bei 60/180/300° plus 3 Laschenflächen
def test_glass_space_free():       # Box r < r_collar_in, z ∈ [J, J+F] schneidet ring nicht (Volumen der Schnittmenge < 1e-6)
def test_ring_single_valid_solid():# is_valid, genau 1 Solid
```

- [ ] **Step 2: FAIL bestätigen**
Run: `~/.venvs/build123d/bin/python -m pytest test_lampenring.py -q`

- [ ] **Step 3: `build_tab`, `build_web`, `build_ring` implementieren** (Geometrie oben)

- [ ] **Step 4: Tests PASS**
Run: wie Step 2 → alle grün

### Task 3: Export, Sichtprüfung, Slicen

**Files:**
- Modify: `lampenring.py` (`if __name__ == "__main__":` exportiert `lampenring.stl` und `lampenring.step`)
- Create: `lampenring.3mf` (OrcaSlicer-Projekt)

- [ ] **Step 1: Export**
Run: `~/.venvs/build123d/bin/python lampenring.py` → beide Dateien existieren, STL > 10 kB

- [ ] **Step 2: Render-Sichtprüfung**
Zwei PNG-Ansichten (Rückseite schräg, Seitenschnitt durch eine Lasche) erzeugen und mit den Fotos vergleichen: Haken innen, Knick sichtbar, Stege zwischen den Laschen.

- [ ] **Step 3: OrcaSlicer**
STL laden, **2 Stück** auf die Platte (Ersatzteil und mehr Abkühlzeit pro Schicht für die Laschen). Einstellungen: PETG-Profil des Nutzers, Schichthöhe 0,1 mm, Linienbreite 0,45 mm, Düse am oberen Ende des PETG-Profils, keine Stützen, Brim aus.
Check: `describe_plate`/`get_slice_breakdown` zeigt Lippe ≥ 5 Schichten, Laschen mit 2 Wandlinien, keine Stützen. Ergebnis: Druckzeit und Hinweise an den Nutzer.

- [ ] **Step 4: Übergabe an den Nutzer**
Pfade zu STL, 3MF und Renders, plus was nach dem Probedruck zu prüfen ist (Glas sitzt ohne Klappern, Rasten ohne Bruch, Flansch liegt plan auf).
