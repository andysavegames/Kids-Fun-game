#!/usr/bin/env python3
"""
Medium Bundle 17: Rainforest Life & Jungle Canopy — Part 1A (Drawings 1-25)
Categories:
  1-10:  Toucans & Macaws
  11-20: Tree Frogs & Amphibians
  21-25: Jaguars & Jungle Cats (first 5)

Every drawing is hand-crafted with unique silhouette, pose, and clean flood-fill regions.
All non-frame shapes stay cleanly inside x=36..564, y=36..764.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
    arc,
    cloud_scroll,
    crescent_moon_poly,
    feathered_wing_fan,
    line,
    lotus_blossom,
    open_curve,
    oval,
    page_frame,
    poly,
    reg_poly,
    ribbon,
    rot_oval,
    rrect,
    smooth_poly,
    star_pts,
)


def _jungle_leaf(s, bx, by, tx, ty, width=28, veins=3, sw=3.0):
    """Pointed flood-fillable tropical leaf with central midrib and side veins."""
    dx, dy = tx - bx, ty - by
    L = math.hypot(dx, dy) or 1.0
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    pts = [
        (bx, by),
        (bx + ux * L * 0.28 + nx * width * 0.85, by + uy * L * 0.28 + ny * width * 0.85),
        (bx + ux * L * 0.65 + nx * width * 0.72, by + uy * L * 0.65 + ny * width * 0.72),
        (tx, ty),
        (bx + ux * L * 0.65 - nx * width * 0.72, by + uy * L * 0.65 - ny * width * 0.72),
        (bx + ux * L * 0.28 - nx * width * 0.85, by + uy * L * 0.28 - ny * width * 0.85),
    ]
    s.append(smooth_poly(pts, fill="white", sw=sw))
    s.append(line(bx, by, tx - ux * L * 0.08, ty - uy * L * 0.08, sw=max(2.0, sw - 0.8)))
    for k in range(1, veins + 1):
        f = k / float(veins + 1)
        mx = bx + ux * L * f
        my = by + uy * L * f
        vw = width * (0.62 - abs(f - 0.45) * 0.5)
        s.append(line(mx, my, mx + ux * L * 0.1 + nx * vw, my + uy * L * 0.1 + ny * vw, sw=1.8))
        s.append(line(mx, my, mx + ux * L * 0.1 - nx * vw, my + uy * L * 0.1 - ny * vw, sw=1.8))


def _hibiscus(s, cx, cy, r=36, sw=2.8):
    """5-petal tropical hibiscus flower with central stamen column."""
    for i in range(5):
        ang = math.radians(i * 72 - 90)
        px = cx + math.cos(ang) * r * 0.62
        py = cy + math.sin(ang) * r * 0.62
        s.append(rot_oval(px, py, r * 0.56, r * 0.42, i * 72 - 90, fill="white", sw=sw))
    s.append(oval(cx, cy, r * 0.24, r * 0.24, fill="white", sw=sw))
    s.append(line(cx, cy, cx + r * 0.28, cy - r * 0.48, sw=2.6))
    s.append(oval(cx + r * 0.28, cy - r * 0.50, 5, 5, fill="white", sw=2.2))


def _fern_frond(s, bx, by, tx, ty, pairs=6, span=26, sw=2.4):
    """Arching fern stem with paired rounded leaflets."""
    dx, dy = tx - bx, ty - by
    L = math.hypot(dx, dy) or 1.0
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    s.append(line(bx, by, tx, ty, sw=sw + 0.4))
    ang_base = math.degrees(math.atan2(dy, dx))
    for k in range(1, pairs + 1):
        f = k / float(pairs + 1)
        px = bx + dx * f
        py = by + dy * f
        w = span * (1.0 - 0.55 * f)
        for side in (-1, 1):
            lx = px + nx * side * w * 0.52 + ux * 4
            ly = py + ny * side * w * 0.52 + uy * 4
            s.append(rot_oval(lx, ly, w * 0.52, max(5.5, w * 0.24), ang_base + side * 62, fill="white", sw=sw))


def _bird_eye(s, cx, cy, r=12, sw=2.8):
    """Expressive tropical bird eye with ring, pupil, and highlight."""
    s.append(oval(cx, cy, r * 1.45, r * 1.45, fill="white", sw=sw))
    s.append(oval(cx, cy, r * 0.85, r * 0.85, fill="white", sw=sw))
    s.append(oval(cx + r * 0.14, cy, r * 0.44, r * 0.44, fill="#111111", sw=0))
    s.append(oval(cx - r * 0.22, cy - r * 0.24, max(2.4, r * 0.22), max(2.4, r * 0.22), fill="white", sw=0))


def _frog_eye(s, cx, cy, r=20, sw=3.2):
    """Large bulging red-eyed tree frog eye with vertical slit pupil."""
    s.append(oval(cx, cy, r, r, fill="white", sw=sw))
    s.append(oval(cx, cy, r * 0.72, r * 0.72, fill="white", sw=max(2.0, sw - 0.6)))
    s.append(oval(cx, cy, r * 0.22, r * 0.58, fill="#111111", sw=0))
    s.append(oval(cx - r * 0.26, cy - r * 0.26, r * 0.18, r * 0.18, fill="white", sw=0))


# ===========================================================================
# CATEGORY 1: TOUCANS & MACAWS (1 - 10)
# ===========================================================================

def draw_01_toco_toucan_branch():
    s = []
    page_frame(s, "double")
    # Canopy palm fronds in corners
    _jungle_leaf(s, 58, 128, 165, 68, width=30, veins=3)
    _jungle_leaf(s, 540, 145, 425, 76, width=32, veins=3)
    _jungle_leaf(s, 535, 625, 420, 565, width=28, veins=3)
    # Thick diagonal mossy jungle branch
    s.append(ribbon([(52, 545), (185, 515), (345, 492), (542, 465)], [22, 20, 18, 15], fill="white", sw=3.8))
    s.append(open_curve([(95, 532), (175, 516), (255, 505)], sw=2.0)[0])
    # Hanging papaya fruit on right branch
    s.append(line(475, 476, 478, 520, sw=3.0))
    s.append(oval(478, 558, 30, 42, fill="white", sw=3.4))
    s.append(oval(478, 558, 14, 24, fill="white", sw=2.2))
    # Tail feathers hanging down behind branch
    for dx, dy, ang in ((-16, 0, 102), (0, 6, 94), (16, 0, 86)):
        s.append(rot_oval(166 + dx, 578 + dy, 66, 15, ang, fill="white", sw=3.2))
    # Plump toucan body
    body_pts = [
        (178, 496), (154, 432), (166, 336), (206, 250),
        (264, 224), (308, 254), (302, 342), (282, 438), (236, 498),
    ]
    s.append(smooth_poly(body_pts, fill="white", sw=3.8))
    # Bright throat bib patch (classic Toco Toucan)
    bib_pts = [
        (232, 244), (274, 236), (304, 266), (298, 348), (264, 386), (232, 342),
    ]
    s.append(smooth_poly(bib_pts, fill="white", sw=3.0))
    # Layered folded wing with covert feathers
    s.append(rot_oval(206, 396, 86, 40, 74, fill="white", sw=3.4))
    for k in range(3):
        s.append(arc(204, 368 + k * 24, 30, 14, 10, 160, sw=2.4))
    # Iconic huge curved Toco Toucan beak with dark tip band
    beak_pts = [
        (292, 246), (376, 236), (458, 256), (512, 306),
        (492, 326), (424, 314), (344, 314), (294, 308),
    ]
    s.append(smooth_poly(beak_pts, fill="white", sw=3.8))
    # Mouth parting line & color band dividers for flood-fill
    s.extend(open_curve([(296, 286), (382, 284), (464, 294), (504, 312)], sw=2.6))
    s.append(line(326, 244, 326, 312, sw=2.6))
    s.append(line(458, 258, 452, 318, sw=3.0))
    s.append(oval(482, 296, 14, 10, fill="white", sw=2.4))
    # Eye
    _bird_eye(s, 264, 272, r=12)
    # Gripping zygodactyl claws on branch
    for cx in (224, 266):
        for off in (-10, 0, 10):
            s.append(oval(cx + off, 502, 7, 13, fill="white", sw=2.8))
    # Lower decorative jungle fern
    _fern_frond(s, 72, 718, 232, 650, pairs=5, span=26)
    _hibiscus(s, 362, 668, r=38)
    return s


def draw_02_scarlet_macaw_perch():
    s = []
    page_frame(s, "arch")
    # Vertical hanging liana vines with leaves
    s.extend(open_curve([(112, 92), (96, 230), (124, 390), (104, 560)], sw=3.0))
    _jungle_leaf(s, 106, 175, 162, 148, width=18, veins=2)
    _jungle_leaf(s, 114, 312, 66, 344, width=18, veins=2)
    s.extend(open_curve([(486, 100), (504, 260), (474, 420), (496, 610)], sw=3.0))
    _jungle_leaf(s, 492, 210, 434, 184, width=18, veins=2)
    # Horizontal notched branch
    s.append(ribbon([(72, 466), (220, 452), (380, 458), (526, 444)], [18, 17, 16, 14], fill="white", sw=3.8))
    # Extra-long cascading scarlet macaw tail plumes
    for dx, length, ang in ((-24, 230, 96), (-6, 265, 91), (14, 250, 86), (32, 210, 81)):
        s.append(rot_oval(304 + dx, 588, length * 0.48, 13, ang, fill="white", sw=3.2))
        s.append(line(304 + dx, 472, 304 + dx * 1.15, 588 + length * 0.42, sw=2.0))
    # Macaw upright body facing left
    body = [
        (250, 454), (236, 366), (254, 256), (272, 176),
        (322, 162), (364, 206), (362, 314), (344, 442), (296, 464),
    ]
    s.append(smooth_poly(body, fill="white", sw=3.8))
    # Layered banded macaw wing (3 distinct color bands!)
    wing = [
        (286, 264), (348, 254), (376, 326), (364, 434), (334, 496), (292, 438), (274, 346),
    ]
    s.append(smooth_poly(wing, fill="white", sw=3.4))
    s.extend(open_curve([(284, 326), (330, 320), (370, 328)], sw=2.8))
    s.extend(open_curve([(284, 386), (328, 378), (366, 386)], sw=2.8))
    for k in range(4):
        s.append(line(304 + k * 14, 392, 316 + k * 12, 464, sw=2.2))
    # Bare macaw cheek patch with feathered lines
    s.append(oval(278, 204, 34, 24, fill="white", sw=2.8))
    s.append(arc(282, 212, 22, 10, 10, 160, sw=2.0))
    # Hooked curved macaw upper and lower beak facing left
    upper_beak = [(248, 184), (206, 188), (184, 222), (192, 258), (212, 242), (222, 222), (248, 218)]
    s.append(smooth_poly(upper_beak, fill="white", sw=3.6))
    lower_beak = [(248, 218), (218, 224), (216, 246), (248, 244)]
    s.append(smooth_poly(lower_beak, fill="white", sw=3.2))
    # Eye
    _bird_eye(s, 274, 198, r=10)
    # Claws gripping branch
    for cx in (266, 312):
        for off in (-8, 0, 8):
            s.append(oval(cx + off, 456, 6, 12, fill="white", sw=2.8))
    # Bottom corner tropical leaves
    _jungle_leaf(s, 72, 718, 178, 630, width=26, veins=3)
    _jungle_leaf(s, 526, 718, 424, 636, width=26, veins=3)
    return s


def draw_03_emerald_toucanet_morning():
    s = []
    page_frame(s, "clean")
    # Rising morning sun in upper left sky
    s.append(oval(146, 152, 54, 54, fill="white", sw=3.4))
    for i in range(10):
        a = math.radians(i * 36)
        s.append(line(146 + math.cos(a) * 64, 152 + math.sin(a) * 64,
                      146 + math.cos(a) * 86, 152 + math.sin(a) * 86, sw=2.6))
    # Forked canopy tree branch
    s.append(ribbon([(62, 650), (192, 560), (316, 514), (498, 496)], [22, 19, 17, 12], fill="white", sw=3.8))
    s.append(ribbon([(252, 534), (368, 594), (512, 646)], [15, 13, 10], fill="white", sw=3.4))
    _jungle_leaf(s, 466, 498, 536, 428, width=24, veins=2)
    _jungle_leaf(s, 476, 632, 536, 578, width=22, veins=2)
    _jungle_leaf(s, 118, 610, 62, 524, width=26, veins=3)
    # Upright plump Emerald Toucanet perched facing right, singing!
    s.append(rot_oval(204, 574, 54, 15, 122, fill="white", sw=3.2))
    s.append(rot_oval(222, 584, 58, 14, 112, fill="white", sw=3.2))
    body = [
        (246, 512), (218, 456), (222, 372), (254, 296),
        (308, 286), (344, 326), (336, 412), (312, 488), (274, 518),
    ]
    s.append(smooth_poly(body, fill="white", sw=3.8))
    # Cheek & throat collar
    s.append(smooth_poly([(284, 306), (334, 314), (338, 368), (298, 384), (274, 344)], fill="white", sw=2.8))
    # Folded wing with scalloped feather rows
    s.append(rot_oval(258, 426, 72, 34, 72, fill="white", sw=3.2))
    for k in range(3):
        s.append(arc(256, 398 + k * 22, 26, 12, 10, 165, sw=2.2))
    # Singing open toothed beak (upper & lower mandibles open!)
    upper = [(334, 302), (402, 266), (464, 268), (488, 286), (434, 306), (336, 328)]
    s.append(smooth_poly(upper, fill="white", sw=3.4))
    lower = [(336, 336), (414, 332), (468, 352), (424, 366), (334, 354)]
    s.append(smooth_poly(lower, fill="white", sw=3.4))
    # Musical chirp lines & dewdrops
    for idx, (cx, cy) in enumerate(((506, 262), (524, 306), (506, 348))):
        s.append(arc(cx - 12, cy, 14 + idx * 4, 18, -50, 100, sw=2.6))
    # Dewdrops hanging from leaves
    for dx, dy in ((496, 466), (112, 578), (390, 650)):
        s.append(smooth_poly([(dx, dy - 14), (dx + 9, dy + 4), (dx, dy + 14), (dx - 9, dy + 4)], fill="white", sw=2.4))
    _bird_eye(s, 302, 322, r=11)
    for cx in (264, 300):
        for off in (-7, 7):
            s.append(oval(cx + off, 514, 6, 11, fill="white", sw=2.6))
    return s


def draw_04_blue_and_gold_macaw():
    s = []
    page_frame(s, "corners")
    # Swooping diagonal macaw in flight!
    # Left outstretched feathered wing (upper-left)
    feathered_wing_fan(s, 278, 328, side=-1, span=210, lift=-105, primary=7, secondary=5, sw=3.0)
    # Right outstretched feathered wing (upper-right)
    feathered_wing_fan(s, 332, 306, side=1, span=195, lift=-110, primary=7, secondary=5, sw=3.0)
    # Streaming diagonal tail feathers toward bottom-left
    for k, ang in enumerate((136, 142, 148)):
        rad = math.radians(ang)
        tx = 248 + math.cos(rad) * (105 + k * 14)
        ty = 418 + math.sin(rad) * (105 + k * 14)
        s.append(rot_oval(tx, ty, 98, 14, ang, fill="white", sw=3.2))
        s.append(line(248, 418, tx + math.cos(rad) * 78, ty + math.sin(rad) * 78, sw=2.0))
    # Streamlined swooping torso
    s.append(rot_oval(304, 356, 86, 42, -32, fill="white", sw=3.8))
    # Belly contour curve
    s.extend(open_curve([(256, 386), (308, 376), (356, 342)], sw=2.4))
    # Head facing right-downward
    s.append(oval(368, 294, 36, 32, fill="white", sw=3.6))
    s.append(oval(376, 298, 24, 18, fill="white", sw=2.4))
    # Bold hooked beak facing right
    s.append(smooth_poly([(398, 282), (440, 292), (446, 332), (424, 324), (416, 308), (394, 308)], fill="white", sw=3.4))
    s.append(smooth_poly([(394, 308), (418, 312), (414, 330), (390, 324)], fill="white", sw=3.0))
    _bird_eye(s, 376, 290, r=9)
    # Tucked flying feet
    for cx in (282, 310):
        s.append(oval(cx, 404, 10, 12, fill="white", sw=2.6))
    # Hanging rainforest orchid spray at bottom right
    s.extend(open_curve([(536, 526), (470, 566), (402, 626), (354, 704)], sw=3.2))
    for ox, oy, sc in ((458, 586, 0.72), (398, 646, 0.85), (348, 700, 0.65)):
        _hibiscus(s, ox, oy, r=36 * sc, sw=2.6)
    # Wind swoop arcs
    s.append(arc(166, 152, 62, 24, 190, 130, sw=2.4))
    s.append(arc(452, 166, 52, 20, 200, 120, sw=2.4))
    return s


def draw_05_keel_billed_toucan_feast():
    s = []
    page_frame(s, "double")
    # Hanging fruit vine on left side with plump jungle berries
    s.extend(open_curve([(114, 52), (126, 166), (112, 286), (132, 384)], sw=3.2))
    _jungle_leaf(s, 118, 124, 62, 168, width=22, veins=2)
    _jungle_leaf(s, 122, 158, 186, 118, width=24, veins=2)
    # Cluster of large flood-fillable berries hanging down
    berry_coords = [(108, 294), (138, 298), (96, 326), (124, 330), (150, 328), (112, 358), (138, 360), (124, 388)]
    for bx, by in berry_coords:
        s.append(oval(bx, by, 17, 17, fill="white", sw=3.0))
        s.append(oval(bx - 4, by - 5, 4, 4, fill="white", sw=1.8))
    # Branch coming in from right
    s.append(ribbon([(544, 548), (412, 522), (272, 536), (168, 578)], [22, 19, 17, 13], fill="white", sw=3.8))
    _jungle_leaf(s, 212, 558, 118, 646, width=28, veins=3)
    _jungle_leaf(s, 476, 534, 536, 636, width=26, veins=3)
    # Toucan leaning forward facing left to pluck a berry!
    s.append(rot_oval(462, 588, 68, 15, 62, fill="white", sw=3.2))
    s.append(rot_oval(480, 574, 60, 14, 50, fill="white", sw=3.2))
    body = [
        (344, 514), (318, 444), (314, 356), (344, 284),
        (402, 284), (446, 344), (456, 442), (432, 514), (382, 524),
    ]
    s.append(smooth_poly(body, fill="white", sw=3.8))
    # Yellow bib
    s.append(smooth_poly([(316, 332), (358, 300), (388, 346), (366, 412), (320, 392)], fill="white", sw=2.8))
    # Wing
    s.append(rot_oval(406, 424, 78, 34, 108, fill="white", sw=3.4))
    for k in range(3):
        s.append(arc(406, 396 + k * 24, 24, 12, 10, 165, sw=2.2))
    # Rainbow-striped keel-billed beak reaching left to berry!
    beak = [
        (334, 294), (254, 288), (186, 312), (146, 354),
        (178, 372), (248, 358), (330, 352),
    ]
    s.append(smooth_poly(beak, fill="white", sw=3.8))
    # Multiple rainbow color bands across keel-billed beak
    s.extend(open_curve([(328, 330), (242, 332), (160, 354)], sw=2.4))
    for xdiv, y1, y2 in ((296, 292, 354), (254, 290, 358), (212, 302, 364), (178, 322, 370)):
        s.append(line(xdiv, y1, xdiv + 6, y2, sw=2.6))
    _bird_eye(s, 356, 318, r=11)
    for cx in (356, 398):
        for off in (-8, 8):
            s.append(oval(cx + off, 524, 6, 12, fill="white", sw=2.6))
    # Bottom decorative fern
    _fern_frond(s, 84, 718, 288, 692, pairs=6, span=22)
    return s


def draw_06_hyacinth_macaw_plumes():
    s = []
    page_frame(s, "medallion")
    # Woven circular jungle vine wreath framing a regal front-three-quarter Hyacinth Macaw
    for i in range(12):
        ang = math.radians(i * 30)
        lx = 300 + math.cos(ang) * 212
        ly = 388 + math.sin(ang) * 242
        tx = 300 + math.cos(ang + 0.34) * 232
        ty = 388 + math.sin(ang + 0.34) * 262
        if 42 <= lx <= 558 and 42 <= tx <= 558 and 42 <= ly <= 758 and 42 <= ty <= 758:
            _jungle_leaf(s, lx, ly, tx, ty, width=16, veins=1, sw=2.4)
    # Thick wreath perch at bottom
    s.append(ribbon([(132, 540), (242, 558), (358, 558), (468, 540)], [16, 18, 18, 16], fill="white", sw=3.6))
    # Tail fanning down below perch
    for dx, ang in ((-24, 98), (0, 90), (24, 82)):
        s.append(rot_oval(300 + dx, 628, 72, 16, ang, fill="white", sw=3.2))
    # Broad majestic body (front 3/4 view)
    s.append(oval(300, 412, 88, 126, fill="white", sw=3.8))
    # Flanking folded wing shoulders
    s.append(rot_oval(222, 424, 92, 32, 82, fill="white", sw=3.4))
    s.append(rot_oval(378, 424, 92, 32, 98, fill="white", sw=3.4))
    # Chest feather scallops
    for row in range(4):
        for col in range(-1, 2):
            s.append(arc(300 + col * 34, 376 + row * 28, 16, 10, 0, 180, sw=2.2))
    # Round head with fanned crest plumes
    for ang_deg in (-125, -108, -90, -72, -55):
        rad = math.radians(ang_deg)
        s.append(rot_oval(300 + math.cos(rad) * 74, 246 + math.sin(rad) * 62, 28, 10, ang_deg, fill="white", sw=2.8))
    s.append(oval(300, 254, 58, 52, fill="white", sw=3.8))
    # Hyacinth Macaw bold yellow eye rings & lower-bill patch
    _bird_eye(s, 274, 246, r=11)
    _bird_eye(s, 326, 246, r=11)
    # Centered dramatic hooked front-view macaw beak
    s.append(smooth_poly([(276, 266), (300, 256), (324, 266), (314, 314), (300, 336), (286, 314)], fill="white", sw=3.6))
    s.append(arc(300, 294, 22, 14, 15, 150, sw=2.4))
    # Raised right claw holding a tropical palm nut!
    s.append(oval(346, 514, 20, 24, fill="white", sw=3.2))
    s.append(line(332, 514, 360, 514, sw=2.2))
    for off in (-9, 0, 9):
        s.append(oval(260 + off, 550, 7, 13, fill="white", sw=2.8))
        s.append(oval(346 + off, 530, 6, 10, fill="white", sw=2.6))
    return s


def draw_07_rainforest_toucan_pair():
    s = []
    page_frame(s, "scroll")
    # Arched leafy canopy bough across lower-middle
    s.append(ribbon([(56, 554), (186, 504), (300, 492), (414, 504), (544, 554)], [18, 17, 16, 17, 18], fill="white", sw=3.8))
    # Giant heart-shaped philodendron leaf centered above the pair
    heart = [
        (300, 214), (254, 144), (218, 114), (242, 76), (284, 86),
        (300, 108), (316, 86), (358, 76), (382, 114), (346, 144),
    ]
    s.append(smooth_poly(heart, fill="white", sw=3.2))
    s.append(line(300, 108, 300, 202, sw=2.2))
    # Left toucan facing right
    s.append(rot_oval(126, 578, 56, 14, 112, fill="white", sw=3.0))
    s.append(smooth_poly([(154, 504), (128, 434), (138, 344), (184, 294), (222, 316), (224, 412), (196, 502)], fill="white", sw=3.6))
    s.append(smooth_poly([(180, 310), (218, 318), (222, 386), (186, 404), (168, 358)], fill="white", sw=2.6))
    s.append(rot_oval(160, 424, 62, 26, 78, fill="white", sw=3.0))
    s.append(smooth_poly([(214, 302), (264, 298), (300, 326), (286, 346), (214, 342)], fill="white", sw=3.4))
    s.append(line(214, 326, 294, 332, sw=2.2))
    s.append(line(268, 306, 264, 342, sw=2.4))
    _bird_eye(s, 192, 326, r=9)
    # Right toucan facing left, touching beak tips!
    s.append(rot_oval(474, 578, 56, 14, 68, fill="white", sw=3.0))
    s.append(smooth_poly([(446, 504), (472, 434), (462, 344), (416, 294), (378, 316), (376, 412), (404, 502)], fill="white", sw=3.6))
    s.append(smooth_poly([(420, 310), (382, 318), (378, 386), (414, 404), (432, 358)], fill="white", sw=2.6))
    s.append(rot_oval(440, 424, 62, 26, 102, fill="white", sw=3.0))
    s.append(smooth_poly([(386, 302), (336, 298), (300, 326), (314, 346), (386, 342)], fill="white", sw=3.4))
    s.append(line(386, 326, 306, 332, sw=2.2))
    s.append(line(332, 306, 336, 342, sw=2.4))
    _bird_eye(s, 408, 326, r=9)
    # Claws on arched branch
    for cx in (176, 424):
        for off in (-8, 8):
            s.append(oval(cx + off, 508, 6, 11, fill="white", sw=2.6))
    # Lower symmetrical blossoms & foliage
    _hibiscus(s, 300, 628, r=42)
    _jungle_leaf(s, 262, 650, 142, 686, width=26, veins=3)
    _jungle_leaf(s, 338, 650, 458, 686, width=26, veins=3)
    return s


def draw_08_sunlit_macaw_guardian():
    s = []
    page_frame(s, "clean")
    # Distant jungle mountain/volcano & rising sun rays
    s.append(oval(300, 240, 64, 64, fill="white", sw=3.2))
    for i in range(9):
        a = math.radians(-160 + i * 20)
        s.append(line(300 + math.cos(a) * 74, 240 + math.sin(a) * 74,
                      300 + math.cos(a) * 145, 240 + math.sin(a) * 145, sw=2.2))
    s.append(poly([(48, 540), (156, 376), (254, 486), (376, 342), (496, 466), (552, 540)], fill="white", sw=3.2))
    # Distant misty palm silhouettes left & right
    _jungle_leaf(s, 96, 510, 56, 426, width=18, veins=1)
    _jungle_leaf(s, 96, 510, 146, 444, width=18, veins=1)
    _jungle_leaf(s, 504, 510, 456, 434, width=18, veins=1)
    _jungle_leaf(s, 504, 510, 546, 432, width=18, veins=1)
    # Foreground carved hollow tree stump on left-center
    stump = [(134, 738), (152, 518), (176, 466), (318, 466), (336, 526), (362, 738)]
    s.append(poly(stump, fill="white", sw=3.8))
    s.append(oval(246, 468, 72, 18, fill="white", sw=3.2))
    s.append(oval(238, 616, 34, 48, fill="white", sw=3.2))
    s.append(oval(238, 616, 20, 32, fill="white", sw=2.2))
    # Bark grooves on stump
    s.extend(open_curve([(184, 514), (178, 622), (168, 718)], sw=2.2))
    s.extend(open_curve([(302, 514), (310, 624), (324, 718)], sw=2.2))
    # Guardian Macaw perched atop stump facing right
    for dx, ang in ((-24, 122), (-6, 114), (12, 106)):
        s.append(rot_oval(188 + dx, 546, 78, 13, ang, fill="white", sw=3.0))
    body = [(216, 464), (202, 384), (218, 294), (264, 248), (304, 272), (304, 376), (272, 462)]
    s.append(smooth_poly(body, fill="white", sw=3.8))
    s.append(rot_oval(244, 384, 74, 30, 82, fill="white", sw=3.2))
    s.append(oval(280, 278, 24, 18, fill="white", sw=2.4))
    # Hooked beak facing right
    s.append(smooth_poly([(302, 260), (344, 266), (356, 302), (336, 314), (324, 292), (300, 292)], fill="white", sw=3.4))
    s.append(smooth_poly([(300, 292), (326, 294), (322, 312), (298, 308)], fill="white", sw=3.0))
    _bird_eye(s, 282, 274, r=9)
    for cx in (228, 266):
        s.append(oval(cx, 466, 10, 8, fill="white", sw=2.6))
    # Foreground right jungle ferns
    _fern_frond(s, 524, 728, 392, 622, pairs=5, span=26)
    _hibiscus(s, 466, 686, r=32)
    return s


def draw_09_tropical_toucan_blossom():
    s = []
    page_frame(s, "double")
    # Giant dramatic Bird-of-Paradise flower rising on left side!
    s.append(ribbon([(132, 736), (144, 578), (156, 412), (168, 286)], [14, 12, 10, 9], fill="white", sw=3.4))
    # Boat-shaped green bract (spathe)
    spathe = [(146, 294), (222, 256), (318, 244), (272, 286), (186, 312)]
    s.append(smooth_poly(spathe, fill="white", sw=3.6))
    # Spiky vibrant upright Bird-of-Paradise petals bursting out of spathe
    for tx, ty, w in ((198, 126, 18), (236, 102, 20), (278, 128, 18), (316, 168, 16)):
        _jungle_leaf(s, 224, 256, tx, ty, width=w, veins=1, sw=3.0)
    # Broad banana-like foliage around base
    _jungle_leaf(s, 128, 696, 62, 476, width=32, veins=3)
    _jungle_leaf(s, 148, 696, 266, 566, width=30, veins=3)
    # Toucan perched low-right looking UP curiously at the blossom!
    s.append(ribbon([(284, 658), (398, 628), (538, 616)], [16, 18, 20], fill="white", sw=3.6))
    s.append(rot_oval(476, 682, 54, 14, 38, fill="white", sw=3.0))
    body = [
        (366, 622), (344, 544), (364, 456), (414, 412),
        (466, 444), (476, 538), (446, 618),
    ]
    s.append(smooth_poly(body, fill="white", sw=3.8))
    s.append(smooth_poly([(364, 454), (412, 424), (434, 482), (402, 534), (356, 512)], fill="white", sw=2.8))
    s.append(rot_oval(436, 540, 68, 30, 104, fill="white", sw=3.2))
    # Upturned curved toucan beak pointing up-left toward the flower
    beak = [
        (386, 416), (324, 366), (272, 336), (242, 344),
        (264, 378), (324, 414), (376, 452),
    ]
    s.append(smooth_poly(beak, fill="white", sw=3.6))
    s.append(line(380, 434, 254, 354, sw=2.4))
    s.append(line(302, 354, 286, 388, sw=2.6))
    _bird_eye(s, 404, 448, r=11)
    for cx in (384, 422):
        s.append(oval(cx, 624, 10, 9, fill="white", sw=2.6))
    # Floating butterfly accent near flower
    s.append(rot_oval(438, 206, 28, 18, -32, fill="white", sw=2.8))
    s.append(rot_oval(466, 224, 24, 15, 25, fill="white", sw=2.8))
    s.append(oval(446, 222, 6, 18, fill="white", sw=2.6))
    return s


def draw_10_macaw_canopy_monarch():
    s = []
    page_frame(s, "corners")
    # Two staggered diagonal canopy vine-branches creating an S-composition
    s.append(ribbon([(56, 306), (196, 286), (344, 296)], [16, 15, 13], fill="white", sw=3.6))
    s.append(ribbon([(236, 534), (394, 516), (542, 534)], [14, 16, 18], fill="white", sw=3.6))
    # Upper-left Macaw perched looking right with sweeping tail left
    for dx, ang in ((-16, 110), (4, 102)):
        s.append(rot_oval(162 + dx, 412, 92, 13, ang, fill="white", sw=3.0))
    s.append(smooth_poly([(174, 286), (160, 212), (176, 138), (224, 126), (254, 174), (242, 266), (206, 290)], fill="white", sw=3.6))
    s.append(rot_oval(196, 224, 64, 26, 84, fill="white", sw=3.0))
    s.append(smooth_poly([(244, 146), (284, 154), (288, 192), (268, 184), (244, 176)], fill="white", sw=3.2))
    _bird_eye(s, 226, 156, r=9)
    # Lower-right Macaw perched looking left with sweeping tail right
    for dx, ang in ((-4, 78), (16, 70)):
        s.append(rot_oval(432 + dx, 636, 86, 13, ang, fill="white", sw=3.0))
    s.append(smooth_poly([(414, 518), (430, 444), (414, 370), (366, 358), (336, 406), (348, 498), (384, 522)], fill="white", sw=3.6))
    s.append(rot_oval(394, 456, 64, 26, 96, fill="white", sw=3.0))
    s.append(smooth_poly([(346, 378), (306, 386), (302, 424), (322, 416), (346, 408)], fill="white", sw=3.2))
    _bird_eye(s, 364, 388, r=9)
    # Hanging tropical seed pods & lush foliage balancing corners
    s.extend(open_curve([(448, 56), (456, 152), (442, 234)], sw=2.8))
    s.append(oval(442, 264, 24, 34, fill="white", sw=3.0))
    s.append(line(442, 232, 442, 296, sw=2.0))
    _jungle_leaf(s, 454, 134, 532, 92, width=22, veins=2)
    _jungle_leaf(s, 452, 168, 376, 126, width=22, veins=2)
    _hibiscus(s, 118, 668, r=38)
    _jungle_leaf(s, 154, 678, 256, 702, width=24, veins=2)
    return s


# ===========================================================================
# CATEGORY 2: TREE FROGS & AMPHIBIANS (11 - 20)
# ===========================================================================

def draw_11_red_eyed_tree_frog_leaf():
    s = []
    page_frame(s, "double")
    # Giant sweeping diagonal banana leaf across the entire page
    leaf = [
        (58, 636), (118, 456), (256, 314), (414, 224),
        (536, 186), (512, 342), (398, 498), (242, 622), (82, 692),
    ]
    s.append(smooth_poly(leaf, fill="white", sw=3.8))
    s.extend(open_curve([(68, 664), (242, 516), (402, 346), (528, 198)], sw=3.2))
    for p1, p2 in (((176, 562), (114, 496)), ((262, 484), (192, 404)), ((354, 392), (288, 318)), ((362, 412), (456, 404))):
        s.append(line(p1[0], p1[1], p2[0], p2[1], sw=2.2))
    # Iconic Red-Eyed Tree Frog perched diagonally on the leaf!
    # Folded back legs with striped thigh patches
    s.append(rot_oval(222, 446, 58, 28, -28, fill="white", sw=3.4))
    s.append(rot_oval(246, 488, 52, 22, 16, fill="white", sw=3.2))
    # Plump curved amphibian back & belly
    body = [
        (196, 424), (218, 346), (286, 286), (366, 272),
        (414, 306), (398, 368), (326, 424), (244, 452),
    ]
    s.append(smooth_poly(body, fill="white", sw=3.8))
    # Tiger-stripe flank ribs for fun coloring!
    for k in range(4):
        x0 = 248 + k * 24
        y0 = 398 - k * 14
        s.append(line(x0, y0, x0 + 14, y0 + 26, sw=2.6))
    # Wide smiling mouth
    s.extend(open_curve([(352, 342), (386, 336), (408, 318)], sw=2.8))
    # Huge bulging red eyes
    _frog_eye(s, 336, 272, r=24)
    _frog_eye(s, 386, 276, r=22)
    # Front arms + splayed suction-pad toes gripping the leaf
    s.append(ribbon([(342, 374), (376, 426), (404, 446)], [14, 12, 10], fill="white", sw=3.2))
    for tx, ty in ((384, 466), (406, 472), (428, 458), (434, 438)):
        s.append(line(402, 446, tx, ty, sw=2.8))
        s.append(oval(tx, ty, 9, 9, fill="white", sw=2.6))
    # Back suction toes
    for tx, ty in ((276, 514), (298, 512), (314, 498)):
        s.append(line(282, 486, tx, ty, sw=2.6))
        s.append(oval(tx, ty, 8, 8, fill="white", sw=2.4))
    # Shimmering dewdrops on leaf & floating overhead
    for dx, dy, r in ((128, 566, 13), (464, 272, 11), (146, 214, 14)):
        s.append(oval(dx, dy, r, r * 1.15, fill="white", sw=2.8))
        s.append(oval(dx - r * 0.3, dy - r * 0.3, 3.5, 3.5, fill="white", sw=1.8))
    # Corner fern
    _fern_frond(s, 536, 728, 366, 654, pairs=5, span=24)
    return s


def draw_12_poison_dart_frog_glade():
    s = []
    page_frame(s, "clean")
    # Mossy forest-floor boulder
    boulder = [(66, 656), (92, 536), (204, 486), (398, 488), (508, 542), (534, 656), (496, 726), (104, 726)]
    s.append(smooth_poly(boulder, fill="white", sw=3.8))
    s.extend(open_curve([(124, 578), (242, 558), (384, 568), (478, 594)], sw=2.4))
    # Bracket mushrooms growing on left & right of boulder
    for mx, my, rx, ry in ((118, 514, 46, 22), (482, 504, 42, 20), (452, 468, 30, 14)):
        s.append(oval(mx, my, rx, ry, fill="white", sw=3.2))
        s.append(arc(mx, my + 2, rx * 0.72, ry * 0.55, 0, 180, sw=2.0))
    # Curling fern fiddleheads in background
    for sx, cx, dir_x in ((108, 128, 1), (492, 472, -1)):
        s.extend(open_curve([(sx, 494), (sx - dir_x * 16, 344), (cx, 224), (cx + dir_x * 26, 244)], sw=3.4))
        s.append(oval(cx + dir_x * 14, 248, 22, 22, fill="white", sw=3.0))
        s.append(oval(cx + dir_x * 14, 248, 10, 10, fill="white", sw=2.4))
    # Side-profile Poison Dart Frog perched proudly on top of boulder!
    s.append(rot_oval(216, 444, 54, 28, -22, fill="white", sw=3.4))
    s.append(ribbon([(216, 468), (264, 496), (294, 498)], [12, 10, 8], fill="white", sw=3.2))
    body = [
        (178, 434), (194, 348), (274, 294), (366, 296),
        (424, 344), (416, 396), (344, 434), (246, 456),
    ]
    s.append(smooth_poly(body, fill="white", sw=3.8))
    # Iconic bold Poison Dart Frog dorsal blotches & geometric spots!
    for px, py, rx, ry, ang in (
        (254, 342, 26, 18, -18), (318, 336, 28, 18, 8),
        (286, 386, 24, 15, -6), (356, 378, 22, 14, 18), (220, 392, 18, 13, -30),
    ):
        s.append(rot_oval(px, py, rx, ry, ang, fill="white", sw=2.8))
    # Front leg stepping onto rock
    s.append(ribbon([(364, 404), (382, 468), (414, 496)], [13, 11, 9], fill="white", sw=3.4))
    for ox in (-10, 4, 18):
        s.append(oval(418 + ox, 498, 7, 6, fill="white", sw=2.4))
    # Alert dark dart-frog eye
    _bird_eye(s, 378, 336, r=12)
    s.extend(open_curve([(368, 384), (402, 378), (420, 366)], sw=2.6))
    # Overhead jungle canopy leaves
    _jungle_leaf(s, 298, 62, 198, 166, width=28, veins=3)
    _jungle_leaf(s, 302, 62, 404, 166, width=28, veins=3)
    return s


def draw_13_raindrop_leaf_frog():
    s = []
    page_frame(s, "scroll")
    # Giant arching elephant-ear umbrella leaf sheltering the frog from rain!
    s.append(ribbon([(474, 728), (464, 526), (434, 336), (366, 232)], [14, 12, 11, 9], fill="white", sw=3.6))
    umbrella = [
        (82, 332), (126, 226), (228, 158), (344, 156),
        (434, 212), (484, 308), (424, 286), (336, 266), (228, 274), (138, 304),
    ]
    s.append(smooth_poly(umbrella, fill="white", sw=3.8))
    # Umbrella leaf ribs
    for tx, ty in ((132, 266), (218, 196), (318, 184), (414, 236)):
        s.append(line(326, 256, tx, ty, sw=2.4))
    # Plump falling raindrops splashing around the umbrella leaf!
    drops = [
        (114, 112), (186, 86), (284, 78), (394, 92), (476, 134),
        (78, 412), (96, 512), (518, 388), (506, 488), (522, 586),
    ]
    for dx, dy in drops:
        s.append(smooth_poly([(dx, dy - 18), (dx + 11, dy + 4), (dx, dy + 16), (dx - 11, dy + 4)], fill="white", sw=2.6))
    # Splash puddle ripples at bottom
    s.append(oval(300, 686, 212, 42, fill="white", sw=3.4))
    s.append(oval(300, 686, 148, 24, fill="white", sw=2.4))
    # Mossy stone stepping pad inside puddle
    s.append(oval(266, 634, 118, 44, fill="white", sw=3.6))
    # Cute front-facing tree frog sitting dry under the leaf!
    s.append(oval(266, 548, 72, 66, fill="white", sw=3.8))
    s.append(oval(266, 564, 44, 42, fill="white", sw=2.6))  # Belly patch
    # Folded knees left & right
    s.append(rot_oval(196, 584, 38, 24, -36, fill="white", sw=3.4))
    s.append(rot_oval(336, 584, 38, 24, 36, fill="white", sw=3.4))
    # Front hands resting on knees
    s.append(ribbon([(226, 546), (222, 608)], [11, 9], fill="white", sw=3.2))
    s.append(ribbon([(306, 546), (310, 608)], [11, 9], fill="white", sw=3.2))
    for cx in (222, 310):
        for off in (-9, 0, 9):
            s.append(oval(cx + off, 616, 6, 6, fill="white", sw=2.4))
    # Big smiling head & eyes looking up at the rain
    s.append(oval(266, 476, 66, 46, fill="white", sw=3.8))
    _frog_eye(s, 232, 434, r=21)
    _frog_eye(s, 300, 434, r=21)
    s.append(arc(266, 474, 38, 22, 15, 150, sw=3.0))
    return s


def draw_14_emerald_canopy_frog():
    s = []
    page_frame(s, "clean")
    # Two lush bromeliad plant rosettes (bottom-left & bottom-right)
    for bx, by in ((142, 636), (456, 612)):
        for ang_deg in (-140, -112, -85, -58, -32):
            rad = math.radians(ang_deg)
            _jungle_leaf(s, bx, by, bx + math.cos(rad) * 102, by + math.sin(rad) * 102, width=17, veins=1, sw=2.8)
        s.append(oval(bx, by, 42, 22, fill="white", sw=3.2))
        s.append(oval(bx, by - 4, 26, 12, fill="white", sw=2.2))
    # Dynamic leap motion arc dotted curve connecting left to right bromeliad
    s.append(arc(302, 478, 178, 146, 200, 140, sw=2.4))
    # Mid-air leaping Emerald Canopy Frog!
    # Stretched back legs trailing down-left
    s.append(ribbon([(252, 362), (186, 436), (138, 496)], [16, 12, 9], fill="white", sw=3.4))
    s.append(ribbon([(272, 382), (218, 456), (174, 526)], [15, 11, 9], fill="white", sw=3.4))
    # Webbed hind feet splayed wide
    for fx, fy in ((134, 502), (170, 532)):
        s.append(poly([(fx, fy), (fx - 32, fy + 24), (fx - 12, fy + 38), (fx + 14, fy + 26)], fill="white", sw=2.8))
    # Streamlined leaping torso angled up-right
    s.append(rot_oval(304, 316, 86, 44, -36, fill="white", sw=3.8))
    s.append(rot_oval(314, 332, 60, 22, -36, fill="white", sw=2.4))
    # Outstretched front arms reaching up-right
    s.append(ribbon([(344, 274), (402, 232), (446, 206)], [13, 10, 8], fill="white", sw=3.4))
    s.append(ribbon([(364, 306), (424, 286), (464, 278)], [12, 10, 8], fill="white", sw=3.4))
    for fx, fy in ((448, 204), (466, 278)):
        for dy in (-14, 0, 14):
            s.append(line(fx, fy, fx + 18, fy + dy, sw=2.4))
            s.append(oval(fx + 20, fy + dy, 6, 6, fill="white", sw=2.2))
    # Bulging joyful eyes & smile
    _frog_eye(s, 334, 246, r=20)
    _frog_eye(s, 372, 266, r=19)
    s.extend(open_curve([(352, 308), (382, 294), (396, 278)], sw=2.6))
    # Hovering jungle dragonfly target upper-right!
    s.append(rot_oval(476, 132, 34, 9, -28, fill="white", sw=2.4))
    s.append(rot_oval(482, 152, 28, 8, 12, fill="white", sw=2.4))
    s.append(line(446, 148, 524, 124, sw=3.2))
    s.append(oval(444, 148, 9, 9, fill="white", sw=2.6))
    # Canopy clouds in top-left
    cloud_scroll(s, 148, 124, scale=0.95, sw=2.8)
    return s


def draw_15_golden_mantella_frog():
    s = []
    page_frame(s, "corners")
    # Quiet forest pond water ripples at bottom
    s.append(oval(300, 656, 230, 64, fill="white", sw=3.2))
    # Blooming jungle water-lily right of log
    lotus_blossom(s, 444, 624, scale=0.92, sw=3.0)
    # Stacked smooth river pebbles on left
    s.append(oval(128, 668, 52, 24, fill="white", sw=3.2))
    s.append(oval(124, 634, 38, 18, fill="white", sw=3.2))
    s.append(oval(128, 608, 24, 13, fill="white", sw=3.0))
    # Curled mossy hollow log spanning center
    s.append(ribbon([(84, 524), (224, 488), (386, 496), (506, 536)], [34, 38, 36, 30], fill="white", sw=3.8))
    s.append(oval(506, 536, 18, 30, fill="white", sw=3.4))
    s.append(oval(506, 536, 9, 16, fill="white", sw=2.4))
    s.extend(open_curve([(132, 514), (242, 498), (372, 508)], sw=2.2))
    # Rounded Golden Mantella frog perched atop mossy log facing left
    s.append(rot_oval(358, 434, 52, 26, 26, fill="white", sw=3.4))
    body = [
        (386, 424), (376, 342), (312, 294), (232, 302),
        (184, 356), (194, 412), (264, 446), (344, 456),
    ]
    s.append(smooth_poly(body, fill="white", sw=3.8))
    # Elegant golden-mantella dorsal stripe & flank line
    s.extend(open_curve([(216, 364), (274, 342), (354, 362)], sw=2.6))
    s.extend(open_curve([(206, 398), (274, 386), (344, 404)], sw=2.4))
    # Front arm resting on mossy log
    s.append(ribbon([(236, 418), (218, 476), (186, 494)], [13, 11, 9], fill="white", sw=3.4))
    for ox in (-14, 0, 12):
        s.append(oval(182 + ox, 498, 6, 6, fill="white", sw=2.4))
    _bird_eye(s, 232, 342, r=12)
    # Lush overhanging ferns & hanging jungle blossoms above
    _fern_frond(s, 58, 126, 254, 218, pairs=6, span=26)
    _fern_frond(s, 542, 134, 356, 224, pairs=6, span=26)
    _hibiscus(s, 304, 124, r=36)
    return s


def draw_16_monstera_dew_frog():
    s = []
    page_frame(s, "double")
    # Giant centered Monstera Deliciosa leaf with iconic split fenestrations!
    s.append(ribbon([(300, 742), (300, 626)], [14, 11], fill="white", sw=3.6))
    monstera = [
        (300, 636), (186, 616), (92, 536), (68, 414),
        (86, 274), (156, 152), (242, 86), (300, 66),
        (358, 86), (444, 152), (514, 274), (532, 414),
        (508, 536), (414, 616),
    ]
    s.append(smooth_poly(monstera, fill="white", sw=4.0))
    # Central midrib & lateral veins
    s.append(line(300, 102, 300, 632, sw=3.2))
    # Characteristic oval Monstera fenestration cutouts (great coloring contrast cells!)
    cutouts = [
        (164, 266, 46, 16, -24), (146, 376, 54, 18, -10), (166, 486, 48, 16, 14),
        (436, 266, 46, 16, 24), (454, 376, 54, 18, 10), (434, 486, 48, 16, -14),
    ]
    for cx, cy, rx, ry, ang in cutouts:
        s.append(rot_oval(cx, cy, rx, ry, ang, fill="white", sw=3.2))
    # Cheerful frog peeking directly over the center of the Monstera leaf!
    # Frog round torso peeking behind the upper-center cutout
    s.append(oval(300, 392, 92, 76, fill="white", sw=4.0))
    s.append(oval(300, 416, 58, 46, fill="white", sw=2.6))
    # Big smiling head
    s.append(oval(300, 316, 86, 56, fill="white", sw=4.0))
    _frog_eye(s, 254, 264, r=24)
    _frog_eye(s, 346, 264, r=24)
    s.append(arc(300, 314, 52, 28, 15, 150, sw=3.2))
    # Two cute frog hands gripping the center leaf rim
    for side in (-1, 1):
        hx = 300 + side * 86
        s.append(oval(hx, 372, 22, 16, fill="white", sw=3.2))
        for k in (-12, 0, 12):
            s.append(oval(hx + side * 12, 372 + k, 7, 7, fill="white", sw=2.4))
    # Dewdrops sparkling on leaf tips
    for dx, dy in ((214, 156), (392, 152), (242, 558), (362, 558)):
        s.append(oval(dx, dy, 11, 13, fill="white", sw=2.6))
    return s


def draw_17_blue_dart_frog_perch():
    s = []
    page_frame(s, "arch")
    # Giant spotted jungle toadstool mushroom occupying lower half
    s.append(ribbon([(276, 728), (288, 608), (300, 514)], [42, 34, 30], fill="white", sw=3.8))
    # Under-gill arc & gill lines
    s.append(oval(300, 502, 178, 52, fill="white", sw=3.4))
    for i in range(-6, 7):
        s.append(line(300 + i * 16, 504, 300 + i * 24, 534, sw=2.0))
    # Domed mushroom cap with playful flood-fill spots
    cap = [(108, 496), (138, 404), (218, 356), (300, 344), (382, 356), (462, 404), (492, 496), (300, 474)]
    s.append(smooth_poly(cap, fill="white", sw=4.0))
    for sx, sy, sr in ((174, 444, 22), (248, 396, 18), (356, 398, 20), (424, 446, 22), (304, 434, 16)):
        s.append(oval(sx, sy, sr, sr * 0.85, fill="white", sw=2.6))
    # Front-three-quarter Blue Dart Frog perched proudly on mushroom cap!
    s.append(rot_oval(236, 342, 36, 22, -24, fill="white", sw=3.2))
    s.append(rot_oval(364, 342, 36, 22, 24, fill="white", sw=3.2))
    s.append(oval(300, 304, 68, 56, fill="white", sw=3.8))
    # Marbled dart-frog spots on back & head
    for sx, sy, r in ((276, 294, 11), (324, 294, 11), (300, 276, 10), (300, 326, 13)):
        s.append(oval(sx, sy, r, r * 0.85, fill="white", sw=2.4))
    # Front legs planted firmly on cap
    s.append(ribbon([(258, 322), (248, 368)], [10, 8], fill="white", sw=3.0))
    s.append(ribbon([(342, 322), (352, 368)], [10, 8], fill="white", sw=3.0))
    _bird_eye(s, 268, 264, r=12)
    _bird_eye(s, 332, 264, r=12)
    s.append(arc(300, 296, 28, 14, 15, 150, sw=2.6))
    # Hovering dragonfly overhead
    s.append(rot_oval(244, 156, 44, 11, -18, fill="white", sw=2.6))
    s.append(rot_oval(356, 156, 44, 11, 18, fill="white", sw=2.6))
    s.append(rot_oval(252, 178, 36, 9, 12, fill="white", sw=2.6))
    s.append(rot_oval(348, 178, 36, 9, -12, fill="white", sw=2.6))
    s.append(oval(300, 184, 8, 36, fill="white", sw=3.0))
    s.append(oval(300, 142, 12, 11, fill="white", sw=2.8))
    # Small flanking forest floor mushrooms
    for mx, my, rx in ((116, 672, 36), (484, 672, 36)):
        s.append(rrect(mx - 12, my, 24, 52, 8, fill="white", sw=3.0))
        s.append(oval(mx, my, rx, 22, fill="white", sw=3.2))
    return s


def draw_18_glass_frog_rainforest():
    s = []
    page_frame(s, "clean")
    # Vertical rainforest philodendron stem & huge drooping translucent-ribbed leaf
    s.append(ribbon([(174, 64), (186, 366), (176, 732)], [14, 16, 18], fill="white", sw=3.6))
    leaf = [
        (190, 214), (298, 144), (424, 146), (512, 236),
        (526, 392), (464, 558), (356, 654), (256, 626), (194, 496),
    ]
    s.append(smooth_poly(leaf, fill="white", sw=3.8))
    s.extend(open_curve([(192, 266), (344, 362), (466, 514)], sw=2.6))
    for p1, p2 in (((278, 318), (386, 206)), ((344, 362), (476, 318)), ((306, 344), (242, 488))):
        s.append(line(p1[0], p1[1], p2[0], p2[1], sw=2.0))
    # Cluster of translucent frog eggs tucked on lower-right leaf rim!
    s.append(oval(414, 544, 54, 44, fill="white", sw=2.8))
    for ex, ey in ((394, 532), (416, 524), (438, 536), (398, 556), (422, 558), (442, 558), (414, 542)):
        s.append(oval(ex, ey, 11, 11, fill="white", sw=2.4))
        s.append(oval(ex, ey, 4, 4, fill="#111111", sw=0))
    # Glass Frog clinging vertically to the stem facing right, guarding the eggs!
    s.append(rot_oval(224, 412, 48, 22, -52, fill="white", sw=3.2))
    s.append(rot_oval(216, 344, 66, 40, -82, fill="white", sw=3.8))
    # Subtle glass-frog translucent heart/belly swirl window!
    s.append(oval(220, 354, 24, 34, fill="white", sw=2.4))
    s.append(oval(220, 344, 12, 12, fill="white", sw=2.2))
    # Gripping front & hind toes wrapping around stem
    for ty in (284, 316, 438, 464):
        s.append(ribbon([(202, ty), (168, ty - 6)], [8, 6], fill="white", sw=2.8))
        s.append(oval(162, ty - 6, 7, 7, fill="white", sw=2.4))
    # Large golden glass-frog eyes looking toward egg clutch
    _frog_eye(s, 232, 276, r=19)
    _frog_eye(s, 206, 266, r=17)
    # Left side companion leaves
    _jungle_leaf(s, 166, 174, 68, 122, width=26, veins=2)
    _jungle_leaf(s, 172, 586, 66, 532, width=28, veins=3)
    return s


def draw_19_spotted_jungle_toad():
    s = []
    page_frame(s, "double")
    # Shallow rainforest puddle with concentric ripples at bottom
    s.append(oval(300, 656, 226, 62, fill="white", sw=3.4))
    s.append(oval(300, 656, 156, 36, fill="white", sw=2.4))
    s.append(oval(300, 656, 86, 16, fill="white", sw=2.0))
    # Tall cattail reeds framing left and right
    for sx, cy in ((94, 246), (132, 316), (468, 296), (506, 228)):
        s.append(line(sx, 636, sx, cy - 42, sw=3.2))
        s.append(rrect(sx - 12, cy, 24, 86, 12, fill="white", sw=3.2))
    _jungle_leaf(s, 94, 636, 54, 434, width=14, veins=1)
    _jungle_leaf(s, 506, 636, 546, 434, width=14, veins=1)
    # Chubby Spotted Jungle Toad sitting proudly on a wide flat lily-pad bank!
    s.append(oval(300, 566, 164, 48, fill="white", sw=3.6))
    # Heavy rounded toad body
    toad = [
        (178, 544), (168, 444), (218, 366), (300, 344),
        (382, 366), (432, 444), (422, 544), (300, 566),
    ]
    s.append(smooth_poly(toad, fill="white", sw=4.0))
    # Textured toad throat sac & belly band
    s.append(oval(300, 488, 76, 54, fill="white", sw=2.8))
    # Playful toad spots across shoulders & cheeks
    for sx, sy, rx, ry in (
        (206, 448, 16, 12), (394, 448, 16, 12), (222, 496, 14, 11),
        (378, 496, 14, 11), (264, 386, 13, 10), (336, 386, 13, 10),
    ):
        s.append(oval(sx, sy, rx, ry, fill="white", sw=2.4))
    # Wide grumpy-cute toad mouth & prominent brow ridges
    s.extend(open_curve([(234, 442), (300, 456), (366, 442)], sw=3.2))
    _frog_eye(s, 246, 358, r=22)
    _frog_eye(s, 354, 358, r=22)
    # Stout webbed front feet
    for side in (-1, 1):
        fx = 300 + side * 86
        s.append(oval(fx, 548, 34, 18, fill="white", sw=3.2))
        s.append(line(fx - 12, 548, fx - 18, 564, sw=2.2))
        s.append(line(fx + 12, 548, fx + 18, 564, sw=2.2))
    # Buzzing jungle fly overhead with loop-de-loop trail!
    s.extend(open_curve([(232, 234), (274, 174), (344, 194), (316, 246), (288, 214)], sw=2.2))
    s.append(oval(286, 212, 12, 8, fill="white", sw=2.8))
    s.append(rot_oval(276, 198, 14, 7, -38, fill="white", sw=2.4))
    s.append(rot_oval(296, 198, 14, 7, 38, fill="white", sw=2.4))
    return s


def draw_20_misty_leaf_tree_frog():
    s = []
    page_frame(s, "scroll")
    # Nighttime misty sky with crescent moon & twinkling jungle stars
    s.append(crescent_moon_poly(434, 142, 48, sw=3.4))
    for sx, sy, sr in ((132, 118, 16), (226, 94, 12), (336, 122, 14), (496, 216, 12)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.44, 5), fill="white", sw=2.4))
    cloud_scroll(s, 178, 194, scale=1.05, sw=2.8)
    cloud_scroll(s, 412, 256, scale=0.88, sw=2.8)
    # Sweeping spiral vine hanging from top-left to mid-right
    s.append(ribbon([(56, 366), (176, 396), (318, 414), (454, 384), (528, 326)], [14, 15, 16, 13, 9], fill="white", sw=3.6))
    # Spiral curly tendril on left
    s.extend(open_curve([(112, 384), (92, 444), (126, 474), (146, 448), (124, 434)], sw=2.8))
    # Peaceful tree frog curled horizontally resting on the spiral vine!
    s.append(rot_oval(296, 362, 88, 46, -4, fill="white", sw=3.8))
    s.append(rot_oval(236, 396, 44, 22, -14, fill="white", sw=3.2))
    s.append(rot_oval(348, 396, 36, 18, 12, fill="white", sw=3.2))
    # Big half-closed sleepy eyes & peaceful smile
    for ex in (334, 372):
        s.append(oval(ex, 324, 18, 18, fill="white", sw=3.2))
        s.append(arc(ex, 326, 13, 8, 10, 160, sw=2.6))
    s.extend(open_curve([(348, 356), (376, 352), (388, 342)], sw=2.4))
    # Quiet moonlit rainforest pond & giant lily pads below
    s.append(line(54, 566, 546, 566, sw=3.0))
    for lx, ly, rx, ry in ((168, 636, 86, 32), (398, 656, 98, 36), (274, 706, 68, 22)):
        s.append(oval(lx, ly, rx, ry, fill="white", sw=3.2))
        s.append(line(lx, ly, lx + rx * 0.85, ly - ry * 0.3, sw=2.4))
    lotus_blossom(s, 398, 634, scale=0.72, sw=2.8)
    return s


# ===========================================================================
# CATEGORY 3: JAGUARS & JUNGLE CATS (21 - 25)
# ===========================================================================

def draw_21_majestic_jaguar_portrait():
    s = []
    page_frame(s, "double")
    # Lush palm fronds fanning behind the jaguar portrait
    for ang_deg in (-155, -130, -105, -75, -50, -25, 25, 155):
        rad = math.radians(ang_deg)
        _jungle_leaf(s, 300 + math.cos(rad) * 110, 390 + math.sin(rad) * 110,
                     300 + math.cos(rad) * 242, 390 + math.sin(rad) * 260, width=26, veins=2, sw=2.8)
    # Powerful Jaguar neck & gracefully rounded broad shoulders
    neck = [(146, 728), (156, 594), (218, 536), (382, 536), (444, 594), (454, 728)]
    s.append(smooth_poly(neck, fill="white", sw=3.8))
    # Rounded jaguar ears with inner ear patches
    for side in (-1, 1):
        s.append(oval(300 + side * 124, 232, 44, 46, fill="white", sw=3.8))
        s.append(oval(300 + side * 120, 234, 24, 26, fill="white", sw=2.6))
    # Majestic broad Jaguar head silhouette
    head = [
        (166, 376), (176, 264), (242, 212), (300, 204),
        (358, 212), (424, 264), (434, 376), (402, 488),
        (344, 544), (256, 544), (198, 488),
    ]
    s.append(smooth_poly(head, fill="white", sw=4.0))
    # Cheek puffs & chin
    s.append(oval(256, 466, 46, 34, fill="white", sw=3.2))
    s.append(oval(344, 466, 46, 34, fill="white", sw=3.2))
    s.append(oval(300, 506, 36, 24, fill="white", sw=3.0))
    # Bold nose bridge & triangular jaguar nose
    s.append(poly([(272, 412), (328, 412), (300, 456)], fill="white", sw=3.4))
    s.append(line(300, 456, 300, 486, sw=3.0))
    # Fierce expressive cat eyes
    for side in (-1, 1):
        ex = 300 + side * 62
        s.append(smooth_poly([(ex - 30, 344), (ex, 322), (ex + 30, 344), (ex, 364)], fill="white", sw=3.4))
        s.append(oval(ex, 344, 11, 15, fill="#111111", sw=0))
        s.append(oval(ex - 4, 338, 4, 4, fill="white", sw=0))
    # Iconic ringed Jaguar rosette spots cleanly spaced on forehead, cheeks & chest!
    rosettes = [
        (300, 256, 17), (246, 274, 15), (354, 274, 15),
        (194, 392, 14), (406, 392, 14), (218, 430, 12), (382, 430, 12),
        (226, 616, 20), (300, 604, 22), (374, 616, 20), (264, 678, 18), (336, 678, 18),
    ]
    for rx, ry, r in rosettes:
        s.append(oval(rx, ry, r, r * 0.88, fill="white", sw=2.6))
        s.append(oval(rx, ry, r * 0.44, r * 0.38, fill="white", sw=2.2))
    # Crisp whiskers left & right
    for side in (-1, 1):
        for dy in (-10, 4, 18):
            s.append(line(300 + side * 86, 466 + dy, 300 + side * 166, 458 + dy * 1.3, sw=2.4))
    return s


def draw_22_prowling_jungle_ocelot():
    s = []
    page_frame(s, "clean")
    # Fallen mossy tree trunk spanning lower canvas
    s.append(ribbon([(52, 578), (218, 548), (394, 554), (546, 586)], [34, 32, 30, 34], fill="white", sw=3.8))
    s.extend(open_curve([(86, 574), (236, 556), (416, 566)], sw=2.2))
    # Forest-floor ferns below trunk
    _fern_frond(s, 72, 724, 228, 646, pairs=5, span=22)
    _fern_frond(s, 528, 724, 372, 646, pairs=5, span=22)
    _hibiscus(s, 300, 684, r=32)
    # Full-body prowling Ocelot walking left along the log!
    # Long banded tail curving gracefully behind on right
    s.append(ribbon([(418, 404), (476, 372), (512, 314), (492, 266)], [14, 13, 11, 9], fill="white", sw=3.4))
    for tx, ty in ((454, 384), (488, 348), (506, 302)):
        s.append(oval(tx, ty, 8, 8, fill="white", sw=2.4))
    # Back legs & front prowling legs
    s.append(ribbon([(388, 434), (412, 496), (434, 546)], [20, 14, 12], fill="white", sw=3.4))
    s.append(ribbon([(344, 444), (334, 502), (344, 546)], [19, 14, 12], fill="white", sw=3.4))
    s.append(ribbon([(236, 434), (244, 496), (236, 544)], [18, 13, 12], fill="white", sw=3.4))
    s.append(ribbon([(198, 424), (166, 486), (144, 538)], [17, 13, 12], fill="white", sw=3.4))
    # Sleek elongated feline body
    body = [
        (184, 424), (218, 356), (312, 346), (404, 362),
        (434, 412), (404, 456), (314, 464), (214, 454),
    ]
    s.append(smooth_poly(body, fill="white", sw=3.8))
    # Signature Ocelot chain-link elongated coat stripes!
    for cx, cy, rx, ry, ang in (
        (256, 396, 32, 12, -12), (336, 392, 36, 12, 6), (392, 404, 24, 11, 18),
        (294, 432, 28, 10, -4), (366, 434, 24, 10, 10),
    ):
        s.append(rot_oval(cx, cy, rx, ry, ang, fill="white", sw=2.6))
    # Head facing left, alert ears
    s.append(oval(184, 314, 16, 22, fill="white", sw=3.2))
    s.append(oval(156, 322, 14, 20, fill="white", sw=3.2))
    s.append(oval(158, 366, 46, 38, fill="white", sw=3.8))
    s.append(oval(118, 382, 20, 16, fill="white", sw=3.2))
    _bird_eye(s, 146, 356, r=9)
    for dy in (-6, 4, 14):
        s.append(line(108, 384 + dy, 68, 382 + dy * 1.4, sw=2.2))
    # Canopy leaves hanging overhead
    _jungle_leaf(s, 86, 62, 174, 166, width=26, veins=3)
    _jungle_leaf(s, 294, 58, 256, 178, width=24, veins=2)
    _jungle_leaf(s, 488, 62, 404, 164, width=26, veins=3)
    return s


def draw_23_spotted_panther_canopy():
    s = []
    page_frame(s, "arch")
    # Massive thick canopy limb crossing horizontally at mid-height
    s.append(ribbon([(54, 444), (218, 412), (388, 416), (546, 452)], [30, 32, 30, 28], fill="white", sw=4.0))
    # Dangling spotted tail hanging straight down from the branch!
    s.append(ribbon([(144, 424), (124, 536), (138, 646), (176, 696)], [14, 13, 12, 10], fill="white", sw=3.4))
    for ty in (494, 554, 614, 668):
        s.append(oval(132 if ty < 650 else 156, ty, 8, 8, fill="white", sw=2.4))
    # Dangling back leg & front paw lazily draped over branch!
    s.append(ribbon([(206, 424), (202, 514), (214, 566)], [19, 15, 14], fill="white", sw=3.4))
    s.append(ribbon([(388, 414), (402, 504), (392, 558)], [19, 15, 14], fill="white", sw=3.4))
    # Lounging relaxed spotted panther body resting atop branch!
    body = [
        (134, 416), (156, 336), (256, 306), (366, 314),
        (434, 366), (424, 414), (288, 426),
    ]
    s.append(smooth_poly(body, fill="white", sw=4.0))
    # Rosette spots across lounging flank
    for sx, sy, r in ((204, 366, 16), (266, 352, 18), (328, 356, 17), (382, 376, 15), (242, 396, 14), (308, 396, 14)):
        s.append(oval(sx, sy, r, r * 0.85, fill="white", sw=2.6))
        s.append(oval(sx, sy, r * 0.42, r * 0.36, fill="white", sw=2.0))
    # Head resting lazily facing right with sleepy content eyes
    s.append(oval(406, 294, 16, 20, fill="white", sw=3.2))
    s.append(oval(454, 296, 16, 20, fill="white", sw=3.2))
    s.append(oval(434, 344, 48, 42, fill="white", sw=3.8))
    s.append(oval(466, 364, 22, 18, fill="white", sw=3.2))
    s.append(arc(426, 336, 12, 7, 15, 150, sw=2.8))
    s.append(arc(458, 336, 12, 7, 15, 150, sw=2.8))
    # Hanging vines & tropical flowers below branch
    s.extend(open_curve([(298, 444), (286, 566), (308, 696)], sw=2.8))
    _hibiscus(s, 304, 656, r=38)
    _jungle_leaf(s, 294, 536, 246, 578, width=20, veins=2)
    _jungle_leaf(s, 482, 466, 532, 594, width=24, veins=2)
    return s


def draw_24_mossy_branch_margay():
    s = []
    page_frame(s, "scroll")
    # Thick vertical vine-wrapped rainforest tree trunk on left!
    s.append(ribbon([(132, 54), (146, 384), (126, 742)], [58, 54, 64], fill="white", sw=4.0))
    # Diagonal vine wrapping around tree trunk
    for y0 in (136, 306, 486, 636):
        s.append(ribbon([(76, y0), (142, y0 + 44), (202, y0 + 78)], [9, 9, 8], fill="white", sw=3.0))
    # Side leafy branch jutting right
    s.append(ribbon([(196, 246), (344, 206), (512, 174)], [16, 13, 9], fill="white", sw=3.4))
    _jungle_leaf(s, 356, 202, 442, 114, width=24, veins=2)
    _jungle_leaf(s, 446, 186, 526, 256, width=24, veins=2)
    # Agile Margay climbing HEAD-FIRST DOWN the vertical tree trunk!
    # Oversized balancing tail sweeping upward into S-curve
    s.append(ribbon([(256, 326), (324, 294), (376, 334), (434, 306), (464, 246)], [14, 13, 12, 10, 9], fill="white", sw=3.4))
    # Hind legs gripping high on trunk
    s.append(ribbon([(246, 344), (192, 314), (168, 336)], [18, 14, 12], fill="white", sw=3.4))
    # Vertical stretched Margay body heading downward
    s.append(rot_oval(256, 434, 96, 44, 82, fill="white", sw=3.8))
    # Bold Margay stripes & spots
    for sx, sy, rx, ry in ((246, 386, 16, 12), (266, 426, 18, 12), (252, 468, 16, 12), (278, 396, 12, 10)):
        s.append(oval(sx, sy, rx, ry, fill="white", sw=2.6))
    # Front paws reaching down & gripping bark
    s.append(ribbon([(236, 496), (194, 544), (176, 574)], [16, 12, 11], fill="white", sw=3.4))
    s.append(ribbon([(274, 504), (254, 566), (222, 594)], [15, 12, 11], fill="white", sw=3.4))
    # Cute huge-eyed Margay head peering downward-right!
    s.append(oval(246, 536, 16, 20, fill="white", sw=3.2))
    s.append(oval(312, 528, 16, 20, fill="white", sw=3.2))
    s.append(oval(286, 572, 46, 40, fill="white", sw=3.8))
    _bird_eye(s, 272, 576, r=12)
    _bird_eye(s, 308, 572, r=12)
    s.append(poly([(284, 594), (304, 594), (294, 608)], fill="white", sw=2.6))
    # Forest floor fern & blossom bottom-right
    _fern_frond(s, 528, 728, 334, 656, pairs=5, span=26)
    _hibiscus(s, 456, 616, r=36)
    return s


def draw_25_sunlit_jaguar_wreath():
    s = []
    page_frame(s, "medallion")
    # Decorative botanical wreath ring of hibiscus blooms & jungle leaves
    for i in range(10):
        ang = math.radians(i * 36)
        cx = 300 + math.cos(ang) * 206
        cy = 400 + math.sin(ang) * 246
        if i % 2 == 0:
            _hibiscus(s, cx, cy, r=30, sw=2.6)
        else:
            tx = 300 + math.cos(ang + 0.25) * 228
            ty = 400 + math.sin(ang + 0.25) * 268
            if 42 <= tx <= 558 and 42 <= ty <= 758:
                _jungle_leaf(s, cx, cy, tx, ty, width=18, veins=1, sw=2.6)
    # Playful seated Jaguar cub centered inside wreath!
    # Curled spotted tail wrapping around base
    s.append(ribbon([(366, 554), (424, 544), (434, 496), (406, 474)], [13, 12, 11, 9], fill="white", sw=3.4))
    # Seated round cub torso
    s.append(oval(300, 488, 78, 86, fill="white", sw=3.8))
    s.append(oval(300, 504, 44, 58, fill="white", sw=2.6))
    # Front straight cub legs & big cute paws
    s.append(ribbon([(264, 454), (258, 566)], [18, 16], fill="white", sw=3.4))
    s.append(ribbon([(336, 454), (342, 566)], [18, 16], fill="white", sw=3.4))
    s.append(oval(256, 578, 24, 14, fill="white", sw=3.4))
    s.append(oval(344, 578, 24, 14, fill="white", sw=3.4))
    # Cub head with big ears & playful spots
    s.append(oval(236, 266, 26, 30, fill="white", sw=3.6))
    s.append(oval(364, 266, 26, 30, fill="white", sw=3.6))
    s.append(oval(300, 336, 84, 72, fill="white", sw=4.0))
    _bird_eye(s, 268, 332, r=14)
    _bird_eye(s, 332, 332, r=14)
    s.append(poly([(284, 358), (316, 358), (300, 380)], fill="white", sw=3.0))
    s.append(arc(284, 382, 16, 12, 0, 180, sw=2.8))
    s.append(arc(316, 382, 16, 12, 0, 180, sw=2.8))
    # Forehead & shoulder rosettes
    for sx, sy, r in ((300, 294, 12), (254, 298, 10), (346, 298, 10), (234, 488, 12), (366, 488, 12)):
        s.append(oval(sx, sy, r, r * 0.85, fill="white", sw=2.4))
    return s


PART_1A_ITEMS = [
    ("Toco Toucan on Canopy Branch", "Toucans & Macaws", draw_01_toco_toucan_branch),
    ("Scarlet Macaw Perch", "Toucans & Macaws", draw_02_scarlet_macaw_perch),
    ("Emerald Toucanet Morning", "Toucans & Macaws", draw_03_emerald_toucanet_morning),
    ("Blue-and-Gold Macaw", "Toucans & Macaws", draw_04_blue_and_gold_macaw),
    ("Keel-Billed Toucan Feast", "Toucans & Macaws", draw_05_keel_billed_toucan_feast),
    ("Hyacinth Macaw Plumes", "Toucans & Macaws", draw_06_hyacinth_macaw_plumes),
    ("Rainforest Toucan Pair", "Toucans & Macaws", draw_07_rainforest_toucan_pair),
    ("Sunlit Macaw Guardian", "Toucans & Macaws", draw_08_sunlit_macaw_guardian),
    ("Tropical Toucan Blossom", "Toucans & Macaws", draw_09_tropical_toucan_blossom),
    ("Macaw Canopy Monarch", "Toucans & Macaws", draw_10_macaw_canopy_monarch),
    ("Red-Eyed Tree Frog Leaf", "Tree Frogs & Amphibians", draw_11_red_eyed_tree_frog_leaf),
    ("Poison Dart Frog Glade", "Tree Frogs & Amphibians", draw_12_poison_dart_frog_glade),
    ("Raindrop Leaf Frog", "Tree Frogs & Amphibians", draw_13_raindrop_leaf_frog),
    ("Emerald Canopy Frog", "Tree Frogs & Amphibians", draw_14_emerald_canopy_frog),
    ("Golden Mantella Frog", "Tree Frogs & Amphibians", draw_15_golden_mantella_frog),
    ("Monstera Dew Frog", "Tree Frogs & Amphibians", draw_16_monstera_dew_frog),
    ("Blue Dart Frog Perch", "Tree Frogs & Amphibians", draw_17_blue_dart_frog_perch),
    ("Glass Frog Rainforest", "Tree Frogs & Amphibians", draw_18_glass_frog_rainforest),
    ("Spotted Jungle Toad", "Tree Frogs & Amphibians", draw_19_spotted_jungle_toad),
    ("Misty Leaf Tree Frog", "Tree Frogs & Amphibians", draw_20_misty_leaf_tree_frog),
    ("Majestic Jaguar Portrait", "Jaguars & Jungle Cats", draw_21_majestic_jaguar_portrait),
    ("Prowling Jungle Ocelot", "Jaguars & Jungle Cats", draw_22_prowling_jungle_ocelot),
    ("Spotted Panther Canopy", "Jaguars & Jungle Cats", draw_23_spotted_panther_canopy),
    ("Mossy Branch Margay", "Jaguars & Jungle Cats", draw_24_mossy_branch_margay),
    ("Sunlit Jaguar Wreath", "Jaguars & Jungle Cats", draw_25_sunlit_jaguar_wreath),
]
