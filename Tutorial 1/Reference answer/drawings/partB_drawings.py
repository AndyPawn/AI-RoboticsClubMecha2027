"""Part B concept drawings for the Tutorial 1 reference submission.

Run:  python3 drawings/partB_drawings.py   (from the project folder)
Writes four PNGs into images/.  All sizes in mm.  Robot geometry matches drawings/envelope_check.py.
Field heights and rules: 3D Field Workshop slides 3-7, training deck slides 7, 31-33.
Pillars: Mustika and Sky pillars Ø270 with rim at +500; central pillar rim 800 above L2 (about Ø270);
receptacle Ø180; Mustika ball about Ø210 (pillar detail drawing).  Horizontal field distances are schematic.
"""
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle

OUT = Path(__file__).resolve().parent.parent / "images"
OUT.mkdir(exist_ok=True)

C_EARTH = "#b08a5a"
C_SKY = "#74a9f0"
C_AL = "#9aa3ad"
C_DARK = "#3a3d42"
C_PRINT = "#e8913a"
C_FIELD = "#e9e4d8"
C_PILLAR = "#c9a46a"
C_H = "#f3b26b"
C_RULE = "#b3261e"
C_TR = "#1f6fb2"
C_BR = "#2e8b57"
C_BALL = "#f2d43a"

YC = 383             # BR head axis from the BR rear edge
PLATE = 300          # BR robot top above the held-cube centre
EARTH = 367.5
BALL_R = 105
REC_R = 90
SEAT = math.sqrt(BALL_R ** 2 - REC_R ** 2)   # 54.1: ball centre above the receptacle rim
BALL_BELOW_TOP = 100


def box(ax, x, y, w, h, fc="none", ec="k", lw=1.2, ls="-", alpha=1.0, z=2):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=lw, ls=ls, alpha=alpha, zorder=z))


def wheel(ax, x, y, r=75, z=6, ghost=False):
    ax.add_patch(Circle((x, y), r, fc="none" if ghost else C_DARK, ec="#555" if ghost else "k",
                        lw=1, ls="--" if ghost else "-", zorder=z))
    if not ghost:
        ax.add_patch(Circle((x, y), r * 0.35, fc="#777", ec="k", lw=0.6, zorder=z + 1))


def note(ax, xy, text, xytext, fs=8.5, color="k", ha="left"):
    ax.annotate(text, xy=xy, xytext=xytext, fontsize=fs, color=color, ha=ha, va="center", zorder=20,
                arrowprops=dict(arrowstyle="-", color=color, lw=0.7, shrinkA=2, shrinkB=0),
                bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))


def dim_v(ax, x, y0, y1, text, fs=8):
    ax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle="<->", mutation_scale=8, lw=0.8, color="#333", zorder=9))
    ax.text(x + 22, (y0 + y1) / 2, text, fontsize=fs, rotation=90, ha="left", va="center", zorder=9)


def dim_h(ax, y, x0, x1, text, fs=8):
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="<->", mutation_scale=8, lw=0.8, color="#333", zorder=9))
    ax.text((x0 + x1) / 2, y + 18, text, fontsize=fs, ha="center", va="bottom", zorder=9)


def pillar(ax, xc, z0, h, ball=False, sky=False):
    """Ø270 pillar with a Ø180 receptacle; optional seated ball or resting Sky cube."""
    box(ax, xc - 135, z0, 270, h, fc=C_PILLAR, ec="#7a5a2a", z=2)
    box(ax, xc - REC_R, z0 + h - 100, 2 * REC_R, 100, fc="#efe2c8", ec="#7a5a2a", lw=0.8, z=3)
    if ball:
        ax.add_patch(Circle((xc, z0 + h + SEAT), BALL_R, fc=C_BALL, ec="k", lw=1, zorder=4))
    if sky:
        box(ax, xc - 100, z0 + h, 200, 200, fc=C_SKY, ec="k", z=4)


def save(fig, name):
    fig.savefig(OUT / name, dpi=150, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)


# ═════════════════════════ robot side views (reused in several figures) ═════════════════════════
SHUTTLE = {"rear": 0, "front": 330, "handover": 520}


def tr_side(ax, x0, z0, facing=1, earth=True, sky=True, shuttle="rear", arm_z=135, ghost=False,
            ball_z=None, ls_sky="-"):
    """TR side view. x0 = rear edge, facing +1 = front to the right.
    shuttle: crossbar position.  arm_z: pad centre height.  ball_z: ball centre height (claw deployed)."""
    def X(u):
        return x0 + facing * u

    def B(u0, u1, v0, v1, **kw):
        a, b = sorted((X(u0), X(u1)))
        box(ax, a, z0 + v0, b - a, v1 - v0, **kw)

    ls = "--" if ghost else "-"
    ec = "#555" if ghost else "k"
    fc = "none" if ghost else C_AL
    B(0, 650, 90, 140, fc=fc, ec=ec, ls=ls, z=3)        # base frame
    B(260, 272, 140, 690, fc=fc, ec=ec, ls=ls, z=3)     # bay rear post
    B(0, 650, 682, 690, fc=fc, ec=ec, ls=ls, z=3)       # shuttle rails on the side walls
    if earth:
        B(276, 644, 30, 30 + EARTH, fc=C_EARTH, ec="k", z=4)
        B(276, 644, 30 + EARTH, 30 + 2 * EARTH, fc=C_EARTH, ec="k", z=4)
        B(300, 620, 50, 330, ec=C_DARK, ls="--", lw=1.1, z=5)     # lower clamp pads (on the side walls)
        B(300, 620, 420, 680, ec=C_DARK, ls="--", lw=1.1, z=5)    # upper clamp pads
    u = SHUTTLE[shuttle]
    B(u, u + 20, 650, 690, fc=C_PRINT, ec="k", z=6)                       # crossbar (behind the cube)
    B(u + 5, u + 20, arm_z - 30, 650, fc=C_DARK, ec="k", z=6)             # Z-lift column
    B(u + 20, u + 245, arm_z - 15, arm_z + 15, fc=C_DARK, ec="k", z=6)    # side arm (near side)
    B(u + 100, u + 160, arm_z - 30, arm_z + 30, fc="#111", ec="k", z=7)   # TPU pad
    if sky:
        B(u + 25, u + 235, arm_z - 105, arm_z + 105, fc=C_SKY, ec="k", ls=ls_sky, z=4)
    if ball_z is None:
        B(u + 20, u + 90, 655, 680, fc=C_PRINT, ec="k", z=7)              # ball claw folded on the crossbar
    else:
        ax.add_patch(Circle((X(u + 130), z0 + ball_z), BALL_R, fc=C_BALL, ec="k", lw=1, zorder=5))
        B(u + 15, u + 245, ball_z + 110, ball_z + 155, fc=C_PRINT, ec="k", z=7)   # claw body over the ball
        B(u + 15, u + 25, ball_z - 20, ball_z + 155, fc=C_PRINT, ec="k", z=7)     # fingers to the equator
        B(u + 235, u + 245, ball_z - 20, ball_z + 155, fc=C_PRINT, ec="k", z=7)
    wheel(ax, X(80), z0 + 75, ghost=ghost)
    wheel(ax, X(570), z0 + 75, ghost=ghost)


def br_side(ax, x0, z0, c, facing=-1, sky=True, feet=0, ghost=False, ball=False):
    """BR side view. x0 = rear edge, facing -1 = front (open pocket) to the left. c = held-cube centre."""
    def X(u):
        return x0 + facing * u

    def B(u0, u1, v0, v1, **kw):
        a, b = sorted((X(u0), X(u1)))
        box(ax, a, z0 + feet + v0, b - a, v1 - v0, **kw)

    t = c + PLATE
    zb = t - BALL_BELOW_TOP
    ec = "#555" if ghost else "k"
    ls = "--" if ghost else "-"
    fc = "none" if ghost else C_AL
    B(0, 650, 60, 160, ec=ec, ls=ls, lw=1.4, z=7)                 # U-chassis side rail
    B(0, 183, 160, 190, fc=fc, ec=ec, ls=ls, z=7)                 # rear cross member
    B(70, 90, 190, 690, fc=fc, ec=ec, ls=ls, z=5)                 # outer mast
    B(74, 86, 190, max(690, t), fc=fc, ec=ec, ls=ls, z=5)         # inner stage
    B(103, 113, c + 120, t, fc=fc, ec=ec, ls=ls, z=6)             # lift plate
    B(113, 683, c + 247, c + 287, fc=fc, ec=ec, ls=ls, z=6)       # reach beam
    if not ghost:
        B(YC - 60, YC + 60, c + 224, c + 234, fc=C_AL, ec="k", z=7)          # base plate
        B(YC - 28, YC + 28, c + 206, c + 224, fc="#ccc", ec="k", z=7)        # yaw housing
        B(YC - 50, YC + 50, c + 190, c + 198, fc=C_AL, ec="k", z=7)          # top plate
        B(YC - 52, YC + 40, c - 45, c + 179, fc=C_PRINT, ec="k", alpha=0.9, z=8)  # jaw, end-on
    if sky:
        B(YC - 105, YC + 105, c - 105, c + 105, fc=C_SKY, ec="k", z=6)
    for uf in (40, 570):                                          # climb feet
        B(uf, uf + 40, -feet if feet else 40, 150, fc=C_DARK, ec="k", z=8)
    B(98, 103, zb + 30, t - 10, fc=C_AL, ec="k", z=8)             # gripper arm bracket on the lift plate
    if ball:                                                       # ball gripper holding the ball
        ax.add_patch(Circle((X(100), z0 + feet + zb), BALL_R, fc=C_BALL, ec="k", lw=1, zorder=9))
        B(-35, 235, zb + 30, zb + 60, fc=C_BALL, ec="k", z=9)
        B(-35, -5, zb - 30, zb + 60, fc=C_BALL, ec="k", z=9)
        B(205, 235, zb - 30, zb + 60, fc=C_BALL, ec="k", z=9)
    else:                                                          # stowed, fingers closed
        B(20, 180, zb + 30, zb + 60, fc=C_BALL, ec="k", z=9)
        B(20, 50, zb - 30, zb + 60, fc=C_BALL, ec="k", z=9)
        B(150, 180, zb - 30, zb + 60, fc=C_BALL, ec="k", z=9)
    wheel(ax, X(90), z0 + feet + 76, 76, z=9, ghost=ghost)
    wheel(ax, X(560), z0 + feet + 76, 76, z=9, ghost=ghost)


# ═════════════════════════ B1 · field elevation ═════════════════════════
def field_elevation():
    fig, ax = plt.subplots(figsize=(17, 6.4))
    ground = [(-720, 0), (1300, 0), (1900, 103), (1900, -150), (-720, -150)]
    ax.add_patch(Polygon(ground, closed=True, fc=C_FIELD, ec="#8b8573", lw=1.2, zorder=1))
    upper = [(2500, 497), (3100, 600), (6600, 600), (6600, 900), (8300, 900), (8300, -150), (2500, -150)]
    ax.add_patch(Polygon(upper, closed=True, fc=C_FIELD, ec="#8b8573", lw=1.2, zorder=1))
    ax.add_patch(Polygon([(1900, -150), (1900, 103), (2500, 497), (2500, -150)], closed=True, fc="#f3f0e8",
                         ec="none", hatch="//", zorder=1))
    for xb, top in ((1900, 103), (2500, 497)):
        ax.plot([xb - 35, xb + 35, xb - 35, xb + 35], [top + 60, top + 20, top - 20, top - 60], color="#8b8573", lw=1.2, zorder=2)
    ax.plot([1900, 2500], [103, 497], color="#8b8573", lw=1, ls=":", zorder=2)
    ax.text(1750, 260, "Ramp 3,500 run, 600 rise, 9.7°\n(hatched part shortened here)", ha="center", va="center", fontsize=8.5)
    box(ax, 3100, 575, 1000, 25, fc=C_H, ec="#a8692a", z=2)
    ax.text(3600, 545, "Area H 1,000 × 1,000", ha="center", va="top", fontsize=8.5, zorder=3)
    ax.text(5900, 545, "L1", ha="center", va="top", fontsize=11, weight="bold")
    ax.text(6850, 845, "L2", ha="center", va="top", fontsize=11, weight="bold")
    for h, lab in [(0, "0 ground"), (500, "500 pillar rims (Sky, Mustika)"), (600, "600 H and L1"),
                   (900, "900 L2"), (1700, "1,700 central pillar rim")]:
        ax.axhline(h, color="#999", lw=0.7, ls=(0, (4, 4)), zorder=0)
        ax.text(8340, h, lab, ha="left", va="center", fontsize=8, color="#555",
                bbox=dict(fc="white", ec="none", pad=1))

    # Mustika pillar with the seated ball
    pillar(ax, -350, 0, 500, ball=True)
    note(ax, (-350, 500 + SEAT), f"Mustika pillar Ø270, rim +500; Ø180 receptacle.\nBall Ø210 seats {SEAT:.0f} above the rim (top {500 + SEAT + BALL_R:.0f})",
         (-700, 1000))
    # Sky pillar: TR (facing left) lifts the Sky 20 with the shuttle's side arms
    pillar(ax, 600, 0, 500)
    tr_side(ax, 600 + 460, 0, facing=-1, earth=False, sky=True, shuttle="front", arm_z=625)
    note(ax, (560, 700), "Sky pillars are identical (Ø270 > the 200 cube), so no fork can get\nunder the cube. TR's side arms grip its side faces and lift it 20",
         (-700, 1450))

    # TR on H with Earth + Sky aboard (faces right)
    tr_side(ax, 3180, 600, facing=1, earth=True, sky=True, shuttle="rear")
    note(ax, (3180 + 460, 600 + 765), "TR on H: Earth stack top 1,365 (765 above H).\nEarth leave first; the Sky waits on the rear shuttle",
         (1750, 1850))

    # BR capping a worst-case tower on L1 (faces left)
    xc = 5300
    box(ax, xc - 250, 595, 500, 5, fc="#666", ec="none", z=3)
    box(ax, xc - 184, 600, 368, EARTH, fc=C_EARTH, ec="k", z=3)
    box(ax, xc - 184, 600 + EARTH, 368, EARTH, fc=C_EARTH, ec="k", z=3)
    br_side(ax, xc + YC, 600, c=860, facing=-1)
    ax.plot([xc - 420, xc + 520], [1800, 1800], color=C_RULE, lw=1.1, ls="--", zorder=8)
    ax.text(xc - 420, 1815, "BR limit: L1 + 1,200", color=C_RULE, fontsize=8.5, ha="left", va="bottom")
    note(ax, (xc, 1460), "Sky centre 1,460 = 600 + 840 worst + 20 approach", (3950, 2200))
    note(ax, (xc + YC - 80, 1760), "BR top 1,760: 1,160 of 1,200 (40 margin)", (5600, 2060))

    # L2: central pillar, BR (ghost) with the ball gripper swung out over the rim
    c_ball = 800 + BALL_R + 10 + BALL_BELOW_TOP - PLATE
    pillar(ax, 7500, 900, 800)
    br_side(ax, 7500 + 100, 900, c=c_ball, facing=-1, sky=False, ghost=True, ball=True)
    note(ax, (7560, 900 + 800 + BALL_R + 10), f"Central pillar ≈Ø270, Ø180 receptacle. Ball 10 above the rim\n(centre 915 above L2), then drops {BALL_R + 10 - SEAT:.0f} to seat. BR top 1,015 above L2",
         (6000, 2450))
    note(ax, (6600, 760), "300 step: feet out with the lift parked low\n(990 total; with the lift up it would be 1,460)", (6680, 330))

    ax.set_xlim(-720, 9650)
    ax.set_ylim(-170, 2560)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("B1 · Field elevation with the key poses (heights true, horizontal distances schematic, mm)",
                 fontsize=12, loc="left")
    save(fig, "B1_field_elevation.png")


# ═════════════════════════ B1 · TR sketch ═════════════════════════
def tr_sketch():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(16, 6.1), gridspec_kw=dict(width_ratios=[1.25, 1]))
    a = a1
    a.axhline(0, color="#777", lw=1)
    box(a, 325, 0, 270, 500, ec="#7a5a2a", ls=":", lw=1.2, z=1)                 # pillar position (dotted)
    tr_side(a, 0, 0, facing=1, earth=True, sky=True, shuttle="rear", arm_z=135)
    box(a, 330, 650, 20, 40, ec=C_PRINT, ls=":", lw=1.4, z=8)                    # shuttle forward (dotted)
    box(a, 350, 610, 230, 30, ec=C_DARK, ls=":", lw=1.4, z=8)
    box(a, 355, 520, 210, 210, ec=C_SKY, ls=":", lw=1.6, z=8)
    box(a, 170, 30, 90, 70, fc="#555", ec="k", z=5)
    dim_v(a, 700, 0, 690, "690 start (≤ 700)")
    dim_v(a, 800, 0, 30 + 2 * EARTH, "765 loaded")
    dim_h(a, -140, 0, 650, "650 long")
    note(a, (150, 135), "Sky shuttle (C-frame): the crossbar rides the top rails behind\nthe cube (X 0–420); side arms on a Z lift (pads 105–625) grip\nthe cube's side faces. Nothing passes over the cube", (-1100, 520))
    note(a, (55, 668), "Ball claw (separate holder), folded on the crossbar;\ngrips the Ø210 ball's equator from above", (-1100, 860))
    note(a, (215, 65), "6S battery + C board low, beside the Sky bay", (-1100, 300))
    note(a, (300, 30), "30 clear under the blocks (the 9.7° crest\ntakes 490/4 × tan 9.7° = 21 at mid-wheelbase)", (-1100, 90))
    note(a, (565, 730), "Dotted: a Sky lifted 20 off a Ø270 / +500 pillar; the\npillar stands in the empty Earth bay (55 per side)", (880, 890))
    note(a, (620, 560), "Upper clamp pair on a 400 mm belt lift (side\nwalls): lifts Earth 1 so Earth 2 drives in below", (880, 520))
    note(a, (620, 200), "Lower clamp pair, 30 mm lift:\nholds Earth 2", (880, 160))
    a.set_xlim(-1120, 1360)
    a.set_ylim(-230, 980)
    a.set_aspect("equal")
    a.axis("off")
    a.set_title("TR side view (front → right), loaded with 2 Earth + 1 Sky", fontsize=11, loc="left")

    a = a2
    box(a, -290, 0, 580, 650, fc="#f4f6f8", ec="k", lw=1.4)
    for sx in (-1, 1):
        box(a, -202 if sx < 0 else 190, 20, 12, 630, fc=C_AL, ec="k", z=4)        # side walls
        for y in (10, 500):
            box(a, sx * 270 - 20, y, 40, 140, fc=C_DARK, ec="k", z=4)            # wheels
        box(a, -186 if sx < 0 else 140, 20, 46, 230, fc="#555", ec="k", z=4)       # battery / C board pockets
        box(a, -129 if sx < 0 else 117, 20, 12, 230, fc=C_DARK, ec="k", z=6)       # side arms
        box(a, -117 if sx < 0 else 105, 105, 12, 60, fc="#111", ec="k", z=7)       # TPU pads
    box(a, -184, 276, 368, 368, fc=C_EARTH, ec="k", alpha=0.85, z=3)
    box(a, -105, 30, 210, 210, fc=C_SKY, ec="k", alpha=0.85, z=3)
    box(a, -130, 20, 260, 240, ec="k", ls="--", z=5)
    box(a, -202, 0, 404, 20, fc=C_PRINT, ec="k", z=6)                              # crossbar
    box(a, -35, 20, 70, 70, fc=C_PRINT, ec="k", z=7)                               # folded ball claw
    dim_h(a, 700, -290, 290, "580 wide (club target 550–600)")
    dim_h(a, 655, -190, 190, "380 Earth bay")
    dim_h(a, -60, -130, 130, "260 Sky bay")
    note(a, (111, 165), "Side arms + TPU pads:\nopen 240, grip 200–210", (330, 330))
    note(a, (150, 10), "Crossbar behind the cube", (330, 40))
    note(a, (163, 200), "Battery / C board pockets", (330, 190))
    note(a, (196, 450), "Side walls carry the clamp lifts\nand the shuttle rails", (330, 470))
    note(a, (270, 570), "Wheels outboard of both bays", (330, 610))
    note(a, (0, 55), "Folded ball claw", (-640, 120))
    a.set_xlim(-650, 790)
    a.set_ylim(-130, 790)
    a.set_aspect("equal")
    a.axis("off")
    a.set_title("TR top view (front ↑)", fontsize=11, loc="left")
    fig.suptitle("B1 · TR (transport robot, manual, ≤ 3 blocks): Sky first, then 2 Earth; unloads Earth, then Sky, on the same front spot",
                 fontsize=12, x=0.01, ha="left")
    fig.tight_layout()
    save(fig, "B1_TR_sketch.png")


# ═════════════════════════ B1 · BR sketch ═════════════════════════
def br_sketch():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(16, 6.9), gridspec_kw=dict(width_ratios=[1.25, 1]))
    a = a1
    a.axhline(0, color="#777", lw=1)
    box(a, YC - 184, 0, 368, EARTH, fc=C_EARTH, ec="k", z=2)
    box(a, YC - 184, EARTH, 368, EARTH, fc=C_EARTH, ec="k", z=2)
    br_side(a, 0, 0, c=860, facing=1)
    box(a, 200, 30, 360, 300, ec=C_DARK, ls="--", lw=1.1, z=8)
    box(a, 200, 400, 360, 300, ec=C_DARK, ls="--", lw=1.1, z=8)
    a.axhline(1200, color=C_RULE, lw=1, ls="--")
    a.text(1240, 1212, "Expanded-height limit 1,200", color=C_RULE, fontsize=8.5, va="bottom", ha="right")
    dim_v(a, 760, 0, 1160, "1,160 top (40 margin)")
    dim_v(a, 870, 0, 2 * EARTH, "735 = 2 × 367.5 worst Earth")
    dim_h(a, -130, 0, 683, "683 incl. beam tip (start ≤ 700)")
    note(a, (YC, 860), "Sky tool head = Part A model: reach 0–250, yaw ±90°,\nroll 360°, grip 200–210; cube centre 860 here", (-1200, 960))
    note(a, (80, 820), "2-stage mast: 690 stowed, 1,160 max", (-1200, 790))
    note(a, (100, 1090), "Ball gripper: two TPU fingers close on the Ø210 ball's equator;\nrides the lift (ball centre 100 below the top), swings out sideways", (-1200, 1290))
    note(a, (380, 560), "Lower + upper Earth clamp pairs on the pocket walls:\ngrip both Earth, lift 15, carry them as one stack", (-1200, 560))
    note(a, (60, 120), "Climb feet stowed inside the footprint; extend 300\nonly with the lift ≤ 900 (interlock: 990 total)", (-1200, 200))
    a.set_xlim(-1230, 1260)
    a.set_ylim(-220, 1380)
    a.set_aspect("equal")
    a.axis("off")
    a.set_title("BR side view (front → right), capping a worst-case tower", fontsize=11, loc="left")

    a = a2
    box(a, -320, 0, 110, 650, fc="#f4f6f8", ec="k", lw=1.4)
    box(a, 210, 0, 110, 650, fc="#f4f6f8", ec="k", lw=1.4)
    box(a, -210, 0, 420, 183, fc="#f4f6f8", ec="k", lw=1.4)
    for x in (-310, 230):
        for y in (20, 480):
            box(a, x, y, 80, 150, fc=C_DARK, ec="k", z=3)
    box(a, -184, YC - 184, 368, 368, fc=C_EARTH, ec="k", alpha=0.55, z=2)
    box(a, -210, YC - 150, 14, 300, fc=C_DARK, ec="k", z=4)
    box(a, 196, YC - 150, 14, 300, fc=C_DARK, ec="k", z=4)
    box(a, -70, 70, 40, 28, fc=C_AL, ec="k", z=5)
    box(a, -90, 103, 80, 10, fc=C_AL, ec="k", z=5)
    box(a, -60, 113, 20, 570, fc=C_AL, ec="k", alpha=0.85, z=5)
    box(a, -208, YC - 64, 456, 124, fc=C_PRINT, ec="k", alpha=0.55, z=6)
    a.add_patch(Circle((0, YC), 255.4, fc="none", ec=C_RULE, ls="--", lw=1, zorder=6))
    box(a, -300, 20, 120, 160, fc=C_BALL, ec="k", z=7)                            # gripper stowed (empty)
    a.add_patch(Circle((-500, 100), BALL_R, fc="none", ec="#a8861c", ls="--", lw=1.4, zorder=7))
    box(a, -560, -35, 120, 30, ec="#a8861c", ls="--", lw=1.4, z=7)
    box(a, -560, 205, 120, 30, ec="#a8861c", ls="--", lw=1.4, z=7)
    a.annotate("", xy=(-400, 100), xytext=(-300, 100), arrowprops=dict(arrowstyle="->", color="#a8861c", lw=1.5), zorder=8)
    dim_h(a, 720, -320, 320, "640 wide")
    dim_h(a, -110, -610, 320, "930 with the gripper out (≤ 1,000)")
    note(a, (180, YC + 180), "Yaw sweep r 255.4 stays inside the chassis", (360, 780))
    note(a, (-240, 180), "Ball gripper stowed over the rear corner;\ndashed = swung out with the ball", (360, 150))
    note(a, (-50, 640), "Fixed reach beam; head slides 0–250", (360, 650))
    a.set_xlim(-640, 800)
    a.set_ylim(-170, 850)
    a.set_aspect("equal")
    a.axis("off")
    a.set_title("BR top view (front ↑), Earth stack in the pocket", fontsize=11, loc="left")
    fig.suptitle("B1 · BR (building robot, autonomous, ≤ 2 blocks): builds on L1 (+600), climbs 300 to L2, places the ball at +1,700",
                 fontsize=12, x=0.01, ha="left")
    fig.tight_layout()
    save(fig, "B1_BR_sketch.png")


# ═════════════════════════ B2 · transfer drawing ═════════════════════════
def outline(ax, x, y, w, h, color, ls="-", alpha=0.12, lw=1.8):
    box(ax, x, y, w, h, fc=color, ec="none", alpha=alpha, z=3)
    box(ax, x, y, w, h, ec=color, lw=lw, ls=ls, z=4)


def badge(ax, x, y, n, color, r=32):
    ax.add_patch(Circle((x, y), r, fc=color, ec="white", lw=1.5, zorder=11))
    ax.text(x, y, str(n), color="white", fontsize=10, weight="bold", ha="center", va="center", zorder=12)


def transfer_drawing():
    fig = plt.figure(figsize=(17, 9.6))
    a = fig.add_axes([0.0, 0.04, 0.50, 0.86])
    box(a, -350, -760, 1700, 760, fc="#e6e1d3", ec="none", z=0)
    a.text(500, -730, "Ramp (3,500 run) down to the ground: TR's only route", ha="center", fontsize=9, color="#555")
    box(a, 1000, -100, 900, 1300, fc="#efe9da", ec="none", z=0)
    a.text(1560, 1150, "L1 (+600)\nBR side", ha="center", va="top", fontsize=9, color="#555")
    box(a, -350, 1000, 1350, 200, fc="#e6e1d3", ec="none", z=0)
    a.text(330, 1100, "Stairs (four 150 rises)", ha="center", fontsize=9, color="#555", va="center")
    box(a, 0, 0, 1000, 1000, fc="#fbe3c3", ec="#a8692a", lw=2, z=1)
    a.text(15, 985, "Area H 1,000 × 1,000 at +600", fontsize=9.5, weight="bold", va="top", zorder=2)

    outline(a, 210, 120, 580, 650, C_TR)
    a.text(222, 132, "TR unload pose\n(steps 1, 3)", color=C_TR, fontsize=9, weight="bold", va="bottom", zorder=9)
    box(a, 500 - 184, 580 - 184, 368, 368, fc=C_EARTH, ec="k", alpha=0.8, z=5)
    box(a, 500 - 105, 580 - 105, 210, 210, fc=C_SKY, ec="k", ls="--", alpha=0.55, z=6)
    a.text(500, 580, "P", ha="center", va="center", fontsize=13, weight="bold", zorder=7)
    a.text(500, 420, "Earth pair, then Sky\non the same spot", ha="center", va="center", fontsize=8, zorder=7)
    outline(a, 210, -670, 580, 650, C_TR, ls="--", alpha=0.05)
    a.text(222, -40, "TR waits on the ramp,\nfront 20 outside H (step 2)", color=C_TR, fontsize=9, weight="bold", va="top", zorder=9)
    a.annotate("", xy=(650, -30), xytext=(650, 110), arrowprops=dict(arrowstyle="->", color=C_TR, lw=2), zorder=10)
    outline(a, 500 + YC - 650, 580 - 320, 650, 640, C_BR, ls="-.", alpha=0.08)
    a.text(500 + YC - 12, 580 + 308, "BR straddle pose\n(steps 2, 4)", color=C_BR, fontsize=9, weight="bold", ha="right", va="top", zorder=9)
    box(a, 500 + YC - 183, 260, 183, 640, ec=C_BR, ls=":", lw=1.2, z=4)
    a.annotate("", xy=(1350, 580), xytext=(500 + YC + 10, 580), arrowprops=dict(arrowstyle="->", color=C_BR, lw=2), zorder=10)
    a.text(1360, 610, "to the L1 tower spot", color=C_BR, fontsize=9, ha="left")
    badge(a, 740, 720, 1, C_TR)
    badge(a, 800, 330, 2, C_BR)
    badge(a, 270, 720, 3, C_TR)
    badge(a, 800, 760, 4, C_BR)
    a.set_xlim(-360, 1910)
    a.set_ylim(-770, 1210)
    a.set_aspect("equal")
    a.axis("off")
    a.set_title("Trips 1 and 2 (plan view, mm; orientation schematic)", fontsize=11, loc="left")

    t = fig.add_axes([0.51, 0.50, 0.48, 0.40])
    t.axis("off")
    steps = [
        ("1", C_TR, "TR climbs the ramp, stops in the unload pose, sets both Earth on spot P (lower clamp\n"
                    "down 30, both pairs open) and reverses onto the ramp. The Sky stays on the rear shuttle."),
        ("2", C_BR, "BR drives in from L1 and straddles P (420 pocket on a 368 cube = 26 per side), clamps\n"
                    "both Earth, lifts 15 and leaves for the tower. BR now holds 2 blocks, its limit."),
        ("3", C_TR, "Only after BR has left H: TR returns to the same pose, runs the shuttle forward through\n"
                    "the empty bay, lowers the Sky onto P, opens the side arms and starts the next trip."),
        ("4", C_BR, "BR returns to the same straddle pose. Camera reads the colour face, BR chooses the\n"
                    "yaw so that face is not under a pad, rolls it up after lift-off, caps the tower."),
    ]
    y = 0.98
    for n, c, txt in steps:
        t.add_patch(Circle((0.022, y - 0.04), 0.02, transform=t.transAxes, fc=c, ec="none"))
        t.text(0.022, y - 0.04, n, transform=t.transAxes, color="white", ha="center", va="center", fontsize=10, weight="bold")
        t.text(0.055, y, txt, transform=t.transAxes, va="top", fontsize=9.5)
        y -= 0.25

    # ball handover: TR side view, BR end view (BR stands across TR's front)
    b = fig.add_axes([0.53, 0.03, 0.45, 0.42])
    b.axhline(0, color="#777", lw=1)
    tr_side(b, 0, 0, facing=1, earth=False, sky=False, shuttle="handover", arm_z=135, ball_z=554)
    bc = 650 + 500                                    # BR centreline: ball centre 500 to BR's left
    box(b, bc - 320, 60, 640, 100, ec=C_BR, lw=1.6)
    for xw in (bc - 310, bc + 230):
        box(b, xw, 0, 80, 152, fc=C_DARK, ec="k", z=6)
    box(b, bc - 70, 160, 40, 530, fc=C_AL, ec="k", z=5)
    box(b, bc - 90, 554 + 100 - 180, 80, 180, fc=C_AL, ec="k", z=5)
    b.plot([bc - 90, 650 + 40], [584 + 15, 584 + 15], color=C_BR, lw=4, solid_capstyle="round", zorder=6)
    box(b, 650 - 30, 554 - 30, 60, 90, fc="none", ec=C_BR, lw=1.6, z=8)
    b.annotate("", xy=(905, 540), xytext=(905, 480), arrowprops=dict(arrowstyle="->", color=C_BR, lw=2), zorder=9)
    b.text(925, 510, "+20", color=C_BR, fontsize=9, va="center")
    b.text(325, 250, "TR", color=C_TR, fontsize=11, weight="bold", ha="center")
    b.text(bc + 170, 250, "BR (end view)", color=C_BR, fontsize=11, weight="bold", ha="center")
    b.text(0, 1270,
           "Trip 3: ball only. Both towers qualified, no blocks on either robot.\n"
           "a  TR runs the shuttle to its front stop: the Ø210 ball sits half outside TR, held from above by the claw.\n"
           "b  BR stands across TR's front, closes its swung-out gripper on the ball's equator (fingers at 90° to\n"
           "    TR's claw fingers) and lifts 20: the load switch closes and BR's LED turns green.\n"
           "c  The TR operator sees the LED, opens the claw and backs away. No robot-to-robot comms.\n"
           "d  BR swings the gripper in, parks the lift low, locks yaw at 0, drives to the L2 step and climbs.",
           fontsize=9, va="top")
    b.set_xlim(-30, 1520)
    b.set_ylim(-30, 1290)
    b.set_aspect("equal")
    b.axis("off")
    b.set_title("Ball handover in H: BR supports before TR releases", fontsize=11, loc="left")
    fig.suptitle("B2 · Shared transfer drawing, area H (+600)", fontsize=13, x=0.01, y=0.95, ha="left")
    save(fig, "B2_transfer_H.png")


if __name__ == "__main__":
    field_elevation()
    tr_sketch()
    br_sketch()
    transfer_drawing()
    print("written to", OUT)
