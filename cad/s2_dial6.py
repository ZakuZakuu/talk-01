# SPDX-License-Identifier: CERN-OHL-P-2.0
"""The S2 DIAL, v6 (2026-12-02): rebuilt after the owner's first full print ("the cam is thin, the D hole prints poorly, the switches'
legs were not allowed for, the wheel must come off to fit the plate").

Two printed parts instead of five:
  * WHEEL: one solid piece, the knob in front and the cam behind (the Gray-code ridges are on its back face, so there is no thin cam
    and no D hole), on a round Ø5 stub. It is pushed in from the front and pulled out by hand, like a push-on knob: a nub on a springy
    arm in the body's floor (in the floor's plane, the same kind of arm as the cap's catches, which the owner tested) runs in a groove
    round the wheel (that holds it in) and clicks into four pockets (the four modes' detents).
  * SWITCH BOARD: a printed 'pcb' (1.6 mm, as a real one) that carries the two 6 x 6 x 4.3 through-hole switches: their legs go
    through holes and are bent flat underneath, the wires are soldered to the bent legs. It has the stub's bearing hole and three
    pillars: two key into the tube's notches (it cannot turn), the third rests on the tube's end. Three foam pads on posts of the back
    plate push it forward: a switch clicks first (its 2.5 N is less than the foam's preload), then the whole board gives way a little,
    so nothing jams if the print is off by a few tenths.
Assembled coordinates (z = 0 the back, the face at z = 17). Printed: the wheel face down, the board flat.
    python3 cad/s2_dial6.py
"""
import math
import os
import cadquery as cq
from export_util import export_stl
from s2_lower import box, cyl
from s2_params import W, H, WHEEL_R
import s2_graphics as G
import s2_switch as SW

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
CX, CY = 32.9, 75.0
WHEEL_Z0, WHEEL_Z1 = 11.2, 19.0          # the back face (the cam's face) and the front
WHEEL_FILLET = 1.0
KNURL_Z0 = 15.0                          # the knurl only where it shows (the part in the floor is smooth, for the detent)
GROOVES, GROOVE_R = 40, 0.45
STUB_D, STUB_Z0 = 6.0, 5.6            # v7: Ø6, ends 0.1 below the switch board's back (the screw's washer rests on it, not on the board)
STUB_NOTCH = 0.9                      # v8: four 90 deg V grooves along the stub, 0.9 deep (1.8 wide): the ball seats on their flanks (centre r 4.22), 0.28 in from r 4.5
SCREW_PILOT = (1.7, 8.0)              # v7: an M2 self-tapping screw from the back, with a printed washer (s2_wheel_washer), holds the wheel
BALL_D, BALL_Z, BALL_ANGLE = 3.0, 8.0, 340.0   # v7: a Ø3 steel ball on a spring in a radial bore of the switch board, to the stub's lower right (clear of the chamfer wall and of switch B)
BALL_BORE_D, BALL_BORE_END = 3.25, 10.0       # the bore (a teardrop, printed lying) runs from the bearing out to r 10 (spring 0.4 x 3 x 6)
NOSE = (3.0, 12.2, 2.3, 10.0)                  # the boss that carries the bore: r0, r1, half width, top z (under the ridges' path, 0.25 clear)
SPRING_PIN = (11.0, 1.85)                      # a 1.75 filament pin, pushed in from above across the bore at r 11, holds the spring (the bore is open at its outer end)
# v8 (owner, 2026-12-07: the ball jammed in its round bore, printed lying, and the wheel pressed the switches even off the ridges):
CHANNEL_W, CHANNEL_Z = 3.4, (6.4, 9.6)          # the ball's bore is now a square channel: walls print true in width, its roof bridges 3.4 mm
LIP_W, LIP_R = 2.8, 3.6                         # at the bearing it narrows to a 2.8 slot (to r 3.6): the ball cannot pass (centre at least r 4.14, 0.08 short of its seat)
THRUST = (4.1, 10.8)                            # v8: a shoulder round the stub on the wheel's back (r up to 4.1, down to z 10.8): it rests on a shim on the board's collar,
SHIMS = (0.4, 0.6, 0.8, 1.0, 1.2)               # so the wheel's height is set by the board, not by the body; 0.8 is nominal; thinner = the ridges press harder
SHIM_R = (3.25, 4.1)
# the detent and the hold: a groove round the wheel and four pockets, both at the floor's height
DET_Z = (13.4, 14.2)
GROOVE_DEPTH = 0.2                       # the nub rides here between the modes (holds the wheel in)
POCKET_DEPTH = 0.5                       # the four detents
NUB_TIP_R = 9.9                          # the nub's tip, free (0.1 preload in a pocket, 0.4 in the groove)
NUB_ANGLE = 180.0                        # the nub is on the wheel's left; pocket k at 180 - 45 k turns to it when the wheel turns +45 k
# the Gray code, as before: switch A at 125 deg, B at 270 deg (world); ridges in the wheel's frame (including 7 deg stair ramps)
SWITCH_R = 7.0
SWITCH_ANGLES = {"A": 125.0, "B": 270.0}
RIDGES = {"A": (-35.0, 60.0), "B": (155.0, 250.0)}
RIDGE_RAMP = 12.0                        # v8 (owner, 2026-12-07: the 7 deg stairs knocked the loose switches over): a long smooth ramp, 12 deg each side of
                                         # the ridge's end (24 deg, about 2.9 mm at r 7 for 0.85 mm of rise: about 16 deg of slope)
FENCE = (0.15, 1.0, 2.2)                 # v8: low walls on the board at each switch's two leading/trailing sides: gap, thickness, height
RIDGE_R0, RIDGE_R1 = 6.2, 7.8           # narrow enough to miss the switch top's four bumps
PRESS = 0.35                             # v7 (no foam): how far a ridge pushes a button: in the middle between the click (about 0.25) and the end of the stroke (about 0.5)
# the switch board
BOARD_Z = (5.0, 6.6)
RIDGE_H = WHEEL_Z0 - (BOARD_Z[1] + SW.TOTAL_H - PRESS)   # from the owner's measured switch height (1.0 mm)
BOARD_R = 10.8
BEARING_D = 6.4
PILLARS = {150.0: 10.55, 241.0: 11.3, 299.0: 11.3}     # angle: top z (241 and 299 reach into the tube's notches)
PILLAR_R, PILLAR_W = 12.0, 2.0
FOAM_POSTS = ((195.0, 8.0), (345.0, 8.0), (50.0, 5.5))  # on the back plate: (angle, radius); 3 x 3 mm foam squares
FOAM_SQ = 3.0
FOAM_T, FOAM_PRELOAD = 2.0, 0.4


def polar(r, a):
    return CX + r * math.cos(math.radians(a)), CY + r * math.sin(math.radians(a))


def sector(r0, r1, a0, a1, z0, z1, n=24):
    po = [polar(r1, a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    pi = [polar(r0, a1 - (a1 - a0) * i / n) for i in range(n + 1)]
    return cq.Workplane("XY").workplane(offset=z0).polyline(po + pi).close().extrude(z1 - z0)


def wheel():
    w = cyl(CX, CY, WHEEL_R, WHEEL_Z0, WHEEL_Z1).faces(">Z").edges().fillet(WHEEL_FILLET)
    w = w.faces("<Z").edges().chamfer(0.8)                    # the back edge: the nub rides up it when the wheel goes in
    for i in range(GROOVES):
        a = 2 * math.pi * i / GROOVES
        w = w.cut(cyl(CX + (WHEEL_R + 0.05) * math.cos(a), CY + (WHEEL_R + 0.05) * math.sin(a), GROOVE_R, KNURL_Z0, WHEEL_Z1 + 1))
    w = w.cut(G.wheel_pointer_cut(WHEEL_Z1))
    # the ridges on the back face, with stair ramps at their ends
    zb = WHEEL_Z0
    steps = 4
    steps = 16
    for k, (a0, a1) in RIDGES.items():
        w = w.union(sector(RIDGE_R0, RIDGE_R1, a0 + RIDGE_RAMP, a1 - RIDGE_RAMP, zb - RIDGE_H, zb + 0.01))
        da = 2 * RIDGE_RAMP / steps                      # v8: the ramp runs from a0 - RAMP (height 0) to a0 + RAMP (full), in fine steps
        for i in range(steps):
            h = RIDGE_H * (i + 1) / (steps + 1)
            w = w.union(sector(RIDGE_R0, RIDGE_R1, a0 - RIDGE_RAMP + i * da, a0 + RIDGE_RAMP, zb - h, zb + 0.01, 6))
            w = w.union(sector(RIDGE_R0, RIDGE_R1, a1 - RIDGE_RAMP, a1 + RIDGE_RAMP - i * da, zb - h, zb + 0.01, 6))
    w = w.union(cyl(CX, CY, THRUST[0], THRUST[1], zb + 0.01))           # v8: the thrust shoulder
    stub = cyl(CX, CY, STUB_D / 2, STUB_Z0, zb + 0.01).faces("<Z").edges().chamfer(0.6)
    for k in range(4):                    # v7: the ball's four detent grooves, V-shaped (90 deg), along the stub, at 0 - 45 k in the wheel's frame
        a = BALL_ANGLE - 45.0 * k
        d = STUB_NOTCH
        tri = cq.Workplane("XY").workplane(offset=STUB_Z0 - 0.1).polyline([(STUB_D / 2 + 0.5, -(d + 0.5)), (STUB_D / 2 - d, 0.0), (STUB_D / 2 + 0.5, d + 0.5)]).close().extrude(zb - 0.3 - STUB_Z0)
        stub = stub.cut(tri.rotate((0, 0, 0), (0, 0, 1), a).translate((CX, CY, 0)))
    stub = stub.cut(cyl(CX, CY, SCREW_PILOT[0] / 2, STUB_Z0 - 0.1, STUB_Z0 + SCREW_PILOT[1]))
    return w.union(stub)


def switch_centres():
    return {k: polar(SWITCH_R, a) for k, a in SWITCH_ANGLES.items()}


def board():
    z0, z1 = BOARD_Z
    keep = cq.Workplane("XY").polyline([(-50, -50), (118.3 + 50, -50), (-50, 118.3 + 50)]).close().extrude(60).translate((0, 0, -20))   # inside the chamfer wall
    b = cyl(CX, CY, BOARD_R, z0, z1).intersect(keep).intersect(box(0, 0, z0 - 1, 46.0, 86.0, z1 + 1))
    for a, ztop in PILLARS.items():
        px, py = polar(PILLAR_R, a)
        spoke = box(0, -1.5, z0, PILLAR_R, 1.5, z1).rotate((0, 0, 0), (0, 0, 1), a).translate((CX, CY, 0))
        pil = box(-PILLAR_W / 2, -PILLAR_W / 2, z0, PILLAR_W / 2, PILLAR_W / 2, ztop).rotate((0, 0, 0), (0, 0, 1), a).translate((px, py, 0))
        b = b.union(spoke).union(pil)
    r0, r1, hw, ztop = NOSE                # v7: the ball's boss and its radial bore (a teardrop: its roof prints without a bridge)
    nose = box(r0, -hw, z1 - 0.01, r1, hw, ztop).rotate((0, 0, 0), (0, 0, 1), BALL_ANGLE).translate((CX, CY, 0))
    b = b.union(nose).union(cyl(CX, CY, BEARING_D / 2 + 0.6, z1 - 0.01, ztop))     # and a collar round the bearing (inside the switches)
    b = b.cut(cyl(CX, CY, BEARING_D / 2, z0 - 1, ztop + 1))
    z0c, z1c = CHANNEL_Z                   # v8: a square channel (true width), open at its outer end, a 2.8 slot at the bearing
    cut = box(LIP_R, -CHANNEL_W / 2, z0c, r1 + 1.0, CHANNEL_W / 2, z1c).union(box(BEARING_D / 2 - 0.5, -LIP_W / 2, z0c, LIP_R + 0.01, LIP_W / 2, z1c))
    cut = cut.union(cyl(SPRING_PIN[0], 0.0, SPRING_PIN[1] / 2, z0 - 1, ztop + 1))                      # the spring's cross pin
    b = b.cut(cut.rotate((0, 0, 0), (0, 0, 1), BALL_ANGLE).translate((CX, CY, 0)))
    g, t, fh = FENCE                       # v8: the fences take the sideways push of the ridges, so the switches cannot tip out of their holes
    for k, a in SWITCH_ANGLES.items():
        sx, sy = polar(SWITCH_R, a)
        for sg in (-1, 1):
            x0 = sg * (SW.BODY / 2 + g)
            f = box(min(x0, x0 + sg * t), -SW.BODY / 2 + 0.5, z1 - 0.01, max(x0, x0 + sg * t), SW.BODY / 2 - 0.5, z1 + fh)
            b = b.union(f.rotate((0, 0, 0), (0, 0, 1), a + 90.0).translate((sx, sy, 0)))
    for k, a in SWITCH_ANGLES.items():
        sx, sy = polar(SWITCH_R, a)
        b = b.cut(SW.leg_holes(sx, sy, z0 - 1, z1 + 1, a + 90.0))
    return b


def switches():
    out = None
    for k, a in SWITCH_ANGLES.items():
        sx, sy = polar(SWITCH_R, a)
        s = SW.placed(sx, sy, BOARD_Z[1], a + 90.0)
        out = s if out is None else out.union(s)
    return out


def washer():
    """v7: the printed washer under the wheel's retaining screw (Ø10, larger than the bearing)."""
    w = cyl(0, 0, 5.0, 0, 1.2).cut(cyl(0, 0, 1.25, -1, 2))
    cone = cq.Solid.makeCone(2.1, 1.0, 1.1, cq.Vector(0, 0, -0.01), cq.Vector(0, 0, 1))      # v8: countersunk for the M2 flat head (it bears on the board's back)
    return w.cut(cq.Workplane("XY").add(cone))


def shim(t):
    """v8: a thin ring between the wheel's thrust shoulder and the board's collar; its thickness sets how hard the ridges press."""
    return cyl(0, 0, SHIM_R[1], 0, t).cut(cyl(0, 0, SHIM_R[0], -1, t + 1))


def ball_and_spring():
    """Stand-ins: the ball sitting in a groove, and the spring behind it in the bore."""
    rc = (STUB_D / 2 - STUB_NOTCH) + (BALL_D / 2) * math.sqrt(2)       # v8: the ball seated in a groove (4.02); its back at 5.52
    bx, by = polar(rc, BALL_ANGLE)
    ball = cq.Workplane("XY").add(cq.Solid.makeSphere(BALL_D / 2, cq.Vector(bx, by, BALL_Z)))
    spr = cq.Workplane("YZ").workplane(offset=rc + BALL_D / 2 - 0.2).center(0, BALL_Z).circle(1.4).circle(1.0).extrude(SPRING_PIN[0] - SPRING_PIN[1] / 2 - rc - BALL_D / 2 + 0.2)
    return ball, spr.rotate((0, 0, 0), (0, 0, 1), BALL_ANGLE).translate((CX, CY, 0))


def floor_detent(s, z_floor0, z_floor1, bore_r):
    """Cut the detent arm into the body's floor beside the bore at NUB_ANGLE (180: the bore's left) and add its nub."""
    xb = CX - bore_r                     # the bore's edge on the axis line (21.8)
    xi = xb - 0.25                       # the arm's inner face
    w, cut, y0, y1 = 1.2, 0.8, CY - 4.0, CY + 4.0
    s = s.cut(box(xi, y0, z_floor0 - 0.1, xb + 1.5, y1, z_floor1 + 0.1))                     # free the arm from the bore side
    s = s.cut(box(xi - w - cut, y0 - cut, 9.0, xb + 1.5, y1, z_floor0 + 0.01))               # and from the wheel's tube under it (the tube is open there)
    s = s.cut(box(xi - w - cut, y0 - cut, z_floor0 - 0.1, xi - w, y1, z_floor1 + 0.1))       # the outer cut
    s = s.cut(box(xi - w - cut, y0 - cut, z_floor0 - 0.1, xi + 0.01, y0, z_floor1 + 0.1))     # under the free end
    tip_x = CX - NUB_TIP_R
    hw = tip_x - xi + 0.15
    nub = cq.Workplane("XY").workplane(offset=DET_Z[0] + 0.05).polyline([(xi - 0.01, CY - hw), (tip_x, CY - 0.15), (tip_x, CY + 0.15), (xi - 0.01, CY + hw)]).close().extrude(DET_Z[1] - DET_Z[0] - 0.1)
    return s.union(nub)


def build():
    os.makedirs(OUT, exist_ok=True)
    wh = wheel()
    f = wh.rotate((0, 0, 0), (1, 0, 0), 180)
    bb = f.val().BoundingBox()
    export_stl(f.translate((-bb.xmin, -bb.ymin, -bb.zmin)), os.path.join(OUT, "s2_wheel_PRINT_front_down.stl"), 0.02, 0.1)
    bd = board()
    bb = bd.val().BoundingBox()
    export_stl(bd.translate((-bb.xmin, -bb.ymin, -bb.zmin)), os.path.join(OUT, "s2_switch_board_PRINT_flat.stl"), 0.02, 0.1)
    export_stl(washer(), os.path.join(OUT, "s2_wheel_washer_PRINT_flat.stl"), 0.02, 0.1)
    for t in SHIMS:
        export_stl(shim(t), os.path.join(OUT, "s2_wheel_shim_%.1fmm_PRINT_flat.stl" % t), 0.02, 0.1)
    return wh, bd


if __name__ == "__main__":
    build()
    print("v6 dial built: wheel and switch board")
