# SPDX-License-Identifier: CERN-OHL-P-2.0
"""The S2 BACK PLATE, v3 (2026-11-28): a flat plate (1.8 mm) that closes the lower frame and the upper shell.
Printed FLAT with its outer face DOWN on the bed: everything on the inside grows upward from it; the visible face is the smooth bed face.

What is on it (assembled coordinates, z = 0 the back surface):
  * SIX M2 countersunk self-tapping screws in a symmetric pattern (four in the lower frame, two in the upper shell at y 59) and, at the top
    edge, TWO HOOKS that catch in slots in the upper shell's top wall: the plate goes on top first, then swings down onto the screws;
  * the FLAP STAND's pocket (with its hinge pocket, which sets the stop), a pad that thickens the plate behind it, the hinge pin's hole,
    and a fingernail scoop at the bottom edge;
  * the DEBUG HATCH over the Super Mini: an opening for BOOT, RESET and the board's pads, closed by a flush lid (s2_hatch.py) with two
    hooks at its top and an in-plane latch at its bottom; a nail scoop under it;
  * for the KEY: the pin's boss, the stop post and the two switch brackets (each with side walls that guide the switch and its foam);
  * engraved lettering, read from behind.
    python3 cad/s2_back.py
"""
import os
import cadquery as cq
from export_util import export_stl, text_solid
from s2_lower import box, cyl
from s2_params import W, H
import s2_frame as F
import s2_upper as U
import s2_stand as S
import s2_key as K
import s2_graphics as G
import s2_dial6 as D6

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
T = F.BACK_Z                           # 1.8
CLEAR_D, CSINK_D = 2.4, 4.2            # the through hole and the 90 degree countersink (M2 flat head about 3.8 to 4.0: to be measured)
EDGE_R = 1.7                           # the outer edge's round (on the bed side when printed: it steps out 0.3 mm a layer at most)
HOLES = tuple(F.BOSSES) + tuple(U.BOSSES_UP)
# the top hooks (into U's slots in the top wall)
HOOK_Y0, HOOK_LIP = H - 3.1, (2.4, 3.2)          # the hook's inner face is 0.1 clear of the wall (86.4); its lip reaches 0.7 into the slot
# the debug hatch
HATCH = (4.5, 64.0, 17.5, 83.0)        # x0, y0, x1, y1 of the opening (over the Super Mini: x 2 to 20, y 61.9 to 85.4)
HATCH_R = 1.5
LATCH_GROOVE = (13.0, 15.5, 0.4, 1.6, 0.6)       # in the opening's bottom wall: x0, x1, z0, z1, depth
# the stop angle: the hinge pocket is swept to this angle; with the 0.3 mm gap the flap stops a little later (checked in check_s2_back.py)
SWEEP_END = 28.6
LETTERING = (("talk.01", 3.4), ("USB-C MIC", 2.0))
MIC_RING = (11.0, 8.0, 9.8)              # outer, inner diameter, top (z). The board's front lies on the flange (z 13); a 1.6 mm pcb puts its back at 11.4,
                                         # so 2 mm foam on the ring is pressed about 0.4 mm (a thinner pcb: add a layer of 1 mm foam). Not measured.
BOARD_PAD = (7.0, 66.0, 15.0, 76.0)       # under the board's middle (x0, y0, x1, y1): a 2 mm foam on it is pressed 0.4 mm
SLIDE_ON = 1.0                         # assembly: the plate is laid on 1 mm low, then pushed up so the top hooks enter their slots


def outline():
    s = cq.Workplane("XY").polyline([(0, 0), (W, 0), (W, H - 15.0), (W - 15.0, H), (0, H)]).close().extrude(T)
    for (x, y, r) in ((0, 0, 5.0), (W, 0, 5.0), (0, H, 5.0), (W, H - 15.0, 3.0), (W - 15.0, H, 3.0)):
        s = s.edges("|Z").edges(cq.selectors.BoxSelector((x - .5, y - .5, -1), (x + .5, y + .5, T + 1))).fillet(r)
    return s


def rrect(x0, y0, x1, y1, r, z0, z1):
    return cq.Workplane("XY").workplane(offset=z0).center((x0 + x1) / 2, (y0 + y1) / 2).rect(x1 - x0, y1 - y0).extrude(z1 - z0).edges("|Z").fillet(r)


def switch_bracket(y, gap, foam=True):
    """v6: a channel for a key switch on its mini board: a back wall (the foam lies against it), two side walls, and on each side wall a
    small lip in front of the mini board's edge (it stops the foam pushing the board, and the switch, onto the key). The mini board slides
    in from above, between the side walls and behind the lips."""
    face = K.bracket_face_x(gap, foam)
    mw, mh, mt = K.MINI_BOARD
    z1 = T + mh + 0.2
    xb = face - (K.FOAM if foam else 0.0) - mt             # the mini board's front face
    b = box(face, y - mw / 2 - 1.2, T - 0.01, face + K.BRACKET_T, y + mw / 2 + 1.2, z1)
    for sgn in (-1, 1):
        ya = y + sgn * (mw / 2 + 0.15)
        b = b.union(box(xb - 1.0, min(ya, ya + sgn * 1.0), T - 0.01, face + 0.01, max(ya, ya + sgn * 1.0), z1))      # side wall
        b = b.union(box(xb - 1.0, min(ya, ya - sgn * 0.6), T - 0.01, xb - 0.1, max(ya, ya - sgn * 0.6), z1))        # the lip in front of the board
    return b


def lettering():
    """The two lines, engraved 0.3 mm, mirrored so they read correctly from behind; placed in the upper right of the back."""
    out = None
    y = 72.0
    for (txt, size) in LETTERING:
        t = text_solid(txt, size, 0, 0, -0.1, 0.4, mirror=True)
        bb = t.val().BoundingBox()
        t = t.translate((W - 6.0 - bb.xmax, y, 0))      # seen from behind, the right edge of the text is at x = W - 6 ... flush left as seen
        out = t if out is None else out.union(t)
        y -= size + 1.8
    return out


def back(sweep_end=SWEEP_END):
    s = outline()
    s = s.faces("<Z").edges().fillet(EDGE_R)
    depth = (CSINK_D - CLEAR_D) / 2
    for (x, y) in HOLES:
        s = s.cut(cyl(x, y, CLEAR_D / 2, -0.1, T + 0.1))
        cone = cq.Solid.makeCone(CSINK_D / 2, CLEAR_D / 2, depth, cq.Vector(x, y, 0.0), cq.Vector(0, 0, 1))
        s = s.cut(cq.Workplane("XY").add(cone))
        s = s.cut(cyl(x, y, CSINK_D / 2, -0.1, 0.0))
    # the top hooks
    for hx in U.TOP_HOOKS_X:
        s = s.union(box(hx, HOOK_Y0, T - 0.01, hx + U.HOOK_W, H - 1.7, HOOK_LIP[1]))
        s = s.union(box(hx, H - 1.75, HOOK_LIP[0], hx + U.HOOK_W, H - 0.9, HOOK_LIP[1]))
    # the key: the pin's boss, the stop post, the two switch brackets
    # v6: no boss (the key now reaches down to 0.25 mm above the plate); the pin sits in a blind slot in the plate itself
    # the pin's hole is a short slot (1.2 mm up): the plate goes on 1 mm low and slides up into its top hooks, past the pin already in place
    s = s.cut(cq.Workplane("XY").workplane(offset=0.6).center(K.PIN[0], K.PIN[1] + SLIDE_ON / 2 + 0.1).slot2D(K.PIN_HOLE_FIXED + SLIDE_ON + 0.2, K.PIN_HOLE_FIXED, 90).extrude(K.KZ0))
    stop_y = (K.STOP_Y[0] + K.STOP_Y[1]) / 2
    stop_x = K.X_IN + K.STOP_TRAVEL * (stop_y - K.PIN[1]) / (K.tip_y() - K.PIN[1])
    s = s.union(box(stop_x, K.STOP_Y[0], T - 0.01, stop_x + 1.2, K.STOP_Y[1], 4.0))     # low: it passes under the upper switch while the plate slides on
    s = s.union(switch_bracket(K.S1_Y, K.S1_GAP, foam=True)).union(switch_bracket(K.S2_Y, K.S2_GAP, foam=False))
    # the flap stand: the pad, the pocket (the closed flap's outline plus the hinge pocket swept to the stop), the pin's hole, the scoop
    s = s.union(box(S.PAD[0], S.PAD[1], T - 0.01, S.PAD[2], S.PAD[3], S.PAD_Z1))
    s = s.union(box(S.PAD[0], S.PAD_TAIL[0], T - 0.01, S.PAD[2], S.PAD_TAIL[1], S.PAD_TAIL[2]))
    wire = S.flap_raw().faces("<Z").val().outerWire()
    pocket = cq.Workplane("XY").add(wire).toPending().offset2D(S.GAP).extrude(S.POCKET_DEPTH + 0.1).translate((0, 0, -0.1))
    s = s.cut(pocket).cut(S.swept_cut(sweep_end))
    s = s.cut(S.teardrop_x(S.Y_P, S.Z_P, S.HOLE_PLATE, S.PAD[0] - 0.1, S.X1 + S.GAP + 0.6))      # v6: a teardrop hole (prints round in a standing wall)
    s = s.cut(cq.Workplane("XY").workplane(offset=-0.1).center((S.X0 + S.X1) / 2, 0.0).slot2D(12.0, 2 * (S.Y_FOOT + S.GAP), 0).extrude(S.POCKET_DEPTH + 0.1))
    # spacers under the wheel's two switches: with the owner's 2.4 mm switches the 2 mm foam would not reach the plate (2026-11-30)
    # v6: three posts under the switch board; a 2 mm foam pad on each presses the board forward (0.4 mm preload)
    for (a, r) in D6.FOAM_POSTS:
        px, py = D6.polar(r, a)
        s = s.union(cyl(px, py, D6.FOAM_SQ / 2, T - 0.01, D6.BOARD_Z[0] - D6.FOAM_T + D6.FOAM_PRELOAD))
    # the microphone's hold-down: a ring standing on the pad, under the round board in its seat; a 2 mm foam ring (or two squares) on top
    # presses the board against the hub's flange. The wires leave through the ring's middle and a notch toward the top.
    mx, my = F.HUB_C
    s = s.union(cyl(mx, my, MIC_RING[0] / 2, S.PAD_Z1 - 0.01, MIC_RING[2]).cut(cyl(mx, my, MIC_RING[1] / 2, S.PAD_Z1 - 1, MIC_RING[2] + 1)))
    s = s.cut(box(mx - 2.0, my, S.PAD_Z1 + 0.5, mx + 2.0, my + MIC_RING[0], MIC_RING[2] + 1))
    # v5: no debug hatch (BOOT and RESET are reached from the front). Two posts press the wheel's switch carrier (and through it the dial
    # plate) onto the tube's seat; a pad under the board carries a 2 mm foam that presses the board forward onto its ribs
    s = s.union(box(BOARD_PAD[0], BOARD_PAD[1], T - 0.01, BOARD_PAD[2], BOARD_PAD[3], U.BD_Z_PCB[0] - 2.0 + 0.4))
    # the lettering
    s = s.cut(G.back_ink(extra=0.1))     # v4: the graphics layer (s2_graphics.py)
    return s


def to_print(s):
    return s        # printed as modelled: the outer face (z = 0) on the bed


def build():
    os.makedirs(OUT, exist_ok=True)
    b = back()
    export_stl(to_print(b), os.path.join(OUT, "s2_back_PRINT_outer_face_down.stl"), 0.02, 0.1)
    return b


if __name__ == "__main__":
    b = build()
    bb = b.val().BoundingBox()
    print("S2 back plate built into", OUT, [round(v, 1) for v in (bb.xlen, bb.ylen, bb.zlen)], "screws", len(HOLES))
