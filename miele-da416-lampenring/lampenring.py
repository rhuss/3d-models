"""Ersatz-Lampenring Miele DA 416-4 (parametrisch, build123d).

Koordinaten: z = 0 ist die Sichtseite (liegt auf dem Druckbett), z zeigt zur Haube.
Maße siehe 2026-11-29-lampenring-design.md.
"""
from dataclasses import dataclass

from build123d import (Axis, BuildPart, BuildSketch, Part, Plane, Polygon, Rot, extrude,
                       revolve)


@dataclass
class Params:
    A: float = 53.30   # Ø Flansch außen
    B: float = 0.60    # Dicke Flansch
    H: float = 1.20    # Höhe Außenrand inkl. Wulst
    C: float = 43.21   # Ø Kragen außen
    D: float = 37.92   # Ø Lichtöffnung
    E: float = 39.86   # Ø Glas
    F: float = 1.27    # Dicke Glas
    J: float = 0.50    # Dicke Auflage-Lippe
    G: float = 2.15    # Höhe Kragen ab Sichtseite
    L: float = 10.73   # Lasche: Spitze ab Sichtseite
    P: float = 8.80    # Lasche: Hakenunterkante ab Sichtseite
    T: float = 0.90    # Lasche: Dicke
    K: float = 0.50    # Lasche: Hakenüberstand nach innen
    Wu: float = 5.68   # Lasche: Breite unten
    Wo: float = 3.93   # Lasche: Breite oben
    glass_clearance: float = 0.30
    rim_width: float = 1.0
    web_above_collar: float = 1.83   # Steghöhe über Kragenoberkante (gemessen)
    root_t: float = 1.4              # Laschendicke am Kragen, läuft über den Knick auf T aus
    web_w: float = 3.0
    web_t: float = 1.0

    @property
    def web_h(self) -> float:
        return self.G + self.web_above_collar

    @property
    def r_collar_in(self) -> float:
        return (self.E + self.glass_clearance) / 2


def _revolve_profile(pts) -> Part:
    with BuildPart() as bp:
        with BuildSketch(Plane.XZ):
            Polygon(*pts, align=None)
        revolve(axis=Axis.Z)
    return bp.part


def build_base(p: Params) -> Part:
    ra, rc, ri, rd = p.A / 2, p.C / 2, p.r_collar_in, p.D / 2
    pts = [
        (rd, 0), (ra, 0), (ra, p.H), (ra - p.rim_width, p.H), (ra - p.rim_width, p.B),
        (rc, p.B), (rc, p.G), (ri, p.G), (ri, p.J), (rd, p.J),
    ]
    return _revolve_profile(pts)


TAB_ANGLES = (0, 120, 240)
WEB_ANGLES = (60, 180, 300)
FOOT_OVERLAP = 0.3   # Laschenfuß taucht so tief in den Kragen ein
KINK_START = 0.0     # Knick beginnt direkt auf dem Kragen (Spec) ...
KINK_END = 1.0       # ... und endet 1 mm darüber
HOOK_FLAT = 0.3      # gerader Teil der Hakenkante vor der Einführschräge


def _tab_width(p: Params, z: float) -> float:
    return p.Wu + (p.Wo - p.Wu) * (z - p.G) / (p.L - p.G)


def build_tab(p: Params) -> Part:
    """Eine Rastlasche bei 0° (+X): Knick nach innen, Haken nach innen."""
    rc, t = p.C / 2, p.T
    z0, z1, z2 = p.G - FOOT_OVERLAP, p.G + KINK_START, p.G + KINK_END
    profile = [
        (rc, z0), (rc, z1), (rc - t, z2), (rc - t, p.L),                      # außen bis Spitze
        (rc - 2 * t - p.K, p.P + HOOK_FLAT), (rc - 2 * t - p.K, p.P),         # Einführschräge, Haken
        (rc - 2 * t, p.P), (rc - 2 * t, z2),                                  # innen zurück
        (rc - p.root_t, z1), (rc - p.root_t, z0),                             # verstärkter Fuß
    ]
    with BuildPart() as radial:
        with BuildSketch(Plane.XZ):
            Polygon(*profile, align=None)
        extrude(amount=p.Wu, both=True)
    w0 = _tab_width(p, z0)
    trapez = [(-w0 / 2, z0), (w0 / 2, z0), (p.Wo / 2, p.L), (-p.Wo / 2, p.L)]
    with BuildPart() as taper:
        with BuildSketch(Plane.YZ.offset(rc - 2 * t - p.K - 1)):
            Polygon(*trapez, align=None)
        extrude(amount=2 * t + p.K + 2)
    return radial.part & taper.part


def build_web(p: Params) -> Part:
    """Ein niedriger Steg bei 0° (+X), innen bündig mit dem Glasraum."""
    ri = p.r_collar_in
    with BuildPart() as bp:
        with BuildSketch(Plane.XY):
            Polygon((ri, -p.web_w / 2), (ri + p.web_t, -p.web_w / 2),
                    (ri + p.web_t, p.web_w / 2), (ri, p.web_w / 2), align=None)
        extrude(amount=p.web_h)
    return bp.part


def build_ring(p: Params) -> Part:
    tab, web = build_tab(p), build_web(p)
    ring = build_base(p)
    for a in TAB_ANGLES:
        ring = ring + Rot(0, 0, a) * tab
    for a in WEB_ANGLES:
        ring = ring + Rot(0, 0, a) * web
    return ring


if __name__ == "__main__":
    from pathlib import Path

    from build123d import export_step, export_stl

    here = Path(__file__).parent
    ring = build_ring(Params())
    export_stl(ring, str(here / "lampenring.stl"), tolerance=0.005, angular_tolerance=0.05)
    export_step(ring, str(here / "lampenring.step"))
    print(ring.bounding_box(), f"volume={ring.volume:.1f} mm3")
