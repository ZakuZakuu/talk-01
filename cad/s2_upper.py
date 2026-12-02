# SPDX-License-Identifier: CERN-OHL-P-2.0
"""The S2 UPPER ZONE (y 52 to 88), v5 (2026-11-30): a CHASSIS and a removable FRONT PLATE, as the lower zone (frame and cap).

The owner chose "two plates": the control-zone face comes off as the cap does, so the board's BOOT, RESET and RGB LED (the board is now
turned component side to the FRONT) can be reached from the front; the cap still gives the microphone. Each plate is printed in its own
colour, so the two-tone front needs no multi-colour printer. The debug hatch on the back is gone; the pin map is on the plate's back face.

  * CHASSIS: walls up to the plate's seat (z 14.6) and a 1.6 mm FLOOR (z 13 to 14.6) with the wheel's bore, three keyholes with in-plane
    catches, holes over BOOT and RESET, and the lamp's hole. Printed FLOOR DOWN, like the frame: everything hangs from the floor and grows
    toward the back (the wheel's tube with its 45 degree seat, the board's guides, the screw bosses, the end wall). No supports.
  * FRONT PLATE: 2.4 mm, the face with the marks, the wheel's bore and the lamp's hole; three mushroom pegs on its back. Put it on 6 mm HIGH
    (the wheel pulled off first), push it DOWN 6 mm: it locks, the catches click. To take it off: pull the wheel, push the plate UP, lift.
    Printed FACE DOWN.
  * THE BOARD (ESP32-S3 Super Mini, measured by the owner) drops in without tools: its USB-C goes into the top wall's opening (tilt it in,
    plug end first), a stop wall takes the plug's push at its other end, ribs from the floor touch the USB-C's shell and the pcb's end, and a
    foam pad on the back plate presses it forward. No screws (the board has no holes).
Assembled coordinates: z = 0 the back, the face at z = 17; the print files are turned.
    python3 cad/s2_upper.py
"""
import math
import os
import cadquery as cq
from export_util import export_stl, text_solid, place_bbox
from s2_lower import box, cyl
from s2_params import W, H, D, WALL, CHAMFER, R_CORNER, SEAM_Y, WHEEL_R, POCKET_GAP, WHEEL_CX, Z_R, Z_I
import s2_frame as F
import s2_cap as C
import s2_key as K
import s2_graphics as G
import s2_dial6 as D6

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
Z_BACK, Z_FRONT = F.BACK_Z, D
Z_FW = Z_I                              # the floor's back face, 13.0 (was the front wall's inner face, 15.2, before v5)
Y0, Y1 = SEAM_Y, H                      # 52 and 88
END_T = 4.0                             # the lower end wall, thick enough to hold the alignment slots
PTS = [(0.0, Y0), (W, Y0), (W, H - CHAMFER), (W - CHAMFER, H), (0.0, H)]
WHEEL_CY = H - 13.0                     # 75
BORE_R = WHEEL_R + POCKET_GAP           # 11.1: the wheel's hole (0.6 mm gap)
SEAT_Z0, SEAT_Z1, SEAT_R0, SEAT_R1 = 10.6, 11.2, 11.7, BORE_R     # the dial module's 45 degree seat (a cone), wheel side up
TUBE_R = 12.7
# the board: ESP32-S3 Super Mini, measured by the owner (2026-11-30): 23.2 x 18.2, pcb 0.9, 4.1 with the USB-C (3.0 high, 8.8 wide, 1.5 beyond the edge)
BD_X0, BD_X1, BD_Y1 = 1.8, 20.0, 85.4   # 0.2 mm from the left wall and from the wheel's tube; top edge 1 mm under the top wall
BD_LEN = 23.2
BD_Y0 = BD_Y1 - BD_LEN                  # 62.2
BD_PCB_T, BD_COMP_H = 0.9, 3.0
BD_Z_PCB = (6.0, 6.9)                   # v5: the COMPONENT side faces the front; the pcb's back face at z 6.0
USB_X = (BD_X0 + BD_X1) / 2
USB_ZC = BD_Z_PCB[1] + 1.5              # 8.4: the plug's axis
BOOT_XY = (BD_X0 + 3.9, BD_Y1 - 8.3)    # measured: 8.3 from the USB edge, 3.9 from the side (BOOT on the left, RESET on the right, seen from the front)
RESET_XY = (BD_X1 - 3.9, BD_Y1 - 8.3)
BUTTON_HOLE_D = 3.6
LED_XY = (BD_X1 - 2.8, BD_Y0 + 5.2)     # the RGB LED (GPIO 48): 5.2 from the end away from the USB-C, 2.8 from the right
BOSSES_UP = ((16.0, 59.0), (W - 16.0, 59.0))                     # back-plate screws (M2 self-tapping into the pilots)
EAR_BOSSES = ((WHEEL_CX - 8.0, 60.5), (WHEEL_CX + 8.0, 60.5))     # v5: no bosses; these only give the directions of the dial plate's two tabs
TABS_X = F.TABS_X
TOP_HOOKS_X = (7.5, 25.5)
HOOK_W, HOOK_SLOT_Z = 5.0, (2.2, 3.4)
LAMP_TUBE = (3.6, BD_Z_PCB[1] + 1.3)    # the light pipe's guide tube: outer diameter, its back end (0.4 above the LED's top)
PORT_STEP = (0.6, 0.6)
# the front plate and its keyholes: locked positions (the entries are 6 mm ABOVE them)
PLATE_PEGS = ((8.0, 56.0), (11.0, 76.0), (43.4, 57.0))
PLATE_ENTRY_D = 5.6
PLATE_GAP = 0.15                        # at the seam (the cap's top edge is 0.15 below the seam too)
PLATE_INSET = 0.1
PIN_MAP = ("MIC 4 5 6", "KEY 7 8", "DIAL 9 10", "LED 48", "FREE 1 2 3")


def prism(z0, z1, pts=None):
    s = cq.Workplane("XY").workplane(offset=z0).polyline(pts or PTS).close().extrude(z1 - z0)
    s = s.edges("|Z").edges(cq.selectors.BoxSelector((-1, H - 1, z0 - 1), (1, H + 1, z1 + 1))).fillet(R_CORNER)
    for (x, y) in ((W, H - CHAMFER), (W - CHAMFER, H)):
        s = s.edges("|Z").edges(cq.selectors.BoxSelector((x - .5, y - .5, z0 - 1), (x + .5, y + .5, z1 + 1))).fillet(3.0)
    return s


FRONT_FILLET = 1.5


def inset_prism(z0, z1, inset):
    outer = prism(z0, z1)
    w = outer.faces("<Z").val().outerWire()
    return cq.Workplane("XY").workplane(offset=z0).add(w).toPending().offset2D(-inset).extrude(z1 - z0)


def poly_xz(pts, y0, y1):
    """A prism along y from a polygon in (x, z)."""
    return cq.Workplane("XZ").workplane(offset=-y1).polyline(pts).close().extrude(y1 - y0)


def keyhole(px, py, entry_d=PLATE_ENTRY_D, up=True):
    """A keyhole through the floor: the slot from the locked position (px, py) to the entry 6 mm above (up) or below."""
    ye = py + (C.SLIDE if up else -C.SLIDE)
    k = cyl(px, ye, entry_d / 2, Z_I - 0.1, Z_R + 0.1)
    k = k.union(box(px - C.SLOT_W / 2, min(py, ye), Z_I - 0.1, px + C.SLOT_W / 2, max(py, ye), Z_R + 0.1))
    return k.union(cyl(px, py, C.SLOT_W / 2, Z_I - 0.1, Z_R + 0.1))


def plate_catch(s, px, py, side):
    """The cap's in-plane catch, mirrored for a plate that locks by sliding DOWN (its entry is above). side: +1 the arm on +x, -1 on -x."""
    tmp = box(px - 8, py - 10, Z_I, px + 8, py + 10, Z_R).cut(keyhole(px, py, up=False))   # the cap's keyhole and catch on a block, then mirrored in y
    caught = F.catch(tmp, px, py, side=side)
    removed = tmp.cut(caught)
    nub = caught.cut(tmp)
    mir = lambda x: x.mirror("XZ", (0, py, 0))
    return s.cut(mir(removed)).union(mir(nub))


PRESS_PEGS = ((6.5, 57.0, 1), (10.0, 82.0, 1), (43.5, 58.0, -1))     # v6: x, y, the side of the springy arm
PRESS_NECK_D, PRESS_HEAD_D, PRESS_HOLE_D = 2.4, 3.0, 2.6


def press_hole(s, px, py, side):
    """A hole for a press-on peg: round on one side, the other side a springy arm (in the floor's plane, as the cap's catches) that the
    peg's head pushes aside by 0.4 mm and that snaps back behind it."""
    r = PRESS_HOLE_D / 2
    xa = px + side * r                                   # the arm's inner face
    s = s.cut(cyl(px, py, r, Z_I - 0.1, Z_R + 0.1)).cut(box(min(px, xa), py - r, Z_I - 0.1, max(px, xa), py + r, Z_R + 0.1))
    L0, L1 = py - 3.0, py + 3.0                          # the arm: free at the bottom, fixed at the top
    for (a, b, c, d) in ((xa - side * 0.3, L0, xa, L1),                       # the slit along its inner face
                         (xa + side * 1.2, L0 - 0.8, xa + side * 2.0, L1),     # the outer cut
                         (xa - side * 0.3, L0 - 0.8, xa + side * 2.0, L0)):    # under its free end
        s = s.cut(box(min(a, c), min(b, d), Z_I - 0.1, max(a, c), max(b, d), Z_R + 0.1))
    return s


def press_peg(px, py):
    neck = cyl(px, py, PRESS_NECK_D / 2, Z_I - 0.01, Z_R + 0.05)
    hold = cq.Solid.makeCone(PRESS_HEAD_D / 2, PRESS_NECK_D / 2, 0.3, cq.Vector(px, py, Z_I - 0.3), cq.Vector(0, 0, 1))      # 45 deg: it can be pulled off
    lead = cq.Solid.makeCone(0.9, PRESS_HEAD_D / 2, 0.8, cq.Vector(px, py, Z_I - 1.1), cq.Vector(0, 0, 1))
    return neck.union(cq.Workplane("XY").add(hold)).union(cq.Workplane("XY").add(lead))


def chassis(with_pilots=True):
    shell = prism(Z_BACK, Z_R)
    cavity = inset_prism(Z_BACK - 0.1, Z_FW, WALL).intersect(box(-1, Y0 + END_T, Z_BACK - 1, W + 1, H + 1, Z_FW + 1))
    cavity = cavity.union(cyl(R_CORNER, H - R_CORNER, R_CORNER - 0.8, Z_BACK - 0.1, Z_FW).intersect(box(0, H - R_CORNER, 0, R_CORNER, H, 20)))
    s = shell.cut(cavity)
    keep = prism(Z_BACK, Z_R)
    inside = inset_prism(Z_BACK - 0.1, Z_FW, WALL)
    # the wheel's tube with its seat, and the bore through the floor
    s = s.union(cyl(WHEEL_CX, WHEEL_CY, TUBE_R, SEAT_Z0, Z_FW + 0.05).intersect(keep))
    s = s.cut(cyl(WHEEL_CX, WHEEL_CY, BORE_R, SEAT_Z1, Z_R + 0.1))
    s = s.cut(cyl(WHEEL_CX, WHEEL_CY, BORE_R, 10.1, SEAT_Z1 + 0.01).intersect(box(0, 0, 0, 60, 100, 20).cut(prism(0, 20).intersect(inset_prism(-1, 21, WALL)))))   # v7: the wheel's back (ridges down to z 10.25) passes the chamfer wall
    cone = cq.Solid.makeCone(SEAT_R0, SEAT_R1, SEAT_Z1 - SEAT_Z0, cq.Vector(WHEEL_CX, WHEEL_CY, SEAT_Z0), cq.Vector(0, 0, 1))
    s = s.cut(cq.Workplane("XY").add(cone).intersect(inside))
    for (bx, by) in EAR_BOSSES:          # notches in the tube's end for the dial plate's two tabs (they stop it turning)
        ang = math.degrees(math.atan2(by - WHEEL_CY, bx - WHEEL_CX))
        notch = box(0.0, -2.3, SEAT_Z0 - 0.1, TUBE_R + 1.0, 2.3, SEAT_Z1 + 0.25).rotate((0, 0, 0), (0, 0, 1), ang).translate((WHEEL_CX, WHEEL_CY, 0))
        s = s.cut(notch.intersect(inside).intersect(cyl(WHEEL_CX, WHEEL_CY, TUBE_R + 1.0, 0, 20).cut(cyl(WHEEL_CX, WHEEL_CY, SEAT_R1 - 0.05, -1, 20))))
    # the board's guides: a stop wall at its far end (it takes the plug's push; under the left keyhole's path it is a short bridge),
    # two ribs on the right (the wheel's tube is 0.2 mm away), ribs from the floor onto the USB-C's shell and onto the pcb's end
    z_pcb0, z_pcb1 = BD_Z_PCB
    top_comp = z_pcb1 + BD_COMP_H
    s = s.union(box(WALL - 0.05, BD_Y0 - 1.2, z_pcb0 - 1.0, BD_X1 + 0.2, BD_Y0 - 0.2, Z_FW + 0.05).cut(box(5.0, BD_Y0 - 2, 10.5, 11.0, BD_Y0, 20)))
    for (ya, yb) in ((BD_Y0 + 0.8, BD_Y0 + 3.8), (BD_Y1 - 3.8, BD_Y1 - 0.8)):
        s = s.union(box(BD_X1 + 0.2, ya, z_pcb0 + 0.2, BD_X1 + 1.4, yb, Z_FW + 0.05))
    for (xa, xb) in ((USB_X - 4.3, USB_X - 3.0), (USB_X + 3.2, USB_X + 4.4)):
        s = s.union(box(xa, BD_Y1 - 6.5, top_comp + 0.1, xb, BD_Y1 - 0.6, Z_FW + 0.05))
    for (xa, xb) in ((3.5, 4.9), (13.5, 16.5)):
        s = s.union(box(xa, BD_Y0 + 0.1, z_pcb1 + 0.05, xb, BD_Y0 + 0.8, Z_FW + 0.05))
    # the lamp's guide tube, from the floor down to just above the LED; its hole through the floor
    s = s.union(cyl(LED_XY[0], LED_XY[1], LAMP_TUBE[0] / 2, LAMP_TUBE[1], Z_FW + 0.05))
    s = s.cut(cyl(LED_XY[0], LED_XY[1], G.LAMP_HOLE / 2, LAMP_TUBE[1] - 0.1, Z_R + 0.1))
    # holes over BOOT and RESET (press them with a pen tip once the plate is off)
    for (bx, by) in (BOOT_XY, RESET_XY):
        s = s.cut(cyl(bx, by, BUTTON_HOLE_D / 2, Z_I - 0.1, Z_R + 0.1))
    # the front plate's keyholes and catches (the catch arm away from the middle; the right one inward, the wall is too near)
    # v6: the front plate is PRESSED straight on (no slide, so the wheel can stay): three holes, each with a springy arm on one side
    for (px, py, side) in PRESS_PEGS:
        s = press_hole(s, px, py, side)
    # v7: no detent arm in the floor (a ball and spring on the switch board give the detents; a screw holds the wheel)
    # the USB-C opening in the top wall (a pentagon: no flat ceiling wider than 6 mm) and a fine step round it on the outside
    zt, zb, hw, ch = USB_ZC - 3.4, USB_ZC + 3.4, 6.5, 3.4
    pts = [(USB_X - hw, zb), (USB_X + hw, zb), (USB_X + hw, zt + ch), (USB_X + hw - ch, zt), (USB_X - hw + ch, zt), (USB_X - hw, zt + ch)]
    s = s.cut(poly_xz(pts, H - WALL - 0.1, H + 0.1))
    step = cq.Workplane("XZ").workplane(offset=-(H + 0.1)).polyline(pts).close().offset2D(PORT_STEP[0], "intersection").extrude(PORT_STEP[1] + 0.1)
    s = s.cut(step)
    # the key's window (upper part) and the end wall's notch for the key and its upper switch
    s = s.cut(K.window_cut(Y0 - 0.1, H))
    s = s.cut(box(F.END_NOTCH[0], Y0 - 0.1, Z_BACK - 0.1, F.END_NOTCH[1], Y0 + END_T + 0.1, F.END_NOTCH[2]))
    # the back plate's top hooks
    for hx in TOP_HOOKS_X:
        s = s.cut(box(hx - 0.3, H - WALL - 0.1, HOOK_SLOT_Z[0], hx + HOOK_W + 0.3, H - WALL + 1.0, HOOK_SLOT_Z[1]))
    # the wire slot (v6: no alignment slots, the frame and the chassis are one part)
    s = s.cut(poly_xz([(18.0, 11.0), (30.0, 11.0), (24.0, 5.0)], Y0 - 0.1, Y0 + END_T + 0.1))
    # the back plate's screw bosses, hanging from the floor
    for (bx, by) in BOSSES_UP:
        s = s.union(cyl(bx, by, F.BOSS_OD / 2, Z_BACK, Z_FW + 0.05))
        if with_pilots:
            s = s.cut(cyl(bx, by, F.PILOT_D / 2, Z_BACK - 0.1, Z_BACK + F.PILOT_DEPTH))
    return s


def upper(with_pilots=True):
    """v5: the chassis (kept under this name for the other scripts)."""
    return chassis(with_pilots)


def front_plate():
    """The removable face of the control zone, in its locked position."""
    pts = [(0.0, Y0 + PLATE_GAP), (W, Y0 + PLATE_GAP), (W, H - CHAMFER), (W - CHAMFER, H), (0.0, H)]
    s = prism(Z_R, Z_FRONT, pts)
    w = s.faces("<Z").val().outerWire()
    s = cq.Workplane("XY").workplane(offset=Z_R).add(w).toPending().offset2D(-PLATE_INSET).extrude(Z_FRONT - Z_R)
    s = s.faces(">Z").edges(cq.selectors.BoxSelector((-1, Y0 + 1.0, Z_FRONT - 0.01), (W + 1, H + 1, Z_FRONT + 0.01))).fillet(FRONT_FILLET)
    s = s.cut(cyl(WHEEL_CX, WHEEL_CY, BORE_R, Z_R - 0.1, Z_FRONT + 0.1))
    s = s.cut(G.collar_cut())
    s = s.cut(cyl(LED_XY[0], LED_XY[1], G.LAMP_HOLE / 2, Z_R - 0.1, Z_FRONT + 0.1))
    s = s.cut(G.face_ink(extra=0.1))
    for (px, py, side) in PRESS_PEGS:
        s = s.union(press_peg(px, py))
    # the pin map on the back face (read from behind once the plate is off), 0.3 mm deep, mirrored
    y = 84.0
    for line in PIN_MAP:
        t = text_solid(line, 2.0, 0, 0, Z_R - 0.1, 0.4, mirror=True)
        t = place_bbox(t, 19.0, y, ("right", "top"))
        s = s.cut(t)
        y -= 3.0
    return s


def to_print_plate(p):
    f = p.rotate((0, 0, 0), (1, 0, 0), 180)
    bb = f.val().BoundingBox()
    return f.translate((0, -bb.ymin, -bb.zmin))


def build():
    os.makedirs(OUT, exist_ok=True)
    c = chassis()
    export_stl(F.to_print(c), os.path.join(OUT, "s2_upper_chassis_PRINT_floor_down.stl"), 0.02, 0.1)        # turned over: the floor (z 14.6) on the bed
    export_stl(to_print_plate(front_plate()), os.path.join(OUT, "s2_upper_plate_PRINT_face_down.stl"), 0.02, 0.1)
    return c


if __name__ == "__main__":
    c = build()
    bb = c.val().BoundingBox()
    print("S2 upper chassis and front plate built into", OUT, [round(v, 1) for v in (bb.xlen, bb.ylen, bb.zlen)])
