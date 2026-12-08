#!/usr/bin/env python3
"""
Generates Color Fill Bundle 8: Outer Space & Sci-Fi Explorers (Part 1 — 50 Truly Unique Drawings).

Every single one of the 50 cosmic drawings (b8_001 .. b8_050) has its own bespoke,
distinct vector composition (zero recycled templates or label-only clones),
100% compatible with BundleOneDrawingEngine.kt.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_sea_creatures_part1 import (
    W,
    H,
    RAW_BASE,
    oval,
    rrect,
    poly,
    line,
    arc,
    rot_oval,
    rot_oval_pts,
    smooth_poly,
    catmull_open,
    ribbon_pts,
    eye,
    star_pts,
    reg_poly,
    render_png,
)


def bg_stars(coords):
    """Tiny four-point & five-point background stars for cosmic balance."""
    out = []
    for x, y, r in coords:
        out.append(poly(star_pts(x, y, r, r * 0.42, 4, -90), fill="white", sw=5))
    return out


# ===========================================================================
# 01–10: ROCKETS & SPACECRAFT
# ===========================================================================

def draw_01_apollo_rocket():
    s = []
    s.extend(bg_stars([(95, 160, 22), (510, 145, 20), (85, 520, 18), (520, 480, 22)]))
    # Exhaust flame plume
    s.append(smooth_poly([(245, 560), (225, 650), (265, 630), (300, 735), (335, 630), (375, 650), (355, 560)]))
    s.append(smooth_poly([(272, 560), (268, 615), (300, 675), (332, 615), (328, 560)]))
    # Sweeping fins
    s.append(smooth_poly([(215, 420), (125, 535), (140, 585), (218, 535)]))
    s.append(smooth_poly([(385, 420), (475, 535), (460, 585), (382, 535)]))
    # Nozzle
    s.append(poly([(255, 535), (345, 535), (362, 570), (238, 570)]))
    # Main tapered rocket fuselage
    s.append(smooth_poly([(300, 78), (368, 195), (388, 365), (372, 538), (228, 538), (212, 365), (232, 195)]))
    # Nose cone stripe & stage bands
    s.append(line(232, 196, 368, 196, sw=8))
    s.append(line(215, 425, 385, 425, sw=8))
    s.append(line(222, 485, 378, 485, sw=8))
    # Center stabilizer fin
    s.append(poly([(290, 445), (310, 445), (316, 568), (284, 568)]))
    # Round porthole window
    s.append(oval(300, 305, 54, 54))
    s.append(oval(300, 305, 36, 36))
    s.append(arc(294, 298, 22, 22, 200, 85, sw=6))
    return s


def draw_02_space_shuttle():
    s = []
    s.extend(bg_stars([(90, 140, 20), (515, 165, 22), (500, 650, 18)]))
    # Delta wings
    s.append(poly([(242, 300), (62, 515), (62, 575), (232, 558), (242, 520)]))
    s.append(poly([(358, 300), (538, 515), (538, 575), (368, 558), (358, 520)]))
    # Wing flap lines
    s.append(line(75, 542, 225, 530, sw=7))
    s.append(line(525, 542, 375, 530, sw=7))
    # Rear engines (3 bells)
    s.append(poly([(245, 575), (280, 575), (288, 622), (237, 622)]))
    s.append(poly([(320, 575), (355, 575), (363, 622), (312, 622)]))
    s.append(poly([(282, 590), (318, 590), (326, 638), (274, 638)]))
    # Exhaust puffs
    s.append(oval(262, 658, 20, 32))
    s.append(oval(338, 658, 20, 32))
    s.append(oval(300, 682, 24, 38))
    # Main orbiter fuselage
    s.append(smooth_poly([(300, 88), (352, 160), (365, 310), (365, 578), (235, 578), (235, 310), (248, 160)]))
    # Nose thermal cap
    s.append(arc(300, 148, 42, 22, 0, 180, sw=7))
    # Cockpit windshield windows
    s.append(poly([(260, 208), (296, 188), (296, 226), (255, 232)]))
    s.append(poly([(340, 208), (304, 188), (304, 226), (345, 232)]))
    # Cargo bay doors
    s.append(rrect(256, 280, 88, 205, 10))
    s.append(line(300, 280, 300, 485, sw=7))
    # Vertical tail stabilizer fin
    s.append(poly([(288, 465), (312, 465), (318, 608), (282, 608)]))
    return s


def draw_03_heavy_twin_booster():
    s = []
    s.extend(bg_stars([(82, 145, 18), (522, 160, 22)]))
    # Three flame plumes
    for bx in (170, 300, 430):
        s.append(smooth_poly([(bx - 28, 595), (bx - 36, 665), (bx, 730), (bx + 36, 665), (bx + 28, 595)]))
    # Connecting struts
    s.append(rrect(210, 315, 180, 24, 6))
    s.append(rrect(210, 495, 180, 24, 6))
    # Left & right side solid boosters
    for bx in (170, 430):
        s.append(poly([(bx - 34, 572), (bx + 34, 572), (bx + 42, 600), (bx - 42, 600)]))
        s.append(poly([(bx, 188), (bx + 38, 258), (bx + 38, 574), (bx - 38, 574), (bx - 38, 258)]))
        s.append(line(bx - 38, 258, bx + 38, 258, sw=7))
        s.append(line(bx - 38, 380, bx + 38, 380, sw=7))
        s.append(line(bx - 38, 495, bx + 38, 495, sw=7))
    # Central tall heavy rocket core
    s.append(poly([(255, 572), (345, 572), (358, 602), (242, 602)]))
    s.append(poly([(300, 75), (356, 178), (356, 574), (244, 574), (244, 178)]))
    s.append(line(244, 178, 356, 178, sw=8))
    s.append(line(244, 285, 356, 285, sw=7))
    s.append(oval(300, 232, 26, 26))
    s.append(rrect(272, 345, 56, 125, 10))
    return s


def draw_04_retro_finned_rocket():
    s = []
    s.extend(bg_stars([(105, 175, 22), (495, 195, 20), (110, 620, 18)]))
    # Spire needle on nose
    s.append(line(300, 68, 300, 148, sw=8))
    s.append(oval(300, 68, 16, 16))
    # Wide retro curved legs with ball feet
    s.append(smooth_poly([(212, 415), (128, 520), (116, 650), (168, 645), (195, 540), (235, 495)]))
    s.append(smooth_poly([(388, 415), (472, 520), (484, 650), (432, 645), (405, 540), (365, 495)]))
    s.append(oval(142, 668, 28, 24))
    s.append(oval(458, 668, 28, 24))
    # Teardrop bulbous fuselage
    s.append(smooth_poly([(300, 132), (382, 235), (412, 375), (380, 515), (332, 588), (268, 588), (220, 515), (188, 375), (218, 235)]))
    # Center leg & foot
    s.append(rrect(286, 515, 28, 138, 10))
    s.append(oval(300, 668, 28, 24))
    # Decorative retro bands
    s.append(arc(300, 245, 84, 24, 0, 180, sw=7))
    s.append(arc(300, 485, 102, 24, 0, 180, sw=7))
    # Triple vertical portholes
    for py in (295, 368, 440):
        s.append(oval(300, py, 28, 28))
        s.append(oval(300, py, 16, 16))
    return s


def draw_05_lunar_lander():
    s = []
    # Lunar horizon hill
    s.append(arc(300, 920, 480, 260, 200, 140, sw=8))
    s.append(oval(145, 708, 46, 16))
    s.append(oval(445, 718, 58, 20))
    # 4 spider landing legs + footpads
    s.append(line(185, 485, 108, 648, sw=10))
    s.append(line(225, 530, 145, 595, sw=8))
    s.append(oval(104, 658, 36, 14))
    s.append(line(415, 485, 492, 648, sw=10))
    s.append(line(375, 530, 455, 595, sw=8))
    s.append(oval(496, 658, 36, 14))
    s.append(line(265, 540, 245, 676, sw=9))
    s.append(oval(245, 686, 32, 12))
    s.append(line(335, 540, 355, 676, sw=9))
    s.append(oval(355, 686, 32, 12))
    # Descent engine bell
    s.append(poly([(268, 540), (332, 540), (348, 596), (252, 596)]))
    # Rectangular descent stage
    s.append(poly([(178, 425), (422, 425), (445, 542), (155, 542)]))
    s.append(line(245, 425, 245, 542, sw=7))
    s.append(line(355, 425, 355, 542, sw=7))
    # Ladder down front
    for ly in (455, 482, 510):
        s.append(line(278, ly, 322, ly, sw=6))
    s.append(line(278, 428, 278, 538, sw=6))
    s.append(line(322, 428, 322, 538, sw=6))
    # Octagonal ascent cabin
    s.append(poly([(215, 212), (385, 212), (432, 275), (416, 425), (184, 425), (168, 275)]))
    # Triangular cockpit windows
    s.append(poly([(224, 265), (288, 265), (274, 330), (218, 315)]))
    s.append(poly([(376, 265), (312, 265), (326, 330), (382, 315)]))
    # Hatch square
    s.append(rrect(268, 348, 64, 68, 8))
    # Top radar dish + antennas
    s.append(line(300, 212, 300, 145, sw=8))
    s.append(arc(300, 130, 56, 36, 15, 150, sw=8))
    s.append(oval(300, 122, 12, 12))
    s.append(line(235, 212, 195, 142, sw=6))
    s.append(oval(192, 138, 10, 10))
    return s


def draw_06_mars_rover():
    s = []
    # Martian ground & distant mesa
    s.append(poly([(35, 650), (145, 625), (310, 645), (485, 620), (565, 648), (565, 725), (35, 725)]))
    s.append(poly([(45, 495), (95, 415), (195, 415), (235, 495)]))
    # Rocker-bogie suspension struts
    s.append(line(150, 588, 240, 492, sw=10))
    s.append(line(240, 492, 300, 588, sw=10))
    s.append(line(300, 588, 390, 492, sw=10))
    s.append(line(390, 492, 468, 588, sw=10))
    # 3 big treaded wheels visible on side
    for wx in (150, 300, 468):
        s.append(oval(wx, 592, 54, 54))
        s.append(oval(wx, 592, 26, 26))
        for ang in range(0, 360, 60):
            r = math.radians(ang)
            s.append(line(wx + 26 * math.cos(r), 592 + 26 * math.sin(r), wx + 54 * math.cos(r), 592 + 54 * math.sin(r), sw=6))
    # Main rover chassis body
    s.append(rrect(168, 395, 272, 108, 20))
    s.append(rrect(192, 418, 110, 62, 10))
    s.append(rrect(322, 418, 96, 62, 10))
    # Solar panel deck on top
    s.append(poly([(140, 372), (468, 372), (446, 398), (162, 398)]))
    # Robotic sampling arm on left
    s.append(line(172, 442, 92, 458, sw=10))
    s.append(line(92, 458, 78, 535, sw=10))
    s.append(oval(92, 458, 14, 14))
    s.append(arc(78, 558, 24, 24, 200, 140, sw=8))
    # Tall camera mast & twin eye-cameras
    s.append(rrect(352, 232, 28, 142, 8))
    s.append(rrect(300, 152, 134, 86, 20))
    s.append(oval(338, 195, 24, 24))
    s.append(oval(338, 195, 10, 10))
    s.append(oval(398, 195, 20, 20))
    s.append(oval(398, 195, 8, 8))
    # Dish antenna at rear
    s.append(line(208, 372, 178, 298, sw=8))
    s.append(rot_oval(162, 275, 44, 18, -32))
    return s


def draw_07_space_capsule_parachute():
    s = []
    # Three billowing parachutes
    chutes = [(155, 205), (300, 165), (445, 205)]
    for cx, cy in chutes:
        # Shroud cords down to capsule apex
        s.append(line(cx - 72, cy + 12, 300, 448, sw=5))
        s.append(line(cx + 72, cy + 12, 300, 448, sw=5))
        s.append(line(cx, cy + 15, 300, 448, sw=5))
        # Parachute dome canopy
        s.append(smooth_poly([(cx - 82, cy + 12), (cx - 64, cy - 54), (cx, cy - 82), (cx + 64, cy - 54), (cx + 82, cy + 12), (cx + 42, cy - 2), (cx, cy + 10), (cx - 42, cy - 2)]))
        # Canopy rib seams
        s.append(line(cx, cy - 80, cx, cy + 8, sw=6))
        s.append(line(cx - 38, cy - 66, cx - 42, cy - 2, sw=6))
        s.append(line(cx + 38, cy - 66, cx + 42, cy - 2, sw=6))
    # Capsule docking collar
    s.append(rrect(264, 440, 72, 36, 8))
    # Conical command module body
    s.append(poly([(256, 474), (344, 474), (442, 640), (158, 640)]))
    # Curved heat shield base
    s.append(smooth_poly([(156, 640), (300, 686), (444, 640), (425, 672), (300, 710), (175, 672)]))
    # Capsule hatch & round windows
    s.append(rrect(266, 526, 68, 86, 12))
    s.append(oval(222, 560, 22, 22))
    s.append(oval(378, 560, 22, 22))
    return s


def draw_08_solar_sail_craft():
    s = []
    s.extend(bg_stars([(90, 120, 20), (510, 125, 22), (90, 680, 18), (515, 675, 20)]))
    # 4 triangular gossamer solar sail quadrants
    s.append(poly([(300, 115), (495, 365), (300, 365)]))
    s.append(poly([(300, 115), (105, 365), (300, 365)]))
    s.append(poly([(300, 655), (495, 395), (300, 395)]))
    s.append(poly([(300, 655), (105, 395), (300, 395)]))
    # Reflective seam lines across each sail quadrant
    for frac in (0.35, 0.65):
        s.append(line(300, 115 + 250 * frac, 300 + 195 * frac, 365, sw=5))
        s.append(line(300, 115 + 250 * frac, 300 - 195 * frac, 365, sw=5))
        s.append(line(300, 655 - 260 * frac, 300 + 195 * frac, 395, sw=5))
        s.append(line(300, 655 - 260 * frac, 300 - 195 * frac, 395, sw=5))
    # Cross booms
    s.append(line(300, 88, 300, 682, sw=9))
    s.append(line(76, 380, 524, 380, sw=9))
    for bx, by in ((300, 88), (300, 682), (76, 380), (524, 380)):
        s.append(oval(bx, by, 14, 14))
    # Central hexagonal spacecraft core
    s.append(poly(reg_poly(300, 380, 62, 6, -30)))
    s.append(oval(300, 380, 30, 30))
    return s


def draw_09_ion_starfighter():
    s = []
    s.extend(bg_stars([(90, 150, 20), (510, 150, 20), (300, 715, 22)]))
    # 4 X-style diagonal wings
    s.append(poly([(250, 345), (72, 235), (62, 285), (242, 415)]))
    s.append(poly([(350, 345), (528, 235), (538, 285), (358, 415)]))
    s.append(poly([(245, 425), (76, 565), (92, 612), (255, 488)]))
    s.append(poly([(355, 425), (524, 565), (508, 612), (345, 488)]))
    # Wingtip twin laser cannons
    for cx, cy in ((66, 252), (534, 252), (82, 585), (518, 585)):
        s.append(rrect(cx - 10, cy - 68, 20, 96, 6))
        s.append(oval(cx, cy - 72, 10, 10))
    # Engine intake turbines beside fuselage
    for ex, ey in ((218, 395), (382, 395), (222, 465), (378, 465)):
        s.append(oval(ex, ey, 26, 26))
        s.append(oval(ex, ey, 12, 12))
    # Sleek needle fuselage
    s.append(poly([(300, 82), (344, 290), (356, 558), (326, 608), (274, 608), (244, 558), (256, 290)]))
    # Nose striping
    s.append(line(276, 196, 324, 196, sw=7))
    s.append(line(266, 245, 334, 245, sw=7))
    # Canopy bubble cockpit
    s.append(oval(300, 368, 34, 72))
    s.append(line(268, 358, 332, 358, sw=6))
    s.append(line(274, 405, 326, 405, sw=6))
    return s


def draw_10_voyager_probe():
    s = []
    s.extend(bg_stars([(95, 130, 20), (505, 640, 22), (110, 670, 18)]))
    # Long magnetometer lattice boom to bottom-right
    s.append(line(335, 445, 530, 625, sw=8))
    s.append(line(315, 468, 508, 646, sw=8))
    for k in range(5):
        t = (k + 1) / 6.0
        s.append(line(335 + 195 * t, 445 + 180 * t, 315 + 193 * t, 468 + 178 * t, sw=6))
    s.append(oval(526, 642, 18, 18))
    # RTG power arm to bottom-left
    s.append(line(255, 448, 118, 575, sw=10))
    s.append(rot_oval(118, 575, 48, 20, -42))
    s.append(rot_oval(162, 535, 42, 18, -42))
    # Whip antennae
    s.append(line(310, 445, 485, 365, sw=6))
    s.append(line(295, 465, 225, 685, sw=6))
    # Decagonal probe body bus
    s.append(poly(reg_poly(295, 435, 74, 10, 0)))
    s.append(oval(295, 435, 32, 32))
    # Giant parabolic high-gain dish on top
    s.append(rot_oval(300, 248, 188, 92, -14))
    s.append(rot_oval(300, 248, 136, 62, -14))
    # Dish tripod & feed receiver
    s.append(line(180, 275, 272, 118, sw=7))
    s.append(line(420, 218, 272, 118, sw=7))
    s.append(line(305, 305, 272, 118, sw=7))
    s.append(oval(272, 118, 24, 24))
    return s


# ===========================================================================
# 11–20: PLANETS & MOONS
# ===========================================================================

def draw_11_ringed_saturn():
    s = []
    s.extend(bg_stars([(100, 150, 22), (495, 165, 24), (115, 640, 20), (485, 650, 18)]))
    # Back half of Saturn rings (tilted -20 deg)
    s.append(rot_oval(300, 405, 255, 76, -18))
    s.append(rot_oval(300, 405, 212, 56, -18))
    # Gas giant body
    s.append(oval(300, 405, 146, 142))
    # Cloud bands
    s.append(arc(300, 345, 132, 34, 15, 150, sw=7))
    s.append(arc(300, 392, 145, 36, 10, 160, sw=7))
    s.append(arc(300, 442, 138, 34, 15, 150, sw=7))
    # Front half of ring overlapping planet
    front_outer = []
    front_inner = []
    rad = math.radians(-18)
    ca, sa = math.cos(rad), math.sin(rad)
    for i in range(17):
        th = math.radians(-10 + i * 12.5)
        lx, ly = 255 * math.cos(th), 76 * math.sin(th)
        front_outer.append((300 + lx * ca - ly * sa, 405 + lx * sa + ly * ca))
    for i in range(16, -1, -1):
        th = math.radians(-10 + i * 12.5)
        lx, ly = 186 * math.cos(th), 48 * math.sin(th)
        front_inner.append((300 + lx * ca - ly * sa, 405 + lx * sa + ly * ca))
    s.append(poly(front_outer + front_inner))
    # Tiny Titan moon nearby
    s.append(oval(475, 245, 34, 34))
    s.append(oval(465, 238, 9, 9))
    return s


def draw_12_crescent_moon():
    s = []
    s.extend(bg_stars([(125, 165, 24), (495, 190, 22), (485, 595, 20), (140, 645, 18)]))
    # Crescent moon body
    outer = []
    for i in range(19):
        th = math.radians(-68 + i * (296.0 / 18))
        outer.append((305 + 195 * math.cos(th), 415 + 195 * math.sin(th)))
    inner = []
    for i in range(18, -1, -1):
        th = math.radians(-58 + i * (276.0 / 18))
        inner.append((388 + 150 * math.cos(th), 405 + 150 * math.sin(th)))
    s.append(poly(outer + inner))
    # Nightcap on top horn
    s.append(smooth_poly([(270, 230), (320, 130), (415, 128), (432, 188), (376, 178), (355, 238)]))
    s.append(oval(436, 195, 22, 22))
    # Dangling star from moon tip
    s.append(line(382, 220, 382, 342, sw=6))
    s.append(poly(star_pts(382, 372, 42, 18, 5, -90)))
    # Cute craters & sleepy smile
    s.append(oval(188, 365, 24, 24))
    s.append(oval(195, 488, 30, 26))
    s.append(oval(262, 558, 18, 16))
    s.append(arc(255, 398, 22, 14, 195, 150, sw=7))
    s.append(arc(285, 445, 26, 16, 10, 145, sw=7))
    return s


def draw_13_swirly_jupiter():
    s = []
    s.extend(bg_stars([(90, 145, 20), (508, 170, 22), (96, 650, 18)]))
    # Big gas giant circle
    s.append(oval(300, 405, 196, 196))
    # Flowing storm band stripes
    for y_off, w_half in ((-125, 148), (-65, 184), (0, 196), (65, 184), (125, 148)):
        pts = []
        for i in range(13):
            x = 300 - w_half + (2 * w_half * i / 12.0)
            y = 405 + y_off + 14 * math.sin(i * 0.9)
            pts.append((x, y))
        for i in range(len(pts) - 1):
            s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=7))
    # Iconic Great Red Spot vortex
    s.append(rot_oval(358, 458, 62, 38, -8))
    s.append(rot_oval(358, 458, 36, 20, -8))
    s.append(oval(358, 458, 12, 8))
    # Two Galilean moons orbiting
    s.append(oval(104, 255, 32, 32))
    s.append(oval(98, 248, 9, 9))
    s.append(oval(498, 565, 26, 26))
    return s


def draw_14_tilted_uranus():
    s = []
    s.extend(bg_stars([(95, 165, 20), (505, 165, 22), (495, 655, 20)]))
    # Almost-vertical polar rings behind
    s.append(rot_oval(300, 405, 245, 68, 78))
    s.append(rot_oval(300, 405, 205, 50, 78))
    # Smooth ice-giant globe
    s.append(oval(300, 405, 152, 152))
    # Gentle polar bands
    s.append(arc(300, 405, 85, 145, -75, 150, sw=6))
    s.append(arc(300, 405, 42, 150, 105, 150, sw=6))
    # Front half of vertical ring
    front_o, front_i = [], []
    rad = math.radians(78)
    ca, sa = math.cos(rad), math.sin(rad)
    for i in range(17):
        th = math.radians(-10 + i * 12.5)
        lx, ly = 245 * math.cos(th), 68 * math.sin(th)
        front_o.append((300 + lx * ca - ly * sa, 405 + lx * sa + ly * ca))
    for i in range(16, -1, -1):
        th = math.radians(-10 + i * 12.5)
        lx, ly = 196 * math.cos(th), 46 * math.sin(th)
        front_i.append((300 + lx * ca - ly * sa, 405 + lx * sa + ly * ca))
    s.append(poly(front_o + front_i))
    # Cute sparkle moons
    s.append(oval(115, 465, 24, 24))
    s.append(oval(490, 325, 20, 20))
    return s


def draw_15_earth_from_orbit():
    s = []
    s.extend(bg_stars([(90, 140, 20), (508, 150, 24), (505, 655, 20), (100, 660, 18)]))
    # Orbital satellite ring path
    s.append(arc(300, 405, 248, 108, 165, 210, sw=6))
    # Earth sphere
    s.append(oval(300, 405, 186, 186))
    # Continents (Americas & Africa/Eurasia shapes)
    s.append(smooth_poly([(176, 308), (225, 272), (275, 295), (262, 355), (218, 382), (255, 435), (242, 512), (204, 526), (178, 455), (154, 382)]))
    s.append(smooth_poly([(332, 274), (402, 278), (442, 338), (415, 392), (438, 442), (392, 515), (344, 492), (336, 420), (312, 356)]))
    # Swirling fluffy clouds over ocean
    s.append(rrect(246, 368, 92, 28, 14))
    s.append(rrect(322, 488, 86, 24, 12))
    # Small cratered Moon in upper right
    s.append(oval(492, 248, 42, 42))
    s.append(oval(482, 238, 11, 11))
    s.append(oval(504, 260, 8, 8))
    return s


def draw_16_dusty_mars():
    s = []
    s.extend(bg_stars([(96, 145, 20), (500, 145, 22), (104, 655, 18)]))
    # Planet sphere
    s.append(oval(300, 415, 186, 186))
    # Polar ice cap at top
    s.append(smooth_poly([(206, 255), (255, 236), (300, 229), (345, 236), (394, 255), (355, 276), (300, 266), (245, 276)]))
    # Giant Olympus Mons shield volcano dome
    s.append(smooth_poly([(178, 418), (235, 342), (272, 342), (328, 418), (252, 430)]))
    s.append(oval(253, 346, 22, 10))
    # Valles Marineris canyon scar
    s.append(poly([(285, 468), (355, 450), (438, 474), (412, 498), (345, 482), (288, 492)]))
    # Dust craters
    s.append(oval(205, 510, 28, 22))
    s.append(oval(385, 355, 24, 20))
    s.append(oval(315, 548, 22, 16))
    # Potato moons Phobos & Deimos
    s.append(smooth_poly([(94, 245), (125, 230), (146, 252), (132, 282), (98, 276)]))
    s.append(smooth_poly([(478, 562), (508, 552), (522, 578), (496, 598), (472, 584)]))
    return s


def draw_17_binary_planets():
    s = []
    s.extend(bg_stars([(95, 140, 20), (505, 145, 22), (300, 128, 18), (300, 682, 20)]))
    # Figure-8 infinity orbit tracks connecting the two worlds
    s.append(oval(205, 395, 148, 168, fill="none", sw=6))
    s.append(oval(395, 425, 148, 168, fill="none", sw=6))
    # Left ringed twin planet
    s.append(rot_oval(195, 365, 138, 42, -24))
    s.append(oval(195, 365, 92, 92))
    s.append(arc(195, 365, 86, 28, 15, 150, sw=6))
    s.append(oval(172, 336, 18, 16))
    # Right cratered twin planet
    s.append(oval(408, 452, 108, 108))
    s.append(oval(372, 422, 26, 22))
    s.append(oval(442, 476, 30, 24))
    s.append(oval(398, 512, 18, 16))
    # Tiny shared moonlet between them
    s.append(oval(300, 405, 22, 22))
    return s


def draw_18_windy_neptune():
    s = []
    s.extend(bg_stars([(90, 155, 20), (510, 155, 22), (105, 650, 20), (495, 645, 18)]))
    # Planet sphere
    s.append(oval(300, 415, 184, 184))
    # Sweeping supersonic wind ribbons wrapping around
    s.append(poly(ribbon_pts([(118, 352), (215, 326), (330, 355), (468, 336)], [10, 16, 14, 8])))
    s.append(poly(ribbon_pts([(122, 478), (235, 502), (355, 470), (472, 488)], [9, 15, 14, 8])))
    # Great Dark Spot oval
    s.append(rot_oval(245, 415, 56, 34, 6))
    s.append(rot_oval(245, 415, 30, 16, 6))
    # Floating tiny trident star crown above planet
    s.append(line(300, 130, 300, 215, sw=8))
    s.append(arc(300, 155, 44, 34, 0, 180, sw=8))
    s.append(line(256, 128, 256, 160, sw=8))
    s.append(line(344, 128, 344, 160, sw=8))
    return s


def draw_19_smiling_sun():
    s = []
    # Alternating long & short triangular solar flare rays
    for i in range(16):
        ang = math.radians(i * 22.5)
        r_tip = 266 if i % 2 == 0 else 224
        a1 = ang - math.radians(9)
        a2 = ang + math.radians(9)
        s.append(poly([
            (300 + 162 * math.cos(a1), 405 + 162 * math.sin(a1)),
            (300 + r_tip * math.cos(ang), 405 + r_tip * math.sin(ang)),
            (300 + 162 * math.cos(a2), 405 + 162 * math.sin(a2)),
        ]))
    # Sun photosphere disc
    s.append(oval(300, 405, 166, 166))
    # Inner decorative corona ring
    s.append(oval(300, 405, 136, 136, fill="none", sw=6))
    # Friendly smiling sun face
    s.extend(eye(246, 378, 22, 3, -1))
    s.extend(eye(354, 378, 22, -3, -1))
    s.append(oval(210, 420, 22, 14))
    s.append(oval(390, 420, 22, 14))
    s.append(arc(300, 415, 58, 44, 15, 150, sw=8))
    return s


def draw_20_asteroid_belt():
    s = []
    # Curved orbital belt lines
    s.append(arc(300, 690, 420, 320, 200, 140, sw=5))
    s.append(arc(300, 820, 440, 320, 200, 140, sw=5))
    # 5 distinct craggy asteroids of varied shapes
    # Large center asteroid
    s.append(poly([(225, 325), (305, 285), (382, 320), (402, 402), (355, 472), (262, 480), (202, 418)]))
    s.append(oval(278, 365, 28, 22))
    s.append(oval(342, 415, 22, 18))
    s.append(oval(258, 435, 16, 14))
    # Upper-left potato rock
    s.append(poly([(85, 210), (145, 182), (202, 215), (188, 278), (118, 288), (74, 255)]))
    s.append(oval(136, 234, 18, 14))
    # Upper-right angular rock
    s.append(poly([(415, 178), (492, 162), (536, 212), (512, 276), (442, 268), (402, 225)]))
    s.append(oval(470, 216, 20, 16))
    # Lower-left jagged rock
    s.append(poly([(95, 520), (168, 495), (218, 545), (192, 612), (116, 616), (78, 568)]))
    s.append(oval(148, 558, 20, 16))
    # Lower-right tumbled rock
    s.append(poly([(392, 535), (468, 512), (528, 556), (506, 628), (425, 636), (378, 588)]))
    s.append(oval(452, 574, 22, 18))
    s.extend(bg_stars([(295, 155, 20), (305, 660, 20)]))
    return s


# ===========================================================================
# 21–30: ASTRONAUTS & SPACEWALKS
# ===========================================================================

def draw_21_astronaut_flag():
    s = []
    # Curved lunar ground with craters
    s.append(arc(300, 960, 460, 290, 200, 140, sw=8))
    s.append(oval(145, 712, 42, 15))
    s.append(oval(465, 705, 48, 16))
    # Flagpole + wavy flag planted on right
    s.append(line(426, 200, 426, 675, sw=8))
    s.append(oval(426, 194, 14, 14))
    s.append(smooth_poly([(426, 215), (485, 200), (545, 218), (545, 315), (485, 298), (426, 315)]))
    s.append(poly(star_pts(486, 258, 28, 12, 5, -90)))
    # Life-support backpack
    s.append(rrect(142, 345, 162, 182, 24))
    # Legs & bulky boots
    s.append(rrect(192, 515, 58, 132, 22))
    s.append(rrect(268, 515, 58, 132, 22))
    s.append(rrect(176, 622, 82, 48, 20))
    s.append(rrect(262, 622, 82, 48, 20))
    # Arms (right arm reaching to hold flagpole)
    s.append(rot_oval(162, 422, 28, 66, 22))
    s.append(rot_oval(358, 392, 68, 28, -14))
    s.append(oval(422, 378, 24, 24))
    s.append(oval(142, 476, 24, 24))
    # Spacesuit torso & chest control box
    s.append(rrect(182, 338, 154, 195, 38))
    s.append(rrect(218, 380, 82, 66, 12))
    s.append(oval(240, 405, 11, 11))
    s.append(oval(276, 405, 11, 11))
    s.append(rrect(232, 425, 54, 12, 6))
    # Large helmet & curved visor
    s.append(oval(258, 250, 92, 88))
    s.append(rrect(194, 206, 128, 86, 36))
    s.append(arc(225, 232, 24, 20, 180, 95, sw=6))
    return s


def draw_22_jetpack_spacewalker():
    s = []
    s.extend(bg_stars([(100, 145, 22), (500, 160, 20), (495, 620, 22)]))
    # Flowing safety tether cable
    pts = catmull_open([(545, 700), (455, 650), (425, 540), (315, 485)])
    for i in range(len(pts) - 1):
        s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=7))
    # Twin jetpack flames shooting down-left
    s.append(smooth_poly([(176, 428), (92, 505), (125, 530), (65, 595), (168, 535), (195, 472)]))
    # Twin jetpack cylinders on back
    s.append(rot_oval(205, 398, 42, 72, 34))
    # Diagonal flying legs
    s.append(rot_oval(238, 515, 30, 74, 38))
    s.append(rot_oval(305, 545, 30, 74, 24))
    s.append(rot_oval(195, 578, 34, 22, 38))
    s.append(rot_oval(282, 616, 34, 22, 24))
    # Torso tilted forward
    s.append(rot_oval(298, 392, 76, 98, 32))
    # Outstretched Superman flying arms
    s.append(rot_oval(398, 328, 72, 26, -34))
    s.append(oval(452, 288, 22, 22))
    s.append(rot_oval(276, 300, 68, 24, -46))
    # Helmet
    s.append(oval(355, 258, 78, 76))
    s.append(rot_oval(372, 252, 54, 42, -16))
    return s


def draw_23_astronaut_helmet_closeup():
    s = []
    s.extend(bg_stars([(92, 130, 20), (508, 130, 20)]))
    # Shoulders & metal locking collar ring
    s.append(smooth_poly([(110, 695), (150, 565), (450, 565), (490, 695)]))
    s.append(rrect(155, 525, 290, 62, 24))
    for cx in (200, 250, 300, 350, 400):
        s.append(oval(cx, 556, 10, 10))
    # Side headset comms & antenna
    s.append(rrect(76, 318, 48, 126, 18))
    s.append(rrect(476, 318, 48, 126, 18))
    s.append(line(500, 318, 500, 185, sw=8))
    s.append(oval(500, 178, 18, 18))
    # Giant outer helmet shell
    s.append(oval(300, 355, 200, 198))
    # Huge glossy visor reflecting a tiny ringed planet & stars!
    s.append(rrect(142, 228, 316, 228, 92))
    # Reflection inside visor: mini Saturn + crescent + stars
    s.append(rot_oval(345, 325, 68, 22, -20))
    s.append(oval(345, 325, 36, 36))
    s.append(poly(star_pts(222, 295, 26, 11, 5, -90)))
    s.append(poly(star_pts(245, 385, 18, 8, 4, -90)))
    s.append(arc(198, 282, 34, 34, 185, 80, sw=7))
    return s


def draw_24_space_dog():
    s = []
    s.extend(bg_stars([(90, 145, 20), (510, 145, 22)]))
    # Wagging space tail
    s.append(smooth_poly([(385, 520), (465, 475), (482, 515), (412, 568)]))
    # Dog spacesuit body & paws
    s.append(rrect(198, 425, 204, 175, 48))
    s.append(rrect(210, 565, 58, 95, 24))
    s.append(rrect(332, 565, 58, 95, 24))
    s.append(oval(239, 658, 36, 22))
    s.append(oval(361, 658, 36, 22))
    # Chest paw badge
    s.append(oval(300, 510, 28, 24))
    for px, py in ((276, 480), (300, 472), (324, 480)):
        s.append(oval(px, py, 10, 10))
    # Collar ring
    s.append(rrect(182, 405, 236, 42, 20))
    # Glass bubble helmet around dog head
    s.append(oval(300, 272, 152, 148))
    # Floppy dog ears inside helmet
    s.append(rot_oval(198, 295, 32, 68, 18))
    s.append(rot_oval(402, 295, 32, 68, -18))
    # Cute puppy head, snout, nose & happy tongue
    s.append(oval(300, 276, 86, 80))
    s.append(oval(300, 306, 46, 32))
    s.append(oval(300, 294, 18, 12, fill="#111111", sw=0))
    s.extend(eye(264, 256, 17, 2, -1))
    s.extend(eye(336, 256, 17, -2, -1))
    s.append(arc(284, 314, 16, 12, 0, 180, sw=6))
    s.append(arc(316, 314, 16, 12, 0, 180, sw=6))
    s.append(oval(300, 336, 14, 18))
    return s


def draw_25_space_cat():
    s = []
    s.extend(bg_stars([(96, 150, 22), (504, 150, 20)]))
    # Curled kitty tail out the back
    s.append(poly(ribbon_pts([(385, 565), (465, 540), (495, 455), (462, 412)], [16, 18, 16, 12])))
    # Spacesuit body & boots
    s.append(rrect(206, 430, 188, 170, 52))
    s.append(rrect(222, 568, 52, 92, 22))
    s.append(rrect(326, 568, 52, 92, 22))
    s.append(oval(248, 662, 32, 20))
    s.append(oval(352, 662, 32, 20))
    # Star chest emblem
    s.append(poly(star_pts(300, 512, 36, 16, 5, -90)))
    # Helmet collar
    s.append(rrect(188, 405, 224, 40, 18))
    # Fishbowl bubble helmet
    s.append(oval(300, 268, 150, 146))
    # Pointy cat ears inside bubble
    s.append(poly([(222, 232), (232, 162), (278, 206)]))
    s.append(poly([(378, 232), (368, 162), (322, 206)]))
    # Round kitten face
    s.append(oval(300, 282, 82, 72))
    s.extend(eye(266, 268, 18, 2, -1))
    s.extend(eye(334, 268, 18, -2, -1))
    s.append(poly([(290, 294), (310, 294), (300, 306)], fill="#111111", sw=0))
    s.append(arc(286, 312, 14, 10, 0, 180, sw=6))
    s.append(arc(314, 312, 14, 10, 0, 180, sw=6))
    # Whiskers
    for wy in (288, 304):
        s.append(line(185, wy - 4, 238, wy, sw=5))
        s.append(line(362, wy, 415, wy - 4, sw=5))
    return s


def draw_26_comet_rider():
    s = []
    s.extend(bg_stars([(105, 150, 22), (495, 165, 20), (110, 620, 18)]))
    # Blazing comet tail sweeping right
    s.append(smooth_poly([(180, 445), (345, 420), (545, 365), (478, 465), (548, 520), (370, 560), (185, 558)]))
    s.append(smooth_poly([(205, 472), (355, 458), (470, 435), (410, 512), (210, 530)]))
    # Round comet boulder head on left
    s.append(oval(172, 502, 76, 72))
    s.append(oval(146, 488, 18, 14))
    s.append(oval(192, 525, 14, 12))
    # Little astronaut riding atop the comet holding reins!
    s.append(rrect(225, 355, 92, 108, 26))
    s.append(rot_oval(245, 478, 26, 48, 24))
    s.append(rot_oval(325, 342, 58, 20, -42))  # Waving lasso/hand high!
    s.append(oval(364, 304, 18, 18))
    s.append(rot_oval(192, 395, 52, 20, 18))
    s.append(line(156, 415, 156, 448, sw=6))
    # Helmet
    s.append(oval(268, 290, 66, 64))
    s.append(rrect(222, 258, 86, 58, 26))
    return s


def draw_27_moon_bounce_astronaut():
    s = []
    # Lunar surface below with bounce motion arcs
    s.append(arc(300, 955, 450, 270, 200, 140, sw=8))
    s.append(oval(300, 710, 62, 18))
    s.append(arc(300, 635, 54, 24, 15, 150, sw=6))
    s.append(arc(300, 595, 76, 30, 15, 150, sw=6))
    # Joyful star-jumping astronaut high in the air!
    s.append(rrect(218, 280, 164, 152, 28))  # Backpack behind
    # Wide spread arms raised in celebration
    s.append(rot_oval(162, 275, 76, 26, 34))
    s.append(oval(105, 236, 24, 24))
    s.append(rot_oval(438, 275, 76, 26, -34))
    s.append(oval(495, 236, 24, 24))
    # Wide jumping legs
    s.append(rot_oval(222, 495, 30, 76, 28))
    s.append(rot_oval(378, 495, 30, 76, -28))
    s.append(rot_oval(182, 558, 38, 24, 28))
    s.append(rot_oval(418, 558, 38, 24, -28))
    # Torso
    s.append(rrect(236, 295, 128, 164, 34))
    s.append(rrect(264, 336, 72, 56, 12))
    # Helmet
    s.append(oval(300, 210, 82, 80))
    s.append(rrect(244, 172, 112, 74, 32))
    s.extend(bg_stars([(110, 130, 20), (490, 130, 20)]))
    return s


def draw_28_astronaut_boot_prints():
    s = []
    # Two ridged lunar bootprints in upper half
    for fx, fy, deg in ((185, 215, -18), (395, 275, -12)):
        s.append(rot_oval(fx, fy, 46, 86, deg))
        for ry in (-48, -24, 0, 24, 48):
            rad = math.radians(deg)
            x1 = fx - 34 * math.cos(rad) - ry * math.sin(rad)
            y1 = fy - 34 * math.sin(rad) + ry * math.cos(rad)
            x2 = fx + 34 * math.cos(rad) - ry * math.sin(rad)
            y2 = fy + 34 * math.sin(rad) + ry * math.cos(rad)
            s.append(line(x1, y1, x2, y2, sw=6))
    # Big heroic astronaut space boot stepping on bottom dust
    s.append(arc(300, 880, 440, 220, 200, 140, sw=7))
    # Ribbed shin cuff
    s.append(rrect(168, 388, 162, 168, 24))
    for cy in (428, 468, 508):
        s.append(line(168, cy, 330, cy, sw=7))
    # Curved heavy toe cap & foot body
    s.append(smooth_poly([(165, 535), (332, 535), (455, 578), (474, 650), (156, 650)]))
    # Chunky ridged lunar rubber tread sole
    s.append(rrect(144, 646, 338, 44, 14))
    for tx in range(178, 468, 44):
        s.append(line(tx, 646, tx, 690, sw=7))
    # Ankle buckle strap
    s.append(rrect(160, 526, 178, 34, 12))
    return s


def draw_29_astro_tree_dome():
    s = []
    s.extend(bg_stars([(90, 140, 20), (510, 140, 22), (96, 640, 18), (508, 635, 20)]))
    # Pedestal metallic base with control lights
    s.append(poly([(145, 565), (455, 565), (492, 655), (108, 655)]))
    s.append(rrect(175, 590, 250, 42, 14))
    for lx in (215, 265, 335, 385):
        s.append(oval(lx, 611, 12, 12))
    # Tall clear glass terrarium dome
    s.append(smooth_poly([(152, 565), (152, 305), (195, 195), (300, 152), (405, 195), (448, 305), (448, 565)]))
    # Soil mound inside dome
    s.append(smooth_poly([(164, 562), (225, 515), (300, 505), (375, 515), (436, 562)]))
    # Sprouting Earth tree trunk & branches
    s.append(poly([(280, 512), (288, 375), (312, 375), (320, 512)]))
    s.append(line(292, 415, 245, 372, sw=8))
    s.append(line(308, 405, 355, 362, sw=8))
    # Fluffy tree crown & floating leaves
    s.append(oval(300, 310, 74, 62))
    s.append(oval(238, 342, 52, 44))
    s.append(oval(362, 342, 52, 44))
    s.append(oval(300, 258, 54, 42))
    # Tiny glowing sun inside dome
    s.append(oval(385, 242, 22, 22))
    return s


def draw_30_space_bear():
    s = []
    s.extend(bg_stars([(96, 155, 20), (506, 155, 22)]))
    # Bear spacesuit torso, arms & chubby boots
    s.append(rot_oval(160, 472, 64, 30, -35))
    s.append(rot_oval(440, 442, 64, 30, 35))
    s.append(rrect(192, 422, 216, 186, 62))
    s.append(rrect(210, 582, 68, 92, 28))
    s.append(rrect(322, 582, 68, 92, 28))
    s.append(oval(244, 672, 44, 24))
    s.append(oval(356, 672, 44, 24))
    # Heart belly patch on suit
    s.append(oval(300, 516, 54, 46))
    # Collar
    s.append(rrect(185, 398, 230, 40, 18))
    # Round glass space helmet
    s.append(oval(300, 266, 152, 146))
    # Round bear ears inside helmet
    s.append(oval(222, 196, 36, 36))
    s.append(oval(222, 196, 18, 18))
    s.append(oval(378, 196, 36, 36))
    s.append(oval(378, 196, 18, 18))
    # Bear head & muzzle
    s.append(oval(300, 276, 92, 82))
    s.append(oval(300, 304, 44, 34))
    s.append(oval(300, 290, 18, 12, fill="#111111", sw=0))
    s.extend(eye(262, 256, 16, 2, -1))
    s.extend(eye(338, 256, 16, -2, -1))
    s.append(arc(300, 304, 22, 16, 15, 150, sw=6))
    return s


# ===========================================================================
# 31–40: FRIENDLY ALIENS
# ===========================================================================

def draw_31_three_eyed_martian():
    s = []
    s.extend(bg_stars([(96, 145, 20), (504, 150, 22)]))
    # Twin bobble antennae
    s.append(line(242, 208, 196, 122, sw=8))
    s.append(oval(192, 114, 24, 24))
    s.append(line(358, 208, 404, 122, sw=8))
    s.append(oval(408, 114, 24, 24))
    # Three-finger waving arms
    s.append(poly(ribbon_pts([(212, 435), (142, 392), (108, 326)], [18, 16, 14])))
    s.append(oval(94, 300, 12, 22))
    s.append(oval(112, 294, 12, 22))
    s.append(oval(130, 304, 12, 20))
    s.append(poly(ribbon_pts([(388, 435), (458, 472), (485, 536)], [18, 16, 14])))
    # Legs & alien boots
    s.append(rrect(236, 562, 44, 108, 18))
    s.append(rrect(320, 562, 44, 108, 18))
    s.append(oval(248, 672, 42, 24))
    s.append(oval(352, 672, 42, 24))
    # Pear-shaped body & belt
    s.append(smooth_poly([(242, 372), (358, 372), (402, 515), (372, 588), (228, 588), (198, 515)]))
    s.append(rrect(206, 488, 188, 32, 12))
    s.append(oval(300, 504, 24, 20))
    # Big pear-shaped alien head
    s.append(smooth_poly([(300, 182), (410, 228), (416, 322), (352, 386), (248, 386), (184, 322), (190, 228)]))
    # 3 big joyful eyes!
    s.extend(eye(242, 286, 26, 2, -1))
    s.extend(eye(300, 246, 28, 0, -1))
    s.extend(eye(358, 286, 26, -2, -1))
    s.append(arc(300, 326, 46, 28, 15, 150, sw=7))
    return s


def draw_32_jelly_blob_alien():
    s = []
    s.extend(bg_stars([(96, 150, 20), (506, 150, 20)]))
    # Two tall curving eye stalks
    s.append(poly(ribbon_pts([(250, 288), (228, 215), (210, 168)], [14, 12, 10])))
    s.append(poly(ribbon_pts([(350, 288), (372, 215), (390, 168)], [14, 12, 10])))
    s.extend(eye(208, 152, 34, 4, 0))
    s.extend(eye(392, 152, 34, -4, 0))
    # Scalloped gooey blob body
    s.append(smooth_poly([
        (300, 255), (415, 295), (455, 425), (495, 568), (465, 642),
        (405, 610), (358, 658), (300, 612), (242, 658), (195, 610),
        (135, 642), (105, 568), (145, 425), (185, 295),
    ]))
    # Floating bubbles inside translucent jelly body
    for bx, by, br in ((215, 470, 26), (378, 495, 32), (288, 545, 20), (345, 378, 18), (235, 385, 14)):
        s.append(oval(bx, by, br, br))
    # Happy wide grin
    s.append(arc(300, 375, 64, 38, 10, 160, sw=8))
    return s


def draw_33_tentacle_martian():
    s = []
    # 6 curling wavy tentacles
    tentacles = [
        [(235, 465), (148, 515), (96, 465), (76, 405)],
        [(252, 488), (178, 588), (112, 628), (85, 585)],
        [(278, 502), (245, 615), (208, 682), (182, 665)],
        [(322, 502), (355, 615), (392, 682), (418, 665)],
        [(348, 488), (422, 588), (488, 628), (515, 585)],
        [(365, 465), (452, 515), (504, 465), (524, 405)],
    ]
    for cl in tentacles:
        s.append(poly(ribbon_pts(cl, [24, 19, 14, 8])))
    # Star held in top-right tentacle
    s.append(poly(star_pts(522, 368, 36, 16, 5, -90)))
    # Giant bulbous brainy head
    s.append(smooth_poly([(300, 128), (432, 182), (448, 325), (392, 468), (208, 468), (152, 325), (168, 182)]))
    # Retro space goggles strap & big lenses
    s.append(rrect(154, 268, 292, 42, 14))
    s.append(oval(246, 290, 52, 52))
    s.append(oval(354, 290, 52, 52))
    s.extend(eye(246, 290, 32, 3, -1))
    s.extend(eye(354, 290, 32, -3, -1))
    # Brain ridges on forehead
    s.append(arc(262, 192, 36, 22, 195, 150, sw=6))
    s.append(arc(338, 192, 36, 22, 195, 150, sw=6))
    s.append(arc(300, 385, 42, 22, 15, 150, sw=7))
    return s


def draw_34_star_headed_alien():
    s = []
    # Flowing hero cape behind
    s.append(smooth_poly([(230, 412), (370, 412), (452, 625), (300, 595), (148, 625)]))
    # Springy zig-zag alien legs
    for lx in (255, 345):
        s.append(line(lx, 565, lx - 22, 598, sw=8))
        s.append(line(lx - 22, 598, lx + 22, 628, sw=8))
        s.append(line(lx + 22, 628, lx, 662, sw=8))
        s.append(oval(lx, 674, 34, 20))
    # Arms
    s.append(rot_oval(175, 465, 58, 22, 22))
    s.append(rot_oval(425, 465, 58, 22, -22))
    # Tunic torso
    s.append(poly([(236, 415), (364, 415), (382, 568), (218, 568)]))
    s.append(oval(300, 492, 30, 30))
    # Big 5-pointed star head!
    s.append(poly(star_pts(300, 276, 168, 86, 5, -90)))
    s.extend(eye(262, 265, 22, 2, -1))
    s.extend(eye(338, 265, 22, -2, -1))
    s.append(arc(300, 302, 38, 24, 15, 150, sw=7))
    return s


def draw_35_horned_moon_monster():
    s = []
    # Curved striped horns
    s.append(smooth_poly([(212, 225), (148, 168), (132, 108), (192, 138), (242, 198)]))
    s.append(smooth_poly([(388, 225), (452, 168), (468, 108), (408, 138), (358, 198)]))
    # Cute stubby feet & waving paws
    s.append(oval(228, 646, 54, 34))
    s.append(oval(372, 646, 54, 34))
    s.append(rot_oval(124, 415, 56, 30, 28))
    s.append(rot_oval(476, 415, 56, 30, -28))
    # Fluffy scalloped furry monster body
    pts = []
    n = 28
    for i in range(n):
        ang = 2 * math.pi * i / n
        r = 178 if i % 2 == 0 else 156
        pts.append((300 + r * 0.96 * math.cos(ang), 418 + r * 1.18 * math.sin(ang)))
    s.append(smooth_poly(pts, steps=3))
    # Big oval polka belly patch
    s.append(oval(300, 492, 106, 92))
    s.append(oval(265, 475, 18, 18))
    s.append(oval(338, 515, 22, 22))
    s.append(oval(318, 455, 14, 14))
    # Eyes + goofy single tooth smile
    s.extend(eye(246, 310, 26, 2, -1))
    s.extend(eye(354, 310, 26, -2, -1))
    s.append(arc(300, 348, 56, 32, 10, 160, sw=7))
    s.append(poly([(285, 376), (315, 376), (300, 404)]))
    return s


def draw_36_cosmic_jelly_ghost():
    s = []
    s.extend(bg_stars([(102, 155, 22), (498, 155, 22), (105, 625, 18), (495, 625, 18)]))
    # Floating halo ring above head
    s.append(oval(300, 142, 86, 26, fill="none", sw=8))
    # Trailing cosmic ribbon streamers
    s.append(poly(ribbon_pts([(218, 472), (188, 568), (225, 655), (200, 718)], [16, 14, 10, 6])))
    s.append(poly(ribbon_pts([(274, 488), (262, 588), (288, 668), (272, 725)], [16, 14, 10, 6])))
    s.append(poly(ribbon_pts([(326, 488), (338, 588), (312, 668), (328, 725)], [16, 14, 10, 6])))
    s.append(poly(ribbon_pts([(382, 472), (412, 568), (375, 655), (400, 718)], [16, 14, 10, 6])))
    # Bell-shaped glowing translucent alien dome
    s.append(smooth_poly([
        (300, 186), (425, 245), (455, 395), (432, 492),
        (368, 465), (300, 502), (232, 465), (168, 492),
        (145, 395), (175, 245),
    ]))
    # Star cheeks & big sparkling eyes
    s.extend(eye(244, 338, 28, 3, -1))
    s.extend(eye(356, 338, 28, -3, -1))
    s.append(poly(star_pts(198, 392, 22, 10, 5, -90)))
    s.append(poly(star_pts(402, 392, 22, 10, 5, -90)))
    s.append(arc(300, 385, 36, 22, 15, 150, sw=7))
    return s


def draw_37_cyclops_space_kid():
    s = []
    # Curly spring antenna on top
    pts = catmull_open([(300, 198), (282, 162), (318, 136), (294, 106)])
    for i in range(len(pts) - 1):
        s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=8))
    s.append(oval(294, 96, 18, 18))
    # Arms & chunky sneakers
    s.append(rot_oval(160, 445, 66, 24, 32))
    s.append(rot_oval(440, 445, 66, 24, -32))
    s.append(rrect(226, 558, 52, 86, 18))
    s.append(rrect(322, 558, 52, 86, 18))
    s.append(rrect(198, 628, 92, 46, 22))
    s.append(rrect(310, 628, 92, 46, 22))
    # Round striped alien overalls body
    s.append(oval(300, 465, 128, 125))
    s.append(line(184, 465, 416, 465, sw=7))
    s.append(line(195, 512, 405, 512, sw=7))
    s.append(rrect(256, 445, 88, 52, 12))
    # Round head with ONE giant friendly Cyclops eye!
    s.append(oval(300, 290, 128, 114))
    s.extend(eye(300, 272, 58, 4, -2))
    s.append(arc(300, 345, 48, 26, 15, 150, sw=7))
    return s


def draw_38_four_armed_scientist():
    s = []
    # 4 arms radiating out holding science props!
    # Top-left arm holding glowing Erlenmeyer flask
    s.append(poly(ribbon_pts([(228, 395), (146, 345), (112, 292)], [18, 15, 13])))
    s.append(poly([(96, 212), (124, 212), (124, 244), (150, 296), (70, 296), (96, 244)]))
    s.append(line(84, 272, 136, 272, sw=6))
    # Bottom-left arm holding wrench
    s.append(poly(ribbon_pts([(224, 462), (145, 495), (116, 545)], [18, 15, 13])))
    s.append(line(88, 518, 136, 588, sw=10))
    s.append(arc(84, 510, 22, 22, 60, 240, sw=7))
    # Top-right arm holding mini planet
    s.append(poly(ribbon_pts([(372, 395), (454, 345), (488, 292)], [18, 15, 13])))
    s.append(rot_oval(492, 246, 56, 16, -20))
    s.append(oval(492, 246, 30, 30))
    # Bottom-right arm holding clipboard
    s.append(poly(ribbon_pts([(376, 462), (455, 495), (486, 545)], [18, 15, 13])))
    s.append(rrect(460, 520, 64, 84, 10))
    s.append(line(476, 548, 508, 548, sw=5))
    s.append(line(476, 572, 508, 572, sw=5))
    # Legs
    s.append(rrect(245, 562, 42, 102, 16))
    s.append(rrect(313, 562, 42, 102, 16))
    s.append(oval(266, 668, 36, 20))
    s.append(oval(334, 668, 36, 20))
    # Lab coat torso
    s.append(poly([(230, 362), (370, 362), (396, 572), (204, 572)]))
    s.append(line(300, 362, 300, 572, sw=7))
    s.append(rrect(322, 422, 42, 36, 8))
    # Tall alien head with giant round spectacles
    s.append(oval(300, 255, 98, 118))
    s.append(oval(255, 255, 42, 42))
    s.append(oval(345, 255, 42, 42))
    s.append(line(297, 255, 303, 255, sw=8))
    s.extend(eye(255, 255, 18, 2, 0))
    s.extend(eye(345, 255, 18, -2, 0))
    s.append(arc(300, 318, 34, 18, 15, 150, sw=7))
    return s


def draw_39_crystal_crown_alien():
    s = []
    s.extend(bg_stars([(96, 150, 20), (506, 160, 22)]))
    # Glowing crystal staff on right
    s.append(line(466, 225, 466, 682, sw=9))
    s.append(poly([(466, 138), (504, 198), (466, 252), (428, 198)]))
    s.append(oval(466, 198, 18, 18))
    # Regal floating cloak robe
    s.append(smooth_poly([(228, 365), (372, 365), (438, 655), (362, 682), (300, 646), (238, 682), (162, 655)]))
    # Collar & diamond brooch
    s.append(poly([(228, 365), (300, 425), (372, 365), (355, 398), (300, 462), (245, 398)]))
    s.append(poly([(300, 425), (326, 462), (300, 500), (274, 462)]))
    # Arms reaching to staff
    s.append(rot_oval(412, 435, 58, 22, -16))
    s.append(rot_oval(192, 455, 56, 22, 32))
    # Faceted crystal crown spikes atop head
    s.append(poly([(215, 228), (190, 128), (255, 198)]))
    s.append(poly([(255, 198), (300, 96), (345, 198)]))
    s.append(poly([(345, 198), (410, 128), (385, 228)]))
    # Alien royal face
    s.append(oval(300, 282, 98, 92))
    s.extend(eye(258, 275, 22, 2, -1))
    s.extend(eye(342, 275, 22, -2, -1))
    s.append(arc(300, 325, 34, 18, 15, 150, sw=7))
    return s


def draw_40_baby_egg_alien():
    s = []
    s.extend(bg_stars([(102, 160, 22), (498, 165, 20)]))
    # Floating top eggshell cap tilted on alien head!
    s.append(smooth_poly([(218, 228), (242, 148), (318, 124), (392, 168), (395, 232), (356, 206), (315, 236), (268, 204)]))
    # Cute little baby alien peeking out
    s.append(oval(300, 325, 108, 96))
    s.append(oval(215, 428, 30, 24))  # Tiny hands gripping shell rim
    s.append(oval(385, 428, 30, 24))
    s.extend(eye(256, 315, 28, 3, -2))
    s.extend(eye(344, 315, 28, -3, -2))
    s.append(arc(300, 362, 30, 18, 15, 150, sw=7))
    # Cracked lower spotted cosmic eggshell
    s.append(poly([
        (145, 425), (195, 468), (248, 420), (300, 472), (352, 420), (405, 468), (455, 425),
        (465, 535), (435, 622), (365, 678), (300, 692), (235, 678), (165, 622), (135, 535),
    ]))
    # Egg spots
    s.append(oval(215, 548, 28, 24))
    s.append(oval(385, 535, 32, 26))
    s.append(oval(300, 612, 34, 26))
    s.append(oval(235, 632, 18, 16))
    return s


# ===========================================================================
# 41–50: UFOs & FLYING SAUCERS
# ===========================================================================

def draw_41_classic_ufo_beam():
    s = []
    s.extend(bg_stars([(92, 145, 20), (508, 145, 22)]))
    # Glowing tractor beam cone below
    s.append(poly([(220, 405), (380, 405), (485, 695), (115, 695)]))
    for by in (475, 545, 615):
        half = 80 + (by - 405) * 0.36
        s.append(line(300 - half, by, 300 + half, by, sw=6))
    # Lower hull pod
    s.append(oval(300, 388, 126, 48))
    # Glass dome canopy with tiny alien silhouette inside
    s.append(oval(300, 272, 122, 108))
    s.append(oval(300, 278, 40, 44))
    s.extend(eye(284, 274, 11, 1, 0))
    s.extend(eye(316, 274, 11, -1, 0))
    # Wide metallic saucer rim
    s.append(oval(300, 342, 248, 66))
    # Row of glowing saucer porthole lights
    for lx in (118, 190, 264, 336, 410, 482):
        ly = 352 + 12 * math.sin((lx - 118) / 364.0 * math.pi)
        s.append(oval(lx, ly, 20, 16))
    return s


def draw_42_double_decker_saucer():
    s = []
    s.extend(bg_stars([(96, 135, 20), (506, 145, 22), (105, 650, 18), (498, 645, 20)]))
    # Lower glowing hover thrusters
    for tx in (205, 300, 395):
        s.append(oval(tx, 548, 32, 20))
    # Lower huge saucer deck
    s.append(oval(300, 482, 246, 68))
    # Pillars connecting upper and lower decks
    for px in (208, 300, 392):
        s.append(rrect(px - 16, 338, 32, 128, 8))
    # Upper glass observation dome
    s.append(oval(300, 255, 106, 86))
    # Upper saucer deck
    s.append(oval(300, 315, 192, 54))
    # Windows on both decks
    for lx in (165, 232, 300, 368, 435):
        s.append(oval(lx, 320, 16, 13))
    for lx in (122, 194, 265, 335, 406, 478):
        s.append(oval(lx, 488, 18, 14))
    # Top spire
    s.append(line(300, 168, 300, 115, sw=8))
    s.append(oval(300, 110, 16, 16))
    return s


def draw_43_tripod_alien_ship():
    s = []
    # Alien ground line
    s.append(line(50, 685, 550, 685, sw=8))
    # Three articulated tall mechanical spider legs
    # Left leg
    s.append(line(208, 345, 116, 468, sw=12))
    s.append(line(116, 468, 148, 665, sw=12))
    s.append(oval(116, 468, 22, 22))
    s.append(oval(148, 672, 36, 18))
    # Right leg
    s.append(line(392, 345, 484, 468, sw=12))
    s.append(line(484, 468, 452, 665, sw=12))
    s.append(oval(484, 468, 22, 22))
    s.append(oval(452, 672, 36, 18))
    # Center back leg
    s.append(line(300, 375, 300, 665, sw=12))
    s.append(oval(300, 515, 20, 20))
    s.append(oval(300, 672, 36, 18))
    # Tripod armored saucer-head cabin
    s.append(smooth_poly([(300, 135), (432, 215), (448, 338), (365, 385), (235, 385), (152, 338), (168, 215)]))
    # Triple glowing scanner eyes across front
    s.append(oval(222, 282, 26, 26))
    s.append(oval(300, 268, 38, 38))
    s.append(oval(300, 268, 18, 18))
    s.append(oval(378, 282, 26, 26))
    return s


def draw_44_ring_portal_cruiser():
    s = []
    s.extend(bg_stars([(96, 140, 20), (504, 140, 20), (96, 660, 20), (504, 660, 20)]))
    # Massive circular warp-drive ring behind ship
    s.append(oval(300, 415, 212, 212, fill="none", sw=26))
    s.append(oval(300, 415, 226, 226, fill="none", sw=7))
    s.append(oval(300, 415, 198, 198, fill="none", sw=7))
    # 4 energy pylon struts joining hull to warp ring
    s.append(rrect(92, 400, 416, 30, 8))
    s.append(rrect(285, 210, 30, 410, 8))
    # Sleek spearhead starship fuselage through center
    s.append(poly([(300, 96), (368, 320), (355, 595), (300, 655), (245, 595), (232, 320)]))
    # Bridge dome & hull ribs
    s.append(oval(300, 335, 36, 56))
    s.append(line(242, 435, 358, 435, sw=7))
    s.append(line(246, 505, 354, 505, sw=7))
    return s


def draw_45_ufo_cow_beam():
    s = []
    # Rolling pasture hill below
    s.append(arc(300, 920, 460, 250, 200, 140, sw=8))
    # Tractor beam cone
    s.append(poly([(230, 285), (370, 285), (470, 690), (130, 690)]))
    # UFO hovering at top
    s.append(oval(300, 196, 86, 70))
    s.append(oval(300, 245, 188, 48))
    for lx in (162, 230, 300, 370, 438):
        s.append(oval(lx, 250, 14, 12))
    # Surprised spotted cow floating tilted mid-beam!
    # Legs dangling
    for lx in (238, 272, 338, 372):
        s.append(rrect(lx - 10, 520, 20, 58, 8))
    # Plump spotted cow body
    s.append(rot_oval(305, 485, 92, 54, -8))
    s.append(oval(292, 472, 24, 18))
    s.append(oval(346, 498, 22, 16))
    # Cow head, ears, horns & surprised 'O' mouth
    s.append(oval(215, 442, 44, 42))
    s.append(oval(210, 462, 32, 22))
    s.append(oval(172, 422, 22, 12))
    s.append(oval(252, 412, 22, 12))
    s.append(poly([(192, 405), (186, 376), (208, 398)]))
    s.append(poly([(232, 405), (242, 376), (220, 398)]))
    s.extend(eye(200, 434, 10, 0, 0))
    s.extend(eye(228, 434, 10, 0, 0))
    s.append(oval(210, 466, 10, 12))
    return s


def draw_46_mini_scout_pod():
    s = []
    s.extend(bg_stars([(96, 155, 22), (506, 160, 20), (300, 675, 22)]))
    # Twin side turbo engine pods
    s.append(rrect(76, 368, 76, 142, 28))
    s.append(rrect(448, 368, 76, 142, 28))
    # Engine exhaust flames
    s.append(smooth_poly([(94, 510), (114, 595), (134, 510)]))
    s.append(smooth_poly([(466, 510), (486, 595), (506, 510)]))
    # Connecting wings
    s.append(rrect(142, 410, 316, 44, 12))
    # Compact aerodynamic egg-pod cockpit
    s.append(oval(300, 395, 134, 152))
    # Panoramic racing windshield
    s.append(smooth_poly([(192, 378), (222, 295), (300, 275), (378, 295), (408, 378), (300, 408)]))
    # Racing stripes on hood
    s.append(rrect(268, 428, 24, 108, 8))
    s.append(rrect(308, 428, 24, 108, 8))
    # Nose antenna
    s.append(line(300, 244, 300, 175, sw=8))
    s.append(oval(300, 168, 16, 16))
    return s


def draw_47_crescent_moon_ship():
    s = []
    s.extend(bg_stars([(102, 165, 22), (500, 165, 22), (485, 625, 20)]))
    # Exhaust trail sparks behind crescent hull
    s.append(poly(star_pts(112, 475, 32, 14, 5, -90)))
    s.append(poly(star_pts(100, 565, 22, 10, 5, -90)))
    # Giant crescent vessel hull curving around cockpit
    outer = []
    for i in range(19):
        th = math.radians(-55 + i * (290.0 / 18))
        outer.append((310 + 206 * math.cos(th), 415 + 206 * math.sin(th)))
    inner = []
    for i in range(18, -1, -1):
        th = math.radians(-42 + i * (264.0 / 18))
        inner.append((372 + 136 * math.cos(th), 415 + 136 * math.sin(th)))
    s.append(poly(outer + inner))
    # Glass dome cockpit nestled inside the crescent curve!
    s.append(oval(355, 415, 92, 92))
    s.append(oval(355, 415, 62, 62))
    # Decorative hull panels & port windows
    for ang in (135, 180, 225):
        r = math.radians(ang)
        s.append(oval(310 + 168 * math.cos(r), 415 + 168 * math.sin(r), 20, 20))
    return s


def draw_48_pyramid_mothership():
    s = []
    s.extend(bg_stars([(98, 145, 20), (502, 145, 22)]))
    # Glowing anti-gravity hover rings underneath
    s.append(oval(300, 618, 198, 34, fill="none", sw=8))
    s.append(oval(300, 668, 138, 24, fill="none", sw=7))
    # Main stepped space pyramid body
    s.append(poly([(300, 128), (522, 558), (78, 558)]))
    # Tiered pyramid ledges
    for y in (265, 365, 465):
        half = (y - 128) * (222.0 / 430.0)
        s.append(line(300 - half, y, 300 + half, y, sw=8))
    # Central glowing eye-portal near apex
    s.append(oval(300, 315, 62, 34))
    s.append(oval(300, 315, 24, 24))
    # Dock bay doors at bottom
    s.append(rrect(256, 488, 88, 70, 12))
    s.append(rrect(162, 498, 58, 60, 10))
    s.append(rrect(380, 498, 58, 60, 10))
    # Floating apex capstone
    s.append(poly([(300, 72), (336, 120), (264, 120)]))
    return s


def draw_49_bubble_dome_pod():
    s = []
    s.extend(bg_stars([(96, 150, 20), (506, 155, 22), (105, 650, 18)]))
    # 3 stubby thruster pods around base
    s.append(rot_oval(165, 535, 34, 52, 28))
    s.append(rot_oval(435, 535, 34, 52, -28))
    s.append(oval(300, 565, 42, 32))
    # Transparent spherical bubble ship
    s.append(oval(300, 378, 182, 182))
    # Metallic equatorial bumper belt
    s.append(rrect(104, 422, 392, 48, 22))
    # Tiny joyful alien pilot steering inside the glass sphere!
    s.append(oval(300, 336, 56, 52))
    s.append(line(276, 290, 262, 252, sw=6))
    s.append(oval(260, 246, 12, 12))
    s.append(line(324, 290, 338, 252, sw=6))
    s.append(oval(340, 246, 12, 12))
    s.extend(eye(280, 334, 14, 1, 0))
    s.extend(eye(320, 334, 14, -1, 0))
    s.append(arc(300, 355, 22, 12, 15, 150, sw=6))
    # Steering wheel & dashboard
    s.append(oval(300, 405, 42, 22, fill="none", sw=7))
    # Gloss shine highlight on bubble
    s.append(arc(225, 285, 68, 68, 190, 75, sw=7))
    return s


def draw_50_crystal_star_glider():
    s = []
    s.extend(bg_stars([(95, 145, 20), (505, 145, 20), (110, 665, 22), (490, 665, 22)]))
    # Swept faceted origami crystal wings
    s.append(poly([(300, 245), (56, 445), (142, 545), (275, 448)]))
    s.append(poly([(300, 245), (544, 445), (458, 545), (325, 448)]))
    # Internal geometric facet lines on wings
    s.append(line(300, 315, 56, 445, sw=6))
    s.append(line(300, 315, 544, 445, sw=6))
    s.append(line(212, 395, 142, 545, sw=6))
    s.append(line(388, 395, 458, 545, sw=6))
    # Central elongated diamond crystal fuselage
    s.append(poly([(300, 88), (376, 355), (300, 645), (224, 355)]))
    s.append(line(300, 88, 300, 645, sw=7))
    s.append(line(224, 355, 376, 355, sw=7))
    # Glowing crystal cockpit diamond
    s.append(poly([(300, 242), (336, 322), (300, 385), (264, 322)]))
    # Twin stardust tail ribbons
    s.append(poly([(272, 610), (300, 725), (328, 610)]))
    return s


SPACE_BUNDLE_PART_1 = [
    ("Classic Apollo Rocket", "Rockets & Spacecraft", draw_01_apollo_rocket),
    ("Space Shuttle Orbiter", "Rockets & Spacecraft", draw_02_space_shuttle),
    ("Twin-Booster Heavy Rocket", "Rockets & Spacecraft", draw_03_heavy_twin_booster),
    ("Retro Finned Moonship", "Rockets & Spacecraft", draw_04_retro_finned_rocket),
    ("Lunar Lander Module", "Rockets & Spacecraft", draw_05_lunar_lander),
    ("Mars Rover Explorer", "Rockets & Spacecraft", draw_06_mars_rover),
    ("Parachute Space Capsule", "Rockets & Spacecraft", draw_07_space_capsule_parachute),
    ("Solar Sail Spacecraft", "Rockets & Spacecraft", draw_08_solar_sail_craft),
    ("Ion X-Wing Starfighter", "Rockets & Spacecraft", draw_09_ion_starfighter),
    ("Deep-Space Voyager Probe", "Rockets & Spacecraft", draw_10_voyager_probe),
    ("Ringed Planet Saturn", "Planets & Moons", draw_11_ringed_saturn),
    ("Sleepy Crescent Moon", "Planets & Moons", draw_12_crescent_moon),
    ("Swirly Giant Jupiter", "Planets & Moons", draw_13_swirly_jupiter),
    ("Sideways Tilted Uranus", "Planets & Moons", draw_14_tilted_uranus),
    ("Earth from Orbit", "Planets & Moons", draw_15_earth_from_orbit),
    ("Dusty Red Planet Mars", "Planets & Moons", draw_16_dusty_mars),
    ("Binary Twin Planets", "Planets & Moons", draw_17_binary_planets),
    ("Windy Ice Planet Neptune", "Planets & Moons", draw_18_windy_neptune),
    ("Smiling Radiant Sun", "Planets & Moons", draw_19_smiling_sun),
    ("Asteroid Belt Cluster", "Planets & Moons", draw_20_asteroid_belt),
    ("Moonwalk Astronaut with Flag", "Astronauts & Spacewalks", draw_21_astronaut_flag),
    ("Jetpack Spacewalker", "Astronauts & Spacewalks", draw_22_jetpack_spacewalker),
    ("Astronaut Helmet Visor", "Astronauts & Spacewalks", draw_23_astronaut_helmet_closeup),
    ("Space Dog Astro-Pup", "Astronauts & Spacewalks", draw_24_space_dog),
    ("Space Cat Astro-Kitty", "Astronauts & Spacewalks", draw_25_space_cat),
    ("Comet-Riding Astronaut", "Astronauts & Spacewalks", draw_26_comet_rider),
    ("Moon-Bounce Astronaut", "Astronauts & Spacewalks", draw_27_moon_bounce_astronaut),
    ("Lunar Boot & Moonprints", "Astronauts & Spacewalks", draw_28_astronaut_boot_prints),
    ("Space Tree Terrarium Dome", "Astronauts & Spacewalks", draw_29_astro_tree_dome),
    ("Space Bear Explorer", "Astronauts & Spacewalks", draw_30_space_bear),
    ("Three-Eyed Green Martian", "Friendly Aliens", draw_31_three_eyed_martian),
    ("Wobbly Jelly Blob Alien", "Friendly Aliens", draw_32_jelly_blob_alien),
    ("Six-Tentacle Space Octopus", "Friendly Aliens", draw_33_tentacle_martian),
    ("Star-Headed Cosmic Kid", "Friendly Aliens", draw_34_star_headed_alien),
    ("Twin-Horned Moon Monster", "Friendly Aliens", draw_35_horned_moon_monster),
    ("Floating Cosmic Jelly-Ghost", "Friendly Aliens", draw_36_cosmic_jelly_ghost),
    ("Cyclops Space Kid", "Friendly Aliens", draw_37_cyclops_space_kid),
    ("Four-Armed Alien Scientist", "Friendly Aliens", draw_38_four_armed_scientist),
    ("Crystal-Crowned Alien Royal", "Friendly Aliens", draw_39_crystal_crown_alien),
    ("Hatching Space-Egg Baby", "Friendly Aliens", draw_40_baby_egg_alien),
    ("Classic UFO Tractor Beam", "UFOs & Flying Saucers", draw_41_classic_ufo_beam),
    ("Double-Decker Alien Saucer", "UFOs & Flying Saucers", draw_42_double_decker_saucer),
    ("Tripod Alien Walker Ship", "UFOs & Flying Saucers", draw_43_tripod_alien_ship),
    ("Ring-Portal Star Cruiser", "UFOs & Flying Saucers", draw_44_ring_portal_cruiser),
    ("UFO Beaming a Silly Cow", "UFOs & Flying Saucers", draw_45_ufo_cow_beam),
    ("Mini Zippy Scout Pod", "UFOs & Flying Saucers", draw_46_mini_scout_pod),
    ("Crescent Moon Alien Ship", "UFOs & Flying Saucers", draw_47_crescent_moon_ship),
    ("Floating Pyramid Mothership", "UFOs & Flying Saucers", draw_48_pyramid_mothership),
    ("Bubble-Dome Glass Ship", "UFOs & Flying Saucers", draw_49_bubble_dome_pod),
    ("Crystal Star Glider", "UFOs & Flying Saucers", draw_50_crystal_star_glider),
]
