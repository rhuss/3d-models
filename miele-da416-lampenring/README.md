# Lamp cover ring for Miele DA 416-4

Replacement for the plastic ring that holds the protective glass in front of the hob lights of a Miele DA 416-4 range hood. The original broke; this one reuses the original glass and snaps into the hood the same way.

Measured on a DA 416-4. The DA 419-4 shares the same manual and lamp type, but I have not checked it.

## Files

| File | Purpose |
|---|---|
| `lampenring.stl` | print file |
| `lampenring.step` | CAD exchange (for remixing in other CAD tools) |
| `lampenring.3mf` | OrcaSlicer project, two rings on the plate, settings below |
| `lampenring.py` | parametric source (build123d) |
| `test_lampenring.py` | dimension checks |
| `docs/design.md` | design notes and measurements (German) |
| `docs/messblatt.png` | measurement sheet used to take the dimensions from the intact ring |

## Key dimensions (mm)

| | |
|---|---|
| Flange outer Ø | 53.30 |
| Collar outer Ø | 43.21 |
| Light opening Ø | 37.92 |
| Glass Ø × thickness | 39.86 × 1.27 |
| Total height (tab tip) | 10.73 |
| Snap tabs | 3 × at 120°, 0.9 mm spring section, 1.4 mm at the root |

All values are fields of `Params` in `lampenring.py`.

## Print settings

- Material: **PETG**. Only with an LED retrofit (G4 LED). The original 20 W halogen bulbs get hot enough to soften PETG; for halogen use ASA.
- Orientation: visible (silver) side down on the bed, no supports
- Layer height 0.1 mm (first layer 0.2 mm), wall line width 0.45 mm
- Nozzle 232 °C (first layer 235 °C)
- Print two at once: the tabs are tiny per layer, a second ring gives each layer time to cool
- Against stringing: wipe on retract (1.5 mm), z-hop 0.4 mm spiral, travel 200 mm/s, dry filament

## Installation

1. Put the glass into the ring.
2. Press the ring into the hood, pushing directly above the three tabs and evenly. Do not force it: the tabs are printed upright and are the weakest part.

## Rebuild

```bash
make release        # runs the tests, then exports STL and STEP
```

Change a value in `Params` (for example `glass_clearance` or `root_t`) and rebuild.
