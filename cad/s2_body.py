# SPDX-License-Identifier: CERN-OHL-P-2.0
"""The S2 BODY, v6 (2026-12-02): the lower frame and the upper chassis as ONE part.

Why: they were split so that both could print with their face on the bed when the lower floor and the upper face were at different
heights. Since v5 both zones have a floor at the same height (z 13 to 14.6, under the two front plates), so the split no longer buys
anything, and the owner found the seam impossible to close and the key's window left thin, fragile strips at the split. One part, printed
FLOOR DOWN (the floor on the bed, everything grows toward the back), no supports. 48 x 88 x 12.8 mm.
    python3 cad/s2_body.py
"""
import os
from export_util import export_stl
from s2_lower import box
import s2_frame as F
import s2_upper as U
import s2_key as K

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")


def body():
    b = F.frame(False).union(U.chassis())
    b = b.cut(K.window_cut(-1.0, 100.0))         # the key's window in one piece, open to the back edge
    return b


def build():
    os.makedirs(OUT, exist_ok=True)
    b = body()
    export_stl(F.to_print(b), os.path.join(OUT, "s2_body_PRINT_floor_down.stl"), 0.02, 0.1)
    return b


if __name__ == "__main__":
    b = build()
    bb = b.val().BoundingBox()
    print("S2 body (one part) built:", [round(v, 1) for v in (bb.xlen, bb.ylen, bb.zlen)])
