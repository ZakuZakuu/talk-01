# SPDX-License-Identifier: CERN-OHL-P-2.0
"""Checks of the v5 body (two front plates, the board component side to the front): every part and the stand-ins for the bought parts,
two by two (interference volume in mm3), the front plate's and the back plate's slides, the print overhangs of the new parts.
    python3 cad/check_s2_v5.py"""
import itertools
import os
import numpy as np
import trimesh
from s2_lower import box, cyl
import s2_frame as F, s2_upper as U, s2_back as B, s2_cap as C, s2_dial as D, s2_stand as S, s2_key as K
import s2_graphics as G

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")


def v(x):
    try:
        return round(sum(s.Volume() for s in x.solids().vals()), 3)
    except Exception:
        return -1


z0, z1 = U.BD_Z_PCB
board = box(U.BD_X0, U.BD_Y0, z0, U.BD_X1, U.BD_Y1, z1)
board = board.union(box(U.USB_X - 4.4, U.BD_Y1 - 7.4, z1, U.USB_X + 4.4, U.BD_Y1 + 1.5, z1 + 3.0))          # the USB-C
board = board.union(box(U.BD_X0 + 0.9, U.BD_Y0 + 0.9, z1, U.BD_X1 - 0.9, U.BD_Y1 - 7.6, z1 + 1.1))          # an envelope of the other parts, 1.1 high
mic = cyl(F.HUB_C[0], F.HUB_C[1], 6.6, 11.4, 13.0)
pipe = cyl(G.LAMP[0], G.LAMP[1], 0.875, U.LAMP_TUBE[1], 16.98)
ksw = None
for (y, g) in ((K.S1_Y, K.S1_GAP), (K.S2_Y, K.S2_GAP)):
    a, f = K.switch(y, g)
    ksw = a.union(f) if ksw is None else ksw.union(a).union(f)
P = {"frame": F.frame(False), "chassis": U.chassis(), "plate": U.front_plate(), "back": B.back(), "cap": C.cap(0.0, groove=False),
     "key": K.key(), "stand": S.flap(), "wheel": D.wheel(), "dialplate": D.plate(), "cam": D.cam(), "carrier": D.carrier(),
     "board": board, "mic": mic, "pipe": pipe, "keysw": ksw, "dialsw": D.dummy_switches()}
expected = {("key", "keysw"): "S1's 0.05 mm preload"}
print("== every pair (mm3; expected 0 unless noted)")
for a, b in itertools.combinations(P, 2):
    x = v(P[a].intersect(P[b]))
    if x != 0:
        print(f"  {a} x {b}: {x}", "(" + expected[(a, b)] + ")" if (a, b) in expected else "  <-- CHECK")
print("== the front plate sliding down onto its seat (y offset; only the 3 catch nubs should touch the pegs' necks)")
for dy in (6.0, 4.0, 2.0, 1.0, 0.0):
    print(f"  +{dy}: plate x chassis {v(P['plate'].translate((0, dy, 0)).intersect(P['chassis']))}")
print("== the back plate laid on 1 mm low and pushed up")
for dy in (-1.0, -0.5, 0.0):
    bb = P["back"].translate((0, dy, 0))
    print(f"  {dy}:", {n: v(bb.intersect(P[n])) for n in ("frame", "chassis", "key", "board", "mic", "carrier", "dialsw")})
print("== overhangs in the print orientation (faces pointing down more than 45 deg, above 0.8 mm)")
for fn in ("s2_upper_chassis_PRINT_floor_down.stl", "s2_upper_plate_PRINT_face_down.stl", "s2_back_PRINT_outer_face_down.stl", "s2_dial_plate_PRINT_front_down.stl"):
    m = trimesh.load(os.path.join(OUT, fn))
    n, c, a = m.face_normals, m.triangles_center, m.area_faces
    flat = (n[:, 2] < -0.98) & (c[:, 2] > 0.15)
    steep = (n[:, 2] < -0.72) & (n[:, 2] >= -0.98) & (c[:, 2] > 0.8)
    print(f"  {fn}: closed={m.is_watertight}, pieces={len(m.split(only_watertight=False))}; steep {a[steep].sum():.1f} mm2; flat ceilings {a[flat].sum():.1f} mm2")
    for z in sorted(set(np.round(c[flat][:, 2], 1))):
        sel = flat & (np.round(c[:, 2], 1) == z)
        if a[sel].sum() > 0.5:
            xy = c[sel][:, :2]
            print(f"     at {z:4.1f}: {a[sel].sum():6.1f} mm2, x {xy[:, 0].min():5.1f} to {xy[:, 0].max():5.1f}, y {xy[:, 1].min():5.1f} to {xy[:, 1].max():5.1f}")
