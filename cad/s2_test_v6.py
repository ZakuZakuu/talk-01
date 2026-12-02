# SPDX-License-Identifier: CERN-OHL-P-2.0
"""v6 test pieces (2026-12-02), to print before the whole body:
  * DIAL TEST: the top right of the body (the wheel's bore and tube, its detent arm in the floor) and the matching corner of the back
    plate (the three foam posts), with the real wheel and switch board: put in the board with its two switches, the foam, close with
    the back corner (hold it with tape), push the wheel in: four clicks, the switches click in the right order, the wheel pulls out;
  * FIT CARD 2: the stand's hinge holes as teardrops (2.1 / 2.2 / 2.3, 1 to 3 dots) in a standing wall, as they print in the plate.
    python3 cad/s2_test_v6.py"""
import math
import os
import cadquery as cq
from export_util import export_stl
from s2_lower import box, cyl
import s2_body as BD
import s2_back as B
import s2_frame as F
import s2_stand as S

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
CUT = (18.0, 58.0, 48.0, 88.0)


def dial_test_body():
    return BD.body().intersect(box(CUT[0], CUT[1], -1, CUT[2], CUT[3], 20))


def dial_test_back():
    return B.back().intersect(box(CUT[0], CUT[1], -1, CUT[2], CUT[3], 20))


def fit_card2():
    """A standing wall with three teardrop holes (along y, roofs up as printed), 1 to 3 dots under them."""
    s = box(0, 0, 0, 30, 12, 1.6).union(box(0, 0, 1.6 - 0.01, 30, 3.0, 8.0))
    for i, d in enumerate((2.1, 2.2, 2.3)):
        x, r = 5.0 + i * 10.0, d / 2
        pts = [(x + r * math.cos(math.radians(a)), 4.6 + r * math.sin(math.radians(a))) for a in range(-225, 46, 15)] + [(x, 4.6 + r * math.sqrt(2))]
        s = s.cut(cq.Workplane("XZ").workplane(offset=1).polyline(pts).close().extrude(-6))
        for k in range(i + 1):
            s = s.cut(cyl(x - 1.0 + k * 1.0, 8.0, 0.35, 1.2, 1.7))
    return s


def build():
    os.makedirs(OUT, exist_ok=True)
    export_stl(F.to_print(dial_test_body()), os.path.join(OUT, "test_dial_body_PRINT_floor_down.stl"), 0.02, 0.1)
    export_stl(dial_test_back(), os.path.join(OUT, "test_dial_back_PRINT_outer_face_down.stl"), 0.02, 0.1)
    export_stl(fit_card2(), os.path.join(OUT, "test_fit_card2_PRINT_as_is.stl"), 0.02, 0.1)


if __name__ == "__main__":
    build()
    print("v6 test pieces built")
