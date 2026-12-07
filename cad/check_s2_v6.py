# SPDX-License-Identifier: CERN-OHL-P-2.0
"""Checks of the v6 body: every part and the stand-ins two by two, the wheel in its four positions, the plate pressed on, the back plate's
slide, and the print overhangs of the new parts.   python3 cad/check_s2_v6.py"""
import itertools
import os
import numpy as np
import trimesh
from s2_lower import box, cyl
import s2_body as BD, s2_upper as U, s2_back as B, s2_cap as C, s2_stand as S, s2_key as K, s2_dial6 as D6, s2_frame as F
import s2_graphics as G
import s2_switch as SW

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")


def v(x):
    try:
        return round(sum(s.Volume() for s in x.solids().vals()), 3)
    except Exception:
        return -1


z0, z1 = U.BD_Z_PCB
board = box(U.BD_X0, U.BD_Y0, z0, U.BD_X1, U.BD_Y1, z1).union(box(U.USB_X - 4.4, U.BD_Y1 - 7.4, z1, U.USB_X + 4.4, U.BD_Y1 + 1.5, z1 + 3.0))
board = board.union(box(U.BD_X0 + 0.9, U.BD_Y0 + 0.9, z1, U.BD_X1 - 0.9, U.BD_Y1 - 7.6, z1 + 1.1))
a, h = K.switch()
ksw = a.union(h)
foam = None
ball, spring = D6.ball_and_spring()
P = {"body": BD.body(), "plate": U.front_plate(), "back": B.back(), "cap": C.cap(0.0, groove=False), "key": K.key(), "stand": S.flap(),
     "wheel": D6.wheel(), "swboard": D6.board(), "dialsw": D6.switches(), "ball": ball, "spring": spring, "board": board,
     "mic": cyl(F.HUB_C[0], F.HUB_C[1], 6.5, 11.4, 13.0), "pipe": cyl(G.LAMP[0], G.LAMP[1], 0.875, U.LAMP_TUBE[1], 16.98), "keysw": ksw,
     "shim": D6.shim(0.8).translate((D6.CX, D6.CY, 10.0)), "washer": D6.washer().rotate((0, 0, 0), (1, 0, 0), 180).translate((D6.CX, D6.CY, D6.BOARD_Z[0]))}
expected = {("key", "keysw"): "the switch's 0.05 mm preload", ("wheel", "ball"): "the ball in its groove (stand-in sphere)",
            ("swboard", "dialsw"): "the legs in their holes", ("wheel", "shim"): "touching", ("swboard", "shim"): "touching", ("swboard", "washer"): "touching"}
print("== every pair (mm3)")
for a, b in itertools.combinations(P, 2):
    x = v(P[a].intersect(P[b]))
    if x != 0:
        print(f"  {a} x {b}: {x}", "(" + expected[(a, b)] + ")" if (a, b) in expected else "  <-- CHECK")
print("== the wheel's four positions: switches pressed (mm3 of ridge in button), nub in its pocket")
for k in range(4):
    wr = P["wheel"].rotate((D6.CX, D6.CY, 0), (D6.CX, D6.CY, 1), 45 * k)
    sw = {n: v(wr.intersect(SW.placed(*D6.polar(D6.SWITCH_R, a), D6.BOARD_Z[1], a + 90))) for n, a in D6.SWITCH_ANGLES.items()}
    print(f"  {['DICT', 'TALK', 'OPEN', 'LOCK'][k]}: {sw}; nub x wheel {v(wr.intersect(P['body']))}")
print("== the back plate laid on 1 mm low and pushed up")
for dy in (-1.0, 0.0):
    bb = P["back"].translate((0, dy, 0))
    print(f"  {dy}:", {n: v(bb.intersect(P[n])) for n in ("body", "key", "board", "mic", "swboard", "dialsw", "keysw")})
print("== overhangs in the print orientation (above 0.8 mm)")
for fn in ("s2_body_PRINT_floor_down.stl", "s2_upper_plate_PRINT_face_down.stl", "s2_back_PRINT_outer_face_down.stl", "s2_wheel_PRINT_front_down.stl",
           "s2_switch_board_PRINT_flat.stl", "s2_key_switch_holder_PRINT_flat.stl", "s2_wheel_washer_PRINT_flat.stl", "s2_wheel_shim_0.4mm_PRINT_flat.stl", "s2_stand_PRINT_outer_face_down.stl", "s2_key_PRINT_back_down.stl"):
    m = trimesh.load(os.path.join(OUT, fn))
    n, c, a = m.face_normals, m.triangles_center, m.area_faces
    flat = (n[:, 2] < -0.98) & (c[:, 2] > 0.15)
    steep = (n[:, 2] < -0.72) & (n[:, 2] >= -0.98) & (c[:, 2] > 0.8)
    print(f"  {fn}: closed={m.is_watertight}, pieces={len(m.split(only_watertight=False))}; steep {a[steep].sum():.1f} mm2; flat ceilings {a[flat].sum():.1f} mm2")
    for z in sorted(set(np.round(c[flat][:, 2], 1))):
        sel = flat & (np.round(c[:, 2], 1) == z)
        if a[sel].sum() > 3:
            xy = c[sel][:, :2]
            print(f"     at {z:4.1f}: {a[sel].sum():6.1f} mm2, x {xy[:, 0].min():5.1f} to {xy[:, 0].max():5.1f}, y {xy[:, 1].min():5.1f} to {xy[:, 1].max():5.1f}")
