"""Linienansichten des Rings als SVG/PNG zur Sichtprüfung."""
import subprocess
import sys
from pathlib import Path

from build123d import Box, ExportSVG, LineType, Pos, Unit, Align
from lampenring import Params, build_ring

out = Path(sys.argv[1])
p = Params()
ring = build_ring(p)


def view(shape, origin, up, name, scale=8):
    vis, hid = shape.project_to_viewport(origin, viewport_up=up)
    exp = ExportSVG(unit=Unit.MM, scale=scale, line_weight=0.15)
    exp.add_layer("vis", line_weight=0.2)
    exp.add_layer("hid", line_color=(170, 170, 170), line_type=LineType.HIDDEN)
    exp.add_shape(vis, layer="vis")
    exp.add_shape(hid, layer="hid")
    svg = out / f"{name}.svg"
    exp.write(str(svg))
    subprocess.run(["rsvg-convert", "-b", "white", "-w", "1400", "-o", str(out / f"{name}.png"), str(svg)], check=True)


view(ring, (-120, -160, 140), (0, 0, 1), "iso")
# Halbschnitt: alles mit y < 0 weg, Blick von -Y auf die Lasche bei 0°
half = ring & Pos(0, 50, 0) * Box(100, 100, 30, align=(Align.CENTER, Align.CENTER, Align.MIN))
detail = half & Pos(21, 0, 0) * Box(12, 100, 30, align=(Align.CENTER, Align.CENTER, Align.MIN))
view(detail, (21, -200, 6), (0, 0, 1), "schnitt_lasche", scale=30)
print("ok")
