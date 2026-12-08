#!/usr/bin/env python3
"""
Generates Color Fill Bundle 10: Mandalas, Patterns & Nature Art (Part 1 — 50 Truly Unique Drawings).

Every single one of the 50 drawings (b10_001 .. b10_050) has its own bespoke,
crisp vector composition with generous closed flood-fill regions (zero recycled clones),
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
    smooth_poly,
    catmull_open,
    ribbon_pts,
    eye,
    star_pts,
    reg_poly,
    render_png,
)

CX, CY = 300, 400


def radial_petal(cx, cy, r_inner, r_outer, half_w, ang_deg):
    """Creates a crisp pointed almond/lotus petal oriented radially at ang_deg."""
    rad = math.radians(ang_deg)
    ca, sa = math.cos(rad), math.sin(rad)
    px, py = -sa, ca
    mid_r = (r_inner + r_outer) * 0.52
    pts = [
        (cx + r_inner * ca, cy + r_inner * sa),
        (cx + mid_r * ca + half_w * px, cy + mid_r * sa + half_w * py),
        (cx + r_outer * ca, cy + r_outer * sa),
        (cx + mid_r * ca - half_w * px, cy + mid_r * sa - half_w * py),
    ]
    return smooth_poly(pts, steps=5)


def radial_drop(cx, cy, r_base, r_tip, half_w, ang_deg):
    """Creates a rounded teardrop/daisy petal oriented radially."""
    rad = math.radians(ang_deg)
    ca, sa = math.cos(rad), math.sin(rad)
    px, py = -sa, ca
    r1 = r_base + (r_tip - r_base) * 0.65
    r2 = r_base + (r_tip - r_base) * 0.92
    pts = [
        (cx + r_base * ca, cy + r_base * sa),
        (cx + r1 * ca + half_w * px, cy + r1 * sa + half_w * py),
        (cx + r2 * ca + half_w * 0.65 * px, cy + r2 * sa + half_w * 0.65 * py),
        (cx + r_tip * ca, cy + r_tip * sa),
        (cx + r2 * ca - half_w * 0.65 * px, cy + r2 * sa - half_w * 0.65 * py),
        (cx + r1 * ca - half_w * px, cy + r1 * sa - half_w * py),
    ]
    return smooth_poly(pts, steps=4)


# ===========================================================================
# 01–10: FLOWER MANDALAS
# ===========================================================================

def draw_01_lotus_blossom_mandala():
    s = []
    # Outer scalloped halo ring
    s.append(oval(CX, CY, 252, 252))
    # Outer layer: 12 pointed lotus petals
    for i in range(12):
        s.append(radial_petal(CX, CY, 118, 248, 36, i * 30))
    # Middle layer: 12 offset lotus petals
    for i in range(12):
        s.append(radial_petal(CX, CY, 62, 182, 30, i * 30 + 15))
    # Inner 6 wide lotus petals + center seed pod
    for i in range(6):
        s.append(radial_petal(CX, CY, 28, 112, 28, i * 60))
    s.append(oval(CX, CY, 44, 44))
    s.append(oval(CX, CY, 18, 18))
    return s


def draw_02_daisy_ring_mandala():
    s = []
    # Outer dotted pearl frame
    s.append(oval(CX, CY, 254, 254))
    for i in range(16):
        ang = math.radians(i * 22.5)
        s.append(oval(CX + 230 * math.cos(ang), CY + 230 * math.sin(ang), 20, 20))
    s.append(oval(CX, CY, 206, 206))
    # 16 long daisy petals
    for i in range(16):
        s.append(radial_drop(CX, CY, 64, 200, 24, i * 22.5))
    # Inner golden button center with cross-hatch dots
    s.append(oval(CX, CY, 74, 74))
    s.append(oval(CX, CY, 44, 44))
    for i in range(8):
        ang = math.radians(i * 45)
        s.append(oval(CX + 58 * math.cos(ang), CY + 58 * math.sin(ang), 10, 10))
    return s


def draw_03_sunflower_burst_art():
    s = []
    # Outer jagged sunflower petal ring (18 petals)
    for i in range(18):
        s.append(radial_petal(CX, CY, 130, 256, 26, i * 20))
    # Second offset petal ring (18 petals)
    for i in range(18):
        s.append(radial_petal(CX, CY, 108, 212, 22, i * 20 + 10))
    # Large crisp quilted sunflower seed center!
    s.append(oval(CX, CY, 122, 122))
    s.append(oval(CX, CY, 94, 94))
    for i in range(6):
        ang = math.radians(i * 30)
        s.append(line(
            CX - 92 * math.cos(ang), CY - 92 * math.sin(ang),
            CX + 92 * math.cos(ang), CY + 92 * math.sin(ang), sw=5
        ))
    s.append(oval(CX, CY, 36, 36))
    return s


def draw_04_rose_rosette_mandala():
    s = []
    # Four corner leaves framing a giant spiral cabbage-rose mandala!
    for ang in (45, 135, 225, 315):
        s.append(radial_petal(CX, CY, 155, 272, 52, ang))
    # Layered overlapping broad rose petal cups (outer -> inner)
    for ring_r, count, offset, pr in ((165, 8, 0, 74), (118, 7, 25, 58), (72, 6, 12, 42), (34, 5, 30, 28)):
        for i in range(count):
            a = math.radians(i * (360.0 / count) + offset)
            s.append(oval(CX + ring_r * math.cos(a), CY + ring_r * math.sin(a), pr, pr))
    s.append(oval(CX, CY, 32, 32))
    return s


def draw_05_tulip_petal_wheel():
    s = []
    # Outer wheel rim
    s.append(oval(CX, CY, 254, 254))
    s.append(oval(CX, CY, 224, 224))
    # 8 radial tulip cups pointing outward around the wheel!
    for i in range(8):
        ang = i * 45
        rad = math.radians(ang)
        ca, sa = math.cos(rad), math.sin(rad)
        px, py = -sa, ca
        # Tulip stem spoke
        s.append(line(CX + 56 * ca, CY + 56 * sa, CX + 132 * ca, CY + 132 * sa, sw=8))
        # Tulip cup polygon
        cup = [
            (CX + 115 * ca, CY + 115 * sa),
            (CX + 165 * ca + 46 * px, CY + 165 * sa + 46 * py),
            (CX + 216 * ca + 36 * px, CY + 216 * sa + 36 * py),
            (CX + 186 * ca + 12 * px, CY + 186 * sa + 12 * py),
            (CX + 220 * ca, CY + 220 * sa),
            (CX + 186 * ca - 12 * px, CY + 186 * sa - 12 * py),
            (CX + 216 * ca - 36 * px, CY + 216 * sa - 36 * py),
            (CX + 165 * ca - 46 * px, CY + 165 * sa - 46 * py),
        ]
        s.append(poly(cup))
    # Center octagon medallion
    s.append(poly(reg_poly(CX, CY, 68, 8, 22.5)))
    s.append(oval(CX, CY, 34, 34))
    return s


def draw_06_cherry_blossom_circle():
    s = []
    # Outer ring of 10 small sakura blossoms orbiting one giant 5-petal sakura!
    s.append(oval(CX, CY, 250, 250, fill="none", sw=8))
    for i in range(10):
        a = math.radians(i * 36)
        bx, by = CX + 212 * math.cos(a), CY + 212 * math.sin(a)
        for p in range(5):
            pa = math.radians(p * 72 + i * 36)
            s.append(oval(bx + 18 * math.cos(pa), by + 18 * math.sin(pa), 14, 14))
        s.append(oval(bx, by, 10, 10))
    # Center giant notched 5-petal sakura blossom
    for i in range(5):
        ang = i * 72 - 90
        rad = math.radians(ang)
        ca, sa = math.cos(rad), math.sin(rad)
        px, py = -sa, ca
        petal = [
            (CX + 24 * ca, CY + 24 * sa),
            (CX + 96 * ca + 56 * px, CY + 96 * sa + 56 * py),
            (CX + 158 * ca + 36 * px, CY + 158 * sa + 36 * py),
            (CX + 132 * ca, CY + 132 * sa),
            (CX + 158 * ca - 36 * px, CY + 158 * sa - 36 * py),
            (CX + 96 * ca - 56 * px, CY + 96 * sa - 56 * py),
        ]
        s.append(smooth_poly(petal, steps=4))
    s.append(oval(CX, CY, 42, 42))
    return s


def draw_07_hibiscus_spiral_bloom():
    s = []
    # Sweeping tropical leaves behind hibiscus
    for ang in (20, 140, 260):
        s.append(radial_petal(CX, CY, 110, 264, 58, ang))
    # 5 broad ruffled hibiscus petals overlapping clockwise
    for i in range(5):
        ang = i * 72 - 54
        rad = math.radians(ang)
        s.append(rot_oval(CX + 115 * math.cos(rad), CY + 115 * math.sin(rad), 98, 72, ang))
    # Inner star throat
    s.append(poly(star_pts(CX, CY, 96, 42, 5, -90)))
    # Dramatic hibiscus stamen column curving up!
    s.append(oval(CX, CY, 34, 34))
    for i in range(6):
        a = math.radians(i * 60)
        s.append(oval(CX + 56 * math.cos(a), CY + 56 * math.sin(a), 14, 14))
    return s


def draw_08_marigold_fiesta_ring():
    s = []
    # Scalloped fiesta garland border
    for i in range(16):
        a = math.radians(i * 22.5)
        s.append(oval(CX + 218 * math.cos(a), CY + 218 * math.sin(a), 42, 42))
    # Inner scalloped tier
    for i in range(12):
        a = math.radians(i * 30 + 15)
        s.append(oval(CX + 154 * math.cos(a), CY + 154 * math.sin(a), 42, 42))
    # Crisp 12-point star burst inside
    s.append(poly(star_pts(CX, CY, 138, 86, 12, -90)))
    # Inner scalloped heart flower
    for i in range(8):
        a = math.radians(i * 45)
        s.append(oval(CX + 58 * math.cos(a), CY + 58 * math.sin(a), 28, 28))
    s.append(oval(CX, CY, 44, 44))
    return s


def draw_09_dahlia_layered_wheel():
    s = []
    # Four concentric rings of sharp geometric dahlia petals!
    for r_in, r_out, hw, cnt, off in (
        (170, 260, 26, 16, 0),
        (120, 206, 24, 16, 11.25),
        (72, 152, 22, 12, 0),
        (32, 98, 20, 12, 15),
    ):
        for i in range(cnt):
            s.append(radial_petal(CX, CY, r_in, r_out, hw, i * (360.0 / cnt) + off))
    s.append(oval(CX, CY, 38, 38))
    return s


def draw_10_water_lily_pond_mandala():
    s = []
    # Giant notched circular lily pad with radial veins!
    pad = [(CX, CY)]
    for i in range(33):
        ang = math.radians(18 + i * (324.0 / 32.0))
        pad.append((CX + 252 * math.cos(ang), CY + 252 * math.sin(ang)))
    s.append(poly(pad))
    for i in range(8):
        ang = math.radians(40 + i * 40)
        s.append(line(CX, CY, CX + 242 * math.cos(ang), CY + 242 * math.sin(ang), sw=5))
    # Floating 8-petal water lily flower centered on pad!
    for i in range(8):
        s.append(radial_petal(CX, CY, 52, 174, 34, i * 45))
    for i in range(8):
        s.append(radial_petal(CX, CY, 34, 128, 26, i * 45 + 22.5))
    s.append(oval(CX, CY, 46, 46))
    return s


# ===========================================================================
# 11–20: STAR & SUN MANDALAS
# ===========================================================================

def draw_11_radiant_golden_sun():
    s = []
    # Alternating straight flame rays & wavy sun rays (16 total)
    for i in range(8):
        s.append(radial_petal(CX, CY, 136, 262, 28, i * 45))
    for i in range(8):
        ang = i * 45 + 22.5
        rad = math.radians(ang)
        ca, sa = math.cos(rad), math.sin(rad)
        px, py = -sa, ca
        s.append(poly([
            (CX + 132 * ca + 22 * px, CY + 132 * sa + 22 * py),
            (CX + 232 * ca, CY + 232 * sa),
            (CX + 132 * ca - 22 * px, CY + 132 * sa - 22 * py),
        ]))
    # Sun face disc with decorative ring + peaceful happy face!
    s.append(oval(CX, CY, 144, 144))
    s.append(oval(CX, CY, 118, 118))
    s.append(arc(CX - 42, CY - 16, 24, 18, 195, 150, sw=7))
    s.append(arc(CX + 42, CY - 16, 24, 18, 195, 150, sw=7))
    s.append(oval(CX - 66, CY + 18, 18, 14))
    s.append(oval(CX + 66, CY + 18, 18, 14))
    s.append(arc(CX, CY + 24, 38, 24, 15, 150, sw=7))
    return s


def draw_12_crescent_moon_stars():
    s = []
    # Ornate circular sky medallion frame
    s.append(oval(CX, CY, 252, 252))
    s.append(oval(CX, CY, 224, 224))
    # Giant smiling crescent moon cradling dangling stars!
    outer_arc = []
    for i in range(21):
        ang = math.radians(-62 + i * (304.0 / 20.0))
        outer_arc.append((CX - 10 + 168 * math.cos(ang), CY + 168 * math.sin(ang)))
    inner_arc = []
    for i in range(20, -1, -1):
        ang = math.radians(-42 + i * (264.0 / 20.0))
        inner_arc.append((CX + 56 + 132 * math.cos(ang), CY + 132 * math.sin(ang)))
    s.append(poly(outer_arc + inner_arc))
    # Hanging decorative stars inside crescent hollow
    s.append(line(368, 215, 368, 315, sw=6))
    s.append(poly(star_pts(368, 345, 56, 24, 5, -90)))
    s.append(line(425, 265, 425, 435, sw=6))
    s.append(poly(star_pts(425, 465, 40, 17, 5, -90)))
    s.append(poly(star_pts(318, 465, 32, 14, 4, -90)))
    return s


def draw_13_compass_rose_star():
    s = []
    # Outer nautical degree ring
    s.append(oval(CX, CY, 248, 248))
    s.append(oval(CX, CY, 212, 212))
    for i in range(16):
        a = math.radians(i * 22.5)
        s.append(line(
            CX + 212 * math.cos(a), CY + 212 * math.sin(a),
            CX + 248 * math.cos(a), CY + 248 * math.sin(a), sw=6
        ))
    # Secondary diagonal 4-point compass star
    s.append(poly(star_pts(CX, CY, 206, 56, 4, -45)))
    # Primary cardinal N-E-S-W 4-point compass star
    s.append(poly(star_pts(CX, CY, 256, 62, 4, -90)))
    # Faceted divider ribs on cardinal star
    s.append(line(CX, CY - 252, CX, CY + 252, sw=6))
    s.append(line(CX - 252, CY, CX + 252, CY, sw=6))
    s.append(oval(CX, CY, 44, 44))
    return s


def draw_14_eight_point_celestial():
    s = []
    # Interlocking twin squares forming a classic Rub el Hizb 8-point star!
    s.append(oval(CX, CY, 254, 254))
    s.append(poly(reg_poly(CX, CY, 224, 4, 0)))
    s.append(poly(reg_poly(CX, CY, 224, 4, 45)))
    s.append(oval(CX, CY, 142, 142))
    s.append(poly(star_pts(CX, CY, 134, 62, 8, -90)))
    s.append(oval(CX, CY, 52, 52))
    for i in range(8):
        a = math.radians(i * 45)
        s.append(oval(CX + 188 * math.cos(a), CY + 188 * math.sin(a), 18, 18))
    return s


def draw_15_shooting_star_medallion():
    s = []
    # Circular frame
    s.append(oval(CX, CY, 250, 250))
    # 3 curved rainbow ribbon trails sweeping across from lower-left to upper-right!
    for idx, off in enumerate((-52, 0, 52)):
        pts = catmull_open([
            (108 + off * 0.4, 512 + off * 0.5),
            (215 + off * 0.3, 445 + off * 0.4),
            (315 + off * 0.2, 345 + off * 0.3),
            (388, 285),
        ])
        s.append(poly(ribbon_pts(pts, [18] * len(pts))))
    # Giant joyful 5-point shooting star at upper-right!
    s.append(poly(star_pts(388, 275, 118, 52, 5, -72)))
    s.append(poly(star_pts(388, 275, 62, 28, 5, -72)))
    # Little companion sparkles
    s.append(poly(star_pts(185, 255, 42, 18, 4, -90)))
    s.append(poly(star_pts(422, 515, 46, 20, 4, -90)))
    return s


def draw_16_eclipse_corona_wheel():
    s = []
    # Dramatic Sun + Moon half-and-half celestial wheel!
    # 12 outer flame tongues
    for i in range(12):
        s.append(radial_petal(CX, CY, 162, 258, 30, i * 30))
    s.append(oval(CX, CY, 174, 174))
    # S-curve yin-yang style divider splitting Sun half (left) and Moon half (right)
    divider = catmull_open([(CX, CY - 172), (CX + 58, CY - 84), (CX, CY), (CX - 58, CY + 84), (CX, CY + 172)])
    for i in range(len(divider) - 1):
        s.append(line(divider[i][0], divider[i][1], divider[i + 1][0], divider[i + 1][1], sw=8))
    # Left half: sun burst emblem; Right half: stars & craters
    s.append(poly(star_pts(CX - 76, CY - 18, 52, 24, 8, -90)))
    s.append(poly(star_pts(CX + 76, CY + 18, 46, 20, 5, -90)))
    s.append(oval(CX + 86, CY - 78, 26, 26))
    s.append(oval(CX - 76, CY + 86, 24, 24))
    return s


def draw_17_snowflake_crystal_star():
    s = []
    # Hexagonal outer frame + 6 ornate crystalline snowflake branches!
    s.append(poly(reg_poly(CX, CY, 256, 6, -90)))
    for i in range(6):
        ang = i * 60 - 90
        rad = math.radians(ang)
        ca, sa = math.cos(rad), math.sin(rad)
        px, py = -sa, ca
        # Main crystal arm
        arm = [
            (CX + 46 * ca + 14 * px, CY + 46 * sa + 14 * py),
            (CX + 215 * ca + 12 * px, CY + 215 * sa + 12 * py),
            (CX + 244 * ca, CY + 244 * sa),
            (CX + 215 * ca - 12 * px, CY + 215 * sa - 12 * py),
            (CX + 46 * ca - 14 * px, CY + 46 * sa - 14 * py),
        ]
        s.append(poly(arm))
        # Twin side crystal chevrons on each arm
        for r_c, w_c in ((112, 48), (168, 38)):
            for side in (-1, 1):
                s.append(poly([
                    (CX + r_c * ca, CY + r_c * sa),
                    (CX + (r_c + 34) * ca + side * w_c * px, CY + (r_c + 34) * sa + side * w_c * py),
                    (CX + (r_c + 48) * ca + side * (w_c - 12) * px, CY + (r_c + 48) * sa + side * (w_c - 12) * py),
                    (CX + (r_c + 18) * ca, CY + (r_c + 18) * sa),
                ]))
    s.append(poly(reg_poly(CX, CY, 62, 6, -90)))
    s.append(oval(CX, CY, 28, 28))
    return s


def draw_18_diamond_galaxy_burst():
    s = []
    # Nested rotating faceted diamond bursts
    for r, ang in ((256, 0), (222, 22.5), (184, 0), (144, 22.5), (104, 0), (64, 22.5)):
        s.append(poly(star_pts(CX, CY, r, r * 0.52, 8, ang - 90)))
    s.append(oval(CX, CY, 32, 32))
    return s


def draw_19_twin_ring_zodiac_wheel():
    s = []
    # 12-sector astronomical wheel with alternating stars, moons, and suns in sectors!
    s.append(oval(CX, CY, 254, 254))
    s.append(oval(CX, CY, 152, 152))
    s.append(oval(CX, CY, 72, 72))
    for i in range(12):
        a = math.radians(i * 30)
        s.append(line(
            CX + 72 * math.cos(a), CY + 72 * math.sin(a),
            CX + 254 * math.cos(a), CY + 254 * math.sin(a), sw=6
        ))
        ma = math.radians(i * 30 + 15)
        mx, my = CX + 204 * math.cos(ma), CY + 204 * math.sin(ma)
        if i % 3 == 0:
            s.append(poly(star_pts(mx, my, 28, 12, 5, -90)))
        elif i % 3 == 1:
            s.append(oval(mx, my, 24, 24))
        else:
            s.append(poly(reg_poly(mx, my, 26, 4, 0)))
    s.append(poly(star_pts(CX, CY, 58, 26, 6, -90)))
    return s


def draw_20_northern_aurora_mandala():
    s = []
    # Circular frame with snowy mountain peaks + sweeping northern lights ribbons + starry sky!
    s.append(oval(CX, CY, 250, 250))
    # Flowing aurora ribbons across upper sky
    for ry in (225, 282, 338):
        pts = catmull_open([(92, ry + 26), (192, ry - 32), (300, ry + 24), (408, ry - 32), (508, ry + 26)])
        s.append(poly(ribbon_pts(pts, [16] * len(pts))))
    # Mountain silhouette range in lower half
    s.append(poly([(68, 495), (178, 355), (268, 472), (352, 335), (442, 468), (528, 495), (468, 595), (300, 648), (132, 595)]))
    # Snow caps on mountain peaks
    s.append(poly([(145, 398), (178, 355), (212, 398), (192, 412), (178, 396), (162, 412)]))
    s.append(poly([(318, 382), (352, 335), (386, 382), (368, 398), (352, 380), (336, 398)]))
    # Winding reflected river at bottom
    s.append(smooth_poly([(245, 642), (288, 565), (275, 505), (322, 505), (336, 565), (355, 642)]))
    return s


# ===========================================================================
# 21–30: GEOMETRIC TILES
# ===========================================================================

def draw_21_hexagon_honeycomb_tile():
    s = []
    # 7 large interlocking honeycomb hexagons (1 center + 6 surrounding) + inner honey cells!
    r = 92
    centers = [(CX, CY)]
    for i in range(6):
        a = math.radians(i * 60 + 30)
        centers.append((CX + r * math.sqrt(3) * math.cos(a), CY + r * math.sqrt(3) * math.sin(a)))
    for hx, hy in centers:
        s.append(poly(reg_poly(hx, hy, r, 6, 0)))
        s.append(poly(reg_poly(hx, hy, r * 0.62, 6, 0)))
    s.append(oval(CX, CY, 26, 26))
    return s


def draw_22_moroccan_quatrefoil_tile():
    s = []
    # Framed square Moroccan ceramic tile with quatrefoil arches & central star!
    s.append(rrect(62, 162, 476, 476, 24))
    s.append(rrect(92, 192, 416, 416, 16))
    # 4 corner quarter-circles creating classic quatrefoil silhouette
    for cx, cy in ((92, 192), (508, 192), (92, 608), (508, 608)):
        s.append(oval(cx, cy, 86, 86))
    # Big 4-lobe quatrefoil rosette in center
    for dx, dy in ((0, -108), (108, 0), (0, 108), (-108, 0)):
        s.append(oval(CX + dx, CY + dy, 88, 88))
    s.append(poly(reg_poly(CX, CY, 118, 4, 45)))
    s.append(poly(star_pts(CX, CY, 92, 42, 8, -90)))
    s.append(oval(CX, CY, 34, 34))
    return s


def draw_23_pinwheel_quilt_square():
    s = []
    # Classic 4x4 patchwork quilt block with dynamic spinning pinwheels!
    s.append(rrect(62, 162, 476, 476, 12))
    # 4 quadrants each split into 2 contrasting triangles to create a giant pinwheel
    x0, y0, size = 62, 162, 476
    xm, ym = x0 + size / 2, y0 + size / 2
    s.append(line(xm, y0, xm, y0 + size, sw=8))
    s.append(line(x0, ym, x0 + size, ym, sw=8))
    # Pinwheel vanes radiating from center
    s.append(poly([(xm, ym), (xm, y0), (x0, y0)]))
    s.append(poly([(xm, ym), (x0 + size, ym), (x0 + size, y0)]))
    s.append(poly([(xm, ym), (xm, y0 + size), (x0 + size, y0 + size)]))
    s.append(poly([(xm, ym), (x0, ym), (x0, y0 + size)]))
    # Inner framed diamond & secondary miniature pinwheel!
    s.append(poly([(xm, y0 + 82), (x0 + size - 82, ym), (xm, y0 + size - 82), (x0 + 82, ym)]))
    s.append(poly(star_pts(xm, ym, 78, 32, 4, -45)))
    s.append(oval(xm, ym, 28, 28))
    return s


def draw_24_escher_tumbling_cubes():
    s = []
    # 3D Isometric tumbling blocks mosaic (7 stacked optical-illusion cubes)!
    def draw_cube(cx, cy, r):
        pts = [(cx + r * math.cos(math.radians(i * 60 - 90)), cy + r * math.sin(math.radians(i * 60 - 90))) for i in range(6)]
        # Top, Left, Right diamond faces
        out = [
            poly([(cx, cy), pts[5], pts[0], pts[1]]),
            poly([(cx, cy), pts[1], pts[2], pts[3]]),
            poly([(cx, cy), pts[3], pts[4], pts[5]]),
        ]
        return out

    r = 86
    dx = r * math.sqrt(3) / 2
    dy = r * 1.5
    cube_positions = [
        (CX, CY - dy),
        (CX - dx, CY), (CX + dx, CY),
        (CX - 2 * dx, CY + dy), (CX, CY + dy), (CX + 2 * dx, CY + dy),
        (CX - dx, CY - 2 * dy + 172), # replaced below with exact clean 7-cube cluster
    ]
    # Exact 7-cube symmetric hexagonal stack
    exact_pos = [
        (CX, CY),
        (CX, CY - 2 * r * 0.866),
        (CX, CY + 2 * r * 0.866),
        (CX - 1.5 * r, CY - r * 0.866),
        (CX + 1.5 * r, CY - r * 0.866),
        (CX - 1.5 * r, CY + r * 0.866),
        (CX + 1.5 * r, CY + r * 0.866),
    ]
    for cx, cy in exact_pos:
        s.extend(draw_cube(cx, cy, r))
    return s


def draw_25_celtic_interlace_knot():
    s = []
    # Bold circular Celtic triquetra + concentric woven bands!
    s.append(oval(CX, CY, 248, 248))
    s.append(oval(CX, CY, 206, 206))
    # 3 sweeping pointed Celtic trinity arcs around center
    for i in range(3):
        ang = i * 120 - 90
        s.append(radial_petal(CX, CY, 16, 202, 74, ang))
        s.append(radial_petal(CX, CY, 44, 164, 44, ang))
    # Interlaced circle binding the triquetra
    s.append(oval(CX, CY, 118, 118, fill="none", sw=14))
    s.append(oval(CX, CY, 94, 94, fill="none", sw=8))
    s.append(oval(CX, CY, 34, 34))
    return s


def draw_26_chevron_zigzag_tapestry():
    s = []
    # Framed vertical wall tapestry filled with crisp zigzag chevron bands & diamonds!
    s.append(rrect(76, 128, 448, 544, 24))
    ys = [188, 256, 324, 392, 460, 528, 596]
    for idx, y in enumerate(ys):
        pts = []
        for k in range(7):
            x = 76 + k * (448 / 6.0)
            zy = y - 28 if k % 2 == 0 else y + 28
            pts.append((x, zy))
        for i in range(len(pts) - 1):
            s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=8))
        # Little diamonds nestled in alternating zigzag troughs
        if idx % 2 == 0 and idx < len(ys) - 1:
            for k in (1, 3, 5):
                dx = 76 + k * (448 / 6.0)
                s.append(poly(reg_poly(dx, y + 34, 22, 4, 0)))
    return s


def draw_27_concentric_diamond_mosaic():
    s = []
    # Bold retro optical diamond tile inside a square frame!
    s.append(rrect(64, 164, 472, 472, 16))
    for i, r in enumerate((236, 188, 142, 96, 52)):
        s.append(poly(reg_poly(CX, CY, r, 4, 0 if i % 2 == 0 else 45)))
    # Diagonal & cardinal symmetry dividers
    s.append(line(64, CY, 536, CY, sw=6))
    s.append(line(CX, 164, CX, 636, sw=6))
    s.append(oval(CX, CY, 26, 26))
    return s


def draw_28_triangle_kaleidoscope():
    s = []
    # Giant equilateral triangle divided into stained-glass geometric triangles (Triforce + kaleidoscope)!
    def tri_pts(cx, cy, r, rot_deg=-90):
        return reg_poly(cx, cy, r, 3, rot_deg)

    outer = tri_pts(CX, CY + 48, 272, -90)
    s.append(poly(outer))
    # Subdivide into 9 crisp equilateral triangles!
    top, br, bl = outer[0], outer[1], outer[2]
    def lerp(p, q, t):
        return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)

    for t in (1 / 3.0, 2 / 3.0):
        s.append(line(*lerp(top, bl, t), *lerp(top, br, t), sw=8))
        s.append(line(*lerp(bl, top, t), *lerp(bl, br, t), sw=8))
        s.append(line(*lerp(br, top, t), *lerp(br, bl, t), sw=8))
    # Central decorative lotus star in middle triangle
    s.append(oval(CX, CY + 48, 42, 42))
    return s


def draw_29_octagon_star_floor_tile():
    s = []
    # Classic Spanish Alhambra octagon-and-cross ceramic tile!
    s.append(rrect(62, 162, 476, 476, 20))
    s.append(poly(reg_poly(CX, CY, 236, 8, 22.5)))
    s.append(poly(reg_poly(CX, CY, 186, 8, 22.5)))
    s.append(poly(star_pts(CX, CY, 182, 92, 8, 0)))
    s.append(poly(reg_poly(CX, CY, 88, 8, 22.5)))
    s.append(oval(CX, CY, 44, 44))
    # Corner accent triangles
    for x, y, dx, dy in ((62, 162, 98, 98), (538, 162, -98, 98), (62, 638, 98, -98), (538, 638, -98, -98)):
        s.append(poly([(x, y), (x + dx, y), (x, y + dy)]))
    return s


def draw_30_scalloped_fish_scale_tile():
    s = []
    # Japanese Seigaiha scalloped wave-scale tile pattern inside rounded frame!
    s.append(rrect(68, 148, 464, 504, 24))
    rows = 5
    for row in range(rows):
        y = 248 + row * 94
        cols = 3 if row % 2 == 0 else 4
        start_x = 148 if row % 2 == 0 else 72
        for col in range(cols):
            cx = start_x + col * 152
            for rr in (74, 52, 30):
                # Upper semi-circle scale fan
                pts = []
                for k in range(13):
                    a = math.radians(180 + k * 15)
                    pts.append((max(68, min(532, cx + rr * math.cos(a))), min(652, max(148, y + rr * math.sin(a)))))
                for i in range(len(pts) - 1):
                    s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=7))
    return s


# ===========================================================================
# 31–40: BUTTERFLY & WING SYMMETRY
# ===========================================================================

def draw_31_monarch_symmetry_wings():
    s = []
    # Upper sweeping monarch wings (left & right mirror)
    for side in (-1, 1):
        s.append(smooth_poly([
            (CX + side * 18, 345), (CX + side * 145, 178), (CX + side * 265, 225),
            (CX + side * 242, 378), (CX + side * 128, 415), (CX + side * 22, 412),
        ]))
        # Lower scalloped monarch wings
        s.append(smooth_poly([
            (CX + side * 20, 415), (CX + side * 195, 425), (CX + side * 215, 558),
            (CX + side * 122, 628), (CX + side * 38, 565), (CX + side * 18, 472),
        ]))
        # Bold monarch stained-glass wing cells
        s.append(rot_oval(CX + side * 158, 285, 68, 34, side * -28))
        s.append(rot_oval(CX + side * 112, 355, 54, 24, side * -12))
        s.append(oval(CX + side * 218, 298, 22, 22))
        s.append(oval(CX + side * 128, 518, 48, 36))
        s.append(oval(CX + side * 172, 556, 18, 18))
    # Butterfly antennae + thorax + segmented abdomen
    s.append(arc(CX - 48, 242, 46, 54, 180, 120, sw=7))
    s.append(arc(CX + 48, 242, 46, 54, 240, 120, sw=7))
    s.append(oval(CX - 76, 198, 12, 12))
    s.append(oval(CX + 76, 198, 12, 12))
    s.append(oval(CX, 282, 26, 24))
    s.append(oval(CX, 368, 26, 58))
    s.append(oval(CX, 492, 22, 82))
    return s


def draw_32_swallowtail_garden_wings():
    s = []
    # Dramatic Swallowtail butterfly with long elegant twin wing-tails!
    for side in (-1, 1):
        # Sharp triangular upper forewings
        s.append(smooth_poly([
            (CX + side * 16, 332), (CX + side * 258, 168), (CX + side * 246, 368),
            (CX + side * 112, 412), (CX + side * 18, 402),
        ]))
        # Hindwings with graceful swallowtail streamers!
        s.append(smooth_poly([
            (CX + side * 18, 405), (CX + side * 204, 418), (CX + side * 182, 542),
            (CX + side * 142, 668), (CX + side * 102, 578), (CX + side * 32, 545),
        ]))
        # Geometric stripe panels on forewings & eyespots on hindwings
        s.append(poly([(CX + side * 52, 338), (CX + side * 212, 232), (CX + side * 195, 295), (CX + side * 62, 372)]))
        s.append(oval(CX + side * 124, 488, 36, 36))
        s.append(oval(CX + side * 124, 488, 16, 16))
    s.append(oval(CX, 292, 24, 22))
    s.append(oval(CX, 425, 22, 118))
    s.append(line(CX - 10, 272, CX - 56, 196, sw=7))
    s.append(line(CX + 10, 272, CX + 56, 196, sw=7))
    return s


def draw_33_dragonfly_glass_wings():
    s = []
    # 4 long translucent mosaic dragonfly wings stretched horizontally!
    for side in (-1, 1):
        # Upper long wing
        s.append(rot_oval(CX + side * 158, 286, 146, 44, side * -14))
        s.append(line(CX + side * 26, 315, CX + side * 282, 256, sw=6))
        for rx in (86, 154, 218):
            s.append(line(CX + side * rx, 268, CX + side * rx, 322, sw=5))
        # Lower slightly shorter wing
        s.append(rot_oval(CX + side * 142, 385, 132, 38, side * 16))
        s.append(line(CX + side * 26, 358, CX + side * 256, 414, sw=6))
        for rx in (82, 142, 198):
            s.append(line(CX + side * rx, 355, CX + side * rx, 412, sw=5))
    # Big compound dragonfly eyes + slender segmented jewel tail!
    s.append(oval(CX - 28, 212, 28, 28))
    s.append(oval(CX + 28, 212, 28, 28))
    s.append(oval(CX, 232, 28, 24))
    s.append(oval(CX, 326, 34, 62))
    for seg_y in (425, 488, 550, 610):
        s.append(rrect(CX - 16, seg_y - 26, 32, 54, 14))
    s.append(poly([(CX - 12, 636), (CX + 12, 636), (CX, 686)]))
    return s


def draw_34_luna_moth_night_wings():
    s = []
    # Crescent moon halo above luna moth!
    s.append(oval(CX, 162, 46, 46))
    # Feathery fern antennae
    for side in (-1, 1):
        s.append(rot_oval(CX + side * 52, 218, 46, 20, side * -32))
        # Broad scalloped upper moth wings
        s.append(smooth_poly([
            (CX + side * 22, 312), (CX + side * 172, 222), (CX + side * 268, 272),
            (CX + side * 222, 418), (CX + side * 102, 428), (CX + side * 24, 398),
        ]))
        # Sweeping long ribbon-tailed luna hindwings!
        s.append(smooth_poly([
            (CX + side * 24, 405), (CX + side * 185, 428), (CX + side * 158, 552),
            (CX + side * 112, 682), (CX + side * 72, 588), (CX + side * 26, 515),
        ]))
        # Lunar crescent eyespots on each wing!
        s.append(oval(CX + side * 158, 328, 42, 42))
        s.append(oval(CX + side * 158, 328, 20, 20))
        s.append(oval(CX + side * 102, 488, 28, 28))
    # Fluffy furry moth thorax & striped body
    s.append(oval(CX, 272, 32, 26))
    s.append(oval(CX, 368, 42, 72))
    s.append(oval(CX, 478, 32, 64))
    return s


def draw_35_peacock_feather_fan():
    s = []
    # 5 regal peacock tail feathers fanning out from a jewelled clasp!
    for i, ang in enumerate((-56, -28, 0, 28, 56)):
        rad = math.radians(ang - 90)
        ca, sa = math.cos(rad), math.sin(rad)
        # Stem quill
        s.append(line(CX, 622, CX + 345 * ca, 622 + 345 * sa, sw=8))
        # Outer feather plume oval
        fx, fy = CX + 345 * ca, 622 + 345 * sa
        s.append(rot_oval(fx, fy, 88, 54, ang - 90))
        # Concentric peacock eye rings!
        s.append(rot_oval(fx + 14 * ca, fy + 14 * sa, 54, 34, ang - 90))
        s.append(rot_oval(fx + 22 * ca, fy + 22 * sa, 26, 18, ang - 90))
    # Decorative fan clasp medallion at base
    s.append(oval(CX, 612, 64, 52))
    s.append(poly(star_pts(CX, 612, 34, 16, 6, -90)))
    return s


def draw_36_twin_lovebirds_mirror():
    s = []
    # Mirror-symmetrical pair of cute songbirds perched on a blossoming heart arch!
    # Heart-shaped branch frame
    s.append(oval(CX, 412, 232, 232, fill="none", sw=10))
    s.append(line(86, 512, 514, 512, sw=10))
    # Central heart medallion between the two birds
    s.append(smooth_poly([(CX, 328), (CX - 46, 282), (CX - 40, 245), (CX - 14, 242), (CX, 264), (CX + 14, 242), (CX + 40, 245), (CX + 46, 282)]))
    # Mirrored left & right plump lovebirds facing each other!
    for side in (-1, 1):
        # Tail feathers dropping below perch
        s.append(poly([(CX + side * 128, 495), (CX + side * 202, 592), (CX + side * 155, 612), (CX + side * 98, 512)]))
        # Plump bird body
        s.append(rot_oval(CX + side * 102, 435, 68, 52, side * -25))
        # Decorative patterned wing
        s.append(rot_oval(CX + side * 116, 442, 44, 28, side * -20))
        # Round head + tiny beak facing center
        s.append(oval(CX + side * 72, 358, 42, 40))
        s.append(poly([(CX + side * 36, 355), (CX + side * 10, 366), (CX + side * 36, 376)]))
        s.extend(eye(CX + side * 66, 352, 11, -side * 2, 0))
    # Three blossoms along bottom branch
    for bx in (185, 300, 415):
        s.append(oval(bx, 545, 22, 22))
    return s


def draw_37_ladybug_leaf_symmetry():
    s = []
    # Giant symmetrical garden leaf with cute spotted ladybug centered on midrib!
    s.append(smooth_poly([
        (CX, 118), (478, 255), (508, 468), (412, 622), (CX, 658),
        (188, 622), (92, 468), (122, 255),
    ]))
    # Leaf stem & symmetric veins
    s.append(rrect(288, 648, 24, 58, 8))
    for vy in (265, 365, 465, 555):
        s.append(line(CX, vy, CX - 165, vy - 55, sw=6))
        s.append(line(CX, vy, CX + 165, vy - 55, sw=6))
    # Plump ladybug centered on leaf!
    s.append(oval(CX, 282, 58, 46))
    s.append(oval(CX, 425, 116, 136))
    s.append(line(CX, 288, CX, 560, sw=8))
    # Symmetrical spots on both wing covers
    for side in (-1, 1):
        s.append(oval(CX + side * 56, 368, 24, 24))
        s.append(oval(CX + side * 66, 442, 26, 26))
        s.append(oval(CX + side * 44, 508, 20, 20))
        s.append(line(CX + side * 26, 244, CX + side * 52, 198, sw=7))
        s.append(oval(CX + side * 54, 194, 10, 10))
    return s


def draw_38_firefly_lantern_wings():
    s = []
    # Symmetrical glowing firefly with lacy wings & radiant glow rings around tail!
    # Radiant light halos around glowing lantern tail
    s.append(oval(CX, 558, 136, 112, fill="none", sw=6))
    s.append(oval(CX, 558, 96, 78, fill="none", sw=6))
    for side in (-1, 1):
        # Upper lacy oval wings
        s.append(rot_oval(CX + side * 142, 338, 128, 56, side * -28))
        s.append(rot_oval(CX + side * 142, 338, 84, 30, side * -28))
        # Lower soft wings
        s.append(rot_oval(CX + side * 112, 438, 96, 42, side * 22))
        # Cute curly antennae
        s.append(line(CX + side * 22, 188, CX + side * 68, 128, sw=7))
        s.append(oval(CX + side * 72, 124, 12, 12))
    # Firefly head, thorax & glowing segmented lantern tail!
    s.append(oval(CX, 232, 48, 42))
    s.extend(eye(CX - 22, 224, 14, 1, 0))
    s.extend(eye(CX + 22, 224, 14, -1, 0))
    s.append(oval(CX, 345, 52, 74))
    s.append(oval(CX, 518, 58, 112))
    s.append(line(CX - 54, 482, CX + 54, 482, sw=7))
    s.append(line(CX - 56, 535, CX + 56, 535, sw=7))
    s.append(poly(star_pts(CX, 582, 28, 12, 4, -90)))
    return s


def draw_39_fairy_crown_wings():
    s = []
    # Ornate symmetrical fairy wings framing a royal tiara crown in the center!
    for side in (-1, 1):
        # Sweeping scrolled fairy upper wings
        s.append(smooth_poly([
            (CX + side * 46, 368), (CX + side * 162, 178), (CX + side * 266, 232),
            (CX + side * 238, 392), (CX + side * 98, 432),
        ]))
        # Graceful tear-shaped lower fairy wings
        s.append(smooth_poly([
            (CX + side * 48, 435), (CX + side * 204, 468), (CX + side * 168, 635),
            (CX + side * 74, 595),
        ]))
        # Inner swirl cutouts on wings
        s.append(rot_oval(CX + side * 164, 298, 62, 32, side * -30))
        s.append(rot_oval(CX + side * 132, 532, 38, 54, side * 18))
    # Royal fairy crown centerpiece!
    s.append(poly([
        (206, 472), (186, 336), (248, 392), (300, 298),
        (352, 392), (414, 336), (394, 472),
    ]))
    s.append(rrect(206, 462, 188, 42, 12))
    for jx, jy in ((186, 322), (300, 282), (414, 322)):
        s.append(oval(jx, jy, 18, 18))
    s.append(poly(reg_poly(300, 418, 30, 4, 0)))
    return s


def draw_40_scarab_jewel_symmetry():
    s = []
    # Ancient Egyptian winged scarab jewel amulet!
    # Radiant solar disc held between front legs at top
    s.append(oval(CX, 185, 62, 62))
    s.append(oval(CX, 185, 36, 36))
    for side in (-1, 1):
        # Multi-layered feathered royal falcon wings outstretched!
        s.append(poly([
            (CX + side * 66, 328), (CX + side * 256, 252), (CX + side * 268, 355),
            (CX + side * 224, 445), (CX + side * 72, 455),
        ]))
        # Horizontal feather rows
        s.append(line(CX + side * 78, 358, CX + side * 258, 312, sw=7))
        s.append(line(CX + side * 78, 405, CX + side * 242, 382, sw=7))
        # Curved legs embracing sun disc & base
        s.append(arc(CX + side * 72, 232, 48, 58, 180 if side < 0 else 270, 90, sw=9))
    # Jeweled scarab oval body in center
    s.append(oval(CX, 415, 86, 128))
    s.append(line(CX - 82, 362, CX + 82, 362, sw=8))
    s.append(line(CX, 362, CX, 542, sw=8))
    # Crescent lotus ornament at base
    s.append(oval(CX, 612, 76, 38))
    s.append(oval(CX, 612, 34, 22))
    return s


# ===========================================================================
# 41–50: LEAF & BOTANICAL PATTERNS
# ===========================================================================

def draw_41_tropical_monstera_leaf():
    s = []
    # Iconic giant Swiss-cheese tropical Monstera deliciosa leaf with split lobes!
    s.append(rrect(286, 565, 28, 124, 12))
    s.append(smooth_poly([
        (300, 122), (402, 168), (478, 255), (412, 288), (496, 336),
        (488, 442), (402, 438), (468, 505), (415, 588), (300, 582),
        (185, 588), (132, 505), (198, 438), (112, 442), (104, 336),
        (188, 288), (122, 255), (198, 168),
    ]))
    # Central leaf vein + fenestration holes!
    s.append(line(300, 148, 300, 582, sw=8))
    for side in (-1, 1):
        s.append(rot_oval(300 + side * 86, 265, 34, 18, side * -22))
        s.append(rot_oval(300 + side * 98, 378, 38, 20, side * -12))
        s.append(rot_oval(300 + side * 82, 495, 32, 18, side * 12))
    return s


def draw_42_autumn_maple_leaf():
    s = []
    # Classic bold 5-lobe Canadian autumn maple leaf with crisp veins!
    s.append(rrect(288, 542, 24, 142, 10))
    s.append(poly([
        (300, 118), (336, 212), (374, 188), (358, 285),
        (438, 242), (432, 295), (508, 308), (462, 368),
        (492, 412), (392, 442), (425, 495), (322, 498),
        (312, 548), (288, 548), (278, 498),
        (175, 495), (208, 442), (108, 412), (138, 368),
        (92, 308), (168, 295), (162, 242), (242, 285),
        (226, 188), (264, 212),
    ]))
    # 5 main leaf veins
    s.append(line(300, 542, 300, 168, sw=7))
    s.append(line(300, 468, 152, 326, sw=6))
    s.append(line(300, 468, 448, 326, sw=6))
    s.append(line(300, 498, 198, 472, sw=6))
    s.append(line(300, 498, 402, 472, sw=6))
    return s


def draw_43_fern_frond_spiral():
    s = []
    # Gracefully curving fiddlehead fern frond with symmetric paired leaflets!
    spine = catmull_open([(300, 678), (282, 542), (268, 398), (305, 258), (382, 185), (432, 225), (395, 272)])
    for i in range(len(spine) - 1):
        s.append(line(spine[i][0], spine[i][1], spine[i + 1][0], spine[i + 1][1], sw=9))
    # Paired lush fern leaflets rising along stem
    rows = [
        (292, 608, 128, 32), (282, 536, 138, 32), (272, 462, 134, 30),
        (272, 388, 118, 28), (288, 318, 96, 24), (318, 254, 72, 20),
    ]
    for fx, fy, fw, fh in rows:
        s.append(rot_oval(fx - fw * 0.68, fy - 12, fw * 0.65, fh, 18))
        s.append(rot_oval(fx + fw * 0.68, fy - 12, fw * 0.65, fh, -18))
    # Curled spiral fiddlehead bud at top!
    s.append(oval(396, 232, 44, 44))
    s.append(oval(396, 232, 20, 20))
    return s


def draw_44_acorn_oak_wreath():
    s = []
    # Circular autumn wreath of alternating oak leaves & plump acorns!
    s.append(oval(CX, CY, 198, 198, fill="none", sw=12))
    # 6 oak leaves around wreath
    for i in range(6):
        ang = i * 60
        s.append(radial_petal(CX, CY, 148, 258, 44, ang))
    # 6 plump acorns with cross-hatched caps in between!
    for i in range(6):
        ang = math.radians(i * 60 + 30)
        ax, ay = CX + 196 * math.cos(ang), CY + 196 * math.sin(ang)
        s.append(oval(ax, ay + 14, 34, 42))
        s.append(rrect(ax - 38, ay - 30, 76, 32, 14))
    # Center giant hero acorn medallion!
    s.append(oval(CX, CY + 22, 66, 78))
    s.append(rrect(CX - 74, CY - 56, 148, 52, 22))
    s.append(rrect(CX - 12, CY - 92, 24, 40, 8))
    return s


def draw_45_four_leaf_lucky_clover():
    s = []
    # Big joyful four-leaf clover with curved stem & heart-shaped leaves!
    # Curved stem at bottom
    stem = catmull_open([(300, 412), (288, 535), (242, 635), (186, 682)])
    s.append(poly(ribbon_pts(stem, [14] * len(stem))))
    # 4 heart-shaped shamrock leaves radiating diagonally!
    for ang in (-45, 45, 135, 225):
        rad = math.radians(ang)
        ca, sa = math.cos(rad), math.sin(rad)
        px, py = -sa, ca
        leaf = [
            (CX + 18 * ca, CY + 18 * sa),
            (CX + 115 * ca + 86 * px, CY + 115 * sa + 86 * py),
            (CX + 216 * ca + 64 * px, CY + 216 * sa + 64 * py),
            (CX + 178 * ca, CY + 178 * sa),
            (CX + 216 * ca - 64 * px, CY + 216 * sa - 64 * py),
            (CX + 115 * ca - 86 * px, CY + 115 * sa - 86 * py),
        ]
        s.append(smooth_poly(leaf, steps=4))
        s.append(line(CX + 24 * ca, CY + 24 * sa, CX + 158 * ca, CY + 158 * sa, sw=6))
    s.append(oval(CX, CY, 26, 26))
    return s


def draw_46_bamboo_stalk_lattice():
    s = []
    # Zen circular garden window framing 3 segmented bamboo stalks & crisp leaves!
    s.append(oval(CX, CY, 250, 250))
    # 3 vertical segmented bamboo culms
    for bx, bw, tilt in ((198, 42, -8), (300, 48, 0), (402, 42, 8)):
        for seg_y in (202, 326, 450, 568):
            s.append(rrect(bx - bw / 2 + tilt * ((seg_y - 400) / 200.0), seg_y - 54, bw, 108, 12))
            s.append(rrect(bx - bw / 2 - 6 + tilt * ((seg_y - 400) / 200.0), seg_y - 60, bw + 12, 16, 6))
    # Sweeping pointed bamboo leaf clusters sprouting from nodes!
    leaves = [
        (162, 268, 68, 18, 28), (156, 312, 62, 16, -18),
        (438, 298, 68, 18, -28), (446, 342, 62, 16, 18),
        (246, 488, 66, 18, 32), (356, 222, 66, 18, -32),
    ]
    for lx, ly, rx, ry, la in leaves:
        s.append(rot_oval(lx, ly, rx, ry, la))
    return s


def draw_47_pine_cone_scales():
    s = []
    # Pine needle branch fanning out behind a giant scalloped evergreen pine cone!
    for ang in (-145, -125, -105, -75, -55, -35):
        rad = math.radians(ang)
        s.append(line(CX, 226, CX + 205 * math.cos(rad), 226 + 205 * math.sin(rad), sw=7))
    # Layered overlapping diamond/scallop pine cone scales (top to bottom)
    rows = [
        (225, 2, 56), (295, 3, 68), (372, 4, 72),
        (452, 4, 72), (532, 3, 66), (602, 2, 54), (656, 1, 46),
    ]
    for y, count, sp in rows:
        start_x = CX - (count - 1) * sp * 0.5
        for k in range(count):
            sx = start_x + k * sp
            s.append(smooth_poly([
                (sx, y - 48), (sx + 42, y - 6), (sx, y + 48), (sx - 42, y - 6),
            ]))
    return s


def draw_48_ginkgo_fan_leaves():
    s = []
    # Three artistic overlapping Japanese Ginkgo Biloba fan-shaped leaves!
    def ginkgo_leaf(cx, cy, r, ang_deg):
        rad = math.radians(ang_deg)
        ca, sa = math.cos(rad), math.sin(rad)
        # Stem
        out = [line(cx, cy, cx - 125 * ca, cy - 125 * sa, sw=9)]
        # Fan arc with iconic central cleft notch
        pts = [(cx, cy)]
        for i in range(11):
            a = math.radians(ang_deg - 62 + i * 5.8)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        # Center notch dip
        pts.append((cx + r * 0.72 * ca, cy + r * 0.72 * sa))
        for i in range(11):
            a = math.radians(ang_deg + 4 + i * 5.8)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        out.append(poly(pts))
        # Fine radiating fan veins
        for off in (-40, -20, 20, 40):
            a = math.radians(ang_deg + off)
            out.append(line(cx, cy, cx + r * 0.88 * math.cos(a), cy + r * 0.88 * math.sin(a), sw=5))
        return out

    s.extend(ginkgo_leaf(205, 512, 185, -118))
    s.extend(ginkgo_leaf(395, 512, 185, -62))
    s.extend(ginkgo_leaf(300, 398, 212, -90))
    return s


def draw_49_vine_berry_wreath():
    s = []
    # Circular botanical wreath with paired leaves, clusters of berries, and a ribbon bow at bottom!
    s.append(oval(CX, 376, 186, 186, fill="none", sw=10))
    for i in range(12):
        ang = i * 30
        rad = math.radians(ang)
        bx, by = CX + 186 * math.cos(rad), 376 + 186 * math.sin(rad)
        # Outer & inner angled leaf pairs
        s.append(rot_oval(CX + 224 * math.cos(rad), 376 + 224 * math.sin(rad), 36, 18, ang + 28))
        s.append(rot_oval(CX + 148 * math.cos(rad), 376 + 148 * math.sin(rad), 32, 16, ang - 28))
        if i % 2 == 0 and i != 3:
            s.append(oval(bx, by, 18, 18))
    # Big flowing festive ribbon bow at bottom of wreath!
    s.append(poly([(300, 562), (235, 678), (278, 662), (300, 588)]))
    s.append(poly([(300, 562), (365, 678), (322, 662), (300, 588)]))
    s.append(rot_oval(232, 558, 66, 36, 16))
    s.append(rot_oval(368, 558, 66, 36, -16))
    s.append(oval(300, 562, 28, 28))
    return s


def draw_50_cactus_terrarium_pattern():
    s = []
    # Geometric glass diamond terrarium holding cute desert cacti & succulents!
    # Hanging loop & hexagonal prism glass frame
    s.append(oval(CX, 128, 22, 22))
    s.append(poly([(300, 148), (496, 315), (448, 612), (152, 612), (104, 315)]))
    s.append(line(104, 315, 496, 315, sw=6))
    # Layered desert sand waves at base of terrarium
    s.append(line(132, 505, 468, 505, sw=7))
    pts = catmull_open([(140, 556), (222, 536), (300, 568), (378, 536), (460, 556)])
    for i in range(len(pts) - 1):
        s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=7))
    # Tall ribbed saguaro cactus in center + cute round barrel cactus + blooming lotus succulent!
    s.append(rrect(264, 265, 72, 240, 36))
    s.append(rrect(202, 345, 72, 42, 20))
    s.append(rrect(202, 295, 42, 82, 20))
    s.append(rrect(326, 368, 72, 42, 20))
    s.append(rrect(356, 318, 42, 82, 20))
    # Round flowering cactus on left
    s.append(oval(182, 468, 46, 42))
    s.append(poly(star_pts(182, 422, 22, 10, 5, -90)))
    # Succulent rosette on right
    for i in range(6):
        s.append(radial_petal(412, 468, 12, 52, 18, i * 60))
    s.append(oval(412, 468, 16, 16))
    return s


MANDALA_BUNDLE_PART_1 = [
    ("Lotus Blossom Mandala", "Flower Mandalas", draw_01_lotus_blossom_mandala),
    ("Daisy Ring Mandala", "Flower Mandalas", draw_02_daisy_ring_mandala),
    ("Sunflower Burst Art", "Flower Mandalas", draw_03_sunflower_burst_art),
    ("Rose Rosette Mandala", "Flower Mandalas", draw_04_rose_rosette_mandala),
    ("Tulip Petal Wheel", "Flower Mandalas", draw_05_tulip_petal_wheel),
    ("Cherry Blossom Circle", "Flower Mandalas", draw_06_cherry_blossom_circle),
    ("Hibiscus Spiral Bloom", "Flower Mandalas", draw_07_hibiscus_spiral_bloom),
    ("Marigold Fiesta Ring", "Flower Mandalas", draw_08_marigold_fiesta_ring),
    ("Dahlia Layered Wheel", "Flower Mandalas", draw_09_dahlia_layered_wheel),
    ("Water Lily Pond Mandala", "Flower Mandalas", draw_10_water_lily_pond_mandala),
    ("Radiant Golden Sun", "Star & Sun Mandalas", draw_11_radiant_golden_sun),
    ("Crescent Moon & Stars", "Star & Sun Mandalas", draw_12_crescent_moon_stars),
    ("Nautical Compass Rose", "Star & Sun Mandalas", draw_13_compass_rose_star),
    ("Eight-Point Celestial Star", "Star & Sun Mandalas", draw_14_eight_point_celestial),
    ("Shooting Star Medallion", "Star & Sun Mandalas", draw_15_shooting_star_medallion),
    ("Sun & Moon Eclipse Wheel", "Star & Sun Mandalas", draw_16_eclipse_corona_wheel),
    ("Snowflake Crystal Star", "Star & Sun Mandalas", draw_17_snowflake_crystal_star),
    ("Diamond Galaxy Burst", "Star & Sun Mandalas", draw_18_diamond_galaxy_burst),
    ("Astronomical Zodiac Wheel", "Star & Sun Mandalas", draw_19_twin_ring_zodiac_wheel),
    ("Northern Aurora Mandala", "Star & Sun Mandalas", draw_20_northern_aurora_mandala),
    ("Hexagon Honeycomb Tile", "Geometric Tiles", draw_21_hexagon_honeycomb_tile),
    ("Moroccan Quatrefoil Tile", "Geometric Tiles", draw_22_moroccan_quatrefoil_tile),
    ("Pinwheel Quilt Square", "Geometric Tiles", draw_23_pinwheel_quilt_square),
    ("Isometric Tumbling Cubes", "Geometric Tiles", draw_24_escher_tumbling_cubes),
    ("Celtic Interlace Knot", "Geometric Tiles", draw_25_celtic_interlace_knot),
    ("Chevron Zigzag Tapestry", "Geometric Tiles", draw_26_chevron_zigzag_tapestry),
    ("Concentric Diamond Mosaic", "Geometric Tiles", draw_27_concentric_diamond_mosaic),
    ("Triangle Kaleidoscope", "Geometric Tiles", draw_28_triangle_kaleidoscope),
    ("Alhambra Octagon Tile", "Geometric Tiles", draw_29_octagon_star_floor_tile),
    ("Scalloped Wave Scale Tile", "Geometric Tiles", draw_30_scalloped_fish_scale_tile),
    ("Monarch Butterfly Symmetry", "Butterfly & Wing Symmetry", draw_31_monarch_symmetry_wings),
    ("Swallowtail Garden Wings", "Butterfly & Wing Symmetry", draw_32_swallowtail_garden_wings),
    ("Dragonfly Glass Wings", "Butterfly & Wing Symmetry", draw_33_dragonfly_glass_wings),
    ("Luna Moth Night Wings", "Butterfly & Wing Symmetry", draw_34_luna_moth_night_wings),
    ("Peacock Feather Fan", "Butterfly & Wing Symmetry", draw_35_peacock_feather_fan),
    ("Twin Lovebirds Mirror", "Butterfly & Wing Symmetry", draw_36_twin_lovebirds_mirror),
    ("Ladybug on Garden Leaf", "Butterfly & Wing Symmetry", draw_37_ladybug_leaf_symmetry),
    ("Glowing Firefly Wings", "Butterfly & Wing Symmetry", draw_38_firefly_lantern_wings),
    ("Fairy Crown & Wings", "Butterfly & Wing Symmetry", draw_39_fairy_crown_wings),
    ("Royal Winged Scarab", "Butterfly & Wing Symmetry", draw_40_scarab_jewel_symmetry),
    ("Tropical Monstera Leaf", "Leaf & Botanical Patterns", draw_41_tropical_monstera_leaf),
    ("Autumn Maple Leaf", "Leaf & Botanical Patterns", draw_42_autumn_maple_leaf),
    ("Fiddlehead Fern Spiral", "Leaf & Botanical Patterns", draw_43_fern_frond_spiral),
    ("Acorn & Oak Wreath", "Leaf & Botanical Patterns", draw_44_acorn_oak_wreath),
    ("Four-Leaf Lucky Clover", "Leaf & Botanical Patterns", draw_45_four_leaf_lucky_clover),
    ("Zen Bamboo Garden Window", "Leaf & Botanical Patterns", draw_46_bamboo_stalk_lattice),
    ("Evergreen Pine Cone Scales", "Leaf & Botanical Patterns", draw_47_pine_cone_scales),
    ("Japanese Ginkgo Fan Leaves", "Leaf & Botanical Patterns", draw_48_ginkgo_fan_leaves),
    ("Berry & Ribbon Wreath", "Leaf & Botanical Patterns", draw_49_vine_berry_wreath),
    ("Desert Cactus Terrarium", "Leaf & Botanical Patterns", draw_50_cactus_terrarium_pattern),
]
