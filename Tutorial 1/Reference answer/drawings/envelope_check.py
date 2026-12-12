"""Size-limit check for every TR / BR pose (rulebook V1.1, training deck slide 7).

Start box      700 x 700 x 700 mm
Expanded box  1400 x 1000 x 1200 mm  (L x W x H)

Each robot is a list of axis-aligned part boxes in its own frame:
x = 0 at the rear edge, + forward;  y = 0 on the centreline;  z = 0 at the lowest point of the robot.

Tool-head numbers come from the FreeCAD model SkyGripper_Module_v2.FCStd:
  head lowest point  = cube centre - 45   (JawR / BracketLowR BoundBox zmin)
  robot top          = cube centre + 300  (LiftPlate top)
  head plan          = module Y -64..+60, X -208..+248; yaw sweep radius 255.4 (measured)
  fixed reach beam   = module Y -270..+300;  mast 2040 at module Y -313..-293
Field numbers come from the pillar detail drawing:
  Mustika pillar and Sky pillars: Ø270, rim +500 above the ground
  central pillar: rim 800 above L2, about Ø270 (scaled; not dimensioned)
  receptacle Ø180 (about 100 deep), Mustika ball about Ø210
Run:  python3 drawings/envelope_check.py   -> prints a Markdown table, exits 1 on an unexpected result.
"""
import math
import sys

START = (700, 700, 700)
EXPANDED = (1400, 1000, 1200)

YC = 383                 # BR head axis, mm from the rear edge, at reach 0
HEAD_DROP = 45           # head lowest point below the held-cube centre
PLATE_TOP = 300          # lift-plate top above the held-cube centre
YAW_R = 255.4
OUTER_MAST_TOP = 690
EARTH_WORST = 367.5
SKY_CENTRE_WORST = 840
PILLAR_RIM = 800         # central pillar rim above L2
BALL_D = 210
RECEPTACLE_D = 180
BALL_SEAT = math.sqrt((BALL_D / 2) ** 2 - (RECEPTACLE_D / 2) ** 2)   # ball centre above the rim when seated
BALL_BELOW_TOP = 100     # BR ball gripper: ball centre this far below the lift-plate top
BALL_Y_OUT = -500        # BR ball centre, gripper swung out (pillar Ø270 clears the chassis side by 45)


def br_parts(c, reach=0.0, yaw_free=False, feet=0.0, gripper="stowed", ball=False):
    """BR part boxes. c = held-cube centre above the floor the wheels stand on."""
    t = c + PLATE_TOP
    f = feet
    hx = YC + reach
    p = {
        "chassis + wheels": (0, 650, -320, 320, f, f + 190),
        "outer mast": (70, 98, -70, -30, f + 190, f + OUTER_MAST_TOP),
        "inner mast": (70, 98, -70, -30, f + 190, f + max(OUTER_MAST_TOP, t)),
        "lift plate": (103, 113, -90, -10, f + c + 120, f + t),
        "reach beam": (113, 683, -60, -40, f + c + 247, f + c + 287),
        "tool head": ((hx - YAW_R, hx + YAW_R, -YAW_R, YAW_R) if yaw_free else (hx - 64, hx + 60, -208, 248))
        + (f + c - HEAD_DROP, f + c + 234),
        "climb feet": (40, 610, -300, 300, 0, f + 60) if f else (40, 610, -300, 300, 40, 150),
    }
    zb = f + t - BALL_BELOW_TOP
    if gripper == "stowed" and not ball:
        p["ball gripper (stowed, empty)"] = (20, 180, -300, -180, zb - 30, zb + 60)
    else:
        yb = BALL_Y_OUT if gripper == "out" else -240
        p["ball gripper + ball"] = (100 - 135, 100 + 135, yb - 110, yb + 110, zb - 105, zb + 60)
    return p


def tr_parts(pose):
    p = {"chassis, walls, wheels": (0, 650, -290, 290, 0, 690)}
    if pose == "ball_pickup":
        p["ball claw over the ball"] = (330, 600, -60, 60, 600, 710)
    if pose == "handover":
        p["ball claw at the front stop"] = (520, 765, -110, 110, 450, 710)
    return p


def bbox(parts):
    b = list(parts.values())
    return (min(v[0] for v in b), max(v[1] for v in b), min(v[2] for v in b),
            max(v[3] for v in b), min(v[4] for v in b), max(v[5] for v in b))


rows = []


def check(robot, pose, parts, box, note="", cargo_top=None):
    bb = bbox(parts)
    plan = sorted([bb[1] - bb[0], bb[3] - bb[2]], reverse=True)
    lim = sorted(box[:2], reverse=True)
    h = bb[5] - bb[4]
    top = max(h, cargo_top or 0)
    ok = plan[0] <= lim[0] and plan[1] <= lim[1] and top <= box[2]
    rows.append((robot, pose, "start" if box == START else "expanded",
                 f"{plan[0]:.0f} x {plan[1]:.0f} x {h:.0f}", f"{box[2] - top:.0f}",
                 max(parts, key=lambda k: parts[k][5]), "PASS" if ok else "FAIL", note))


# ── BR ──
c_start = OUTER_MAST_TOP - PLATE_TOP
check("BR", "Start, everything stowed", br_parts(c_start), START, "beam tip 683 from rear sets the length")
c_carry = 15 + 2 * EARTH_WORST + 10 + HEAD_DROP
check("BR", "Carrying 2 worst-case Earth", br_parts(c_carry), EXPANDED, f"head 10 above the stack (cube centre {c_carry:.0f})")
check("BR", "Capping worst tower, reach 250, yaw free", br_parts(SKY_CENTRE_WORST + 20, reach=250, yaw_free=True),
      EXPANDED, "binding pose: Sky centre 840 + 20 approach")
c_park = 450 - PLATE_TOP
check("BR", "Carrying the ball, lift parked low", br_parts(c_park, ball=True), EXPANDED, "ball centre 350, yaw locked at 0")
check("BR", "Climb with the ball, feet out 300", br_parts(c_park, feet=300, ball=True), EXPANDED,
      "lift must stay <= 900 while the feet are out")
check("BR", "Climb if the lift were left up (not allowed)", br_parts(SKY_CENTRE_WORST + 20, feet=300), EXPANDED,
      "why the climb interlock exists")
c_ball = PILLAR_RIM + BALL_D / 2 + 10 + BALL_BELOW_TOP - PLATE_TOP
check("BR", "Ball over the central pillar, gripper out", br_parts(c_ball, gripper="out", ball=True), EXPANDED,
      f"ball 10 above the rim, then drops {BALL_D / 2 + 10 - BALL_SEAT:.0f} to seat")
check("BR", "Ball held in the Sky jaws instead (rejected)",
      {"Sky jaws holding the ball": (0, 650, -320, 320, 0, PILLAR_RIM + BALL_D / 2 + 10 + PLATE_TOP)}, EXPANDED,
      "jaw centre sits 300 below the plate top")

# ── TR ──
check("TR", "Start, empty", tr_parts("start"), START)
check("TR", "Sky pickup from a +500 pillar, lifted 20", tr_parts("start"), EXPANDED, "Sky top 520 + 210 = 730 (cargo)",
      cargo_top=730)
check("TR", "Loaded 2 Earth + 1 Sky, travel", tr_parts("start"), EXPANDED, "Earth top 30 + 735 = 765 (cargo)",
      cargo_top=30 + 2 * EARTH_WORST)
check("TR", "Ball pickup on the Mustika pillar", tr_parts("ball_pickup"), EXPANDED,
      f"ball top {500 + BALL_SEAT + BALL_D / 2:.0f}")
check("TR", "Ball handover, shuttle at the front stop", tr_parts("handover"), EXPANDED, "ball half outside TR's front")

print("| Robot | Pose | Box | L x W x H (mm) | Height margin | Tallest part | Result | Note |")
print("|---|---|---|---|---|---|---|---|")
for r in rows:
    print("| " + " | ".join(r) + " |")

expected_fail = {"Climb if the lift were left up (not allowed)", "Ball held in the Sky jaws instead (rejected)"}
bad = [r for r in rows if (r[6] == "FAIL") != (r[1] in expected_fail)]
print(f"\nBall seat: centre {BALL_SEAT:.1f} above the rim. Unexpected results:", bad if bad else "none")
sys.exit(1 if bad else 0)
