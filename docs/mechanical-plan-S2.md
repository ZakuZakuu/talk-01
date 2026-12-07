# Mechanical plan for the S2 body (48 × 88 × 17 mm)

Status: **a plan with numbers from typical part sizes; nothing here is measured.** S2 and the middle (5 mm) key block were chosen by the owner on 2026-11-26. Files: [`../cad/`](../cad/README.md).

## 1 · What the owner said after round 2
- **S2 (48 × 88 × 17 mm)** is the body ("super small, no problem"): keep it **compact and slim**, assembly must work, but **not squeezed to the extreme**. The current shape was "too fat"; slim and long is easier to grip.
- **The middle key block (5 mm) was the most comfortable.**
- **Hands:** the right hand felt more comfortable, but **both hands work** (§6); no mirrored version.
- **The wheel's gap to its pocket was too large**: make the wheel sit close, looking whole. Done: the gap is now 0.6 mm (it was 1.8).
- **Snap lid:** the arms did **not go fully in** and there was **no click**. Design it **directly on the real body**, not a miniature (§4). Then, looking at that piece: the two arms on the front are **too conspicuous**; the front must be **one complete plane, edge to edge, no frame** (§4, now a keyhole slide).

## 2 · The parts (proposal)

| Part | What | Printed how |
|---|---|---|
| Front shell | the face: control zone, wheel pocket, the lid recess with its walls, the hook lip, grooves, finger slot, round hole | front face up, as exported |
| Back shell | a tray with posts for the boards, the hatch and the stand pivot | open side up |
| Lid | the whole lower face (the ridged pattern) | ridges up |
| Key | the slanted key on the left edge, hinged on a steel pin | as exported |
| Dial wheel | Ø19, with a short axle and the cam behind the pocket floor | flat |
| Switch board | a small board with two switches for the wheel and two for the key | bought parts |
| Mic bracket | holds the microphone module behind the round hole, changed from the front with the lid off | flat |

The two shells join with **four M2 screws into heat-set inserts** at the back (the parts list has them); the lid needs none.

## 3 · The stack in the control zone (depth 17, from the front face, mm)

| Layer | Thickness | z (from the back) |
|---|---|---|
| front wall | 1.8 | 15.2 to 17.0 |
| the wheel (it sits 0.6 below the face) | 5.4 | 11.0 to 16.4 |
| pocket floor (0.4 clearance behind the wheel, floor 1.0) | 1.0 | 9.6 to 10.6 |
| the cam, on the axle behind the floor | 1.4 | 8.2 to 9.6 |
| the two switches | 3.0 (low profile) or 4.3 | 5.2 to 8.2, or 3.9 to 8.2 |
| their board | 1.2 | 4.0 to 5.2, or 2.7 to 3.9 |
| back wall | 1.6 | 0 to 1.6 |
| **spare** | | **2.4 mm** (3.0 switches), **1.1 mm** (4.3 switches) |

**The controller board lies beside the wheel, not behind it:** the pocket's outer wall begins about x = 22 (from the left); the board (21 × 17.5, typical) takes x = 2.7 to 20.2, y 3 to 24 from the top; its USB-C therefore sits **about 11.5 mm from the left edge** of the top, so the plug is **left of centre** (the wheel balances it on the right). The key's switches sit below it (y 25 to 45), against the left wall.

**The lower zone:** lid 2.4, front wall 1.6, a 1 mm foam under the microphone module (1.8), then about **8 mm of free depth** to the back wall: the expansion space (a thin pack of 4 to 5 mm fits; not in v0.1).

## 4 · The lid (the cap): a keyhole slide, nothing on the face

**The owner's requirement (2026-11-26, after the round-3 look at the lid test piece):** the front must be **one complete plane, running out to the edge, with no frame**, and the catches must not show. Visible snap arms in the face were "too conspicuous".

**Options considered**

| Option | Verdict |
|---|---|
| Arms or hooks on the face, in a frame (the round-2 piece, [`../cad/s2_lower.py`](../cad/s2_lower.py)) | **dropped**: visible, and it needs a frame |
| Slide-in rails like a battery door | needs the walls to overlap the cap's edges, which is a **visible lip or frame**: rejected |
| Hooks on the cap's back that snap into the walls from inside (like a phone case) | invisible, but a hook standing up from the cap prints with its layers across the bend: weak; and taking it off needs prying notches |
| Press or friction fit | round 1 showed that 0.05 mm separates "tight" from "falls out": unreliable |
| Magnets | invisible and robust; the owner finds it too complex; **kept as the fallback** |
| **Keyhole slide with a hidden detent** | **proposed, now built** ([`../cad/s2_cap.py`](../cad/s2_cap.py)) |

**How the proposed cap works** (diagram: [`print-test-guide/cap-keyhole.png`](print-test-guide/cap-keyhole.png)):
- The cap lies **on top of the body's walls** and forms the front edge itself: no frame; the seam is a fine line round it. Its outline is the body's outline (0.1 mm inside), edge to edge.
- On its back are **four mushroom pegs** (neck Ø2.4, head Ø5.0). The body's floor (1.6 mm) has **four keyholes**: a round entry (Ø6.2) and a slot (2.8 wide) running 6 mm up. You put the cap on **6 mm too low** (its bottom edge overhangs the chin), pegs through the entries, then **slide it up 6 mm**: the heads are now behind the floor and the cap cannot be lifted. Its top edge stops against the control zone.
- A small **tongue is cut in the floor** (14 × 3 mm, lying flat, with a 0.6 mm bump at its tip); the cap's back has a groove there. At the end of the slide the bump drops into the groove: the **"click"** that holds it. The tongue bends **along the print layers** (the strong direction); by hand calculation 0.73 % strain, about 2.4 N (PLA typical).
- **To take it off:** thumb on the ridges (the grip), push the cap **down 6 mm** (over the click), lift it off.
- The checks in [`../cad/check_s2_cap.py`](../cad/check_s2_cap.py): the cap does not touch the shell (the bump left out) at any position of the slide; locked, with the bump in its groove, it does not touch either; in mid-slide only the 0.6 mm bump meets it (the elastic part).

**What is not known (nothing is printed yet):**
- whether the click is clear and the holding force right; the round-1 snap never clicked, and I do not know why;
- whether the tongue (it hangs over the cavity) prints: it needs **supports from the bed** under it, which I have not checked in a slicer;
- how it feels to slide off with a thumb; a small notch in the **body's** chin could expose the cap's bottom edge for a nail (later, only if needed);
- the pegs' heads use the cavity's depth from z = 10.6 to 13; nothing else may sit there in the lower zone.

## 5 · Printing notes
- Front shell **front face up** (as exported): the cavity opens toward the bed; the big round hole leaves no ceiling wider than about 9 mm, so it should print without supports. The lid face up. Untested in a slicer by me.
- Wheel: hole **2.3 mm** (round 1: 2.0 was too tight; small round holes print about 0.3 mm small). Push fits 0.20 mm per side; the lid 0.25.

## 6 · Left hand or right hand?
**Both** (owner, 2026-11-26): no mirrored version. With the **left hand**: the thumb presses the key, the index finger turns the wheel. With the **right hand**: the index and middle fingers press the key, the thumb turns the wheel. Both feel fine to the owner; a smaller body helps both. Grip, in the owner's words: the thumb just reaches the middle finger's pad; it touches the little finger only barely; it cannot reach the index finger. (The owner's hand is "about an iPhone" in size; no measuring needed.) Keep the wheel reachable by the index finger as well as by the thumb.

## 7 · Still open (needs real parts)
- the real sizes of the controller board, switches, the microphone module and the cable's plug (the top opening is sized by the plug);
- the board's thickness with its USB-C, and where the plug sits in the depth;
- the axle and cam: a 2 mm steel pin with a printed cam, or a printed axle (first design to be drawn);
- the key's hinge and spring; the back shell, hatch and stand.

## 8 · The wheel: bigger, thicker, a hero (owner's wish) and what it costs

The owner wants a **bigger and thicker wheel**, very conspicuous: easier to flick, more character, and (the owner's thought) the sensing could sit deeper, with more room. The honest trade-offs at S2 (48 × 88 × 17, USB-C on top, the controller board beside the wheel):

| Option | What it is | Cost |
|---|---|---|
| **P (CHOSEN by the owner)** | **Ø21, standing 2 mm PROUD of the face** (2 mm outside plus the same 5.4 mm inside = 7.4 mm of wheel), a bold rim | nothing inside: the depth stack is unchanged; the largest wheel that still leaves the controller board beside it (Ø21 is about the limit at width 48) |
| Q | Ø24 or bigger | the wheel's pocket would cover the board's place, so the board must move to the lower zone (behind the microphone), and the **USB-C could no longer be on the top edge** (the cable would have to come from the bottom, or via a wire to a port on top): a change to a decided point |
| R | thicker **inside** (7 to 8 mm) | the stack (wheel, floor, cam, switches, board) grows by 2 to 3 mm: there is only 2.4 mm spare at 17 mm depth; the body would have to be about 19 mm |

An absolute magnetic sensor (an AS5600 module and a magnet) in place of the two switches and the cam makes the stack a little thinner but does not change the plan view, so it does not rescue Q. **Asked of the owner:** is P (proud Ø21) acceptable? A proud wheel is also easier to reach with the index finger, since its rim stands out of the face. (An ergonomic estimate, not tested.)

## 9 · How the boards are held (they have no screw holes)

The XIAO ESP32S3 and the round microphone boards have **no mounting holes** (the XIAO has edge pads; the round boards have pads). They are held by **the shape of the shell, a little foam and one or two printed tabs**, not by screws. A plan (sizes from the push-fit test: 0.20 mm per side holds; the real board sizes are still to be measured):

| Part | How it is held |
|---|---|
| **XIAO ESP32S3** | in a printed **pocket** (the board's outline plus 0.2 mm a side) on posts; the **USB-C end sits in an opening of the top wall**, and a **stop wall at the other end** takes the push of the plug (plugging a cable pushes about 20 N, which has to go into the wall, not into the solder joints); **two small tabs overhanging 0.8 mm** hold it down. The board goes in at a slant under the tabs and then drops flat; no part has to bend. A 0.5 to 1 mm **foam pad** under it stops buzzing |
| **Round microphone board (Ø13 to 13.8)** | in a **round seat** in a small bracket behind the Ø34 hole; a **foam ring** (about 1 mm) between the board's sound side and the wall around the hole seals the sound path; two printed tabs or one clip hold it. It is changed **from the front, with the cap off**; thin soft wires carry the six signals, with a notch to relieve the strain |
| **Switch boards** (the wheel's two switches, the key's two switches) | small pieces of perfboard (or the switches soldered on short wires) on printed posts; a printed clip each |
| **The cable** | the plug's own sleeve is held in a notch in the top wall; the first design needs the real plug's size |

For the **first bench test** nothing is mounted: the boards sit on the breadboard or on their wires.

## 10 · The body, designed to print without supports (owner's request, 2026-11-27)

**The owner:** the cap slide works and fits well, a little loose; the size is right; the look is good. Print the shells **with as few supports as possible**, by adding assembly structures rather than relying on supports. Assemble with **self-tapping screws** (as the owner's robots are).

**The rule used:** every part has a print orientation in which nothing overhangs more than 45° and no bridge is wider than about 12 mm, and anything that "hangs" hangs from the face that lies on the bed. That decides the body's structure:

| Part | Printed | Why no supports |
|---|---|---|
| **Lower frame** (the floor under the cap, its walls, the screw bosses, the microphone seat) | **cap-seat face down on the bed** | the floor is a flat profile on the bed: the keyholes, the catches and the hub's spokes are free; walls, bosses and the seat grow upward |
| **Upper shell** (the control zone, the wheel's tube, the board pocket, the key's hinge) | **front face down** | the same: everything hangs from the front wall and grows toward the back |
| **Back plate** | flat | a plate |
| **Cap** | front face down (pegs up) | the pegs' heads have a 39° cone underneath |
| Keys, wheel, small parts | flat | |

**Why two shells, not one:** the lower zone's floor sits 2.4 mm behind the control zone's face (the cap lies in that depth). In one piece, printed face down, the whole floor would float above the bed. So the body is split at the seam (y = 52, under the cap's top edge), joined by two alignment tabs, the flat back plate and the screws. A visible joint line runs across the sides at that height, like a panel gap.

**What changed in the cap's catch, and why:** the tongue with a bump (which the owner printed and liked) has its bump in front of the cap seat, which would sit **below** the bed when printed face down. It is replaced by an **in-plane catch at each keyhole**: a flat arm (0.9 × 7 mm) cut from the floor beside the slot, with a 0.6 mm nub pushing into the slot just behind the resting peg; the peg's neck pushes it aside while sliding and it springs back. It is all in the floor plane (a flat profile when printed), hidden under the cap, and the holding force is set by the nub and the arm (by hand calculation about 1.2 N per peg, 4.8 N for four, against about 2.4 N for the old tongue; PLA strain about 1.1 %, a little high: PETG is better). **New.** Owner's coupon test, 2026-11-27: C and D hold firmly and well, A and B are fine but may loosen; **C is now the default** (arm 1.2 mm), and the two left-hand catches' arms are moved to the outer side of their slots, because a check found the lower-left arm's root would have been cut away by the Ø34 round opening (the coupon had no such opening). Owner feedback, 2026-11-27: with the old tongue the cap "slides down too easily" (it does not rattle once seated), and bending the tongue up a little made the hold clearly firmer: the hold is set by the **preload (interference)**. So the catch's ramp that resists sliding down is now **steeper than the one the peg climbs when pushed up** (0.4 mm against 0.7 mm run for a 0.6 mm nub: about 56° against 49°), which raises the hold without making the push-up harder, and a **catch coupon** ([`../cad/catch_test.py`](../cad/catch_test.py)) has four strengths side by side (A the first design; B the new default; C a stiffer arm 1.2 mm; D a 0.8 mm nub) for the owner to choose from by feel. Rough hand figures (friction 0.35, PLA typical; only the ordering means anything): pull-down per peg A 2.5 N, B 4.6 N, C 11 N, D 14 N; strain 1.1 / 1.1 / 1.5 / 1.7 %. Also: neck 1.8 mm on a 1.6 mm floor (0.2 mm of play instead of 0.3), the pegs moved inboard (x = 11 and 37).

**The screws** (guidance read: pilot hole about the screw's outer diameter minus 0.4 mm, small vertical holes print small, boss outer diameter at least twice the screw, several wall perimeters round the boss, not for parts taken apart often; [Bambu forum](https://forum.bambulab.com/t/how-to-design-screw-holes-for-3d-printing/217352), [Hubs](https://www.hubs.com/blog/knowledge-base/how-assemble-3d-printed-parts-threaded-fasteners), [Hackaday](https://hackaday.com/2026/05/07/how-to-avoid-failed-screw-holes-in-3d-printed-parts/); the sources disagree on numbers):
- **M2 self-tapping, countersunk (flat head) as on the owner's robots, 8 mm long** (owner, 2026-11-27: M2 or M3, round or countersunk are all fine; the robots use M2 countersunk, and a flush countersunk screw is the cleaner retro look); the back plate gets a 90° countersink Ø4.2 (the head is about 3.8 to 4.0, to be measured) printed outer face down (a 45° limit-case overhang). Previously: pan head, 8 mm long (the plate is 1.8 mm, so about 6 mm in the boss); boss Ø5, a pilot hole **modelled at 1.9 mm** (the 1.6 mm rule plus 0.3 for the printed shrink seen in round 1); (the old plan: Ø2.4 holes with a Ø4.6 counterbore). Print the boss coupon (`boss_test_*.stl`: pilot holes of 1.7, 1.8, 1.9, 2.0 mm) to choose.
- Self-tapping screws wear the plastic if the back plate comes off many times: fine for a prototype; if it will be opened often, heat-set inserts are the alternative.

**Done and checked by numbers** ([`../cad/s2_frame.py`](../cad/s2_frame.py), [`../cad/check_s2_frame.py`](../cad/check_s2_frame.py)): the lower frame is a closed mesh; the cap seated on it does not touch it; during the slide only the four nubs meet the four necks; a dummy microphone board fits its seat; the **only overhang in the print orientation is the 12 mm wire slot in the end wall**. **Still to design:** the upper shell (control zone, wheel tube and the dial module, the board pocket, the key's hinge), the back plate (hatch, stand, hold-down for the microphone board), the key, the wheel.

## 11 · The upper shell and the back plate (first version, 2026-11-27)

Files: [`../cad/s2_upper.py`](../cad/s2_upper.py), [`../cad/s2_back.py`](../cad/s2_back.py), [`../cad/check_s2_upper.py`](../cad/check_s2_upper.py), [`../cad/assemble.py`](../cad/assemble.py); picture: [`../cad/out/preview_s2_body.png`](../cad/out/preview_s2_body.png). **Built and checked by numbers only; not printed; every size of a bought part is a typical value.**

**The upper shell** (y 52 to 88, printed **front face down**): 1.8 mm front wall, 1.6 mm walls, a **4 mm end wall** at the seam (it holds the two **alignment slots** for the lower frame's tabs and the wire slot), the **wheel's tube** (outer Ø25.4, bore Ø22.2 = wheel Ø21 plus 0.6 a side), the **board pocket**, the **USB-C opening** in the top wall, **two back-plate bosses** (16, 59) and (44.1, 56.5), and **two bosses for the dial module's plate**. The wheel's rim leaves through a window in the chamfer wall, as designed.
- **How each feature avoids supports:** walls, tube, pillars and bosses all hang from the front wall. The **dial module's seat is a 45° cone** (r 11.7 to 11.1 over 0.6 mm) with matching bevel on its plate, so the plate centres itself; the two M2 x 5 screws only draw it onto the seat (their bosses end 0.3 mm short of the plate's face). The **USB opening is a pentagon** (13 mm wide, 6.8 deep, corners cut at 45°: the flat ceiling is 6 mm). The **wire slot is a triangle** with 45° flanks (the lower frame's too: the 12 mm bridge there is gone). The alignment slots are 2.8 mm wide (a 3 mm bridge).
- **Facts the owner gave (2026-11-27, with photos):** the Super Mini is **23.5 × 18 mm without the USB-C's protruding part**, as on the official page (the 22.52 listing was a different product); the thickness is estimated as pcb 1.0 to 1.2 + USB-C 3.2 to 3.3 = **about 4.5 mm** (a guess, to be measured); **USB-C at one short end on the component face, BOOT and RESET right behind it on the same face, the ceramic antenna at the other end**. **The board now lies with its components facing the BACK**: the plug's axis (1.6 mm above the pcb) falls at mid depth (z 8.5), the pcb's bare face rests against four corner pillars from the front wall, two small hooks on the left wall overhang its back face by 0.8 mm (the board enters from the back at a slant), and BOOT / RESET are reached through an **11 × 3.4 mm slot in the back plate** about 7 mm from the board's end (position estimated from a photo: to be confirmed on the real board). The onboard RGB LED then faces the back (a lamp on the face needs its own LED).
- **The microphone board's sound inlet** is the small hole next to the microphone symbol on the silkscreen face (the gold can is on the other face; the sound goes through the pcb): **the symbol face must face the FRONT**, the opening in the hub's flange is now **Ø5.5, 2.8 mm off the centre** (the hole is about 3 mm off the board's centre; its exact place to be checked on the real board).
- **The board pocket** (an ESP32-S3 Super Mini, **23.5 x 18 mm per [espboards.dev](https://espboards.dev/esp32/esp32-s3-super-mini/); another listing says 22.52, so the longer is used; the thickness and the places of the USB-C, BOOT and RESET are not published on the pages read (checked 2026-11-27)**): a stop wall at the bottom (it takes the plug's push, as planned in §9), four 1.4 mm pillars that press on the pcb's front face at its corners, the tube as the right-hand guide; the board is pressed forward by the back plate with a spacer and foam (the back plate's posts are still to design). The pcb is placed with its components facing the front, so the USB-C's centre sits at the middle of the depth (z 8.6). The top-left corner of the cavity is relieved (the board's corner is square, the cavity's inner radius is 3.4), leaving a 1 mm skin.
- **Checked:** a closed mesh, one piece; it does not touch the lower frame or the cap; the frame's tabs enter the slots; a dummy board, can and plug fit; the wheel (Ø21, z 11.6 to 19) clears the bore. **Overhangs in the print orientation: no face steeper than 45°; the only ceilings are the 2.8 mm tab slots, the 6 mm USB flat, and one short bridge: the chamfer wall's window under the wheel (the wall continues behind the bore at z 11.2), about 12 mm at the outer face and 15.6 mm at the inner face, 1.6 mm thick.** That bridge is the one place that may need attention in the slicer (a 12 to 15 mm bridge of a 1.6 mm wall usually prints; if not, a thin rib across the window is the fix).

**The back plate** (1.8 mm, the full outline): printed **flat with its outer face up**, so the countersinks narrow downward and nothing overhangs; **seven M2 countersunk holes** (90° countersink Ø4.2) at the five lower and the two upper bosses; the outer edge rounded 1.2 mm. **Not yet in it:** the hatch, the BOOT/RESET access, the stand, the microphone hold-down posts and the board's spacer.

**Changes to the lower frame:** the **left boss at y = 46 is gone** and the left side has no boss between y 28 and 78 (the key's lane, below); the wire slot is a triangle.

**The key is not designed yet.** It lives on the left edge, y 30 to 76, so it crosses the seam; the lane x < 10, y 28 to 78 is kept free of bosses. Its window, hinge pin and the two switches need both shells to be cut, so they come next, together.

**Known weak points of this version (honest list):**
1. The upper half of the back plate is held only at y about 57 to 59 (two screws) and by the shell's walls: the board and the wheel take the corners where bosses would go. If the plate's top edge gaps, a post from the plate onto the tube, or a lip, is the fix; I have not found a better boss place.
2. The dial module (plate, cam, two switches, wheel's axle) is **not drawn**; only its seat and screws exist.
3. ~~The front-edge treatment~~ **Corrected 2026-11-27 (owner noticed the upper shell's edge was sharp while the cap's is rounded):** the cap has always had the spec's 1.5 mm front fillet on three sides, and I was wrong that a fillet on the bed face is a problem: after the first layer each layer steps out only 0.3 mm or less. The upper shell now has the **1.5 mm front fillet** too (not along the seam edge, which stays flush with the cap), the **wheel 1.0 mm**, and the **back plate's outer edge 1.7 mm**. Remaining worry: the wall at the fillet is 1.2 mm thick at its thinnest.

### The dial: wheel, plate, cam, detent, switch carrier (second version, 2026-11-27)
Files: [`../cad/s2_dial.py`](../cad/s2_dial.py). **Not printed.** The switches are the owner's 6 x 6 x 4.3 mm tact switches; their housing (3.5) and button (0.8) heights are the usual values, to be confirmed with the real part.
- **Wheel:** Ø21, 7.4 mm (2.0 proud of the face), 24 grooves on the rim, a 1.0 mm fillet on the face edge, a Ø3 D-shaped stub behind it. Printed face down.
- **Plate:** 1.2 mm, a 45° bevel on the shell's cone seat, Ø3.5 bearing hole, two ears with M2 x 5 screws, **two shoulder bosses with pegs on its back** (they locate the carrier and stop it) and **a detent arm**: a flat tongue cut in the plate (8 x 2.4 mm, bending in z like the cap's old tongue, which the owner tested) with a conical nub on its end.
- **Cam:** Ø14 on the stub (D hole, a hub for grip), **four conical dimples in its front face** (the nub clicks into them: this is the four detents, 45° apart; it also holds the cam 0.3 mm off the plate and pushes it toward the buttons) and **two arc ridges with stair ramps** on its back. Printed front face down, the ridges growing up.
- **Switch carrier:** a 0.8 mm plate behind the cam with a window for each button and four corner pillars round each switch housing; two holes take the plate's pegs. **The switches rest on 2 mm foam pads against the back plate and are pushed up against the carrier's underside, so the foam takes the overtravel once the button bottoms out** (a ridge presses the button 0.6 mm; it actuates after about 0.25): this is the compliance the owner asked for, with no extra part to buy. Printed top face down, the pillars growing up.
- **Gray code, checked by the geometry:** both switches sit at radius 6 (a Ø3.5 button spans only ±17° there; at radius 5 it was too wide to tell neighbouring 45° steps apart, and the first version had a ridge touching the other switch's button at one position). Switch A at 125°, B at 270°; at the four wheel positions the ridges overlap the buttons as **A,B = 00, 01, 11, 10**, and at no position does a ridge touch the wrong button.
- **Checked:** closed meshes, none touching the shell, the frame, the back plate or each other; the detent nub is clear in the four dimples and presses 0.3 mm into the cam between them (that is the click). **Flagged:** the dimples' conical ceilings (Ø2.2, small bridges), the 0.8 mm carrier.
- **Not known:** how firm the click is (arm and dimple sizes are a guess; the cap's catch was tuned with a coupon, this one should be too), whether 0.6 mm of press is right for the real switches (the foam and the 0.3 mm of detent spring give some margin either way), whether the wheel's 0.4 mm of axial play feels loose.

### The rear stand (first version, 2026-11-27)
Owner's wishes: the lean need not be large, just stable; the shape (U, or any) is mine to make good-looking; **when folded it sits INSIDE the back (flush), so the grip is not changed**. Files: [`../cad/s2_stand.py`](../cad/s2_stand.py), [`../cad/s2_back.py`](../cad/s2_back.py).
- **What it is:** a **U-shaped** stand, 3.6 mm thick, arms 5 mm wide (x 12 to 17 and 31 to 36), the foot bar 24 mm wide at the bottom; it **folds into a pocket in the back plate**, its outer face 0.2 mm below the back surface (a fine seam line round it), and the plain island between the arms stays flush with the plate: a U drawn on the back.
- **Why the plate had to change:** a pocket 3.9 mm deep cannot live in a 1.8 mm plate, so the plate is **thickened inward by 3.3 mm under the pocket** (x 7.5 to 40.5, y 2 to 49.5), leaving a 1.2 mm floor. For that reason **the back plate is now printed with its outer face DOWN** (the pad grows upward from the bed; the countersinks widen toward the bed: a 45° overhang at the limit; the visible back face is the smooth bed face). The earlier 'outer face up' choice is superseded.
- **The hinge:** the arms' tops end in two Ø2.2 stubs that **snap into Ø2.5 holes in the pocket's walls** (pinch the springy arms to fit); two small nubs in the pocket press the arms by 0.2 mm: a light hold when closed. **There is no hard stop and the hinge is friction only**; I could not find a stop that also keeps the stand flush. If the body sags when standing, a stop is to be added.
- **Geometry (by calculation):** the leg is 44 mm (the pocket's length). The body **leans back 25° from the vertical at the smallest: a shorter lean would need a longer leg than the back can hold** (15° and 20° do not reach the desk). The stand opens **37.3°**. With the centre of gravity assumed at the middle of the body (y 44, z 8.5; nothing is weighed), it falls 10.9 mm behind the bottom edge and 16.3 mm in front of the foot, so it stands with a margin on both sides. The foot is a line contact (its end is not cut to the desk's slope): rubber feet can be stuck on.
- **Taking it out (owner, 2026-11-27: "how would anyone get it out when it is completely inside?"):** a **finger notch** in the back plate's bottom edge (12 mm wide) in front of the foot, and a **1.2 mm nail groove in the foot's end face**: put a nail in the notch, hook the groove, pull; the nubs and the hinge only hold lightly. **Looks (owner: "a bit ugly"):** arms 6 mm, rounded corners (R3 outside, R2.5 inside), and **horizontal ribs across the arms that echo the cap's ridges**; the pocket's gap line is 0.3 mm. This is my best guess at "nicer"; the owner's eye decides.
- **Checked:** closed meshes; the stand touches only the nubs (1.0 mm³, by design); no clash with the frame or the upper shell; the pocket's ceilings span 7 mm or less except the notch and foot (about 10 mm).
- **Not done:** the stand has not been printed: the hinge's fit (stub and hole sizes) is a guess, the tolerance of the snap-in is the main risk. The hatch is still to come.

### The key: a conflict that needs the owner (2026-11-27) — **settled 2026-11-28: option A, see §13**
The key as frozen (left edge, **y 30 to 76, 46 mm long**) cannot be built with the Super Mini where it is. The board pocket (x 2 to 20, y 62 to 85) lies in the key's lane: the key must move inward about 1.5 mm at its top, and there the board's edge is only 2 mm from the wall, with no room for the wall, the key's inner face and the board's side guide. What the design would be if the key stopped at the board (y 28 to 62, **about 34 mm long**, still crossing the seam): a window in the left wall of both shells, a hinge pin along z at the bottom (a Ø1.75 filament pin from the back plate into a blind hole in the frame's floor), two tact switches pressed by the key's inner arm (a soft first stage, and a second stage 15 mm from the pivot, with a rubber bumper as the stop so it never bottoms out), the tact switches' own return force as the spring, and the frame's cap seat notched at its left edge for the key's travel. The left boss at y 26 stays. **Options:** (A) shorten the key to about 34 mm (my recommendation: nothing else changes); (B) keep 46 mm and move the Super Mini: not possible (the wheel's tube takes the rest of the width); (C) put the key on the lower part of the **right** edge instead. This changes the frozen spec, so it is the owner's to decide.

## 13 · The key, the debug hatch, the flap stand and a design pass (2026-11-28)
The owner chose the shorter key, left the hatch to Claude, and asked for a better industrial-design standard across the whole body (Teenage Engineering, Nothing): the U stand was "still a bit ugly". What changed, and why:

**The back (one plate, read as a product rather than a lid):**
- **Six screws, symmetric** (four in the lower frame at the corners and at y 22, two in the upper shell at y 59, mirrored about the centre line), instead of seven scattered ones. The top of the plate, which before had no screw above y 59, is now held by **two hooks** at its top edge that catch in slots in the top wall. Assembly: lay the plate on **1 mm low**, push it up (the hooks enter their slots), drive the six screws. Checked by solid intersection at 0, 0.3, 0.6 and 1 mm of slide: nothing collides, the key's pin included (its hole in the plate is a short slot for this).
- **The flap stand** ([`../cad/s2_stand.py`](../cad/s2_stand.py)) replaces the U: one plain rounded panel, 25 x 43.5 mm, flush with the back behind a 0.3 mm split line, meant to be printed in the cap's deeper tone so the back echoes the front (tone on tone, as decided). It hinges on a **Ø1.75 filament pin** along its top edge (snug in the plate, a light friction in the flap: it stays where it is put) and swings out to a **hard stop**: a 2.2 mm tail above the hinge turns into a pocket whose end is exactly where the stand must stop. Checked: free from 0 to 37.2°, which leans the body back **25°** with the foot **29 mm behind** the body's edge (its balance point is about 11 mm behind it). To pull it out: a fingernail scoop in the plate's bottom edge and a nail groove in the flap's foot.
- **The debug hatch** ([`../cad/s2_hatch.py`](../cad/s2_hatch.py)): an opening over the Super Mini (13 x 19 mm) with a **flush lid**: two hooks at its top go under the plate; at its bottom a 9 mm in-plane arm (the same kind of catch as the cap's, which the owner tested; about 1 % strain by hand calculation) clicks a nub into a groove in the opening's wall. Open it to press **BOOT and RESET with a pen tip** (they sit about 5 mm in), to see the LED, to reach the pads. The **lid's inner face carries the pin map**, engraved: `MIC 4 5 6 / KEY 7 8 / DIAL 9 10 / FREE 1 2 3`. The microphone's pins are the firmware's; **the key's, the dial's and the free pins are a plan** (not wired, not in the firmware yet); the lid can be reprinted if they change. The paper-clip slot is gone.
- **Lettering**, engraved 0.3 mm in the bed face, read from behind: `talk.01` and `USB-C MIC` (JetBrains Mono, SIL OFL, when installed).

**The key** ([`../cad/s2_key.py`](../cad/s2_key.py)): the slanted orange block of the 5 mm mock-up, **34.8 mm long, 8.7 mm deep** (the frozen 11 mm does not fit between the back plate and the frame's floor), in a window with rounded corners that crosses the seam. It turns on a **Ø1.75 filament pin** near its bottom (the pin sits in a blind hole in the frame's floor and in a boss on the plate). Two tact switches on 2 mm foam, on brackets that stand up from the plate (with side walls that guide them): **S1** high up touches the key at rest (0.05 mm of preload: no rattle) and clicks after **0.2 mm** at the key's tip (the soft first stage); **S2** lower down clicks at **1.0 mm** (the latch); a **stop post** ends the travel at **1.3 mm**, and the foam takes the rest (S1's about 1.1 mm of its 2 mm, S2's 0.15 mm). A lip on the key's inner face holds it out against S1. Checked: free at rest and when pressed to 1.25 mm; stops at 1.3; held within 0.05 mm outward. The side bosses moved from y 26 to y 22 to make room, the alignment tabs from x 10 to x 15, and both end walls are notched (x < 12.5) for the key and S1. The switches' sizes are typical, not measured.

**The face:** a wordmark `talk.01` in the control zone's lower left and the wheel's **index triangle** on its left, both engraved 0.4 mm (they print on the bed); **mode letters D, T, O, L** engraved on the wheel's face, each upright when it stands at the index (the spec's icons, by sticker or multi-colour, can sit over them).

**Printing:** all the new parts print without supports. Two things to know: the **stand's pocket floor in the back plate is a 26 mm bridge** (the plate prints face down); the Bambu bridges this, the pocket is 0.2 mm deeper to allow for some sag; and the key prints lying on its back. Checks: [`../cad/check_s2_back.py`](../cad/check_s2_back.py).

**Not checked by anything but numbers:** the feel of the key's stages and its foam, the hinge's friction (the pin's holes are guesses: small holes print small), the hatch's click, the switches' real sizes, the BOOT/RESET positions on the real board.

## 14 · The graphics layer and three look directions (v4, 2026-11-28)
The owner compared v3 with Teenage Engineering's product photos and agreed with Claude's reading: the shapes and proportions hold up; what is missing is the **layer of printed marks** and, under it, **a grid** ("the most important point"). The owner has no AMS yet (may buy one), the grille may change completely, a front lamp is wanted (it was in the spec's control zone and had been dropped), a buzzer stays in the backlog, and a small top knob was floated as optional. The owner left the evening to Claude: "make two or three versions".

**Common to all versions** ([`../cad/s2_graphics.py`](../cad/s2_graphics.py)):
- **The grid:** a 4 mm margin on every edge; the wheel's centre line (y 75) is the upper zone's axis, carrying the lamp and the first tick.
- **Marks as solids 0.4 mm deep** in the faces that print on the bed: engraved now (fill with paint and wipe), or printed as a second colour with an AMS from the same `*_ink.stl` files, flush like a pad print. Type: Inter (SIL OFL); small labels 2.3 mm (about 1.7 mm cap height, strokes about 0.35 mm: about the finest a 0.4 mm nozzle prints).
- **The lamp:** a dot on the face, a guide tube behind it, a 1.75 mm clear filament as the light pipe down to a small LED stuck on the Super Mini's front face (pin map: GPIO 1, a plan).
- **The wheel:** a finer knurl (40 grooves), a pointer instead of letters (the modes are on the body's scale now), a recessed ring round its bore that frames it. **The USB-C opening** has a 0.6 mm step round it.

**Three directions** (`STYLE` in `s2_graphics.py`; renders in [`../design/renders/v4/`](../design/renders/v4/)):
- **A "instrument"** (Claude's recommendation): an arc, four ticks and the words DICT / TALK / OPEN / LOCK round the wheel; ridged cap with a block of equal slots; the WARM palette.
- **B "radio"**: four dots and numbers 1 to 4, the legend on the back; a flat cap with a field of round holes framed by a fine ring; one light grey.
- **C "signal"**: the wordmark runs up the left margin in one column with the lamp and the key's mark; mono labels; a dark body, a black cap and a light wheel.

**The top knob:** not added. The top is taken by the board (left) and the wheel's tube (right), leaving under 3 mm; and with no speaker, "volume" would be input gain, which the wheel or the firmware can set. To be revisited if the owner wants it.

All checks pass after the change ([`../cad/check_s2_upper.py`](../cad/check_s2_upper.py), [`../cad/check_s2_back.py`](../cad/check_s2_back.py)). Nothing printed.

## 15 · First printable version (v4.1, 2026-11-30)
Owner: version A, with the round field of openings in the ridged cap (`grille = "round"`), LOCK clear of the arc. Added for the build: a **hold-down ring** for the microphone board on the back plate (Ø12/9, top at z 9.8, under 2 mm foam; the board's thickness is not measured), a **fit card** ([`../cad/s2_fit_card.py`](../cad/s2_fit_card.py)) to try the pins, the microphone seat, the lamp hole and a switch cup first, and the real frame (no test extension) as `s2_frame_PRINT_front_down.stl`. Print and assembly guide: [`print-test-guide/s2-v1-print-guide.md`](print-test-guide/s2-v1-print-guide.md).

**Measured by the owner (2026-11-30), now in the model:** Super Mini 23.2 x 18.2, pcb 0.9, 4.1 with the USB-C (3.0 high, 8.8 wide, sticking out 1.5 beyond the edge), BOOT and RESET 8.3 from the USB edge and 3.9 from each side, a blue LED 0.6 from the USB edge and 2.4 from the right (component face); the microphone board Ø13 ± 0.2, pcb 1.6, 2.5 with the microphone; the switches 6 x 6 x 2.4; screws M2 x 6 and x 8. Changes: the pocket is 18.2 wide (0.2 mm from the left wall and from the wheel's tube), the pcb's faces at z 10.4 and 11.3, the USB-C's axis at z 8.9; the seat is Ø13.6 (was 14.2); the switches' housings 1.6 high (the key's brackets move in, the wheel's switches get spacers on the back plate); the dial plate's ears are 1 mm thicker so an M2 x 6 stops 0.2 mm short of the face; the microphone ring is Ø11/8 so it clears the seat while the plate slides on. All parts and dummies checked pairwise: no overlap (the key's S1 touches the key by its 0.05 mm preload). **Settled the same day:** the board is an **ESP32-S3** (the GPIO 8 reading was from a C3 schematic). The blue LED near the USB-C is not on a GPIO the plan uses; the board's **RGB LED (WS2812, GPIO 48)** sits 5.2 from the edge opposite the USB-C and 2.8 from the right (component face, USB up): on the component face, which faces the back, so it shows through the debug hatch (about x 4.6, y 67.4 in the body), not on the front. The front lamp stays a separate LED and light pipe. The pin map is unchanged.

## 16 · What comes off the front: three structures (discussion, 2026-11-30)
The owner sent the Super Mini's drawing, schematic and pin map (nologo.tech). With USB-C up and the component face toward the viewer: the left row is TX, RX, 1 to 7, the right row 5V, GND, 3V3, 13 to 8; BOOT is on the left, RESET on the right; the RGB LED (WS2812, GPIO 48) at the bottom right; the ceramic antenna at the end away from the USB-C; extra pads (GP14 to 21, 33 to 48, B+ and B-) on the back; a TP4054 charger on board. Pin pitch 2.54 (20.32 over the row), plated through holes: wires can come in from the back and be soldered on the component face, so nothing sticks out at the side (0.2 mm from the wall).

The owner wants the onboard RGB LED as the front lamp (no new parts), and asked what the removable front is FOR ("it must have a real function"), keeping the two-tone look, and to consider assembly (the board has no screw holes). Claude turned the board component side to the front (the LED, BOOT and RESET then face the front) and modelled three structures as concepts (renders in [`../design/renders/front-options/`](../design/renders/front-options/)):
1. **Two plates** (Claude's recommendation): the control-zone face becomes a removable plate (light) beside the cap (deep): the look is unchanged; under the upper plate the board (BOOT, RESET, the LED), under the cap the microphone; each plate printed in one colour gives the two-tone without an AMS; the back hatch can go.
2. **One panel** over the whole front: no seam; the two-tone becomes front (deep) against sides and back (light), or the reverse.
3. **The upper face fixed**: only the cap comes off; BOOT through a pinhole (RESET by re-plugging).
In all: the lamp is where the LED is (about x 17.2, y 67.4, between DICT and TALK), the board sits in a printed sled with two M2 screws, the wires come in from the back. Plates 1 and 2 need the wheel pulled off first. **Not decided.**

## 17 · v5: two front plates, the board facing the front (2026-11-30)
The owner chose the two plates. The upper zone is now a **chassis** printed floor down (walls to z 14.6, a 1.6 mm floor, everything hanging from it: the wheel's tube and seat, the board's guides, the screw bosses) and a **front plate** printed face down (the marks, the wheel's bore, the lamp's hole, three mushroom pegs; the pin map engraved on its back). The plate locks by sliding **down** 6 mm (entries above the locked positions; the cap's in-plane catches, mirrored); the wheel comes off first. The right peg's head needed room in the end wall's top (a 6 mm bridge when printed). The board (component side front, pcb z 6.0 to 6.9, USB-C axis z 8.4) is held without tools: the USB-C in the top opening, a stop wall at its far end (a short bridge under the left peg's path), two ribs on the right, ribs from the floor onto the USB-C's shell and the pcb's end, a 2 mm foam on a pad of the back plate. BOOT and RESET under 3.6 mm holes in the floor; the LED under a guide tube and a Ø1.9 hole for a clear 1.75 mm filament. The dial plate's ears became short tabs in the tube's notches (no screws); two posts on the back plate press the switch carrier and through it the plate onto its seat. The back hatch is retired. **Checked** ([`../cad/check_s2_v5.py`](../cad/check_s2_v5.py)): every pair of parts and stand-ins (board, microphone, switches, light pipe) free of each other; the plate's slide touches only at the three catches; the back plate's 1 mm slide free; the key's travel and the stand's stop unchanged; the new parts print without supports. Guide: [`print-test-guide/s2-v1-print-guide.md`](print-test-guide/s2-v1-print-guide.md).

## 18 · v6: after the first full print (2026-12-02)
The owner printed v5 and found: the cap far too tight (four catches); a seam between the two body halves; thin, fragile strips at the key's window where the halves meet; the switches' legs not allowed for; a thin cam; a poor D hole; horizontal holes in standing walls printing out of round; the upper plate cannot go on with the wheel in place. Changes:
- **One body** ([`../cad/s2_body.py`](../cad/s2_body.py)): frame and chassis as one part (both floors are at the same height since v5, so the split had no reason left); printed floor down, no supports.
- **The key's window** open to the back edge (the back plate closes it): no strip left; the key is deeper (z 2.05 to 11.95); no pin boss on the plate.
- **The cap**: catches on the two lower pegs only, nub 0.45.
- **The upper plate is pressed straight on** (no slide): three pegs with a 45 degree head that pushes a springy in-plane arm in the floor aside by 0.4 mm; the wheel can stay; to remove it, take the cap off and lift the plate's lower edge.
- **The dial** ([`../cad/s2_dial6.py`](../cad/s2_dial6.py)): the wheel and the cam are one solid part on a round Ø5 stub (no D, no thin cam); a springy arm in the floor puts a nub into a groove round the wheel (it holds the wheel in) and into four pockets (the detents); the wheel pushes in and pulls out. The two switches are the owner's THT 6 x 6 x 4.3 ([`../cad/s2_switch.py`](../cad/s2_switch.py), from the seller's drawing), soldered on a printed 1.6 mm switch board (legs through, bent flat); three pillars locate the board on the tube (two in the notches), three 3 x 3 x 2 mm foam squares on back-plate posts push it forward, so a switch clicks before the board gives way. Checked: the Gray code 00, 01, 11, 10 at the four positions; the ridges touch only the buttons.
- **The key's switches** on little printed boards (8.6 x 6.6 x 1.6) in channels on the back plate; S1 on 2 mm foam, S2 hard; the key's stop at 1.15 mm (S2 clicks at 0.98).
- **Teardrop holes** for the stand's hinge, with a fit card of three sizes. Owner's test (2026-12-02): 2.1, 2.2 and 2.3 all turned on 1.75 filament and were a little loose, so now 1.9 in the plate (held) and 2.0 in the flap (light friction).
- **Test pieces first** ([`../cad/s2_test_v6.py`](../cad/s2_test_v6.py)): the top right of the body and the back with the real wheel and switch board; the hinge-hole card.
Whole-body check: [`../cad/check_s2_v6.py`](../cad/check_s2_v6.py) (every pair clear but the intended preloads; the back plate's slide clear; all parts closed, no supports needed). Assembly pictures: rendered from the model, in the illustrated guide.

## 19 · v7: bought parts where they help, solder first, no foam (2026-12-02)
The owner tried v6: the foam (or card) squares were tiny and fell off; the key switch's mounting was unclear; the wheel did not stay in; the floor-arm detent had no clear feel. The owner asked for print-only where possible, but accepts common bought parts (a steel ball and a spring are fine) if assembly gets simpler, and asked to SOLDER EVERYTHING FIRST and put the whole set in afterwards, with room and paths for the wires. Claude looked at rotary band switches (RS16 found by the owner: 45 deg per step, right for the scale, but body 10 + bushing 6.5 + shaft 15 mm: far too deep for the 17 mm body; ALPS SRBV/SRBM too large) and chose:
- **Dial detent: a Ø3 steel ball on a 0.4 x 3 x 6 spring** in a radial bore of the switch board (a teardrop, printed lying), at 340 deg; the bore narrows to Ø2.9 at the bearing so the ball cannot fall out and stands 0.5 into the bearing; a 1.75 filament cross pin holds the spring. The switch board is a complete module on the bench. The wheel's Ø6 stub has four V grooves (0.8 deep). Checked: the ball sits in a groove at the four positions and is pushed back between them; the Gray code unchanged.
- **The wheel is held by one M2 screw** into its stub from the back, over a printed Ø10 washer. The floor's detent arm is gone. The chamfer wall is cut 1 mm deeper round the wheel (its ridges pass there).
- **No foam**: the switch board sits hard on three back-plate posts under its pillars; the ridges press the buttons 0.35 mm (the click at about 0.25, the stroke ends at about 0.5 by the owner's measurement). The board is held by two posts instead of foam.
- **The key: one switch, one stage** (owner agreed; the latch moves to the firmware). The switch sits in a printed holder (legs through, wires soldered) that drops into a cradle on the back plate; the key stops at 0.65 mm at its tip (the switch then pushed 0.4).
- **Solder first**: the harness (Super Mini, microphone, key switch, the dial module, a GND bundle) is soldered and tested on the bench, then installed; wire lengths in the guide.
Checks: [`../cad/check_s2_v6.py`](../cad/check_s2_v6.py) updated (all clear but the intended preloads; no supports needed).

## 20 · v8 dial: tolerant to print errors (2026-12-07)
The owner's first v7 dial test: (1) turning the wheel knocked the two switches out of their holes (the 7 deg stair ramps pushed sideways on loose switches);
(2) the wheel pressed the switches even where there is no ridge and jammed once the back was on; (3) the ball could not move in its round bore (printed lying,
it came out small) and did not reach the stub; (4) it was not clear what holds the switch board.
The cause of (2): **the wheel had no axial stop of its own**; it rested on the switch buttons, so a short stub, the screw or a finger pushed it onto them.
v8 ([`../cad/s2_dial6.py`](../cad/s2_dial6.py)):
- the wheel has a thrust shoulder that sits on a **printed shim** on the board's collar; the M2 screw (washer on the board's back, countersunk) clamps
  wheel + shim + board into one module. The board now hangs on the wheel (its pillars in the tube's notches stop it turning); the back plate's posts are 0.3 short, a catch only.
  Five shims (0.4 to 1.2) set how hard the ridges press: the 0.25 mm window between click and bottom cannot be hit by print accuracy alone, so it is tuned by the owner.
- long smooth ramps (24 deg) on the ridges; low fences on the board at each switch's sides; the legs must be bent over even in a test.
- the ball runs in a **square channel** (3.4 wide, true in print; roof bridged) narrowing to a 2.8 slot at the bearing; the stub's V grooves 0.9 deep;
  the ball seats on their flanks and is pushed back 0.28 between detents; spring 4.35 long seated (6 free).
Checks: all clear; Gray code unchanged; nothing printed yet.

## 12 · Next
1. ~~The owner prints `s2_cap_shell.stl`~~ done in round 3. Old text: the owner prints **`s2_cap_shell.stl`** (front up, supports from the bed under the detent tongue) and **`s2_cap_PRINT_face_down.stl`** ([`../cad/out/`](../cad/out/)) and tries the cap: does it go on, slide, click, hold, come off?
2. ~~The owner decides the wheel~~: **P chosen**.
3. Once the parts arrive and are measured, the full shells.
