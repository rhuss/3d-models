"""Erzeugt messblatt.svg/.png: was am intakten Miele-Lampenring gemessen werden soll."""
import base64
import subprocess
from pathlib import Path

HERE = Path(__file__).parent
PHOTO = HERE / "foto-rueckseite.png"

W, H = 2400, 1800
out = []


def add(s):
    out.append(s)


def text(x, y, s, size=30, anchor="start", weight="normal", fill="#222"):
    add(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" '
        f'font-weight="{weight}" fill="{fill}">{s}</text>')


def line(x1, y1, x2, y2, stroke="#222", w=2, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{w}"{d}/>')


def dim_h(x1, x2, y, label, ext_from=None, color="#c62828", label_x=None):
    """Horizontale Maßlinie mit Pfeilen; ext_from = y, von dem Hilfslinien kommen."""
    if ext_from is not None:
        for x in (x1, x2):
            line(x, ext_from, x, y + (8 if y > ext_from else -8), "#888", 1.5, "6,4")
    add(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{color}" stroke-width="2.5" '
        f'marker-start="url(#a)" marker-end="url(#a)"/>')
    if label_x is not None:
        text(label_x, y + 10, label, 30, "middle", "bold", color)
        return
    mx = (x1 + x2) / 2
    add(f'<rect x="{mx-24}" y="{y-24}" width="48" height="36" fill="white"/>')
    text(mx, y + 9, label, 30, "middle", "bold", color)


def dim_v(x, y1, y2, label, ext_from=None, color="#c62828", label_side=1, label_y=None):
    if ext_from is not None:
        for y in (y1, y2):
            line(ext_from, y, x + (8 if x > ext_from else -8), y, "#888", 1.5, "6,4")
    add(f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="{color}" stroke-width="2.5" '
        f'marker-start="url(#a)" marker-end="url(#a)"/>')
    text(x + 14 * label_side, label_y or (y1 + y2) / 2 + 10, label, 30,
         "start" if label_side > 0 else "end", "bold", color)


add(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
    f'width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">')
add('<defs><marker id="a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" '
    'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#c62828"/></marker></defs>')
add(f'<rect width="{W}" height="{H}" fill="white"/>')

text(40, 70, "Messblatt Lampenring Miele DA 416-4 (am intakten Ring messen, Angaben in mm)",
     44, weight="bold")

# ---------- Panel 1: Foto mit Elementnummern ----------
s = 780 / 1982
px, py = 40, 130
b64 = base64.b64encode(PHOTO.read_bytes()).decode()
add(f'<image x="{px}" y="{py}" width="780" height="{1790*s:.0f}" '
    f'xlink:href="data:image/png;base64,{b64}"/>')
text(px, py + 1790 * s + 40, "Rückseite (dein Foto): Elemente 1 bis 6", 30, weight="bold")
text(px, py + 1790 * s + 78, "Form und Winkel habe ich aus den Fotos, nur noch Messschieber-Werte.", 26)

features = {1: (1405, 355), 2: (775, 330), 3: (385, 800),
            4: (582, 1270), 5: (1200, 1500), 6: (1615, 1000)}
cx, cy = 1005, 900
for n, (fx, fy) in features.items():
    vx, vy = fx - cx, fy - cy
    ln = (vx * vx + vy * vy) ** 0.5
    ux, uy = vx / ln, vy / ln
    X, Y = px + fx * s, py + fy * s
    MX, MY = X + ux * 70, Y + uy * 70
    line(X, Y, MX, MY, "#c62828", 3)
    add(f'<circle cx="{MX}" cy="{MY}" r="24" fill="white" stroke="#c62828" stroke-width="4"/>')
    text(MX, MY + 11, str(n), 32, "middle", "bold", "#c62828")

# ---------- Panel 2: Schnitt ----------
SX, SZ0, U = 1680, 830, 5  # Mitte, Sichtseite, px pro Einheit


def P(r, z):
    return f"{SX + r*U:.0f},{SZ0 - z*U:.0f}"


text(1060, 160, "Schnitt durch den Ring (schematisch, nicht maßstäblich)", 30, weight="bold")
ring = [(60, 0), (100, 0), (100, 13), (95, 13), (95, 8), (72, 8), (72, 17), (66, 17),
        (66, 6), (60, 6)]
for side in (1, -1):
    pts = " ".join(P(side * r, z) for r, z in ring)
    add(f'<polygon points="{pts}" fill="#e8e4da" stroke="#222" stroke-width="2.5"/>')
glass = " ".join(P(r, z) for r, z in [(-65.5, 6), (65.5, 6), (65.5, 14), (-65.5, 14)])
add(f'<polygon points="{glass}" fill="#cfe8f3" stroke="#3b7fa3" stroke-width="2"/>')
line(SX, SZ0 + 40, SX, SZ0 - 40 * U, "#999", 1.5, "18,6,4,6")
text(SX + 10, SZ0 - 11 * U + 8, "Glas", 24, fill="#3b7fa3")
# Elemente-Stummel
text(1060, 210, "Glas liegt lose auf der Lippe J, gehalten von Laschen und Stegen (Detail unten links).", 26, fill="#666")
text(SX, SZ0 + 130, "Sichtseite (silber, zeigt nach unten zum Herd)", 26, "middle", fill="#444")

# Durchmesser unten
dim_h(SX - 100 * U, SX + 100 * U, SZ0 + 85, "A", ext_from=SZ0)
dim_h(SX - 60 * U, SX + 60 * U, SZ0 + 45, "D", ext_from=SZ0)
# Durchmesser oben
dim_h(SX - 72 * U, SX + 72 * U, SZ0 - 17 * U - 140, "C", ext_from=SZ0 - 17 * U)
dim_h(SX - 66 * U, SX + 66 * U, SZ0 - 17 * U - 70, "E", ext_from=SZ0 - 17 * U)
# Höhen rechts
dim_v(SX + 100 * U + 45, SZ0, SZ0 - 8 * U, "B", ext_from=SX + 100 * U)
dim_v(SX + 100 * U + 120, SZ0, SZ0 - 13 * U, "H", ext_from=SX + 100 * U)
dim_v(SX + 72 * U + 60, SZ0, SZ0 - 17 * U, "G", ext_from=SX + 72 * U, label_y=SZ0 - 17 * U - 10)
# Lippe und Glas in der Mitte
dim_v(SX + 30, SZ0, SZ0 - 6 * U, "J")
dim_v(SX - 30, SZ0 - 6 * U, SZ0 - 14 * U, "F", label_side=-1)

# ---------- Panel 3: Element-Detail ----------
oy = 1040
text(40, oy, "Hohe Lasche (1, 3, 5) und niedriger Steg (2, 4, 6)", 30, weight="bold")
base, fl = 1720, 1690  # Sichtseite, Oberkante Flansch
add(f'<rect x="80" y="{fl}" width="540" height="{base-fl}" fill="#e8e4da" stroke="#222" stroke-width="2"/>')
add(f'<rect x="360" y="1600" width="80" height="{fl-1600}" fill="#e8e4da" stroke="#222" stroke-width="2"/>')
add('<polygon points="420,1600 395,1480 395,1270 370,1270 370,1255 411,1180 411,1480 440,1600" '
    'fill="#e8e4da" stroke="#222" stroke-width="2"/>')
text(100, fl - 12, "Flansch", 22, fill="#666")
text(455, 1640, "Kragen", 22, fill="#666")
text(470, 1420, "Seitenansicht Lasche", 22, fill="#666")
text(470, 1450, "links = innen (Glas)", 22, fill="#666")
dim_v(300, base, 1180, "L", ext_from=370, label_side=-1)
dim_v(220, base, 1270, "P", ext_from=370, label_side=-1)
dim_h(370, 395, 1305, "K", ext_from=1270, label_x=340)
dim_h(395, 411, 1380, "T", ext_from=1420, label_x=440)
dim_h(440, 620, 1765, "R", ext_from=base)
# Vorderansicht Lasche (trapezförmig)
add('<polygon points="720,1600 820,1600 795,1180 745,1180" fill="#e8e4da" stroke="#222" stroke-width="2"/>')
line(690, 1600, 850, 1600, "#222", 2)
text(770, 1700, "Vorderansicht", 22, "middle", fill="#666")
dim_h(745, 795, 1140, "Wo", ext_from=1180)
dim_h(720, 820, 1645, "Wu", ext_from=1600)
# Steg
add('<rect x="875" y="1530" width="40" height="70" fill="#e8e4da" stroke="#222" stroke-width="2"/>')
line(860, 1600, 935, 1600, "#222", 2)
text(895, 1700, "Steg", 22, "middle", fill="#666")

# ---------- Tabellen ----------
tx, ty, rh = 1000, 1060, 54
rows = [
    ("A", "Ø Flansch außen *"),
    ("B", "Dicke Flansch"),
    ("H", "Höhe am Außenrand inkl. Wulst hinten"),
    ("C", "Ø Kragen außen *"),
    ("E", "Ø Glas *"),
    ("D", "Ø Lichtöffnung vorne *"),
    ("J", "Dicke Auflage-Lippe (vorne)"),
    ("F", "Dicke Glas *"),
    ("G", "Höhe Kragen ab Sichtseite *"),
    ("M", "Haube: Ø Rastkante der Haken *"),
    ("N", "Haube: Tiefe Auflage bis Rastkante"),
]
text(tx, ty - 20, "Ring, Glas und Haube", 30, weight="bold")
for i, (k, d) in enumerate(rows):
    y = ty + i * rh
    add(f'<rect x="{tx}" y="{y}" width="640" height="{rh}" fill="{"#f6f4ef" if i % 2 else "white"}" '
        f'stroke="#bbb"/>')
    text(tx + 14, y + 37, k, 28, weight="bold", fill="#c62828")
    text(tx + 60, y + 37, d, 25)
    text(tx + 630, y + 37, "_______", 26, "end", fill="#999")

t2x = 1660
text(t2x, ty - 20, "Lasche und Steg (je einmal messen)", 30, weight="bold")
cols = [("", 210), ("L", 64), ("P", 64), ("T", 64), ("K", 64), ("Wu", 64), ("Wo", 64), ("R", 64)]
rows2 = [("Lasche (1,3,5)", set()), ("Steg (2,4,6)", {"P", "K", "Wo"})]
x = t2x
for name, w in cols:
    add(f'<rect x="{x}" y="{ty}" width="{w}" height="{rh}" fill="#efe9dd" stroke="#bbb"/>')
    text(x + w / 2, ty + 37, name, 26, "middle", "bold", "#c62828")
    x += w
for n, (label, na) in enumerate(rows2, start=1):
    y = ty + n * rh
    x = t2x
    for j, (name, w) in enumerate(cols):
        fill = "#ddd" if name in na else "white"
        add(f'<rect x="{x}" y="{y}" width="{w}" height="{rh}" fill="{fill}" stroke="#bbb"/>')
        if j == 0:
            text(x + 12, y + 37, label, 25, weight="bold")
        x += w
legend = ["L: Spitze bis Sichtseite",
          "P: Unterkante Haken bis Sichtseite",
          "T: Dicke der Lasche   K: Hakenüberstand",
          "Wu / Wo: Breite unten / oben",
          "R: Außenkante am Fuß bis Außenkante Flansch",
          "Steg: L = Höhe ab Sichtseite, Wu = Breite",
          "Grau = entfällt beim Steg"]
for i, l in enumerate(legend):
    text(t2x, ty + 3 * rh + 30 + i * 36, l, 23, fill="#444")
text(t2x, ty + 3 * rh + 30 + 7 * 36 + 24, "* = am wichtigsten. L, P, T, K der Lasche", 23, weight="bold", fill="#c62828")
text(t2x, ty + 3 * rh + 30 + 8 * 36 + 24, "sind ebenfalls Pflicht, Rest hilft beim Feinschliff.", 23, weight="bold", fill="#c62828")

add("</svg>")
svg = HERE / "messblatt.svg"
svg.write_text("\n".join(out), encoding="utf-8")
subprocess.run(["rsvg-convert", "-o", str(HERE / "messblatt.png"), str(svg)], check=True)
print("ok")
