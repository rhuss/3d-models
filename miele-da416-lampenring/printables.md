# Printables listing

**Title:** Lamp cover ring for Miele DA 416-4 range hood (replacement part)

**Summary:** Snap-in replacement for the plastic ring that holds the glass in front of the hob light. Reuses the original glass.

**Category:** Household › Replacement parts (or the closest match)

**Tags:** miele, range hood, cooker hood, extractor hood, lamp cover, light cover, replacement part, spare part, petg, parametric, build123d

**License:** Creative Commons Attribution-ShareAlike 4.0

---

## Description

The plastic ring around one of the two hob lights on our Miele DA 416-4 broke, and with it the glass had nothing left to sit in. Miele spare parts for a hood this old are hard to get, so this is a printed replacement, measured from the intact ring on the second light.

It works like the original: the glass lies on a thin lip at the front, three snap tabs hold it from behind and click into the lamp housing, and three small stops keep the glass centred. You keep using the original glass (Ø 39.86 × 1.27 mm).

### Before you print

- **LED only.** The hood ships with 20 W G4 halogen bulbs, which get hot enough to soften PETG over time. Swap them for G4 LEDs (12 V AC/DC, about 2 W) first, or print the ring in ASA.
- Measured on a DA 416-4. The DA 419-4 uses the same lamps and manual and probably the same ring, but I have not checked it. A quick measurement of the outer diameter (53.3 mm) will tell.

### Print settings

- PETG, visible side down on the bed, no supports
- 0.1 mm layers (first layer 0.2 mm), 0.45 mm walls
- 232 °C nozzle (235 °C first layer)
- Print two at once. Above the collar each layer is only six tiny islands, and the second ring gives every layer time to cool
- PETG strings a lot on this part. Wipe on retract, a low spiral z-hop and dry filament help

The 3MF is the OrcaSlicer project I printed with (Artillery Sidewinder X1). Use it as a reference for the settings and switch to your own printer profile.

### Installing

Put the glass in, then press the ring into the hood directly above the three tabs, evenly and without force. The tabs are printed upright, so their layers run across the bending direction. On my first test ring I pushed too hard and broke them at the root. The root is reinforced now, and the second ring snapped in without problems.

### Source

The model is parametric (Python, build123d). Glass clearance, tab thickness and all measured dimensions are parameters, with tests for the critical ones:
https://github.com/rhuss/3d-models/tree/main/miele-da416-lampenring

Not affiliated with or endorsed by Miele. The brand and model name only describe what this part fits.

Author: Roland Huß [AIA PAI Nc Hin R Claude Opus 5.5 v1.0](https://aiattribution.github.io/statements/AIA-PAI-Nc-Hin-R-?model=Claude%20Opus%205.5-v1.0)

---

## Upload checklist

- [ ] Photos: printed ring with glass, installed in the hood (light on and off), side view of a tab
- [ ] Optional: `docs/messblatt.png` as an extra image
- [ ] Files: `lampenring.stl`, `lampenring.step`, `lampenring.3mf`
- [ ] Print settings fields: PETG, 0.1 mm, no supports, infill irrelevant (solid part)
- [ ] GitHub repo pushed before publishing (the link above points to it)
