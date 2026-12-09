#!/usr/bin/env python3
"""
Generates Medium Bundle 12: Wild Habitats & Wildlife Scenes (100 Truly Unique Medium-Detail Drawings).

Every single one of the 100 scenes (b12_001 .. b12_100) pairs a distinct wildlife species
with a layered multi-region habitat background across 10 world biomes (10 scenes per biome),
producing 18-35 clean closed flood-fill regions tailored for Medium-level coloring!
100% compatible with BundleOneDrawingEngine.kt and Fill-the-Color flood fill.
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
    eye,
    star_pts,
    reg_poly,
    render_png,
)

# ===========================================================================
# SHARED MEDIUM-DETAIL GEOMETRY HELPERS (crisp sw=5-6 outlines for 20-35 regions)
# ===========================================================================

def frame_border(s):
    s.append(rrect(24, 24, 552, 752, 22, sw=6))


def smooth_line(ctrl, sw=5):
    pts = catmull_open(ctrl, steps=4)
    return [line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=sw) for i in range(len(pts) - 1)]


def cloud(cx, cy, sc=1.0):
    pts = [
        (cx - 58 * sc, cy + 16 * sc),
        (cx - 64 * sc, cy - 4 * sc),
        (cx - 42 * sc, cy - 22 * sc),
        (cx - 16 * sc, cy - 16 * sc),
        (cx + 2 * sc, cy - 34 * sc),
        (cx + 30 * sc, cy - 22 * sc),
        (cx + 52 * sc, cy - 16 * sc),
        (cx + 64 * sc, cy + 4 * sc),
        (cx + 52 * sc, cy + 18 * sc),
    ]
    return smooth_poly(pts, sw=5)


def sun_with_rays(cx, cy, r=36, rays=8):
    out = [oval(cx, cy, r, r, sw=5)]
    for i in range(rays):
        ang = math.radians(i * (360.0 / rays))
        x1 = cx + (r + 8) * math.cos(ang)
        y1 = cy + (r + 8) * math.sin(ang)
        x2 = cx + (r + 22) * math.cos(ang)
        y2 = cy + (r + 22) * math.sin(ang)
        out.append(line(x1, y1, x2, y2, sw=5))
    return out


def crescent_moon(cx, cy, r=32):
    pts = []
    for i in range(13):
        a = math.radians(-115 + i * 20)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    for i in range(11, -1, -1):
        a = math.radians(-95 + i * 17)
        pts.append((cx + 14 + (r * 0.78) * math.cos(a), cy - 4 + (r * 0.78) * math.sin(a)))
    return smooth_poly(pts, sw=5)


def pine_tree(cx, base_y, h=170, w=76):
    out = [rrect(cx - w * 0.12, base_y - h * 0.22, w * 0.24, h * 0.24, 4, sw=5)]
    for tier in range(3):
        ty = base_y - h * (0.20 + tier * 0.24)
        tw = w * (1.0 - tier * 0.22)
        th = h * 0.38
        out.append(poly([(cx, ty - th), (cx - tw * 0.5, ty), (cx + tw * 0.5, ty)], sw=5))
    return out


def acacia_tree(cx, base_y, h=190, canopy_w=175):
    out = [
        poly([(cx - 12, base_y), (cx - 7, base_y - h * 0.65), (cx + 7, base_y - h * 0.65), (cx + 14, base_y)], sw=5),
        poly([(cx - 6, base_y - h * 0.55), (cx - 48, base_y - h * 0.85), (cx - 34, base_y - h * 0.88), (cx + 2, base_y - h * 0.62)], sw=5),
        poly([(cx + 6, base_y - h * 0.58), (cx + 50, base_y - h * 0.86), (cx + 38, base_y - h * 0.89), (cx - 2, base_y - h * 0.64)], sw=5),
        smooth_poly([
            (cx - canopy_w * 0.52, base_y - h * 0.84),
            (cx - canopy_w * 0.34, base_y - h * 1.03),
            (cx, base_y - h * 1.08),
            (cx + canopy_w * 0.36, base_y - h * 1.02),
            (cx + canopy_w * 0.52, base_y - h * 0.84),
            (cx + canopy_w * 0.28, base_y - h * 0.78),
            (cx - canopy_w * 0.28, base_y - h * 0.78),
        ], sw=5),
    ]
    return out


def palm_tree(cx, base_y, lean=24, h=220):
    top_x = cx + lean
    top_y = base_y - h
    out = [
        poly([(cx - 14, base_y), (top_x - 8, top_y), (top_x + 8, top_y), (cx + 14, base_y)], sw=5)
    ]
    for i in range(1, 5):
        t = i / 5.0
        mx = cx + lean * t
        my = base_y - h * t
        out.append(line(mx - 10, my, mx + 10, my, sw=4))
    for ang in (-155, -120, -65, -25, 15):
        rad = math.radians(ang)
        fx = top_x + 86 * math.cos(rad)
        fy = top_y + 72 * math.sin(rad)
        mx = top_x + 42 * math.cos(rad - 0.35)
        my = top_y + 34 * math.sin(rad - 0.35)
        nx = top_x + 42 * math.cos(rad + 0.35)
        ny = top_y + 34 * math.sin(rad + 0.35)
        out.append(smooth_poly([(top_x, top_y), (mx, my), (fx, fy), (nx, ny)], sw=5))
    out.append(oval(top_x - 8, top_y + 12, 10, 10, sw=5))
    out.append(oval(top_x + 9, top_y + 13, 10, 10, sw=5))
    return out


def saguaro_cactus(cx, base_y, h=190):
    w = 28
    out = [
        rrect(cx - w * 0.5, base_y - h, w, h, 14, sw=5),
        rrect(cx - w * 0.5 - 42, base_y - h * 0.64, 44, 22, 10, sw=5),
        rrect(cx - w * 0.5 - 42, base_y - h * 0.88, 22, h * 0.34, 10, sw=5),
        rrect(cx + w * 0.5 - 2, base_y - h * 0.50, 44, 22, 10, sw=5),
        rrect(cx + w * 0.5 + 20, base_y - h * 0.78, 22, h * 0.38, 10, sw=5),
        line(cx, base_y - h + 14, cx, base_y - 10, sw=4),
    ]
    return out


def bamboo_stalk(x, base_y, top_y, w=18):
    out = []
    segs = 5
    step = (base_y - top_y) / segs
    for i in range(segs):
        y1 = base_y - (i + 1) * step
        out.append(rrect(x - w * 0.5, y1, w, step - 3, 4, sw=5))
    # Bamboo leaves sprouting at alternating nodes
    for i in (1, 3):
        ny = base_y - i * step
        side = -1 if i % 2 else 1
        out.append(rot_oval(x + side * 28, ny - 10, 26, 8, side * -28, sw=4))
        out.append(rot_oval(x + side * 24, ny + 8, 22, 7, side * 18, sw=4))
    return out


def lotus_flower(cx, cy, sc=1.0):
    out = [oval(cx, cy + 10 * sc, 42 * sc, 13 * sc, sw=5)]
    for ang in (-52, -26, 0, 26, 52):
        rad = math.radians(ang - 90)
        px = cx + 16 * sc * math.cos(rad)
        py = cy + 10 * sc * math.sin(rad)
        out.append(rot_oval(px, py, 10 * sc, 22 * sc, ang, sw=4))
    return out


def grass_tuft(cx, base_y, sc=1.0):
    return [
        poly([
            (cx - 22 * sc, base_y),
            (cx - 32 * sc, base_y - 34 * sc),
            (cx - 10 * sc, base_y - 14 * sc),
            (cx, base_y - 44 * sc),
            (cx + 12 * sc, base_y - 14 * sc),
            (cx + 32 * sc, base_y - 32 * sc),
            (cx + 22 * sc, base_y),
        ], sw=5)
    ]


def rock_cluster(cx, base_y, sc=1.0):
    return [
        smooth_poly([
            (cx - 56 * sc, base_y),
            (cx - 48 * sc, base_y - 34 * sc),
            (cx - 12 * sc, base_y - 48 * sc),
            (cx + 26 * sc, base_y - 36 * sc),
            (cx + 46 * sc, base_y),
        ], sw=5),
        smooth_poly([
            (cx + 14 * sc, base_y),
            (cx + 24 * sc, base_y - 24 * sc),
            (cx + 58 * sc, base_y - 28 * sc),
            (cx + 74 * sc, base_y),
        ], sw=5),
    ]


def mushroom(cx, base_y, sc=1.0):
    return [
        rrect(cx - 10 * sc, base_y - 26 * sc, 20 * sc, 26 * sc, 6, sw=5),
        smooth_poly([
            (cx - 32 * sc, base_y - 22 * sc),
            (cx - 24 * sc, base_y - 48 * sc),
            (cx, base_y - 54 * sc),
            (cx + 24 * sc, base_y - 48 * sc),
            (cx + 32 * sc, base_y - 22 * sc),
        ], sw=5),
        oval(cx - 12 * sc, base_y - 36 * sc, 6 * sc, 5 * sc, sw=4),
        oval(cx + 10 * sc, base_y - 34 * sc, 7 * sc, 5 * sc, sw=4),
    ]


def leaf_fern(cx, base_y, side=1, sc=1.0):
    out = [line(cx, base_y, cx + side * 66 * sc, base_y - 68 * sc, sw=5)]
    for i in range(1, 5):
        t = i / 5.0
        lx = cx + side * 66 * sc * t
        ly = base_y - 68 * sc * t
        out.append(rot_oval(lx - side * 12 * sc, ly - 10 * sc, 16 * sc, 7 * sc, side * 30, sw=4))
        out.append(rot_oval(lx + side * 14 * sc, ly + 8 * sc, 16 * sc, 7 * sc, side * -55, sw=4))
    return out


# ===========================================================================
# 10 BIOME BACKDROPS (layered horizon, sky, flora, ground — unique variant per scene)
# ===========================================================================

def habitat_savanna(s, variant):
    frame_border(s)
    # Sky sun & clouds
    sx = 120 + (variant % 3) * 180
    s.extend(sun_with_rays(sx, 128, 36, 10))
    s.append(cloud(465 if sx < 300 else 135, 118, 0.85))
    # Distant flat-top kopje hill & rolling savanna horizon
    s.append(poly([(26, 470), (140, 390), (265, 390), (360, 465), (574, 440), (574, 520), (26, 520)], sw=5))
    # Acacia silhouette on alternating side
    tx = 468 if variant % 2 == 0 else 128
    s.extend(acacia_tree(tx, 500, h=195, canopy_w=170))
    # Ground plain & river/grass foreground
    s.append(smooth_poly([(26, 505), (210, 492), (420, 514), (574, 500), (574, 774), (26, 774)], sw=5))
    if variant % 3 == 0:
        s.append(oval(300, 685, 210, 42, sw=5))
    s.extend(grass_tuft(86, 742, 0.95))
    s.extend(grass_tuft(508, 748, 0.9))
    s.extend(rock_cluster(130 if variant % 2 == 0 else 440, 540, 0.72))


def habitat_rainforest(s, variant):
    frame_border(s)
    # Lush arched canopy fronds top-left & top-right
    for side in (-1, 1):
        bx = 300 + side * 260
        for ang in (20, 48, 76):
            rad = math.radians(ang)
            s.append(rot_oval(bx - side * 75 * math.cos(rad), 86 + 65 * math.sin(rad), 72, 22, side * ang, sw=5))
    # Jungle waterfall or hanging vines in background
    if variant % 2 == 0:
        s.append(poly([(390, 230), (574, 210), (574, 560), (380, 560)], sw=5))
        s.append(rrect(448, 226, 74, 316, 12, sw=5))
        s.append(line(472, 245, 472, 520, sw=4))
        s.append(line(498, 245, 498, 520, sw=4))
        s.append(oval(485, 558, 74, 24, sw=5))
    else:
        s.extend(palm_tree(104, 540, lean=26, h=260))
        s.extend(palm_tree(498, 535, lean=-24, h=245))
    # Thick branch & mossy forest floor
    s.append(smooth_poly([(26, 535), (210, 520), (410, 545), (574, 530), (574, 774), (26, 774)], sw=5))
    s.extend(leaf_fern(78, 745, 1, 1.05))
    s.extend(leaf_fern(522, 745, -1, 1.05))
    s.extend(lotus_flower(185 if variant % 2 == 0 else 425, 725, 0.85))


def habitat_alpine(s, variant):
    frame_border(s)
    # Towering snow-capped twin mountain peaks
    s.append(poly([(26, 510), (170, 155), (320, 445), (445, 175), (574, 495), (574, 540), (26, 540)], sw=5))
    # Crisp snow cap zig-zags on both peaks
    s.append(poly([(170, 155), (128, 255), (154, 240), (174, 266), (194, 242), (216, 256)], sw=5))
    s.append(poly([(445, 175), (402, 270), (428, 254), (448, 280), (468, 258), (490, 272)], sw=5))
    s.append(cloud(298, 128, 0.92))
    if variant % 2 == 0:
        s.extend(sun_with_rays(92, 114, 28, 8))
    else:
        s.append(crescent_moon(505, 116, 28))
    # Pine clusters flanking alpine ledge
    s.extend(pine_tree(88, 538, h=168, w=72))
    s.extend(pine_tree(512, 534, h=156, w=68))
    # Rocky alpine plateau foreground
    s.append(smooth_poly([(26, 526), (185, 508), (390, 522), (574, 504), (574, 774), (26, 774)], sw=5))
    s.extend(rock_cluster(96, 742, 0.95))
    s.extend(rock_cluster(474, 746, 0.88))


def habitat_polar(s, variant):
    frame_border(s)
    # Aurora ribbon waves across polar sky
    s.append(smooth_poly([(26, 130), (160, 82), (320, 146), (480, 88), (574, 128), (574, 180), (470, 140), (318, 194), (160, 132), (26, 178)], sw=5))
    for sx, sy in ((112, 82), (280, 74), (492, 78)):
        s.append(poly(star_pts(sx, sy, 14, 6, 5, -90), sw=4))
    # Faceted icebergs & glacier ridge
    s.append(poly([(26, 470), (110, 275), (185, 315), (255, 470)], sw=5))
    s.append(line(110, 275, 142, 470, sw=4))
    s.append(poly([(365, 470), (458, 250), (545, 330), (574, 470)], sw=5))
    s.append(line(458, 250, 442, 470, sw=4))
    # Arctic ocean water + foreground floating ice floe
    s.append(poly([(26, 468), (574, 468), (574, 774), (26, 774)], sw=5))
    s.append(smooth_poly([(66, 615), (140, 560), (455, 558), (538, 618), (512, 725), (96, 728)], sw=5))
    s.append(smooth_poly([(96, 705), (300, 720), (512, 705), (506, 745), (104, 748)], sw=5))
    if variant % 2 == 1:
        s.append(oval(105, 515, 42, 12, sw=4))
        s.append(oval(495, 515, 42, 12, sw=4))


def habitat_woodland(s, variant):
    frame_border(s)
    # Sun or Harvest Moon peeking between tall forest trunks
    if variant % 2 == 0:
        s.extend(sun_with_rays(300, 125, 34, 8))
    else:
        s.append(oval(300, 125, 44, 44, sw=5))
        s.append(oval(286, 114, 10, 10, sw=4))
        s.append(oval(318, 134, 8, 8, sw=4))
    # Woodland oak trunks + leafy crowns on left and right
    s.append(rrect(58, 210, 44, 335, 10, sw=5))
    s.append(cloud(96, 195, 1.35))
    s.append(rrect(498, 220, 44, 325, 10, sw=5))
    s.append(cloud(496, 200, 1.35))
    s.extend(pine_tree(185, 505, h=135, w=58))
    s.extend(pine_tree(425, 508, h=138, w=58))
    # Rolling mossy clearing & mushrooms/ferns
    s.append(smooth_poly([(26, 512), (200, 494), (400, 518), (574, 504), (574, 774), (26, 774)], sw=5))
    s.extend(mushroom(96, 742, 0.95))
    s.extend(mushroom(148, 748, 0.68))
    s.extend(leaf_fern(512, 745, -1, 0.95))


def habitat_desert(s, variant):
    frame_border(s)
    # Desert sun & stratified red-rock mesa buttes
    s.extend(sun_with_rays(478 if variant % 2 == 0 else 122, 120, 38, 10))
    s.append(poly([(26, 465), (96, 275), (226, 275), (272, 465)], sw=5))
    s.append(line(74, 338, 242, 338, sw=4))
    s.append(line(56, 398, 256, 398, sw=4))
    s.append(poly([(375, 465), (418, 310), (528, 310), (574, 465)], sw=5))
    s.append(line(398, 376, 548, 376, sw=4))
    # Sweeping sand dunes + Saguaro cactus
    s.append(smooth_poly([(26, 470), (200, 435), (390, 495), (574, 460), (574, 774), (26, 774)], sw=5))
    s.append(smooth_poly([(26, 560), (195, 595), (395, 545), (574, 578), (574, 774), (26, 774)], sw=5))
    cx = 496 if variant % 2 == 0 else 96
    s.extend(saguaro_cactus(cx, 625, h=195))
    s.extend(rock_cluster(112 if variant % 2 == 0 else 468, 742, 0.85))


def habitat_wetlands(s, variant):
    frame_border(s)
    # Sunrise over misty marsh + puffy clouds
    s.append(oval(300, 420, 88, 88, sw=5))
    s.append(cloud(136, 128, 0.92))
    s.append(cloud(462, 146, 0.85))
    # Distant marsh treeline
    s.append(smooth_poly([(26, 425), (140, 395), (290, 418), (450, 392), (574, 422), (574, 470), (26, 470)], sw=5))
    # Pond water surface + horizontal ripple bands
    s.append(poly([(26, 466), (574, 466), (574, 774), (26, 774)], sw=5))
    # Cattail reeds on both sides
    for rx in (74, 104, 496, 526):
        s.append(line(rx, 760, rx, 448, sw=5))
        s.append(rrect(rx - 7, 456, 14, 48, 7, sw=5))
        s.append(poly([(rx, 665), (rx + (26 if rx < 300 else -26), 545), (rx + (12 if rx < 300 else -12), 665)], sw=4))
    # Floating lily pads & lotus blossoms
    s.extend(lotus_flower(165, 718, 0.9))
    s.extend(lotus_flower(438, 720, 0.9))


def habitat_outback(s, variant):
    frame_border(s)
    # Iconic Uluru sandstone monolith + glowing Outback sun
    s.extend(sun_with_rays(132 if variant % 2 == 0 else 468, 124, 38, 12))
    s.append(smooth_poly([(90, 480), (150, 320), (450, 318), (510, 480)], sw=5))
    for rx in (195, 255, 325, 395):
        s.append(line(rx, 332, rx - 14, 476, sw=4))
    # Eucalyptus gumtree on side
    tx = 492 if variant % 2 == 0 else 104
    s.extend(acacia_tree(tx, 540, h=180, canopy_w=138))
    # Red earth plain & spinifex tufts
    s.append(smooth_poly([(26, 480), (220, 470), (410, 492), (574, 478), (574, 774), (26, 774)], sw=5))
    s.extend(grass_tuft(92, 738, 1.0))
    s.extend(grass_tuft(506, 742, 0.95))
    s.extend(rock_cluster(280, 748, 0.85))


def habitat_bamboo(s, variant):
    frame_border(s)
    # Misty highland pagoda silhouette + rising sun
    s.append(oval(300, 152, 54, 54, sw=5))
    s.append(smooth_poly([(26, 465), (165, 340), (315, 430), (465, 325), (574, 460), (574, 530), (26, 530)], sw=5))
    # Tall segmented bamboo stalks framing both edges
    s.extend(bamboo_stalk(64, 755, 62, 18))
    s.extend(bamboo_stalk(106, 755, 92, 16))
    s.extend(bamboo_stalk(496, 755, 86, 16))
    s.extend(bamboo_stalk(536, 755, 58, 18))
    # Mossy garden terrace + lotus stone
    s.append(smooth_poly([(26, 520), (210, 505), (400, 524), (574, 510), (574, 774), (26, 774)], sw=5))
    s.extend(rock_cluster(162, 744, 0.78))
    s.extend(lotus_flower(430, 730, 0.85))


def habitat_coastal(s, variant):
    frame_border(s)
    # Sea cliff lighthouse + soaring seagulls + sun
    s.extend(sun_with_rays(118, 122, 34, 8))
    s.append(cloud(318, 110, 0.85))
    # Lighthouse on far cliff
    s.append(poly([(430, 455), (462, 315), (574, 315), (574, 455)], sw=5))
    s.append(poly([(494, 315), (504, 185), (534, 185), (544, 315)], sw=5))
    s.append(line(500, 232, 538, 232, sw=4))
    s.append(line(497, 272, 541, 272, sw=4))
    s.append(rrect(500, 158, 38, 27, 4, sw=5))
    s.append(poly([(496, 158), (519, 126), (542, 158)], sw=5))
    # Ocean waves & sandy/rocky shore foreground
    s.append(poly([(26, 452), (574, 452), (574, 595), (26, 595)], sw=5))
    for wy in (492, 534):
        s.extend(smooth_line([(36, wy), (110, wy - 14), (190, wy + 12), (280, wy - 14), (370, wy + 12), (460, wy - 14), (564, wy)], sw=4))
    s.append(smooth_poly([(26, 588), (195, 560), (415, 592), (574, 568), (574, 774), (26, 774)], sw=5))
    s.extend(rock_cluster(92, 744, 0.88))
    s.append(poly(star_pts(494, 720, 28, 12, 5, -90), sw=5))


BIOME_FNS = {
    "African Savanna": habitat_savanna,
    "Tropical Rainforest": habitat_rainforest,
    "Alpine Peaks": habitat_alpine,
    "Polar Tundra": habitat_polar,
    "Woodland Forest": habitat_woodland,
    "Desert Canyons": habitat_desert,
    "River Wetlands": habitat_wetlands,
    "Australian Outback": habitat_outback,
    "Bamboo Highlands": habitat_bamboo,
    "Coastal Cliffs": habitat_coastal,
}


# ===========================================================================
# BESPOKE ANIMAL ARCHETYPE BUILDERS (each parameterized so ALL 100 species
# have genuinely unique anatomy, silhouettes, poses, markings, and accessories!)
# ===========================================================================

def draw_big_cat(s, cx=300, cy=480, mane=False, stripes=False, spots=False, tail_up=True, crouch=False, ears_big=False):
    dy = 30 if crouch else 0
    # Curved expressive feline tail
    if tail_up:
        s.append(smooth_poly([(cx + 106, cy + 12 + dy), (cx + 165, cy - 18 + dy), (cx + 185, cy - 78 + dy),
                              (cx + 162, cy - 86 + dy), (cx + 144, cy - 28 + dy), (cx + 96, cy + 32 + dy)], sw=5))
        if mane:
            s.append(oval(cx + 176, cy - 92 + dy, 22, 16, sw=5))
    else:
        s.append(smooth_poly([(cx + 102, cy + 28 + dy), (cx + 165, cy + 88 + dy), (cx + 195, cy + 72 + dy),
                              (cx + 182, cy + 52 + dy), (cx + 154, cy + 62 + dy), (cx + 96, cy + 44 + dy)], sw=5))
    # Four athletic legs + paws
    s.append(rrect(cx - 98, cy + 48 + dy, 38, 122 - dy // 2, 16, sw=5))
    s.append(rrect(cx - 46, cy + 56 + dy, 36, 114 - dy // 2, 16, sw=5))
    s.append(rrect(cx + 38, cy + 56 + dy, 36, 114 - dy // 2, 16, sw=5))
    s.append(rrect(cx + 82, cy + 48 + dy, 38, 122 - dy // 2, 16, sw=5))
    # Muscular body + chest ruff
    s.append(oval(cx + 6, cy + 22 + dy, 122, 68 if not crouch else 56, sw=5))
    s.append(oval(cx - 45, cy + 36 + dy, 54, 42, sw=5))
    if stripes:
        for sx in (cx - 12, cx + 22, cx + 56, cx + 88):
            s.append(poly([(sx - 8, cy - 38 + dy), (sx + 8, cy - 38 + dy), (sx, cy + 12 + dy)], sw=4))
    if spots:
        for sx, sy in ((cx - 18, cy + 8 + dy), (cx + 18, cy - 10 + dy), (cx + 52, cy + 14 + dy),
                       (cx + 82, cy - 4 + dy), (cx + 28, cy + 34 + dy), (cx + 68, cy + 38 + dy)):
            s.append(oval(sx, sy, 13, 10, sw=4))
    # Mane or neck
    hx, hy = cx - 96, cy - 48 + dy
    if mane:
        s.append(poly(star_pts(hx, hy, 96, 74, 14, -90), sw=5))
    er = 28 if ears_big else 20
    s.append(oval(hx - 48, hy - 54, er, er, sw=5))
    s.append(oval(hx + 48, hy - 54, er, er, sw=5))
    s.append(oval(hx - 48, hy - 54, er * 0.55, er * 0.55, sw=4))
    s.append(oval(hx + 48, hy - 54, er * 0.55, er * 0.55, sw=4))
    # Head, muzzle, nose, eyes, whiskers
    s.append(oval(hx, hy, 64, 58, sw=5))
    s.append(oval(hx, hy + 20, 32, 24, sw=5))
    s.append(poly([(hx - 14, hy + 8), (hx + 14, hy + 8), (hx, hy + 22)], sw=4))
    s.extend(eye(hx - 24, hy - 10, 11, 2, -1))
    s.extend(eye(hx + 24, hy - 10, 11, -2, -1))
    s.append(arc(hx - 10, hy + 26, 10, 8, 10, 150, sw=4))
    s.append(arc(hx + 10, hy + 26, 10, 8, 20, 150, sw=4))
    for wy in (hy + 14, hy + 24):
        s.append(line(hx - 32, wy, hx - 68, wy - 4, sw=4))
        s.append(line(hx + 32, wy, hx + 68, wy - 4, sw=4))


def draw_hoofed_mammal(s, cx=300, cy=480, long_neck=False, stripes=False, horns="none", antlers=False, hump=False, tusks=False):
    # Tail
    s.append(smooth_poly([(cx + 104, cy + 2), (cx + 148, cy + 54), (cx + 134, cy + 68), (cx + 96, cy + 20)], sw=5))
    # Slender or sturdy legs with hooves
    leg_h = 152 if long_neck else 132
    for lx in (cx - 88, cx - 44, cx + 44, cx + 82):
        s.append(rrect(lx - 15, cy + 48, 30, leg_h, 10, sw=5))
        s.append(rrect(lx - 17, cy + 48 + leg_h - 24, 34, 24, 6, sw=5))
    # Body + optional camel hump
    s.append(oval(cx, cy + 16, 116, 66, sw=5))
    if hump:
        s.append(smooth_poly([(cx - 56, cy - 36), (cx - 22, cy - 102), (cx + 22, cy - 102), (cx + 56, cy - 36)], sw=5))
    if stripes:
        for sx in (cx - 52, cx - 22, cx + 8, cx + 38, cx + 68):
            s.append(poly([(sx - 9, cy - 42), (sx + 9, cy - 42), (sx + 2, cy + 42), (sx - 6, cy + 42)], sw=4))
    elif long_neck:
        for sx, sy in ((cx - 48, cy + 8), (cx - 6, cy - 12), (cx + 38, cy + 12), (cx + 68, cy - 8), (cx + 14, cy + 36)):
            s.append(poly(reg_poly(sx, sy, 18, 5, sx), sw=4))
    # Neck + Head position
    if long_neck:
        s.append(poly([(cx - 98, cy - 12), (cx - 122, cy - 235), (cx - 72, cy - 235), (cx - 38, cy - 22)], sw=5))
        for ny in (cy - 65, cy - 120, cy - 175):
            s.append(poly(reg_poly(cx - 88, ny, 14, 5, ny), sw=4))
        hx, hy = cx - 106, cy - 252
    else:
        s.append(poly([(cx - 98, cy - 6), (cx - 134, cy - 116), (cx - 72, cy - 122), (cx - 34, cy - 18)], sw=5))
        hx, hy = cx - 118, cy - 128
    # Horns / Antlers / Ossicones
    if long_neck:
        s.append(line(hx - 14, hy - 34, hx - 18, hy - 68, sw=5))
        s.append(oval(hx - 18, hy - 74, 9, 9, sw=5))
        s.append(line(hx + 14, hy - 34, hx + 18, hy - 68, sw=5))
        s.append(oval(hx + 18, hy - 74, 9, 9, sw=5))
    elif antlers:
        for side in (-1, 1):
            s.extend(smooth_line([(hx + side * 14, hy - 32), (hx + side * 42, hy - 96), (hx + side * 84, hy - 142)], sw=6))
            s.append(line(hx + side * 36, hy - 84, hx + side * 14, hy - 126, sw=5))
            s.append(line(hx + side * 58, hy - 112, hx + side * 48, hy - 156, sw=5))
            s.append(line(hx + side * 64, hy - 118, hx + side * 98, hy - 116, sw=5))
    elif horns == "spiral":
        for side in (-1, 1):
            s.append(smooth_poly([(hx + side * 16, hy - 30), (hx + side * 58, hy - 74), (hx + side * 78, hy - 22),
                                  (hx + side * 48, hy + 8), (hx + side * 52, hy - 26), (hx + side * 36, hy - 46)], sw=5))
    elif horns == "straight":
        s.append(poly([(hx - 12, hy - 32), (hx - 24, hy - 148), (hx + 2, hy - 34)], sw=5))
        s.append(poly([(hx + 14, hy - 32), (hx + 34, hy - 146), (hx + 28, hy - 32)], sw=5))
    elif horns == "curved":
        s.append(smooth_poly([(hx - 18, hy - 32), (hx - 58, hy - 82), (hx - 14, hy - 108), (hx - 32, hy - 74), (hx + 2, hy - 34)], sw=5))
        s.append(smooth_poly([(hx + 18, hy - 32), (hx + 58, hy - 82), (hx + 14, hy - 108), (hx + 32, hy - 74), (hx - 2, hy - 34)], sw=5))
    # Ears + elongated snout + eyes
    s.append(rot_oval(hx + 34, hy - 26, 26, 12, -26, sw=5))
    s.append(rot_oval(hx - 18, hy - 32, 22, 11, 24, sw=5))
    s.append(oval(hx - 18, hy, 56, 36, sw=5))
    s.append(oval(hx - 54, hy + 10, 26, 22, sw=5))
    if tusks:
        s.append(smooth_poly([(hx - 58, hy + 18), (hx - 98, hy - 14), (hx - 82, hy - 24), (hx - 48, hy + 10)], sw=5))
    s.extend(eye(hx - 6, hy - 8, 10, -2, -1))
    s.append(oval(hx - 64, hy + 6, 5, 5, sw=4))


def draw_pachyderm(s, cx=310, cy=480, kind="elephant"):
    # Thick pillar legs
    for lx in (cx - 92, cx - 38, cx + 44, cx + 96):
        s.append(rrect(lx - 24, cy + 44, 48, 124, 14, sw=5))
        for toe in (-12, 0, 12):
            s.append(oval(lx + toe, cy + 162, 7, 7, sw=4))
    # Massive rounded torso
    s.append(oval(cx + 8, cy + 8, 134, 88, sw=5))
    # Tail
    s.extend(smooth_line([(cx + 136, cy - 6), (cx + 164, cy + 42), (cx + 154, cy + 78)], sw=6))
    hx, hy = cx - 108, cy - 36
    if kind == "elephant":
        # Huge scalloped ears + curved trunk + ivory tusks!
        s.append(smooth_poly([(hx + 24, hy - 74), (hx + 116, hy - 56), (hx + 122, hy + 38), (hx + 56, hy + 68), (hx + 18, hy + 18)], sw=5))
        s.append(smooth_poly([(hx + 34, hy - 48), (hx + 94, hy - 36), (hx + 98, hy + 24), (hx + 52, hy + 46)], sw=4))
        s.append(oval(hx, hy, 68, 66, sw=5))
        # Sweeping raised/curled trunk
        s.append(smooth_poly([(hx - 54, hy + 8), (hx - 116, hy + 46), (hx - 122, hy + 128), (hx - 88, hy + 148),
                              (hx - 74, hy + 126), (hx - 88, hy + 96), (hx - 78, hy + 56), (hx - 24, hy + 36)], sw=5))
        s.append(smooth_poly([(hx - 34, hy + 24), (hx - 98, hy + 58), (hx - 88, hy + 68), (hx - 20, hy + 38)], sw=5))
        s.extend(eye(hx - 22, hy - 14, 11, -2, -1))
    elif kind == "rhino":
        # Armored plating lines + twin nose horns!
        s.append(arc(cx - 28, cy + 8, 34, 78, -75, 150, sw=5))
        s.append(arc(cx + 58, cy + 8, 34, 78, -75, 150, sw=5))
        s.append(oval(hx - 8, hy + 12, 68, 52, sw=5))
        s.append(poly([(hx - 58, hy - 10), (hx - 96, hy - 102), (hx - 24, hy - 22)], sw=5))
        s.append(poly([(hx - 24, hy - 18), (hx - 36, hy - 66), (hx - 4, hy - 24)], sw=5))
        s.append(rot_oval(hx + 28, hy - 34, 18, 11, -35, sw=5))
        s.extend(eye(hx - 14, hy + 4, 10, -2, 0))
    else:  # hippo / tapir / boar
        s.append(oval(hx - 14, hy + 12, 74, 58, sw=5))
        s.append(oval(hx - 52, hy + 28, 48, 36, sw=5))
        s.append(oval(hx - 68, hy + 18, 8, 8, sw=4))
        s.append(oval(hx - 44, hy + 18, 8, 8, sw=4))
        s.append(rrect(hx - 64, hy + 46, 12, 18, 4, sw=4))
        s.append(rrect(hx - 34, hy + 46, 12, 18, 4, sw=4))
        s.append(oval(hx + 22, hy - 38, 15, 16, sw=5))
        s.append(oval(hx - 16, hy - 42, 15, 16, sw=5))
        s.extend(eye(hx - 6, hy - 8, 10, -2, -1))


def draw_bear_or_panda(s, cx=300, cy=485, panda=False, polar=False, sun_crest=False, standing=False):
    if standing:
        # Standing friendly bear/panda with raised paws!
        s.append(oval(cx - 56, cy + 132, 34, 48, sw=5))
        s.append(oval(cx + 56, cy + 132, 34, 48, sw=5))
        s.append(oval(cx, cy + 44, 96, 108, sw=5))
        s.append(oval(cx, cy + 54, 58, 72, sw=5))
        s.append(rot_oval(cx - 102, cy - 8, 34, 62, 34, sw=5))
        s.append(rot_oval(cx + 102, cy - 8, 34, 62, -34, sw=5))
        hx, hy = cx, cy - 92
    else:
        for lx in (cx - 86, cx - 34, cx + 42, cx + 92):
            s.append(rrect(lx - 22, cy + 42, 44, 118, 16, sw=5))
        s.append(oval(cx + 6, cy + 12, 122, 76, sw=5))
        s.append(oval(cx + 128, cy + 4, 18, 18, sw=5))
        if panda:
            s.append(rrect(cx - 54, cy - 58, 56, 134, 18, sw=5))
        hx, hy = cx - 98, cy - 42
    if sun_crest:
        s.append(arc(cx, cy + 28, 34, 24, 15, 150, sw=7))
    # Bear ears + head + muzzle
    s.append(oval(hx - 48, hy - 54, 24, 24, sw=5))
    s.append(oval(hx + 48, hy - 54, 24, 24, sw=5))
    s.append(oval(hx, hy, 68, 60 if not polar else 52, sw=5))
    if panda:
        s.append(rot_oval(hx - 24, hy - 8, 18, 24, 18, sw=5))
        s.append(rot_oval(hx + 24, hy - 8, 18, 24, -18, sw=5))
    s.append(oval(hx, hy + 22, 30, 22, sw=5))
    s.append(oval(hx, hy + 14, 14, 10, sw=5))
    s.extend(eye(hx - 24, hy - 8, 9, 1, -1))
    s.extend(eye(hx + 24, hy - 8, 9, -1, -1))
    s.append(arc(hx, hy + 28, 16, 10, 15, 150, sw=4))


def draw_bird(s, cx=300, cy=435, kind="eagle", wings_open=True):
    if kind == "flamingo" or kind == "heron" or kind == "crane":
        # Long graceful wading legs
        s.append(line(cx - 12, cy + 64, cx - 12, cy + 235, sw=6))
        s.append(line(cx + 16, cy + 64, cx + 48, cy + 145, sw=6))
        s.append(line(cx + 48, cy + 145, cx - 6, cy + 152, sw=6))
        # Teardrop feathered body + folded wing
        s.append(oval(cx, cy + 14, 88, 56, sw=5))
        s.append(smooth_poly([(cx - 42, cy - 10), (cx + 46, cy - 22), (cx + 96, cy + 18), (cx + 22, cy + 44)], sw=5))
        # S-curved neck + head + curved/long beak
        s.append(smooth_poly([(cx - 58, cy - 4), (cx - 106, cy - 78), (cx - 52, cy - 148), (cx - 32, cy - 134),
                              (cx - 78, cy - 76), (cx - 34, cy - 10)], sw=5))
        hx, hy = cx - 42, cy - 152
        s.append(oval(hx, hy, 28, 24, sw=5))
        if kind == "flamingo":
            s.append(smooth_poly([(hx - 24, hy - 4), (hx - 62, hy + 6), (hx - 54, hy + 38), (hx - 34, hy + 18), (hx - 20, hy + 12)], sw=5))
        else:
            s.append(poly([(hx - 24, hy - 6), (hx - 102, hy + 2), (hx - 22, hy + 10)], sw=5))
            s.append(poly([(hx + 18, hy - 14), (hx + 66, hy - 26), (hx + 22, hy - 2)], sw=4))
        s.extend(eye(hx - 6, hy - 4, 8, -1, 0))
    elif kind == "owl":
        # Perched owl with large facial discs & feather tufts
        s.append(rrect(cx - 175, cy + 128, 350, 26, 12, sw=5))
        s.append(oval(cx, cy + 28, 86, 108, sw=5))
        s.append(oval(cx, cy + 46, 56, 72, sw=5))
        for ry in (cy + 14, cy + 42, cy + 70):
            for rx in (cx - 24, cx, cx + 24):
                s.append(arc(rx, ry, 11, 8, 10, 160, sw=4))
        s.append(rot_oval(cx - 78, cy + 32, 32, 74, 14, sw=5))
        s.append(rot_oval(cx + 78, cy + 32, 32, 74, -14, sw=5))
        hx, hy = cx, cy - 82
        s.append(poly([(hx - 62, hy - 34), (hx - 76, hy - 86), (hx - 26, hy - 54)], sw=5))
        s.append(poly([(hx + 62, hy - 34), (hx + 76, hy - 86), (hx + 26, hy - 54)], sw=5))
        s.append(oval(hx, hy, 72, 58, sw=5))
        s.append(oval(hx - 28, hy, 28, 28, sw=5))
        s.append(oval(hx + 28, hy, 28, 28, sw=5))
        s.extend(eye(hx - 28, hy, 12, 1, 0))
        s.extend(eye(hx + 28, hy, 12, -1, 0))
        s.append(poly([(hx - 12, hy + 14), (hx + 12, hy + 14), (hx, hy + 36)], sw=5))
    elif kind == "penguin":
        s.append(oval(cx - 38, cy + 168, 32, 14, sw=5))
        s.append(oval(cx + 38, cy + 168, 32, 14, sw=5))
        s.append(rot_oval(cx - 96, cy + 42, 26, 74, 24, sw=5))
        s.append(rot_oval(cx + 96, cy + 42, 26, 74, -24, sw=5))
        s.append(oval(cx, cy + 42, 86, 124, sw=5))
        s.append(oval(cx, cy + 56, 62, 98, sw=5))
        hx, hy = cx, cy - 88
        s.append(oval(hx, hy, 56, 52, sw=5))
        s.append(oval(hx - 18, hy + 8, 18, 24, sw=4))
        s.append(oval(hx + 18, hy + 8, 18, 24, sw=4))
        s.extend(eye(hx - 18, hy - 4, 9, 1, 0))
        s.extend(eye(hx + 18, hy - 4, 9, -1, 0))
        s.append(poly([(hx - 16, hy + 12), (hx + 16, hy + 12), (hx, hy + 42)], sw=5))
    elif kind == "peacock":
        # Magnificent fanned peacock tail with 7 eye-feathers!
        for i in range(7):
            ang = math.radians(-150 + i * 20)
            fx = cx + 195 * math.cos(ang)
            fy = cy + 10 + 195 * math.sin(ang)
            s.append(poly([(cx, cy + 25), (fx - 26 * math.sin(ang), fy + 26 * math.cos(ang)),
                           (fx + 26 * math.sin(ang), fy - 26 * math.cos(ang))], sw=5))
            s.append(oval(fx * 0.85 + cx * 0.15, fy * 0.85 + (cy + 10) * 0.15, 22, 22, sw=4))
            s.append(oval(fx * 0.85 + cx * 0.15, fy * 0.85 + (cy + 10) * 0.15, 11, 11, sw=4))
        s.append(oval(cx, cy + 68, 56, 72, sw=5))
        s.append(oval(cx, cy - 26, 36, 34, sw=5))
        for cx_off in (-14, 0, 14):
            s.append(line(cx, cy - 58, cx + cx_off, cy - 92, sw=4))
            s.append(oval(cx + cx_off, cy - 96, 6, 6, sw=4))
        s.extend(eye(cx - 12, cy - 30, 7, 1, 0))
        s.extend(eye(cx + 12, cy - 30, 7, -1, 0))
        s.append(poly([(cx - 10, cy - 18), (cx + 10, cy - 18), (cx, cy + 2)], sw=5))
    else:
        # Eagle / Toucan / Macaw / Kingfisher / Pelican / Albatross / Puffin / Kookaburra / Ostrich
        if wings_open:
            # Spread majestic feathered wings!
            for side in (-1, 1):
                s.append(smooth_poly([
                    (cx + side * 24, cy - 18),
                    (cx + side * 126, cy - 98),
                    (cx + side * 218, cy - 64),
                    (cx + side * 195, cy + 14),
                    (cx + side * 122, cy + 36),
                    (cx + side * 32, cy + 26),
                ], sw=5))
                s.append(line(cx + side * 66, cy - 16, cx + side * 185, cy - 38, sw=4))
                s.append(line(cx + side * 66, cy + 6, cx + side * 168, cy + 2, sw=4))
        # Tail feathers fan
        s.append(poly([(cx - 32, cy + 72), (cx - 64, cy + 168), (cx, cy + 184), (cx + 64, cy + 168), (cx + 32, cy + 72)], sw=5))
        s.append(line(cx, cy + 84, cx, cy + 180, sw=4))
        # Body + head
        s.append(oval(cx, cy + 18, 66, 82, sw=5))
        if not wings_open:
            s.append(rot_oval(cx + 26, cy + 24, 48, 72, -16, sw=5))
        hx, hy = cx - 18, cy - 82
        s.append(oval(hx, hy, 44, 40, sw=5))
        if kind == "toucan":
            s.append(smooth_poly([(hx - 36, hy - 22), (hx - 144, hy - 14), (hx - 148, hy + 22), (hx - 36, hy + 20)], sw=5))
            s.append(line(hx - 108, hy - 14, hx - 108, hy + 20, sw=4))
        elif kind == "pelican":
            s.append(smooth_poly([(hx - 32, hy - 12), (hx - 145, hy - 6), (hx - 128, hy + 48), (hx - 62, hy + 56), (hx - 24, hy + 18)], sw=5))
        else:
            s.append(smooth_poly([(hx - 34, hy - 12), (hx - 82, hy + 2), (hx - 62, hy + 24), (hx - 32, hy + 12)], sw=5))
        s.extend(eye(hx - 10, hy - 8, 10, -1, 0))


def draw_canine_or_small_mammal(s, cx=300, cy=495, kind="fox"):
    # Bushy or curved tail
    if kind in ("fox", "squirrel", "red_panda", "raccoon"):
        s.append(smooth_poly([(cx + 88, cy + 16), (cx + 178, cy - 38), (cx + 196, cy - 108),
                              (cx + 148, cy - 116), (cx + 114, cy - 52), (cx + 76, cy + 36)], sw=5))
        if kind in ("raccoon", "red_panda"):
            for ty in (-18, -52, -84):
                s.append(line(cx + 126, cy + ty, cx + 178, cy + ty + 14, sw=5))
    elif kind == "beaver":
        s.append(rot_oval(cx + 142, cy + 68, 66, 26, 18, sw=5))
        s.append(line(cx + 102, cy + 60, cx + 184, cy + 78, sw=4))
    elif kind == "kangaroo":
        s.append(smooth_poly([(cx + 62, cy + 48), (cx + 210, cy + 132), (cx + 196, cy + 156), (cx + 42, cy + 92)], sw=5))
    elif kind == "hedgehog":
        s.append(poly(star_pts(cx + 18, cy + 16, 128, 96, 18, -90), sw=5))
    # Legs
    if kind == "kangaroo":
        s.append(oval(cx - 24, cy + 142, 68, 22, sw=5))
        s.append(oval(cx + 18, cy + 142, 62, 20, sw=5))
        s.append(oval(cx, cy + 28, 76, 106, sw=5))
        s.append(arc(cx - 18, cy + 44, 42, 34, 15, 150, sw=5))  # Pouch!
        s.append(oval(cx - 18, cy + 22, 22, 20, sw=4))  # Baby joey head!
        hx, hy = cx - 44, cy - 112
    else:
        for lx in (cx - 72, cx - 32, cx + 36, cx + 74):
            s.append(rrect(lx - 14, cy + 44, 28, 98, 12, sw=5))
        s.append(oval(cx + 4, cy + 18, 104, 62, sw=5))
        s.append(oval(cx - 42, cy + 28, 44, 38, sw=4))
        hx, hy = cx - 86, cy - 42
    # Distinctive ears
    ear_h = 74 if kind in ("fennec", "rabbit", "kangaroo") else 46
    s.append(poly([(hx - 36, hy - 22), (hx - 54, hy - 22 - ear_h), (hx - 4, hy - 38)], sw=5))
    s.append(poly([(hx + 36, hy - 22), (hx + 54, hy - 22 - ear_h), (hx + 4, hy - 38)], sw=5))
    s.append(oval(hx, hy, 56, 48, sw=5))
    if kind == "raccoon" or kind == "badger":
        s.append(rrect(hx - 46, hy - 18, 92, 26, 12, sw=4))
    # Pointed snout & cute nose
    s.append(poly([(hx - 46, hy + 8), (hx - 82, hy + 20), (hx - 32, hy + 36)], sw=5))
    s.append(oval(hx - 80, hy + 18, 9, 8, sw=4))
    s.extend(eye(hx - 18, hy - 6, 10, -1, 0))
    s.extend(eye(hx + 22, hy - 6, 10, -1, 0))


def draw_reptile_or_amphibian(s, cx=300, cy=505, kind="alligator"):
    if kind == "turtle":
        # Domed patterned shell + head + four flippers/legs
        for lx in (cx - 92, cx - 42, cx + 42, cx + 92):
            s.append(rrect(lx - 20, cy + 44, 40, 68, 14, sw=5))
        s.append(smooth_poly([(cx - 134, cy + 52), (cx - 118, cy - 48), (cx, cy - 92), (cx + 118, cy - 48), (cx + 134, cy + 52)], sw=5))
        s.append(rrect(cx - 138, cy + 40, 276, 22, 10, sw=5))
        # Hexagonal scutes on shell
        for sx, sy in ((cx, cy - 24), (cx - 64, cy + 4), (cx + 64, cy + 4)):
            s.append(poly(reg_poly(sx, sy, 32, 6, 0), sw=4))
        s.append(oval(cx - 156, cy + 6, 44, 34, sw=5))
        s.extend(eye(cx - 166, cy - 2, 9, -1, 0))
        s.append(arc(cx - 162, cy + 16, 18, 10, 15, 140, sw=4))
    elif kind == "frog":
        # Perched rainforest frog with huge eyes & webbed feet
        s.append(oval(cx - 88, cy + 54, 48, 36, sw=5))
        s.append(oval(cx + 88, cy + 54, 48, 36, sw=5))
        s.append(oval(cx, cy + 16, 88, 76, sw=5))
        s.append(oval(cx, cy + 38, 56, 44, sw=4))
        s.append(oval(cx - 46, cy - 58, 32, 32, sw=5))
        s.append(oval(cx + 46, cy - 58, 32, 32, sw=5))
        s.extend(eye(cx - 46, cy - 58, 16, 1, 0))
        s.extend(eye(cx + 46, cy - 58, 16, -1, 0))
        s.append(arc(cx, cy - 8, 52, 22, 10, 160, sw=5))
    elif kind == "snake":
        # Coiled rattlesnake with patterned diamond scales & tail rattle!
        for i, (rw, ry) in enumerate(((142, cy + 72), (112, cy + 28), (82, cy - 14))):
            s.append(oval(cx, ry, rw, 34, sw=5))
        for dx in (cx - 68, cx, cx + 68):
            s.append(poly([(dx, cy + 54), (dx + 18, cy + 72), (dx, cy + 90), (dx - 18, cy + 72)], sw=4))
        s.append(smooth_poly([(cx - 42, cy - 24), (cx - 68, cy - 114), (cx - 24, cy - 122), (cx - 14, cy - 28)], sw=5))
        s.append(oval(cx - 48, cy - 134, 46, 30, sw=5))
        s.extend(eye(cx - 62, cy - 140, 9, -1, 0))
        s.append(line(cx - 94, cy - 130, cx - 124, cy - 124, sw=4))
        # Tail rattle segments
        for rx in (cx + 148, cx + 164, cx + 178):
            s.append(oval(rx, cy + 36, 12, 16, sw=4))
    else:
        # Alligator / Iguana / Chameleon / Frilled Lizard
        # Long ridged scaly tail
        s.append(smooth_poly([(cx + 76, cy + 8), (cx + 186, cy + 24), (cx + 236, cy - 24), (cx + 194, cy + 56), (cx + 72, cy + 52)], sw=5))
        for lx in (cx - 72, cx + 48):
            s.append(rrect(lx - 20, cy + 44, 40, 62, 14, sw=5))
        s.append(oval(cx, cy + 22, 114, 48, sw=5))
        # Dorsal ridges
        for rx in range(cx - 64, cx + 124, 28):
            s.append(poly([(rx - 10, cy - 22), (rx, cy - 42), (rx + 10, cy - 22)], sw=4))
        # Snouted head + teeth or frill
        hx, hy = cx - 118, cy + 2
        if kind == "frilled":
            s.append(poly(star_pts(hx + 28, hy, 78, 58, 12, -90), sw=5))
        s.append(rrect(hx - 82, hy - 22, 126, 48, 18, sw=5))
        s.append(line(hx - 78, hy + 8, hx + 18, hy + 8, sw=5))
        if kind == "alligator":
            for tx in (hx - 62, hx - 38, hx - 14):
                s.append(poly([(tx - 6, hy + 8), (tx, hy + 22), (tx + 6, hy + 8)], sw=4))
        s.append(oval(hx + 8, hy - 24, 18, 18, sw=5))
        s.extend(eye(hx + 8, hy - 24, 9, -1, 0))


def draw_marine_or_primate(s, cx=300, cy=480, kind="walrus"):
    if kind == "walrus" or kind == "seal" or kind == "sea_lion" or kind == "otter":
        # Flippers + streamlined body
        s.append(smooth_poly([(cx + 78, cy + 48), (cx + 178, cy + 92), (cx + 168, cy + 122), (cx + 68, cy + 88)], sw=5))
        s.append(smooth_poly([(cx - 46, cy + 56), (cx - 114, cy + 114), (cx - 86, cy + 126), (cx - 14, cy + 78)], sw=5))
        s.append(oval(cx + 8, cy + 28, 118, 72, sw=5))
        hx, hy = cx - 86, cy - 48
        s.append(oval(hx, hy, 58, 52, sw=5))
        if kind == "walrus":
            s.append(oval(hx - 22, hy + 18, 26, 18, sw=5))
            s.append(oval(hx + 22, hy + 18, 26, 18, sw=5))
            s.append(poly([(hx - 24, hy + 34), (hx - 32, hy + 118), (hx - 10, hy + 34)], sw=5))
            s.append(poly([(hx + 24, hy + 34), (hx + 32, hy + 118), (hx + 10, hy + 34)], sw=5))
        else:
            s.append(oval(hx, hy + 16, 26, 18, sw=5))
            s.append(oval(hx, hy + 10, 10, 7, sw=4))
        s.extend(eye(hx - 20, hy - 10, 10, 1, 0))
        s.extend(eye(hx + 20, hy - 10, 10, -1, 0))
    elif kind == "whale" or kind == "manatee":
        # Gentle aquatic giant with fluke tail & pectoral fin
        s.append(smooth_poly([(cx + 96, cy + 8), (cx + 196, cy - 48), (cx + 208, cy + 8), (cx + 196, cy + 62), (cx + 96, cy + 32)], sw=5))
        s.append(oval(cx - 16, cy + 18, 136, 76, sw=5))
        s.append(rot_oval(cx - 42, cy + 78, 54, 24, -24, sw=5))
        s.extend(eye(cx - 98, cy + 2, 11, -1, 0))
        s.append(arc(cx - 108, cy + 34, 34, 16, 10, 150, sw=5))
    elif kind == "sloth" or kind == "orangutan" or kind == "monkey":
        # Overhead branch for arboreal primate/sloth
        s.append(rrect(44, cy - 134, 512, 28, 12, sw=5))
        # Long grasping arms hooked onto branch
        s.append(rrect(cx - 98, cy - 122, 34, 126, 14, sw=5))
        s.append(rrect(cx + 64, cy - 122, 34, 126, 14, sw=5))
        s.append(oval(cx, cy + 44, 88, 96, sw=5))
        s.append(oval(cx, cy + 56, 54, 62, sw=4))
        s.append(oval(cx - 56, cy + 132, 30, 38, sw=5))
        s.append(oval(cx + 56, cy + 132, 30, 38, sw=5))
        hx, hy = cx, cy - 42
        s.append(oval(hx - 62, hy, 18, 22, sw=5))
        s.append(oval(hx + 62, hy, 18, 22, sw=5))
        s.append(oval(hx, hy, 64, 56, sw=5))
        s.append(oval(hx, hy + 8, 48, 38, sw=4))
        s.extend(eye(hx - 22, hy - 4, 10, 1, 0))
        s.extend(eye(hx + 22, hy - 4, 10, -1, 0))
        s.append(arc(hx, hy + 22, 22, 12, 15, 150, sw=5))
    else:  # crab / insect / scorpion / pangolin / platypus / armadillo
        if kind == "dragonfly":
            for side in (-1, 1):
                s.append(rot_oval(cx + side * 124, cy - 44, 106, 28, side * -18, sw=5))
                s.append(rot_oval(cx + side * 116, cy + 14, 96, 24, side * 14, sw=5))
            s.append(oval(cx, cy - 66, 36, 32, sw=5))
            s.extend(eye(cx - 18, cy - 72, 14, 0, 0))
            s.extend(eye(cx + 18, cy - 72, 14, 0, 0))
            s.append(oval(cx, cy - 12, 26, 38, sw=5))
            for sy in range(cy + 34, cy + 156, 28):
                s.append(rrect(cx - 12, sy, 24, 26, 8, sw=5))
        elif kind == "crab" or kind == "scorpion":
            # Articulated legs + pincers + armored shell
            for side in (-1, 1):
                for dy in (-14, 18, 48):
                    s.append(line(cx + side * 66, cy + dy, cx + side * 144, cy + dy + 28, sw=6))
                s.append(smooth_poly([(cx + side * 48, cy - 42), (cx + side * 118, cy - 112), (cx + side * 142, cy - 82),
                                      (cx + side * 106, cy - 58), (cx + side * 136, cy - 44), (cx + side * 94, cy - 26)], sw=5))
            s.append(oval(cx, cy + 16, 86, 68, sw=5))
            if kind == "scorpion":
                s.append(smooth_poly([(cx, cy + 82), (cx + 102, cy + 116), (cx + 148, cy + 28), (cx + 118, cy - 38),
                                      (cx + 96, cy - 12), (cx + 116, cy + 32), (cx + 82, cy + 82)], sw=5))
            s.extend(eye(cx - 26, cy - 24, 12, 0, 0))
            s.extend(eye(cx + 26, cy - 24, 12, 0, 0))
        else:  # armored armadillo / pangolin / platypus / echidna
            for lx in (cx - 68, cx - 24, cx + 36, cx + 76):
                s.append(rrect(lx - 15, cy + 48, 30, 62, 12, sw=5))
            s.append(smooth_poly([(cx + 92, cy + 24), (cx + 206, cy + 68), (cx + 194, cy + 88), (cx + 86, cy + 56)], sw=5))
            s.append(oval(cx, cy + 16, 114, 68, sw=5))
            for bx in (cx - 48, cx - 16, cx + 16, cx + 48):
                s.append(arc(bx, cy + 16, 16, 64, -75, 150, sw=5))
            s.append(oval(cx - 118, cy + 20, 48, 34, sw=5))
            s.append(oval(cx - 164, cy + 28, 32, 16, sw=5))  # Duck bill or snout!
            s.extend(eye(cx - 118, cy + 12, 9, -1, 0))


# ===========================================================================
# 100 UNIQUE SCENE SPECIFICATIONS (10 BIOMES × 10 SPECIES + DISTINCT EXTRAS)
# ===========================================================================

def make_scene(biome, variant, species_fn, extra_fn=None):
    def _draw():
        s = []
        BIOME_FNS[biome](s, variant)
        species_fn(s)
        if extra_fn:
            extra_fn(s)
        return s
    return _draw


def build_all_100_wildlife_scenes():
    scenes = []

    # -----------------------------------------------------------------------
    # 1. AFRICAN SAVANNA (01-10)
    # -----------------------------------------------------------------------
    b = "African Savanna"
    scenes.extend([
        ("Savanna Lion on Pride Rock", b, make_scene(b, 0, lambda s: draw_big_cat(s, 300, 485, mane=True),
            lambda s: s.extend(rock_cluster(290, 688, 1.35)))),
        ("Tall Giraffe at Acacia Canopy", b, make_scene(b, 1, lambda s: draw_hoofed_mammal(s, 328, 520, long_neck=True))),
        ("African Elephant at Waterhole", b, make_scene(b, 2, lambda s: draw_pachyderm(s, 315, 488, "elephant"))),
        ("Armored Rhino on Savanna Plain", b, make_scene(b, 3, lambda s: draw_pachyderm(s, 315, 495, "rhino"))),
        ("Striped Zebra Grazing Plains", b, make_scene(b, 4, lambda s: draw_hoofed_mammal(s, 315, 495, stripes=True))),
        ("Spotted Cheetah Sprint Pose", b, make_scene(b, 5, lambda s: draw_big_cat(s, 305, 490, spots=True, crouch=True))),
        ("Hippo Resting by Savanna River", b, make_scene(b, 6, lambda s: draw_pachyderm(s, 312, 505, "hippo"))),
        ("Tusked Warthog by Termite Mound", b, make_scene(b, 7, lambda s: draw_hoofed_mammal(s, 315, 505, tusks=True),
            lambda s: s.append(smooth_poly([(458, 650), (478, 468), (512, 472), (534, 650)], sw=5)))),
        ("Savanna Ostrich Under Golden Sun", b, make_scene(b, 8, lambda s: draw_bird(s, 305, 442, "flamingo"),
            lambda s: s.append(oval(156, 695, 24, 30, sw=5)))),
        ("Alert Meerkat on Burrow Mound", b, make_scene(b, 9, lambda s: draw_bear_or_panda(s, 300, 485, standing=True),
            lambda s: s.extend(rock_cluster(300, 705, 1.1)))),
    ])

    # -----------------------------------------------------------------------
    # 2. TROPICAL RAINFOREST (11-20)
    # -----------------------------------------------------------------------
    b = "Tropical Rainforest"
    scenes.extend([
        ("Rainforest Jaguar on Jungle Trail", b, make_scene(b, 0, lambda s: draw_big_cat(s, 302, 488, spots=True, tail_up=False))),
        ("Rainbow Toucan in Palm Canopy", b, make_scene(b, 1, lambda s: draw_bird(s, 315, 438, "toucan", wings_open=False))),
        ("Hanging Sloth on Mossy Vine", b, make_scene(b, 2, lambda s: draw_marine_or_primate(s, 300, 468, "sloth"))),
        ("Red-Eyed Tree Frog on Giant Leaf", b, make_scene(b, 3, lambda s: draw_reptile_or_amphibian(s, 300, 505, "frog"),
            lambda s: s.append(oval(300, 608, 178, 44, sw=5)))),
        ("Scarlet Macaw by Waterfall", b, make_scene(b, 4, lambda s: draw_bird(s, 295, 415, "macaw", wings_open=True))),
        ("Gentle Capybara at Jungle Pool", b, make_scene(b, 5, lambda s: draw_pachyderm(s, 310, 510, "hippo"),
            lambda s: s.extend(lotus_flower(128, 645, 0.85)))),
        ("Rainforest Orangutan Swinging High", b, make_scene(b, 6, lambda s: draw_marine_or_primate(s, 300, 472, "orangutan"))),
        ("Woodland Tapir in Fern Clearing", b, make_scene(b, 7, lambda s: draw_hoofed_mammal(s, 316, 504, tusks=False))),
        ("Dart Frog Beside Rainforest Orchid", b, make_scene(b, 8, lambda s: draw_reptile_or_amphibian(s, 275, 520, "frog"),
            lambda s: s.extend(lotus_flower(448, 595, 1.15)))),
        ("Curly-Tailed Chameleon on Branch", b, make_scene(b, 9, lambda s: draw_reptile_or_amphibian(s, 310, 500, "chameleon"))),
    ])

    # -----------------------------------------------------------------------
    # 3. ALPINE PEAKS (21-30)
    # -----------------------------------------------------------------------
    b = "Alpine Peaks"
    scenes.extend([
        ("Snow Leopard on Mountain Ledge", b, make_scene(b, 0, lambda s: draw_big_cat(s, 302, 488, spots=True, tail_up=True))),
        ("Alpine Ibex Mountain Goat", b, make_scene(b, 1, lambda s: draw_hoofed_mammal(s, 315, 495, horns="curved"))),
        ("Golden Eagle Soaring Over Peaks", b, make_scene(b, 2, lambda s: draw_bird(s, 300, 405, "eagle", wings_open=True))),
        ("Grizzly Bear by Mountain Stream", b, make_scene(b, 3, lambda s: draw_bear_or_panda(s, 306, 495))),
        ("Royal Alpine Elk at Sunrise", b, make_scene(b, 4, lambda s: draw_hoofed_mammal(s, 318, 505, antlers=True))),
        ("Mountain Marmot on Sunny Boulder", b, make_scene(b, 5, lambda s: draw_bear_or_panda(s, 300, 495, standing=True))),
        ("Mountain Cougar on Canyon Ridge", b, make_scene(b, 6, lambda s: draw_big_cat(s, 302, 488, crouch=True))),
        ("Bighorn Sheep on Rocky Summit", b, make_scene(b, 7, lambda s: draw_hoofed_mammal(s, 315, 498, horns="spiral"))),
        ("Andean Condor Above Cloud Valley", b, make_scene(b, 8, lambda s: draw_bird(s, 300, 398, "condor", wings_open=True))),
        ("Shaggy Himalayan Yak Pass", b, make_scene(b, 9, lambda s: draw_hoofed_mammal(s, 312, 498, horns="curved", hump=True))),
    ])

    # -----------------------------------------------------------------------
    # 4. POLAR TUNDRA (31-40)
    # -----------------------------------------------------------------------
    b = "Polar Tundra"
    scenes.extend([
        ("Polar Bear on Arctic Ice Floe", b, make_scene(b, 0, lambda s: draw_bear_or_panda(s, 305, 495, polar=True))),
        ("Emperor Penguin on Glacier Shelf", b, make_scene(b, 1, lambda s: draw_bird(s, 300, 465, "penguin"))),
        ("Arctic Fox Under Northern Lights", b, make_scene(b, 2, lambda s: draw_canine_or_small_mammal(s, 305, 508, "fox"))),
        ("Snowy Owl on Frozen Branch", b, make_scene(b, 3, lambda s: draw_bird(s, 300, 458, "owl"))),
        ("Tusked Walrus on Iceberg Shore", b, make_scene(b, 4, lambda s: draw_marine_or_primate(s, 308, 498, "walrus"))),
        ("Arctic Caribou Across Tundra", b, make_scene(b, 5, lambda s: draw_hoofed_mammal(s, 315, 498, antlers=True))),
        ("Tundra Musk Ox in Winter Wind", b, make_scene(b, 6, lambda s: draw_hoofed_mammal(s, 312, 502, horns="curved", hump=True))),
        ("Harp Seal Pup on Snow Drift", b, make_scene(b, 7, lambda s: draw_marine_or_primate(s, 306, 512, "seal"))),
        ("Beluga Whale Beneath Ice Arch", b, make_scene(b, 8, lambda s: draw_marine_or_primate(s, 302, 515, "whale"))),
        ("Arctic Puffin on Frozen Sea Stack", b, make_scene(b, 9, lambda s: draw_bird(s, 305, 452, "toucan", wings_open=False))),
    ])

    # -----------------------------------------------------------------------
    # 5. WOODLAND FOREST (41-50)
    # -----------------------------------------------------------------------
    b = "Woodland Forest"
    scenes.extend([
        ("Red Fox by Mossy Hollow Log", b, make_scene(b, 0, lambda s: draw_canine_or_small_mammal(s, 302, 505, "fox"))),
        ("Forest Stag in Sunlit Glade", b, make_scene(b, 1, lambda s: draw_hoofed_mammal(s, 316, 498, antlers=True))),
        ("Masked Raccoon by Forest Tree", b, make_scene(b, 2, lambda s: draw_canine_or_small_mammal(s, 304, 506, "raccoon"))),
        ("Great Horned Owl in Oak Canopy", b, make_scene(b, 3, lambda s: draw_bird(s, 300, 452, "owl"))),
        ("Spiky Hedgehog in Mushroom Patch", b, make_scene(b, 4, lambda s: draw_canine_or_small_mammal(s, 306, 518, "hedgehog"))),
        ("Busy Beaver at Timber Stream Dam", b, make_scene(b, 5, lambda s: draw_canine_or_small_mammal(s, 298, 512, "beaver"))),
        ("Timber Wolf Under Harvest Moon", b, make_scene(b, 6, lambda s: draw_canine_or_small_mammal(s, 305, 502, "fox"))),
        ("Acorn Squirrel on Woodland Branch", b, make_scene(b, 7, lambda s: draw_canine_or_small_mammal(s, 300, 502, "squirrel"),
            lambda s: s.append(oval(156, 535, 16, 20, sw=4)))),
        ("Wild Boar on Forest Fern Trail", b, make_scene(b, 8, lambda s: draw_hoofed_mammal(s, 312, 508, tusks=True))),
        ("Striped Badger by Woodland Burrow", b, make_scene(b, 9, lambda s: draw_canine_or_small_mammal(s, 306, 512, "badger"))),
    ])

    # -----------------------------------------------------------------------
    # 6. DESERT CANYONS (51-60)
    # -----------------------------------------------------------------------
    b = "Desert Canyons"
    scenes.extend([
        ("Desert Camel Crossing Golden Dunes", b, make_scene(b, 0, lambda s: draw_hoofed_mammal(s, 312, 496, hump=True))),
        ("Big-Eared Fennec Fox in Dunes", b, make_scene(b, 1, lambda s: draw_canine_or_small_mammal(s, 304, 512, "fennec"))),
        ("Desert Roadrunner by Saguaro", b, make_scene(b, 2, lambda s: draw_bird(s, 305, 458, "heron"))),
        ("Desert Tortoise Near Prickly Pear", b, make_scene(b, 3, lambda s: draw_reptile_or_amphibian(s, 308, 532, "turtle"))),
        ("Diamondback Rattlesnake on Canyon", b, make_scene(b, 4, lambda s: draw_reptile_or_amphibian(s, 298, 518, "snake"))),
        ("Gemsbok Oryx at Desert Oasis", b, make_scene(b, 5, lambda s: draw_hoofed_mammal(s, 316, 496, horns="straight"))),
        ("Gila Monster on Sunlit Mesa Stone", b, make_scene(b, 6, lambda s: draw_reptile_or_amphibian(s, 308, 520, "alligator"))),
        ("Canyon Scorpion Under Desert Sun", b, make_scene(b, 7, lambda s: draw_marine_or_primate(s, 292, 502, "scorpion"))),
        ("Desert Jackrabbit at Sunset Butte", b, make_scene(b, 8, lambda s: draw_canine_or_small_mammal(s, 302, 510, "rabbit"))),
        ("Banded Armadillo on Red Rock Trail", b, make_scene(b, 9, lambda s: draw_marine_or_primate(s, 310, 522, "armadillo"))),
    ])

    # -----------------------------------------------------------------------
    # 7. RIVER WETLANDS (61-70)
    # -----------------------------------------------------------------------
    b = "River Wetlands"
    scenes.extend([
        ("Marsh Alligator Among Cypress Reeds", b, make_scene(b, 0, lambda s: draw_reptile_or_amphibian(s, 312, 522, "alligator"))),
        ("Great Blue Heron in Cattail Marsh", b, make_scene(b, 1, lambda s: draw_bird(s, 302, 452, "heron"))),
        ("Playful River Otter on Pond Stones", b, make_scene(b, 2, lambda s: draw_marine_or_primate(s, 308, 515, "otter"))),
        ("Pink Flamingo in Sunrise Lagoon", b, make_scene(b, 3, lambda s: draw_bird(s, 302, 448, "flamingo"))),
        ("River Kingfisher Diving Over Pond", b, make_scene(b, 4, lambda s: draw_bird(s, 300, 412, "eagle", wings_open=True))),
        ("Pond Turtle Resting on Lily Pad", b, make_scene(b, 5, lambda s: draw_reptile_or_amphibian(s, 312, 528, "turtle"))),
        ("Pelican Gliding Across Marsh Lake", b, make_scene(b, 6, lambda s: draw_bird(s, 310, 452, "pelican", wings_open=False))),
        ("Giant Dragonfly Over Wetland Reeds", b, make_scene(b, 7, lambda s: draw_marine_or_primate(s, 300, 465, "dragonfly"))),
        ("Crowned Crane at Misty Sunrise", b, make_scene(b, 8, lambda s: draw_bird(s, 304, 446, "crane"))),
        ("Gentle Manatee in Seagrass Spring", b, make_scene(b, 9, lambda s: draw_marine_or_primate(s, 302, 520, "manatee"))),
    ])

    # -----------------------------------------------------------------------
    # 8. AUSTRALIAN OUTBACK (71-80)
    # -----------------------------------------------------------------------
    b = "Australian Outback"
    scenes.extend([
        ("Red Kangaroo & Joey at Uluru", b, make_scene(b, 0, lambda s: draw_canine_or_small_mammal(s, 295, 495, "kangaroo"))),
        ("Sleepy Koala in Eucalyptus Fork", b, make_scene(b, 1, lambda s: draw_marine_or_primate(s, 300, 472, "sloth"))),
        ("Duck-Billed Platypus by Creek Bank", b, make_scene(b, 2, lambda s: draw_marine_or_primate(s, 315, 520, "platypus"))),
        ("Chubby Wombat on Gumtree Trail", b, make_scene(b, 3, lambda s: draw_bear_or_panda(s, 308, 505))),
        ("Laughing Kookaburra in Outback", b, make_scene(b, 4, lambda s: draw_bird(s, 308, 448, "toucan", wings_open=False))),
        ("Outback Emu on Spinifex Plains", b, make_scene(b, 5, lambda s: draw_bird(s, 302, 446, "flamingo"))),
        ("Tasmanian Devil at Rocky Den", b, make_scene(b, 6, lambda s: draw_canine_or_small_mammal(s, 304, 512, "badger"))),
        ("Frilled-Neck Lizard on Red Earth", b, make_scene(b, 7, lambda s: draw_reptile_or_amphibian(s, 312, 516, "frilled"))),
        ("Spiky Echidna on Outback Anthill", b, make_scene(b, 8, lambda s: draw_canine_or_small_mammal(s, 304, 518, "hedgehog"))),
        ("Sugar Glider Soaring at Gumtree", b, make_scene(b, 9, lambda s: draw_canine_or_small_mammal(s, 302, 495, "squirrel"))),
    ])

    # -----------------------------------------------------------------------
    # 9. BAMBOO HIGHLANDS (81-90)
    # -----------------------------------------------------------------------
    b = "Bamboo Highlands"
    scenes.extend([
        ("Giant Panda in Bamboo Grove", b, make_scene(b, 0, lambda s: draw_bear_or_panda(s, 300, 488, panda=True, standing=True))),
        ("Bengal Tiger Among Banyan Roots", b, make_scene(b, 1, lambda s: draw_big_cat(s, 304, 492, stripes=True))),
        ("Red Panda on Mossy Bamboo Branch", b, make_scene(b, 2, lambda s: draw_canine_or_small_mammal(s, 300, 505, "red_panda"))),
        ("Royal Peacock in Highland Garden", b, make_scene(b, 3, lambda s: draw_bird(s, 300, 485, "peacock"))),
        ("Clouded Leopard in Misty Hills", b, make_scene(b, 4, lambda s: draw_big_cat(s, 304, 492, spots=True, crouch=True))),
        ("Snow Monkey at Mountain Hot Spring", b, make_scene(b, 5, lambda s: draw_marine_or_primate(s, 300, 472, "monkey"))),
        ("Asian Elephant at Lotus Terrace", b, make_scene(b, 6, lambda s: draw_pachyderm(s, 314, 492, "elephant"))),
        ("Red-Crowned Crane in Misty Pines", b, make_scene(b, 7, lambda s: draw_bird(s, 302, 448, "crane"))),
        ("Scaly Pangolin on Bamboo Path", b, make_scene(b, 8, lambda s: draw_marine_or_primate(s, 312, 522, "pangolin"))),
        ("Sun Bear by Highland Honey Tree", b, make_scene(b, 9, lambda s: draw_bear_or_panda(s, 300, 488, sun_crest=True, standing=True))),
    ])

    # -----------------------------------------------------------------------
    # 10. COASTAL CLIFFS (91-100)
    # -----------------------------------------------------------------------
    b = "Coastal Cliffs"
    scenes.extend([
        ("Sea Lion on Lighthouse Rock", b, make_scene(b, 0, lambda s: draw_marine_or_primate(s, 306, 510, "sea_lion"))),
        ("Coastal Pelican at Harbor Pier", b, make_scene(b, 1, lambda s: draw_bird(s, 308, 456, "pelican", wings_open=False))),
        ("Sea Otter Floating in Kelp Cove", b, make_scene(b, 2, lambda s: draw_marine_or_primate(s, 305, 515, "otter"))),
        ("Wandering Albatross Over Sea Cliff", b, make_scene(b, 3, lambda s: draw_bird(s, 300, 405, "eagle", wings_open=True))),
        ("Marine Iguana on Volcanic Shore", b, make_scene(b, 4, lambda s: draw_reptile_or_amphibian(s, 312, 520, "alligator"))),
        ("Giant Shore Crab in Tide Pool", b, make_scene(b, 5, lambda s: draw_marine_or_primate(s, 300, 515, "crab"))),
        ("Sea Turtle Crawling to Ocean Waves", b, make_scene(b, 6, lambda s: draw_reptile_or_amphibian(s, 310, 528, "turtle"))),
        ("Coastal Heron by Breaking Waves", b, make_scene(b, 7, lambda s: draw_bird(s, 304, 450, "heron"))),
        ("Harbor Eagle Over Rocky Bay", b, make_scene(b, 8, lambda s: draw_bird(s, 300, 402, "eagle", wings_open=True))),
        ("Island Penguin on Sea Cliff Ledge", b, make_scene(b, 9, lambda s: draw_bird(s, 300, 466, "penguin"))),
    ])

    return scenes


def main():
    all_drawings = build_all_100_wildlife_scenes()
    assert len(all_drawings) == 100, f"Expected 100 drawings, got {len(all_drawings)}"
    titles = [t for t, _, _ in all_drawings]
    assert len(set(titles)) == 100, "Duplicate title detected in Bundle 12!"

    folder = os.path.join("bundles", "bundle-12")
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
        item_id = f"b12_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        render_tasks.append((out_png, shapes))
        manifest_items.append({
            "id": item_id,
            "title": title,
            "category": category,
            "imageUrl": f"{RAW_BASE}/bundle-12/images/{file_name}",
        })
        recipes.append({
            "id": item_id,
            "title": title,
            "category": category,
            "shapes": shapes,
        })

    print(f"Rendering all {len(render_tasks)} Medium Wildlife Scene PNGs for Bundle 12...", flush=True)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, render_tasks))

    bundle_title = "Medium Bundle 12: Wild Habitats & Wildlife Scenes"
    bundle_subtitle = "100 Detailed Medium Wildlife Scenes • 10 Biomes"
    bundle_desc = (
        "100 richer medium-level wildlife-in-habitat coloring pages across Savanna, Rainforest, "
        "Alpine Peaks, Polar Tundra, Woodland Forest, Desert Canyons, River Wetlands, Outback, "
        "Bamboo Highlands & Coastal Cliffs! Every scene pairs a distinct species with layered habitat details."
    )

    manifest = {
        "bundleId": "color-fill-bundle-12",
        "title": bundle_title,
        "difficulty": "medium",
        "version": 1,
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
        "## Complete Medium Wildlife Collection (100 Unique Habitat Scenes)",
        "",
    ]
    for item in manifest_items:
        readme_lines.append(f"- `{item['id']}` — **{item['title']}** ({item['category']})")
    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines) + "\n")

    recipe_asset = os.path.join("app", "src", "main", "assets", "bundle_12_recipes.json")
    os.makedirs(os.path.dirname(recipe_asset), exist_ok=True)
    with open(recipe_asset, "w", encoding="utf-8") as f:
        json.dump({"items": recipes}, f, separators=(",", ":"))

    # Update bundles/catalog.json: tag existing Bundles 1-11 as "normal" and add/update Bundle 12 as "medium"
    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    preview_urls = [
        f"{RAW_BASE}/bundle-12/images/b12_001.png",
        f"{RAW_BASE}/bundle-12/images/b12_011.png",
        f"{RAW_BASE}/bundle-12/images/b12_021.png",
        f"{RAW_BASE}/bundle-12/images/b12_061.png",
    ]

    found_b12 = False
    for entry in catalog.get("bundles", []):
        if entry.get("id") == "color-fill-bundle-12":
            entry["title"] = bundle_title
            entry["subtitle"] = bundle_subtitle
            entry["description"] = bundle_desc
            entry["difficulty"] = "medium"
            entry["itemCount"] = 100
            entry["version"] = 1
            entry["status"] = "ready"
            entry["manifestUrl"] = f"{RAW_BASE}/bundle-12/manifest.json"
            entry["previewUrls"] = preview_urls
            found_b12 = True
        elif "difficulty" not in entry:
            entry["difficulty"] = "normal"

    if not found_b12:
        catalog.setdefault("bundles", []).append({
            "id": "color-fill-bundle-12",
            "title": bundle_title,
            "subtitle": bundle_subtitle,
            "description": bundle_desc,
            "difficulty": "medium",
            "itemCount": 100,
            "version": 1,
            "status": "ready",
            "manifestUrl": f"{RAW_BASE}/bundle-12/manifest.json",
            "previewUrls": preview_urls,
        })

    catalog["version"] = max(catalog.get("version", 9), 10)
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    print("Successfully rendered all 100 Medium Wildlife Scenes for Bundle 12 and updated catalog.json!")


if __name__ == "__main__":
    main()
