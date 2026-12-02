# SPDX-License-Identifier: CERN-OHL-P-2.0
"""A model of the owner's tact switch: the classic through-hole 6 x 6 (2026-12-02). HEIGHTS AS THE OWNER MEASURED THEM (the seller's
drawing is wrong in height for these): body 3.2, 4.1 overall, about 0.5 of stroke to the bottom (4.1 -> 3.6). Plan sizes and legs from the drawing.
Body 6 x 6 x 3.5, button Ø3.5 to 4.3 overall, four legs 0.7 wide: 6.5 apart across, 4.5 apart along a side, 3.0 below the body
(the first 1.6 straight, like a pcb's thickness, then a kink that spreads to 7.9 and holds the switch in a 1.6 mm board).
Local frame: the body's bottom centre at the origin, the button up (+z), the legs' pairs on +x and -x.
    python3 cad/s2_switch.py"""
import cadquery as cq
from s2_lower import box, cyl

BODY, BODY_H, TOTAL_H, BTN_D = 6.0, 3.2, 4.1, 3.5     # measured by the owner
STROKE = 0.5                             # measured: pressed to the bottom, 4.1 -> 3.6
LEG_X, LEG_Y, LEG_W, LEG_T, LEG_L, LEG_STRAIGHT = 3.25, 2.25, 0.7, 0.3, 3.0, 1.6
BUMP_R, BUMP_H = 0.6, 0.5
TRAVEL, FORCE_N = 0.2, 2.55
HOLE_D = 1.3                            # the hole for a leg in a printed board (vertical holes print true; a 0.7 x 0.3 leg)


def switch_local(with_legs=True):
    s = box(-BODY / 2, -BODY / 2, 0, BODY / 2, BODY / 2, BODY_H)
    s = s.union(cyl(0, 0, BTN_D / 2, BODY_H - 0.01, TOTAL_H))
    for sx in (-1, 1):
        for sy in (-1, 1):
            s = s.union(cyl(sx * 2.4, sy * 2.4, BUMP_R, BODY_H - 0.01, BODY_H + BUMP_H))
    if with_legs:
        for sx in (-1, 1):
            for sy in (-1, 1):
                x, y = sx * LEG_X, sy * LEG_Y
                s = s.union(box(x - LEG_T / 2, y - LEG_W / 2, -LEG_STRAIGHT, x + LEG_T / 2, y + LEG_W / 2, 0.8))
                s = s.union(box(x - LEG_T / 2 + sx * 0.6, y - LEG_W / 2, -LEG_L, x + LEG_T / 2 + sx * 0.6, y + LEG_W / 2, -LEG_STRAIGHT + 0.01))
    return s


def placed(x, y, z, angle_deg):
    """The switch with its body's bottom centre at (x, y, z), its legs' pairs along the direction angle_deg (the 'x' of the local frame)."""
    return switch_local().rotate((0, 0, 0), (0, 0, 1), angle_deg).translate((x, y, z))


def leg_holes(x, y, z0, z1, angle_deg):
    out = None
    for sx in (-1, 1):
        for sy in (-1, 1):
            h = cyl(sx * LEG_X, sy * LEG_Y, HOLE_D / 2, z0, z1)
            out = h if out is None else out.union(h)
    return out.rotate((0, 0, 0), (0, 0, 1), angle_deg).translate((x, y, 0))


if __name__ == "__main__":
    from export_util import export_stl
    export_stl(switch_local(), "out/tact_6x6x4.3_model.stl", 0.01, 0.1)
    print("switch model written")
