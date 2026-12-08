#!/usr/bin/env python3
"""
Generates Color Fill Bundle 10: Mandalas, Patterns & Nature Art (Part 2 — Drawings 51–100 + Exporter).

Combines MANDALA_BUNDLE_PART_1 (b10_001..b10_050) + MANDALA_BUNDLE_PART_2 (b10_051..b10_100) into
100 truly unique, crisp classroom coloring pages, renders all 100 600x800 PNGs,
writes bundle-10/manifest.json, bundle-10/README.md, app/src/main/assets/bundle_10_recipes.json,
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
from generate_mandalas_bundle10_part1 import (
    CX,
    CY,
    radial_petal,
    radial_drop,
    MANDALA_BUNDLE_PART_1,
)


# ===========================================================================
# 51–60: OCEAN & WATER WAVES
# ===========================================================================

def draw_51_great_wave_crest():
    s = []
    # Circular Japanese Great-Wave ocean medallion with rising sun behind curling crest!
    s.append(oval(CX, CY, 250, 250))
    # Rising sun disc in upper-right sky
    s.append(oval(392, 265, 58, 58))
    # Distant snowy volcano peak peeking behind the waves!
    s.append(poly([(315, 495), (398, 378), (478, 495)]))
    s.append(poly([(372, 415), (398, 378), (424, 415), (410, 426), (398, 412), (386, 426)]))
    # Giant dramatic curling ocean wave rising from left & arching right!
    s.append(smooth_poly([
        (64, 488), (112, 325), (218, 222), (332, 232), (378, 295),
        (325, 322), (275, 292), (218, 336), (222, 435), (318, 498),
        (536, 488), (472, 608), (300, 648), (128, 608),
    ]))
    # Lower foreground wave ribbon + seafoam spray bubbles!
    pts = catmull_open([(86, 545), (195, 512), (300, 565), (405, 512), (514, 545)])
    for i in range(len(pts) - 1):
        s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=7))
    for bx, by, br in ((362, 245, 16), (398, 292, 14), (345, 345, 12)):
        s.append(oval(bx, by, br, br))
    return s


def draw_52_nautilus_spiral_shell():
    s = []
    # Golden-ratio chambered Nautilus spiral shell with bold curved chamber walls!
    pts_outer = []
    for i in range(36):
        t = i / 35.0
        ang = math.radians(-165 + t * 470)
        r = 36 + 215 * (t ** 1.15)
        pts_outer.append((305 + r * math.cos(ang), 415 + r * math.sin(ang)))
    s.append(poly(ribbon_pts(pts_outer, [18 + 38 * (i / 35.0) for i in range(36)])))
    # Chambered interior divider spokes radiating cleanly from spiral eye
    s.append(oval(305, 415, 228, 218, fill="none", sw=8))
    for i in range(14):
        ang = math.radians(i * (360.0 / 14.0))
        r_in = 44 + (i * 4)
        r_out = min(220, 105 + i * 9)
        s.append(line(
            305 + r_in * math.cos(ang), 415 + r_in * math.sin(ang),
            305 + r_out * math.cos(ang), 415 + r_out * math.sin(ang), sw=6
        ))
    s.append(oval(305, 415, 44, 44))
    return s


def draw_53_swirling_sea_ripple():
    s = []
    # 6-arm swirling oceanic pinwheel whirlpool mandala!
    s.append(oval(CX, CY, 250, 250))
    for i in range(6):
        base = i * 60
        cl = []
        hw = []
        for k in range(10):
            t = k / 9.0
            a = math.radians(base + t * 92)
            r = 42 + t * 198
            cl.append((CX + r * math.cos(a), CY + r * math.sin(a)))
            hw.append(12 + 18 * math.sin(t * math.pi))
        s.append(poly(ribbon_pts(cl, hw)))
    s.append(oval(CX, CY, 54, 54))
    s.append(oval(CX, CY, 24, 24))
    return s


def draw_54_coral_reef_fan():
    s = []
    # Symmetrical sea-fan branching coral garden growing from a wavy seabed!
    # Wavy seabed base
    s.append(smooth_poly([(82, 658), (112, 578), (225, 558), (300, 588), (375, 558), (488, 578), (518, 658)]))
    # Central branching coral trunk & symmetric antlers!
    s.append(rrect(278, 345, 44, 242, 20))
    # Left & right sweeping antler coral branches
    for side in (-1, 1):
        s.append(smooth_poly([
            (CX + side * 12, 495), (CX + side * 125, 455), (CX + side * 208, 355),
            (CX + side * 238, 378), (CX + side * 162, 498), (CX + side * 18, 542),
        ]))
        s.append(smooth_poly([
            (CX + side * 12, 398), (CX + side * 95, 312), (CX + side * 156, 202),
            (CX + side * 192, 222), (CX + side * 126, 352), (CX + side * 16, 442),
        ]))
        s.append(oval(CX + side * 172, 198, 26, 26))
        s.append(oval(CX + side * 224, 358, 26, 26))
        # Little companion sea-shell & bubbles
        s.append(oval(CX + side * 135, 595, 36, 28))
    s.append(oval(CX, 212, 46, 82))
    s.append(oval(CX, 148, 24, 24))
    return s


def draw_55_starfish_scallop_tile():
    s = []
    # Square beach-mosaic tile with giant textured starfish surrounded by 4 corner scallop shells!
    s.append(rrect(64, 164, 472, 472, 24))
    # 4 corner ribbed scallop shells
    for cx, cy in ((134, 234), (466, 234), (134, 566), (466, 566)):
        s.append(oval(cx, cy, 52, 48))
        s.append(oval(cx, cy, 24, 22))
    # Big central 5-arm sea star with dotted arms!
    s.append(poly(star_pts(CX, CY, 196, 78, 5, -90)))
    for i in range(5):
        a = math.radians(i * 72 - 90)
        for rr in (62, 108, 148):
            s.append(oval(CX + rr * math.cos(a), CY + rr * math.sin(a), 14, 14))
    s.append(oval(CX, CY, 32, 32))
    return s


def draw_56_koi_pond_yinyang():
    s = []
    # Iconic twin Koi fish swimming nose-to-tail in a peaceful circle!
    s.append(oval(CX, CY, 250, 250))
    # Two symmetrical curved Koi fish orbiting center (top swimming right, bottom swimming left)
    for flip in (1, -1):
        cl = []
        hw = []
        for k in range(11):
            t = k / 10.0
            a = math.radians((195 if flip == 1 else 15) + t * 145)
            r = 128
            cl.append((CX + r * math.cos(a), CY + r * math.sin(a)))
            # Plump head near start, tapering toward tail
            w = 52 * math.sin(min(1.0, t * 1.15) * math.pi * 0.85) + 12
            hw.append(w)
        s.append(poly(ribbon_pts(cl, hw)))
        # Flowing tail fin at end
        tx, ty = cl[-1]
        s.append(oval(tx, ty, 38, 28))
        # Cute fish eye & pectoral fin near head
        hx, hy = cl[2]
        s.append(oval(hx, hy, 14, 14))
    # Rippling pond water rings in center
    s.append(oval(CX, CY, 56, 56))
    s.append(oval(CX, CY, 26, 26))
    return s


def draw_57_seahorse_kelp_symmetry():
    s = []
    # Mirror-symmetrical pair of regal seahorses facing a central pearl oyster shell!
    # Center giant pearl on clam pedestal
    s.append(oval(CX, 578, 128, 48))
    s.append(oval(CX, 412, 62, 62))
    s.append(oval(CX, 412, 30, 30))
    # Mirrored left & right S-curved seahorses!
    for side in (-1, 1):
        body = catmull_open([
            (CX + side * 78, 212), (CX + side * 142, 278),
            (CX + side * 172, 388), (CX + side * 118, 498),
            (CX + side * 148, 595), (CX + side * 196, 572),
        ])
        s.append(poly(ribbon_pts(body, [32, 38, 44, 34, 20, 12])))
        # Snout pointing toward center pearl + dorsal fin!
        s.append(rrect(CX + (side * 38 if side > 0 else -82), 204, 46, 22, 10))
        s.append(oval(CX + side * 98, 212, 14, 14))
        s.append(oval(CX + side * 218, 378, 36, 48))
        # Rising kelp ribbons framing outer edges
        s.append(rot_oval(CX + side * 238, 228, 24, 62, side * 18))
    return s


def draw_58_waterfall_cascade_arches():
    s = []
    # Arched zen nature frame showing tiered waterfall plunging into a misty plunge pool!
    arch = [(82, 668), (82, 312)]
    for i in range(19):
        a = math.radians(180 + i * 10)
        arch.append((CX + 218 * math.cos(a), 312 + 195 * math.sin(a)))
    arch.append((518, 668))
    s.append(poly(arch))
    # Left & right stepped rocky cliffs
    s.append(poly([(82, 285), (218, 285), (235, 532), (82, 532)]))
    s.append(poly([(518, 285), (382, 285), (365, 532), (518, 532)]))
    # Vertical cascading waterfall ribbons between cliffs
    for wx in (252, 284, 316, 348):
        s.append(line(wx, 285, wx, 558, sw=7))
    # Misty circular splash clouds at base of waterfall
    for mx, my, mr in ((218, 562, 42), (300, 548, 52), (382, 562, 42)):
        s.append(oval(mx, my, mr, mr * 0.78))
    # Rippling calm pool lines below
    s.append(oval(300, 622, 152, 24))
    # Sun peeking above waterfall horizon!
    s.append(oval(300, 212, 52, 52))
    return s


def draw_59_bubble_ring_vortex():
    s = []
    # Hypnotic geometric mandala made of concentric graduated ocean bubbles!
    s.append(oval(CX, CY, 254, 254))
    # Outer ring: 14 large bubbles
    for i in range(14):
        a = math.radians(i * (360.0 / 14.0))
        s.append(oval(CX + 206 * math.cos(a), CY + 206 * math.sin(a), 42, 42))
        s.append(oval(CX + 206 * math.cos(a), CY + 206 * math.sin(a), 18, 18))
    # Middle ring: 10 medium bubbles
    for i in range(10):
        a = math.radians(i * 36 + 18)
        s.append(oval(CX + 128 * math.cos(a), CY + 128 * math.sin(a), 36, 36))
    # Inner ring: 6 small bubbles + central pearl
    for i in range(6):
        a = math.radians(i * 60)
        s.append(oval(CX + 62 * math.cos(a), CY + 62 * math.sin(a), 24, 24))
    s.append(oval(CX, CY, 34, 34))
    return s


def draw_60_lighthouse_cove_medallion():
    s = []
    # Circular coastal badge with striped lighthouse, glowing beacon beams, and ocean waves!
    s.append(oval(CX, CY, 250, 250))
    # Beacon light beams fanning left & right from lantern room!
    s.append(poly([(272, 245), (68, 188), (68, 302)]))
    s.append(poly([(328, 245), (532, 188), (532, 302)]))
    # Striped tapered lighthouse tower
    s.append(poly([(255, 295), (345, 295), (376, 542), (224, 542)]))
    for wy in (362, 428, 492):
        s.append(line(240, wy, 360, wy, sw=7))
    # Lantern glass room & dome cap
    s.append(rrect(258, 222, 84, 74, 8))
    s.append(poly([(246, 222), (354, 222), (300, 162)]))
    # Rocky headland + rolling waves below!
    s.append(smooth_poly([(128, 565), (205, 512), (395, 512), (472, 565), (425, 622), (175, 622)]))
    pts = catmull_open([(92, 588), (185, 558), (300, 602), (415, 558), (508, 588)])
    for i in range(len(pts) - 1):
        s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=7))
    return s


# ===========================================================================
# 61–70: FESTIVE RANGOLI & MEHNDI
# ===========================================================================

def draw_61_diwali_diya_rangoli():
    s = []
    # Festive 8-pointed Rangoli floor art with 4 glowing Diwali clay oil lamps (diyas) at compass points!
    s.append(oval(CX, CY, 252, 252))
    s.append(poly(star_pts(CX, CY, 242, 138, 8, -90)))
    # Central glowing lotus rosette
    for i in range(8):
        s.append(radial_petal(CX, CY, 44, 138, 28, i * 45 + 22.5))
    s.append(oval(CX, CY, 52, 52))
    # 4 glowing Diwali Diya lamps positioned at North, East, South, West!
    for dx, dy in ((CX, 212), (CX, 588), (118, CY), (482, CY)):
        # Clay lamp bowl
        s.append(smooth_poly([(dx - 44, dy), (dx + 44, dy), (dx + 28, dy + 32), (dx - 28, dy + 32)]))
        # Teardrop flame above bowl
        s.append(smooth_poly([(dx, dy - 46), (dx + 20, dy - 12), (dx, dy + 4), (dx - 20, dy - 12)]))
    return s


def draw_62_peacock_plume_rangoli():
    s = []
    # Ornate Indian Peacock Rangoli medallion with 8 sweeping paisley-plume curves!
    s.append(oval(CX, CY, 252, 252))
    for i in range(8):
        ang = i * 45
        s.append(radial_drop(CX, CY, 74, 242, 48, ang))
        rad = math.radians(ang)
        s.append(oval(CX + 186 * math.cos(rad), CY + 186 * math.sin(rad), 28, 28))
        s.append(oval(CX + 186 * math.cos(rad), CY + 186 * math.sin(rad), 12, 12))
    # Inner 8-petal rangoli star & jewel center
    s.append(poly(star_pts(CX, CY, 98, 52, 8, -90)))
    s.append(oval(CX, CY, 42, 42))
    return s


def draw_63_paisley_swirl_medallion():
    s = []
    # Giant richly patterned Indian Mango Paisley (Ambi) silhouette filled with floral art!
    s.append(smooth_poly([
        (300, 122), (412, 152), (432, 232), (362, 258), (378, 315),
        (482, 405), (486, 558), (392, 668), (235, 672), (126, 568),
        (114, 412), (186, 252), (242, 158),
    ]))
    # Inner decorative border echoing paisley curve
    s.append(oval(305, 495, 132, 132))
    # 8-petal mehndi flower inside belly of paisley!
    for i in range(8):
        s.append(radial_petal(305, 495, 32, 118, 24, i * 45))
    s.append(oval(305, 495, 36, 36))
    # Swirly decorative dots climbing up the curved paisley tip
    for px, py, pr in ((265, 312, 28), (288, 242, 24), (345, 198, 20)):
        s.append(oval(px, py, pr, pr))
    return s


def draw_64_lotus_kalash_rangoli():
    s = []
    # Auspicious festive Indian Kalash brass pot with mango leaves & coconut on lotus base!
    # Decorative lotus base pedestal
    for ox, oy in ((-110, 622), (-55, 628), (0, 632), (55, 628), (110, 622)):
        s.append(oval(CX + ox, oy, 46, 34))
    # Five fanning mango leaves rising behind coconut
    for ang in (-58, -28, 0, 28, 58):
        s.append(radial_petal(CX, 328, 48, 215, 36, ang - 90))
    # Round auspicious coconut nestled in pot mouth
    s.append(oval(CX, 285, 76, 86))
    # Wide flared pot neck & plump brass kalash pot belly
    s.append(rrect(218, 336, 164, 44, 18))
    s.append(oval(CX, 495, 152, 136))
    # Ornate floral belt & sacred star motif on pot belly!
    s.append(line(156, 448, 444, 448, sw=7))
    s.append(line(156, 542, 444, 542, sw=7))
    s.append(poly(star_pts(CX, 495, 42, 18, 8, -90)))
    return s


def draw_65_eight_petal_kolam_star():
    s = []
    # Traditional South Indian Kolam continuous looped diamond-grid art!
    s.append(poly(reg_poly(CX, CY, 256, 4, 0)))
    # Four overlapping petal loops at N, E, S, W
    for dx, dy, rx, ry in ((0, -148, 72, 108), (0, 148, 72, 108), (-148, 0, 108, 72), (148, 0, 108, 72)):
        s.append(oval(CX + dx, CY + dy, rx, ry))
    # Four diagonal petal loops at NE, SE, SW, NW
    for ang in (45, 135, 225, 315):
        r = math.radians(ang)
        s.append(rot_oval(CX + 132 * math.cos(r), CY + 132 * math.sin(r), 86, 48, ang))
    # Kolam traditional pulli dots inside every loop!
    for i in range(8):
        a = math.radians(i * 45)
        s.append(oval(CX + 152 * math.cos(a), CY + 152 * math.sin(a), 18, 18))
    s.append(poly(reg_poly(CX, CY, 74, 4, 45)))
    s.append(oval(CX, CY, 34, 34))
    return s


def draw_66_festival_toran_arch():
    s = []
    # Decorative Indian doorway festive Toran garland with mango leaves, marigold blooms & hanging bells!
    # Top ornate horizontal lintel band
    s.append(rrect(62, 146, 476, 62, 18))
    # 5 pointed mango leaves hanging from lintel
    for lx in (116, 208, 300, 392, 484):
        s.append(smooth_poly([(lx, 208), (lx + 38, 286), (lx, 368), (lx - 38, 286)]))
    # Sweeping draped marigold flower swag curves!
    for sx, ex, mid_y in ((76, 300, 442), (300, 524, 442)):
        for i in range(5):
            t = (i + 0.5) / 5.0
            bx = sx + (ex - sx) * t
            by = 208 + (mid_y - 208) * math.sin(t * math.pi)
            s.append(oval(bx, by, 30, 30))
    # 3 ornate dangling brass temple bells below the swags!
    for bx, by in ((188, 526), (300, 568), (412, 526)):
        s.append(line(bx, 422, bx, by - 46, sw=7))
        s.append(smooth_poly([(bx - 48, by + 42), (bx - 36, by - 28), (bx, by - 52), (bx + 36, by - 28), (bx + 48, by + 42)]))
        s.append(oval(bx, by + 56, 18, 18))
    return s


def draw_67_bell_marigold_pattern():
    s = []
    # Symmetrical mandala of 6 alternating hanging bells & blooming marigolds inside a scalloped arch!
    s.append(oval(CX, CY, 252, 252))
    for i in range(6):
        ang = i * 60 - 90
        rad = math.radians(ang)
        bx, by = CX + 178 * math.cos(rad), CY + 178 * math.sin(rad)
        s.append(oval(bx, by, 54, 54))
        s.append(poly(star_pts(bx, by, 38, 18, 6, ang)))
    # Inner scalloped rosette
    s.append(oval(CX, CY, 118, 118))
    for i in range(12):
        s.append(radial_petal(CX, CY, 44, 114, 18, i * 30))
    s.append(oval(CX, CY, 46, 46))
    return s


def draw_68_spiral_chakri_rangoli():
    s = []
    # Dynamic spinning Diwali Chakri pinwheel rangoli with 10 curved flame blades!
    s.append(oval(CX, CY, 254, 254, fill="none", sw=6))
    for i in range(10):
        base = i * 36
        cl = []
        for k in range(8):
            t = k / 7.0
            a = math.radians(base + t * 52)
            r = 46 + t * 204
            cl.append((CX + r * math.cos(a), CY + r * math.sin(a)))
        s.append(poly(ribbon_pts(cl, [24 * (1.0 - t * 0.65) + 8 for t in [k / 7.0 for k in range(8)]])))
    # Glowing inner spinner core
    s.append(oval(CX, CY, 76, 76))
    s.append(poly(star_pts(CX, CY, 62, 28, 10, -90)))
    s.append(oval(CX, CY, 24, 24))
    return s


def draw_69_royal_elephant_rangoli():
    s = []
    # Ceremonial decorated royal Indian elephant silhouette with ornate patterned blanket!
    # Sturdy elephant legs
    s.append(rrect(158, 495, 76, 152, 24))
    s.append(rrect(338, 495, 76, 152, 24))
    # Round plump elephant body
    s.append(oval(286, 435, 162, 126))
    # Raised lucky curved elephant trunk + head + large ornate ear!
    s.append(oval(425, 368, 92, 88))
    trunk = catmull_open([(492, 385), (536, 336), (528, 255), (478, 222), (452, 255)])
    s.append(poly(ribbon_pts(trunk, [32, 28, 24, 20, 14])))
    s.append(smooth_poly([(335, 318), (412, 278), (425, 425), (345, 442)]))
    # Royal howdah saddle blanket draped over back with geometric paisley & tassels!
    s.append(rrect(172, 326, 186, 148, 22))
    s.append(poly(star_pts(265, 400, 48, 22, 6, -90)))
    # Royal crown tiara atop elephant's head!
    s.append(poly([(382, 288), (398, 222), (425, 258), (452, 222), (468, 288)]))
    s.extend(eye(456, 345, 14, 2, 0))
    return s


def draw_70_sunburst_alpana_ring():
    s = []
    # Traditional Bengali Alpana circular floor design with scalloped lotus petals & sunburst triangles!
    s.append(oval(CX, CY, 254, 254))
    s.append(poly(star_pts(CX, CY, 250, 186, 16, -90)))
    s.append(oval(CX, CY, 186, 186))
    for i in range(16):
        s.append(radial_petal(CX, CY, 96, 182, 22, i * 22.5))
    s.append(oval(CX, CY, 98, 98))
    s.append(poly(star_pts(CX, CY, 92, 48, 8, -90)))
    s.append(oval(CX, CY, 38, 38))
    return s


# ===========================================================================
# 71–80: STAINED GLASS WINDOWS
# ===========================================================================

def stained_arch_frame():
    """Returns a classic Gothic pointed cathedral stained-glass window frame polygon."""
    pts = [(84, 672), (84, 345)]
    for i in range(9):
        t = i / 8.0
        ang = math.radians(180 + t * 62)
        pts.append((300 + 216 * math.cos(ang), 345 + 255 * math.sin(ang)))
    pts.append((300, 108))
    for i in range(9):
        t = i / 8.0
        ang = math.radians(-62 + t * 62)
        pts.append((300 + 216 * math.cos(ang), 345 + 255 * math.sin(ang)))
    pts.append((516, 672))
    return pts


def draw_71_cathedral_rose_window():
    s = []
    # Grand Notre-Dame style Gothic Rose Stained Glass Window!
    s.append(oval(CX, CY, 256, 256))
    s.append(oval(CX, CY, 224, 224))
    s.append(oval(CX, CY, 138, 138))
    s.append(oval(CX, CY, 68, 68))
    # 12 cathedral tracery spokes & outer trefoil glass panes
    for i in range(12):
        a = math.radians(i * 30)
        s.append(line(
            CX + 68 * math.cos(a), CY + 68 * math.sin(a),
            CX + 224 * math.cos(a), CY + 224 * math.sin(a), sw=8
        ))
        ma = math.radians(i * 30 + 15)
        s.append(oval(CX + 182 * math.cos(ma), CY + 182 * math.sin(ma), 26, 26))
    s.append(poly(star_pts(CX, CY, 62, 28, 12, -90)))
    return s


def draw_72_archway_tulip_window():
    s = []
    # Pointed stained-glass arch framing 3 bold geometric glass tulips!
    s.append(poly(stained_arch_frame()))
    # Horizontal lead-came grid panes behind tulips
    for gy in (285, 425, 565):
        s.append(line(84, gy, 516, gy, sw=6))
    s.append(line(225, 198, 225, 672, sw=6))
    s.append(line(375, 198, 375, 672, sw=6))
    # 3 bold tulips rising in center!
    for tx, ty in ((182, 412), (300, 312), (418, 412)):
        s.append(line(tx, ty + 62, tx, 672, sw=9))
        s.append(poly([(tx - 48, ty + 38), (tx - 52, ty - 42), (tx - 16, ty - 8), (tx, ty - 56), (tx + 16, ty - 8), (tx + 52, ty - 42), (tx + 48, ty + 38)]))
    # Wide arching leaves at base
    s.append(rot_oval(162, 578, 72, 26, 38))
    s.append(rot_oval(438, 578, 72, 26, -38))
    return s


def draw_73_sunset_lighthouse_glass():
    s = []
    # Rectangular leaded stained-glass sunset scene over calm water with radiant sun rays!
    s.append(rrect(74, 126, 452, 548, 22))
    # Horizon line
    s.append(line(74, 468, 526, 468, sw=8))
    # Radiant rising sun & stained-glass sunbeams radiating to frame edges!
    for i in range(9):
        ang = math.radians(-170 + i * 20)
        s.append(line(300, 468, 300 + 260 * math.cos(ang), max(126, 468 + 310 * math.sin(ang)), sw=7))
    s.append(oval(300, 468, 92, 92))
    # Reflective horizontal stained-glass water bars below horizon
    for wy in (518, 568, 622):
        s.append(line(74, wy, 526, wy, sw=7))
    s.append(line(208, 468, 178, 674, sw=7))
    s.append(line(392, 468, 422, 674, sw=7))
    return s


def draw_74_sailing_ship_window():
    s = []
    # Round porthole stained-glass window featuring a tall sailboat on geometric waves!
    s.append(oval(CX, CY, 252, 252))
    # Sky stained-glass sun & rays
    s.append(oval(188, 262, 44, 44))
    # Geometric stained-glass waves at bottom
    s.append(line(62, 495, 538, 495, sw=8))
    s.append(line(98, 565, 502, 565, sw=8))
    # Sailboat hull & billowing twin triangular sails!
    s.append(poly([(158, 472), (442, 472), (398, 545), (202, 545)]))
    s.append(line(300, 202, 300, 472, sw=9))
    s.append(poly([(294, 212), (294, 452), (168, 452)]))
    s.append(poly([(308, 245), (308, 452), (428, 452)]))
    # Pennant flag at masthead
    s.append(poly([(300, 186), (368, 204), (300, 222)]))
    return s


def draw_75_hot_air_balloon_glass():
    s = []
    # Pointed stained-glass arch window framing a patchwork hot-air balloon floating above clouds!
    s.append(poly(stained_arch_frame()))
    # Geometric sky mosaic rays
    s.append(line(84, 345, 516, 345, sw=6))
    s.append(line(84, 525, 516, 525, sw=6))
    # Big patchwork hot-air balloon envelope + basket!
    s.append(smooth_poly([
        (300, 168), (412, 208), (442, 315), (382, 445),
        (342, 495), (258, 495), (218, 445), (158, 315), (188, 208),
    ]))
    # Vertical gore panels & horizontal band across balloon
    s.append(line(300, 168, 300, 495, sw=7))
    s.append(arc(300, 325, 68, 162, -90, 180, sw=7))
    s.append(arc(300, 325, 68, 162, 90, 180, sw=7))
    s.append(line(166, 325, 434, 325, sw=7))
    # Suspension ropes & woven gondola basket
    s.append(line(268, 495, 268, 558, sw=7))
    s.append(line(332, 495, 332, 558, sw=7))
    s.append(rrect(252, 558, 96, 72, 12))
    return s


def draw_76_mountain_sunrise_arch():
    s = []
    # Tall arched stained-glass alpine window with pine trees, winding road & mountain sunrise!
    s.append(poly(stained_arch_frame()))
    # Sun behind 3 faceted mountain peaks
    s.append(oval(300, 258, 72, 72))
    s.append(poly([(84, 485), (195, 295), (308, 485)]))
    s.append(poly([(292, 485), (408, 275), (516, 485)]))
    s.append(poly([(168, 525), (300, 325), (432, 525)]))
    # Foreground meadow & 2 geometric stained-glass pine trees
    s.append(line(84, 525, 516, 525, sw=8))
    for px in (152, 448):
        s.append(poly([(px, 478), (px + 42, 568), (px - 42, 568)]))
        s.append(poly([(px, 526), (px + 52, 622), (px - 52, 622)]))
        s.append(rrect(px - 14, 622, 28, 48, 4))
    # Winding path leading toward mountains
    s.append(poly([(268, 525), (332, 525), (378, 672), (222, 672)]))
    return s


def draw_77_owl_moonlit_tree_glass():
    s = []
    # Circular stained-glass window with wise perched owl in front of full moon!
    s.append(oval(CX, CY, 250, 250))
    # Giant glowing full moon behind owl
    s.append(oval(388, 258, 78, 78))
    # Diagonal gnarled tree branch across lower third
    s.append(poly([(66, 525), (534, 472), (528, 522), (76, 572)]))
    # Cute geometric perched stained-glass owl!
    s.append(oval(268, 418, 92, 112))
    # Pointed ear tufts
    s.append(poly([(192, 315), (208, 255), (242, 305)]))
    s.append(poly([(344, 315), (328, 255), (294, 305)]))
    # Big round spectacle owl eyes & diamond beak
    s.append(oval(232, 345, 36, 36))
    s.append(oval(304, 345, 36, 36))
    s.append(oval(232, 345, 14, 14, fill="#111111"))
    s.append(oval(304, 345, 14, 14, fill="#111111"))
    s.append(poly([(268, 368), (284, 392), (268, 412), (252, 392)]))
    # Scalloped belly feather grid
    s.append(oval(268, 465, 58, 56))
    s.append(line(214, 465, 322, 465, sw=6))
    return s


def draw_78_rainbow_bridge_window():
    s = []
    # Square stained-glass window featuring a 5-band rainbow arching over fluffy clouds & emerald hills!
    s.append(rrect(66, 146, 468, 508, 28))
    # 5 concentric rainbow bands spanning across window
    for r in (212, 178, 144, 110, 76):
        pts = []
        for i in range(19):
            a = math.radians(180 + i * 10)
            pts.append((CX + r * math.cos(a), 478 + r * math.sin(a)))
        for i in range(len(pts) - 1):
            s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=8))
    # Rolling stained-glass hills & fluffy clouds at bottom
    s.append(smooth_poly([(66, 512), (185, 458), (300, 502), (415, 458), (534, 512), (534, 654), (66, 654)]))
    for cx, cy in ((138, 478), (462, 478)):
        s.append(oval(cx, cy, 56, 38))
        s.append(oval(cx - 28, cy + 12, 34, 28))
        s.append(oval(cx + 28, cy + 12, 34, 28))
    # Stars twinkling in top corners
    s.append(poly(star_pts(136, 222, 34, 15, 5, -90)))
    s.append(poly(star_pts(464, 222, 34, 15, 5, -90)))
    return s


def draw_79_angel_harp_window():
    s = []
    # Pointed stained-glass arch framing a golden musical lyre harp with soaring angel wings!
    s.append(poly(stained_arch_frame()))
    # Radiating stained-glass halo rays behind harp
    for i in range(7):
        a = math.radians(-150 + i * 20)
        s.append(line(300, 385, 300 + 205 * math.cos(a), 385 + 205 * math.sin(a), sw=6))
    # Twin symmetrical wings embracing the harp
    for side in (-1, 1):
        s.append(smooth_poly([
            (300 + side * 42, 415), (300 + side * 165, 298),
            (300 + side * 192, 425), (300 + side * 126, 545), (300 + side * 48, 512),
        ]))
    # Classic golden curved lyre harp + vertical strings!
    s.append(rrect(225, 526, 150, 54, 18))
    s.append(arc(300, 412, 92, 132, 180, 180, sw=16))
    s.append(rrect(218, 276, 164, 34, 12))
    for sx in (248, 274, 300, 326, 352):
        s.append(line(sx, 310, sx, 526, sw=6))
    return s


def draw_80_castle_tower_arch_glass():
    s = []
    # Stained-glass fairytale castle spires framed inside a grand pointed arch!
    s.append(poly(stained_arch_frame()))
    # Castle base wall & arched wooden gate
    s.append(rrect(136, 442, 328, 230, 8))
    gate = [(248, 672), (248, 562)]
    for i in range(13):
        a = math.radians(180 + i * 15)
        gate.append((300 + 52 * math.cos(a), 562 + 48 * math.sin(a)))
    gate.append((352, 672))
    s.append(poly(gate))
    # 3 castle turrets & pointed roofs!
    for tx, tw, th in ((152, 82, 145), (254, 92, 205), (366, 82, 145)):
        s.append(rrect(tx, 442 - th, tw, th, 4))
        s.append(poly([(tx - 12, 442 - th), (tx + tw + 12, 442 - th), (tx + tw / 2, 442 - th - 96)]))
        s.append(oval(tx + tw / 2, 442 - th * 0.52, 18, 26))
    return s


# ===========================================================================
# 81–90: PATTERNED ANIMAL SILHOUETTES
# ===========================================================================

def draw_81_zentangle_elephant():
    s = []
    # Front-facing majestic symmetrical Mandala Elephant head with patterned ears & trunk!
    # Giant fanning patterned ears
    for side in (-1, 1):
        s.append(smooth_poly([
            (CX + side * 62, 212), (CX + side * 228, 178), (CX + side * 268, 336),
            (CX + side * 226, 488), (CX + side * 106, 468), (CX + side * 64, 382),
        ]))
        # Mandala concentric arcs inside each ear
        s.append(oval(CX + side * 168, 332, 68, 92))
        s.append(oval(CX + side * 168, 332, 32, 46))
    # Rounded elephant head & long hanging patterned trunk!
    s.append(oval(CX, 325, 112, 128))
    s.append(smooth_poly([(245, 388), (355, 388), (338, 622), (376, 658), (300, 682), (262, 612)]))
    # Horizontal decorative rings along trunk
    for ty in (455, 512, 568, 618):
        s.append(line(262, ty, 338, ty, sw=6))
    # Curved ivory tusks!
    s.append(smooth_poly([(232, 405), (168, 488), (212, 512), (255, 435)]))
    s.append(smooth_poly([(368, 405), (432, 488), (388, 512), (345, 435)]))
    # Forehead jewel mandala & peaceful eyes
    s.append(poly(star_pts(CX, 262, 46, 20, 8, -90)))
    s.extend(eye(248, 338, 16, 1, 0))
    s.extend(eye(352, 338, 16, -1, 0))
    return s


def draw_82_mosaic_sea_turtle():
    s = []
    # Top-down symmetrical Sea Turtle with geometric hexagon-mosaic shell!
    # Head & tail
    s.append(oval(CX, 168, 52, 64))
    s.extend(eye(278, 152, 10, 0, -1))
    s.extend(eye(322, 152, 10, 0, -1))
    s.append(poly([(278, 622), (322, 622), (300, 686)]))
    # 4 graceful patterned flippers
    for side in (-1, 1):
        s.append(smooth_poly([
            (CX + side * 112, 272), (CX + side * 255, 222), (CX + side * 268, 305),
            (CX + side * 195, 385), (CX + side * 118, 348),
        ]))
        s.append(smooth_poly([
            (CX + side * 98, 532), (CX + side * 204, 575), (CX + side * 176, 648),
            (CX + side * 78, 598),
        ]))
    # Large oval turtle carapace shell divided into bold stained-glass scutes!
    s.append(oval(CX, 425, 168, 212))
    s.append(oval(CX, 425, 134, 174))
    # Central column of 3 hexagons inside shell!
    for sy in (315, 425, 535):
        s.append(poly(reg_poly(CX, sy, 54, 6, 0)))
    # Side scute dividers
    for ang in (-145, -90, -35, 35, 90, 145):
        rad = math.radians(ang)
        s.append(line(
            CX + 56 * math.cos(rad), 425 + 68 * math.sin(rad),
            CX + 162 * math.cos(rad), 425 + 204 * math.sin(rad), sw=6
        ))
    return s


def draw_83_patterned_forest_owl():
    s = []
    # Ornate folk-art symmetrical owl silhouette packed with joyful feather patterns!
    # Little owl feet claws on branch
    s.append(line(92, 648, 508, 648, sw=10))
    for fx in (238, 362):
        s.append(oval(fx, 638, 32, 20))
    # Plump teardrop owl body + horned ear tufts
    s.append(smooth_poly([
        (178, 168), (242, 218), (358, 218), (422, 168),
        (456, 336), (446, 535), (376, 636), (224, 636), (154, 535), (144, 336),
    ]))
    # Left & right patterned tucked wings
    for side in (-1, 1):
        s.append(smooth_poly([
            (CX + side * 124, 372), (CX + side * 172, 468),
            (CX + side * 138, 595), (CX + side * 88, 522),
        ]))
        s.append(line(CX + side * 106, 455, CX + side * 158, 478, sw=6))
        s.append(line(CX + side * 98, 512, CX + side * 148, 535, sw=6))
    # Huge mandala concentric owl eyes + beak!
    for ex in (236, 364):
        s.append(oval(ex, 315, 58, 58))
        s.append(oval(ex, 315, 34, 34))
        s.append(oval(ex, 315, 14, 14, fill="#111111"))
    s.append(poly([(300, 336), (326, 378), (300, 412), (274, 378)]))
    # Scalloped folk-art belly plumage rows
    for ry, cnt in ((465, 3), (528, 4), (586, 3)):
        sp = 64
        sx = CX - (cnt - 1) * sp / 2.0
        for k in range(cnt):
            s.append(oval(sx + k * sp, ry, 28, 24))
    return s


def draw_84_geometric_fox_face():
    s = []
    # Low-poly Origami Geometric Fox portrait with crisp triangular facets!
    # Giant pointed fox ears
    s.append(poly([(136, 312), (108, 128), (255, 222)]))
    s.append(poly([(148, 288), (132, 175), (226, 232)]))
    s.append(poly([(464, 312), (492, 128), (345, 222)]))
    s.append(poly([(452, 288), (468, 175), (374, 232)]))
    # Low-poly faceted fox head outline!
    s.append(poly([
        (255, 222), (345, 222), (464, 312), (508, 458),
        (300, 668), (92, 458), (136, 312),
    ]))
    # Internal origami facet lines creating bold fillable polygons!
    s.append(line(300, 222, 300, 668, sw=7))
    s.append(line(136, 312, 300, 412, sw=7))
    s.append(line(464, 312, 300, 412, sw=7))
    s.append(line(92, 458, 300, 412, sw=7))
    s.append(line(508, 458, 300, 412, sw=7))
    s.append(line(92, 458, 248, 526, sw=7))
    s.append(line(508, 458, 352, 526, sw=7))
    s.append(line(248, 526, 352, 526, sw=7))
    # Sleek diamond fox eyes & triangular nose tip!
    s.append(poly([(182, 435), (224, 415), (256, 442), (218, 458)]))
    s.append(poly([(418, 435), (376, 415), (344, 442), (382, 458)]))
    s.append(poly([(264, 608), (336, 608), (300, 668)]))
    return s


def draw_85_mandala_lion_mane():
    s = []
    # Regal Lion face framed by an explosion of 16 symmetrical mandala mane petals!
    for i in range(16):
        s.append(radial_petal(CX, CY, 132, 258, 36, i * 22.5))
    for i in range(16):
        s.append(radial_petal(CX, CY, 112, 206, 26, i * 22.5 + 11.25))
    # Round royal lion face + twin rounded ears
    s.append(oval(192, 272, 44, 44))
    s.append(oval(408, 272, 44, 44))
    s.append(oval(CX, CY, 134, 134))
    # Friendly noble lion eyes, triangular nose & whisker pads!
    s.extend(eye(246, 378, 20, 2, -1))
    s.extend(eye(354, 378, 20, -2, -1))
    s.append(poly([(272, 412), (328, 412), (300, 452)]))
    s.append(oval(266, 472, 34, 26))
    s.append(oval(334, 472, 34, 26))
    # Forehead crown star
    s.append(poly(star_pts(CX, 315, 26, 12, 5, -90)))
    return s


def draw_86_patchwork_giraffe_neck():
    s = []
    # Tall cheerful Patchwork Giraffe portrait filled with crisp geometric quilt spots!
    # Tall neck rising from bottom edge
    s.append(poly([(215, 682), (242, 348), (358, 348), (385, 682)]))
    # Cute giraffe horns (ossicones) & flapping side ears
    for side in (-1, 1):
        s.append(rrect(CX + side * 38 - 14, 128, 28, 96, 12))
        s.append(oval(CX + side * 38, 126, 24, 24))
        s.append(rot_oval(CX + side * 138, 238, 66, 32, side * -18))
    # Long friendly giraffe head & oval muzzle
    s.append(oval(CX, 282, 92, 112))
    s.append(oval(CX, 348, 72, 48))
    s.append(oval(276, 342, 10, 14))
    s.append(oval(324, 342, 10, 14))
    s.append(arc(CX, 368, 28, 16, 15, 150, sw=6))
    s.extend(eye(256, 256, 18, 2, -1))
    s.extend(eye(344, 256, 18, -2, -1))
    # Bold geometric patchwork giraffe spots down neck!
    for sx, sy, sr in ((265, 442, 34), (336, 478, 32), (252, 545, 36), (345, 588, 34), (275, 642, 32)):
        s.append(poly(reg_poly(sx, sy, sr, 5, sx)))
    return s


def draw_87_floral_whale_silhouette():
    s = []
    # Giant joyful breaching whale silhouette filled with botanical flowers & waves!
    # Heart-shaped water spout fountain at top!
    s.append(smooth_poly([(255, 272), (242, 172), (178, 148), (156, 198), (208, 222), (242, 272)]))
    s.append(smooth_poly([(272, 272), (285, 172), (348, 148), (370, 198), (318, 222), (284, 272)]))
    # Massive curved whale body + sweeping fluke tail!
    s.append(smooth_poly([
        (78, 478), (92, 336), (222, 268), (378, 315), (435, 422),
        (485, 345), (532, 368), (478, 468), (528, 542), (475, 565),
        (415, 495), (322, 578), (168, 582), (96, 542),
    ]))
    # Belly stripes & patterned floral mandala blooming on whale's back!
    s.append(line(92, 505, 328, 505, sw=7))
    for bx in (152, 206, 262):
        s.append(line(bx, 505, bx, 578, sw=6))
    for i in range(6):
        s.append(radial_petal(252, 392, 20, 74, 18, i * 60))
    s.append(oval(252, 392, 22, 22))
    s.extend(eye(142, 438, 14, -1, 0))
    return s


def draw_88_striped_bengal_tiger_mask():
    s = []
    # Symmetrical bold Bengal Tiger portrait with crisp graphic stripes!
    # Rounded tiger ears
    s.append(oval(146, 222, 56, 56))
    s.append(oval(454, 222, 56, 56))
    s.append(oval(146, 222, 30, 30))
    s.append(oval(454, 222, 30, 30))
    # Fluffy cheek-tufted tiger face
    s.append(smooth_poly([
        (300, 186), (432, 222), (508, 368), (478, 492),
        (412, 565), (300, 622), (188, 565), (122, 492),
        (92, 368), (168, 222),
    ]))
    # Iconic bold symmetrical forehead & cheek tiger stripes!
    s.append(poly([(272, 192), (328, 192), (300, 298)]))
    for side in (-1, 1):
        s.append(poly([(CX + side * 62, 212), (CX + side * 112, 228), (CX + side * 58, 302)]))
        s.append(poly([(CX + side * 188, 358), (CX + side * 204, 398), (CX + side * 124, 385)]))
        s.append(poly([(CX + side * 176, 442), (CX + side * 186, 482), (CX + side * 114, 462)]))
    # Fierce friendly eyes, nose & muzzle
    s.extend(eye(226, 368, 24, 2, 0))
    s.extend(eye(374, 368, 24, -2, 0))
    s.append(poly([(264, 435), (336, 435), (300, 482)]))
    s.append(oval(255, 515, 46, 34))
    s.append(oval(345, 515, 46, 34))
    return s


def draw_89_tribal_wolf_medallion():
    s = []
    # Circular nature medallion with howling wolf silhouette against glowing crescent moon & pines!
    s.append(oval(CX, CY, 250, 250))
    # Large crescent moon in upper left sky
    s.append(oval(188, 268, 68, 68))
    s.append(poly(star_pts(398, 232, 32, 14, 5, -90)))
    # Dramatic howling wolf bust facing upward-left!
    s.append(smooth_poly([
        (132, 612), (178, 445), (218, 368), (168, 298), (195, 272),
        (278, 312), (336, 232), (362, 312), (398, 268), (402, 355),
        (438, 458), (468, 612), (300, 648),
    ]))
    # Geometric tribal collar bands across wolf chest!
    s.append(line(166, 515, 434, 515, sw=7))
    s.append(line(148, 578, 452, 578, sw=7))
    s.append(poly(reg_poly(300, 546, 26, 4, 0)))
    return s


def draw_90_decorative_peacock_bird():
    s = []
    # Full majestic proud peacock standing front-and-center with giant fanned mandala tail!
    # Giant semicircular tail fan of 9 ornate plumes behind body!
    for i in range(9):
        ang = -168 + i * 19.5
        s.append(radial_drop(CX, 468, 72, 254, 32, ang))
        rad = math.radians(ang)
        s.append(oval(CX + 206 * math.cos(rad), 468 + 206 * math.sin(rad), 18, 18))
    # Graceful S-necked peacock body & royal head crest!
    s.append(oval(CX, 512, 68, 92))
    s.append(rrect(278, 342, 44, 118, 20))
    s.append(oval(CX, 328, 44, 42))
    # 3 crown plumes atop head
    for ox in (-24, 0, 24):
        s.append(line(CX, 286, CX + ox, 242, sw=6))
        s.append(oval(CX + ox, 236, 10, 10))
    s.append(poly([(288, 338), (312, 338), (300, 368)]))
    s.extend(eye(284, 322, 9, 1, 0))
    s.extend(eye(316, 322, 9, -1, 0))
    # Feet standing on perch line
    s.append(line(276, 602, 276, 668, sw=8))
    s.append(line(324, 602, 324, 668, sw=8))
    s.append(line(178, 668, 422, 668, sw=8))
    return s


# ===========================================================================
# 91–100: ZEN DOODLES & NATURE ART
# ===========================================================================

def draw_91_mushroom_fairy_ring():
    s = []
    # Whimsical cluster of 3 enchanted toadstool mushrooms growing on mossy hill with sparkles!
    # Grassy mossy hill
    s.append(smooth_poly([(76, 668), (128, 565), (300, 542), (472, 565), (524, 668)]))
    # Left & right smaller companion mushrooms
    for mx, my, mw, mh in ((162, 468, 86, 56), (438, 488, 82, 52)):
        s.append(rrect(mx - 22, my + 24, 44, 98, 16))
        s.append(smooth_poly([(mx - mw, my + 32), (mx - mw * 0.72, my - mh), (mx, my - mh - 18), (mx + mw * 0.72, my - mh), (mx + mw, my + 32)]))
        s.append(oval(mx - 26, my - 10, 16, 16))
        s.append(oval(mx + 26, my - 14, 14, 14))
    # Giant centerpiece polka-dot fairytale mushroom!
    s.append(rrect(256, 368, 88, 192, 28))
    s.append(smooth_poly([(142, 382), (178, 222), (300, 178), (422, 222), (458, 382)]))
    for px, py, pr in ((218, 295, 28), (300, 242, 32), (382, 295, 28), (272, 336, 22), (345, 342, 20)):
        s.append(oval(px, py, pr, pr))
    # Tiny fairy sparkles floating above!
    s.append(poly(star_pts(156, 198, 28, 12, 4, -90)))
    s.append(poly(star_pts(444, 198, 28, 12, 4, -90)))
    return s


def draw_92_tree_of_life_circle():
    s = []
    # Iconic Celtic Tree of Life inside a circular medallion with roots below & spiral leafy branches above!
    s.append(oval(CX, CY, 250, 250))
    # Ground horizon curve separating roots and branches
    s.append(line(98, 528, 502, 528, sw=7))
    # Sturdy tree trunk + flaring roots below!
    s.append(smooth_poly([(264, 528), (274, 368), (326, 368), (336, 528)]))
    for rx in (198, 258, 342, 402):
        s.append(line(300, 528, rx, 612, sw=8))
    # Sweeping symmetrical branches & lush circular canopy clusters!
    for bx, by, br in (
        (300, 232, 64), (204, 272, 56), (396, 272, 56),
        (146, 358, 52), (454, 358, 52), (228, 352, 48), (372, 352, 48),
    ):
        s.append(oval(bx, by, br, br))
    s.append(oval(300, 232, 28, 28))
    return s


def draw_93_winding_river_hills():
    s = []
    # Zen storybook landscape of patchwork quilted rolling hills, winding river & radiant sun!
    s.append(rrect(68, 138, 464, 524, 28))
    # Radiant sun in upper sky
    s.append(oval(300, 232, 62, 62))
    for i in range(7):
        a = math.radians(-165 + i * 25)
        s.append(line(300 + 78 * math.cos(a), 232 + 78 * math.sin(a), 300 + 116 * math.cos(a), 232 + 116 * math.sin(a), sw=7))
    # Overlapping quilted rolling hillside curves!
    for hy, amp, phase in ((342, 32, 0), (432, 36, 1.5), (528, 34, 3.0)):
        pts = [(68 + k * (464 / 16.0), hy + amp * math.sin(k * 0.45 + phase)) for k in range(17)]
        for i in range(len(pts) - 1):
            s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=8))
    # Winding S-shaped river cutting through hills down to foreground!
    river_l = catmull_open([(282, 348), (222, 442), (312, 535), (212, 662)])
    river_r = catmull_open([(318, 348), (278, 442), (382, 535), (332, 662)])
    s.append(poly(river_l + list(reversed(river_r))))
    return s


def draw_94_dreamcatcher_feathers():
    s = []
    # Boho woven Dreamcatcher hoop with spiderweb star & 3 dangling patterned feathers!
    # Hanging loop at top
    s.append(oval(CX, 118, 20, 20))
    # Outer woven dreamcatcher hoop ring
    s.append(oval(CX, 305, 168, 168))
    s.append(oval(CX, 305, 144, 144))
    # Woven dreamcatcher web star inside hoop!
    s.append(poly(star_pts(CX, 305, 142, 78, 8, -90)))
    s.append(poly(star_pts(CX, 305, 78, 36, 8, -67.5)))
    s.append(oval(CX, 305, 28, 28))
    # 3 hanging beaded strings & lush feathers below!
    for fx, fy, fh in ((192, 568, 92), (300, 608, 104), (408, 568, 92)):
        s.append(line(fx, 462, fx, fy - fh + 12, sw=6))
        s.append(oval(fx, 492, 16, 16))
        s.append(smooth_poly([(fx, fy - fh), (fx + 38, fy - 12), (fx, fy + 68), (fx - 38, fy - 12)]))
        s.append(line(fx, fy - fh + 8, fx, fy + 62, sw=5))
    return s


def draw_95_hot_air_sky_balloons():
    s = []
    # Three cheerful patterned hot air balloons drifting among fluffy clouds!
    def balloon(cx, cy, sc):
        out = [
            oval(cx, cy, 92 * sc, 102 * sc),
            line(cx, cy - 102 * sc, cx, cy + 102 * sc, sw=6),
            line(cx - 88 * sc, cy, cx + 88 * sc, cy, sw=6),
            line(cx - 26 * sc, cy + 98 * sc, cx - 22 * sc, cy + 138 * sc, sw=6),
            line(cx + 26 * sc, cy + 98 * sc, cx + 22 * sc, cy + 138 * sc, sw=6),
            rrect(cx - 32 * sc, cy + 138 * sc, 64 * sc, 46 * sc, 10),
        ]
        return out

    s.extend(balloon(300, 268, 1.15))
    s.extend(balloon(148, 442, 0.72))
    s.extend(balloon(452, 418, 0.72))
    # Fluffy clouds drifting below
    for cx, cy in ((235, 622), (405, 612)):
        s.append(oval(cx, cy, 68, 34))
        s.append(oval(cx - 34, cy + 10, 36, 26))
        s.append(oval(cx + 34, cy + 10, 36, 26))
    return s


def draw_96_zen_stacking_stones():
    s = []
    # Peaceful balanced cairn of 5 smooth patterned zen river pebbles above rippling water!
    # Rippling water rings at base
    s.append(oval(CX, 632, 232, 42))
    s.append(oval(CX, 632, 162, 26))
    # 5 graduated balanced smooth zen stones (bottom to top)
    stones = [
        (CX, 578, 152, 52),
        (CX - 8, 488, 124, 46),
        (CX + 10, 404, 98, 42),
        (CX - 6, 326, 74, 36),
        (CX + 4, 258, 52, 30),
    ]
    for sx, sy, rx, ry in stones:
        s.append(oval(sx, sy, rx, ry))
        s.append(line(sx - rx * 0.72, sy, sx + rx * 0.72, sy, sw=5))
    # Tiny floating cherry leaf & sun halo behind top stone!
    s.append(oval(CX, 178, 44, 44))
    s.append(rot_oval(146, 262, 42, 18, -28))
    s.append(rot_oval(454, 298, 42, 18, 28))
    return s


def draw_97_crystal_geode_cluster():
    s = []
    # Cluster of 5 sharp faceted quartz crystals rising from a sparkling rocky geode base!
    # Rocky crystalline base
    s.append(smooth_poly([(106, 658), (128, 545), (300, 515), (472, 545), (494, 658)]))
    # 5 angled hexagonal crystal spires (outer-left to outer-right)
    crystals = [
        [(136, 565), (96, 342), (142, 265), (196, 332), (218, 545)],
        [(198, 545), (192, 245), (242, 162), (288, 242), (278, 535)],
        [(258, 535), (264, 198), (308, 118), (356, 198), (348, 535)],
        [(336, 542), (358, 258), (412, 188), (446, 272), (402, 555)],
        [(396, 562), (438, 368), (492, 312), (512, 392), (462, 575)],
    ]
    for pts in crystals:
        s.append(poly(pts))
        # Facet ridge line down each crystal point
        tip = pts[2]
        mid_b = ((pts[0][0] + pts[4][0]) * 0.5, (pts[0][1] + pts[4][1]) * 0.5)
        s.append(line(tip[0], tip[1], mid_b[0], mid_b[1], sw=6))
    # Magic sparkle stars around crystal tips
    s.append(poly(star_pts(156, 188, 26, 11, 4, -90)))
    s.append(poly(star_pts(468, 222, 26, 11, 4, -90)))
    return s


def draw_98_paper_lantern_garland():
    s = []
    # 3 glowing festive patterned Asian paper lanterns hanging at staggered heights!
    s.append(line(62, 148, 538, 148, sw=9))
    lanterns = [
        (146, 342, 74, 88),
        (300, 428, 96, 112),
        (454, 342, 74, 88),
    ]
    for lx, ly, rx, ry in lanterns:
        s.append(line(lx, 148, lx, ly - ry - 14, sw=7))
        # Top & bottom golden caps
        s.append(rrect(lx - rx * 0.52, ly - ry - 18, rx * 1.04, 24, 8))
        s.append(rrect(lx - rx * 0.52, ly + ry - 6, rx * 1.04, 24, 8))
        # Ribbed glowing lantern globe!
        s.append(oval(lx, ly, rx, ry))
        s.append(oval(lx, ly, rx * 0.55, ry))
        s.append(line(lx, ly - ry, lx, ly + ry, sw=6))
        # Flowing bottom silk tassel!
        s.append(line(lx, ly + ry + 18, lx, ly + ry + 78, sw=8))
        s.append(poly([(lx, ly + ry + 56), (lx - 18, ly + ry + 108), (lx + 18, ly + ry + 108)]))
    return s


def draw_99_songbird_cherry_branch():
    s = []
    # Joyful plump songbird perched on a sweeping spring cherry-blossom branch!
    # Diagonal branch cutting across canvas
    s.append(poly([(68, 558), (532, 378), (532, 412), (68, 592)]))
    # 4 five-petal cherry blossoms blooming along the branch!
    for bx, by in ((128, 532), (222, 522), (438, 398), (492, 428)):
        for p in range(5):
            a = math.radians(p * 72)
            s.append(oval(bx + 22 * math.cos(a), by + 22 * math.sin(a), 16, 16))
        s.append(oval(bx, by, 12, 12))
    # Plump songbird perched happily in center!
    s.append(poly([(335, 422), (468, 312), (488, 345), (362, 455)]))
    s.append(rot_oval(286, 405, 118, 86, -16))
    s.append(rot_oval(305, 415, 76, 44, -12))
    s.append(oval(212, 318, 62, 58))
    s.append(poly([(154, 315), (108, 328), (156, 342)]))
    s.extend(eye(198, 308, 14, -1, 0))
    # Musical notes floating up from singing bird!
    s.append(oval(142, 232, 18, 14))
    s.append(line(158, 230, 158, 168, sw=7))
    s.append(line(158, 168, 188, 182, sw=8))
    return s


def draw_100_peaceful_moon_mountain():
    s = []
    # Grand circular Zen Masterpiece combining crescent moon, lotus clouds, pagoda & mountain reflection!
    s.append(oval(CX, CY, 254, 254))
    # Horizon water line
    s.append(line(58, 468, 542, 468, sw=8))
    # Giant glowing full moon centered in upper sky
    s.append(oval(300, 278, 92, 92))
    # Twin layered mountain silhouettes framing moon!
    s.append(poly([(76, 468), (195, 315), (322, 468)]))
    s.append(poly([(278, 468), (405, 315), (524, 468)]))
    # Peaceful tiered pagoda silhouette perched on left ridge
    s.append(rrect(274, 398, 52, 70, 4))
    s.append(poly([(246, 402), (354, 402), (300, 355)]))
    s.append(poly([(258, 362), (342, 362), (300, 326)]))
    # Mirrored reflection waves & floating lotus blossom on calm lake below!
    for wy, w in ((515, 186), (562, 138), (608, 86)):
        s.append(line(300 - w, wy, 300 + w, wy, sw=7))
    # Fluffy clouds drifting past moon
    s.append(oval(162, 245, 54, 24))
    s.append(oval(438, 245, 54, 24))
    return s


MANDALA_BUNDLE_PART_2 = [
    ("Great Ocean Wave Crest", "Ocean & Water Waves", draw_51_great_wave_crest),
    ("Nautilus Spiral Shell", "Ocean & Water Waves", draw_52_nautilus_spiral_shell),
    ("Swirling Sea Whirlpool", "Ocean & Water Waves", draw_53_swirling_sea_ripple),
    ("Coral Reef Fan Garden", "Ocean & Water Waves", draw_54_coral_reef_fan),
    ("Starfish & Scallop Tile", "Ocean & Water Waves", draw_55_starfish_scallop_tile),
    ("Koi Pond Yin-Yang", "Ocean & Water Waves", draw_56_koi_pond_yinyang),
    ("Seahorse Pearl Symmetry", "Ocean & Water Waves", draw_57_seahorse_kelp_symmetry),
    ("Waterfall Cascade Arch", "Ocean & Water Waves", draw_58_waterfall_cascade_arches),
    ("Ocean Bubble Vortex", "Ocean & Water Waves", draw_59_bubble_ring_vortex),
    ("Lighthouse Cove Medallion", "Ocean & Water Waves", draw_60_lighthouse_cove_medallion),
    ("Diwali Diya Rangoli", "Festive Rangoli & Mehndi", draw_61_diwali_diya_rangoli),
    ("Peacock Plume Rangoli", "Festive Rangoli & Mehndi", draw_62_peacock_plume_rangoli),
    ("Paisley Swirl Medallion", "Festive Rangoli & Mehndi", draw_63_paisley_swirl_medallion),
    ("Lotus Kalash Rangoli", "Festive Rangoli & Mehndi", draw_64_lotus_kalash_rangoli),
    ("Eight-Petal Kolam Star", "Festive Rangoli & Mehndi", draw_65_eight_petal_kolam_star),
    ("Festive Toran Door Arch", "Festive Rangoli & Mehndi", draw_66_festival_toran_arch),
    ("Marigold & Bell Mandala", "Festive Rangoli & Mehndi", draw_67_bell_marigold_pattern),
    ("Spinning Chakri Rangoli", "Festive Rangoli & Mehndi", draw_68_spiral_chakri_rangoli),
    ("Royal Elephant Rangoli", "Festive Rangoli & Mehndi", draw_69_royal_elephant_rangoli),
    ("Sunburst Alpana Ring", "Festive Rangoli & Mehndi", draw_70_sunburst_alpana_ring),
    ("Cathedral Rose Window", "Stained Glass Windows", draw_71_cathedral_rose_window),
    ("Archway Tulip Window", "Stained Glass Windows", draw_72_archway_tulip_window),
    ("Sunset Horizon Glass", "Stained Glass Windows", draw_73_sunset_lighthouse_glass),
    ("Sailing Ship Porthole", "Stained Glass Windows", draw_74_sailing_ship_window),
    ("Hot-Air Balloon Glass", "Stained Glass Windows", draw_75_hot_air_balloon_glass),
    ("Alpine Mountain Arch", "Stained Glass Windows", draw_76_mountain_sunrise_arch),
    ("Moonlit Owl Window", "Stained Glass Windows", draw_77_owl_moonlit_tree_glass),
    ("Rainbow Bridge Window", "Stained Glass Windows", draw_78_rainbow_bridge_window),
    ("Angel Wing Harp Window", "Stained Glass Windows", draw_79_angel_harp_window),
    ("Castle Spire Arch Glass", "Stained Glass Windows", draw_80_castle_tower_arch_glass),
    ("Mandala Elephant Portrait", "Patterned Animal Silhouettes", draw_81_zentangle_elephant),
    ("Mosaic Sea Turtle", "Patterned Animal Silhouettes", draw_82_mosaic_sea_turtle),
    ("Folk-Art Forest Owl", "Patterned Animal Silhouettes", draw_83_patterned_forest_owl),
    ("Geometric Origami Fox", "Patterned Animal Silhouettes", draw_84_geometric_fox_face),
    ("Mandala Lion Mane", "Patterned Animal Silhouettes", draw_85_mandala_lion_mane),
    ("Patchwork Giraffe Neck", "Patterned Animal Silhouettes", draw_86_patchwork_giraffe_neck),
    ("Floral Breaching Whale", "Patterned Animal Silhouettes", draw_87_floral_whale_silhouette),
    ("Striped Bengal Tiger Mask", "Patterned Animal Silhouettes", draw_88_striped_bengal_tiger_mask),
    ("Howling Wolf Medallion", "Patterned Animal Silhouettes", draw_89_tribal_wolf_medallion),
    ("Royal Fan Peacock Bird", "Patterned Animal Silhouettes", draw_90_decorative_peacock_bird),
    ("Mushroom Fairy Ring", "Zen Doodles & Nature Art", draw_91_mushroom_fairy_ring),
    ("Celtic Tree of Life", "Zen Doodles & Nature Art", draw_92_tree_of_life_circle),
    ("Quilted River Hills", "Zen Doodles & Nature Art", draw_93_winding_river_hills),
    ("Boho Feathered Dreamcatcher", "Zen Doodles & Nature Art", draw_94_dreamcatcher_feathers),
    ("Sky Balloons & Clouds", "Zen Doodles & Nature Art", draw_95_hot_air_sky_balloons),
    ("Zen Stacking River Stones", "Zen Doodles & Nature Art", draw_96_zen_stacking_stones),
    ("Sparkling Crystal Geode", "Zen Doodles & Nature Art", draw_97_crystal_geode_cluster),
    ("Festive Paper Lanterns", "Zen Doodles & Nature Art", draw_98_paper_lantern_garland),
    ("Songbird on Blossom Branch", "Zen Doodles & Nature Art", draw_99_songbird_cherry_branch),
    ("Peaceful Moon Pagoda Lake", "Zen Doodles & Nature Art", draw_100_peaceful_moon_mountain),
]


def main():
    all_drawings = MANDALA_BUNDLE_PART_1 + MANDALA_BUNDLE_PART_2
    assert len(all_drawings) == 100, f"Expected 100 unique drawings, got {len(all_drawings)}"
    titles = [t for t, _, _ in all_drawings]
    assert len(set(titles)) == 100, "Duplicate title detected in Bundle 10!"

    folder = os.path.join("bundles", "bundle-10")
    img_dir = os.path.join(folder, "images")
    os.makedirs(img_dir, exist_ok=True)

    for existing in os.listdir(img_dir):
        if existing.endswith(".png"):
            os.remove(os.path.join(img_dir, existing))

    render_tasks = []
    manifest_items = []
    recipes = []

    for i, (title, category, fn) in enumerate(all_drawings, start=1):
        shapes = fn()
        item_id = f"b10_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        render_tasks.append((out_png, shapes))
        manifest_items.append({
            "id": item_id,
            "title": title,
            "category": category,
            "imageUrl": f"{RAW_BASE}/bundle-10/images/{file_name}",
        })
        recipes.append({
            "id": item_id,
            "title": title,
            "category": category,
            "shapes": shapes,
        })

    print(f"Rendering all {len(render_tasks)} unique Mandalas, Patterns & Nature Art PNGs for Bundle 10...", flush=True)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, render_tasks))

    bundle_title = "Color Fill Bundle 10: Mandalas, Patterns & Nature Art"
    bundle_subtitle = "100 Truly Unique Pattern Drawings • 10 Art Themes"
    bundle_desc = (
        "100 completely unique mandalas, geometric tiles & nature art coloring pages — Lotus & Rose Mandalas, "
        "Sun & Moon Wheels, Moroccan & Honeycomb Tiles, Butterfly Symmetry, Botanical Leaves, Great Ocean Waves, "
        "Diwali Rangoli, Stained Glass Windows, Patterned Animal Portraits, and Zen Doodles! Zero repeats."
    )

    manifest = {
        "bundleId": "color-fill-bundle-10",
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
        "## Complete Mandalas & Nature Art Collection (100 Unique Drawings)",
        "",
    ]
    for item in manifest_items:
        readme_lines.append(f"- `{item['id']}` — **{item['title']}** ({item['category']})")
    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines) + "\n")

    recipe_asset = os.path.join("app", "src", "main", "assets", "bundle_10_recipes.json")
    os.makedirs(os.path.dirname(recipe_asset), exist_ok=True)
    with open(recipe_asset, "w", encoding="utf-8") as f:
        json.dump({"items": recipes}, f, separators=(",", ":"))

    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    preview_urls = [
        f"{RAW_BASE}/bundle-10/images/b10_001.png",
        f"{RAW_BASE}/bundle-10/images/b10_031.png",
        f"{RAW_BASE}/bundle-10/images/b10_061.png",
        f"{RAW_BASE}/bundle-10/images/b10_081.png",
    ]
    for entry in catalog.get("bundles", []):
        if entry.get("id") == "color-fill-bundle-10":
            entry["title"] = bundle_title
            entry["subtitle"] = bundle_subtitle
            entry["description"] = bundle_desc
            entry["itemCount"] = 100
            entry["version"] = 2
            entry["status"] = "ready"
            entry["previewUrls"] = preview_urls
            break

    catalog["version"] = max(catalog.get("version", 7), 8)
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    print("Successfully rendered all 100 truly unique Mandalas, Patterns & Nature Art drawings in Bundle 10!")


if __name__ == "__main__":
    main()
