#!/usr/bin/env python3
"""
Generates Color Fill Bundle 9: Yummy Food, Baking & Kitchen (Part 1 — 50 Truly Unique Drawings).

Every single one of the 50 drawings (b9_001 .. b9_050) has its own bespoke,
distinct vector silhouette (zero recycled templates or label-only clones),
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


# ===========================================================================
# 01–10: FRESH FRUITS
# ===========================================================================

def draw_01_apple_with_leaf():
    s = []
    # Curved stem & crisp leaf on top
    s.append(poly([(288, 228), (296, 136), (324, 144), (312, 232)]))
    s.append(smooth_poly([(310, 198), (376, 134), (448, 152), (422, 212), (345, 228)]))
    s.append(line(322, 202, 412, 168, sw=6))
    # Classic plump twin-lobed apple body
    s.append(smooth_poly([
        (300, 238), (382, 208), (474, 268), (488, 412), (432, 578),
        (348, 636), (300, 608), (252, 636), (168, 578), (112, 412),
        (126, 268), (218, 208),
    ]))
    # Gloss shine highlight & tiny cute leaf vein
    s.append(rot_oval(205, 326, 24, 48, 22))
    s.append(oval(186, 408, 12, 14))
    return s


def draw_02_banana_bunch():
    s = []
    # Woody crown stem joining 3 bananas
    s.append(poly([(232, 136), (308, 136), (336, 208), (218, 208)]))
    # Back banana (rightmost)
    s.append(smooth_poly([
        (305, 205), (425, 262), (498, 422), (476, 588), (392, 655),
        (356, 628), (412, 535), (415, 385), (292, 255),
    ]))
    # Middle banana
    s.append(smooth_poly([
        (268, 205), (368, 285), (415, 442), (372, 612), (268, 678),
        (236, 646), (305, 558), (326, 412), (245, 258),
    ]))
    # Front banana (leftmost)
    s.append(smooth_poly([
        (228, 205), (302, 305), (318, 468), (242, 622), (128, 668),
        (106, 632), (186, 555), (226, 415), (196, 262),
    ]))
    # Banana tip nubs
    s.append(oval(116, 652, 14, 12))
    s.append(oval(252, 664, 14, 12))
    s.append(oval(376, 644, 14, 12))
    return s


def draw_03_strawberry():
    s = []
    # Heart-shaped plump berry body
    s.append(smooth_poly([
        (300, 212), (428, 226), (485, 338), (446, 502),
        (362, 638), (300, 682), (238, 638), (154, 502),
        (115, 338), (172, 226),
    ]))
    # Leafy green crown calyx + stem
    s.append(rrect(286, 124, 28, 86, 10))
    s.append(poly([
        (300, 182), (382, 165), (442, 232), (358, 242),
        (385, 304), (300, 258), (215, 304), (242, 242),
        (158, 232), (218, 165),
    ]))
    # Teardrop seeds evenly placed across berry
    seeds = [
        (215, 345), (300, 345), (385, 345),
        (185, 428), (260, 428), (340, 428), (415, 428),
        (225, 512), (300, 512), (375, 512),
        (268, 592), (332, 592),
    ]
    for sx, sy in seeds:
        s.append(oval(sx, sy, 12, 18))
    return s


def draw_04_watermelon_slice():
    s = []
    # Outer thick green rind crescent
    outer = [(72, 315), (528, 315)]
    for i in range(19):
        ang = math.radians(i * 10)
        outer.append((300 + 228 * math.cos(ang), 315 + 258 * math.sin(ang)))
    s.append(poly(outer))
    # Middle white pith arc
    mid = [(98, 315), (502, 315)]
    for i in range(19):
        ang = math.radians(i * 10)
        mid.append((300 + 202 * math.cos(ang), 315 + 228 * math.sin(ang)))
    s.append(poly(mid))
    # Juicy red flesh inner wedge
    inner = [(122, 315), (478, 315)]
    for i in range(19):
        ang = math.radians(i * 10)
        inner.append((300 + 178 * math.cos(ang), 315 + 196 * math.sin(ang)))
    s.append(poly(inner))
    # Crisp watermelon seeds arranged radially!
    for sx, sy, deg in (
        (205, 385, 28), (265, 395, 10), (335, 395, -10), (395, 385, -28),
        (238, 458, 18), (300, 468, 0), (362, 458, -18),
    ):
        s.append(rot_oval(sx, sy, 10, 18, deg))
    return s


def draw_05_pineapple():
    s = []
    # Spiky tropical crown leaves on top
    s.append(smooth_poly([(272, 285), (168, 178), (242, 222), (225, 112), (288, 188), (300, 76), (312, 188), (375, 112), (358, 222), (432, 178), (328, 285)]))
    # Tall plump pineapple oval body
    s.append(oval(300, 488, 152, 206))
    # Classic criss-cross diamond lattice lines!
    for offset in (-160, -95, -30, 35, 100, 165):
        s.append(line(170, 345 + offset * 0.55, 430, 505 + offset * 0.55, sw=6))
        s.append(line(430, 345 + offset * 0.55, 170, 505 + offset * 0.55, sw=6))
    # Clean outer oval re-stroke so lattice stays crisp inside
    s.append(oval(300, 488, 152, 206, fill="none", sw=9))
    return s


def draw_06_grape_bunch():
    s = []
    # Vine stem + curling tendril + big grape leaf
    s.append(rrect(284, 112, 32, 92, 10))
    pts = catmull_open([(316, 155), (368, 132), (398, 168), (376, 202)])
    for i in range(len(pts) - 1):
        s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=7))
    s.append(smooth_poly([(284, 178), (195, 118), (125, 168), (156, 232), (236, 235)]))
    # Triangular pyramid cluster of plump round grapes (4 + 4 + 3 + 2 + 1 = 14 big grapes!)
    rows = [
        (258, [186, 262, 338, 414]),
        (338, [198, 268, 332, 402]),
        (418, [224, 300, 376]),
        (498, [262, 338]),
        (578, [300]),
    ]
    for ry, xs in rows:
        for gx in xs:
            s.append(oval(gx, ry, 44, 44))
            s.append(arc(gx - 12, ry - 12, 16, 16, 190, 85, sw=5))
    return s


def draw_07_fuzzy_peach():
    s = []
    # Stem & twin leaves on top
    s.append(rrect(288, 134, 24, 72, 10))
    s.append(smooth_poly([(292, 188), (218, 135), (148, 165), (186, 224), (268, 228)]))
    s.append(smooth_poly([(308, 188), (382, 135), (452, 165), (414, 224), (332, 228)]))
    # Pointed-bottom plump peach silhouette
    s.append(smooth_poly([
        (300, 224), (402, 208), (484, 295), (488, 442),
        (412, 588), (300, 668), (188, 588), (112, 442),
        (116, 295), (198, 208),
    ]))
    # Iconic curved peach cleft crease down middle!
    pts = catmull_open([(300, 224), (338, 345), (342, 495), (300, 665)])
    for i in range(len(pts) - 1):
        s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=7))
    s.append(rot_oval(202, 348, 22, 44, 20))
    return s


def draw_08_ripe_pear():
    s = []
    # Tilted stem + single leaf
    s.append(poly([(290, 178), (308, 102), (334, 112), (314, 182)]))
    s.append(smooth_poly([(315, 148), (392, 108), (446, 142), (405, 198), (332, 192)]))
    # Classic pear hourglass silhouette (narrow neck, wide plump base!)
    s.append(smooth_poly([
        (300, 178), (362, 206), (382, 312), (458, 428), (476, 548),
        (408, 656), (300, 682), (192, 656), (124, 548), (142, 428),
        (218, 312), (238, 206),
    ]))
    # Cute shine + speckled dots
    s.append(rot_oval(206, 495, 22, 46, -16))
    for dx, dy in ((385, 515), (408, 545), (368, 562)):
        s.append(oval(dx, dy, 8, 8))
    return s


def draw_09_twin_cherries():
    s = []
    # Arching joined stems forming a V with a leaf at the top knot!
    s.append(smooth_poly([(300, 152), (388, 105), (468, 155), (425, 222), (328, 212)]))
    s.append(line(322, 178, 425, 165, sw=6))
    # Left curving stem
    pts_l = catmull_open([(302, 156), (255, 285), (205, 435)])
    for i in range(len(pts_l) - 1):
        s.append(line(pts_l[i][0], pts_l[i][1], pts_l[i + 1][0], pts_l[i + 1][1], sw=10))
    # Right curving stem
    pts_r = catmull_open([(302, 156), (345, 295), (395, 455)])
    for i in range(len(pts_r) - 1):
        s.append(line(pts_r[i][0], pts_r[i][1], pts_r[i + 1][0], pts_r[i + 1][1], sw=10))
    # Two big glossy round cherries at bottom
    s.append(oval(196, 535, 112, 108))
    s.append(rot_oval(146, 496, 18, 34, 24))
    s.append(oval(402, 558, 112, 108))
    s.append(rot_oval(352, 518, 18, 34, 24))
    return s


def draw_10_halved_kiwi():
    s = []
    # Whole fuzzy kiwi peeking behind upper-right
    s.append(rot_oval(412, 298, 108, 134, 24))
    # Front big cross-section cut kiwi slice!
    s.append(oval(268, 462, 184, 184))
    s.append(oval(268, 462, 156, 156))
    # Starburst white core center
    s.append(poly(star_pts(268, 462, 74, 48, 12, -90)))
    # Ring of 12 crisp kiwi seeds radiating around the core!
    for i in range(12):
        ang = math.radians(i * 30)
        sx = 268 + 102 * math.cos(ang)
        sy = 462 + 102 * math.sin(ang)
        s.append(rot_oval(sx, sy, 13, 8, i * 30))
    return s


# ===========================================================================
# 11–20: GARDEN VEGETABLES
# ===========================================================================

def draw_11_leafy_carrot():
    s = []
    # Feathery 3-plume green carrot tops!
    s.append(smooth_poly([(285, 232), (212, 138), (242, 92), (292, 178)]))
    s.append(smooth_poly([(295, 228), (288, 92), (326, 86), (318, 228)]))
    s.append(smooth_poly([(315, 232), (378, 108), (418, 148), (332, 236)]))
    # Long tapered crunchy carrot root
    s.append(smooth_poly([
        (218, 242), (300, 222), (382, 242), (392, 322),
        (356, 518), (316, 688), (284, 688), (244, 518), (208, 322),
    ]))
    # Horizontal carrot ridge lines
    for cy, x1, x2 in ((312, 224, 315), (386, 286, 368), (468, 248, 322), (552, 282, 342)):
        s.append(line(x1, cy, x2, cy, sw=7))
    return s


def draw_12_broccoli_floret():
    s = []
    # Thick branching broccoli stalk base
    s.append(smooth_poly([(236, 405), (364, 405), (372, 658), (300, 682), (228, 658)]))
    s.append(line(268, 435, 268, 565, sw=7))
    s.append(line(332, 435, 332, 545, sw=7))
    # Side stalk leaf
    s.append(smooth_poly([(236, 525), (156, 472), (142, 545), (232, 588)]))
    # Big cloud-like bumpy broccoli crown florets!
    florets = [
        (168, 348, 86), (432, 348, 86),
        (218, 242, 92), (382, 242, 92),
        (300, 202, 98), (300, 342, 96),
    ]
    for fx, fy, fr in florets:
        s.append(oval(fx, fy, fr, fr * 0.88))
    # Curly texture arcs inside crown
    for cx, cy in ((195, 312), (298, 248), (405, 312), (262, 355), (348, 355)):
        s.append(arc(cx, cy, 26, 18, 195, 150, sw=6))
    return s


def draw_13_corn_on_cob():
    s = []
    # Tall rounded ear of corn in center
    s.append(smooth_poly([
        (300, 128), (378, 192), (392, 385), (368, 595),
        (300, 642), (232, 595), (208, 385), (222, 192),
    ]))
    # Crisp corn kernel grid lines!
    for kx in (254, 300, 346):
        s.append(line(kx, 165, kx, 575, sw=6))
    for ky in (225, 280, 335, 390, 445, 500):
        s.append(line(216, ky, 384, ky, sw=6))
    # Two peeling green corn husks curving up from bottom!
    s.append(smooth_poly([(298, 682), (176, 612), (96, 428), (146, 365), (218, 488), (288, 618)]))
    s.append(smooth_poly([(302, 682), (424, 612), (504, 428), (454, 365), (382, 488), (312, 618)]))
    # Bottom stem
    s.append(rrect(278, 642, 44, 58, 12))
    return s


def draw_14_round_tomato():
    s = []
    # Plump glossy tomato sphere
    s.append(oval(300, 442, 196, 174))
    # Star-shaped 5-point leafy calyx cap + stem on top
    s.append(rrect(286, 165, 28, 72, 10))
    s.append(poly(star_pts(300, 268, 122, 46, 5, -90)))
    # Glossy crescent highlight on left cheek
    s.append(rot_oval(188, 385, 24, 52, 22))
    s.append(oval(166, 462, 12, 14))
    return s


def draw_15_plump_eggplant():
    s = []
    # Curving pear-shaped eggplant body
    s.append(smooth_poly([
        (295, 192), (368, 226), (392, 365), (446, 508), (412, 638),
        (295, 685), (176, 636), (146, 512), (206, 362), (225, 228),
    ]))
    # Thick scalloped green cap + bent stem on top!
    s.append(smooth_poly([(285, 192), (275, 118), (322, 96), (332, 134), (315, 195)]))
    s.append(poly([
        (215, 232), (255, 184), (345, 184), (385, 232),
        (368, 305), (325, 265), (296, 326), (262, 265), (222, 305),
    ]))
    # Shiny highlight oval
    s.append(rot_oval(222, 518, 24, 56, -18))
    return s


def draw_16_bell_pepper():
    s = []
    # Thick curving green stem on top
    s.append(smooth_poly([(284, 242), (272, 152), (332, 126), (348, 164), (318, 182), (318, 244)]))
    # 3 plump ribbed bell pepper lobes (left, right, center front!)
    s.append(smooth_poly([(225, 242), (126, 268), (108, 435), (156, 612), (252, 646), (268, 445)]))
    s.append(smooth_poly([(375, 242), (474, 268), (492, 435), (444, 612), (348, 646), (332, 445)]))
    s.append(smooth_poly([(300, 238), (382, 262), (388, 445), (358, 636), (300, 668), (242, 636), (212, 445), (218, 262)]))
    # Gloss shine
    s.append(rot_oval(265, 365, 18, 44, 8))
    return s


def draw_17_harvest_pumpkin():
    s = []
    # Curled vine tendril + thick woody stem
    s.append(smooth_poly([(276, 242), (284, 138), (342, 124), (332, 242)]))
    s.append(arc(378, 198, 48, 36, 160, 220, sw=7))
    # 5 classic vertical pumpkin ribs (outermost -> inner -> center!)
    s.append(oval(156, 448, 86, 178))
    s.append(oval(444, 448, 86, 178))
    s.append(oval(224, 448, 92, 196))
    s.append(oval(376, 448, 92, 196))
    s.append(oval(300, 448, 84, 206))
    # Cheerful harvest smile on front rib
    s.extend(eye(256, 408, 18, 2, -1))
    s.extend(eye(344, 408, 18, -2, -1))
    s.append(arc(300, 456, 46, 28, 15, 150, sw=7))
    return s


def draw_18_button_mushroom():
    s = []
    # Plump curved stalk base sitting on grass tuft
    s.append(smooth_poly([(222, 395), (378, 395), (402, 615), (355, 678), (245, 678), (198, 615)]))
    # Underside gills ellipse
    s.append(oval(300, 402, 206, 56))
    for gx in (152, 204, 252, 348, 396, 448):
        s.append(line(gx, 385, 300, 428, sw=5))
    # Big dome mushroom cap on top!
    s.append(smooth_poly([
        (88, 396), (105, 252), (186, 158), (300, 128),
        (414, 158), (495, 252), (512, 396), (395, 376), (300, 372), (205, 376),
    ]))
    # Cute polka-dot cap spots
    for sx, sy, sr in ((205, 245, 34), (352, 212, 38), (425, 315, 28), (168, 336, 24), (295, 312, 30)):
        s.append(oval(sx, sy, sr, sr * 0.85))
    return s


def draw_19_striped_onion():
    s = []
    # Tall green sprout shoots rising from top tip
    s.append(smooth_poly([(290, 208), (242, 92), (268, 86), (304, 198)]))
    s.append(smooth_poly([(300, 202), (302, 74), (326, 78), (316, 202)]))
    s.append(smooth_poly([(312, 208), (368, 102), (392, 118), (326, 212)]))
    # Teardrop onion bulb body
    s.append(smooth_poly([
        (300, 196), (356, 275), (468, 382), (482, 512),
        (412, 628), (300, 654), (188, 628), (118, 512),
        (132, 382), (244, 275),
    ]))
    # Curved vertical onion skin stripes from tip to root!
    s.append(arc(300, 468, 118, 224, -75, 150, sw=6))
    s.append(arc(300, 468, 118, 224, 105, 150, sw=6))
    s.append(arc(300, 468, 52, 232, -80, 160, sw=6))
    s.append(arc(300, 468, 52, 232, 100, 160, sw=6))
    # Little wispy roots underneath
    for rx in (256, 282, 300, 318, 344):
        s.append(line(rx, 652, rx + (rx - 300) * 0.4, 706, sw=6))
    return s


def draw_20_pea_pod():
    s = []
    # Back curving green pod shell (diagonal banana-like cradle)
    s.append(smooth_poly([
        (106, 222), (245, 238), (412, 365), (512, 558),
        (485, 636), (315, 622), (168, 492), (96, 308),
    ]))
    # Stem loop at top-left
    s.append(arc(92, 192, 36, 36, 120, 210, sw=8))
    # 4 cute round plump peas snuggled inside the open pod!
    peas = [(192, 318), (268, 396), (344, 474), (422, 548)]
    for px, py in peas:
        s.append(oval(px, py, 56, 56))
        s.extend(eye(px - 16, py - 8, 9, 1, 0))
        s.extend(eye(px + 16, py - 8, 9, -1, 0))
        s.append(arc(px, py + 8, 16, 10, 15, 150, sw=5))
    # Front lip rim of the pod cradling the peas
    s.append(smooth_poly([(108, 308), (238, 478), (412, 608), (492, 628), (382, 646), (205, 528), (98, 342)]))
    return s


# ===========================================================================
# 21–30: CUPCAKES & CAKES
# ===========================================================================

def draw_21_swirl_cupcake():
    s = []
    # Fluted paper cupcake liner cup
    s.append(poly([(156, 442), (444, 442), (398, 672), (202, 672)]))
    for i in range(1, 6):
        x_top = 156 + (288 * i / 6.0)
        x_bot = 202 + (196 * i / 6.0)
        s.append(line(x_top, 442, x_bot, 672, sw=6))
    # 3 stacked fluffy frosting swirl tiers!
    s.append(rrect(128, 368, 344, 84, 42))
    s.append(rrect(168, 294, 264, 82, 40))
    s.append(smooth_poly([(212, 296), (242, 224), (300, 186), (358, 224), (388, 296)]))
    # Glossy cherry + stem sitting on top!
    s.append(line(300, 178, 336, 118, sw=7))
    s.append(oval(300, 188, 36, 36))
    # Cute sprinkles across frosting
    for sx, sy, deg in ((195, 408, 25), (275, 412, -20), (368, 405, 30), (248, 332, -25), (345, 335, 22)):
        s.append(rot_oval(sx, sy, 14, 6, deg))
    return s


def draw_22_three_tier_birthday_cake():
    s = []
    # Cake platter stand
    s.append(rrect(92, 648, 416, 32, 16))
    s.append(poly([(255, 680), (345, 680), (378, 725), (222, 725)]))
    # 3 candles + flames on top tier!
    for cx in (242, 300, 358):
        s.append(rrect(cx - 11, 162, 22, 78, 6))
        s.append(smooth_poly([(cx, 102), (cx + 16, 138), (cx, 160), (cx - 16, 138)]))
    # Top tier + wavy icing drips
    s.append(rrect(198, 238, 204, 118, 16))
    s.append(smooth_poly([(198, 275), (232, 308), (266, 278), (300, 312), (334, 278), (368, 308), (402, 275), (402, 238), (198, 238)]))
    # Middle tier + polka dots
    s.append(rrect(152, 356, 296, 138, 16))
    for dx in (200, 266, 334, 400):
        s.append(oval(dx, 425, 18, 18))
    # Bottom wide tier + scalloped swag border
    s.append(rrect(108, 494, 384, 154, 18))
    for ax in (156, 252, 348, 444):
        s.append(arc(ax, 548, 48, 38, 0, 180, sw=7))
    return s


def draw_23_strawberry_cake_slice():
    s = []
    # Dessert plate ellipse underneath
    s.append(oval(300, 622, 252, 58))
    # Whole strawberry sitting on top of the slice!
    s.append(smooth_poly([(278, 222), (328, 226), (342, 295), (302, 336), (264, 295)]))
    s.append(oval(245, 318, 38, 26))  # Whipped cream dollop
    # Triangular top crust of cake wedge (perspective)
    s.append(poly([(124, 358), (438, 276), (484, 388), (124, 388)]))
    # Rectangular front layered sponge side!
    s.append(poly([(124, 388), (484, 388), (484, 608), (124, 608)]))
    # 2 creamy filling stripes inside sponge layers
    s.append(rrect(124, 448, 360, 28, 4))
    s.append(rrect(124, 524, 360, 28, 4))
    # Sliced strawberry halves tucked in filling
    for sx in (198, 304, 412):
        s.append(oval(sx, 462, 20, 12))
    return s


def draw_24_sprinkle_donut():
    s = []
    # Outer plump donut ring
    s.append(oval(300, 405, 224, 224))
    # Wavy drizzled frosting glaze covering the donut face!
    pts = []
    for i in range(24):
        ang = 2 * math.pi * i / 24
        r = 186 if i % 2 == 0 else 156
        pts.append((300 + r * math.cos(ang), 405 + r * math.sin(ang)))
    s.append(smooth_poly(pts, steps=3))
    # Center donut hole
    s.append(oval(300, 405, 76, 76))
    # Fun sprinkles all around the glaze!
    sprinkles = [
        (300, 266, 15), (392, 298, 48), (442, 392, 82), (402, 498, -42),
        (302, 542, 8), (205, 502, 38), (162, 402, -78), (206, 296, -36),
        (356, 278, -22), (242, 278, 28), (368, 526, 26), (238, 526, -24),
    ]
    for sx, sy, deg in sprinkles:
        s.append(rot_oval(sx, sy, 18, 7, deg))
    return s


def draw_25_cheesecake_wedge():
    s = []
    # Plate
    s.append(oval(300, 628, 245, 52))
    # Tall graham cracker crust back wall & bottom crust
    s.append(poly([(116, 402), (432, 285), (476, 355), (476, 612), (116, 612)]))
    s.append(rrect(116, 568, 360, 44, 6))
    s.append(poly([(432, 285), (476, 355), (476, 612), (432, 568)]))
    # Creamy top edge divider
    s.append(line(116, 402, 432, 402, sw=7))
    # Dripping berry sauce waterfall down the front!
    s.append(smooth_poly([
        (116, 402), (432, 402), (432, 468), (382, 445),
        (338, 512), (292, 448), (242, 496), (186, 438), (116, 462),
    ]))
    # Twin cherries + mint leaf garnish on top
    s.append(oval(292, 318, 32, 32))
    s.append(oval(352, 336, 30, 30))
    s.append(rot_oval(238, 335, 36, 16, -24))
    return s


def draw_26_gingerbread_man():
    s = []
    # Rounded cookie body (head, outstretched arms, stubby legs all in one crisp silhouette!)
    s.append(rot_oval(142, 398, 86, 42, -16))
    s.append(rot_oval(458, 398, 86, 42, 16))
    s.append(rot_oval(232, 608, 48, 92, 12))
    s.append(rot_oval(368, 608, 48, 92, -12))
    s.append(oval(300, 465, 118, 128))
    s.append(oval(300, 255, 116, 108))
    # Cute bowtie icing!
    s.append(poly([(256, 348), (300, 372), (256, 396)]))
    s.append(poly([(344, 348), (300, 372), (344, 396)]))
    s.append(oval(300, 372, 18, 18))
    # 3 round gumdrop candy buttons down belly
    for by in (436, 492, 548):
        s.append(oval(300, by, 22, 22))
    # Wavy icing cuffs on wrists & ankles
    s.append(line(118, 376, 134, 445, sw=7))
    s.append(line(482, 376, 466, 445, sw=7))
    s.append(line(186, 636, 266, 646, sw=7))
    s.append(line(414, 636, 334, 646, sw=7))
    # Smiling icing face & eyebrows
    s.extend(eye(256, 242, 18, 2, -1))
    s.extend(eye(344, 242, 18, -2, -1))
    s.append(arc(300, 276, 48, 30, 15, 150, sw=7))
    return s


def draw_27_rainbow_layer_cake():
    s = []
    # Whole round cake with a dramatic slice cut out showing 5 rainbow layers inside!
    s.append(oval(300, 622, 238, 64))
    # Cylindrical cake body
    s.append(rrect(98, 278, 404, 326, 24))
    # Top oval frosting surface with missing V-wedge
    s.append(oval(300, 282, 202, 68))
    # Cutaway 5-layer rainbow interior panel on right front!
    s.append(poly([(300, 282), (482, 322), (482, 598), (300, 604)]))
    for ly in (348, 412, 476, 540):
        s.append(line(300, ly, 482, ly - 10, sw=7))
    # Whipped cream rosettes around top cake rim!
    for rx, ry in ((146, 266), (222, 232), (300, 222), (378, 232), (454, 266)):
        s.append(oval(rx, ry, 28, 22))
    return s


def draw_28_chocolate_chip_cookie():
    s = []
    # Slightly wavy artisanal baked cookie outline
    pts = []
    for i in range(20):
        ang = 2 * math.pi * i / 20
        r = 212 + (12 if i % 3 == 0 else (-8 if i % 3 == 1 else 4))
        pts.append((300 + r * math.cos(ang), 405 + r * math.sin(ang)))
    s.append(smooth_poly(pts, steps=3))
    # Chunky irregular chocolate chips scattered generously!
    chips = [
        (215, 298, 28, 22, 18), (336, 274, 32, 24, -14), (418, 355, 28, 26, 25),
        (178, 422, 30, 22, -20), (296, 398, 34, 28, 12), (398, 472, 32, 24, -18),
        (232, 515, 28, 24, 30), (336, 548, 26, 22, -10), (442, 418, 20, 18, 15),
        (256, 242, 20, 18, -22),
    ]
    for cx, cy, rx, ry, deg in chips:
        s.append(rot_oval(cx, cy, rx, ry, deg))
    return s


def draw_29_cinnamon_roll():
    s = []
    # Soft baking plate below
    s.append(oval(300, 595, 242, 56))
    # Plump round cinnamon roll pastry bun
    s.append(oval(300, 412, 202, 182))
    # Iconic thick spiral cinnamon swirl winding inward!
    pts = []
    for i in range(42):
        t = i / 41.0
        ang = t * 4.8 * math.pi
        rad = 12 + t * 158
        pts.append((300 + rad * math.cos(ang), 402 + rad * 0.86 * math.sin(ang)))
    for i in range(len(pts) - 1):
        s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=8))
    # Dripping vanilla icing glaze blobs on top rim!
    s.append(smooth_poly([(188, 268), (242, 232), (355, 232), (412, 272), (376, 316), (332, 288), (295, 325), (255, 288), (212, 315)]))
    return s


def draw_30_macaron_tower():
    s = []
    # Decorative plate
    s.append(oval(300, 672, 212, 44))
    # 3 stacked French macarons (slightly tilted playfully!)
    tiers = [(582, 156, 0), (448, 146, -5), (316, 136, 6)]
    for cy, rx, deg in tiers:
        # Bottom cookie shell
        s.append(rot_oval(300, cy + 28, rx, 36, deg))
        # Creamy ruffled meringue filling middle
        s.append(rot_oval(300, cy, rx - 8, 28, deg))
        # Top domed cookie shell
        s.append(rot_oval(300, cy - 28, rx, 38, deg))
    # Little heart topper perched on top macaron!
    s.append(smooth_poly([(300, 268), (246, 212), (252, 168), (284, 162), (300, 188), (316, 162), (348, 168), (354, 212)]))
    return s


# ===========================================================================
# 31–40: ICE CREAM & SWEETS
# ===========================================================================

def draw_31_triple_ice_cream_cone():
    s = []
    # Crisp triangular waffle cone with cross-hatch grid!
    s.append(poly([(196, 456), (404, 456), (300, 726)]))
    for f in (0.25, 0.5, 0.75):
        y = 456 + 270 * f
        half = 104 * (1 - f)
        s.append(line(300 - half, y, 300 + half, y, sw=5))
    s.append(line(248, 456, 336, 632, sw=5))
    s.append(line(352, 456, 264, 632, sw=5))
    # Bottom scoop + scalloped drip rim
    s.append(oval(300, 396, 118, 92))
    # Middle scoop
    s.append(oval(300, 294, 106, 86))
    # Top scoop
    s.append(oval(300, 200, 92, 78))
    # Cherry & rolled wafer biscuit stick!
    s.append(poly([(355, 198), (446, 115), (468, 138), (376, 222)]))
    s.append(oval(292, 116, 30, 30))
    s.append(line(292, 92, 318, 56, sw=6))
    return s


def draw_32_striped_popsicle():
    s = []
    # Wooden popsicle stick
    s.append(rrect(268, 526, 64, 182, 26))
    # Tall rounded-top ice pop body with a playful bite taken out of top-right!
    s.append(smooth_poly([
        (178, 545), (178, 225), (218, 128), (300, 108),
        (365, 124), (352, 178), (398, 205), (422, 262),
        (422, 545),
    ]))
    # 3 fun horizontal flavor stripes!
    s.append(line(178, 268, 422, 268, sw=8))
    s.append(line(178, 398, 422, 398, sw=8))
    # Two vertical popsicle grooves
    s.append(rrect(225, 298, 34, 206, 16))
    s.append(rrect(341, 298, 34, 206, 16))
    # Melting drop below
    s.append(smooth_poly([(215, 578), (232, 616), (215, 636), (198, 616)]))
    return s


def draw_33_banana_split_sundae():
    s = []
    # Long boat-shaped glass sundae dish!
    s.append(smooth_poly([(62, 472), (538, 472), (482, 598), (118, 598)]))
    s.append(rrect(225, 596, 150, 48, 16))
    # Sliced banana halves curving along left and right sides
    s.append(smooth_poly([(76, 472), (96, 342), (175, 272), (205, 308), (156, 385), (148, 472)]))
    s.append(smooth_poly([(524, 472), (504, 342), (425, 272), (395, 308), (444, 385), (452, 472)]))
    # 3 big ice cream scoops nestled side by side!
    s.append(oval(192, 412, 74, 72))
    s.append(oval(408, 412, 74, 72))
    s.append(oval(300, 382, 86, 82))
    # Whipped cream tuft & cherries on all 3 scoops!
    s.append(oval(300, 286, 44, 30))
    s.append(oval(300, 248, 24, 24))
    s.append(oval(192, 336, 22, 22))
    s.append(oval(408, 336, 22, 22))
    return s


def draw_34_swirl_lollipop():
    s = []
    # Tall lollipop stick + cute ribbon bow!
    s.append(rrect(284, 462, 32, 246, 12))
    s.append(smooth_poly([(284, 512), (208, 478), (208, 548)]))
    s.append(smooth_poly([(316, 512), (392, 478), (392, 548)]))
    s.append(oval(300, 512, 24, 24))
    # Giant round carnival lollipop disc
    s.append(oval(300, 286, 186, 186))
    # Thick candy spiral swirl!
    pts = []
    for i in range(48):
        t = i / 47.0
        ang = t * 5.2 * math.pi
        rad = 10 + t * 158
        pts.append((300 + rad * math.cos(ang), 286 + rad * math.sin(ang)))
    for i in range(len(pts) - 1):
        s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=9))
    return s


def draw_35_candy_cane_duo():
    s = []
    # Two crossed striped candy canes forming a festive heart/X!
    # Left cane hook
    cl_l = [(165, 288), (156, 192), (218, 138), (288, 178), (332, 345), (392, 658)]
    s.append(poly(ribbon_pts(cl_l, [34, 34, 34, 34, 34, 34])))
    # Right cane hook
    cl_r = [(435, 288), (444, 192), (382, 138), (312, 178), (268, 345), (208, 658)]
    s.append(poly(ribbon_pts(cl_r, [34, 34, 34, 34, 34, 34])))
    # Stripes on lower legs
    for sy in (415, 485, 555, 620):
        s.append(line(325 + (sy - 415) * 0.22, sy, 385 + (sy - 415) * 0.22, sy - 18, sw=7))
        s.append(line(275 - (sy - 415) * 0.22, sy, 215 - (sy - 415) * 0.22, sy - 18, sw=7))
    # Center ribbon bow where canes cross!
    s.append(smooth_poly([(284, 368), (195, 325), (195, 412)]))
    s.append(smooth_poly([(316, 368), (405, 325), (405, 412)]))
    s.append(oval(300, 368, 28, 28))
    return s


def draw_36_wrapped_hard_candy():
    s = []
    # Crinkled fan wrapper tails on top-left and bottom-right!
    s.append(poly([(196, 336), (72, 232), (108, 176), (156, 196), (176, 136), (256, 268)]))
    s.append(poly([(404, 474), (528, 578), (492, 634), (444, 614), (424, 674), (344, 542)]))
    # Wrapper pinch knots
    s.append(rot_oval(215, 315, 22, 42, 42))
    s.append(rot_oval(385, 495, 22, 42, 42))
    # Center round hard candy pillow
    s.append(rot_oval(300, 405, 132, 118, 42))
    # Diagonal candy flavor stripes across pillow!
    s.append(line(208, 435, 332, 312, sw=8))
    s.append(line(268, 498, 392, 375, sw=8))
    return s


def draw_37_gummy_bear():
    s = []
    # Cute round bear ears
    s.append(oval(212, 178, 48, 48))
    s.append(oval(388, 178, 48, 48))
    s.append(oval(212, 178, 22, 22))
    s.append(oval(388, 178, 22, 22))
    # Chubby translucent gummy bear arms & sitting feet!
    s.append(rot_oval(162, 412, 62, 44, -22))
    s.append(rot_oval(438, 412, 62, 44, 22))
    s.append(oval(215, 622, 66, 56))
    s.append(oval(385, 622, 66, 56))
    s.append(oval(215, 626, 34, 28))
    s.append(oval(385, 626, 34, 28))
    # Plump gummy tummy & round head
    s.append(oval(300, 485, 128, 138))
    s.append(oval(300, 502, 74, 82))
    s.append(oval(300, 268, 118, 108))
    # Cute gummy muzzle & shiny smile
    s.append(oval(300, 298, 46, 36))
    s.append(oval(300, 282, 18, 12, fill="#111111", sw=0))
    s.extend(eye(256, 252, 16, 2, -1))
    s.extend(eye(344, 252, 16, -2, -1))
    s.append(arc(300, 302, 24, 14, 15, 150, sw=6))
    return s


def draw_38_cotton_candy_cloud():
    s = []
    # Paper carnival cone stick below
    s.append(poly([(256, 498), (344, 498), (318, 725), (282, 725)]))
    s.append(line(266, 568, 334, 568, sw=6))
    s.append(line(274, 638, 326, 638, sw=6))
    # Giant fluffy multi-puff cotton candy cloud!
    puffs = [
        (195, 395, 96), (405, 395, 96),
        (182, 278, 92), (418, 278, 92),
        (300, 212, 112), (300, 365, 122),
    ]
    for px, py, pr in puffs:
        s.append(oval(px, py, pr, pr * 0.92))
    # Soft cotton swirl tufts inside
    s.append(arc(245, 295, 42, 28, 180, 180, sw=6))
    s.append(arc(358, 338, 46, 30, 0, 180, sw=6))
    s.append(arc(288, 412, 48, 28, 180, 180, sw=6))
    return s


def draw_39_diner_milkshake():
    s = []
    # Bent striped drinking straw!
    s.append(poly([(335, 245), (376, 108), (465, 86), (474, 118), (398, 136), (364, 252)]))
    # Classic ribbed fountain glass pedestal + tall flared glass
    s.append(oval(300, 682, 106, 26))
    s.append(rrect(274, 616, 52, 66, 12))
    s.append(poly([(168, 322), (432, 322), (382, 622), (218, 622)]))
    # Vertical glass flutes
    for gx_t, gx_b in ((225, 256), (300, 300), (375, 344)):
        s.append(line(gx_t, 348, gx_b, 608, sw=6))
    # Tall swirled whipped cream mountain on top!
    s.append(rrect(152, 278, 296, 62, 30))
    s.append(rrect(192, 224, 216, 62, 28))
    s.append(smooth_poly([(235, 228), (268, 168), (300, 148), (332, 168), (365, 228)]))
    # Cherry on top!
    s.append(oval(300, 152, 32, 32))
    return s


def draw_40_chocolate_bar():
    s = []
    # Main rectangular chocolate bar tablet
    s.append(rrect(136, 118, 328, 492, 16))
    # 3x3 molded chocolate squares above foil wrapper!
    for r in range(3):
        for c in range(3):
            sx = 156 + c * 98
            sy = 138 + r * 92
            s.append(rrect(sx, sy, 86, 80, 10))
            s.append(rrect(sx + 14, sy + 14, 58, 52, 6))
    # Torn crinkly foil peel + bright outer paper sleeve at bottom!
    s.append(poly([
        (124, 418), (195, 386), (268, 428), (345, 382), (418, 422), (476, 392),
        (476, 682), (124, 682),
    ]))
    s.append(line(124, 468, 476, 468, sw=8))
    # Star ribbon badge on paper wrapper
    s.append(oval(300, 576, 88, 56))
    s.append(poly(star_pts(300, 576, 34, 15, 5, -90)))
    return s


# ===========================================================================
# 41–50: BREAKFAST FAVORITES
# ===========================================================================

def draw_41_pancake_stack():
    s = []
    # Breakfast plate
    s.append(oval(300, 616, 248, 64))
    # 4 thick fluffy golden pancakes stacked tall!
    for py in (566, 496, 426, 356):
        s.append(oval(300, py, 192, 54))
    # Flowing maple syrup puddle + drips cascading down front!
    s.append(smooth_poly([
        (158, 348), (225, 315), (375, 315), (442, 348),
        (422, 412), (378, 378), (346, 462), (308, 388),
        (268, 442), (226, 382), (186, 428),
    ]))
    # Melting square pat of butter on the very top!
    s.append(poly([(255, 298), (345, 286), (362, 336), (272, 348)]))
    # Little blueberry garnish
    s.append(oval(192, 312, 20, 20))
    s.append(oval(408, 312, 20, 20))
    return s


def draw_42_belgian_waffle():
    s = []
    # Plate
    s.append(oval(300, 415, 246, 246))
    # Thick round Belgian waffle disc
    s.append(oval(300, 415, 206, 206))
    # Classic deep square waffle grid pockets!
    for gx in (198, 266, 334, 402):
        s.append(line(gx, 224, gx, 606, sw=8))
    for gy in (313, 381, 449, 517):
        s.append(line(108, gy, 492, gy, sw=8))
    # Re-stroke clean outer rim
    s.append(oval(300, 415, 206, 206, fill="none", sw=10))
    # Square butter pat & twin strawberries in center!
    s.append(rrect(256, 372, 88, 86, 12))
    s.append(oval(232, 332, 26, 24))
    s.append(oval(368, 332, 26, 24))
    return s


def draw_43_sunny_egg_pan():
    s = []
    # Long cast-iron skillet handle extending downward
    s.append(rrect(272, 545, 56, 186, 24))
    s.append(oval(300, 696, 14, 14))
    # Big round frying pan rim & interior
    s.append(oval(300, 345, 222, 222))
    s.append(oval(300, 345, 192, 192))
    # Wavy organic fried egg white!
    s.append(smooth_poly([
        (195, 242), (305, 212), (422, 255), (446, 365),
        (396, 468), (288, 488), (186, 446), (156, 342),
    ]))
    # Round sunny-side-up egg yolk with cute shine!
    s.append(oval(292, 348, 74, 74))
    s.append(arc(276, 332, 34, 34, 195, 85, sw=6))
    return s


def draw_44_smiling_jam_toast():
    s = []
    # Classic mushroom-top loaf bread slice crust!
    s.append(smooth_poly([
        (126, 315), (102, 228), (186, 148), (300, 134),
        (414, 148), (498, 228), (474, 315),
        (468, 636), (132, 636),
    ]))
    # Inner soft bread crumb border
    s.append(smooth_poly([
        (156, 312), (140, 242), (204, 182), (300, 170),
        (396, 182), (460, 242), (444, 312),
        (438, 604), (162, 604),
    ]))
    # Wavy spread of berry jam in middle!
    s.append(smooth_poly([
        (196, 318), (300, 286), (404, 318), (412, 468),
        (368, 545), (232, 545), (188, 468),
    ]))
    # Happy toast face!
    s.extend(eye(248, 396, 20, 2, -1))
    s.extend(eye(352, 396, 20, -2, -1))
    s.append(arc(300, 442, 42, 26, 15, 150, sw=7))
    return s


def draw_45_cereal_bowl_spoon():
    s = []
    # Long metal spoon sticking out of right side of bowl!
    s.append(poly([(386, 368), (508, 198), (534, 218), (418, 382)]))
    # Big mound of crunchy O-shaped cereal loops peeking over rim!
    for cx, cy in (
        (178, 365), (242, 336), (312, 326), (382, 342), (432, 372),
        (212, 382), (282, 372), (355, 378),
    ):
        s.append(oval(cx, cy, 32, 26))
        s.append(oval(cx, cy, 12, 10))
    # Deep rounded ceramic breakfast bowl!
    s.append(smooth_poly([(86, 395), (514, 395), (482, 568), (398, 646), (202, 646), (118, 568)]))
    s.append(rrect(218, 644, 164, 32, 12))
    # Decorative zigzag stripe across front of bowl
    s.append(line(106, 472, 494, 472, sw=7))
    s.append(line(132, 546, 468, 546, sw=7))
    return s


def draw_46_flaky_croissant():
    s = []
    # Crescent French croissant built from 5 overlapping segmented flaky pastry rolls!
    # Outer left & right horns
    s.append(smooth_poly([(158, 435), (86, 512), (96, 578), (186, 545), (212, 468)]))
    s.append(smooth_poly([(442, 435), (514, 512), (504, 578), (414, 545), (388, 468)]))
    # Mid left & right pastry folds
    s.append(smooth_poly([(228, 312), (146, 355), (142, 468), (222, 488), (255, 395)]))
    s.append(smooth_poly([(372, 312), (454, 355), (458, 468), (378, 488), (345, 395)]))
    # Big puffy center crown roll!
    s.append(smooth_poly([(300, 265), (386, 295), (388, 442), (300, 482), (212, 442), (214, 295)]))
    # Decorative steam curls rising above warm croissant
    for sx in (235, 300, 365):
        pts = catmull_open([(sx, 228), (sx - 16, 188), (sx + 16, 152), (sx, 118)])
        for i in range(len(pts) - 1):
            s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=6))
    return s


def draw_47_breakfast_plate():
    s = []
    # Big round breakfast dinner plate
    s.append(oval(300, 415, 248, 248))
    s.append(oval(300, 415, 206, 206))
    # Two wavy crispy breakfast strips on bottom half
    s.append(poly(ribbon_pts([(158, 468), (248, 438), (348, 478), (442, 448)], [18, 20, 20, 18])))
    s.append(poly(ribbon_pts([(168, 532), (258, 502), (358, 542), (438, 512)], [18, 20, 20, 18])))
    # Two sunny-side-up eggs on upper half!
    s.append(oval(226, 326, 72, 62))
    s.append(oval(226, 326, 30, 30))
    s.append(oval(374, 326, 72, 62))
    s.append(oval(374, 326, 30, 30))
    return s


def draw_48_sesame_bagel():
    s = []
    # Plump toasted bagel ring
    s.append(oval(300, 412, 218, 212))
    s.append(oval(300, 412, 74, 70))
    # Fluffy cream cheese smear ribbon along right half
    s.append(smooth_poly([(325, 224), (442, 268), (498, 412), (442, 558), (332, 596), (368, 495), (376, 412), (368, 328)]))
    # Scattered sesame & poppy seeds on left half!
    seeds = [
        (215, 268, 24), (168, 336, -18), (146, 418, 12), (176, 502, 32),
        (232, 556, -24), (276, 242, 8), (195, 422, -28), (252, 508, 18),
    ]
    for sx, sy, deg in seeds:
        s.append(rot_oval(sx, sy, 14, 7, deg))
    return s


def draw_49_blueberry_muffin():
    s = []
    # Paper muffin liner with sharp zig-zag rim
    s.append(poly([
        (162, 438), (208, 412), (254, 442), (300, 412), (346, 442), (392, 412), (438, 438),
        (402, 668), (198, 668),
    ]))
    for i in range(1, 5):
        xt = 162 + 276 * i / 5.0
        xb = 198 + 204 * i / 5.0
        s.append(line(xt, 438, xb, 668, sw=6))
    # Giant golden domed bakery muffin top overflowing the liner!
    s.append(smooth_poly([
        (124, 428), (118, 322), (186, 216), (300, 182),
        (414, 216), (482, 322), (476, 428),
        (392, 412), (346, 442), (300, 412), (254, 442), (208, 412),
    ]))
    # Plump baked blueberries studded across dome!
    for bx, by in ((218, 315), (312, 265), (392, 328), (275, 368), (355, 385), (182, 378)):
        s.append(oval(bx, by, 22, 20))
    return s


def draw_50_warm_porridge_bowl():
    s = []
    # Rising warm steam waves above bowl
    for sx in (225, 300, 375):
        pts = catmull_open([(sx, 275), (sx - 18, 225), (sx + 18, 175), (sx, 128)])
        for i in range(len(pts) - 1):
            s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=7))
    # Wooden spoon peeking from left
    s.append(poly([(176, 386), (112, 232), (144, 218), (212, 382)]))
    # Creamy oatmeal mound + banana slices & berries!
    s.append(smooth_poly([(128, 415), (195, 345), (300, 326), (405, 345), (472, 415)]))
    s.append(oval(245, 378, 30, 20))
    s.append(oval(338, 368, 30, 20))
    s.append(oval(296, 398, 18, 18))
    s.append(oval(386, 395, 18, 18))
    # Wide cozy ceramic soup/porridge bowl
    s.append(smooth_poly([(88, 412), (512, 412), (472, 592), (382, 658), (218, 658), (128, 592)]))
    s.append(rrect(212, 656, 176, 30, 12))
    # Heart emblem painted on front of bowl
    s.append(smooth_poly([(300, 588), (248, 536), (255, 494), (286, 488), (300, 512), (314, 488), (345, 494), (352, 536)]))
    return s


FOOD_BUNDLE_PART_1 = [
    ("Crisp Apple with Leaf", "Fresh Fruits", draw_01_apple_with_leaf),
    ("Sweet Banana Bunch", "Fresh Fruits", draw_02_banana_bunch),
    ("Ripe Garden Strawberry", "Fresh Fruits", draw_03_strawberry),
    ("Juicy Watermelon Slice", "Fresh Fruits", draw_04_watermelon_slice),
    ("Crowned Tropical Pineapple", "Fresh Fruits", draw_05_pineapple),
    ("Vineyard Grape Bunch", "Fresh Fruits", draw_06_grape_bunch),
    ("Fuzzy Summer Peach", "Fresh Fruits", draw_07_fuzzy_peach),
    ("Ripe Orchard Pear", "Fresh Fruits", draw_08_ripe_pear),
    ("Twin Glossy Cherries", "Fresh Fruits", draw_09_twin_cherries),
    ("Sliced Kiwi Fruit", "Fresh Fruits", draw_10_halved_kiwi),
    ("Crunchy Leafy Carrot", "Garden Vegetables", draw_11_leafy_carrot),
    ("Fresh Broccoli Floret", "Garden Vegetables", draw_12_broccoli_floret),
    ("Sweet Corn on the Cob", "Garden Vegetables", draw_13_corn_on_cob),
    ("Plump Garden Tomato", "Garden Vegetables", draw_14_round_tomato),
    ("Glossy Purple Eggplant", "Garden Vegetables", draw_15_plump_eggplant),
    ("Crisp Bell Pepper", "Garden Vegetables", draw_16_bell_pepper),
    ("Smiling Harvest Pumpkin", "Garden Vegetables", draw_17_harvest_pumpkin),
    ("Polka-Dot Mushroom", "Garden Vegetables", draw_18_button_mushroom),
    ("Striped Garden Onion", "Garden Vegetables", draw_19_striped_onion),
    ("Happy Peas in a Pod", "Garden Vegetables", draw_20_pea_pod),
    ("Swirl Frosting Cupcake", "Cupcakes & Cakes", draw_21_swirl_cupcake),
    ("Three-Tier Birthday Cake", "Cupcakes & Cakes", draw_22_three_tier_birthday_cake),
    ("Strawberry Shortcake Slice", "Cupcakes & Cakes", draw_23_strawberry_cake_slice),
    ("Glazed Sprinkle Donut", "Cupcakes & Cakes", draw_24_sprinkle_donut),
    ("Berry Cheesecake Wedge", "Cupcakes & Cakes", draw_25_cheesecake_wedge),
    ("Gingerbread Cookie Man", "Cupcakes & Cakes", draw_26_gingerbread_man),
    ("Rainbow Layer Cake", "Cupcakes & Cakes", draw_27_rainbow_layer_cake),
    ("Chocolate Chip Cookie", "Cupcakes & Cakes", draw_28_chocolate_chip_cookie),
    ("Glazed Cinnamon Roll", "Cupcakes & Cakes", draw_29_cinnamon_roll),
    ("French Macaron Tower", "Cupcakes & Cakes", draw_30_macaron_tower),
    ("Triple-Scoop Ice Cream Cone", "Ice Cream & Sweets", draw_31_triple_ice_cream_cone),
    ("Striped Ice Popsicle", "Ice Cream & Sweets", draw_32_striped_popsicle),
    ("Banana Split Sundae", "Ice Cream & Sweets", draw_33_banana_split_sundae),
    ("Carnival Swirl Lollipop", "Ice Cream & Sweets", draw_34_swirl_lollipop),
    ("Festive Candy Cane Duo", "Ice Cream & Sweets", draw_35_candy_cane_duo),
    ("Wrapped Hard Candy", "Ice Cream & Sweets", draw_36_wrapped_hard_candy),
    ("Cute Gummy Bear Treat", "Ice Cream & Sweets", draw_37_gummy_bear),
    ("Fluffy Cotton Candy Cloud", "Ice Cream & Sweets", draw_38_cotton_candy_cloud),
    ("Diner Cherry Milkshake", "Ice Cream & Sweets", draw_39_diner_milkshake),
    ("Unwrapped Chocolate Bar", "Ice Cream & Sweets", draw_40_chocolate_bar),
    ("Maple Syrup Pancake Stack", "Breakfast Favorites", draw_41_pancake_stack),
    ("Belgian Grid Waffle", "Breakfast Favorites", draw_42_belgian_waffle),
    ("Sunny-Side Egg in Pan", "Breakfast Favorites", draw_43_sunny_egg_pan),
    ("Smiling Jam Toast", "Breakfast Favorites", draw_44_smiling_jam_toast),
    ("Cereal Bowl & Spoon", "Breakfast Favorites", draw_45_cereal_bowl_spoon),
    ("Warm Flaky Croissant", "Breakfast Favorites", draw_46_flaky_croissant),
    ("Eggs & Strips Breakfast Plate", "Breakfast Favorites", draw_47_breakfast_plate),
    ("Sesame Cream-Cheese Bagel", "Breakfast Favorites", draw_48_sesame_bagel),
    ("Blueberry Bakery Muffin", "Breakfast Favorites", draw_49_blueberry_muffin),
    ("Warm Fruit Porridge Bowl", "Breakfast Favorites", draw_50_warm_porridge_bowl),
]
