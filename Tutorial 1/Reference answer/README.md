# Tutorial 1 reference submission

This is a worked reference answer for the Tutorial 1 submission form (GitHub Discussions, category *Tutorial submission*). It is posted as [discussion 9](https://github.com/PolyU-FENG-AI-Robotics-Club/AI-RoboticsClubMecha2027/discussions/9). The sections follow the form fields in order, so each block can be pasted into the matching field.

Files in this folder:

| Path | What it is |
|---|---|
| `SkyGripper_Module_v2_FCStd.zip` | Editable FreeCAD 26 model of the Part A module (drag this into A2) |
| `CAD/SkyGripper_Module_v2.FCStd` | The same model, unzipped. The `Checks` spreadsheet inside holds the measured volumes |
| `CAD/archive/SkyGripper_v1.FCStd` | First version, kept to show what the review changed |
| `images/01`–`07` | Part A screenshots |
| `images/B1_*`, `images/B2_*` | Part B sketches and the transfer drawing |
| `drawings/partB_drawings.py` | Script that draws the Part B figures |
| `drawings/envelope_check.py` | Size-limit check for every TR/BR pose. Output in `drawings/envelope_check.md` |

---

## Title

`[T1][Reference] BR Sky gripper that turns the right face up in the air, with every pose checked against the 1,200 mm limit`

## Group number / name

Reference answer (instructor)

## Members and roles

| Role | Name | What they did in this submission |
|---|---|---|
| 1 TR structure (leader?) | Instructor | TR concept, transfer drawing |
| 2 BR structure | Instructor | Part A module (FreeCAD + MCP), BR concept |
| 3 TR control | n/a | Ball-release logic in B2 (LED on BR, operator release) |
| 4 BR control | n/a | Climb interlock rule (lift ≤ 900 while the feet are out) |
| 5 Software | n/a | Envelope-check script |
| 6 AI | n/a | Colour-face detection step in B2 (step 4) |

## What are you submitting?

Part A + Part B (complete)

---

## Part A · Build-off

### A1 · Which part did you build?

Other (describe below)

### A1b · If you chose Other, what part is it?

**A complete Sky-cube gripper module for the BR, extending option C (Sky-cube finger) into a working tool head.**

- **What it does.** Grips a 200 mm Sky cube, or a 210 mm one (+5 %), between two TPU pads. Moves it 0–250 mm forward on a reach slide, turns it ±90° about the vertical (wrist yaw), and rolls it 360° about the grip axis on driven pads, so any colour face can be put on top without setting the cube down.
- **Why the robot needs it.** The Sky only scores 40/80 with the correct face up (field workshop slide 5), and BR deck slide 9 asks for "wrist rolls the cube before release". A straight-down gripper can only place the cube in the orientation it was picked up in.
- **Key requirements designed to:**
  - grip range 200–210 mm, with ≥ 15 mm pad clearance per side when open
  - clamp force for a 1.70 kg block with safety factor 2
  - self-locking jaws, so the cube is not dropped if power is lost
  - worst case: a 210 mm cube rolled 45° (corner radius 148.5 mm) must clear the jaw rail
  - mounting on 20 mm-pitch patterns: MGN12H 20 × 20 M3 blocks and 2040 slot spacing
  - the robot top stays ≤ 1,200 mm when the Sky is placed on a worst-case tower (Sky centre 840 mm above L1)

### A2 · Model files and screenshots

Drag in `SkyGripper_Module_v2_FCStd.zip` and these images:

| Image | Shows |
|---|---|
| `images/01_v2_overview_on_earth_stack.png` | The whole module on its mast, releasing a Sky onto a worst-case 2 × 367.5 mm Earth stack |
| `images/02_v2_head_iso.png` | Tool head close-up, gripping a 200 mm cube |
| `images/03_v2_front_grip200.png` | Front view, grip 200 |
| `images/04_v2_front_open210.png` | Front view, open around a 210 mm cube (19 mm per side) |
| `images/05_v2_side_roll45_210.png` | 210 mm cube rolled 45°: the worst-case corner clears the jaw rail |
| `images/06_v2_jaw_joint_detail.png` | Jaw joint detail: MGN12H carriage, T8 nut, roll servo C-bracket, end plate, motor |
| `images/07_v2_yaw_reach_stack_side.png` | Side view with reach and yaw sweep labelled |

### A3 · Prompt log

```text
1. New document SkyGripper. Frame: Sky cube centre at the origin, X = grip axis, Y = reach (mast on -Y), Z up. Add reference boxes SkyCube200 (200³) and SkyCube210 (210³) centred on the origin.
2. Body JawR: a finger for the +X face of the cube with a TPU pad at x = +100 (grip 200), a 2 mm pad pocket, a bearing seat for the pad shaft and a stiffening rib RibA.
⚠️ 3. (correction) PadPocket and BearingSeat removed 0 mm³. Reverse both pocket directions and report the volume removed by each.
⚠️ 4. (correction) RibA is outside the finger. Move its sketch from y -45 to y -35 and check that it fuses with the finger.
5. Add the drive: 2040 beam, MGN12 rail, T8 lead screw, NEMA 17, two end plates. Mirror the right jaw to make the left jaw.
⚠️ 6. (correction) mirror_object flips each part about its own centre, so JawL landed on top of JawR. Place each mirrored part at x = -(original max x): JawL at -162.
⚠️ 7. (correction) Interference check: mast vs SkyCube210 = 179,200 mm³. Move the mast back until it clears the cube and the back face of a 367.5 mm Earth block.
⚠️ 8. (review → redesign) The joints are not designed and the gripper can only grip straight down. Redesign as v2 with: reach slide 0-250 mm, wrist yaw ±90°, driven roll pads. Every joint must have real fasteners.
9. New document SkyGripperV2. Body JawR, 50 × 92 × 224 mm, bottom at z -45. Top pattern for an MGN12H carriage: 4 × M3 on 20 × 20. T8 nut flange: 4 × M2.5. Side pattern for the roll servo C-bracket: 4 × M3 at (±22, -32/42).
10. Roll pads: Ø80 pad disc with a TPU face on a roll shaft. The left idler disc sits in a 608 bearing seat (r 11, depth 7). Roll servo plus three bracket plates on the right jaw.
11. Fixed frame: 2040 grip beam 400 long at z 170, MGN12 rail 380, T8 lead screw r4 × 414, NEMA 17 at x 208. End plates 8 × 84 × 50. Left plate: 608 seat r11 depth 7, Ø10 through hole, 2 × M5. Right plate: Ø22.5 boss bore, NEMA 17 holes on a 31 mm square, 2 × M5. Cut the holes with Part Cut and report each plate's volume.
12. Body TopPlate 160 × 100 × 8 at z 190: 4 × M5 at (±50, ±10) into the grip beam, 4 × M4 at (±16.26, ±16.26) for the yaw hub. Report the volume removed.
13. Yaw stack: hub flange r30 + shaft r15, housing ring r28/r21, two 6806 bearings, coupler, yaw servo. Body BasePlate 160 × 120 × 10 at z 224: centre Ø32, 4 × M3 for the reach carriage, 3 × M4 on a 48 mm PCD for the housing.
14. Reach: MGN12 rail 555 on a 2040 beam 570 long at z 247, carriage, NEMA 17. Body LiftPlate 80 × 120 × 10: 4 × M3 for the lift carriage, 2 × M5 into the reach beam. Mast: 2040 plus MGN12 rail.
15. Mirror the right jaw group to the left, using the placement rule from step 6. Hide the tool solids.
16. Interference check: compare the sum of all part volumes with the volume of their fuse. Run it for grip 200, grip 210 rolled 45°, open with the 210 cube, and releasing onto the 2 × 367.5 Earth stack.
17. Yaw sweep: intersect two envelope cylinders (r 269.4 and r 271, z 140-200) with LiftPlate and report the common volume.
⚠️ 18. (correction) The mast top was at z +400: robot top 840 + 400 = 1,240 at rest, 1,260 with the 20 mm lift, > 1,200. Shorten the mast to z -740..290 so the lift-plate top is at z 300.
⚠️ 19. (correction) At 250 mm reach, the pitch moment on the single lift carriage is about 27 N·m. Add LiftCarriage2 60 mm below it, extend LiftPlate down to z 120 with 4 more M3 holes, and re-run the final interference check (38 parts).
20. validate_document, save, export the screenshots.
```

### A4 · What did you have to correct, and which number was missing?

1. **Pocket direction (missing: removed volume).** Two pockets cut nothing and the tool still reported success. The volume removed (0 mm³) was the number that showed the error. We now ask for the removed volume after every cut. Real cuts: TopPlate 1,269 mm³, BasePlate 8,883 mm³, LiftPlate 838 + 363 mm³.
2. **Mirror plane (missing: the absolute mirror position).** `mirror_object` mirrors each part about its own bounding-box centre, not about x = 0. The fix needs the number x = −(original max x), for example JawL at −162.
3. **Undesigned joints and one motion only.** This came from design review, not from the tool. Parts touched but nothing fastened them, and the gripper could only place a cube in the orientation it was picked. Missing: the motion list (reach, yaw, roll) and a fastener for every joint. The v2 joints table is in A5.
4. **Robot height (missing: the height datum).** We modelled the module without stating "robot top ≤ 1,200 above the floor with the Sky centre at 840". The mast top ended at 840 + 400 = 1,240 mm, or 1,260 with the cube lifted 20 mm. Fixed: robot top 1,140 at rest and 1,160 with the cube lifted.
5. **Carriage load (missing: the load case at full reach).** The geometry was clash-free, but one MGN12H carriage would carry about 27 N·m of pitch moment at 250 mm reach with a 4.9 kg head plus cube. A second carriage 60 mm below brings it to about 450 N per block. Still open: the jaw carriage sees 40 N × 168 mm = 6.7 N·m, which needs checking against the MGN12H catalogue rating.
6. **Part B size check (missing: the start box in the sketches).**
   - The first BR sketch drew splayed climb feet and a rear ball cup, giving about 790 mm against the 700 mm start limit.
   - That cup was also on the fixed outer mast, so it could never reach the 800 mm pillar.
   - The first TR sketch put its front wheels inside both open bays.
   - All three are fixed in B1. The pose-by-pose table is in `drawings/envelope_check.md`.
7. **Field facts (missing: the pillar and ball dimensions).** The pillar detail drawing changed two Part B mechanisms:
   - **Sky pickup.** Sky blocks sit on the same Ø270 pillars as the Mustika ball, rim at +500. The pillar is wider than the 200 mm cube, so a fork can never get under it.
     - TR's shuttle now grips the cube's side faces instead.
     - Its crossbar runs behind the cube, because a Sky on a pillar reaches 700–710 mm, above TR's 690 mm frame.
   - **Ball placement.** The ball is Ø210 and seats in a Ø180 receptacle with its centre 54 mm above the rim.
     - A Ø140 ring cradle under the ball would end up 24 mm below the rim, inside the bore that the seated ball closes off, so it could never be pulled out.
     - BR now grips the ball at its equator. When the ball is seated, the fingers are still 24 mm above the pillar top.

### A5 · Proof checks

| Check | Requirement | Measured | Pass? |
|---|---|---|---|
| Key clearance: pad to cube, open, 210 mm cube | ≥ 15 mm per side | 19 mm per side (jaw to end plate 14 mm, carriage to rail end 6.5 mm) | ✅ |
| Key clearance: yaw sweep vs lift plate | > 0 | 14.8 mm. Motor corner sweeps r 255.4; envelope r 269.4 ∩ LiftPlate = 0 mm³, r 271 = 122.5 mm³ | ✅ |
| Interference with every module part | 0 mm³ | 0 mm³ (Σ volumes − fused volume = −0.0005, rounding) in 5 states. Final state: 38 parts | ✅ |
| Mounting matches the 20 mm plate grid | yes | MGN12H 4 × M3 on 20 × 20 (jaws, lift plate, reach carriage). Jaw rail to 2040 with M3 T-nuts at 25 mm pitch. End plates 2 × M5 into the 2040 end taps | ✅ |
| Worst case: 210 mm cube rolled 45° on a 2 × 367.5 stack | clears the jaw rail; robot top ≤ 1,200 | corner 13.5 mm below the jaw rail; 0 mm³; robot top 1,160 | ✅ |
| Clamp force (calc) | ≥ 33.4 N (1.70 kg, SF 2, μ 0.5, two pads) | 40 N | ✅ |
| Self-locking jaws (calc) | lead angle < friction angle | T8 lead 2: 5.2° < 8.5°. Screw torque 0.085 N·m, closes in 0.8 s at 900 rpm | ✅ |
| Roll torque (calc) | ≥ 0.17 N·m to turn the cube | pad friction capacity 0.47 N·m | ✅ |
| Model validity | all objects valid | `validate_document` 178 / 178 | ✅ |
| Mass from CAD volumes | fits the 60 kg budget (B3) | module 4.66 kg; moving head 3.20 kg, 4.90 kg with the cube | ✅ |

**Joints: how it assembles**

| Joint | Fastener | Notes |
|---|---|---|
| Jaw → MGN12H carriage | 4 × M3, 20 × 20 | |
| T8 nut flange → jaw | 4 × M2.5 | |
| Roll servo C-bracket → jaw | 4 × M3 at (±22, −32 / 42) | |
| Left pad disc → jaw | 608 bearing in a r 11 × 7 seat | Idler side |
| End plates → 2040 grip beam | 2 × M5 into the end taps, each side | |
| NEMA 17 → right end plate | 4 × M3 on a 31 mm square | |
| Jaw rail → 2040 | M3 T-nuts at 25 mm pitch | |
| Top plate → grip beam / yaw hub | 4 × M5 / 4 × M4 | |
| Base plate → reach carriage / yaw housing | 4 × M3 / 3 × M4; two 6806 bearings | |
| Reach beam → lift plate | 2 × M5 into the 2040 end taps | Peak bolt loads 265 N and 795 N: add two corner brackets (next revision) |
| Lift plate → mast | 2 × MGN12H, 4 × M3 each, 60 mm apart | |

---

## Part B · TR/BR design presentation

### B1 · Annotated TR and BR sketches

![Field elevation](images/B1_field_elevation.png)
All key poses on the true field heights (0 / 500 / 600 / 900 / 1,700). The tightest pose is BR capping a worst-case tower: robot top at L1 + 1,160 against the 1,200 limit.

![TR sketch](images/B1_TR_sketch.png)
**TR (manual, ≤ 3 blocks; rule: capacity, slide 7).**
- **Layout.** Front-open Earth bay (380 mm) with two clamp pairs on the side walls. A C-frame Sky shuttle parks at the rear and runs forward through the empty bay.
- **Sky pickup.** Sky blocks sit on Ø270 pillars at +500, so the shuttle's side arms grip the cube's side faces and lift it 20 mm. The crossbar rides behind the cube, so nothing passes over a Sky whose top is at 700–710 mm.
- **Ball.** A separate claw on the shuttle grips the Ø210 ball's equator from above. On the Mustika pillar the ball's top is at 659 mm.
- **Order.** This makes the club order (Sky first, then two Earth; unload Earth first, then Sky) fall out of the geometry.
- **Size.** 580 wide (club target 550–600), 690 tall at start, 765 loaded.
- **Ramp crest.** Blocks ride 30 mm clear. The 9.7° crest takes 490/4 × tan 9.7° = 21 mm at mid-wheelbase.

![BR sketch](images/B1_BR_sketch.png)
**BR (autonomous, ≤ 2 blocks).**
- **Chassis.** A U-chassis straddles the Earth pair and carries both as one stack.
- **Tool head.** The Part A module on a 2-stage mast caps the tower.
- **Ball gripper.** Two TPU fingers close on the Ø210 ball's equator. The gripper rides the lift plate, with the ball centre 100 mm below the top.
  - It swings out to 500 mm from the centreline, so the Ø270 central pillar clears the chassis side by 45 mm.
  - The ball approaches 10 mm above the rim and then drops 61 mm to seat. Robot top: 1,015 above L2.
- **Climb feet.** Stowed inside the 650 footprint. Interlock: the feet may extend only while the lift is ≤ 900.

**Size-limit check for every pose** (output of `drawings/envelope_check.py`; limits from rulebook V1.1 / training deck slide 7):

| Robot | Pose | Box | L × W × H (mm) | Height margin | Result |
|---|---|---|---|---|---|
| BR | Start, everything stowed | 700³ | 683 × 640 × 690 | 10 | ✅ |
| BR | Carrying 2 worst-case Earth | 1,400 × 1,000 × 1,200 | 683 × 640 × 1,105 | 95 | ✅ |
| BR | Capping worst tower, reach 250, yaw free | expanded | 888 × 640 × 1,160 | **40** | ✅ binding pose |
| BR | Carrying the ball, lift parked low | expanded | 718 × 670 × 690 | 510 | ✅ |
| BR | Climb with the ball, feet out 300 | expanded | 718 × 670 × 990 | 210 | ✅ |
| BR | Climb with the lift left up | expanded | 683 × 640 × 1,460 | −260 | ❌ prevented by the interlock |
| BR | Ball 10 mm over the central pillar rim, gripper out | expanded | 930 × 718 × 1,015 | 185 | ✅ then drops 61 to seat |
| BR | Ball held in the Sky jaws instead | expanded | 650 × 640 × 1,215 | −15 | ❌ why the ball has its own gripper |
| TR | Start, empty | 700³ | 650 × 580 × 690 | 10 | ✅ |
| TR | Sky lifted 20 off a +500 pillar | expanded | 650 × 580 × 690 (cargo top 730) | 470 | ✅ |
| TR | Loaded 2 Earth + 1 Sky | expanded | 650 × 580 × 690 (cargo top 765) | 435 | ✅ |
| TR | Ball pickup on the Mustika pillar | expanded | 650 × 580 × 710 | 490 | ✅ |
| TR | Ball handover, shuttle at the front stop | expanded | 765 × 580 × 710 | 490 | ✅ |

### B2 · Shared transfer drawing (area H)

![Transfer drawing](images/B2_transfer_H.png)

- **Trips 1 and 2.**
  1. TR sets both Earth on spot P and reverses onto the ramp.
  2. BR straddles P, clamps both Earth and leaves. It now holds 2 blocks, its limit.
  3. Only after BR has left H does TR return to the same pose, set the Sky on the same spot P and open the side arms.
  4. BR returns to the same straddle pose, reads the colour face, picks up the Sky, rolls the colour face up and caps the tower.
  Because both robots use one pose each, BR needs only one taught pose in H.
- **Trip 3 (ball).**
  - TR runs the shuttle to its front stop, so the ball sits half outside TR's front, held from above by the claw.
  - BR stands across TR's front and closes its swung-out gripper on the ball's equator, with its fingers at 90° to TR's claw fingers.
  - BR lifts 20 mm and a load switch confirms the ball's weight. BR's LED turns green.
  - Only then does the TR operator open the claw. There is no robot-to-robot communication (slide 7), and BR supports the ball before TR releases (slides 3, 6).

### B3 · First mass and cost estimates

| Subsystem | Robot | Mass (kg) | Make / buy / reuse | Qty × price (HK$) | Quote status |
|---|---|---|---|---|---|
| Chassis frame (2020 / 2040, 4 mm plates) | TR | 4.5 | make | ~8 m extrusion × TBQ | TBQ |
| Drive: 4 wheels, motors, ESCs | TR | 3.2 | reuse club stock if available | 4 × TBQ | TBQ (check stock) |
| Earth clamps: 2 pairs, 400 mm belt lift, 30 mm lift | TR | 3.0 | make + buy rails | 4 × MGN12H × TBQ | TBQ |
| Sky shuttle: crossbar, X rails, Z lift, side arms + TPU pads | TR | 2.4 | make + buy | 2 × MGN12 rail, 1 servo × TBQ | TBQ |
| Ball claw | TR | 0.6 | make (printed) + 1 servo | 1 × TBQ | TBQ |
| Battery 6S, C board, wiring | TR | 2.0 | reuse | n/a | reuse |
| U-chassis | BR | 5.5 | make | ~10 m extrusion × TBQ | TBQ |
| Drive: 4 wheels, motors, ESCs | BR | 3.4 | reuse club stock if available | 4 × TBQ | TBQ (check stock) |
| Earth clamp pairs + pocket walls | BR | 3.2 | make + buy | 4 × MGN12H × TBQ | TBQ |
| 2-stage mast and belt (outside the Part A module) | BR | 2.0 | make + buy | belt, pulleys × TBQ | TBQ |
| **Sky tool module (Part A model)** | BR | **4.66 (CAD)** | make + buy: 2 × NEMA 17, 4 × MGN12H, 2 servos, T8 screw, 2 × 6806, 608 | 11 × TBQ | TBQ |
| Climb feet, front + rear, powered | BR | 3.0 | make + buy | 2 actuators × TBQ | TBQ |
| Ball gripper + swing arm (2 servos) | BR | 0.6 | make + buy | 2 × TBQ | TBQ |
| Camera + host computer | BR | 0.8 | reuse | n/a | reuse |
| Battery 6S, C board, wiring | BR | 2.0 | reuse | n/a | reuse |
| Fasteners, brackets, cable carriers | both | 2.0 | buy | TBQ | TBQ |
| Operating device + in-match cables | TR | 0.6 | reuse | n/a | reuse |
| Printed parts (PETG-CF, TPU) | both | in the lines above | buy | 2 × 1 kg × 110 = 220 | deck slide 23 example price, not quoted |
| Subtotal | | 43.5 | | | |
| Growth allowance 15 % | | 6.5 | | | |
| **Total** | | **50.0 / 60** | | **TBQ** | 10.0 kg margin |

Only the Sky tool module mass is measured (CAD volumes × density plus catalogue parts). Every other line is an estimate to replace with weighed parts.

### B4 · Riskiest open assumption

**Assumption:** The TPU roll pads can turn a Sky block that is held only by friction. This needs μ ≥ 0.27 between TPU and the real block surface, for blocks up to 1.70 kg.
- At 40 N squeeze, the pad torque capacity scales with μ: 0.47 N·m at μ 0.5.
- Turning the cube needs 0.17 N·m, or 0.25 N·m with SF 1.5.

**Why it sinks the concept:** The pitch rests on turning the colour face up in the air. If the pads slip, BR places the Sky in whatever orientation TR delivered it. That loses the correct-face-up points (40 at L1, 80 at L2 per Sky) unless BR adds a cradle.

**Tests:**
1. **Bench check.** Measure μ between a printed TPU pad and the block surface with a spring scale (pull force ÷ normal load), 10 readings. Use the official block material, or the closest stand-in until it is known.
   - Pass: μ ≥ 0.27.
   - Owner: role 2 (BR structure).
   - By 19 Dec 2026.
2. **Rig test.** Print one jaw pair with its roll servo, grip a 210 mm dummy weighted to 1.70 kg and roll it 90°, 20 times, watching a marker line for slip.
   - Pass: ≥ 18/20, the club's pickup acceptance target.
   - Owner: role 2, with role 4 writing the roll routine.
   - By 9 Jan 2027, before part orders open on 11 Jan.

**If it fails:** First raise the squeeze; the self-locking T8 drive holds any force the motor can reach. If that is not enough, switch to the reversible cradle (P3) and accept the extra ~5 s.

**Resolved since the first draft:** the TR fork assumption. The pillar drawing shows that Sky pillars are Ø270, so the fork was replaced with side arms (A4, point 7).

**Next risks on the list:**
- The Mustika ball's mass is unknown. BR's gripper holds it by friction at two fingers.
- The TR driver has only ±50 mm to centre a pillar in the Earth bay.

---

## 🎯 The pitch

### P1 · One-sentence pitch

Our BR turns the Sky's colour face up in the air without setting it down (reach 250 mm, yaw ±90°, roll 360°), and every pose of both robots is checked against the size box: the tightest is 1,160 of 1,200 mm.

### P2 · Three highlights, each with evidence

1. **Highlight:** Any face up, no re-grip.
   **Evidence:**
   - Image 05 shows a 210 mm cube rolled 45°, with the corner 13.5 mm clear of the jaw rail.
   - The roll needs 0.17 N·m and the pads can transmit 0.47 N·m.
   - Correct face up is worth 40 (L1) or 80 (L2) per Sky (slide 5).
2. **Highlight:** Checked, not guessed.
   **Evidence:**
   - Interference is 0 mm³ in all 5 states (38 parts), and `validate_document` reports 178/178 valid.
   - The yaw sweep clears the lift plate by 14.8 mm.
   - The envelope table in B1 covers 13 poses, including the two that would break 1,200 and the rule that prevents each.
3. **Highlight:** The jaws hold the cube with the power off.
   **Evidence:**
   - The T8 lead-2 screw self-locks (lead angle 5.2° < friction angle 8.5°).
   - Clamp force is 40 N against the 33.4 N needed for a 1.70 kg block with SF 2.
   - The jaws close in 0.8 s.

### P3 · Why this concept and not your alternative?

**Alternative 1 (TR): side-by-side Earth and Sky bays.** This was our own first sketch. Same load (2 Earth + 1 Sky), same unload pose, same success condition (Earth first, then Sky, without moving the other block).
- With both bays open at the front, there is no room for front wheels. Moving the wheels outboard of the bays needs 380 + 220 (bays) + 3 × 12 (walls) + 2 × 45 (wheels) = 726 mm, over the 700 mm start limit. Inboard, the wheels sit inside the bays.
- **Deciding number: 726 > 700.**
- The tandem layout (Earth bay in front, Sky shuttle at the rear) is 580 mm wide and unloads both kinds of block on the same spot.

**Alternative 2 (BR): reversible cradle for orienting the Sky** (BR deck slide 9). Same load (a Sky in a random orientation), same pose (capping an 840 mm tower), same success condition (correct face up).
- The cradle adds a set-down and re-grip to every Sky, about 1.7 + 1.0 s using the deck's timing table (slide 40). That is about 5 s over two towers.
- It also needs floor space BR doesn't have: the pocket is full of Earth when BR returns to H.
- **Deciding numbers: about 5 s and 0 free floor area, against a roll drive that needs 0.17 N·m.**

### P4 · Known weaknesses, and what would make you switch

- **40 mm height margin** in the capping pose. If real towers put the Sky centre above 880 mm, we lose it. Switch: move the yaw stack down to cut the 300 mm from cube centre to lift-plate top.
- **Heavy solid plates**: BasePlate 494 g and TopPlate 342 g. Pocketing them is the next revision, with a −40 % target.
- **Unchecked joints.**
  - The jaw carriage sees 6.7 N·m of pitch moment, not yet checked against the MGN12H catalogue. If it exceeds the rating, switch to MGN12H long blocks.
  - The beam-to-lift-plate joint sees 795 N on one M5. Add corner brackets.
- **Software interlock.** The climb interlock (lift ≤ 900 while the feet are out) is software only. Add a hardware limit switch on the lift.
- **Extra TR mechanism.** The shuttle is a 2-axis mechanism a simpler TR would not need. The TR driver must also centre a Ø270 pillar in the 380 bay within about ±50 mm (55 mm per side).
  - Switch condition: pillar pickups below the club's 18/20 target.
- **What would make us drop the roll gripper:** pads slipping below 0.25 N·m on a real Sky block (0.17 N·m × SF 1.5). If that happens, we switch to the reversible cradle and accept the extra ~5 s.

---

## Before you post

- [x] We checked every mechanism against the ABU Robocon 2027 rulebook V1.1 and the field appendix. (Open items are listed in B4.)
- [x] Our CAD files are editable (no exported meshes only).
- [x] Each member will review at least 2 other groups' submissions and answer every question asked on ours.
