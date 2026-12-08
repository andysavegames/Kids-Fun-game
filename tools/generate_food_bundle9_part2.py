#!/usr/bin/env python3
"""
Generates Color Fill Bundle 9: Yummy Food, Baking & Kitchen (Part 2 — Drawings 51–100 + Exporter).

Combines FOOD_BUNDLE_PART_1 (b9_001..b9_050) + FOOD_BUNDLE_PART_2 (b9_051..b9_100) into
100 truly unique, crisp classroom coloring pages, renders all 100 600x800 PNGs,
writes bundle-9/manifest.json, bundle-9/README.md, app/src/main/assets/bundle_9_recipes.json,
and updates bundles/catalog.json.
"""

from concurrent.futures import ThreadPoolExecutor
import json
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
from generate_food_bundle9_part1 import FOOD_BUNDLE_PART_1


# ===========================================================================
# 51–60: PIZZA & PASTA
# ===========================================================================

def draw_51_pepperoni_pizza_slice():
    s = []
    # Puffy golden outer crust arc along the top
    crust_top = []
    for i in range(13):
        t = i / 12.0
        ang = math.radians(-130 + t * 80)
        crust_top.append((300 + 275 * math.cos(ang), 435 + 275 * math.sin(ang)))
    crust_bot = []
    for i in range(12, -1, -1):
        t = i / 12.0
        ang = math.radians(-130 + t * 80)
        crust_bot.append((300 + 215 * math.cos(ang), 435 + 215 * math.sin(ang)))
    s.append(poly(crust_top + crust_bot))
    # Melted triangular cheese slice pointing down
    s.append(poly([
        (162, 270), (438, 270), (318, 665), (282, 665),
    ]))
    # Oozing cheese drips on both sides
    s.append(smooth_poly([(188, 355), (156, 392), (176, 438), (212, 405)]))
    s.append(smooth_poly([(412, 368), (446, 405), (424, 452), (388, 415)]))
    # Round pepperoni slices
    for px, py, pr in ((245, 342, 32), (355, 348, 32), (300, 445, 34), (255, 522, 26), (342, 528, 24)):
        s.append(oval(px, py, pr, pr))
    # Cute basil leaves & mushroom bit
    s.append(rot_oval(300, 315, 22, 12, -18))
    s.append(rot_oval(302, 588, 20, 11, 22))
    return s


def draw_52_whole_family_pizza():
    s = []
    # Wooden round serving board with handle at bottom
    s.append(rrect(268, 610, 64, 92, 18))
    s.append(oval(300, 390, 242, 242))
    # Golden pizza crust ring & cheese interior
    s.append(oval(300, 390, 218, 218))
    s.append(oval(300, 390, 182, 182))
    # 8 slice cut lines radiating from center
    for i in range(4):
        ang = math.radians(i * 45)
        x1 = 300 + 182 * math.cos(ang)
        y1 = 390 + 182 * math.sin(ang)
        x2 = 300 - 182 * math.cos(ang)
        y2 = 390 - 182 * math.sin(ang)
        s.append(line(x1, y1, x2, y2, sw=6))
    # Alternating toppings per slice (pepperoni circles & bell pepper ovals)
    for i in range(8):
        ang = math.radians(i * 45 + 22.5)
        tx = 300 + 112 * math.cos(ang)
        ty = 390 + 112 * math.sin(ang)
        if i % 2 == 0:
            s.append(oval(tx, ty, 24, 24))
        else:
            s.append(rot_oval(tx, ty, 24, 14, i * 45))
        ix = 300 + 58 * math.cos(ang)
        iy = 390 + 58 * math.sin(ang)
        s.append(oval(ix, iy, 12, 12))
    return s


def draw_53_spaghetti_meatballs():
    s = []
    # Rising hot steam curls
    for sx in (225, 300, 375):
        pts = catmull_open([(sx, 268), (sx - 18, 222), (sx + 18, 178), (sx, 136)])
        for i in range(len(pts) - 1):
            s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=6))
    # Fork twirling pasta on right
    s.append(poly([(465, 208), (492, 222), (428, 368), (402, 355)]))
    for ox in (-14, 0, 14):
        s.append(line(415 + ox, 358, 395 + ox, 405, sw=6))
    # Wide rimmed oval dinner plate
    s.append(oval(300, 520, 244, 112))
    s.append(oval(300, 520, 198, 82))
    # Mound of tangled spaghetti noodles
    s.append(smooth_poly([
        (122, 518), (142, 412), (218, 348), (300, 326),
        (382, 348), (458, 412), (478, 518), (395, 558), (205, 558),
    ]))
    # Swirly noodle wave lines across mound
    for wy in (405, 452, 498):
        pts = catmull_open([(158, wy), (222, wy - 18), (300, wy + 18), (378, wy - 18), (442, wy)])
        for i in range(len(pts) - 1):
            s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=6))
    # 5 plump meatballs nestled on top
    for mx, my in ((228, 392), (300, 368), (372, 395), (262, 448), (344, 452)):
        s.append(oval(mx, my, 36, 32))
    # Twin basil leaves on top meatball
    s.append(rot_oval(276, 330, 26, 13, -24))
    s.append(rot_oval(324, 330, 26, 13, 24))
    return s


def draw_54_farfalle_bow_pasta():
    s = []
    # Giant joyful bow-tie farfalle pasta centerpiece + 2 smaller floating bows!
    def bowtie(cx, cy, sx, sy, ang_deg=0):
        pts = [
            (-sx, -sy), (-sx * 0.88, -sy * 0.65), (-sx, -sy * 0.35), (-sx * 0.88, 0),
            (-sx, sy * 0.35), (-sx * 0.88, sy * 0.65), (-sx, sy),
            (-sx * 0.18, sy * 0.28), (sx * 0.18, sy * 0.28),
            (sx, sy), (sx * 0.88, sy * 0.65), (sx, sy * 0.35), (sx * 0.88, 0),
            (sx, -sy * 0.35), (sx * 0.88, -sy * 0.65), (sx, -sy),
            (sx * 0.18, -sy * 0.28), (-sx * 0.18, -sy * 0.28),
        ]
        rad = math.radians(ang_deg)
        ca, sa = math.cos(rad), math.sin(rad)
        rot = [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]
        out = [poly(rot)]
        # Pinched center ridges
        for dy in (-sy * 0.14, 0, sy * 0.14):
            x1, y1 = -sx * 0.42, dy * 1.4
            x2, y2 = sx * 0.42, dy * 1.4
            out.append(line(
                cx + x1 * ca - y1 * sa, cy + x1 * sa + y1 * ca,
                cx + x2 * ca - y2 * sa, cy + x2 * sa + y2 * ca, sw=6
            ))
        return out

    s.extend(bowtie(300, 415, 205, 130, 0))
    s.extend(bowtie(165, 205, 86, 54, -22))
    s.extend(bowtie(435, 622, 86, 54, 18))
    # Cute cherry tomato & basil accent
    s.append(oval(445, 212, 40, 38))
    s.append(oval(158, 618, 38, 36))
    return s


def draw_55_macaroni_cheese_bowl():
    s = []
    # Spoon resting in bowl
    s.append(poly([(415, 368), (482, 222), (512, 236), (446, 376)]))
    # Mound of plump curved macaroni elbows piled high!
    def elbow(cx, cy, r, ang_deg):
        pts_o, pts_i = [], []
        for i in range(9):
            a = math.radians(ang_deg + i * 20)
            pts_o.append((cx + (r + 16) * math.cos(a), cy + (r + 16) * math.sin(a)))
        for i in range(8, -1, -1):
            a = math.radians(ang_deg + i * 20)
            pts_i.append((cx + max(8, r - 14) * math.cos(a), cy + max(8, r - 14) * math.sin(a)))
        return poly(pts_o + pts_i)

    s.append(smooth_poly([(128, 418), (188, 315), (300, 286), (412, 315), (472, 418)]))
    for mx, my, mr, ma in (
        (210, 385, 28, 190), (295, 355, 30, 205), (382, 382, 28, 175),
        (252, 408, 26, 210), (345, 408, 26, 160), (302, 318, 24, 190),
    ):
        s.append(elbow(mx, my, mr, ma))
    # Cozy striped deep bowl
    s.append(smooth_poly([(86, 416), (514, 416), (478, 595), (392, 662), (208, 662), (122, 595)]))
    s.append(rrect(210, 660, 180, 32, 12))
    s.append(line(108, 488, 492, 488, sw=7))
    s.append(line(128, 558, 472, 558, sw=7))
    return s


def draw_56_layered_lasagna_square():
    s = []
    # Serving plate beneath slice
    s.append(oval(300, 588, 242, 74))
    # 3D angled lasagna square block (top + front + right side)
    # Top golden bubbly melted cheese face
    s.append(poly([(145, 298), (385, 248), (492, 322), (255, 382)]))
    # Bubbly melted cheese ovals on top
    s.append(rot_oval(278, 312, 46, 20, -12))
    s.append(rot_oval(372, 302, 36, 16, -10))
    # Front cutaway face showing wavy pasta sheets + sauce + cheese layers!
    s.append(poly([(145, 298), (255, 382), (255, 586), (145, 502)]))
    # Right cutaway face
    s.append(poly([(255, 382), (492, 322), (492, 526), (255, 586)]))
    # Horizontal lasagna layer divider stripes on BOTH cutaway faces
    for frac in (0.25, 0.50, 0.75):
        yL = 298 + frac * 204
        yM = 382 + frac * 204
        yR = 322 + frac * 204
        s.append(line(145, yL, 255, yM, sw=8))
        s.append(line(255, yM, 492, yR, sw=8))
    # Basil sprig garnish on top
    s.append(rot_oval(318, 264, 34, 16, -25))
    s.append(rot_oval(358, 272, 32, 15, 18))
    return s


def draw_57_stuffed_ravioli_pillows():
    s = []
    # Three cheerful scalloped square ravioli pasta pillows stacked artistically!
    def ravioli_square(cx, cy, half, ang_deg):
        pts = []
        n = 5
        # 4 scalloped sides
        for side in range(4):
            for i in range(n):
                t = i / float(n)
                t_mid = (i + 0.5) / float(n)
                if side == 0:
                    p1 = (-half + 2 * half * t, -half)
                    pm = (-half + 2 * half * t_mid, -half - 14)
                elif side == 1:
                    p1 = (half, -half + 2 * half * t)
                    pm = (half + 14, -half + 2 * half * t_mid)
                elif side == 2:
                    p1 = (half - 2 * half * t, half)
                    pm = (half - 2 * half * t_mid, half + 14)
                else:
                    p1 = (-half, half - 2 * half * t)
                    pm = (-half - 14, half - 2 * half * t_mid)
                pts.append(p1)
                pts.append(pm)
        rad = math.radians(ang_deg)
        ca, sa = math.cos(rad), math.sin(rad)
        rot = [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]
        return [poly(rot), rot_oval(cx, cy, half * 0.56, half * 0.56, ang_deg)]

    s.extend(ravioli_square(215, 285, 92, -14))
    s.extend(ravioli_square(395, 348, 92, 16))
    s.extend(ravioli_square(288, 532, 102, -6))
    # Garnish herb leaf & tomato dots
    s.append(rot_oval(418, 565, 42, 20, -28))
    s.append(oval(135, 535, 22, 22))
    return s


def draw_58_garlic_breadsticks_basket():
    s = []
    # 5 tall golden breadsticks fanning up from wicker basket!
    sticks = [
        (165, 208, -16), (232, 165, -8), (300, 148, 0),
        (368, 165, 8), (435, 208, 16),
    ]
    for sx, sy, ang in sticks:
        rad = math.radians(ang)
        ca, sa = math.cos(rad), math.sin(rad)
        hw, hh = 26, 155
        corners = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]
        pts = [(sx + x * ca - y * sa, sy + 140 + x * sa + y * ca) for x, y in corners]
        s.append(poly(pts))
        # Herb speckles on breadstick
        s.append(oval(sx, sy + 72, 7, 7))
        s.append(oval(sx + 5, sy + 128, 7, 7))
    # Woven gingham napkin overhanging basket rim
    s.append(poly([
        (106, 412), (494, 412), (518, 492), (455, 468),
        (392, 502), (300, 468), (208, 502), (145, 468), (82, 492),
    ]))
    # Woven bread basket body
    s.append(poly([(106, 442), (494, 442), (446, 658), (154, 658)]))
    for wy in (506, 564, 616):
        s.append(line(122, wy, 478, wy, sw=6))
    for wx in (202, 300, 398):
        s.append(line(wx, 468, wx, 658, sw=6))
    return s


def draw_59_wood_fired_pizza_oven():
    s = []
    # Brick chimney rising from oven dome
    s.append(rrect(256, 118, 88, 115, 8))
    s.append(rrect(240, 110, 120, 26, 8))
    # Stone hearth base table with arched firewood alcove!
    s.append(rrect(76, 498, 448, 42, 12))
    s.append(rrect(98, 540, 404, 152, 10))
    # Firewood storage arch + stacked logs underneath
    arch_pts = [(196, 692), (196, 608)]
    for i in range(13):
        ang = math.radians(180 + i * 15)
        arch_pts.append((300 + 104 * math.cos(ang), 608 + 52 * math.sin(ang)))
    arch_pts.append((404, 692))
    s.append(poly(arch_pts))
    for lx, ly in ((248, 662), (300, 662), (352, 662), (274, 618), (326, 618)):
        s.append(oval(lx, ly, 24, 24))
    # Classic arched brick pizza oven dome
    dome = [(94, 498)]
    for i in range(19):
        ang = math.radians(180 + i * 10)
        dome.append((300 + 206 * math.cos(ang), 498 + 258 * math.sin(ang)))
    dome.append((506, 498))
    s.append(poly(dome))
    # Arched brick opening mouth + roaring flame & pizza inside!
    mouth = [(186, 498), (186, 412)]
    for i in range(13):
        ang = math.radians(180 + i * 15)
        mouth.append((300 + 114 * math.cos(ang), 412 + 95 * math.sin(ang)))
    mouth.append((414, 498))
    s.append(poly(mouth))
    # Pizza baking on peel inside mouth + playful fire tongue
    s.append(oval(300, 466, 78, 22))
    s.append(smooth_poly([(268, 442), (285, 378), (304, 408), (322, 362), (338, 442)]))
    return s


def draw_60_classic_cheese_calzone():
    s = []
    # Half-moon folded calzone pocket with braided crimped crust edge!
    # Main domed semicircle body
    body = [(92, 512)]
    for i in range(19):
        ang = math.radians(180 + i * 10)
        body.append((300 + 208 * math.cos(ang), 512 + 235 * math.sin(ang)))
    body.append((508, 512))
    s.append(poly(body))
    # Crimped braided crust scallops along the entire curved edge!
    for i in range(11):
        ang = math.radians(188 + i * 16.4)
        cx = 300 + 204 * math.cos(ang)
        cy = 512 + 230 * math.sin(ang)
        s.append(oval(cx, cy, 24, 24))
    # 3 diagonal steam vent slashes across the golden top
    for ox in (-72, 0, 72):
        s.append(rot_oval(300 + ox, 392, 16, 48, 24))
    # Marinara dipping sauce ramekin cup in front!
    s.append(poly([(222, 578), (378, 578), (358, 672), (242, 672)]))
    s.append(oval(300, 578, 78, 22))
    return s


# ===========================================================================
# 61–70: WORLD SNACKS & STREET FOOD
# ===========================================================================

def draw_61_double_cheeseburger():
    s = []
    # Bottom rounded toasted bun
    s.append(rrect(112, 558, 376, 86, 36))
    # Bottom grilled burger patty
    s.append(rrect(104, 496, 392, 66, 28))
    # Melted dripping cheddar cheese triangle layer
    s.append(poly([
        (106, 464), (494, 464), (484, 512), (412, 488),
        (345, 536), (275, 488), (195, 526), (118, 492),
    ]))
    # Top burger patty
    s.append(rrect(104, 405, 392, 64, 28))
    # Crisp wavy green lettuce ribbon
    lettuce = []
    for i in range(13):
        lx = 98 + i * (404 / 12.0)
        ly = 382 + (16 if i % 2 == 0 else -14)
        lettuce.append((lx, ly))
    for i in range(12, -1, -1):
        lx = 98 + i * (404 / 12.0)
        ly = 414 + (10 if i % 2 == 0 else -10)
        lettuce.append((lx, ly))
    s.append(poly(lettuce))
    # Two red tomato slices peeking out
    s.append(rrect(136, 336, 152, 38, 16))
    s.append(rrect(312, 336, 152, 38, 16))
    # Tall domed sesame-seed top bun!
    bun = [(108, 338)]
    for i in range(19):
        ang = math.radians(180 + i * 10)
        bun.append((300 + 192 * math.cos(ang), 338 + 168 * math.sin(ang)))
    bun.append((492, 338))
    s.append(poly(bun))
    # Sesame seeds on top dome
    for sx, sy, sa in ((225, 255, -20), (300, 225, 0), (375, 255, 20), (262, 292, -10), (338, 292, 10)):
        s.append(rot_oval(sx, sy, 16, 9, sa))
    return s


def draw_62_french_fries_box():
    s = []
    # Tall golden crispy french fries sticking out of the top at playful angles!
    fries = [
        (162, 192, 42, 210), (208, 148, 44, 240), (256, 128, 44, 260),
        (304, 138, 44, 250), (352, 152, 44, 235), (398, 195, 42, 205),
    ]
    for fx, fy, fw, fh in fries:
        s.append(rrect(fx, fy, fw, fh, 10))
    # Classic curved-top red fast-food fry carton!
    s.append(poly([
        (114, 345), (186, 392), (300, 412), (414, 392), (486, 345),
        (438, 668), (162, 668),
    ]))
    # Decorative vertical stripes & center badge oval on carton
    s.append(oval(300, 526, 78, 56))
    s.append(line(185, 410, 208, 668, sw=6))
    s.append(line(415, 410, 392, 668, sw=6))
    return s


def draw_63_mustard_hot_dog():
    s = []
    # Back split hot dog bun half
    s.append(rot_oval(282, 378, 236, 74, -26))
    # Plump grilled sausage frankfurter peeking past both ends of bun!
    s.append(rot_oval(300, 405, 262, 54, -26))
    # Front split hot dog bun half cradling sausage
    s.append(rot_oval(324, 438, 232, 70, -26))
    # Squiggly mustard ribbon zig-zagging right along the sausage!
    cl = []
    rad = math.radians(-26)
    ca, sa = math.cos(rad), math.sin(rad)
    for i in range(13):
        lx = -180 + i * 30
        ly = 24 if i % 2 == 0 else -24
        cl.append((300 + lx * ca - ly * sa, 405 + lx * sa + ly * ca))
    s.append(poly(ribbon_pts(cl, [11] * len(cl))))
    return s


def draw_64_crunchy_fiesta_taco():
    s = []
    # Fluffy fillings piled along the top arch of the folded taco!
    # Shredded lettuce puffs
    for lx, ly, lr in ((148, 372, 46), (225, 318, 52), (300, 296, 54), (375, 318, 52), (452, 372, 46)):
        s.append(oval(lx, ly, lr, lr * 0.85))
    # Diced tomato cubes & grated cheese wedges peeking over top
    s.append(rrect(198, 272, 48, 44, 10))
    s.append(rrect(352, 272, 48, 44, 10))
    s.append(poly([(276, 245), (324, 245), (300, 312)]))
    # Giant curved crispy golden taco shell semicircle in front!
    shell = [(82, 565)]
    for i in range(19):
        ang = math.radians(180 + i * 10)
        shell.append((300 + 218 * math.cos(ang), 565 + 225 * math.sin(ang)))
    shell.append((518, 565))
    s.append(poly(shell))
    # Toasted tortilla speckles across shell
    for tx, ty in ((182, 495), (255, 435), (345, 442), (415, 502), (300, 515)):
        s.append(oval(tx, ty, 14, 10))
    return s


def draw_65_steaming_ramen_bowl():
    s = []
    # Pair of chopsticks lifting wavy ramen noodles above the bowl!
    s.append(poly([(332, 132), (518, 178), (512, 198), (326, 152)]))
    s.append(poly([(322, 178), (516, 218), (512, 238), (318, 196)]))
    # Vertical wavy lifted noodle strands
    for nx in (338, 362, 386):
        pts = catmull_open([(nx, 165), (nx - 10, 238), (nx + 10, 312), (nx, 398)])
        for i in range(len(pts) - 1):
            s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=7))
    # Nori seaweed sheets standing on left side of bowl
    s.append(poly([(128, 398), (112, 255), (205, 245), (218, 398)]))
    # Halved soft-boiled ramen egg + pink narutomaki fish cake!
    s.append(rot_oval(232, 362, 48, 36, -15))
    s.append(oval(234, 365, 22, 18))
    s.append(oval(418, 378, 42, 34))
    s.append(arc(418, 378, 22, 18, 0, 300, sw=5))
    # Deep Japanese ceramic ramen bowl with geometric fret band
    s.append(smooth_poly([(82, 405), (518, 405), (482, 588), (392, 658), (208, 658), (118, 588)]))
    s.append(rrect(214, 656, 172, 34, 10))
    s.append(line(98, 466, 502, 466, sw=7))
    s.append(line(112, 514, 488, 514, sw=7))
    for gx in range(138, 470, 54):
        s.append(rrect(gx, 476, 30, 28, 4))
    return s


def draw_66_sushi_roll_chopsticks():
    s = []
    # Rectangular wooden sushi serving tray
    s.append(rrect(76, 526, 448, 96, 18))
    s.append(rrect(128, 622, 64, 34, 8))
    s.append(rrect(408, 622, 64, 34, 8))
    # Left nigiri sushi (oval rice pillow + curved fish slice + nori band)
    s.append(rrect(112, 442, 165, 86, 34))
    s.append(smooth_poly([(102, 452), (142, 392), (242, 392), (288, 452), (248, 476), (142, 476)]))
    s.append(rrect(178, 396, 36, 132, 6))
    # Right cylindrical maki sushi roll!
    s.append(rrect(325, 368, 152, 160, 28))
    s.append(oval(401, 374, 76, 34))
    s.append(oval(401, 374, 52, 22))
    s.append(oval(388, 374, 14, 10))
    s.append(oval(416, 374, 14, 10))
    # Floating pair of diagonal chopsticks above tray
    s.append(poly([(106, 228), (496, 148), (502, 166), (112, 246)]))
    s.append(poly([(114, 272), (502, 206), (506, 224), (118, 290)]))
    return s


def draw_67_steamed_dumpling_basket():
    s = []
    # Rising bamboo-steamer steam clouds
    for sx in (218, 300, 382):
        pts = catmull_open([(sx, 262), (sx - 18, 215), (sx + 18, 168), (sx, 122)])
        for i in range(len(pts) - 1):
            s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=7))
    # 3 plump pleated soup dumplings (baozi) nestled inside bamboo steamer!
    for dx, dy in ((208, 372), (392, 372), (300, 336)):
        s.append(smooth_poly([
            (dx - 76, dy + 38), (dx - 66, dy - 18), (dx - 18, dy - 56),
            (dx, dy - 72), (dx + 18, dy - 56), (dx + 66, dy - 18), (dx + 76, dy + 38),
        ]))
        for ang in (-32, 0, 32):
            rad = math.radians(ang)
            s.append(line(dx, dy - 58, dx + 38 * math.sin(rad), dy - 12, sw=5))
    # Round stacked bamboo steamer basket
    s.append(rrect(94, 412, 412, 228, 28))
    s.append(oval(300, 412, 206, 48))
    # Horizontal bamboo weave bands
    s.append(line(94, 492, 506, 492, sw=7))
    s.append(line(94, 566, 506, 566, sw=7))
    return s


def draw_68_twisted_bakery_pretzel():
    s = []
    # Iconic authentic twisted heart-knot German pretzel constructed from thick ribbons!
    # Outer heart loop
    cl_outer = [
        (300, 628), (175, 595), (96, 478), (112, 312), (205, 222),
        (300, 265), (395, 222), (488, 312), (504, 478), (425, 595), (300, 628),
    ]
    pts_o = catmull_open(cl_outer, steps=6)
    s.append(poly(ribbon_pts(pts_o, [34] * len(pts_o))))
    # Criss-crossing arms twisting through center
    arm1 = catmull_open([(148, 522), (242, 432), (345, 368), (445, 275)], steps=5)
    s.append(poly(ribbon_pts(arm1, [28] * len(arm1))))
    arm2 = catmull_open([(452, 522), (358, 432), (255, 368), (155, 275)], steps=5)
    s.append(poly(ribbon_pts(arm2, [28] * len(arm2))))
    # Coarse white sea-salt crystal squares sprinkled over the pretzel!
    for sx, sy in ((152, 305), (448, 305), (128, 465), (472, 465), (300, 398), (242, 608), (358, 608)):
        s.append(rrect(sx - 11, sy - 11, 22, 22, 4))
    return s


def draw_69_triangular_samosa_plate():
    s = []
    # Wide ceramic plate
    s.append(oval(300, 562, 248, 92))
    s.append(oval(300, 562, 204, 66))
    # Back crispy golden triangular samosa pastry
    s.append(smooth_poly([(285, 205), (468, 498), (218, 512)]))
    s.append(line(285, 225, 342, 492, sw=6))
    # Front plump triangular samosa pastry with crimped edges
    s.append(smooth_poly([(215, 248), (378, 542), (105, 548)]))
    s.append(line(215, 268, 248, 535, sw=6))
    # Tiny fried crust bubbles on samosas
    for bx, by in ((195, 422), (255, 472), (355, 412), (392, 458)):
        s.append(oval(bx, by, 12, 10))
    # Mint chutney dipping bowl on right!
    s.append(poly([(386, 488), (508, 488), (488, 578), (406, 578)]))
    s.append(oval(447, 488, 61, 22))
    s.append(rot_oval(447, 472, 24, 10, -18))
    return s


def draw_70_movie_popcorn_bucket():
    s = []
    # Overflowing fluffy cloud of buttered popcorn kernels at top!
    kernels = [
        (172, 312, 44), (235, 265, 48), (300, 232, 52), (365, 265, 48), (428, 312, 44),
        (215, 326, 44), (300, 305, 48), (385, 326, 44),
        (262, 198, 40), (342, 198, 40),
    ]
    for kx, ky, kr in kernels:
        s.append(oval(kx, ky, kr, kr * 0.9))
    # Tapered striped cinema popcorn tub
    s.append(poly([(124, 342), (476, 342), (428, 675), (172, 675)]))
    # Classic red-and-white vertical stripes on tub
    for i in range(1, 5):
        tx = 124 + i * (352 / 5.0)
        bx = 172 + i * (256 / 5.0)
        s.append(line(tx, 342, bx, 675, sw=7))
    # Scalloped cinema emblem badge in center
    s.append(rrect(212, 456, 176, 102, 26))
    s.append(poly(star_pts(300, 507, 34, 15, 5, -90)))
    return s


# ===========================================================================
# 71–80: SMOOTHIES & DRINKS
# ===========================================================================

def draw_71_tropical_berry_smoothie():
    s = []
    # Bent striped straw
    s.append(poly([(285, 242), (345, 112), (376, 126), (316, 255)]))
    s.append(poly([(345, 112), (425, 96), (432, 124), (362, 138)]))
    # Clear dome cup lid
    dome = [(146, 298)]
    for i in range(19):
        ang = math.radians(180 + i * 10)
        dome.append((300 + 154 * math.cos(ang), 298 + 115 * math.sin(ang)))
    dome.append((454, 298))
    s.append(poly(dome))
    s.append(rrect(134, 286, 332, 34, 14))
    # Tall clear tapered smoothie cup
    s.append(poly([(154, 320), (446, 320), (402, 668), (198, 668)]))
    # Layered berry smoothie wave bands inside cup!
    for wy in (432, 545):
        pts = catmull_open([(168, wy), (235, wy - 20), (300, wy + 18), (365, wy - 20), (432, wy)])
        for i in range(len(pts) - 1):
            s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=7))
    # Whole strawberry perched on the rim!
    s.append(smooth_poly([(102, 262), (156, 252), (186, 302), (146, 368), (94, 316)]))
    s.append(poly([(112, 256), (142, 232), (168, 258), (140, 274)]))
    return s


def draw_72_boba_bubble_tea():
    s = []
    # Extra-wide jumbo boba straw!
    s.append(rrect(274, 112, 52, 168, 8))
    # Flat sealed film lid rim
    s.append(rrect(132, 268, 336, 34, 14))
    # Cup body
    s.append(poly([(148, 302), (452, 302), (406, 672), (194, 672)]))
    # Creamy milk-tea liquid top line
    s.append(line(156, 362, 444, 362, sw=7))
    # Cute smiling kawaii face on cup!
    s.extend(eye(246, 446, 20, 2, -1))
    s.extend(eye(354, 446, 20, -2, -1))
    s.append(arc(300, 472, 28, 18, 15, 150, sw=7))
    # Pile of chewy round dark tapioca boba pearls lining the bottom!
    pearls = [
        (225, 636), (275, 636), (325, 636), (375, 636),
        (248, 590), (300, 590), (352, 590),
        (274, 548), (326, 548),
    ]
    for px, py in pearls:
        s.append(oval(px, py, 22, 22))
    return s


def draw_73_fresh_lemonade_pitcher():
    s = []
    # Large C-shaped curved glass pitcher handle on right
    handle_o = [(415, 295)]
    for i in range(13):
        ang = math.radians(-80 + i * 13.5)
        handle_o.append((415 + 106 * math.cos(ang), 432 + 132 * math.sin(ang)))
    handle_i = []
    for i in range(12, -1, -1):
        ang = math.radians(-80 + i * 13.5)
        handle_i.append((415 + 68 * math.cos(ang), 432 + 94 * math.sin(ang)))
    s.append(poly(handle_o + handle_i))
    # Pouring spout & glass pitcher silhouette
    s.append(smooth_poly([
        (126, 232), (186, 228), (415, 235), (432, 345),
        (456, 525), (415, 668), (185, 668), (144, 525), (168, 335),
    ]))
    # Lemonade wavy surface level
    pts = catmull_open([(168, 352), (238, 332), (300, 362), (362, 332), (432, 352)])
    for i in range(len(pts) - 1):
        s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=7))
    # Floating citrus lemon slices & square ice cubes inside!
    for lx, ly in ((248, 495), (358, 558)):
        s.append(oval(lx, ly, 50, 50))
        for k in range(6):
            ang = math.radians(k * 60)
            s.append(line(lx, ly, lx + 44 * math.cos(ang), ly + 44 * math.sin(ang), sw=5))
    s.append(rrect(322, 412, 54, 54, 10))
    s.append(rrect(206, 565, 52, 52, 10))
    return s


def draw_74_marshmallow_hot_cocoa():
    s = []
    # Rising hot cocoa steam waves
    for sx in (215, 290, 365):
        pts = catmull_open([(sx, 268), (sx - 16, 218), (sx + 16, 172), (sx, 126)])
        for i in range(len(pts) - 1):
            s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=7))
    # Big cozy mug handle on right
    ho, hi = [], []
    for i in range(13):
        ang = math.radians(-85 + i * 14)
        ho.append((415 + 108 * math.cos(ang), 478 + 105 * math.sin(ang)))
    for i in range(12, -1, -1):
        ang = math.radians(-85 + i * 14)
        hi.append((415 + 66 * math.cos(ang), 478 + 65 * math.sin(ang)))
    s.append(poly(ho + hi))
    # Fluffy mini marshmallows floating at top of mug!
    for mx, my in ((182, 312), (248, 292), (318, 302), (378, 318)):
        s.append(rrect(mx - 32, my - 26, 64, 52, 16))
    # Wide ceramic cocoa mug body
    s.append(rrect(112, 332, 316, 316, 42))
    # Festive winter snowflake / heart pattern band across mug!
    s.append(line(112, 422, 428, 422, sw=7))
    s.append(line(112, 558, 428, 558, sw=7))
    for hx in (185, 270, 355):
        s.append(smooth_poly([(hx, 526), (hx - 28, 492), (hx - 24, 462), (hx - 8, 458), (hx, 474), (hx + 8, 458), (hx + 24, 462), (hx + 28, 492)]))
    return s


def draw_75_milk_carton_glass():
    s = []
    # Classic gabled school milk carton on left!
    s.append(rrect(108, 152, 178, 34, 8))
    s.append(poly([(108, 186), (286, 186), (328, 292), (76, 292)]))
    s.append(line(202, 186, 232, 292, sw=7))
    s.append(rrect(76, 292, 252, 368, 12))
    s.append(line(232, 292, 232, 660, sw=7))
    # Cute cow-spot emblem on carton front
    s.append(oval(154, 455, 52, 62))
    s.append(oval(138, 435, 16, 14))
    s.append(oval(172, 475, 18, 16))
    # Tall matching glass of milk on right
    s.append(poly([(358, 428), (522, 428), (498, 660), (382, 660)]))
    s.append(oval(440, 428, 82, 22))
    s.append(oval(440, 488, 76, 18))
    return s


def draw_76_tropical_coconut_drink():
    s = []
    # Cute beach paper cocktail umbrella sticking out left!
    s.append(line(245, 342, 142, 152, sw=8))
    s.append(poly([(74, 215), (142, 138), (235, 162)]))
    s.append(line(142, 138, 158, 195, sw=6))
    # Striped drinking straw sticking out right
    s.append(poly([(345, 342), (425, 148), (455, 160), (375, 355)]))
    # Big round hairy coconut shell with sliced-open top rim!
    s.append(oval(300, 495, 188, 178))
    # Thick white coconut meat opening rim at top
    s.append(oval(300, 356, 142, 54))
    s.append(oval(300, 356, 108, 36))
    # Tropical hibiscus flower tucked on right rim!
    for i in range(5):
        ang = math.radians(i * 72)
        px = 452 + 34 * math.cos(ang)
        py = 385 + 34 * math.sin(ang)
        s.append(oval(px, py, 24, 24))
    s.append(oval(452, 385, 16, 16))
    return s


def draw_77_citrus_orange_juice():
    s = []
    # Citrus orange wheel perched on rim
    s.append(oval(432, 242, 74, 74))
    s.append(oval(432, 242, 58, 58))
    for k in range(8):
        ang = math.radians(k * 45)
        s.append(line(432, 242, 432 + 54 * math.cos(ang), 242 + 54 * math.sin(ang), sw=5))
    # Striped straw leaning left
    s.append(poly([(252, 298), (185, 128), (214, 118), (282, 292)]))
    # Tall faceted juice tumbler glass
    s.append(poly([(154, 255), (446, 255), (412, 668), (188, 668)]))
    s.append(oval(300, 255, 146, 30))
    # Juice surface & floating bubbles + ice cubes
    s.append(oval(300, 336, 138, 26))
    s.append(rrect(218, 412, 62, 62, 12))
    s.append(rrect(318, 468, 62, 62, 12))
    for bx, by, br in ((245, 565, 16), (345, 588, 14), (295, 522, 12)):
        s.append(oval(bx, by, br, br))
    return s


def draw_78_floral_ceramic_teapot():
    s = []
    # Curved S-shaped pouring spout on left
    s.append(smooth_poly([
        (178, 488), (105, 422), (76, 325), (106, 302), (138, 378), (195, 425),
    ]))
    # Large looped ear handle on right
    ho, hi = [], []
    for i in range(13):
        ang = math.radians(-85 + i * 14)
        ho.append((422 + 104 * math.cos(ang), 455 + 112 * math.sin(ang)))
    for i in range(12, -1, -1):
        ang = math.radians(-85 + i * 14)
        hi.append((422 + 66 * math.cos(ang), 455 + 72 * math.sin(ang)))
    s.append(poly(ho + hi))
    # Base pedestal foot
    s.append(rrect(198, 616, 204, 44, 16))
    # Plump round belly of teapot
    s.append(oval(300, 472, 162, 152))
    # Domed lid + round finial knob on top
    s.append(oval(300, 326, 98, 38))
    s.append(oval(300, 272, 32, 28))
    # Cheerful 6-petal flower painted right on teapot belly!
    for i in range(6):
        ang = math.radians(i * 60)
        s.append(oval(300 + 44 * math.cos(ang), 482 + 44 * math.sin(ang), 24, 24))
    s.append(oval(300, 482, 22, 22))
    return s


def draw_79_sparkling_soda_can():
    s = []
    # Fizzy splash droplets bursting from top pull-tab!
    for bx, by, br in ((232, 138, 16), (300, 108, 22), (368, 138, 16), (262, 178, 12), (338, 178, 12)):
        s.append(oval(bx, by, br, br))
    # Aluminum can top bevel + oval pull tab
    s.append(poly([(176, 212), (424, 212), (454, 272), (146, 272)]))
    s.append(oval(300, 212, 124, 26))
    s.append(rrect(274, 178, 52, 34, 14))
    # Main cylindrical soda can body + tapered base
    s.append(rrect(146, 272, 308, 362, 18))
    s.append(poly([(146, 622), (454, 622), (424, 672), (176, 672)]))
    # Dynamic diagonal lightning/wave graphic stripe across label!
    s.append(poly([(146, 405), (454, 345), (454, 452), (146, 512)]))
    s.append(poly(star_pts(300, 428, 48, 22, 5, -90)))
    return s


def draw_80_striped_ice_slushie():
    s = []
    # Curly twisty novelty straw!
    s.append(poly([(286, 218), (286, 118), (314, 118), (314, 218)]))
    s.append(oval(300, 162, 38, 22, fill="none", sw=8))
    # Big fluffy frozen slushie ice-crystal dome on top!
    s.append(smooth_poly([
        (132, 326), (146, 232), (222, 186), (300, 176),
        (378, 186), (454, 232), (468, 326),
    ]))
    # Cup rim & bold diagonal candy-striped tumbler cup
    s.append(rrect(122, 316, 356, 36, 16))
    s.append(poly([(148, 352), (452, 352), (402, 672), (198, 672)]))
    # 3 layered flavor stripes across slushie cup
    s.append(line(162, 432, 438, 432, sw=7))
    s.append(line(174, 515, 426, 515, sw=7))
    s.append(line(186, 595, 414, 595, sw=7))
    # Star sparkle decals on slushie dome
    s.append(poly(star_pts(225, 255, 22, 10, 4, -90)))
    s.append(poly(star_pts(375, 255, 22, 10, 4, -90)))
    return s


# ===========================================================================
# 81–90: BAKING TOOLS & KITCHEN
# ===========================================================================

def draw_81_puffy_chef_hat():
    s = []
    # Giant pleated billowy toque chef hat clouds!
    s.append(smooth_poly([
        (146, 468), (82, 375), (96, 252), (186, 198),
        (242, 142), (358, 142), (414, 198), (504, 252),
        (518, 375), (454, 468),
    ]))
    # Vertical fabric pleat creases inside puffy top
    s.append(line(215, 245, 235, 468, sw=7))
    s.append(line(300, 212, 300, 468, sw=7))
    s.append(line(385, 245, 365, 468, sw=7))
    # Crisp pleated headband cuff at base
    s.append(rrect(144, 465, 312, 168, 22))
    s.append(line(144, 588, 456, 588, sw=7))
    # Cute star badge in center of headband
    s.append(poly(star_pts(300, 526, 36, 16, 5, -90)))
    return s


def draw_82_wooden_rolling_pin():
    s = []
    # Diagonal classic wooden baker's rolling pin rolling out cookie dough!
    # Flat irregular rolled-out dough sheet on table behind pin
    s.append(smooth_poly([
        (82, 515), (155, 435), (295, 445), (435, 412),
        (515, 495), (495, 622), (335, 668), (145, 635),
    ]))
    # Star & heart shapes stamped into the dough!
    s.append(poly(star_pts(218, 558, 44, 20, 5, -90)))
    s.append(oval(392, 558, 42, 36))
    # Diagonal rolling pin cylinder + rounded end handles
    rad = math.radians(-28)
    ca, sa = math.cos(rad), math.sin(rad)

    def rot_box(cx, cy, hw, hh):
        c = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]
        return poly([(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in c])

    # Handles sticking out both ends
    s.append(rot_box(300 - 208 * ca, 342 - 208 * sa, 48, 26))
    s.append(rot_box(300 + 208 * ca, 342 + 208 * sa, 48, 26))
    # Main fat wooden barrel
    s.append(rot_box(300, 342, 158, 54))
    # Wood grain accent lines along barrel
    for gy in (-20, 18):
        x1, y1 = -125, gy
        x2, y2 = 125, gy
        s.append(line(
            300 + x1 * ca - y1 * sa, 342 + x1 * sa + y1 * ca,
            300 + x2 * ca - y2 * sa, 342 + x2 * sa + y2 * ca, sw=6
        ))
    return s


def draw_83_wire_balloon_whisk():
    s = []
    # Ergonomic rounded whisk handle + hanging loop at top
    s.append(oval(300, 128, 24, 24))
    s.append(rrect(264, 142, 72, 212, 30))
    s.append(rrect(252, 336, 96, 36, 12))
    # Concentric balloon whisk wire loops fanning down!
    s.append(smooth_poly([(264, 372), (122, 485), (156, 642), (300, 682), (444, 642), (478, 485), (336, 372)]))
    s.append(smooth_poly([(276, 372), (178, 495), (204, 636), (300, 676), (396, 636), (422, 495), (324, 372)]))
    s.append(smooth_poly([(288, 372), (236, 505), (252, 638), (300, 672), (348, 638), (364, 505), (312, 372)]))
    s.append(line(300, 372, 300, 672, sw=7))
    return s


def draw_84_stand_kitchen_mixer():
    s = []
    # Heavy curved pedestal base & stand column on right
    s.append(rrect(108, 616, 392, 66, 24))
    s.append(poly([(372, 616), (398, 285), (492, 285), (478, 616)]))
    # Rounded tilting motor head extending left!
    s.append(rrect(112, 182, 386, 148, 72))
    # Speed dial knob on side of motor head
    s.append(oval(406, 256, 38, 38))
    s.append(oval(406, 256, 16, 16))
    # Decorative chrome band across motor head
    s.append(line(126, 256, 352, 256, sw=7))
    # Paddle beater shaft dropping into bowl
    s.append(rrect(236, 330, 26, 98, 8))
    s.append(oval(249, 442, 46, 46))
    # Big shiny stainless-steel mixing bowl with side handle!
    s.append(oval(122, 502, 42, 46))
    s.append(smooth_poly([(124, 418), (376, 418), (358, 592), (315, 622), (185, 622), (142, 592)]))
    s.append(rrect(112, 408, 276, 28, 12))
    return s


def draw_85_oven_mitt_spatula():
    s = []
    # Silicone baker's spatula crossed behind the oven mitt!
    s.append(poly([(368, 126), (488, 148), (465, 315), (345, 292)]))
    s.append(poly([(392, 305), (432, 312), (368, 658), (328, 652)]))
    # Quilted padded oven mitt on left with thumb sticking right!
    s.append(smooth_poly([
        (114, 592), (104, 345), (124, 212), (218, 178), (305, 222),
        (318, 355), (378, 312), (422, 348), (392, 428), (325, 478),
        (325, 592),
    ]))
    # Quilted cuff band at bottom + hanging loop
    s.append(rrect(104, 568, 232, 74, 18))
    s.append(oval(128, 658, 24, 24))
    # Diamond quilting lines on mitt face
    for y in (275, 355, 435, 515):
        s.append(line(124, y, 298, y, sw=5))
    for x in (176, 246):
        s.append(line(x, 212, x, 568, sw=5))
    return s


def draw_86_pocket_kitchen_apron():
    s = []
    # Neck strap arch loop at top
    neck_o, neck_i = [], []
    for i in range(17):
        ang = math.radians(180 + i * 11.25)
        neck_o.append((300 + 96 * math.cos(ang), 232 + 115 * math.sin(ang)))
    for i in range(16, -1, -1):
        ang = math.radians(180 + i * 11.25)
        neck_i.append((300 + 68 * math.cos(ang), 232 + 86 * math.sin(ang)))
    s.append(poly(neck_o + neck_i))
    # Left & right flowing waist tie ribbons
    s.append(poly([(135, 392), (62, 372), (56, 425), (135, 436)]))
    s.append(poly([(465, 392), (538, 372), (544, 425), (465, 436)]))
    # Classic flared chef apron body
    s.append(smooth_poly([
        (202, 228), (398, 228), (412, 348), (478, 412),
        (488, 668), (112, 668), (122, 412), (188, 348),
    ]))
    # Large front kangaroo pocket with scalloped top & wooden spoon peeking out!
    s.append(poly([(338, 452), (376, 368), (402, 382), (368, 456)]))
    s.append(rrect(182, 448, 236, 152, 28))
    s.append(line(300, 448, 300, 600, sw=6))
    # Cute heart embroidery on chest bib
    s.append(smooth_poly([(300, 365), (258, 322), (264, 286), (288, 282), (300, 302), (312, 282), (336, 286), (342, 322)]))
    return s


def draw_87_retro_popup_toaster():
    s = []
    # Two golden toast slices popping happily out the top slots!
    for tx in (212, 388):
        s.append(smooth_poly([
            (tx - 64, 336), (tx - 62, 226), (tx - 78, 195), (tx - 48, 156),
            (tx, 148), (tx + 48, 156), (tx + 78, 195), (tx + 62, 226), (tx + 64, 336),
        ]))
    # Side push-down lever handle on right
    s.append(rrect(476, 405, 48, 32, 12))
    # Toaster little rubber feet
    s.append(rrect(138, 616, 62, 38, 14))
    s.append(rrect(400, 616, 62, 38, 14))
    # Rounded retro chrome 2-slice toaster body!
    s.append(rrect(98, 318, 388, 308, 68))
    # Horizontal chrome accent stripe & timer dial knob
    s.append(rrect(136, 468, 228, 36, 14))
    s.append(oval(418, 486, 36, 36))
    s.append(line(418, 486, 438, 468, sw=7))
    # Cute smiling face on toaster front!
    s.extend(eye(215, 398, 18, 2, -1))
    s.extend(eye(315, 398, 18, -2, -1))
    s.append(arc(265, 422, 28, 18, 15, 150, sw=7))
    return s


def draw_88_countertop_fruit_blender():
    s = []
    # Side pouring handle on right of glass pitcher
    ho, hi = [], []
    for i in range(13):
        ang = math.radians(-80 + i * 13.5)
        ho.append((412 + 88 * math.cos(ang), 342 + 106 * math.sin(ang)))
    for i in range(12, -1, -1):
        ang = math.radians(-80 + i * 13.5)
        hi.append((412 + 54 * math.cos(ang), 342 + 72 * math.sin(ang)))
    s.append(poly(ho + hi))
    # Lid cap + center feeder plug
    s.append(rrect(262, 122, 76, 34, 12))
    s.append(rrect(152, 152, 296, 42, 16))
    # Tall clear tapered blender carafe jar!
    s.append(poly([(164, 194), (436, 194), (398, 495), (202, 495)]))
    # Swirling smoothie + whole strawberry & banana slices tumbling inside!
    pts = catmull_open([(182, 286), (245, 258), (300, 302), (355, 258), (418, 286)])
    for i in range(len(pts) - 1):
        s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=7))
    s.append(oval(248, 362, 34, 38))
    s.append(oval(346, 392, 32, 28))
    # Spinning metal blender blades at bottom of jar
    s.append(poly([(238, 472), (362, 448), (362, 478), (238, 452)]))
    # Trapezoid countertop motor base + 4 speed buttons!
    s.append(poly([(168, 495), (432, 495), (468, 668), (132, 668)]))
    for bx in (202, 264, 336, 398):
        s.append(rrect(bx - 22, 558, 44, 48, 10))
    return s


def draw_89_steaming_stock_pot():
    s = []
    # Rising savory soup steam curls
    for sx in (215, 300, 385):
        pts = catmull_open([(sx, 255), (sx - 18, 205), (sx + 18, 158), (sx, 114)])
        for i in range(len(pts) - 1):
            s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=7))
    # Left & right loop side handles
    s.append(oval(108, 438, 46, 38))
    s.append(oval(492, 438, 46, 38))
    # Domed pot lid with arched top handle slightly tilted open!
    s.append(arc(300, 298, 46, 38, 180, 180, sw=12))
    lid = [(118, 368)]
    for i in range(19):
        ang = math.radians(180 + i * 10)
        lid.append((300 + 182 * math.cos(ang), 368 + 68 * math.sin(ang)))
    lid.append((482, 368))
    s.append(poly(lid))
    # Wide deep soup stock pot body
    s.append(rrect(126, 368, 348, 292, 32))
    # Shiny vertical highlight stripe & bottom rim band
    s.append(rrect(164, 412, 34, 188, 14))
    s.append(line(126, 612, 474, 612, sw=7))
    return s


def draw_90_cookie_cutter_measuring():
    s = []
    # Large star-shaped metal cookie cutter on upper left!
    s.append(poly(star_pts(218, 275, 142, 68, 5, -90)))
    s.append(poly(star_pts(218, 275, 106, 48, 5, -90)))
    # Heart-shaped cookie cutter on upper right!
    s.append(smooth_poly([
        (432, 385), (342, 305), (352, 222), (402, 205), (432, 248),
        (462, 205), (512, 222), (522, 305),
    ]))
    s.append(smooth_poly([
        (432, 348), (372, 295), (378, 244), (408, 232), (432, 265),
        (456, 232), (486, 244), (492, 295),
    ]))
    # Clear glass measuring cup with measurement tick marks at bottom!
    # Handle on right
    ho, hi = [], []
    for i in range(13):
        ang = math.radians(-80 + i * 13.5)
        ho.append((398 + 78 * math.cos(ang), 558 + 78 * math.sin(ang)))
    for i in range(12, -1, -1):
        ang = math.radians(-80 + i * 13.5)
        hi.append((398 + 46 * math.cos(ang), 558 + 48 * math.sin(ang)))
    s.append(poly(ho + hi))
    s.append(poly([(132, 452), (412, 452), (382, 672), (178, 672)]))
    # Measurement lines
    for my, w in ((502, 54), (546, 36), (590, 54), (634, 36)):
        s.append(line(245, my, 245 + w, my, sw=6))
    return s


# ===========================================================================
# 91–100: PICNIC & CAFE TREATS
# ===========================================================================

def draw_91_woven_picnic_basket():
    s = []
    # Tall arched woven carry handle
    ho, hi = [], []
    for i in range(19):
        ang = math.radians(180 + i * 10)
        ho.append((300 + 188 * math.cos(ang), 368 + 205 * math.sin(ang)))
    for i in range(18, -1, -1):
        ang = math.radians(180 + i * 10)
        hi.append((300 + 148 * math.cos(ang), 368 + 165 * math.sin(ang)))
    s.append(poly(ho + hi))
    # Baguette bread & round apple peeking out of the half-open basket!
    s.append(rot_oval(215, 315, 78, 32, -32))
    s.append(oval(392, 336, 46, 44))
    # Split hinged picnic basket lid flaps
    s.append(rrect(94, 358, 412, 48, 16))
    # Tapered woven picnic basket body
    s.append(poly([(106, 406), (494, 406), (452, 668), (148, 668)]))
    # Crisp basketweave horizontal & vertical lines
    for wy in (472, 538, 602):
        s.append(line(122, wy, 478, wy, sw=7))
    for wx in (198, 266, 334, 402):
        s.append(line(wx, 406, wx, 668, sw=7))
    return s


def draw_92_double_club_sandwich():
    s = []
    # Toothpick + stuffed olive skewer standing on top!
    s.append(line(300, 142, 300, 265, sw=8))
    s.append(oval(300, 178, 36, 28))
    s.append(oval(300, 178, 12, 12))
    # Bottom thick triangular bread slice
    s.append(poly([(92, 578), (508, 578), (478, 646), (122, 646)]))
    # Lower cheese & lettuce wavy band
    s.append(poly([(104, 526), (496, 526), (508, 578), (92, 578)]))
    # Middle toasted bread layer
    s.append(poly([(106, 472), (494, 472), (494, 526), (106, 526)]))
    # Upper tomato & cheese fillings
    s.append(rrect(128, 422, 152, 48, 18))
    s.append(rrect(320, 422, 152, 48, 18))
    # Top giant diagonal triangular sandwich bread face!
    s.append(poly([(92, 422), (300, 222), (508, 422)]))
    s.append(poly([(136, 398), (300, 255), (464, 398)]))
    return s


def draw_93_fresh_fruit_salad_bowl():
    s = []
    # Assorted fresh fruits overflowing from a wide salad bowl!
    # Watermelon triangle wedge on back right
    s.append(poly([(315, 368), (442, 222), (482, 378)]))
    # Pineapple ring on back left
    s.append(oval(182, 326, 62, 62))
    s.append(oval(182, 326, 20, 20))
    # Plump kiwi slice center
    s.append(oval(298, 315, 58, 58))
    s.append(oval(298, 315, 22, 22))
    # Clustered berries & grapes along rim
    for bx, by in ((142, 395), (222, 385), (302, 395), (382, 385), (458, 395)):
        s.append(oval(bx, by, 32, 32))
    # Wide scalloped glass salad bowl
    s.append(smooth_poly([(86, 412), (514, 412), (468, 598), (378, 662), (222, 662), (132, 598)]))
    s.append(rrect(214, 658, 172, 32, 12))
    # Decorative vertical fluted glass ribs on bowl
    for rx in (185, 260, 340, 415):
        s.append(line(rx, 412, rx + (300 - rx) * 0.25, 652, sw=6))
    return s


def draw_94_swiss_cheese_wedge():
    s = []
    # Classic cartoon 3D triangular wedge of Swiss cheese with round holes!
    # Top angled triangular face
    s.append(poly([(86, 382), (448, 226), (512, 342)]))
    # Front rectangular cutaway face
    s.append(poly([(86, 382), (512, 342), (512, 565), (86, 605)]))
    # Round Swiss cheese holes across both top and front faces!
    s.append(oval(235, 492, 46, 44))
    s.append(oval(372, 446, 38, 36))
    s.append(oval(445, 512, 30, 28))
    s.append(oval(156, 448, 24, 22))
    s.append(oval(318, 532, 22, 20))
    # Top-face oval holes
    s.append(rot_oval(335, 318, 34, 18, -14))
    s.append(rot_oval(425, 295, 24, 12, -14))
    return s


def draw_95_french_baguette_loaf():
    s = []
    # Classic long golden-brown French baguette placed diagonally with crisp baker's slashes!
    s.append(rot_oval(300, 415, 268, 92, -38))
    # 5 bold diagonal crust score slashes along the loaf
    rad = math.radians(-38)
    ca, sa = math.cos(rad), math.sin(rad)
    for t in (-150, -75, 0, 75, 150):
        cx = 300 + t * ca
        cy = 415 + t * sa
        s.append(rot_oval(cx, cy, 48, 16, 12))
    # Two cute wheat stalks tucked beneath!
    s.append(line(128, 635, 232, 592, sw=7))
    for wx, wy in ((155, 612), (188, 602), (218, 592)):
        s.append(rot_oval(wx, wy, 18, 9, -22))
    return s


def draw_96_berry_jam_jar():
    s = []
    # Scalloped cloth gingham lid cover tied with a ribbon bow!
    s.append(smooth_poly([
        (162, 238), (182, 168), (300, 158), (418, 168), (438, 238),
        (456, 286), (402, 262), (348, 292), (300, 262), (252, 292), (198, 262), (144, 286),
    ]))
    # Ribbon bow tied around jar neck
    s.append(rrect(172, 236, 256, 30, 10))
    s.append(poly([(300, 252), (215, 208), (215, 296)]))
    s.append(poly([(300, 252), (385, 208), (385, 296)]))
    s.append(oval(300, 252, 24, 24))
    # Rounded glass jam jar body
    s.append(rrect(134, 272, 332, 398, 68))
    # Decorative oval fruit label in center with cute strawberry illustration!
    s.append(oval(300, 476, 118, 104))
    s.append(smooth_poly([(300, 425), (342, 435), (352, 485), (300, 545), (248, 485), (258, 435)]))
    s.append(poly([(272, 428), (300, 405), (328, 428), (300, 442)]))
    return s


def draw_97_honey_pot_dipper():
    s = []
    # Wooden honey dipper sticking diagonally out of the pot!
    s.append(poly([(325, 292), (455, 132), (478, 152), (348, 312)]))
    # Ridged grooved honey dipper head at upper right
    s.append(rot_oval(465, 142, 48, 34, 40))
    for off in (-18, 0, 18):
        s.append(line(445 + off, 122 + off, 482 + off, 158 + off, sw=6))
    # Thick golden honey dripping down outside rim of pot!
    s.append(rrect(174, 272, 252, 54, 24))
    # Plump round ceramic honey pot belly
    s.append(oval(300, 495, 186, 178))
    # Gooey honey drip curtain flowing over rim
    s.append(smooth_poly([
        (178, 324), (422, 324), (432, 405), (392, 442), (362, 395),
        (325, 478), (286, 468), (255, 398), (218, 452), (172, 412),
    ]))
    # Cute buzzing honeybee flying on left!
    s.append(oval(108, 222, 30, 22))
    s.append(oval(102, 195, 16, 14))
    s.append(oval(122, 195, 16, 14))
    s.append(line(102, 202, 102, 242, sw=5))
    s.append(line(118, 202, 118, 242, sw=5))
    return s


def draw_98_bakery_cake_stand_dome():
    s = []
    # Pedestal foot & flat porcelain cake platter
    s.append(poly([(205, 658), (395, 658), (342, 578), (258, 578)]))
    s.append(rrect(88, 532, 424, 48, 22))
    # Clear glass cloche dome covering treats + round glass handle knob on top!
    s.append(oval(300, 188, 34, 34))
    dome = [(118, 532)]
    for i in range(19):
        ang = math.radians(180 + i * 10)
        dome.append((300 + 182 * math.cos(ang), 532 + 318 * math.sin(ang)))
    dome.append((482, 532))
    s.append(poly(dome))
    # Two-tier frosted cake showcased safely inside glass dome!
    s.append(rrect(178, 422, 244, 110, 16))
    s.append(rrect(218, 336, 164, 88, 16))
    # Cherry & icing swags on cake inside dome
    s.append(oval(300, 312, 22, 22))
    for ix in (212, 270, 330, 388):
        s.append(oval(ix, 455, 22, 20))
    return s


def draw_99_cafe_espresso_cup():
    s = []
    # Rising coffee aroma steam heart swirl!
    for sx in (245, 300, 355):
        pts = catmull_open([(sx, 275), (sx - 18, 222), (sx + 18, 172), (sx, 124)])
        for i in range(len(pts) - 1):
            s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=7))
    # Wide porcelain saucer plate underneath
    s.append(oval(300, 588, 232, 66))
    s.append(oval(300, 588, 162, 40))
    # Curved teacup handle on right
    ho, hi = [], []
    for i in range(13):
        ang = math.radians(-85 + i * 14)
        ho.append((422 + 92 * math.cos(ang), 445 + 86 * math.sin(ang)))
    for i in range(12, -1, -1):
        ang = math.radians(-85 + i * 14)
        hi.append((422 + 56 * math.cos(ang), 445 + 52 * math.sin(ang)))
    s.append(poly(ho + hi))
    # Rounded wide cafe latte teacup
    s.append(smooth_poly([(128, 345), (442, 345), (416, 535), (358, 592), (212, 592), (154, 535)]))
    # Top coffee foam surface with latte-art heart!
    s.append(oval(285, 345, 156, 44))
    s.append(smooth_poly([(285, 368), (255, 342), (260, 324), (276, 322), (285, 334), (294, 322), (310, 324), (315, 342)]))
    # Spoon resting on saucer rim
    s.append(rot_oval(452, 622, 46, 18, 14))
    return s


def draw_100_golden_lunch_bento_box():
    s = []
    # Outer rounded Japanese bento lunch box frame!
    s.append(rrect(74, 156, 452, 502, 44))
    s.append(rrect(98, 182, 404, 450, 28))
    # Internal divider walls creating 3 neat food compartments!
    s.append(line(98, 412, 502, 412, sw=10))
    s.append(line(302, 182, 302, 412, sw=10))
    # Top-left compartment: Cute smiling Onigiri rice ball with nori seaweed band!
    s.append(smooth_poly([(198, 212), (278, 368), (118, 368)]))
    s.append(rrect(166, 325, 64, 46, 8))
    s.append(oval(176, 286, 9, 9, fill="#111111"))
    s.append(oval(220, 286, 9, 9, fill="#111111"))
    s.append(arc(198, 302, 16, 10, 15, 150, sw=5))
    # Top-right compartment: Cute octopus-cut mini sausages & cherry tomatoes!
    s.append(oval(368, 265, 34, 44))
    s.append(oval(442, 265, 34, 44))
    s.append(oval(368, 355, 28, 28))
    s.append(oval(442, 355, 28, 28))
    # Bottom wide compartment: Broccoli floret, rolled tamago omelet slices & star carrot!
    # Fluffy broccoli
    for bx, by in ((152, 508), (195, 488), (222, 522)):
        s.append(oval(bx, by, 36, 34))
    s.append(rrect(168, 536, 36, 62, 10))
    # Two rolled omelet ovals
    s.append(rot_oval(312, 522, 42, 68, 10))
    s.append(rot_oval(312, 522, 20, 36, 10))
    # Star-cut carrot medallion on right
    s.append(poly(star_pts(428, 522, 54, 24, 5, -90)))
    return s


FOOD_BUNDLE_PART_2 = [
    ("Cheesy Pepperoni Pizza Slice", "Pizza & Pasta", draw_51_pepperoni_pizza_slice),
    ("Whole Family Pizza Pie", "Pizza & Pasta", draw_52_whole_family_pizza),
    ("Spaghetti & Meatballs Plate", "Pizza & Pasta", draw_53_spaghetti_meatballs),
    ("Bow-Tie Farfalle Pasta", "Pizza & Pasta", draw_54_farfalle_bow_pasta),
    ("Macaroni & Cheese Bowl", "Pizza & Pasta", draw_55_macaroni_cheese_bowl),
    ("Layered Lasagna Square", "Pizza & Pasta", draw_56_layered_lasagna_square),
    ("Stuffed Ravioli Pillows", "Pizza & Pasta", draw_57_stuffed_ravioli_pillows),
    ("Garlic Breadsticks Basket", "Pizza & Pasta", draw_58_garlic_breadsticks_basket),
    ("Wood-Fired Pizza Oven", "Pizza & Pasta", draw_59_wood_fired_pizza_oven),
    ("Classic Cheese Calzone", "Pizza & Pasta", draw_60_classic_cheese_calzone),
    ("Double-Decker Cheeseburger", "World Snacks & Street Food", draw_61_double_cheeseburger),
    ("Crispy French Fries Box", "World Snacks & Street Food", draw_62_french_fries_box),
    ("Mustard & Ketchup Hot Dog", "World Snacks & Street Food", draw_63_mustard_hot_dog),
    ("Crunchy Fiesta Taco", "World Snacks & Street Food", draw_64_crunchy_fiesta_taco),
    ("Steaming Ramen Noodle Bowl", "World Snacks & Street Food", draw_65_steaming_ramen_bowl),
    ("Sushi Roll & Chopsticks", "World Snacks & Street Food", draw_66_sushi_roll_chopsticks),
    ("Steamed Dumpling Basket", "World Snacks & Street Food", draw_67_steamed_dumpling_basket),
    ("Twisted Bakery Pretzel", "World Snacks & Street Food", draw_68_twisted_bakery_pretzel),
    ("Crispy Samosa & Chutney", "World Snacks & Street Food", draw_69_triangular_samosa_plate),
    ("Cinema Popcorn Bucket", "World Snacks & Street Food", draw_70_movie_popcorn_bucket),
    ("Tropical Berry Smoothie", "Smoothies & Drinks", draw_71_tropical_berry_smoothie),
    ("Boba Bubble Tea Cup", "Smoothies & Drinks", draw_72_boba_bubble_tea),
    ("Fresh Lemonade Pitcher", "Smoothies & Drinks", draw_73_fresh_lemonade_pitcher),
    ("Marshmallow Hot Cocoa Mug", "Smoothies & Drinks", draw_74_marshmallow_hot_cocoa),
    ("School Milk Carton & Glass", "Smoothies & Drinks", draw_75_milk_carton_glass),
    ("Tropical Coconut Drink", "Smoothies & Drinks", draw_76_tropical_coconut_drink),
    ("Citrus Orange Juice Glass", "Smoothies & Drinks", draw_77_citrus_orange_juice),
    ("Floral Ceramic Teapot", "Smoothies & Drinks", draw_78_floral_ceramic_teapot),
    ("Sparkling Soda Can", "Smoothies & Drinks", draw_79_sparkling_soda_can),
    ("Striped Ice Slushie Cup", "Smoothies & Drinks", draw_80_striped_ice_slushie),
    ("Puffy Baker Chef Hat", "Baking Tools & Kitchen", draw_81_puffy_chef_hat),
    ("Wooden Rolling Pin & Dough", "Baking Tools & Kitchen", draw_82_wooden_rolling_pin),
    ("Wire Balloon Whisk", "Baking Tools & Kitchen", draw_83_wire_balloon_whisk),
    ("Stand Kitchen Mixer", "Baking Tools & Kitchen", draw_84_stand_kitchen_mixer),
    ("Oven Mitt & Spatula", "Baking Tools & Kitchen", draw_85_oven_mitt_spatula),
    ("Pocket Kitchen Apron", "Baking Tools & Kitchen", draw_86_pocket_kitchen_apron),
    ("Retro Pop-Up Toaster", "Baking Tools & Kitchen", draw_87_retro_popup_toaster),
    ("Countertop Fruit Blender", "Baking Tools & Kitchen", draw_88_countertop_fruit_blender),
    ("Steaming Soup Stock Pot", "Baking Tools & Kitchen", draw_89_steaming_stock_pot),
    ("Cookie Cutters & Measuring Cup", "Baking Tools & Kitchen", draw_90_cookie_cutter_measuring),
    ("Woven Picnic Basket", "Picnic & Cafe Treats", draw_91_woven_picnic_basket),
    ("Double-Decker Club Sandwich", "Picnic & Cafe Treats", draw_92_double_club_sandwich),
    ("Fresh Fruit Salad Bowl", "Picnic & Cafe Treats", draw_93_fresh_fruit_salad_bowl),
    ("Wedge of Swiss Cheese", "Picnic & Cafe Treats", draw_94_swiss_cheese_wedge),
    ("French Baguette Bread Loaf", "Picnic & Cafe Treats", draw_95_french_baguette_loaf),
    ("Strawberry Jam Glass Jar", "Picnic & Cafe Treats", draw_96_berry_jam_jar),
    ("Honey Pot & Wooden Dipper", "Picnic & Cafe Treats", draw_97_honey_pot_dipper),
    ("Bakery Cake Stand Dome", "Picnic & Cafe Treats", draw_98_bakery_cake_stand_dome),
    ("Cozy Cafe Latte Cup", "Picnic & Cafe Treats", draw_99_cafe_espresso_cup),
    ("Golden Lunch Bento Box", "Picnic & Cafe Treats", draw_100_golden_lunch_bento_box),
]


def main():
    all_drawings = FOOD_BUNDLE_PART_1 + FOOD_BUNDLE_PART_2
    assert len(all_drawings) == 100, f"Expected 100 unique drawings, got {len(all_drawings)}"
    titles = [t for t, _, _ in all_drawings]
    assert len(set(titles)) == 100, "Duplicate title detected in Bundle 9!"

    folder = os.path.join("bundles", "bundle-9")
    img_dir = os.path.join(folder, "images")
    os.makedirs(img_dir, exist_ok=True)

    # Clear old placeholder PNGs so all 100 images are freshly rendered
    for existing in os.listdir(img_dir):
        if existing.endswith(".png"):
            os.remove(os.path.join(img_dir, existing))

    render_tasks = []
    manifest_items = []
    recipes = []

    for i, (title, category, fn) in enumerate(all_drawings, start=1):
        shapes = fn()
        item_id = f"b9_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        render_tasks.append((out_png, shapes))
        manifest_items.append({
            "id": item_id,
            "title": title,
            "category": category,
            "imageUrl": f"{RAW_BASE}/bundle-9/images/{file_name}",
        })
        recipes.append({
            "id": item_id,
            "title": title,
            "category": category,
            "shapes": shapes,
        })

    print(f"Rendering all {len(render_tasks)} unique Food, Baking & Kitchen PNGs for Bundle 9...", flush=True)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, render_tasks))

    bundle_title = "Color Fill Bundle 9: Yummy Food, Baking & Kitchen"
    bundle_subtitle = "100 Truly Unique Tasty Drawings • 10 Food Themes"
    bundle_desc = (
        "100 completely unique food, baking & kitchen coloring pages — Crisp Apples, Pineapples, "
        "Garden Vegetables, Cupcakes & Birthday Cakes, Ice Cream & Sweets, Pancakes & Breakfast, "
        "Pepperoni Pizza & Pasta, Burgers, Ramen & Tacos, Boba & Smoothies, Baking Mixers, and Picnic Treats! Zero repeats."
    )

    manifest = {
        "bundleId": "color-fill-bundle-9",
        "title": bundle_title,
        "version": 2,
        "status": "ready",
        "itemCount": len(manifest_items),
        "description": bundle_desc,
        "items": manifest_items,
    }
    with open(os.path.join(folder, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    readme_lines = [
        f"# {bundle_title}",
        "",
        bundle_desc,
        "",
        "## Complete Yummy Food & Kitchen Collection (100 Unique Drawings)",
        "",
    ]
    for item in manifest_items:
        readme_lines.append(f"- `{item['id']}` — **{item['title']}** ({item['category']})")
    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines) + "\n")

    recipe_asset = os.path.join("app", "src", "main", "assets", "bundle_9_recipes.json")
    os.makedirs(os.path.dirname(recipe_asset), exist_ok=True)
    with open(recipe_asset, "w", encoding="utf-8") as f:
        json.dump({"items": recipes}, f, separators=(",", ":"))

    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    preview_urls = [
        f"{RAW_BASE}/bundle-9/images/b9_001.png",
        f"{RAW_BASE}/bundle-9/images/b9_021.png",
        f"{RAW_BASE}/bundle-9/images/b9_031.png",
        f"{RAW_BASE}/bundle-9/images/b9_051.png",
    ]
    for entry in catalog.get("bundles", []):
        if entry.get("id") == "color-fill-bundle-9":
            entry["title"] = bundle_title
            entry["subtitle"] = bundle_subtitle
            entry["description"] = bundle_desc
            entry["itemCount"] = 100
            entry["version"] = 2
            entry["status"] = "ready"
            entry["previewUrls"] = preview_urls
            break

    catalog["version"] = max(catalog.get("version", 6), 7)
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    print("Successfully rendered all 100 truly unique Yummy Food, Baking & Kitchen drawings in Bundle 9!")


if __name__ == "__main__":
    main()
