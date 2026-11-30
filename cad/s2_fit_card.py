# SPDX-License-Identifier: CERN-OHL-P-2.0
"""The S2 FIT CARD (2026-11-30): one small flat piece (about 20 minutes) to try the real parts in before the body is printed.

  * three horizontal holes for a 1.75 mm filament pin, Ø1.9, 2.0, 2.1 (1, 2, 3 dots): the stand's and the key's pins
    (the body uses 2.0 for a snug fit and 2.1 for the stand's light friction);
  * the microphone seat: a Ø14.2 pocket 2 mm deep (the frame's seat): does the round board drop in without play?
  * the lamp's hole, Ø1.9, through: does the clear filament slide in?
  * a tact-switch cup as on the key's brackets: 6.3 wide between its walls (a 6 x 6 switch plus 0.15 a side).
Printed flat, as exported.
    python3 cad/s2_fit_card.py
"""
import os
import cadquery as cq
from export_util import export_stl
from s2_lower import box, cyl

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")


def card():
    s = box(0, 0, 0, 52, 24, 2.0)
    # the pin bar: three horizontal holes along y at z 3.0
    s = s.union(box(2, 2, 2.0 - 0.01, 18, 20, 4.6))
    for i, d in enumerate((1.9, 2.0, 2.1)):
        x = 5.0 + i * 5.0
        s = s.cut(cq.Workplane("XZ").workplane(offset=-21).center(x, 3.0).circle(d / 2).extrude(20))
        for k in range(i + 1):
            s = s.cut(cyl(x - 1.0 + k * 1.0, 22.3, 0.35, 1.6, 2.1))
    # the microphone seat
    s = s.union(cyl(30, 12, 9.0, 2.0 - 0.01, 4.0)).cut(cyl(30, 12, 7.1, 2.0, 4.1)).cut(cyl(30, 12, 4.0, -0.1, 2.1))
    # the lamp hole
    s = s.cut(cyl(44, 19, 0.95, -0.1, 2.1))
    # the switch cup: two walls 6.3 apart, 4 mm tall
    s = s.union(box(40, 2, 2.0 - 0.01, 50.3, 2.9, 6.0)).union(box(40, 9.2, 2.0 - 0.01, 50.3, 10.1, 6.0))
    return s


def build():
    os.makedirs(OUT, exist_ok=True)
    c = card()
    export_stl(c, os.path.join(OUT, "s2_fit_card_PRINT_as_is.stl"), 0.02, 0.1)
    return c


if __name__ == "__main__":
    build()
    print("fit card built into", OUT)
