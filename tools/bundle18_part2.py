#!/usr/bin/env python3
"""
Bundle 18: Mythical Creatures & Legends — Part 2 (Drawings 21–40 of 100).

20 genuinely bespoke, hand-authored Hard-level black-and-white vector illustrations:
  - 21..30: Griffins & Winged Guardians (10 distinct heraldic & ancient guardians)
  - 31..40: Pegasus, Unicorns & Mythic Steeds (10 distinct equine, deer & labyrinth legends)

Zero recycled templates, zero duplicates across Parts 1 & 2.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
    oval,
    rrect,
    poly,
    line,
    arc,
    rot_oval,
    smooth_poly,
    ribbon,
    open_curve,
    star_pts,
    reg_poly,
    page_frame,
    mythic_eye,
    crescent_moon_poly,
    bat_wing,
    feathered_wing_fan,
    cloud_scroll,
    flame_plume,
    faceted_gem,
    scale_arcs_in_oval,
    lotus_blossom,
)


# ===========================================================================
# GRIFFINS & WINGED GUARDIANS (21–30)
# ===========================================================================

def draw_21_heraldic_crest_griffin():
    """Rampant medieval griffin rearing inside an ornate pointed heraldic shield & scroll banner."""
    s = []
    page_frame(s, "corners")
    # Royal crown floating atop the heraldic shield
    s.append(poly([
        (224, 134), (212, 82), (254, 108), (300, 72),
        (346, 108), (388, 82), (376, 134)
    ], sw=3.6))
    for cx in (212, 300, 388):
        s.append(oval(cx, 74 if cx == 300 else 82, 8, 8, sw=2.6))
    # Pointed medieval heraldic shield frame behind griffin
    s.append(poly([
        (96, 146), (504, 146), (504, 466), (300, 668), (96, 466)
    ], sw=4.2))
    s.append(poly([
        (118, 168), (482, 168), (482, 452), (300, 636), (118, 452)
    ], sw=2.6))
    # Quartered background lines on shield
    s.append(line(300, 168, 300, 636, sw=2.0))
    s.append(line(118, 376, 482, 376, sw=2.0))
    # Heraldic ribbon motto scroll across bottom
    s.append(smooth_poly([
        (82, 694), (164, 656), (300, 686), (436, 656),
        (518, 694), (484, 732), (300, 722), (116, 732)
    ], sw=3.4))
    # Sweeping upright feathered griffin wing behind shoulder
    feathered_wing_fan(s, 236, 336, side=-1, span=154, lift=-110, primary=6, secondary=4, sw=3.0)
    # Tufted S-curved lion tail curling lower-left
    s.append(ribbon([(226, 496), (156, 488), (138, 424), (174, 384)], [11, 9, 7, 5], sw=3.2))
    s.append(smooth_poly([(174, 384), (156, 344), (194, 346), (202, 382)], sw=2.8))
    # Rampant rearing lion hindquarters & upright chest facing right
    s.append(smooth_poly([
        (216, 476), (242, 374), (314, 346), (344, 396),
        (324, 514), (254, 544)
    ], sw=4.0))
    scale_arcs_in_oval(s, 286, 424, 38, 56, rows=4, sw=2.4)
    # Rearing hind lion legs standing in lower shield point
    s.append(poly([(236, 514), (274, 514), (254, 594), (214, 594)], sw=3.5))
    s.append(poly([(284, 514), (324, 514), (336, 598), (294, 598)], sw=3.5))
    # Raised eagle fore-talons striking right!
    for fy in (376, 424):
        s.append(ribbon([(324, fy), (394, fy - 24), (434, fy - 12)], [14, 10, 7], sw=3.4))
        for k in (-1, 0, 1):
            s.append(line(434, fy - 12, 456, fy - 12 + k * 14, sw=2.8))
    # Proud Eagle Head with pointed ear-tufts & hooked beak facing right
    s.append(oval(304, 276, 48, 44, sw=4.0))
    s.append(poly([(344, 260), (412, 284), (368, 304), (340, 294)], sw=3.8))
    s.append(poly([(274, 242), (244, 192), (294, 232)], sw=3.2))
    s.append(poly([(314, 236), (328, 192), (336, 242)], sw=3.2))
    mythic_eye(s, 322, 270, rx=10, ry=6, dir_x=1, sw=2.8)
    # Feathered neck ruff collar
    for rx in (264, 286, 308, 330):
        s.append(poly([(rx - 12, 314), (rx + 12, 314), (rx, 354)], sw=2.6))
    return s


def draw_22_cliffside_hippogriff():
    """Proud Hippogriff (eagle front + horse rear) standing on a jagged alpine crag facing left."""
    s = []
    page_frame(s, "clean")
    # High mountain clouds & alpine peaks in background
    cloud_scroll(s, 134, 134, scale=0.85, sw=2.8)
    cloud_scroll(s, 466, 152, scale=0.92, sw=2.8)
    s.append(poly([(38, 594), (144, 412), (248, 594)], sw=2.8))
    s.append(poly([(364, 594), (474, 384), (562, 594)], sw=2.8))
    # Tall faceted rocky cliff pedestal across bottom-center
    s.append(poly([
        (114, 744), (154, 574), (246, 544), (394, 554), (474, 608), (506, 744)
    ], sw=4.2))
    s.append(line(246, 544, 214, 744, sw=2.6))
    s.append(line(394, 554, 416, 744, sw=2.6))
    s.append(line(154, 574, 394, 624, sw=2.2))
    # Half-raised sweeping feathered eagle wings angled back toward upper-right
    feathered_wing_fan(s, 314, 356, side=1, span=218, lift=-125, primary=7, secondary=5, sw=3.0)
    # Flowing long horse tail streaming right in mountain wind
    s.append(ribbon([(416, 424), (484, 446), (528, 514), (496, 576)], [18, 22, 16, 6], sw=3.2))
    # Sleek horse hindquarters + feathered eagle chest body facing LEFT
    s.append(smooth_poly([
        (214, 386), (294, 366), (404, 376), (434, 434),
        (404, 488), (244, 488), (196, 444)
    ], sw=4.0))
    # Horse hind legs with hooves on right side of cliff
    for lx in (356, 398):
        s.append(poly([(lx - 16, 468), (lx + 16, 468), (lx + 10, 566), (lx - 12, 566)], sw=3.5))
        s.append(rrect(lx - 14, 564, 26, 18, 4, sw=3.2))
    # Eagle feathered thighs & scaly bird talons on front left!
    for lx in (224, 268):
        s.append(rot_oval(lx, 496, 22, 28, 12, sw=3.4))
        s.append(line(lx, 520, lx - 10, 566, sw=4.6))
        for k in (-1, 0, 1):
            s.append(line(lx - 10, 566, lx - 10 + k * 14, 586, sw=2.8))
    # Proud arched feathered neck & eagle head facing LEFT
    s.append(ribbon([(234, 396), (206, 314), (194, 246)], [26, 20, 17], sw=3.8))
    s.append(oval(184, 232, 38, 32, sw=4.0))
    s.append(poly([(148, 224), (94, 244), (144, 258)], sw=3.8))  # Sharp eagle beak
    s.append(poly([(196, 206), (236, 174), (218, 224)], sw=3.0))  # Ear crest
    mythic_eye(s, 174, 228, rx=10, ry=6, dir_x=-1, sw=2.8)
    # Layered scalloped chest feathers
    scale_arcs_in_oval(s, 236, 424, 38, 46, rows=4, sw=2.4)
    return s


def draw_23_great_riddle_sphinx():
    """Monumental Egyptian Winged Sphinx reclining on a sandstone dais with Nemes headdress."""
    s = []
    page_frame(s, "arch")
    # Blazing desert sun & distant pyramids behind Sphinx
    s.append(oval(446, 174, 48, 48, sw=3.5))
    for deg in range(0, 360, 45):
        rad = math.radians(deg)
        s.append(line(446 + math.cos(rad) * 56, 174 + math.sin(rad) * 56,
                      446 + math.cos(rad) * 82, 174 + math.sin(rad) * 82, sw=2.4))
    s.append(poly([(44, 524), (146, 386), (254, 524)], sw=3.0))
    s.append(poly([(386, 524), (484, 404), (556, 524)], sw=3.0))
    # Carved Sandstone Temple Pedestal across bottom
    s.append(rrect(54, 608, 492, 128, 6, sw=4.2))
    s.append(rrect(44, 586, 512, 26, 4, sw=3.8))
    for hx in range(114, 520, 74):
        s.append(rrect(hx - 22, 626, 44, 88, 6, sw=2.5))
        s.append(oval(hx, 654, 10, 12, sw=2.2))
        s.append(line(hx, 666, hx, 702, sw=2.4))
        s.append(line(hx - 12, 678, hx + 12, 678, sw=2.4))
    # Sweeping upright temple wings rising from Sphinx back toward upper-right
    feathered_wing_fan(s, 336, 424, side=1, span=196, lift=-115, primary=7, secondary=5, sw=3.0)
    # Reclining powerful lion body resting along dais
    s.append(smooth_poly([
        (224, 446), (344, 424), (464, 456), (484, 544),
        (444, 586), (214, 586), (206, 504)
    ], sw=4.2))
    # Curled tail wrapping neatly over hind flank
    s.append(ribbon([(474, 514), (518, 504), (516, 446), (468, 434)], [10, 8, 7, 5], sw=3.0))
    # Outstretched regal lion forepaws extending far left along sandstone ledge!
    s.append(rrect(76, 536, 174, 50, 22, sw=4.0))
    s.append(rrect(94, 518, 148, 36, 16, sw=3.4))
    for px in (96, 118, 140):
        s.append(line(px, 556, px, 586, sw=2.6))
    # Ornate Egyptian beaded broad collar (Usekh) over chest
    for r_col in (54, 72, 90):
        s.append(arc(224, 404, r_col, r_col * 0.65, 10, 160, sw=2.6))
    # Iconic Pharaoh Head wearing Striped Nemes Headdress + Uraeus Cobra Crown!
    s.append(poly([
        (144, 396), (168, 256), (224, 224), (282, 256),
        (306, 396), (264, 404), (254, 344), (194, 344), (184, 404)
    ], sw=4.0))
    # Horizontal Nemes stripes across lappets
    for ny in (276, 300, 324, 348, 372):
        s.append(line(156, ny, 192, ny, sw=2.4))
        s.append(line(256, ny, 294, ny, sw=2.4))
    # Calm sculpted Pharaoh face + royal braided chin beard
    s.append(oval(224, 304, 38, 46, sw=3.8))
    s.append(rrect(214, 348, 20, 38, 6, sw=3.0))
    for side in (-1, 1):
        mythic_eye(s, 224 + side * 16, 296, rx=9, ry=5, dir_x=side, sw=2.4)
    s.append(arc(224, 326, 14, 7, 10, 160, sw=2.4))
    # Cobra Uraeus crest at forehead
    s.append(ribbon([(224, 254), (224, 212), (242, 196)], [9, 6, 4], sw=3.0))
    s.append(oval(224, 228, 12, 16, sw=2.6))
    return s


def draw_24_winged_lamassu_bull():
    """Assyrian Winged Lamassu Bull-Man palace guardian with horned crown, rectangular wings & beard."""
    s = []
    page_frame(s, "double")
    # Mesopotamian stepped crenellation frieze across top & rosette tiles along base
    for bx in range(56, 520, 62):
        s.append(poly([(bx, 98), (bx, 68), (bx + 18, 68), (bx + 18, 52), (bx + 36, 52), (bx + 36, 68), (bx + 54, 68), (bx + 54, 98)], sw=2.6))
    s.append(rrect(44, 636, 512, 102, 4, sw=4.0))
    for rx in range(96, 520, 82):
        s.append(oval(rx, 686, 26, 26, sw=2.8))
        s.append(poly(star_pts(rx, 686, 22, 10, 8, 0), sw=2.2))
    # Sweeping Assyrian Architectural Layered Wings curving gracefully across upper-left
    s.append(smooth_poly([
        (294, 366), (224, 214), (76, 166), (68, 276), (138, 366), (254, 412)
    ], sw=4.0))
    for k in range(6):
        s.append(line(266 - k * 24, 366 - k * 24, 96 + k * 6, 198 + k * 28, sw=2.6))
    # Curly ribbed shoulder wool & powerful standing bull body facing RIGHT
    s.append(rrect(134, 376, 286, 142, 46, sw=4.2))
    for row in range(3):
        for cx in range(166, 386, 36):
            s.append(oval(cx, 408 + row * 28, 14, 11, sw=2.2))
    # Four sturdy muscular bull legs with cloven hooves planted solidly on frieze!
    for lx in (162, 212, 344, 394):
        s.append(rrect(lx - 18, 504, 36, 112, 10, sw=3.8))
        s.append(poly([(lx - 20, 636), (lx - 16, 614), (lx + 16, 614), (lx + 22, 636)], sw=3.4))
    # Braided tassel bull tail hanging left
    s.append(ribbon([(134, 424), (94, 486), (92, 574)], [9, 8, 6], sw=3.2))
    s.append(oval(92, 594, 14, 24, sw=3.0))
    # Majestic Bearded Royal Head + Tall Horned Assyrian Cylindrical Crown facing right!
    s.append(rrect(368, 174, 102, 92, 14, sw=4.0))  # Cylindrical horned tiara
    for cy in (202, 228, 252):
        s.append(arc(418, cy, 48, 14, 0, 180, sw=2.6))
    # Tall twin bull horns curving along crown sides
    s.append(ribbon([(376, 246), (344, 214), (358, 164)], [8, 6, 3], sw=3.0))
    s.append(ribbon([(462, 246), (496, 214), (482, 164)], [8, 6, 3], sw=3.0))
    # Noble sculpted face & iconic tiered square Assyrian spiral beard!
    s.append(oval(424, 304, 46, 44, sw=4.0))
    mythic_eye(s, 442, 296, rx=10, ry=6, dir_x=1, sw=2.6)
    s.append(rrect(384, 336, 86, 118, 12, sw=3.8))  # Square royal beard
    for by in (360, 384, 408, 432):
        s.append(line(384, by, 470, by, sw=2.4))
        for bx in (402, 426, 450):
            s.append(oval(bx, by - 12, 8, 8, sw=2.0))
    return s


def draw_25_spiked_manticore():
    """Fierce crouching Manticore with arched segmented scorpion tail & ribbed bat wings."""
    s = []
    page_frame(s, "clean")
    # Desert rocky archways & canyon horizon behind
    s.append(arc(300, 644, 256, 440, 180, 180, sw=3.2))
    s.append(line(38, 616, 562, 616, sw=3.8))
    # Ribbed leathery wings flared up behind shoulders
    bat_wing(s, 296, 396, side=-1, span=154, lift=-116, fingers=4, sw=3.4)
    bat_wing(s, 344, 396, side=1, span=148, lift=-116, fingers=4, sw=3.4)
    # Huge Arched Segmented Scorpion Tail curving dramatically OVER Manticore's back!
    tail_nodes = [(436, 474), (496, 404), (486, 294), (416, 212), (314, 178), (226, 206)]
    for i in range(len(tail_nodes) - 1):
        p1, p2 = tail_nodes[i], tail_nodes[i + 1]
        mx, my = (p1[0] + p2[0]) * 0.5, (p1[1] + p2[1]) * 0.5
        ang = math.degrees(math.atan2(p2[1] - p1[1], p2[0] - p1[0]))
        s.append(rot_oval(mx, my, 36, 18, ang, sw=3.6))
    # Venomous curved stinger bulb & spine barbs at tail tip!
    s.append(smooth_poly([
        (234, 206), (186, 186), (144, 234), (194, 224), (218, 228)
    ], sw=3.6))
    for bx, by in ((496, 354), (454, 246), (366, 182)):
        s.append(poly([(bx - 8, by), (bx + 8, by), (bx, by - 26)], sw=2.6))
    # Muscular crouched lion body facing LEFT ready to pounce
    s.append(smooth_poly([
        (194, 466), (274, 412), (416, 424), (456, 488),
        (414, 548), (224, 544), (174, 504)
    ], sw=4.2))
    # Powerful crouching lion legs & splayed claws
    for lx in (194, 256, 376, 434):
        s.append(rrect(lx - 20, 524, 40, 92, 12, sw=3.6))
        s.append(oval(lx - 8, 616, 26, 14, sw=3.2))
    # Wild Spiked Flame-Shaped Lion Mane & Fierce Horned Face facing LEFT
    s.append(poly(star_pts(198, 412, 92, 62, 12, 0), sw=3.8))
    s.append(oval(184, 416, 52, 48, sw=4.0))
    for side in (-1, 1):
        s.append(poly([(184 + side * 26, 376), (184 + side * 46, 316), (184 + side * 12, 372)], sw=3.2))
        mythic_eye(s, 184 + side * 18, 404, rx=10, ry=6, dir_x=side, sw=2.6)
    # Roaring triple-row fanged jaw
    s.append(oval(184, 444, 28, 18, sw=3.2))
    for tx in (164, 178, 192, 204):
        s.append(poly([(tx - 4, 430), (tx + 4, 430), (tx, 444)], sw=2.2))
    return s


def draw_26_three_beast_chimera():
    """Greek Chimera with roaring Lion front, Horned Goat rising from back, and Cobra-Serpent tail!"""
    s = []
    page_frame(s, "arch")
    # Classical Greek ruined temple columns framing scene
    for cx in (84, 516):
        s.append(rrect(cx - 20, 294, 40, 326, 4, sw=3.4))
        s.append(rrect(cx - 28, 274, 56, 22, 4, sw=3.4))
        s.append(line(cx - 8, 296, cx - 8, 618, sw=2.0))
        s.append(line(cx + 8, 296, cx + 8, 618, sw=2.0))
    s.append(rrect(44, 618, 512, 122, 6, sw=4.0))
    # HEAD 3: Giant Fanged Hooded Cobra-Serpent Tail rearing up on right!
    s.append(ribbon([(414, 474), (484, 434), (476, 336), (434, 274)], [18, 15, 13, 12], sw=3.8))
    s.append(oval(434, 266, 38, 48, sw=3.8))  # Cobra hood
    s.append(oval(434, 256, 22, 20, sw=3.4))
    mythic_eye(s, 424, 254, rx=7, ry=4.5, dir_x=-1, sw=2.4)
    s.append(line(408, 266, 382, 276, sw=2.4))  # Forked serpent tongue
    # HEAD 2: Horned Mountain Goat Head emerging proudly from Chimera's mid-back!
    s.append(ribbon([(294, 412), (288, 324), (316, 246)], [24, 18, 15], sw=3.8))
    s.append(smooth_poly([
        (294, 226), (344, 212), (386, 242), (376, 268), (316, 266)
    ], sw=3.8))
    # Sweeping ribbed goat horns curving backward
    s.append(ribbon([(316, 218), (274, 152), (224, 146)], [9, 6, 2.5], sw=3.2))
    s.append(ribbon([(336, 214), (308, 146), (266, 132)], [8, 5.5, 2.5], sw=3.2))
    mythic_eye(s, 338, 236, rx=8, ry=5.5, dir_x=1, sw=2.4)
    s.append(poly([(336, 264), (356, 264), (344, 298)], sw=2.6))  # Goatee beard
    # Powerful standing lion torso
    s.append(smooth_poly([
        (174, 434), (274, 396), (404, 412), (434, 476),
        (394, 526), (206, 526), (168, 486)
    ], sw=4.2))
    # 4 Strong legs planted on marble floor (lion front paws + cloven goat hind hooves!)
    for lx in (194, 242):
        s.append(rrect(lx - 18, 504, 36, 114, 10, sw=3.6))
        s.append(oval(lx - 6, 616, 24, 12, sw=3.2))
    for lx in (356, 404):
        s.append(rrect(lx - 16, 504, 32, 114, 8, sw=3.6))
        s.append(poly([(lx - 18, 618), (lx + 18, 618), (lx + 14, 598), (lx - 14, 598)], sw=3.2))
    # HEAD 1: Roaring Shaggy Lion Head facing LEFT breathing fire!
    s.append(poly(star_pts(178, 412, 82, 58, 14, 0), sw=3.6))
    s.append(oval(156, 416, 46, 42, sw=4.0))
    mythic_eye(s, 142, 404, rx=10, ry=6, dir_x=-1, sw=2.6)
    s.append(poly([(124, 428), (164, 428), (144, 456)], sw=3.2))
    flame_plume(s, 118, 444, 46, 424, width=18, sw=2.8)
    return s


def draw_27_cathedral_gargoyle():
    """Gothic horned stone gargoyle perched high on a cathedral spire before a moonlit rose window."""
    s = []
    page_frame(s, "corners")
    # Giant Gothic Cathedral Stained-Glass Rose Window behind gargoyle!
    s.append(oval(300, 294, 198, 198, sw=3.8))
    s.append(oval(300, 294, 168, 168, sw=2.8))
    for k in range(12):
        rad = math.radians(k * 30)
        s.append(line(300 + math.cos(rad) * 86, 294 + math.sin(rad) * 86,
                      300 + math.cos(rad) * 168, 294 + math.sin(rad) * 168, sw=2.4))
        px = 300 + math.cos(rad + 0.26) * 182
        py = 294 + math.sin(rad + 0.26) * 182
        s.append(oval(px, py, 10, 10, sw=2.2))
    # Carved Stone Gothic Spire Ledge & Pointed Arch Balcony at bottom
    s.append(poly([(76, 566), (524, 566), (484, 614), (116, 614)], sw=4.0))
    s.append(rrect(116, 614, 368, 126, 6, sw=4.0))
    for ax in (186, 300, 414):
        s.append(poly([(ax - 44, 738), (ax - 44, 656), (ax, 624), (ax + 44, 656), (ax + 44, 738)], sw=3.0))
    # High Hunched Angular Stone Gargoyle Wings towering behind shoulders!
    bat_wing(s, 236, 366, side=-1, span=194, lift=-168, fingers=4, sw=4.0)
    bat_wing(s, 364, 366, side=1, span=194, lift=-168, fingers=4, sw=4.0)
    # Compact Muscular Squatting Gargoyle Torso & Bent Knees perched on stone cornice
    s.append(smooth_poly([
        (224, 412), (256, 344), (344, 344), (376, 412),
        (356, 524), (244, 524)
    ], sw=4.2))
    # Ribbed chest stone musculature
    for ry in (394, 424, 454):
        s.append(arc(300, ry, 44, 14, 0, 180, sw=2.6))
    # Crouched bent knees & stone claws gripping the cathedral ledge!
    for side in (-1, 1):
        s.append(rot_oval(300 + side * 86, 486, 36, 58, side * -28, sw=3.8))
        s.append(rrect(300 + (48 if side > 0 else -112), 536, 64, 36, 12, sw=3.6))
        for k in (-1, 0, 1):
            cx = 300 + side * 80 + k * 18
            s.append(poly([(cx - 6, 568), (cx + 6, 568), (cx, 594)], sw=2.8))
    # Fierce Horned Gothic Gargoyle Head with pointed bat ears & fangs
    s.append(smooth_poly([
        (246, 266), (300, 232), (354, 266), (344, 346), (300, 366), (256, 346)
    ], sw=4.2))
    for side in (-1, 1):
        # Sweeping devilish stone horns
        s.append(ribbon([
            (300 + side * 34, 246), (300 + side * 74, 186), (300 + side * 52, 146)
        ], [10, 7, 3], sw=3.4))
        # Wide pointed gargoyle ears
        s.append(poly([
            (300 + side * 52, 286), (300 + side * 108, 256), (300 + side * 58, 318)
        ], sw=3.2))
        mythic_eye(s, 300 + side * 22, 294, rx=13, ry=7, dir_x=side, sw=2.8)
    # Grinning gargoyle fangs
    s.append(rrect(268, 326, 64, 22, 8, sw=3.0))
    for tx in (278, 322):
        s.append(poly([(tx - 5, 326), (tx + 5, 326), (tx, 346)], sw=2.4))
    return s


def draw_28_antlered_peryton():
    """Graceful winged stag-bird Peryton leaping diagonally across a sunlit enchanted forest."""
    s = []
    page_frame(s, "scroll")
    # Forest tree trunks & sunbeam rays in background
    for tx in (86, 156, 448, 514):
        s.append(rrect(tx - 16, 42, 32, 696, 6, sw=2.6))
    s.append(smooth_poly([(38, 738), (38, 636), (214, 596), (412, 624), (562, 586), (562, 738)], sw=3.8))
    # Huge sweeping feathered eagle wings spreading behind leaping stag body
    feathered_wing_fan(s, 276, 344, side=-1, span=194, lift=-125, primary=7, secondary=4, sw=3.0)
    feathered_wing_fan(s, 344, 336, side=1, span=198, lift=-115, primary=7, secondary=4, sw=3.0)
    # Fanned feathered avian tail streaming lower-right
    for k in range(5):
        ang = 18 + k * 14
        rad = math.radians(ang)
        s.append(rot_oval(394 + math.cos(rad) * 56, 476 + math.sin(rad) * 56, 52, 14, ang, sw=3.0))
    # Graceful leaping deer torso angled diagonally upward toward upper-left
    s.append(rot_oval(304, 424, 98, 48, 22, sw=4.0))
    # Nimble tucked leaping deer legs & cloven hooves
    s.append(ribbon([(242, 444), (176, 496), (214, 554)], [14, 11, 8], sw=3.4))
    s.append(ribbon([(274, 456), (234, 524), (194, 584)], [14, 10, 8], sw=3.4))
    s.append(ribbon([(366, 464), (424, 536), (466, 594)], [15, 11, 8], sw=3.4))
    # Proud arched stag neck & noble deer head facing LEFT
    s.append(ribbon([(236, 396), (204, 314), (196, 256)], [22, 18, 15], sw=3.8))
    s.append(smooth_poly([
        (224, 246), (174, 232), (108, 266), (116, 294), (176, 296), (224, 276)
    ], sw=4.0))
    mythic_eye(s, 174, 258, rx=10, ry=6.5, dir_x=-1, sw=2.6)
    s.append(rot_oval(224, 244, 24, 10, -28, sw=3.0))  # Alert deer ear
    # Grand Symmetrical Branching Stag Antlers crowning Peryton head!
    for base_x, dir_x in ((194, -1), (216, 1)):
        s.append(ribbon([
            (base_x, 236), (base_x + dir_x * 38, 168), (base_x + dir_x * 84, 96)
        ], [7, 5, 2.5], sw=3.2))
        s.append(line(base_x + dir_x * 26, 192, base_x + dir_x * 74, 176, sw=2.8))
        s.append(line(base_x + dir_x * 54, 144, base_x + dir_x * 102, 134, sw=2.8))
        s.append(line(base_x + dir_x * 62, 126, base_x + dir_x * 34, 86, sw=2.6))
    # Woodland ferns at bottom
    for fx in (124, 300, 476):
        lotus_blossom(s, fx, 696, scale=0.68, sw=2.6)
    return s


def draw_29_temple_ammit():
    """Egyptian Devourer Ammit (crocodile head, lion mane & paws, hippo hindquarters) by Scales of Ma'at."""
    s = []
    page_frame(s, "double")
    # Scales of Justice (Feather of Ma'at vs Heart) suspended in upper temple arch!
    s.append(line(300, 74, 300, 246, sw=3.6))
    s.append(line(144, 134, 456, 134, sw=3.6))
    for px, is_feather in ((144, True), (456, False)):
        s.append(line(px, 134, px - 34, 214, sw=2.4))
        s.append(line(px, 134, px + 34, 214, sw=2.4))
        s.append(arc(px, 214, 42, 22, 0, 180, sw=3.2))
        s.append(line(px - 42, 214, px + 42, 214, sw=3.0))
        if is_feather:
            s.append(rot_oval(px, 186, 26, 10, -72, sw=2.6))  # Feather of truth
        else:
            s.append(oval(px, 192, 16, 20, sw=2.6))  # Canopic heart jar
    # Carved sandstone temple floor across bottom
    s.append(rrect(44, 608, 512, 128, 6, sw=4.0))
    for bx in range(96, 520, 82):
        s.append(line(bx, 608, bx, 736, sw=2.4))
    # Heavy rounded Hippopotamus Hindquarters on right + short tufted hippo tail
    s.append(oval(394, 466, 98, 86, sw=4.2))
    s.append(ribbon([(486, 466), (528, 496), (514, 544)], [9, 7, 4], sw=3.0))
    # Thick stocky hippo rear legs on right
    for lx in (356, 434):
        s.append(rrect(lx - 24, 524, 48, 88, 14, sw=3.8))
        for tx in (-12, 0, 12):
            s.append(oval(lx + tx, 610, 7, 7, sw=2.4))
    # Muscular Lion Mid-Torso + Shaggy Starburst Lion Mane Collar!
    s.append(oval(276, 456, 86, 68, sw=4.0))
    s.append(poly(star_pts(224, 424, 88, 62, 14, 0), sw=3.6))
    # Clawed Lion Forelegs striding forward on left
    for lx in (194, 254):
        s.append(rrect(lx - 18, 496, 36, 114, 10, sw=3.8))
        s.append(oval(lx - 8, 610, 26, 12, sw=3.2))
    # Long Toothy Armored Crocodile Snout & Jaws facing LEFT!
    s.append(smooth_poly([
        (224, 376), (168, 364), (64, 386), (62, 412),
        (166, 422), (82, 438), (94, 462), (218, 452)
    ], sw=4.2))
    # Interlocking jagged crocodile teeth!
    for tx in range(84, 168, 16):
        s.append(poly([(tx, 414), (tx + 9, 414), (tx + 4, 432)], sw=2.2))
    # Raised crocodile brow ridge & dorsal armor osteoderms along back
    s.append(oval(186, 374, 20, 16, sw=3.4))
    mythic_eye(s, 184, 374, rx=9, ry=5.5, dir_x=-1, sw=2.6)
    for sx in (314, 354, 394, 434):
        s.append(poly([(sx - 12, 386), (sx, 364), (sx + 12, 386)], sw=2.8))
    return s


def draw_30_solar_keythong():
    """Radiant wingless heraldic Keythong guardian bursting with golden sunburst rays & shield."""
    s = []
    page_frame(s, "medallion")
    # Radiating solar spike rays sprouting from shoulders & back (signature wingless Keythong!)
    for deg in range(-165, 15, 15):
        rad = math.radians(deg)
        r_in = 114
        r_out = 216 if (deg // 15) % 2 == 0 else 174
        s.append(poly([
            (300 + math.cos(rad - 0.06) * r_in, 356 + math.sin(rad - 0.06) * r_in),
            (300 + math.cos(rad) * r_out, 356 + math.sin(rad) * r_out),
            (300 + math.cos(rad + 0.06) * r_in, 356 + math.sin(rad + 0.06) * r_in),
        ], sw=2.8))
    # Upright armored guardian torso & legs standing boldly front-facing
    s.append(smooth_poly([
        (224, 356), (376, 356), (394, 514), (300, 566), (206, 514)
    ], sw=4.2))
    # Powerful lion legs braced wide on stone plinth
    for side in (-1, 1):
        s.append(poly([
            (300 + side * 26, 526), (300 + side * 78, 526),
            (300 + side * 116, 656), (300 + side * 58, 656)
        ], sw=3.8))
        s.append(oval(300 + side * 88, 664, 34, 16, sw=3.4))
    s.append(rrect(94, 676, 412, 56, 10, sw=4.0))
    # Broadsword held aloft in left talon + Heater Shield held on right!
    s.append(poly([(134, 214), (154, 164), (174, 214), (168, 434), (140, 434)], sw=3.4))
    s.append(rrect(112, 434, 84, 18, 6, sw=3.4))
    s.append(rrect(144, 452, 20, 48, 6, sw=3.2))
    s.append(poly([(394, 386), (514, 386), (514, 496), (454, 564), (394, 496)], sw=3.8))
    s.append(poly(star_pts(454, 464, 36, 16, 8, 0), sw=2.8))
    # Forearms gripping sword & shield
    s.append(ribbon([(236, 404), (186, 444), (154, 466)], [18, 14, 12], sw=3.6))
    s.append(ribbon([(364, 404), (416, 434), (434, 456)], [18, 14, 12], sw=3.6))
    # Fierce Crowned Eagle-Lion Keythong Head centered in solar burst
    s.append(oval(300, 276, 56, 52, sw=4.2))
    s.append(poly([(282, 286), (318, 286), (300, 336)], sw=3.8))  # Front eagle beak
    for side in (-1, 1):
        s.append(poly([(300 + side * 34, 236), (300 + side * 74, 174), (300 + side * 56, 256)], sw=3.4))
        mythic_eye(s, 300 + side * 24, 268, rx=11, ry=6.5, dir_x=side, sw=2.8)
    # Ornate breast sunburst medallion
    s.append(oval(300, 434, 44, 44, sw=3.2))
    s.append(poly(star_pts(300, 434, 38, 16, 8, 0), sw=2.6))
    return s


# ===========================================================================
# PEGASUS, UNICORNS & MYTHIC STEEDS (31–40)
# ===========================================================================

def draw_31_olympian_pegasus():
    """Winged white Pegasus galloping diagonally upward over Greek temple pillars & clouds."""
    s = []
    page_frame(s, "arch")
    # Classical Mount Olympus Greek Temple & clouds across bottom
    s.append(rrect(76, 676, 448, 56, 4, sw=3.8))
    s.append(rrect(96, 654, 408, 22, 4, sw=3.4))
    for cx in (128, 214, 300, 386, 472):
        s.append(rrect(cx - 14, 566, 28, 88, 3, sw=3.0))
    cloud_scroll(s, 144, 564, scale=0.92, sw=3.0)
    cloud_scroll(s, 456, 554, scale=0.92, sw=3.0)
    # Massive Sweeping Feathered Pegasus Wings soaring high across upper-left
    feathered_wing_fan(s, 276, 304, side=-1, span=218, lift=-138, primary=8, secondary=5, sw=3.0)
    feathered_wing_fan(s, 326, 286, side=1, span=194, lift=-132, primary=7, secondary=4, sw=3.0)
    # Flowing ribbon horse tail billowing down-left
    s.append(ribbon([(174, 444), (104, 464), (74, 524), (108, 556)], [18, 22, 16, 6], sw=3.2))
    # Graceful muscular equine body galloping diagonally upward to upper-right!
    s.append(rot_oval(286, 396, 114, 54, -22, sw=4.2))
    # Four galloping outstretched equine legs with hooves
    s.append(ribbon([(364, 394), (446, 386), (484, 434)], [15, 11, 8], sw=3.5))
    s.append(ribbon([(344, 412), (416, 444), (444, 496)], [15, 11, 8], sw=3.5))
    s.append(ribbon([(206, 434), (154, 496), (124, 544)], [16, 11, 8], sw=3.5))
    s.append(ribbon([(236, 444), (204, 514), (186, 566)], [16, 11, 8], sw=3.5))
    # Proud arched stallion neck & noble equine head facing RIGHT
    s.append(ribbon([(356, 356), (394, 284), (416, 232)], [26, 20, 16], sw=4.0))
    # Flowing wind-swept mane curls along neck
    for k in range(5):
        s.append(rot_oval(364 + k * 8, 324 - k * 22, 24, 10, -45, sw=2.6))
    s.append(smooth_poly([
        (396, 206), (444, 198), (506, 246), (492, 276), (434, 264), (392, 246)
    ], sw=4.0))
    s.append(poly([(414, 202), (424, 164), (442, 198)], sw=3.0))
    mythic_eye(s, 442, 224, rx=9, ry=6, dir_x=1, sw=2.6)
    # Olympian stars twinkling in upper corners
    for sx, sy in ((114, 124), (486, 114), (296, 94)):
        s.append(poly(star_pts(sx, sy, 18, 7, 5, -90), sw=2.5))
    return s


def draw_32_scottish_kelpie():
    """Mysterious Highland Loch Kelpie water-horse rising from swirling waves with seaweed mane."""
    s = []
    page_frame(s, "double")
    # Distant Scottish Highland castle silhouette & crescent moon on far shore
    s.append(crescent_moon_poly(464, 134, 42, sw=3.4))
    s.append(poly([(38, 434), (156, 366), (274, 434)], sw=2.8))
    s.append(rrect(76, 324, 44, 82, 3, sw=2.8))
    s.append(rrect(120, 344, 56, 62, 3, sw=2.8))
    s.append(poly([(72, 324), (98, 286), (124, 324)], sw=2.8))
    # Rising sinuous water-horse Kelpie emerging from loch surface facing RIGHT!
    # Aquatic dorsal fish-fin crest & long dripping kelp-leaf mane streaming down neck
    for k in range(6):
        s.append(ribbon([
            (244 - k * 8, 232 + k * 34),
            (164 - k * 12, 256 + k * 34),
            (114 - k * 8, 304 + k * 32)
        ], [9, 7, 3], sw=2.6))
    # Arching wet muscular equine shoulders & surging chest emerging from waves
    s.append(smooth_poly([
        (174, 534), (194, 386), (266, 336), (356, 366),
        (396, 476), (376, 566), (184, 566)
    ], sw=4.2))
    # Two raised splashing front legs with webbed aquatic fins behind fetlocks!
    s.append(ribbon([(334, 434), (424, 412), (464, 466)], [18, 14, 10], sw=3.8))
    s.append(poly([(424, 412), (476, 376), (464, 436)], sw=2.8))  # Aquatic fin web
    s.append(ribbon([(284, 466), (366, 488), (394, 544)], [18, 13, 10], sw=3.8))
    # Arched Kelpie neck & eerie wild horse head facing RIGHT
    s.append(ribbon([(254, 356), (264, 266), (304, 206)], [28, 22, 18], sw=4.0))
    s.append(smooth_poly([
        (286, 174), (344, 168), (426, 224), (412, 264), (336, 254), (282, 226)
    ], sw=4.2))
    # Seaweed crown & pointed aquatic ear fins
    s.append(poly([(294, 174), (274, 118), (324, 164)], sw=3.2))
    mythic_eye(s, 344, 206, rx=12, ry=7, dir_x=1, sw=2.8)
    # Swirling Loch Waves, bubbles & water-lily eddies across bottom third
    for wy in (534, 594, 654, 712):
        for wx in range(68, 550, 74):
            s.append(arc(wx, wy, 38, 22, 180, 180, sw=3.2))
    for bx, by, br in ((114, 496, 12), (496, 444, 14), (484, 504, 9), (144, 554, 10)):
        s.append(oval(bx, by, br, br, sw=2.6))
    return s


def draw_33_eight_legged_sleipnir():
    """Odin's legendary 8-legged Norse steed Sleipnir galloping across the Rainbow Bifrost Arch."""
    s = []
    page_frame(s, "corners")
    # Norse Vegvisir / Runic Sun-Compass behind top sky
    s.append(oval(300, 186, 86, 86, sw=3.4))
    s.append(oval(300, 186, 62, 62, sw=2.4))
    for k in range(8):
        rad = math.radians(k * 45)
        s.append(line(300, 186, 300 + math.cos(rad) * 86, 186 + math.sin(rad) * 86, sw=2.6))
    # Sweeping Rainbow Bifrost Bridge bands arcing cleanly inside frame across lower canvas!
    for r_band in (282, 260, 238, 216):
        s.append(arc(300, 774, r_band, r_band * 0.68, 206, 128, sw=3.4))
    # Flowing braided Norse horse tail streaming left
    s.append(ribbon([(144, 412), (76, 424), (56, 496), (94, 526)], [16, 20, 14, 6], sw=3.4))
    # Sleek powerful war-horse torso centered striding RIGHT
    s.append(smooth_poly([
        (134, 424), (194, 356), (376, 356), (424, 412),
        (396, 474), (176, 474)
    ], sw=4.2))
    # Ornate Viking Knotwork Saddle Blanket draped over back
    s.append(poly([(224, 356), (344, 356), (334, 446), (234, 446)], sw=3.4))
    s.append(poly([(284, 372), (318, 402), (284, 432), (250, 402)], sw=2.8))
    s.append(oval(284, 402, 12, 12, sw=2.4))
    # ALL EIGHT DISTINCT GALLOPING LEGS (4 rear + 4 front pairs fanned cleanly for coloring!)
    rear_legs = [
        [(164, 456), (114, 534), (82, 586)],
        [(184, 464), (144, 544), (124, 608)],
        [(208, 468), (186, 548), (176, 616)],
        [(228, 468), (224, 544), (236, 606)],
    ]
    front_legs = [
        [(336, 466), (356, 536), (334, 604)],
        [(362, 466), (394, 534), (384, 608)],
        [(384, 456), (434, 514), (446, 586)],
        [(402, 444), (464, 486), (496, 548)],
    ]
    for leg in rear_legs + front_legs:
        s.append(ribbon(leg, [12, 9, 6.5], sw=3.2))
        s.append(oval(leg[-1][0], leg[-1][1], 10, 7, sw=2.6))
    # Proud arched Viking stallion neck, armored bridle & head facing RIGHT
    s.append(ribbon([(386, 374), (416, 294), (444, 244)], [26, 20, 16], sw=4.0))
    s.append(smooth_poly([
        (424, 224), (474, 218), (534, 274), (516, 304), (456, 286), (422, 264)
    ], sw=4.0))
    s.append(line(446, 224, 496, 294, sw=2.8))  # Bridle strap
    s.append(oval(488, 284, 9, 9, sw=2.4))
    mythic_eye(s, 468, 246, rx=9, ry=6, dir_x=1, sw=2.6)
    return s


def draw_34_moonlit_alicorn():
    """Serene winged Alicorn unicorn standing inside a flowering fairy ring under a full moon."""
    s = []
    page_frame(s, "scroll")
    # Giant Full Moon with crater circles & hanging willow branches framing top!
    s.append(oval(300, 214, 114, 114, sw=3.6))
    for cx, cy, cr in ((264, 184, 22), (336, 236, 26), (274, 256, 14)):
        s.append(oval(cx, cy, cr, cr, sw=2.2))
    # Hanging weeping willow vine strands along left & right edges
    for vx in (74, 112, 488, 526):
        s.append(line(vx, 46, vx, 366, sw=2.4))
        for vy in range(94, 356, 46):
            s.append(rot_oval(vx + (12 if vx < 300 else -12), vy, 16, 7, 30 if vx < 300 else -30, sw=2.2))
    # Flowering meadow fairy ring at bottom
    s.append(oval(300, 664, 236, 62, sw=3.6))
    for fx in (114, 194, 300, 406, 486):
        lotus_blossom(s, fx, 694 if fx == 300 else 676, scale=0.58, sw=2.5)
    # Delicate graceful angelic wings rising gently from Alicorn shoulders
    feathered_wing_fan(s, 296, 386, side=1, span=186, lift=-95, primary=6, secondary=4, sw=3.0)
    # Graceful standing slender unicorn body facing LEFT
    s.append(smooth_poly([
        (214, 434), (284, 396), (394, 404), (424, 464),
        (396, 514), (234, 514), (194, 474)
    ], sw=4.0))
    # Flowing starry unicorn tail curling right
    s.append(ribbon([(416, 444), (474, 486), (484, 574), (444, 626)], [16, 22, 18, 7], sw=3.2))
    # Four slender standing unicorn legs (one foreleg gracefully lifted!)
    for lx in (234, 364, 404):
        s.append(rrect(lx - 12, 496, 24, 148, 8, sw=3.5))
        s.append(rrect(lx - 14, 642, 26, 16, 4, sw=3.0))
    s.append(ribbon([(206, 496), (168, 554), (196, 608)], [13, 10, 8], sw=3.5))
    # Arched neck, flowing mane & serene Unicorn Head with TALL SPIRALED HORN facing LEFT!
    s.append(ribbon([(226, 424), (206, 344), (204, 286)], [24, 18, 15], sw=3.8))
    s.append(smooth_poly([
        (224, 266), (176, 256), (114, 304), (126, 334), (186, 324), (226, 298)
    ], sw=4.0))
    # Tall spiraled crystal unicorn horn aiming upper-left!
    s.append(poly([(184, 262), (96, 134), (164, 274)], sw=3.6))
    for k in range(1, 6):
        t = k / 6.0
        s.append(line(184 - 88 * t, 262 - 128 * t, 164 - 68 * t, 274 - 140 * t, sw=2.4))
    mythic_eye(s, 174, 284, rx=9, ry=6, dir_x=-1, sw=2.6)
    # Floating firefly sparkles
    for sx, sy in ((144, 424), (456, 396), (124, 246), (464, 246)):
        s.append(poly(star_pts(sx, sy, 14, 5.5, 4, 0), sw=2.4))
    return s


def draw_35_imperial_jade_qilin():
    """Auspicious Chinese Jade Qilin (dragon-deer) prancing over lotus clouds beneath a palace lantern."""
    s = []
    page_frame(s, "scroll")
    # Hanging Ornate Chinese Palace Lantern in upper-right corner!
    s.append(line(476, 44, 476, 94, sw=3.0))
    s.append(rrect(456, 94, 40, 14, 4, sw=3.0))
    s.append(oval(476, 152, 42, 48, sw=3.6))
    for lx in (454, 476, 498):
        s.append(arc(lx, 152, 16, 46, -85, 170, sw=2.2))
    s.append(rrect(456, 198, 40, 14, 4, sw=3.0))
    for tx in (466, 476, 486):
        s.append(line(tx, 212, tx, 256, sw=2.4))
    # Auspicious cloud scrolls floating beneath prancing hooves
    cloud_scroll(s, 154, 654, scale=1.05, sw=3.2)
    cloud_scroll(s, 314, 676, scale=1.0, sw=3.2)
    cloud_scroll(s, 466, 636, scale=0.95, sw=3.2)
    # Ornate flaming cloud-curls sprouting from Qilin's shoulders & hips!
    flame_plume(s, 236, 412, 144, 314, width=18, sw=2.8)
    flame_plume(s, 366, 412, 446, 326, width=18, sw=2.8)
    # Scaled Dragon-Deer Body prancing gracefully toward LEFT
    s.append(smooth_poly([
        (206, 434), (274, 386), (386, 396), (424, 456),
        (386, 514), (236, 514), (194, 474)
    ], sw=4.2))
    scale_arcs_in_oval(s, 314, 454, 82, 46, rows=3, sw=2.4)
    # Bushy Lion-Dragon curled tail on right
    s.append(ribbon([(416, 434), (484, 396), (512, 454), (474, 496)], [14, 18, 14, 8], sw=3.2))
    # Four prancing deer legs with cloven hooves hovering above clouds
    s.append(ribbon([(224, 496), (154, 544), (176, 608)], [14, 11, 8], sw=3.6))
    s.append(ribbon([(256, 504), (236, 574), (214, 626)], [14, 10, 8], sw=3.6))
    s.append(ribbon([(364, 504), (356, 576), (334, 634)], [15, 11, 8], sw=3.6))
    s.append(ribbon([(396, 496), (446, 554), (464, 604)], [15, 11, 8], sw=3.6))
    # Proud Dragon-Deer Head with sweeping twin antlers & whiskers facing LEFT!
    s.append(ribbon([(224, 412), (196, 324), (206, 256)], [24, 20, 17], sw=3.8))
    s.append(smooth_poly([
        (234, 246), (176, 224), (104, 246), (108, 286),
        (166, 298), (234, 284)
    ], sw=4.2))
    # Branching jade antlers
    s.append(ribbon([(204, 232), (226, 152), (264, 104)], [7, 5, 2.5], sw=3.0))
    s.append(line(226, 152, 266, 154, sw=2.8))
    s.append(ribbon([(182, 228), (186, 146), (156, 98)], [7, 5, 2.5], sw=3.0))
    # Flowing Qilin whiskers
    s.extend(open_curve([(114, 264), (66, 234), (48, 256)], sw=2.6))
    mythic_eye(s, 174, 256, rx=10, ry=6.5, dir_x=-1, sw=2.6)
    return s


def draw_36_woodland_centaur_archer():
    """Noble Centaur Archer galloping right through oak woods drawing a curved bow skyward."""
    s = []
    page_frame(s, "clean")
    # Rolling woodland hill & forest pine silhouettes at base
    s.append(smooth_poly([(38, 738), (38, 636), (244, 604), (456, 634), (562, 604), (562, 738)], sw=3.8))
    for px in (76, 524):
        s.append(poly([(px, 464), (px - 34, 594), (px + 34, 594)], sw=3.0))
        s.append(poly([(px, 412), (px - 26, 514), (px + 26, 514)], sw=3.0))
    # Flowing horse tail on left
    s.append(ribbon([(134, 456), (76, 486), (68, 566), (104, 586)], [16, 20, 14, 6], sw=3.4))
    # Muscular lower Equine Body & 4 Galloping Legs striding RIGHT!
    s.append(smooth_poly([
        (134, 464), (194, 412), (356, 412), (404, 464),
        (376, 524), (168, 524)
    ], sw=4.2))
    s.append(ribbon([(166, 504), (126, 574), (104, 634)], [16, 11, 8], sw=3.6))
    s.append(ribbon([(206, 512), (194, 586), (206, 636)], [16, 11, 8], sw=3.6))
    s.append(ribbon([(344, 512), (366, 584), (346, 636)], [16, 11, 8], sw=3.6))
    s.append(ribbon([(384, 496), (446, 544), (476, 596)], [16, 11, 8], sw=3.6))
    # Quiver filled with feathered arrows slung diagonally across Centaur's back!
    s.append(rot_oval(276, 294, 18, 54, 28, sw=3.2))
    for k in (-1, 0, 1):
        s.append(line(256 + k * 8, 246, 242 + k * 8, 214, sw=2.6))
    # Heroic Human Archer Torso rising smoothly from horse withers!
    s.append(smooth_poly([
        (286, 416), (274, 276), (356, 266), (376, 416)
    ], sw=4.0))
    # Armored leather belt & shoulder sash
    s.append(rrect(282, 392, 96, 24, 6, sw=3.2))
    s.append(line(284, 284, 366, 392, sw=3.0))
    # Archer Head in profile facing right with headband & flowing hair
    s.append(oval(326, 218, 36, 40, sw=4.0))
    s.append(line(292, 204, 360, 204, sw=3.2))  # Headband
    s.append(ribbon([(296, 214), (246, 224), (218, 256)], [14, 11, 5], sw=3.0))
    mythic_eye(s, 342, 216, rx=7, ry=4.5, dir_x=1, sw=2.4)
    # Outstretched Bow Arm + Drawing Arm + Large Curved Recurve Bow & Notched Arrow!
    s.append(ribbon([(354, 294), (434, 264), (484, 246)], [14, 11, 9], sw=3.4))
    s.append(ribbon([(294, 294), (254, 286), (324, 268)], [14, 11, 9], sw=3.4))
    # Curved wooden hunting bow aimed upper-right
    s.append(arc(426, 256, 76, 134, -75, 150, sw=4.2))
    s.append(line(446, 126, 326, 268, sw=2.2))  # Pulled bowstring upper
    s.append(line(446, 386, 326, 268, sw=2.2))  # Pulled bowstring lower
    # Long feathered arrow ready to fly!
    s.append(line(326, 268, 536, 212, sw=3.4))
    s.append(poly([(536, 212), (512, 204), (518, 228)], sw=2.8))
    return s


def draw_37_ocean_hippocampus():
    """Sea-horse steed Hippocampus (prancing horse front + coiling fish tail) amid coral reef."""
    s = []
    page_frame(s, "double")
    # Underwater coral branches, sea stars & rising air bubbles!
    s.append(smooth_poly([(38, 738), (38, 664), (214, 636), (416, 654), (562, 624), (562, 738)], sw=3.8))
    for cx, cy in ((94, 654), (496, 634)):
        s.append(ribbon([(cx, cy), (cx - 18, cy - 76), (cx - 42, cy - 114)], [10, 7, 4], sw=2.8))
        s.append(ribbon([(cx, cy), (cx + 16, cy - 68), (cx + 38, cy - 104)], [10, 7, 4], sw=2.8))
    s.append(poly(star_pts(156, 694, 28, 12, 5, -90), sw=2.8))
    s.append(poly(star_pts(446, 696, 24, 10, 5, -70), sw=2.8))
    # Huge Coiling Scaled Mermaid-Fish Tail swirling around right & bottom!
    tail_cl = [(274, 412), (376, 456), (456, 534), (394, 614), (274, 594), (254, 514)]
    s.append(ribbon(tail_cl, [46, 36, 28, 22, 16, 10], sw=4.2))
    # Ornate scalloped mermaid tail fluke fan!
    s.append(smooth_poly([
        (254, 514), (176, 486), (156, 534), (224, 554),
        (176, 608), (244, 604), (274, 534)
    ], sw=3.6))
    for ang in (175, 200, 225):
        rad = math.radians(ang)
        s.append(line(246, 534, 246 + math.cos(rad) * 64, 534 + math.sin(rad) * 64, sw=2.2))
    # Fish-scale arcs along lower tail arch
    scale_arcs_in_oval(s, 386, 514, 54, 42, rows=3, sw=2.4)
    # Ruffled dorsal fin ridge curving along back & neck!
    for k in range(5):
        s.append(rot_oval(326 + k * 24, 336 + k * 26, 28, 12, 35 + k * 12, sw=2.8))
    # Prancing Equine Forequarters facing LEFT with webbed sea-fin forelegs!
    s.append(smooth_poly([
        (194, 386), (254, 344), (324, 376), (304, 456), (206, 456)
    ], sw=4.0))
    for fy, fx in ((434, 106), (464, 144)):
        s.append(ribbon([(216, fy), (144, fy - 18), (fx, fy + 26)], [16, 12, 9], sw=3.6))
        s.append(poly([(144, fy - 18), (118, fy - 52), (174, fy - 24)], sw=2.6))  # Fin feathering
    # Proud arched Sea-Stallion Neck & Head facing LEFT + Scallop Shell Harness!
    s.append(ribbon([(234, 366), (218, 274), (236, 212)], [26, 21, 17], sw=4.0))
    s.append(smooth_poly([
        (256, 186), (204, 174), (126, 214), (134, 254), (204, 246), (258, 224)
    ], sw=4.2))
    # Sweeping fin-crest mane behind head
    s.append(smooth_poly([
        (246, 186), (324, 152), (344, 214), (314, 286), (254, 276)
    ], sw=3.4))
    for k in range(4):
        s.append(line(254, 206 + k * 18, 326, 176 + k * 26, sw=2.4))
    mythic_eye(s, 204, 206, rx=10, ry=6.5, dir_x=-1, sw=2.6)
    # Floating bubbles
    for bx, by, br in ((104, 134, 16), (134, 96, 10), (476, 154, 18), (446, 214, 11), (496, 294, 14)):
        s.append(oval(bx, by, br, br, sw=2.6))
    return s


def draw_38_crowned_white_stag():
    """Stately front-facing Legendary White Stag wearing a royal crown amid huge 10-point antlers."""
    s = []
    page_frame(s, "arch")
    # Radiant glowing 8-point cross-star hovering right between the antlers!
    s.append(poly(star_pts(300, 156, 62, 18, 8, 0), sw=3.2))
    s.append(oval(300, 156, 18, 18, sw=2.6))
    # Mossy hillock & twin woodland pines at bottom
    s.append(smooth_poly([(38, 738), (38, 646), (194, 604), (406, 604), (562, 646), (562, 738)], sw=3.8))
    for px in (96, 504):
        s.append(poly([(px, 476), (px - 44, 624), (px + 44, 624)], sw=3.0))
        s.append(poly([(px, 412), (px - 34, 536), (px + 34, 536)], sw=3.0))
    # Massive Symmetrical 10-Point Branching Royal Stag Antlers spanning top width!
    for side in (-1, 1):
        # Main sweeping antler beam
        s.append(ribbon([
            (300 + side * 34, 266),
            (300 + side * 98, 214),
            (300 + side * 168, 144),
            (300 + side * 212, 92)
        ], [9, 7, 5, 2.5], sw=3.4))
        # 4 distinct upward-sweeping tines on each side
        for bx, by, tx, ty in (
            (72, 232, 64, 166),
            (114, 198, 116, 112),
            (154, 156, 174, 86),
            (184, 126, 228, 134),
        ):
            s.append(ribbon([
                (300 + side * bx, by),
                (300 + side * tx, ty)
            ], [5.5, 2.2], sw=2.8))
    # Regal Upright Chest & Front-Standing Stag Legs on hillock
    s.append(smooth_poly([
        (214, 476), (244, 386), (356, 386), (386, 476),
        (366, 566), (234, 566)
    ], sw=4.2))
    # Plush scalloped chest fur ruff
    for row, fy in enumerate((434, 468, 502)):
        for k in range(-1, 2):
            s.append(arc(300 + k * 34, fy, 18, 14, 0, 180, sw=2.4))
    for side in (-1, 1):
        s.append(rrect(300 + (34 if side > 0 else -66), 544, 32, 114, 10, sw=3.6))
        s.append(poly([(300 + side * 34, 656), (300 + side * 66, 656), (300 + side * 70, 678), (300 + side * 30, 678)], sw=3.2))
    # Proud Straight Neck & Symmetrical Front-Facing Noble Stag Head
    s.append(poly([(256, 396), (268, 304), (332, 304), (344, 396)], sw=3.8))
    s.append(smooth_poly([
        (246, 294), (274, 254), (326, 254), (354, 294),
        (332, 386), (300, 404), (268, 386)
    ], sw=4.2))
    # Royal Jeweled Crown resting right atop brow!
    s.append(poly([
        (264, 266), (256, 224), (282, 244), (300, 214),
        (318, 244), (344, 224), (336, 266)
    ], sw=3.2))
    for side in (-1, 1):
        # Alert flared stag ears
        s.append(rot_oval(300 + side * 74, 286, 30, 13, side * -18, sw=3.2))
        mythic_eye(s, 300 + side * 24, 314, rx=10, ry=6.5, dir_x=side, sw=2.6)
    s.append(oval(300, 382, 16, 12, fill="#111111", sw=0))
    return s


def draw_39_golden_fleece_ram():
    """Mythic Winged Golden Fleece Ram Chrysomallos leaping across clouds over a Greek shrine."""
    s = []
    page_frame(s, "clean")
    # Billowing Golden Sky Clouds across bottom & sides
    cloud_scroll(s, 144, 654, scale=1.1, sw=3.2)
    cloud_scroll(s, 308, 676, scale=1.15, sw=3.2)
    cloud_scroll(s, 466, 644, scale=1.05, sw=3.2)
    # Radiant solar halo arcs behind leaping ram
    s.append(arc(300, 356, 218, 218, 195, 150, sw=2.8))
    s.append(arc(300, 356, 186, 186, 200, 140, sw=2.4))
    # Sweeping Feathered Golden Wings rising behind fleece torso
    feathered_wing_fan(s, 294, 336, side=-1, span=186, lift=-115, primary=6, secondary=4, sw=3.0)
    feathered_wing_fan(s, 344, 336, side=1, span=176, lift=-115, primary=6, secondary=4, sw=3.0)
    # Plush Scalloped Cloud-Like Curly Golden Fleece Torso facing RIGHT!
    fleece_centers = [
        (214, 412, 42), (274, 386, 46), (344, 394, 46), (394, 434, 42),
        (364, 486, 44), (294, 496, 46), (224, 482, 42), (184, 446, 36),
    ]
    for fx, fy, fr in fleece_centers:
        s.append(oval(fx, fy, fr, fr * 0.86, sw=3.4))
    # Inner wool curl spirals inside fleece body for rich Hard-level cells
    for wx, wy in ((236, 436), (294, 434), (352, 444), (264, 468), (324, 472)):
        s.append(arc(wx, wy, 18, 16, 0, 260, sw=2.4))
    # Four agile leaping ram legs with cloven hooves
    s.append(ribbon([(204, 504), (154, 554), (118, 594)], [14, 11, 8], sw=3.6))
    s.append(ribbon([(244, 514), (218, 574), (194, 616)], [14, 11, 8], sw=3.6))
    s.append(ribbon([(364, 504), (424, 544), (456, 588)], [14, 11, 8], sw=3.6))
    s.append(ribbon([(396, 486), (464, 512), (496, 548)], [14, 11, 8], sw=3.6))
    # Proud Ram Head facing RIGHT + Huge Segmented Spiraling Golden Ram Horn!
    s.append(smooth_poly([
        (396, 356), (454, 344), (518, 396), (504, 434), (434, 424), (394, 396)
    ], sw=4.2))
    mythic_eye(s, 456, 376, rx=9, ry=6, dir_x=1, sw=2.6)
    # Huge iconic curled segmented ram horn wrapping around cheek!
    horn_cl = [(424, 346), (394, 286), (336, 294), (324, 356), (366, 396), (404, 376)]
    s.append(ribbon(horn_cl, [18, 16, 14, 11, 8, 4], sw=3.8))
    # Horn ridge segments
    for k in range(len(horn_cl) - 1):
        mx = (horn_cl[k][0] + horn_cl[k + 1][0]) * 0.5
        my = (horn_cl[k][1] + horn_cl[k + 1][1]) * 0.5
        s.append(oval(mx, my, 10, 6, sw=2.2))
    # Sparkling golden stars in sky
    for sx, sy in ((114, 154), (484, 146), (300, 102)):
        s.append(poly(star_pts(sx, sy, 18, 7, 5, -90), sw=2.6))
    return s


def draw_40_labyrinth_minotaur():
    """Imposing Armored Minotaur warrior standing at a Greek-key labyrinth gate with double battle-axe."""
    s = []
    page_frame(s, "corners")
    # Stepped Greek-Key Stone Labyrinth Archway behind Minotaur!
    s.append(rrect(64, 86, 472, 646, 8, fill="none", sw=3.4))
    s.append(rrect(94, 116, 412, 616, 6, fill="none", sw=2.8))
    # Greek maze key lines along left & right stone pillars
    for my in range(164, 686, 74):
        s.append(rrect(68, my, 22, 42, 2, sw=2.2))
        s.append(rrect(510, my, 22, 42, 2, sw=2.2))
    # Massive Double-Headed Cretan Labrys Battle-Axe held vertically on right!
    s.append(rrect(448, 156, 20, 544, 6, sw=3.8))
    s.append(smooth_poly([
        (458, 224), (376, 174), (366, 266), (376, 354), (458, 304)
    ], sw=3.8))
    s.append(smooth_poly([
        (458, 224), (540, 174), (550, 266), (540, 354), (458, 304)
    ], sw=3.8))
    s.append(oval(458, 264, 18, 24, sw=3.2))
    # Broad Muscular Minotaur Chest, Studded Bronze Pauldrons & Gladiatorial Kilt
    s.append(smooth_poly([
        (194, 344), (394, 344), (366, 514), (224, 514)
    ], sw=4.2))
    # Bronze shoulder armor pauldrons with rivets
    for side in (-1, 1):
        px = 294 + side * 108
        s.append(oval(px, 376, 48, 42, sw=3.8))
        for ry in (364, 388):
            s.append(oval(px, ry, 7, 7, sw=2.2))
    # Armored leather belt & pleated battle skirt strips
    s.append(rrect(218, 496, 154, 32, 6, sw=3.6))
    s.append(poly([(294, 498), (316, 512), (294, 526), (272, 512)], sw=2.6))
    for kx in range(224, 360, 28):
        s.append(rrect(kx, 528, 24, 68, 4, sw=3.0))
    # Strong Arms (left arm braced, right gripping the Labrys axe shaft!)
    s.append(ribbon([(194, 396), (138, 464), (164, 526)], [24, 20, 18], sw=3.8))
    s.append(ribbon([(394, 396), (434, 434), (458, 444)], [24, 20, 18], sw=3.8))
    # Powerful Bull-Warrior Legs & Armored Shin Greaves planted wide
    for lx in (244, 344):
        s.append(rrect(lx - 26, 588, 52, 118, 12, sw=3.8))
        s.append(poly([(lx - 28, 728), (lx - 22, 704), (lx + 22, 704), (lx + 28, 728)], sw=3.4))
    # Fierce Broad Bull Head with Sweeping Curved Horns & Bronze Nose Ring!
    s.append(smooth_poly([
        (234, 236), (294, 206), (354, 236), (344, 336), (294, 364), (244, 336)
    ], sw=4.2))
    # Massive sweeping upward bull horns
    for side in (-1, 1):
        s.append(ribbon([
            (294 + side * 44, 226),
            (294 + side * 124, 204),
            (294 + side * 144, 124)
        ], [15, 11, 4], sw=3.8))
        # Wide bull ears & fierce eyes
        s.append(rot_oval(294 + side * 74, 256, 26, 12, side * 16, sw=3.2))
        mythic_eye(s, 294 + side * 26, 274, rx=11, ry=6.5, dir_x=side, sw=2.8)
    # Broad bull muzzle & heavy bronze nose ring!
    s.append(oval(294, 334, 34, 22, sw=3.6))
    s.append(oval(280, 330, 6, 5, fill="#111111", sw=0))
    s.append(oval(308, 330, 6, 5, fill="#111111", sw=0))
    s.append(oval(294, 362, 18, 18, fill="none", sw=4.0))
    return s


PART_2_ITEMS = [
    ("Heraldic Crest Griffin", "Griffins & Winged Guardians", draw_21_heraldic_crest_griffin),
    ("Cliffside Royal Hippogriff", "Griffins & Winged Guardians", draw_22_cliffside_hippogriff),
    ("Great Riddle Sphinx", "Griffins & Winged Guardians", draw_23_great_riddle_sphinx),
    ("Winged Lamassu Palace Bull", "Griffins & Winged Guardians", draw_24_winged_lamassu_bull),
    ("Spiked-Tail Desert Manticore", "Griffins & Winged Guardians", draw_25_spiked_manticore),
    ("Three-Beast Mythic Chimera", "Griffins & Winged Guardians", draw_26_three_beast_chimera),
    ("Cathedral Roof Gargoyle", "Griffins & Winged Guardians", draw_27_cathedral_gargoyle),
    ("Antlered Forest Peryton", "Griffins & Winged Guardians", draw_28_antlered_peryton),
    ("Temple Guardian Ammit", "Griffins & Winged Guardians", draw_29_temple_ammit),
    ("Solar Shield Keythong", "Griffins & Winged Guardians", draw_30_solar_keythong),
    ("Olympian Cloud Pegasus", "Pegasus, Unicorns & Steeds", draw_31_olympian_pegasus),
    ("Scottish Loch Kelpie", "Pegasus, Unicorns & Steeds", draw_32_scottish_kelpie),
    ("Eight-Legged Norse Sleipnir", "Pegasus, Unicorns & Steeds", draw_33_eight_legged_sleipnir),
    ("Moonlit Enchanted Alicorn", "Pegasus, Unicorns & Steeds", draw_34_moonlit_alicorn),
    ("Imperial Jade Qilin", "Pegasus, Unicorns & Steeds", draw_35_imperial_jade_qilin),
    ("Woodland Centaur Archer", "Pegasus, Unicorns & Steeds", draw_36_woodland_centaur_archer),
    ("Ocean Chariot Hippocampus", "Pegasus, Unicorns & Steeds", draw_37_ocean_hippocampus),
    ("Crowned White Stag", "Pegasus, Unicorns & Steeds", draw_38_crowned_white_stag),
    ("Golden Fleece Mythic Ram", "Pegasus, Unicorns & Steeds", draw_39_golden_fleece_ram),
    ("Labyrinth Guardian Minotaur", "Pegasus, Unicorns & Steeds", draw_40_labyrinth_minotaur),
]
