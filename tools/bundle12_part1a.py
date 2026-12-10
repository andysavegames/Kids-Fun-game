#!/usr/bin/env python3
"""
Medium Bundle 12: Wild Habitats & Wildlife Scenes — Part 1A (Drawings 1-25)
Biomes:
  1-10:  African Savanna
  11-20: Tropical Rainforest
  21-25: Alpine Peaks (first 5)

Every drawing pairs a genuinely hand-crafted species with layered biome scenery,
bold flood-fill coloring regions, and strict frame bounds inside x=36..564, y=36..764.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
    arc as _raw_arc,
    crescent_moon_poly,
    line,
    open_curve,
    oval,
    page_frame as _raw_page_frame,
    poly,
    reg_poly,
    ribbon,
    rot_oval,
    rrect,
    smooth_poly,
    star_pts,
)


def page_frame(style="clean"):
    s = []
    _raw_page_frame(
        s,
        style if style in ("clean", "double", "arch", "corners", "medallion", "scroll") else "double",
    )
    return s


def arc(cx, cy, rx, ry, start_deg, end_deg, sw=3.0):
    return _raw_arc(cx, cy, rx, ry, start_deg, end_deg - start_deg, sw=sw)


def _clamp_pt(x, y):
    return (max(46, min(554, x)), max(46, min(754, y)))


def cloud_puff(s, cx, cy, w, h, sw=2.6):
    pts = [
        (-0.50, 0.28), (-0.48, -0.06), (-0.28, -0.34), (-0.06, -0.24),
        (0.08, -0.46), (0.30, -0.32), (0.48, -0.08), (0.50, 0.28),
        (0.32, 0.42), (-0.32, 0.42),
    ]
    s.append(smooth_poly([_clamp_pt(cx + px * w, cy + py * h) for px, py in pts], fill="white", sw=sw))


def _leaf(s, cx, cy, rx, ry, angle_deg, sw=2.4, vein=True):
    rad = math.radians(angle_deg)
    ca, sa = math.cos(rad), math.sin(rad)
    pts = []
    for k in range(12):
        t = k * (2 * math.pi / 12)
        lx = math.cos(t) * rx
        ly = math.sin(t) * ry * (1.0 - 0.25 * abs(math.cos(t)))
        pts.append(_clamp_pt(cx + lx * ca - ly * sa, cy + lx * sa + ly * ca))
    s.append(poly(pts, fill="white", sw=sw))
    if vein:
        x1, y1 = _clamp_pt(cx - rx * 0.75 * ca, cy - rx * 0.75 * sa)
        x2, y2 = _clamp_pt(cx + rx * 0.75 * ca, cy + rx * 0.75 * sa)
        s.append(line(x1, y1, x2, y2, sw=1.6))


def _pine_tree(s, cx, base_y, h, w, sw=2.8):
    """Layered alpine evergreen conifer tree."""
    s.append(rrect(cx - w * 0.11, base_y - h * 0.22, w * 0.22, h * 0.22, 3, fill="white", sw=sw))
    tiers = [
        (0.18, 0.56, 0.50),
        (0.42, 0.78, 0.40),
        (0.64, 1.00, 0.28),
    ]
    for bot_f, top_f, hw_f in tiers:
        by = base_y - h * bot_f
        ty = base_y - h * top_f
        hw = w * hw_f
        s.append(poly([_clamp_pt(cx - hw, by), _clamp_pt(cx, ty), _clamp_pt(cx + hw, by)], fill="white", sw=sw))


def _acacia_tree(s, cx, base_y, h=220, canopy_w=190, sw=3.0):
    """Iconic flat-topped African savanna umbrella acacia tree."""
    s.append(ribbon([(cx, base_y), (cx - 10, base_y - h * 0.52), (cx + 4, base_y - h * 0.84)], [22, 15, 10], fill="white", sw=sw))
    s.append(line(cx - 4, base_y - h * 0.62, cx - canopy_w * 0.34, base_y - h * 0.86, sw=sw + 0.4))
    s.append(line(cx + 2, base_y - h * 0.64, cx + canopy_w * 0.34, base_y - h * 0.86, sw=sw + 0.4))
    cloud_puff(s, cx, base_y - h * 0.90, canopy_w, h * 0.28, sw=sw)


def _grass_tuft(s, x, y, h=28, sw=2.2):
    s.append(line(x, y, x - h * 0.42, y - h * 0.85, sw=sw))
    s.append(line(x, y, x, y - h, sw=sw))
    s.append(line(x, y, x + h * 0.42, y - h * 0.82, sw=sw))


def _eye(s, x, y, r=7, sw=2.2):
    s.append(oval(x, y, r, r, fill="white", sw=sw))
    s.append(oval(x + r * 0.16, y - r * 0.10, r * 0.38, r * 0.38, fill="white", sw=1.8))


# ===========================================================================
# BIOME 1: AFRICAN SAVANNA (1 - 10)
# ===========================================================================

def draw_01_savanna_lion_on_pride_rock():
    """Regal maned savanna lion standing proudly atop dramatic cantilevered Pride Rock at sunrise."""
    s = page_frame("double")
    # Giant rising African sun behind Pride Rock with radiating beams
    s.append(oval(424, 206, 78, 78, fill="white", sw=3.2))
    for a in range(0, 360, 30):
        r = math.radians(a)
        s.append(line(424 + math.cos(r) * 90, 206 + math.sin(r) * 90, 424 + math.cos(r) * 116, 206 + math.sin(r) * 116, sw=2.2))
    # Distant flat savanna hills & small acacia on far right
    s.append(poly([(50, 566), (176, 526), (344, 542), (476, 514), (550, 544), (550, 744), (50, 744)], fill="white", sw=3.0))
    _acacia_tree(s, 482, 544, h=110, canopy_w=108, sw=2.4)
    # Dramatic stepped Pride Rock cliff jutting from left-center
    rock = [
        (50, 488), (354, 466), (434, 496), (392, 558), (336, 594),
        (366, 676), (344, 744), (50, 744),
    ]
    s.append(poly(rock, fill="white", sw=4.0))
    s.append(line(96, 544, 344, 536, sw=2.4))
    s.append(line(124, 626, 326, 616, sw=2.2))
    # Lion tufted tail sweeping up behind back
    s.append(ribbon([(144, 358), (94, 346), (82, 294), (112, 266)], [10, 9, 8, 7], fill="white", sw=3.0))
    s.append(rot_oval(122, 256, 20, 13, -32, fill="white", sw=2.8))
    # Powerful muscular lion body & four sturdy legs planted on cliff ledge
    s.append(poly([(164, 396), (194, 396), (186, 486), (154, 486)], fill="white", sw=3.4))
    s.append(poly([(294, 396), (326, 396), (324, 482), (292, 482)], fill="white", sw=3.4))
    s.append(rot_oval(236, 366, 98, 56, -4, fill="white", sw=3.8))
    s.append(poly([(136, 386), (168, 386), (156, 494), (124, 494)], fill="white", sw=3.6))
    s.append(poly([(264, 386), (298, 386), (296, 492), (262, 492)], fill="white", sw=3.6))
    for px, py in ((138, 494), (170, 488), (278, 492), (310, 484)):
        s.append(oval(px, py, 20, 12, fill="white", sw=3.0))
    # Scalloped majestic sunflower-ring lion mane
    mx, my = 326, 296
    mane_pts = []
    for k in range(28):
        ang = k * (2 * math.pi / 28)
        rad = 84 if k % 2 == 0 else 68
        mane_pts.append(_clamp_pt(mx + math.cos(ang) * rad, my + math.sin(ang) * (rad * 1.06)))
    s.append(poly(mane_pts, fill="white", sw=3.8))
    # Round lion ears & noble face inside mane
    s.append(oval(mx - 42, my - 46, 18, 18, fill="white", sw=3.2))
    s.append(oval(mx + 42, my - 46, 18, 18, fill="white", sw=3.2))
    s.append(oval(mx, my + 4, 52, 54, fill="white", sw=3.6))
    # Lion snout, triangular nose, serene proud eyes & whisker dots
    s.append(oval(mx - 14, my + 24, 16, 14, fill="white", sw=2.6))
    s.append(oval(mx + 14, my + 24, 16, 14, fill="white", sw=2.6))
    s.append(poly([(mx - 14, my + 8), (mx + 14, my + 8), (mx, my + 22)], fill="white", sw=2.8))
    _eye(s, mx - 20, my - 10, r=7.5)
    _eye(s, mx + 20, my - 10, r=7.5)
    for side in (-1, 1):
        s.append(line(mx + side * 24, my + 24, mx + side * 50, my + 18, sw=1.8))
        s.append(line(mx + side * 24, my + 30, mx + side * 50, my + 32, sw=1.8))
    return s


def draw_02_tall_giraffe_at_acacia_canopy():
    """Tall graceful reticulated giraffe stretching up to nibble a wide umbrella acacia canopy."""
    s = page_frame("arch")
    # Rolling savanna horizon & fluffy clouds
    cloud_puff(s, 152, 148, 114, 54, sw=2.4)
    s.append(poly([(50, 628), (212, 604), (398, 616), (550, 600), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Tall acacia tree standing on right side of page
    _acacia_tree(s, 456, 616, h=430, canopy_w=204, sw=3.4)
    # Giraffe four slender tall stilt legs with cloven hooves
    for lx, rx in ((164, 182), (206, 224), (274, 292), (310, 328)):
        s.append(poly([(lx, 496), (rx, 496), (rx - 4, 676), (lx + 4, 676)], fill="white", sw=3.2))
        s.append(rrect(lx + 1, 672, 18, 16, 4, fill="white", sw=3.0))
    # Giraffe swishing tufted tail
    s.append(ribbon([(152, 466), (118, 526), (112, 578)], [8, 7, 6], fill="white", sw=2.6))
    s.append(rot_oval(110, 592, 14, 22, 10, fill="white", sw=2.6))
    # Sloped giraffe torso & long diagonal neck reaching toward canopy
    s.append(rot_oval(236, 464, 92, 56, -16, fill="white", sw=3.8))
    s.append(ribbon([(272, 438), (304, 326), (336, 212)], [42, 30, 22], fill="white", sw=3.8))
    # Short bristled giraffe mane along back of neck
    for k in range(7):
        t = k / 6.0
        mx = 256 + t * 66
        my = 416 - t * 194
        s.append(poly([(mx, my), (mx - 14, my - 8), (mx - 6, my - 18)], fill="white", sw=2.2))
    # Sculpted giraffe head, ossicones (horn knobs), leaf-shaped ears & happy eye
    hx, hy = 354, 198
    s.append(line(hx - 14, hy - 22, hx - 22, hy - 54, sw=3.4))
    s.append(oval(hx - 23, hy - 58, 9, 9, fill="white", sw=2.6))
    s.append(line(hx + 2, hy - 24, hx + 6, hy - 56, sw=3.4))
    s.append(oval(hx + 7, hy - 60, 9, 9, fill="white", sw=2.6))
    s.append(rot_oval(hx - 32, hy - 14, 24, 10, -24, fill="white", sw=2.8))
    s.append(rot_oval(hx + 8, hy + 4, 44, 24, 14, fill="white", sw=3.6))
    _eye(s, hx - 2, hy - 4, r=6.5)
    s.append(oval(hx + 38, hy + 12, 6, 4.5, fill="white", sw=2.0))
    # Geometric polygon giraffe spots across torso & neck (super fun to color!)
    spots = [
        (194, 464, 18), (236, 448, 20), (268, 476, 17), (214, 492, 16),
        (286, 396, 14), (298, 344, 13), (314, 294, 12), (326, 248, 10),
    ]
    for sx, sy, sr in spots:
        s.append(poly(reg_poly(sx, sy, sr, 5, 18), fill="white", sw=2.2))
    for gx in (96, 152, 376, 514):
        _grass_tuft(s, gx, 668, h=30)
    return s


def draw_03_african_elephant_at_waterhole():
    """Majestic African elephant raising its trunk to spray a sparkling water arc at a savanna waterhole."""
    s = page_frame("double")
    # Wide savanna horizon & oval reflecting waterhole pool
    s.append(poly([(50, 526), (222, 504), (404, 514), (550, 500), (550, 744), (50, 744)], fill="white", sw=3.4))
    s.append(oval(336, 668, 186, 58, fill="white", sw=3.2))
    s.append(oval(336, 668, 124, 34, fill="white", sw=2.0))
    # Distant silhouette hills
    s.append(poly([(50, 524), (168, 444), (288, 512)], fill="white", sw=2.6))
    # Elephant back pillar legs
    s.append(rrect(152, 474, 54, 144, 14, fill="white", sw=3.6))
    s.append(rrect(274, 474, 54, 144, 14, fill="white", sw=3.6))
    # Huge domed elephant body & swishing tail
    s.append(ribbon([(124, 434), (92, 496), (96, 544)], [9, 7, 6], fill="white", sw=2.8))
    s.append(oval(236, 412, 126, 98, fill="white", sw=4.0))
    # Front pillar legs with rounded toenails
    s.append(rrect(128, 488, 56, 146, 16, fill="white", sw=3.8))
    s.append(rrect(252, 488, 56, 146, 16, fill="white", sw=3.8))
    for bx in (138, 154, 170, 262, 278, 294):
        s.append(oval(bx, 628, 8, 6, fill="white", sw=2.2))
    # Huge fan-shaped African elephant ear (iconic map-of-Africa shape!)
    ear = [
        (316, 304), (242, 272), (192, 316), (196, 404), (244, 466), (296, 446), (324, 386),
    ]
    s.append(poly(ear, fill="white", sw=3.8))
    # Large rounded head, curved ivory tusk & playful raised S-trunk
    s.append(oval(344, 356, 68, 72, fill="white", sw=3.8))
    # Long curling trunk lifted high spraying water droplets
    s.append(ribbon([(388, 378), (456, 382), (496, 316), (476, 232), (434, 214)], [32, 26, 22, 18, 14], fill="white", sw=3.8))
    for ty in range(3):
        s.append(line(432 + ty * 16, 352 - ty * 18, 456 + ty * 12, 366 - ty * 16, sw=2.0))
    # Sweeping curved ivory tusk
    s.append(poly([(374, 404), (424, 424), (476, 402), (434, 444), (368, 426)], fill="white", sw=3.2))
    _eye(s, 366, 338, r=7.5)
    # Sparkling water fountain droplets spraying from trunk tip!
    for dx, dy, r in (
        (394, 184, 10), (356, 158, 12), (312, 162, 11), (274, 188, 10),
        (414, 146, 9), (376, 124, 11), (328, 124, 10), (464, 172, 10),
    ):
        s.append(poly([(dx, dy - r), (dx + r * 0.72, dy + r * 0.4), (dx, dy + r), (dx - r * 0.72, dy + r * 0.4)], fill="white", sw=2.2))
    # Reeds & tufts around waterhole edge
    for rx in (112, 488, 514):
        s.append(line(rx, 668, rx, 566, sw=2.6))
        s.append(oval(rx, 578, 7, 22, fill="white", sw=2.4))
    return s


def draw_04_armored_rhino_on_savanna_plain():
    """Heavy armored African rhinoceros with twin curved horns and folded skin plates striding across dry plains."""
    s = page_frame("corners")
    # Savanna mesa plateau & clouds in background
    cloud_puff(s, 166, 166, 134, 58, sw=2.4)
    cloud_puff(s, 424, 154, 126, 54, sw=2.4)
    s.append(poly([(50, 504), (156, 396), (344, 396), (424, 496), (550, 504), (550, 744), (50, 744)], fill="white", sw=3.2))
    # Dust puffs kicking up behind rhino hooves
    cloud_puff(s, 112, 622, 74, 38, sw=2.2)
    # Rhino back sturdy legs
    s.append(rrect(168, 494, 52, 136, 12, fill="white", sw=3.6))
    s.append(rrect(324, 494, 52, 136, 12, fill="white", sw=3.6))
    # Massive barrel-shaped armored torso with iconic folded dermal plates
    s.append(rot_oval(266, 434, 146, 86, -4, fill="white", sw=4.0))
    # Armor shoulder & hip fold ridges
    s.append(arc(204, 436, 36, 78, -68, 68, sw=3.0))
    s.append(arc(328, 434, 36, 80, -68, 68, sw=3.0))
    # Front sturdy legs with three broad toenails each
    s.append(rrect(136, 506, 54, 136, 14, fill="white", sw=3.8))
    s.append(rrect(294, 506, 54, 136, 14, fill="white", sw=3.8))
    for tx in (148, 163, 178, 306, 321, 336):
        s.append(oval(tx, 638, 7, 5, fill="white", sw=2.2))
    # Short swishing tail on left
    s.append(line(122, 434, 92, 494, sw=3.2))
    s.append(oval(88, 502, 10, 14, fill="white", sw=2.4))
    # Heavy armored low-slung rhino head pointing right
    head = [
        (366, 376), (434, 374), (512, 436), (506, 488), (436, 502), (366, 476),
    ]
    s.append(poly(head, fill="white", sw=4.0))
    # Two iconic curved keratin horns on snout (tall front horn + smaller second horn)
    s.append(poly([(466, 414), (516, 306), (524, 326), (504, 434)], fill="white", sw=3.6))
    s.append(poly([(430, 392), (456, 336), (466, 412)], fill="white", sw=3.2))
    # Pointed tubular ears & alert eye
    s.append(rot_oval(388, 356, 12, 26, -18, fill="white", sw=3.0))
    s.append(rot_oval(410, 356, 12, 26, 8, fill="white", sw=3.0))
    _eye(s, 434, 432, r=7)
    s.append(oval(494, 462, 6, 4, fill="white", sw=2.0))
    # Tiny friendly oxpecker bird perched on rhino's armored back!
    s.append(oval(264, 336, 22, 14, fill="white", sw=2.6))
    s.append(oval(286, 324, 12, 12, fill="white", sw=2.6))
    s.append(poly([(296, 322), (312, 326), (296, 332)], fill="white", sw=2.2))
    s.append(line(258, 348, 254, 360, sw=2.2))
    s.append(line(270, 348, 272, 360, sw=2.2))
    # Scattered savanna boulders & grass tufts
    s.append(oval(446, 686, 58, 26, fill="white", sw=3.0))
    for gx in (96, 224, 392, 512):
        _grass_tuft(s, gx, 694, h=30)
    return s


def draw_05_striped_zebra_grazing_plains():
    """Boldly striped plains zebra bowing its head gracefully to graze on tall golden savanna grass."""
    s = page_frame("clean")
    # Rolling savanna horizon & radiant sun
    s.append(oval(146, 174, 56, 56, fill="white", sw=3.0))
    s.append(poly([(50, 566), (234, 536), (412, 554), (550, 532), (550, 744), (50, 744)], fill="white", sw=3.4))
    # Zebra grazing legs (planted widely for balance)
    s.append(poly([(174, 466), (204, 466), (186, 654), (160, 654)], fill="white", sw=3.4))
    s.append(poly([(332, 466), (362, 466), (376, 654), (350, 654)], fill="white", sw=3.4))
    s.append(poly([(144, 476), (176, 476), (156, 668), (128, 668)], fill="white", sw=3.6))
    s.append(poly([(302, 476), (334, 476), (336, 668), (308, 668)], fill="white", sw=3.6))
    for hx, hy in ((142, 668), (173, 654), (322, 668), (363, 654)):
        s.append(rrect(hx - 15, hy - 8, 30, 18, 4, fill="white", sw=3.0))
    # Swishing zebra tail
    s.append(ribbon([(132, 412), (96, 464), (92, 534)], [10, 8, 6], fill="white", sw=2.8))
    s.append(oval(92, 548, 12, 20, fill="white", sw=2.6))
    # Rounded muscular zebra body
    s.append(rot_oval(244, 424, 118, 66, 4, fill="white", sw=4.0))
    # Bowed neck angling downward to graze on right side
    s.append(ribbon([(328, 412), (402, 474), (446, 548)], [46, 36, 26], fill="white", sw=3.8))
    # Standing stiff upright zebra mane along curved neck crest
    for k in range(6):
        t = k / 5.0
        mx = 342 + t * 94
        my = 384 + t * 124
        s.append(poly([(mx, my), (mx + 18, my - 18), (mx + 26, my + 2)], fill="white", sw=2.4))
    # Bowed zebra head & muzzle nibbling fresh grass clump
    s.append(rot_oval(454, 584, 48, 28, 68, fill="white", sw=3.8))
    s.append(rot_oval(432, 526, 12, 26, -34, fill="white", sw=3.0))
    s.append(rot_oval(452, 532, 12, 24, -12, fill="white", sw=3.0))
    _eye(s, 452, 566, r=6.5)
    # Crisp paintable zebra stripe bands across torso & flanks (clean enclosed ribbons!)
    for sx in (166, 198, 232, 266, 300):
        s.append(poly([(sx, 364), (sx + 14, 364), (sx + 8, 482), (sx - 6, 482)], fill="white", sw=2.4))
    for k in range(3):
        nx = 358 + k * 28
        ny = 434 + k * 32
        s.append(poly([(nx - 14, ny + 14), (nx + 14, ny - 14), (nx + 22, ny - 4), (nx - 6, ny + 24)], fill="white", sw=2.2))
    # Tall lush savanna grass patch right under zebra's muzzle
    for gx in (436, 466, 496, 98, 244):
        _grass_tuft(s, gx, 676, h=46, sw=2.6)
    return s


def draw_06_spotted_cheetah_sprint_pose():
    """Sleek aerodynamic cheetah caught mid-leap in a full savanna sprint across golden grasslands."""
    s = page_frame("scroll")
    # Motion wind streaks & distant flat acacia skyline
    s.append(poly([(50, 588), (212, 568), (404, 582), (550, 562), (550, 744), (50, 744)], fill="white", sw=3.2))
    _acacia_tree(s, 118, 578, h=148, canopy_w=134, sw=2.6)
    for wy in (178, 224, 272):
        s.append(line(74, wy, 178 + (wy % 30), wy, sw=2.2))
    # Long counterbalancing cheetah tail streaming far behind
    s.append(ribbon([(186, 412), (118, 376), (72, 326)], [16, 13, 10], fill="white", sw=3.4))
    # Rear legs extended backward in powerful push-off stride
    s.append(ribbon([(212, 444), (144, 512), (96, 568)], [28, 18, 12], fill="white", sw=3.6))
    s.append(ribbon([(236, 456), (176, 536), (138, 604)], [24, 16, 12], fill="white", sw=3.4))
    # Front legs reaching forward in airborne bound
    s.append(ribbon([(388, 398), (456, 456), (512, 502)], [26, 17, 12], fill="white", sw=3.6))
    s.append(ribbon([(364, 412), (434, 488), (476, 548)], [24, 16, 12], fill="white", sw=3.4))
    # Lithe arched sprinting cheetah torso
    s.append(ribbon([(186, 422), (288, 384), (394, 386)], [46, 54, 48], fill="white", sw=4.0))
    # Compact focused cheetah head with round ears & iconic tear-stripe marks
    hx, hy = 446, 344
    s.append(oval(hx - 14, hy - 34, 13, 14, fill="white", sw=3.0))
    s.append(oval(hx + 12, hy - 34, 13, 14, fill="white", sw=3.0))
    s.append(rot_oval(hx, hy, 44, 36, 10, fill="white", sw=3.8))
    s.append(oval(hx + 34, hy + 8, 16, 13, fill="white", sw=3.0))
    _eye(s, hx + 14, hy - 8, r=6.5)
    # Iconic black tear line running from inner eye to mouth
    s.append(line(hx + 16, hy, hx + 28, hy + 18, sw=3.0))
    # Distinct round cheetah spots across body & tail rings
    for sx, sy, sr in (
        (216, 416, 9), (246, 392, 10), (278, 412, 10), (308, 382, 10),
        (338, 404, 10), (366, 384, 9), (264, 434, 8), (326, 428, 8),
        (146, 392, 7), (108, 358, 7),
    ):
        s.append(oval(sx, sy, sr, sr, fill="white", sw=2.2))
    # Dust clouds & leaping meadow grass beneath sprinting paws
    cloud_puff(s, 148, 648, 96, 44, sw=2.4)
    for gx in (244, 336, 436, 504):
        _grass_tuft(s, gx, 676, h=34)
    return s


def draw_07_hippo_resting_by_savanna_river():
    """Plump cheerful hippopotamus yawning joyfully while half-submerged in a rippling savanna river."""
    s = page_frame("double")
    # Lush riverbank skyline with tall papyrus sedges & sun
    s.append(oval(446, 168, 52, 52, fill="white", sw=3.0))
    s.append(poly([(50, 386), (192, 358), (392, 368), (550, 352), (550, 466), (50, 466)], fill="white", sw=3.2))
    # Tall papyrus plumes framing left & right banks
    for px in (96, 134, 476, 512):
        s.append(line(px, 396, px, 236, sw=2.8))
        for a in range(-150, -25, 25):
            r = math.radians(a)
            s.append(line(px, 236, px + math.cos(r) * 34, 236 + math.sin(r) * 34, sw=2.0))
    # Broad sparkling savanna river spanning lower half
    s.append(poly([(50, 466), (550, 466), (550, 744), (50, 744)], fill="white", sw=3.4))
    # Giant hippo barrel back emerging from river water
    s.append(oval(236, 496, 148, 108, fill="white", sw=4.0))
    # Big blocky cheerful hippo head facing right with open yawning mouth & blunt ivory teeth
    s.append(oval(346, 376, 16, 18, fill="white", sw=3.0))
    s.append(oval(396, 372, 16, 18, fill="white", sw=3.0))
    s.append(oval(376, 434, 72, 62, fill="white", sw=4.0))
    # Upper broad snout lifted wide + lower jaw below showing big square hippo tusks!
    s.append(rot_oval(454, 434, 58, 38, -14, fill="white", sw=3.8))
    s.append(rot_oval(448, 518, 54, 28, 14, fill="white", sw=3.8))
    # Open yawning mouth cavity & chunky cartoon teeth
    s.append(oval(446, 478, 42, 22, fill="white", sw=2.6))
    for tx in (428, 456, 480):
        s.append(rrect(tx - 8, 490, 16, 20, 4, fill="white", sw=2.6))
    for tx in (436, 468):
        s.append(rrect(tx - 8, 444, 16, 18, 4, fill="white", sw=2.6))
    # Wide hippo nostrils & happy squinted eyes
    s.append(oval(468, 418, 9, 7, fill="white", sw=2.4))
    s.append(oval(492, 422, 9, 7, fill="white", sw=2.4))
    _eye(s, 374, 412, r=8)
    _eye(s, 412, 408, r=8)
    # Rippling river wave lines & floating water lily pads in foreground
    for wy in (574, 624, 678):
        s.extend(open_curve([(76, wy), (186, wy - 14), (300, wy + 12), (414, wy - 14), (524, wy)], sw=2.8))
    s.append(oval(156, 696, 44, 18, fill="white", sw=2.6))
    s.append(oval(456, 686, 48, 18, fill="white", sw=2.6))
    return s


def draw_08_tusked_warthog_by_termite_mound():
    """Plucky savanna warthog with sweeping tusks and upright flag-tail beside a tall sculpted termite cathedral mound."""
    s = page_frame("corners")
    # Rolling red-earth savanna floor
    s.append(poly([(50, 588), (244, 566), (418, 578), (550, 560), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Iconic towering sculpted savanna termite cathedral mound on right side
    mound = [
        (366, 608), (384, 486), (402, 344), (424, 212), (446, 152),
        (466, 224), (484, 296), (504, 256), (518, 376), (534, 512), (542, 608),
    ]
    s.append(poly(mound, fill="white", sw=3.8))
    # Vertical termite ventilation chimney flutes & little round openings
    s.extend(open_curve([(444, 198), (434, 386), (422, 574)], sw=2.2))
    s.extend(open_curve([(478, 316), (488, 456), (496, 574)], sw=2.2))
    for ox, oy in ((422, 446), (466, 496), (444, 548)):
        s.append(oval(ox, oy, 11, 14, fill="white", sw=2.2))
    # Warthog iconic straight-up antenna tail with tassel!
    s.append(line(126, 456, 112, 314, sw=3.4))
    s.append(oval(110, 300, 14, 18, fill="white", sw=2.8))
    # Warthog four brisk trotting legs with cloven hooves
    for lx, ly in ((144, 544), (176, 534), (274, 544), (306, 534)):
        s.append(rrect(lx, ly, 24, 108, 8, fill="white", sw=3.4))
        s.append(rrect(lx - 2, ly + 98, 28, 16, 4, fill="white", sw=2.8))
    # Stocky barrel warthog body & spiky dorsal mane along spine
    s.append(rot_oval(226, 494, 108, 66, -6, fill="white", sw=4.0))
    for k in range(6):
        mx = 154 + k * 28
        my = 434 - k * 4
        s.append(poly([(mx, my), (mx - 10, my - 26), (mx + 14, my - 4)], fill="white", sw=2.6))
    # Large shovel-shaped warthog head with facial warts & dramatic curved upper tusks!
    s.append(rot_oval(338, 476, 58, 42, 22, fill="white", sw=4.0))
    s.append(rot_oval(394, 496, 22, 26, 14, fill="white", sw=3.4))
    s.append(oval(390, 490, 5, 6, fill="white", sw=2.0))
    s.append(oval(402, 494, 5, 6, fill="white", sw=2.0))
    # Sweeping curved ivory upper tusks curling upward like handlebars
    s.append(poly([(364, 488), (424, 456), (434, 396), (404, 444), (358, 470)], fill="white", sw=3.2))
    s.append(poly([(346, 502), (388, 506), (398, 478), (376, 492)], fill="white", sw=2.8))
    # Cheek warts, upright pointed ears & lively eye
    s.append(oval(346, 496, 11, 9, fill="white", sw=2.4))
    s.append(oval(324, 484, 10, 8, fill="white", sw=2.4))
    s.append(rot_oval(304, 434, 12, 24, -18, fill="white", sw=3.0))
    s.append(rot_oval(326, 432, 12, 24, 12, fill="white", sw=3.0))
    _eye(s, 344, 462, r=7)
    for gx in (88, 226, 356, 492):
        _grass_tuft(s, gx, 686, h=30)
    return s


def draw_09_savanna_ostrich_under_golden_sun():
    """Tall proud savanna ostrich with fluffy scalloped tail plumes striding beneath a blazing African sun."""
    s = page_frame("medallion")
    # Radiant blazing savanna sun crowning upper right
    s.append(oval(436, 196, 58, 58, fill="white", sw=3.2))
    for a in range(0, 360, 45):
        r = math.radians(a)
        s.append(line(436 + math.cos(r) * 68, 196 + math.sin(r) * 68, 436 + math.cos(r) * 88, 196 + math.sin(r) * 88, sw=2.2))
    # Savanna sandy floor & clutch of 3 giant ostrich eggs in a shallow nest on left!
    s.append(poly([(68, 636), (532, 636), (506, 712), (94, 712)], fill="white", sw=3.4))
    s.append(oval(156, 654, 62, 22, fill="white", sw=3.0))
    for ex, ey in ((134, 638), (160, 632), (182, 642)):
        s.append(oval(ex, ey, 18, 24, fill="white", sw=2.8))
    # Long powerful ostrich stride legs with two-toed feet
    s.append(ribbon([(282, 474), (272, 574), (254, 668)], [18, 12, 10], fill="white", sw=3.4))
    s.append(ribbon([(318, 474), (344, 566), (378, 654)], [18, 12, 10], fill="white", sw=3.4))
    s.append(poly([(236, 668), (288, 668), (262, 656)], fill="white", sw=3.0))
    s.append(poly([(364, 654), (414, 660), (384, 642)], fill="white", sw=3.0))
    # Fluffy scalloped plume tail & big layered ostrich wing
    cloud_puff(s, 178, 396, 118, 92, sw=3.4)
    s.append(rot_oval(286, 412, 108, 78, -6, fill="white", sw=4.0))
    # Layered scalloped wing feathers across body
    wing_pts = [
        (216, 386), (274, 366), (344, 384), (356, 424), (314, 456),
        (264, 464), (218, 444), (196, 418),
    ]
    s.append(poly(wing_pts, fill="white", sw=3.2))
    for fx in (236, 274, 312):
        s.append(arc(fx, 424, 24, 28, 10, 150, sw=2.2))
    # Tall graceful S-curved ostrich neck rising high
    s.append(ribbon([(356, 378), (374, 274), (344, 186)], [28, 22, 18], fill="white", sw=3.8))
    # Expressive ostrich head with big bright eye, eyelashes, head tuft & wide flat beak
    hx, hy = 342, 168
    s.append(oval(hx, hy, 34, 28, fill="white", sw=3.8))
    s.append(poly([(hx + 28, hy - 10), (hx + 84, hy + 4), (hx + 28, hy + 18)], fill="white", sw=3.4))
    s.append(line(hx + 30, hy + 4, hx + 80, hy + 4, sw=2.2))
    _eye(s, hx + 8, hy - 4, r=9)
    # Cute head feather tufts
    s.append(line(hx - 10, hy - 26, hx - 22, hy - 48, sw=2.4))
    s.append(line(hx, hy - 28, hx - 4, hy - 52, sw=2.4))
    s.append(line(hx + 10, hy - 26, hx + 18, hy - 46, sw=2.4))
    return s


def draw_10_alert_meerkat_on_burrow_mound():
    """Trio of upright sentinel meerkats standing guard atop a sandy savanna burrow mound."""
    s = page_frame("double")
    # Big low savanna sunset sky with layered clouds
    s.append(oval(300, 266, 154, 154, fill="white", sw=2.6))
    cloud_puff(s, 156, 156, 128, 52, sw=2.4)
    cloud_puff(s, 444, 174, 124, 48, sw=2.4)
    # Large domed sandy burrow mound with dark burrow tunnel entrance at base
    mound = [
        (50, 626), (134, 544), (244, 512), (356, 512), (466, 544), (550, 626), (550, 744), (50, 744),
    ]
    s.append(poly(mound, fill="white", sw=3.8))
    s.append(oval(300, 676, 68, 48, fill="white", sw=3.6))
    s.append(oval(300, 686, 48, 32, fill="white", sw=2.4))

    def meerkat(cx, foot_y, scale=1.0, look=1):
        # Prop tail anchoring stance
        s.append(ribbon([(cx - look * 12 * scale, foot_y - 36 * scale), (cx - look * 48 * scale, foot_y - 8 * scale), (cx - look * 68 * scale, foot_y)], [12 * scale, 9 * scale, 6 * scale], fill="white", sw=3.0))
        # Upright slender pear-shaped body
        s.append(oval(cx, foot_y - 96 * scale, 38 * scale, 78 * scale, fill="white", sw=3.6))
        # Striped back bars
        for dy in (-124, -102, -80):
            s.append(line(cx - look * 32 * scale, foot_y + dy * scale, cx - look * 8 * scale, foot_y + (dy + 6) * scale, sw=2.2))
        # Soft light belly patch & folded paws tucked on chest
        s.append(oval(cx + look * 10 * scale, foot_y - 88 * scale, 22 * scale, 54 * scale, fill="white", sw=2.2))
        s.append(rot_oval(cx + look * 24 * scale, foot_y - 114 * scale, 18 * scale, 9 * scale, look * 28, fill="white", sw=2.8))
        # Feet planted firmly on mound
        s.append(oval(cx - 12 * scale, foot_y - 6 * scale, 16 * scale, 9 * scale, fill="white", sw=2.8))
        s.append(oval(cx + 16 * scale, foot_y - 6 * scale, 16 * scale, 9 * scale, fill="white", sw=2.8))
        # Alert meerkat head with dark eye-mask patches, round side ears & pointed nose
        hx, hy = cx + look * 4 * scale, foot_y - 196 * scale
        s.append(oval(hx - 28 * scale, hy - 4 * scale, 10 * scale, 12 * scale, fill="white", sw=2.8))
        s.append(oval(hx + 28 * scale, hy - 4 * scale, 10 * scale, 12 * scale, fill="white", sw=2.8))
        s.append(oval(hx, hy, 34 * scale, 30 * scale, fill="white", sw=3.6))
        # Iconic dark raccoon-like eye patches & pointed muzzle
        s.append(oval(hx - 12 * scale, hy - 4 * scale, 11 * scale, 9 * scale, fill="white", sw=2.4))
        s.append(oval(hx + 12 * scale, hy - 4 * scale, 11 * scale, 9 * scale, fill="white", sw=2.4))
        _eye(s, hx - 12 * scale, hy - 4 * scale, r=5 * scale)
        _eye(s, hx + 12 * scale, hy - 4 * scale, r=5 * scale)
        s.append(poly([(hx - 9 * scale, hy + 10 * scale), (hx + 9 * scale, hy + 10 * scale), (hx + look * 6 * scale, hy + 22 * scale)], fill="white", sw=2.6))

    # Tall center sentinel meerkat flanked by two smaller lookout pups
    meerkat(154, 566, scale=0.78, look=1)
    meerkat(446, 566, scale=0.78, look=-1)
    meerkat(300, 536, scale=1.08, look=1)
    for gx in (96, 186, 414, 504):
        _grass_tuft(s, gx, 678, h=30)
    return s


# ===========================================================================
# BIOME 2: TROPICAL RAINFOREST (11 - 20)
# ===========================================================================

def draw_11_rainforest_jaguar_on_jungle_trail():
    """Powerful rosette-spotted jaguar prowling along a mossy rainforest log draped with jungle vines."""
    s = page_frame("double")
    # Lush giant tropical jungle leaves framing top corners & hanging lianas
    for lx, ly, ang in ((108, 124, 34), (174, 96, 58), (492, 124, -34), (426, 96, -58)):
        _leaf(s, lx, ly, 78, 32, ang, sw=2.8)
    s.extend(open_curve([(86, 58), (116, 266), (92, 466)], sw=3.0))
    s.extend(open_curve([(514, 58), (484, 246), (508, 434)], sw=3.0))
    # Massive diagonal mossy fallen rainforest bridge log
    log = [(50, 586), (550, 486), (550, 594), (50, 694)]
    s.append(poly(log, fill="white", sw=4.0))
    s.extend(open_curve([(82, 624), (296, 582), (518, 538)], sw=2.2))
    # Sweeping curled jaguar tail
    s.append(ribbon([(144, 418), (94, 456), (98, 518), (144, 534)], [16, 14, 12, 10], fill="white", sw=3.4))
    # Powerful crouched prowling legs stepping smoothly down the log
    s.append(ribbon([(186, 436), (176, 514), (168, 578)], [30, 22, 16], fill="white", sw=3.6))
    s.append(ribbon([(336, 404), (356, 474), (376, 534)], [30, 22, 16], fill="white", sw=3.6))
    # Muscular sinuous jaguar torso
    s.append(rot_oval(276, 404, 122, 60, -10, fill="white", sw=4.0))
    s.append(ribbon([(216, 444), (222, 526), (236, 574)], [28, 20, 15], fill="white", sw=3.6))
    s.append(ribbon([(364, 404), (404, 466), (434, 522)], [28, 20, 15], fill="white", sw=3.6))
    # Broad square-jawed jaguar head lowered in prowling gaze
    hx, hy = 424, 356
    s.append(oval(hx - 28, hy - 42, 16, 16, fill="white", sw=3.2))
    s.append(oval(hx + 24, hy - 42, 16, 16, fill="white", sw=3.2))
    s.append(oval(hx, hy, 54, 48, fill="white", sw=4.0))
    s.append(oval(hx + 2, hy + 20, 26, 20, fill="white", sw=3.0))
    s.append(poly([(hx - 12, hy + 8), (hx + 16, hy + 8), (hx + 2, hy + 20)], fill="white", sw=2.6))
    _eye(s, hx - 18, hy - 8, r=7.5)
    _eye(s, hx + 20, hy - 8, r=7.5)
    # Signature jaguar rosette ring markings across torso (distinct from cheetah dots!)
    for rx, ry in ((204, 412), (248, 386), (294, 404), (336, 378), (266, 434), (324, 422)):
        s.append(oval(rx, ry, 16, 14, fill="white", sw=2.4))
        s.append(oval(rx, ry, 5, 5, fill="white", sw=2.0))
    # Jungle ferns springing beneath the mossy log
    for fx, fy, ang in ((144, 704, -36), (274, 686, -18), (414, 656, 24), (496, 668, 42)):
        _leaf(s, fx, fy, 56, 22, ang, sw=2.4)
    return s


def draw_12_rainbow_toucan_in_palm_canopy():
    """Vibrant keel-billed toucan with a giant banded canoe-shaped beak perched on a rainforest bough."""
    s = page_frame("arch")
    # Lush fanning tropical palm fronds radiating across the upper arch
    for lx, ly, ang in ((118, 154, -24), (186, 118, -56), (484, 154, 24), (414, 118, 56), (112, 496, -18), (488, 486, 18)):
        _leaf(s, lx, ly, 84, 30, ang, sw=2.6)
    # Sweeping tropical jungle branch across lower-middle
    s.append(ribbon([(56, 566), (266, 514), (434, 526), (544, 496)], [28, 24, 20, 16], fill="white", sw=4.0))
    # Toucan long square-tipped tail hanging neatly below branch
    s.append(poly([(164, 486), (214, 486), (194, 696), (144, 696)], fill="white", sw=3.6))
    s.append(line(184, 512, 168, 692, sw=2.2))
    # Sleek perched toucan torso & curved wing feather panel
    s.append(rot_oval(236, 412, 74, 114, 14, fill="white", sw=4.0))
    s.append(rot_oval(206, 434, 48, 86, 16, fill="white", sw=3.2))
    # Bright bib throat crescent for vibrant color-fill contrast
    s.append(rot_oval(276, 376, 42, 68, 8, fill="white", sw=2.8))
    # Gripping zygodactyl claws perched firmly on the branch
    for cx in (224, 266):
        s.append(oval(cx, 512, 12, 14, fill="white", sw=2.8))
        s.append(oval(cx + 14, 514, 10, 13, fill="white", sw=2.8))
    # Rounded toucan head with ringed eye patch
    hx, hy = 274, 276
    s.append(oval(hx, hy, 56, 54, fill="white", sw=4.0))
    s.append(oval(hx + 16, hy - 4, 22, 20, fill="white", sw=2.6))
    _eye(s, hx + 18, hy - 4, r=9)
    # Iconic giant arched rainbow toucan beak with paintable color stripe segments!
    beak = [
        (316, 234), (414, 224), (488, 256), (528, 304), (506, 326),
        (424, 314), (316, 312),
    ]
    s.append(poly(beak, fill="white", sw=4.0))
    s.append(line(320, 286, 514, 306, sw=3.0))
    # Decorative rainbow stripe dividers cleanly inside upper beak
    s.append(arc(356, 272, 16, 40, -68, 52, sw=2.4))
    s.append(arc(410, 274, 16, 40, -68, 52, sw=2.4))
    s.append(arc(462, 282, 14, 32, -68, 52, sw=2.4))
    # Tropical jungle berries hanging beneath branch
    for bx, by in ((378, 566), (402, 582), (386, 598), (418, 564)):
        s.append(oval(bx, by, 14, 14, fill="white", sw=2.6))
    return s


def draw_13_hanging_sloth_on_mossy_vine():
    """Smiling three-toed rainforest sloth hanging upside-down blissfully from a mossy liana branch."""
    s = page_frame("scroll")
    # Thick mossy diagonal jungle canopy branch spanning upper third
    s.append(ribbon([(50, 224), (244, 206), (414, 232), (550, 212)], [34, 32, 30, 26], fill="white", sw=4.2))
    # Hanging jungle leaves & tropical blossoms dangling from branch
    for lx, ly, ang in ((96, 178, -42), (174, 166, -18), (446, 176, 24), (508, 186, 46)):
        _leaf(s, lx, ly, 46, 20, ang, sw=2.6)
    # Sloth's four long curved arms & legs hugging up around the branch with 3 signature hook claws!
    s.append(ribbon([(204, 396), (176, 312), (186, 214)], [32, 26, 22], fill="white", sw=3.8))
    s.append(ribbon([(386, 396), (414, 316), (404, 224)], [32, 26, 22], fill="white", sw=3.8))
    # Fluffy round hanging sloth belly hammocked below branch
    s.append(oval(296, 434, 128, 92, fill="white", sw=4.0))
    s.append(oval(296, 444, 86, 56, fill="white", sw=2.4))
    # Front arms wrapping warmly around the branch
    s.append(ribbon([(244, 396), (222, 304), (228, 212)], [32, 26, 22], fill="white", sw=3.8))
    s.append(ribbon([(344, 396), (366, 312), (362, 224)], [32, 26, 22], fill="white", sw=3.8))
    # Curved 3-toed hook claws gripping top edge of branch
    for cx, cy in ((184, 198), (226, 196), (360, 208), (402, 210)):
        for dx in (-10, 0, 10):
            s.append(oval(cx + dx, cy, 6, 14, fill="white", sw=2.4))
    # Round sleepy smiling sloth face tilted slightly to greet the viewer
    hx, hy = 304, 344
    s.append(oval(hx, hy, 72, 62, fill="white", sw=4.0))
    s.append(oval(hx, hy + 8, 56, 44, fill="white", sw=2.6))
    # Iconic sloth bandit eye patches & blissful closed happy eyes
    s.append(rot_oval(hx - 24, hy - 2, 22, 16, -18, fill="white", sw=2.6))
    s.append(rot_oval(hx + 24, hy - 2, 22, 16, 18, fill="white", sw=2.6))
    s.append(arc(hx - 24, hy - 2, 12, 8, 195, 345, sw=2.6))
    s.append(arc(hx + 24, hy - 2, 12, 8, 195, 345, sw=2.6))
    # Cute button nose & wide gentle sloth smile
    s.append(oval(hx, hy + 10, 12, 9, fill="white", sw=2.6))
    s.append(arc(hx, hy + 18, 24, 16, 15, 165, sw=2.8))
    # Lush understory rainforest ferns & hanging vines filling bottom floor
    for fx, fy, ang in ((118, 676, -34), (236, 696, -12), (364, 696, 12), (482, 676, 34)):
        _leaf(s, fx, fy, 74, 28, ang, sw=2.6)
    return s


def draw_14_red_eyed_tree_frog_on_giant_leaf():
    """Iconic big-eyed rainforest tree frog gripping a sweeping glossy banana leaf with raindrops."""
    s = page_frame("double")
    # Giant sweeping tropical banana leaf arching diagonally across the whole canvas
    leaf_pts = [
        (56, 624), (124, 486), (254, 376), (404, 326), (534, 336),
        (486, 466), (376, 578), (224, 668), (86, 696),
    ]
    s.append(poly(leaf_pts, fill="white", sw=4.0))
    s.extend(open_curve([(68, 654), (274, 502), (512, 344)], sw=3.0))
    for k in range(5):
        mx = 156 + k * 74
        my = 588 - k * 50
        s.append(line(mx, my, mx - 42, my - 56, sw=1.8))
        s.append(line(mx, my, mx + 44, my + 52, sw=1.8))
    # Glistening round dew raindrops resting on leaf & falling from canopy
    for dx, dy, r in ((116, 154, 14), (214, 118, 12), (466, 144, 14), (154, 594, 15), (434, 412, 13)):
        s.append(oval(dx, dy, r, r * 1.15, fill="white", sw=2.4))
    # Folded muscular frog hind legs with bright suction-cup toe pads
    s.append(rot_oval(194, 444, 64, 36, -32, fill="white", sw=3.6))
    s.append(rot_oval(204, 496, 56, 22, 18, fill="white", sw=3.4))
    # Sleek hunched green tree frog torso with vertical flank stripes
    s.append(rot_oval(276, 396, 108, 64, -22, fill="white", sw=4.0))
    for sx in (236, 268, 300):
        s.append(line(sx, 362, sx + 18, 434, sw=2.4))
    # Front slender legs with three big round sticky suction-pad toes!
    s.append(ribbon([(336, 404), (366, 466), (378, 506)], [20, 15, 12], fill="white", sw=3.4))
    for dx, dy in ((-16, 6), (0, 12), (16, 6)):
        s.append(oval(378 + dx, 508 + dy, 9, 9, fill="white", sw=2.4))
    for dx, dy in ((-14, 6), (2, 12), (18, 6)):
        s.append(oval(244 + dx, 514 + dy, 9, 9, fill="white", sw=2.4))
    # Broad smiling tree frog head with HUGE iconic bulging round eyes!
    hx, hy = 356, 336
    s.append(rot_oval(hx, hy, 64, 46, -12, fill="white", sw=4.0))
    # Giant iconic bulging red-eyed domes
    s.append(oval(hx - 24, hy - 38, 30, 30, fill="white", sw=3.8))
    s.append(oval(hx + 28, hy - 42, 30, 30, fill="white", sw=3.8))
    # Vertical cat-like frog pupils inside big eyes
    s.append(oval(hx - 24, hy - 38, 8, 20, fill="white", sw=2.6))
    s.append(oval(hx + 28, hy - 42, 8, 20, fill="white", sw=2.6))
    # Wide cheerful tree-frog smile
    s.append(arc(hx + 12, hy + 10, 44, 18, 10, 165, sw=3.0))
    return s


def draw_15_scarlet_macaw_by_waterfall():
    """Spectacular scarlet macaw with long streaming tail feathers perched beside a cascading jungle waterfall."""
    s = page_frame("double")
    # Layered rocky rainforest waterfall plunging on right half of canvas
    s.append(poly([(336, 86), (550, 86), (550, 624), (326, 624)], fill="white", sw=3.4))
    # Cascading vertical waterfall ribbons & misty foam pool at bottom
    for wx in (384, 418, 456, 492):
        s.extend(open_curve([(wx, 96), (wx + 8, 312), (wx - 6, 586)], sw=2.6))
    cloud_puff(s, 424, 628, 212, 74, sw=3.2)
    s.append(poly([(50, 654), (550, 654), (550, 744), (50, 744)], fill="white", sw=3.4))
    # Sweeping jungle perch limb jutting from left edge
    s.append(ribbon([(50, 446), (176, 424), (316, 444)], [30, 24, 18], fill="white", sw=3.8))
    # Magnificent long scarlet macaw tail plumes streaming gracefully down
    s.append(poly([(164, 434), (196, 434), (164, 712), (132, 712)], fill="white", sw=3.6))
    s.append(poly([(196, 434), (222, 434), (196, 686), (170, 686)], fill="white", sw=3.2))
    # Proud upright macaw chest & layered tri-band wing feathers
    s.append(rot_oval(216, 336, 68, 108, -10, fill="white", sw=4.0))
    # Distinct layered shoulder/mid/flight feather bands (perfect for red, yellow, blue coloring!)
    s.append(rot_oval(184, 344, 44, 88, -12, fill="white", sw=3.4))
    s.append(line(156, 316, 216, 326, sw=2.6))
    s.append(line(152, 366, 214, 376, sw=2.6))
    # Gripping claws on perch
    for cx in (216, 254):
        s.append(oval(cx, 434, 11, 13, fill="white", sw=2.8))
    # Rounded macaw head, bare facial eye-patch & bold hooked parrot beak
    hx, hy = 236, 206
    s.append(oval(hx, hy, 54, 52, fill="white", sw=4.0))
    # Iconic macaw white cheek mask around eye
    s.append(oval(hx + 14, hy - 2, 26, 22, fill="white", sw=2.4))
    _eye(s, hx + 16, hy - 4, r=8)
    # Bold curved hooked macaw upper & lower beak
    s.append(poly([(hx + 42, hy - 22), (hx + 94, hy - 6), (hx + 86, hy + 42), (hx + 58, hy + 18), (hx + 40, hy + 18)], fill="white", sw=3.8))
    s.append(poly([(hx + 40, hy + 18), (hx + 68, hy + 20), (hx + 58, hy + 42), (hx + 34, hy + 34)], fill="white", sw=3.2))
    # Lush ferns & jungle flower framing bottom left
    _leaf(s, 96, 566, 58, 22, -48, sw=2.4)
    _leaf(s, 112, 624, 52, 20, -14, sw=2.4)
    return s


def draw_16_gentle_capybara_at_jungle_pool():
    """Peaceful zen capybara relaxing in a warm rainforest hot-spring pool with a tiny bird perched on its head."""
    s = page_frame("medallion")
    # Lush jungle bush wall & waterfalls behind the pool
    cloud_puff(s, 156, 266, 174, 112, sw=3.0)
    cloud_puff(s, 444, 266, 174, 112, sw=3.0)
    # Jungle pool water surface & smooth river stones bordering bank
    s.append(oval(300, 566, 226, 128, fill="white", sw=3.6))
    for rx, ry, w, h in ((114, 496, 48, 24), (486, 496, 52, 26), (134, 654, 56, 24), (466, 654, 54, 24)):
        s.append(oval(rx, ry, w, h, fill="white", sw=3.0))
    # Plump cozy loaf-shaped capybara body sitting serenely in the water
    s.append(rot_oval(256, 488, 134, 88, -6, fill="white", sw=4.0))
    # Chunky blocky square-snouted capybara head facing right with blissful closed eyes!
    s.append(rot_oval(376, 412, 74, 52, 6, fill="white", sw=4.0))
    s.append(oval(332, 366, 16, 18, fill="white", sw=3.2))
    s.append(oval(356, 362, 16, 18, fill="white", sw=3.2))
    # Peaceful zen half-closed capybara eyes & sweet blunt muzzle
    s.append(line(366, 404, 396, 404, sw=3.2))
    s.append(oval(434, 408, 7, 5, fill="white", sw=2.4))
    s.append(arc(424, 434, 22, 12, 10, 160, sw=2.6))
    # Cute miniature citrus fruit & friendly jungle bird balanced on capybara's calm head!
    s.append(oval(376, 344, 24, 20, fill="white", sw=3.0))
    _leaf(s, 396, 326, 16, 8, -32, sw=2.0, vein=False)
    # Tiny tropical bird resting happily on capybara's back
    s.append(oval(216, 386, 26, 18, fill="white", sw=2.8))
    s.append(oval(242, 372, 15, 15, fill="white", sw=2.8))
    s.append(poly([(256, 368), (272, 372), (256, 378)], fill="white", sw=2.4))
    s.append(poly([(190, 382), (168, 374), (186, 394)], fill="white", sw=2.4))
    # Gentle floating lily pads & concentric water ripples
    for wy in (574, 616):
        s.extend(open_curve([(118, wy), (224, wy + 12), (376, wy - 12), (482, wy)], sw=2.4))
    s.append(oval(424, 594, 42, 18, fill="white", sw=2.6))
    return s


def draw_17_rainforest_orangutan_swinging_high():
    """Long-armed Bornean orangutan swinging joyfully across braided jungle vines high in the rainforest canopy."""
    s = page_frame("clean")
    # High tropical canopy leaves & two diagonal jungle vines
    for lx, ly, ang in ((96, 114, 32), (192, 92, 62), (408, 92, -62), (504, 114, -32)):
        _leaf(s, lx, ly, 68, 26, ang, sw=2.6)
    s.extend(open_curve([(72, 62), (186, 224), (226, 486), (176, 738)], sw=4.0))
    s.extend(open_curve([(528, 62), (424, 244), (398, 496), (446, 738)], sw=4.0))
    # Long shaggy orangutan arms reaching high to grip both swinging vines!
    s.append(ribbon([(264, 376), (206, 286), (182, 206)], [34, 28, 22], fill="white", sw=3.8))
    s.append(ribbon([(336, 376), (394, 294), (424, 224)], [34, 28, 22], fill="white", sw=3.8))
    # Gripping hands wrapped around vines
    s.append(oval(182, 204, 22, 18, fill="white", sw=3.2))
    s.append(oval(424, 224, 22, 18, fill="white", sw=3.2))
    # Curled playful swinging legs tucked beneath torso
    s.append(ribbon([(264, 512), (226, 578), (244, 624)], [30, 24, 18], fill="white", sw=3.6))
    s.append(ribbon([(336, 512), (376, 578), (356, 624)], [30, 24, 18], fill="white", sw=3.6))
    # Round shaggy orangutan torso with furry fringe edge
    s.append(oval(300, 444, 88, 98, fill="white", sw=4.0))
    s.append(oval(300, 456, 54, 66, fill="white", sw=2.4))
    # Iconic flanged-cheek Bornean orangutan face with warm expression & shaggy crown hair
    hx, hy = 300, 316
    s.append(oval(hx, hy, 78, 66, fill="white", sw=4.0))
    s.append(oval(hx, hy + 4, 54, 52, fill="white", sw=3.0))
    # Shaggy forehead hair tuft
    s.append(poly([(hx - 34, hy - 54), (hx - 12, hy - 74), (hx + 4, hy - 58), (hx + 22, hy - 72), (hx + 36, hy - 52)], fill="white", sw=2.8))
    _eye(s, hx - 18, hy - 10, r=7)
    _eye(s, hx + 18, hy - 10, r=7)
    s.append(oval(hx, hy + 18, 28, 20, fill="white", sw=2.8))
    s.append(arc(hx, hy + 20, 18, 10, 15, 165, sw=2.6))
    # Distant misty canopy treetops far below showing exhilarating height!
    cloud_puff(s, 146, 696, 164, 74, sw=2.6)
    cloud_puff(s, 300, 706, 174, 72, sw=2.6)
    cloud_puff(s, 454, 696, 164, 74, sw=2.6)
    return s


def draw_18_woodland_tapir_in_fern_clearing():
    """Distinctive saddle-backed Malayan tapir with flexible trunk-snout foraging in a lush rainforest fern glade."""
    s = page_frame("corners")
    # Towering jungle tree trunks in background clearing
    s.append(rrect(76, 68, 56, 524, 8, fill="white", sw=3.2))
    s.append(rrect(468, 68, 56, 524, 8, fill="white", sw=3.2))
    # Rolling mossy fern clearing ground
    s.append(poly([(50, 566), (222, 544), (398, 554), (550, 540), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Tapir four sturdy legs with splay-toed forest feet
    for lx, rx in ((164, 204), (316, 356)):
        s.append(rrect(lx, 496, 40, 134, 12, fill="white", sw=3.6))
    # Iconic saddle-backed tapir body (divided into 3 clean paintable color-block panels: front, white saddle, rump!)
    s.append(rot_oval(256, 444, 134, 84, -4, fill="white", sw=4.0))
    # Crisp vertical saddle band lines across the tapir's back (signature Malayan tapir look!)
    s.append(arc(224, 444, 34, 80, -76, 76, sw=3.2))
    s.append(arc(312, 444, 34, 78, -76, 76, sw=3.2))
    # Foreground legs
    s.append(rrect(136, 506, 42, 136, 14, fill="white", sw=3.8))
    s.append(rrect(288, 506, 42, 136, 14, fill="white", sw=3.8))
    # Rounded tapir head extending into its famous flexible curved proboscis trunk-snout!
    s.append(rot_oval(392, 424, 64, 46, 18, fill="white", sw=4.0))
    s.append(ribbon([(434, 434), (476, 466), (472, 514)], [28, 22, 16], fill="white", sw=3.8))
    # White-tipped oval tapir ears & gentle eye
    s.append(oval(364, 372, 16, 22, fill="white", sw=3.2))
    s.append(oval(392, 374, 16, 22, fill="white", sw=3.2))
    _eye(s, 406, 416, r=7)
    # Lush jungle fern leaves fanning all around the clearing
    for fx, fy, ang in ((108, 668, -42), (196, 686, -18), (398, 686, 18), (486, 668, 42), (496, 548, -28)):
        _leaf(s, fx, fy, 64, 24, ang, sw=2.6)
    return s


def draw_19_dart_frog_beside_rainforest_orchid():
    """Jewel-patterned poison dart frog perched boldly beside a blooming exotic rainforest moth orchid."""
    s = page_frame("double")
    # Mossy rainforest branch crossing lower third
    s.append(ribbon([(50, 624), (266, 586), (434, 598), (550, 566)], [36, 32, 28, 24], fill="white", sw=4.0))
    # Towering exotic rainforest orchid stem arching gracefully over the right side
    s.extend(open_curve([(446, 586), (464, 412), (424, 244), (344, 152)], sw=3.4))

    def orchid_bloom(cx, cy, r=52):
        # Outer 3 pointed sepals + 2 broad round moth-orchid petals + ornate center lip
        for ang in (-90, 30, 150):
            rad = math.radians(ang)
            s.append(rot_oval(cx + math.cos(rad) * r * 0.56, cy + math.sin(rad) * r * 0.56, r * 0.46, r * 0.24, ang, fill="white", sw=2.6))
        for ang in (-18, 198):
            rad = math.radians(ang)
            s.append(rot_oval(cx + math.cos(rad) * r * 0.52, cy + math.sin(rad) * r * 0.52, r * 0.48, r * 0.36, ang, fill="white", sw=2.8))
        s.append(oval(cx, cy + r * 0.14, r * 0.26, r * 0.30, fill="white", sw=2.8))
        s.append(oval(cx, cy, r * 0.12, r * 0.12, fill="white", sw=2.2))

    orchid_bloom(344, 166, r=52)
    orchid_bloom(434, 274, r=58)
    orchid_bloom(456, 404, r=46)
    # Bold jewel-patterned dart frog perched prominently in center-left foreground
    # Folded frog hind leg
    s.append(rot_oval(166, 514, 58, 34, -22, fill="white", sw=3.6))
    s.append(rot_oval(174, 564, 48, 20, 14, fill="white", sw=3.4))
    # Sleek arched poison dart frog body with bold graphic warning blotches!
    s.append(rot_oval(236, 466, 102, 62, -26, fill="white", sw=4.0))
    # Graphic warning spots & bands across frog's back (awesome for bright electric blues/yellows!)
    for sx, sy, rx, ry in ((186, 486, 20, 14), (234, 456, 24, 16), (274, 434, 18, 13), (224, 496, 16, 12)):
        s.append(rot_oval(sx, sy, rx, ry, -20, fill="white", sw=2.4))
    # Upright front legs propping dart frog proudly
    s.append(ribbon([(284, 474), (306, 536), (314, 586)], [20, 15, 12], fill="white", sw=3.4))
    s.append(ribbon([(256, 486), (266, 548), (266, 594)], [18, 14, 11], fill="white", sw=3.2))
    # Pointed dart frog head & alert glossy eyes
    s.append(rot_oval(314, 408, 52, 36, -16, fill="white", sw=4.0))
    s.append(oval(304, 378, 16, 16, fill="white", sw=3.2))
    s.append(oval(338, 382, 16, 16, fill="white", sw=3.2))
    _eye(s, 304, 378, r=7)
    _eye(s, 338, 382, r=7)
    # Broad tropical orchid leaves at base of branch
    _leaf(s, 118, 686, 68, 24, -18, sw=2.6)
    _leaf(s, 476, 668, 72, 26, 24, sw=2.6)
    return s


def draw_20_curly_tailed_chameleon_on_branch():
    """Crested rainforest chameleon with a tight spiral curled tail zapping a fluttering dragonfly with its tongue."""
    s = page_frame("scroll")
    # Sweeping mossy branch spanning center-bottom
    s.append(ribbon([(50, 556), (244, 514), (414, 526), (550, 486)], [30, 26, 22, 18], fill="white", sw=4.0))
    # Tight iconic chameleon spiral tail coiled cleanly on left!
    spiral_pts = []
    for k in range(28):
        t = k / 27.0
        ang = t * 3.1 * math.pi + 0.4
        rad = 68 * (1.0 - 0.72 * t)
        spiral_pts.append(_clamp_pt(136 + math.cos(ang) * rad, 456 + math.sin(ang) * rad))
    s.extend(open_curve(spiral_pts, sw=4.2))
    s.append(oval(136, 456, 14, 14, fill="white", sw=3.0))
    # High-arched leaf-shaped chameleon body with vertical color-changing stripe bands!
    body = [
        (174, 466), (204, 356), (274, 294), (356, 306), (396, 366),
        (376, 456), (300, 486), (212, 488),
    ]
    s.append(poly(body, fill="white", sw=4.0))
    # Sawtooth dorsal spine crest along top of back
    for k in range(7):
        sx = 204 + k * 28
        sy = 336 - int(math.sin(k * 0.5) * 38)
        s.append(poly([(sx - 8, sy + 12), (sx, sy - 14), (sx + 10, sy + 12)], fill="white", sw=2.4))
    # Bold vertical color-changing bands across chameleon's flank
    for bx in (224, 266, 308, 348):
        s.append(line(bx, 318, bx - 6, 474, sw=2.6))
    # Mitten-like grasping chameleon legs gripping the branch
    s.append(ribbon([(226, 476), (218, 526)], [22, 18], fill="white", sw=3.4))
    s.append(ribbon([(344, 466), (354, 524)], [22, 18], fill="white", sw=3.4))
    # Helmeted casque chameleon head with iconic rotating cone turret eye!
    head = [
        (376, 336), (414, 256), (446, 312), (484, 356), (464, 404), (386, 412),
    ]
    s.append(poly(head, fill="white", sw=4.0))
    # Rotating cone turret eye
    s.append(oval(426, 344, 24, 24, fill="white", sw=3.4))
    s.append(oval(426, 344, 14, 14, fill="white", sw=2.4))
    s.append(oval(428, 344, 5, 5, fill="white", sw=2.2))
    # Long zapping sticky chameleon tongue darting toward a hovering jungle dragonfly!
    s.extend(open_curve([(474, 384), (512, 344), (516, 266), (486, 206)], sw=3.2))
    s.append(oval(482, 198, 12, 10, fill="white", sw=2.6))
    # Cute dragonfly hovering upper right
    s.append(rot_oval(454, 152, 34, 8, -24, fill="white", sw=2.4))
    s.append(rot_oval(454, 174, 30, 7, -10, fill="white", sw=2.4))
    s.append(rot_oval(496, 148, 34, 8, 22, fill="white", sw=2.4))
    s.append(rot_oval(476, 162, 10, 26, 12, fill="white", sw=2.8))
    # Jungle leaves below branch
    for lx, ly, ang in ((124, 624, -24), (274, 616, 18), (444, 608, -14)):
        _leaf(s, lx, ly, 58, 22, ang, sw=2.6)
    return s


# ===========================================================================
# BIOME 3: ALPINE PEAKS (21 - 25, Part 1A)
# ===========================================================================

def draw_21_snow_leopard_on_mountain_ledge():
    """Elusive rosette-spotted snow leopard with an ultra-fluffy tail resting atop a snowy Himalayan cliff ledge."""
    s = page_frame("double")
    # Jagged towering snow-capped Himalayan peaks across upper background
    s.append(poly([(50, 424), (168, 166), (274, 336), (398, 134), (550, 396), (550, 566), (50, 566)], fill="white", sw=3.6))
    # Crisp zigzag snowline caps on the twin peaks
    s.append(poly([(132, 244), (168, 166), (206, 232), (182, 218), (168, 242), (152, 222)], fill="white", sw=2.6))
    s.append(poly([(354, 226), (398, 134), (446, 218), (418, 206), (398, 232), (376, 208)], fill="white", sw=2.6))
    # Dramatic foreground snowy alpine cliff ledge spanning bottom third
    ledge = [(50, 536), (434, 526), (484, 586), (446, 676), (476, 744), (50, 744)]
    s.append(poly(ledge, fill="white", sw=4.0))
    s.append(line(76, 616, 414, 606, sw=2.2))
    # Ultra-thick fluffy snow leopard tail draping gracefully down over the cliff edge!
    s.append(ribbon([(134, 486), (92, 536), (98, 636), (176, 678), (274, 668)], [28, 30, 28, 26, 22], fill="white", sw=3.8))
    # Snow leopard seated/crouched majestically on the ledge facing right
    s.append(rot_oval(224, 474, 114, 66, -8, fill="white", sw=4.0))
    # Big padded snowshoe paws resting cleanly along cliff rim
    s.append(rrect(286, 496, 98, 34, 16, fill="white", sw=3.6))
    s.append(rrect(264, 514, 96, 32, 16, fill="white", sw=3.6))
    # Round furry snow leopard head with small rounded ears & calm keen gaze
    hx, hy = 344, 396
    s.append(oval(hx - 32, hy - 42, 16, 16, fill="white", sw=3.2))
    s.append(oval(hx + 28, hy - 42, 16, 16, fill="white", sw=3.2))
    s.append(oval(hx, hy, 56, 52, fill="white", sw=4.0))
    s.append(oval(hx, hy + 20, 24, 18, fill="white", sw=2.8))
    s.append(poly([(hx - 11, hy + 8), (hx + 11, hy + 8), (hx, hy + 19)], fill="white", sw=2.6))
    _eye(s, hx - 18, hy - 8, r=7.5)
    _eye(s, hx + 18, hy - 8, r=7.5)
    # Soft ringed rosettes across torso & tail
    for rx, ry in ((174, 476), (222, 446), (266, 474), (118, 604), (192, 666), (244, 666)):
        s.append(oval(rx, ry, 14, 12, fill="white", sw=2.2))
    # Swirling winter snow flurries in mountain air
    for sx, sy in ((96, 152), (288, 124), (496, 168), (504, 446)):
        s.append(poly(star_pts(sx, sy, 14, 6, 6), fill="white", sw=2.0))
    return s


def draw_22_alpine_ibex_mountain_goat():
    """Fearless alpine ibex with sweeping ridged scimitar horns balanced atop a narrow rocky peak."""
    s = page_frame("arch")
    # Crisp alpine sky clouds & far jagged range
    cloud_puff(s, 146, 156, 118, 48, sw=2.4)
    s.append(poly([(50, 624), (156, 486), (274, 594), (434, 466), (550, 608), (550, 744), (50, 744)], fill="white", sw=3.2))
    # Steep central pinnacle crag where the ibex stands heroically
    crag = [(134, 744), (212, 566), (300, 536), (388, 566), (466, 744)]
    s.append(poly(crag, fill="white", sw=4.0))
    s.append(line(300, 536, 274, 676, sw=2.4))
    s.append(line(300, 536, 356, 668, sw=2.4))
    # Ibex sure-footed alpine legs grouped closely on the summit ledge
    for lx, rx in ((224, 248), (254, 278), (314, 338), (342, 366)):
        s.append(poly([(lx, 444), (rx, 444), (rx - 4, 554), (lx + 4, 554)], fill="white", sw=3.4))
        s.append(rrect(lx + 1, 548, 22, 14, 4, fill="white", sw=2.8))
    # Stocky muscular alpine ibex torso & short upturned goat tail
    s.append(rot_oval(292, 412, 92, 54, -4, fill="white", sw=4.0))
    s.append(poly([(204, 396), (176, 366), (194, 414)], fill="white", sw=3.0))
    # Upright muscular neck, goatee beard & proud profile ibex head
    s.append(ribbon([(356, 396), (384, 336), (394, 286)], [38, 30, 24], fill="white", sw=3.8))
    s.append(rot_oval(414, 284, 46, 26, 18, fill="white", sw=3.8))
    # Iconic pointed alpine goatee beard under chin
    s.append(poly([(414, 304), (434, 344), (398, 312)], fill="white", sw=2.8))
    s.append(rot_oval(376, 266, 20, 9, -24, fill="white", sw=2.8))
    _eye(s, 412, 276, r=6.5)
    # MAGNIFICENT sweeping backward-curving ringed scimitar ibex horns!
    s.append(ribbon([(396, 264), (366, 178), (288, 136), (206, 166), (174, 224)], [24, 22, 18, 13, 8], fill="white", sw=3.8))
    s.append(ribbon([(412, 262), (386, 168), (308, 118), (222, 142)], [20, 18, 14, 9], fill="white", sw=3.4))
    # Iconic transverse horn ridges along the front horn curve
    for hx, hy, ang in ((378, 212, -20), (344, 164, -52), (286, 138, -88), (232, 152, -124)):
        r = math.radians(ang)
        s.append(line(hx - math.cos(r) * 14, hy - math.sin(r) * 14, hx + math.cos(r) * 14, hy + math.sin(r) * 14, sw=2.4))
    # Two alpine evergreen pines flanking the distant valley
    _pine_tree(s, 96, 654, h=118, w=68, sw=2.6)
    _pine_tree(s, 504, 654, h=118, w=68, sw=2.6)
    return s


def draw_23_golden_eagle_soaring_over_peaks():
    """Majestic golden eagle with full fanned wingtips soaring high above snow-dusted alpine peaks."""
    s = page_frame("medallion")
    # Towering alpine mountain peaks along bottom third of medallion
    s.append(poly([(86, 624), (176, 486), (254, 576), (344, 466), (436, 566), (514, 514), (514, 646), (86, 646)], fill="white", sw=3.4))
    # Fluffy valley clouds drifting below the eagle's wings
    cloud_puff(s, 174, 536, 134, 46, sw=2.4)
    cloud_puff(s, 434, 526, 128, 44, sw=2.4)
    # Magnificent outstretched left & right eagle wings with distinct slotted primary flight feathers!
    for side in (-1, 1):
        # Upper wing arch contour
        wing = [
            (300, 316),
            (300 + side * 78, 224),
            (300 + side * 176, 198),
            (300 + side * 234, 246),
            (300 + side * 212, 286),
            (300 + side * 224, 316),
            (300 + side * 194, 344),
            (300 + side * 154, 376),
            (300 + side * 74, 386),
        ]
        s.append(poly(wing, fill="white", sw=3.8))
        # Layered covert feather scallops inside each wing
        for k in range(4):
            fx = 300 + side * (78 + k * 34)
            fy = 296 + k * 8
            s.append(line(fx, fy - 34, fx + side * 24, fy + 48, sw=2.2))
    # Broad fanned wedge-shaped eagle tail behind torso
    tail = [(274, 412), (326, 412), (358, 514), (300, 532), (242, 514)]
    s.append(poly(tail, fill="white", sw=3.6))
    for tx in (268, 288, 312, 332):
        s.append(line(300, 418, tx, 516, sw=2.0))
    # Aerodynamic eagle torso & feathered golden legs with tucked talons
    s.append(oval(300, 356, 46, 74, fill="white", sw=4.0))
    for sx in (-20, 20):
        s.append(oval(300 + sx, 424, 14, 18, fill="white", sw=2.8))
    # Fierce noble eagle head turned in crisp right profile with curved golden raptor beak
    hx, hy = 300, 244
    s.append(oval(hx, hy, 38, 36, fill="white", sw=4.0))
    s.append(poly([(hx + 28, hy - 14), (hx + 74, hy - 4), (hx + 66, hy + 22), (hx + 44, hy + 10), (hx + 26, hy + 12)], fill="white", sw=3.6))
    _eye(s, hx + 12, hy - 4, r=7)
    s.append(line(hx + 2, hy - 14, hx + 26, hy - 10, sw=2.8))
    return s


def draw_24_grizzly_bear_by_mountain_stream():
    """Hump-shouldered alpine grizzly bear standing in a rushing mountain stream catching a leaping salmon."""
    s = page_frame("double")
    # Towering alpine peaks & evergreen forest bank behind the stream
    s.append(poly([(50, 376), (186, 174), (326, 336), (456, 196), (550, 366), (550, 524), (50, 524)], fill="white", sw=3.4))
    _pine_tree(s, 108, 496, h=156, w=84, sw=2.8)
    _pine_tree(s, 492, 496, h=156, w=84, sw=2.8)
    # Rushing mountain river with mossy boulders spanning lower third
    s.append(poly([(50, 524), (550, 524), (550, 744), (50, 744)], fill="white", sw=3.6))
    for rx, ry, w, h in ((104, 686, 56, 26), (484, 676, 62, 28)):
        s.append(oval(rx, ry, w, h, fill="white", sw=3.0))
    # Grizzly bear's sturdy rear legs wading in stream
    s.append(rrect(152, 486, 58, 128, 16, fill="white", sw=3.8))
    s.append(rrect(212, 496, 58, 126, 16, fill="white", sw=3.8))
    # Massive humped-shoulder grizzly bear torso
    s.append(rot_oval(254, 424, 128, 86, -8, fill="white", sw=4.0))
    # Front wading paw planted + right paw lifted mid-swat toward leaping fish!
    s.append(rrect(288, 486, 56, 134, 16, fill="white", sw=3.8))
    s.append(ribbon([(336, 424), (398, 466), (434, 444)], [38, 32, 26], fill="white", sw=3.8))
    s.append(oval(442, 442, 24, 20, fill="white", sw=3.2))
    # Broad rounded grizzly head with round ears, expressive snout & friendly determined eye
    hx, hy = 366, 356
    s.append(oval(hx - 32, hy - 44, 18, 18, fill="white", sw=3.2))
    s.append(oval(hx + 22, hy - 46, 18, 18, fill="white", sw=3.2))
    s.append(oval(hx, hy, 58, 54, fill="white", sw=4.0))
    s.append(rot_oval(hx + 38, hy + 12, 32, 24, 12, fill="white", sw=3.6))
    s.append(oval(hx + 64, hy + 10, 11, 9, fill="white", sw=2.8))
    _eye(s, hx + 16, hy - 8, r=7.5)
    # Leaping rainbow salmon arching dramatically out of river ripples on right!
    s.append(rot_oval(476, 514, 44, 18, -34, fill="white", sw=3.4))
    s.append(poly([(442, 536), (424, 566), (456, 558)], fill="white", sw=3.0))
    s.append(oval(500, 496, 4.5, 4.5, fill="white", sw=2.0))
    # Foaming white river splashes & currents
    for wy in (612, 668):
        s.extend(open_curve([(86, wy), (212, wy - 14), (344, wy + 12), (484, wy - 12)], sw=2.8))
    return s


def draw_25_royal_alpine_elk_at_sunrise():
    """Noble alpine bull elk with towering branched antlers bugling atop a mountain ridge at sunrise."""
    s = page_frame("corners")
    # Radiant alpine sunrise sun disc rising behind ridge
    s.append(oval(300, 316, 144, 144, fill="white", sw=2.8))
    # Layered mountain valley silhouettes & spruce trees
    s.append(poly([(50, 566), (176, 474), (300, 526), (424, 466), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.6))
    _pine_tree(s, 102, 654, h=144, w=78, sw=2.8)
    _pine_tree(s, 498, 654, h=144, w=78, sw=2.8)
    # Four stately elk legs standing firmly on foreground alpine ridge
    for lx, rx in ((198, 222), (234, 258), (318, 342), (354, 378)):
        s.append(poly([(lx, 496), (rx, 496), (rx - 4, 668), (lx + 4, 668)], fill="white", sw=3.4))
        s.append(rrect(lx + 2, 662, 20, 14, 4, fill="white", sw=2.8))
    # Strong alpine elk torso with distinctive pale rump patch & shaggy dark neck mane!
    s.append(rot_oval(286, 456, 108, 62, -6, fill="white", sw=4.0))
    s.append(oval(194, 456, 26, 36, fill="white", sw=2.4))
    # Thick shaggy elk neck mane
    mane = [(326, 412), (366, 316), (412, 326), (404, 424), (376, 476), (326, 456)]
    s.append(poly(mane, fill="white", sw=3.8))
    # Noble raised bugling elk head with upright oval ears
    s.append(rot_oval(418, 294, 46, 24, -14, fill="white", sw=3.8))
    s.append(rot_oval(376, 276, 12, 26, -34, fill="white", sw=2.8))
    _eye(s, 414, 286, r=6.5)
    # MAGNIFICENT sweeping 6-point royal alpine elk antlers fanning grandly across the sunrise!
    # Left back antler sweep
    s.append(ribbon([(388, 276), (326, 212), (244, 152), (176, 118)], [14, 12, 10, 7], fill="white", sw=3.2))
    for bx, by, tx, ty in ((356, 242, 344, 184), (308, 196, 294, 134), (254, 158, 246, 102)):
        s.append(line(bx, by, tx, ty, sw=4.0))
    # Right front antler sweep
    s.append(ribbon([(404, 272), (386, 196), (344, 136), (312, 96)], [14, 12, 10, 7], fill="white", sw=3.2))
    for bx, by, tx, ty in ((394, 224, 434, 182), (372, 174, 418, 132), (346, 138, 386, 98)):
        s.append(line(bx, by, tx, ty, sw=4.0))
    return s


PART_1A_ITEMS = [
    ("Savanna Lion on Pride Rock", "African Savanna", draw_01_savanna_lion_on_pride_rock),
    ("Tall Giraffe at Acacia Canopy", "African Savanna", draw_02_tall_giraffe_at_acacia_canopy),
    ("African Elephant at Waterhole", "African Savanna", draw_03_african_elephant_at_waterhole),
    ("Armored Rhino on Savanna Plain", "African Savanna", draw_04_armored_rhino_on_savanna_plain),
    ("Striped Zebra Grazing Plains", "African Savanna", draw_05_striped_zebra_grazing_plains),
    ("Spotted Cheetah Sprint Pose", "African Savanna", draw_06_spotted_cheetah_sprint_pose),
    ("Hippo Resting by Savanna River", "African Savanna", draw_07_hippo_resting_by_savanna_river),
    ("Tusked Warthog by Termite Mound", "African Savanna", draw_08_tusked_warthog_by_termite_mound),
    ("Savanna Ostrich Under Golden Sun", "African Savanna", draw_09_savanna_ostrich_under_golden_sun),
    ("Alert Meerkat on Burrow Mound", "African Savanna", draw_10_alert_meerkat_on_burrow_mound),
    ("Rainforest Jaguar on Jungle Trail", "Tropical Rainforest", draw_11_rainforest_jaguar_on_jungle_trail),
    ("Rainbow Toucan in Palm Canopy", "Tropical Rainforest", draw_12_rainbow_toucan_in_palm_canopy),
    ("Hanging Sloth on Mossy Vine", "Tropical Rainforest", draw_13_hanging_sloth_on_mossy_vine),
    ("Red-Eyed Tree Frog on Giant Leaf", "Tropical Rainforest", draw_14_red_eyed_tree_frog_on_giant_leaf),
    ("Scarlet Macaw by Waterfall", "Tropical Rainforest", draw_15_scarlet_macaw_by_waterfall),
    ("Gentle Capybara at Jungle Pool", "Tropical Rainforest", draw_16_gentle_capybara_at_jungle_pool),
    ("Rainforest Orangutan Swinging High", "Tropical Rainforest", draw_17_rainforest_orangutan_swinging_high),
    ("Woodland Tapir in Fern Clearing", "Tropical Rainforest", draw_18_woodland_tapir_in_fern_clearing),
    ("Dart Frog Beside Rainforest Orchid", "Tropical Rainforest", draw_19_dart_frog_beside_rainforest_orchid),
    ("Curly-Tailed Chameleon on Branch", "Tropical Rainforest", draw_20_curly_tailed_chameleon_on_branch),
    ("Snow Leopard on Mountain Ledge", "Alpine Peaks", draw_21_snow_leopard_on_mountain_ledge),
    ("Alpine Ibex Mountain Goat", "Alpine Peaks", draw_22_alpine_ibex_mountain_goat),
    ("Golden Eagle Soaring Over Peaks", "Alpine Peaks", draw_23_golden_eagle_soaring_over_peaks),
    ("Grizzly Bear by Mountain Stream", "Alpine Peaks", draw_24_grizzly_bear_by_mountain_stream),
    ("Royal Alpine Elk at Sunrise", "Alpine Peaks", draw_25_royal_alpine_elk_at_sunrise),
]
