import math

import pytest
from build123d import Box, Cylinder, Plane, Pos, section, Align

from lampenring import Params, build_base, build_ring

P = Params()
TOL = 0.01


@pytest.fixture(scope="module")
def base():
    return build_base(P)


@pytest.fixture(scope="module")
def ring():
    return build_ring(P)


def section_faces(part, z):
    return section(part, Plane.XY.offset(z)).faces()


def radii(faces, n=64):
    """Sample radii of all section edge points."""
    rs = []
    for f in faces:
        for e in f.edges():
            for i in range(n + 1):
                v = e.position_at(i / n)
                rs.append(math.hypot(v.X, v.Y))
    return rs


def angle_deg(v):
    return math.degrees(math.atan2(v.Y, v.X)) % 360


# ---------- Task 1: Grundkörper ----------

def test_base_outer_diameter(base):
    bb = base.bounding_box()
    assert bb.size.X == pytest.approx(P.A, abs=TOL)
    assert bb.size.Y == pytest.approx(P.A, abs=TOL)


def test_base_height_is_collar(base):
    bb = base.bounding_box()
    assert bb.min.Z == pytest.approx(0, abs=TOL)
    assert bb.max.Z == pytest.approx(P.G, abs=TOL)


def test_light_opening(base):
    assert min(radii(section_faces(base, 0.25))) == pytest.approx(P.D / 2, abs=TOL)


def test_collar_inner(base):
    assert min(radii(section_faces(base, 1.0))) == pytest.approx(P.r_collar_in, abs=TOL)


def test_flange_and_rim(base):
    # z=0.3: one annulus D/2 .. A/2
    rs = radii(section_faces(base, 0.3))
    assert min(rs) == pytest.approx(P.D / 2, abs=TOL)
    assert max(rs) == pytest.approx(P.A / 2, abs=TOL)
    # z=0.9: collar ring + rim ring, nothing in between
    rs = radii(section_faces(base, 0.9))
    gap = [r for r in rs if P.C / 2 + 0.05 < r < P.A / 2 - P.rim_width - 0.05]
    assert not gap
    assert max(rs) == pytest.approx(P.A / 2, abs=TOL)
    assert min(r for r in rs if r > P.C / 2 + 0.05) == pytest.approx(P.A / 2 - P.rim_width, abs=TOL)


def test_base_single_valid_solid(base):
    assert base.is_valid
    assert len(base.solids()) == 1


# ---------- Task 2: Laschen und Stege ----------

def test_total_height(ring):
    assert ring.bounding_box().max.Z == pytest.approx(P.L, abs=TOL)


def test_three_tabs(ring):
    faces = section_faces(ring, 6.0)
    assert len(faces) == 3
    angles = sorted(angle_deg(f.center()) for f in faces)
    for a, exp in zip(angles, (0, 120, 240)):
        d = min(abs(a - exp), 360 - abs(a - exp))
        assert d < 2


def test_hook_points_inward(ring):
    rs = radii(section_faces(ring, P.P + 0.15))
    assert min(rs) == pytest.approx(P.C / 2 - 2 * P.T - P.K, abs=0.02)


def test_tab_width_taper(ring):
    def width(z):
        f = [f for f in section_faces(ring, z) if abs(angle_deg(f.center()) % 360) < 5
             or angle_deg(f.center()) > 355][0]
        bb = f.bounding_box()
        return bb.size.Y

    w_low, w_high = width(P.G + 0.5), width(P.L - 0.5)
    assert w_high < w_low
    assert w_low == pytest.approx(P.Wu, abs=0.15)


def test_three_webs(ring):
    faces = section_faces(ring, 2.6)
    assert len(faces) == 6
    angles = [angle_deg(f.center()) for f in faces]
    for exp in (60, 180, 300):
        assert any(min(abs(a - exp), 360 - abs(a - exp)) < 2 for a in angles)


def test_glass_space_free(ring):
    glass = Pos(0, 0, P.J) * Cylinder(P.r_collar_in - 0.001, P.F,
                                     align=(Align.CENTER, Align.CENTER, Align.MIN))
    inter = ring & glass
    vol = sum(s.volume for s in inter.solids()) if inter else 0
    assert vol < 1e-6


def test_ring_single_valid_solid(ring):
    assert ring.is_valid
    assert len(ring.solids()) == 1


def test_glass_retained_close_above_collar(ring):
    # Spec: Knick direkt über dem Kragen, Laschen greifen über den Glasrand.
    # Spätestens 1,0 mm über dem Kragen muss Laschenmaterial innerhalb des Glasradius liegen.
    assert min(radii(section_faces(ring, P.G + 1.0))) < P.E / 2


def test_web_height_above_collar(ring):
    # Original: Stege 1,83 mm über dem Kragen (gemessen 2026-11-30)
    faces = section_faces(ring, P.G + 1.80)
    assert len(faces) == 6
    assert ring.bounding_box().max.Z > P.G + 1.83 - TOL
    assert len(section_faces(ring, P.G + 1.86)) == 3   # darüber nur noch die Laschen


def _tab0_radial_thickness(ring, z):
    f = [f for f in section_faces(ring, z)
         if angle_deg(f.center()) < 5 or angle_deg(f.center()) > 355][0]
    return f.bounding_box().size.X


def test_tab_root_reinforced(ring):
    # Probedruck 1: Laschen brachen am Übergang zum Kragen -> Fuß verstärkt
    assert _tab0_radial_thickness(ring, P.G + 0.1) >= 1.3


def test_tab_shaft_keeps_spring_thickness(ring):
    assert _tab0_radial_thickness(ring, 6.0) == pytest.approx(P.T, abs=0.02)
