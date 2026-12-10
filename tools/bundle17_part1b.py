#!/usr/bin/env python3
"""
Medium Bundle 17: Rainforest Life & Jungle Canopy — Part 1B (Drawings 26-50)
Categories:
  26-30: Jaguars & Jungle Cats (second 5)
  31-40: Sloths & Canopy Monkeys
  41-50: Morpho Butterflies & Beetles

Every drawing is hand-crafted with unique silhouette, pose, and clean flood-fill regions.
All non-frame shapes stay cleanly inside x=36..564, y=36..764.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle17_part1a import _bird_eye, _fern_frond, _hibiscus, _jungle_leaf
from bundle_uniqueness import (
    arc,
    cloud_scroll,
    crescent_moon_poly,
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


def _sloth_face(s, cx, cy, r=52, sleeping=False, sw=3.6):
    """Charming sloth face with signature tear-drop eye masks and gentle smile."""
    s.append(oval(cx, cy, r, r * 0.86, fill="white", sw=sw))
    # Signature sloth raccoon-like cheek/eye masks
    s.append(rot_oval(cx - r * 0.44, cy - r * 0.04, r * 0.34, r * 0.22, -24, fill="white", sw=2.6))
    s.append(rot_oval(cx + r * 0.44, cy - r * 0.04, r * 0.34, r * 0.22, 24, fill="white", sw=2.6))
    if sleeping:
        s.append(arc(cx - r * 0.40, cy - r * 0.04, r * 0.16, r * 0.10, 15, 150, sw=2.6))
        s.append(arc(cx + r * 0.40, cy - r * 0.04, r * 0.16, r * 0.10, 15, 150, sw=2.6))
    else:
        for side in (-1, 1):
            ex = cx + side * r * 0.40
            s.append(oval(ex, cy - r * 0.06, r * 0.13, r * 0.13, fill="#111111", sw=0))
            s.append(oval(ex - 2.5, cy - r * 0.10, 3.0, 3.0, fill="white", sw=0))
    # Button nose & sweet wide sloth smile
    s.append(oval(cx, cy + r * 0.12, r * 0.16, r * 0.11, fill="white", sw=2.8))
    s.append(arc(cx, cy + r * 0.20, r * 0.36, r * 0.22, 15, 150, sw=2.8))


def _sloth_claw_hook(s, cx, cy, up=True, sw=2.8):
    """Three curved sloth claws gripping a branch."""
    dy = -1 if up else 1
    for off in (-11, 0, 11):
        s.append(oval(cx + off, cy, 6.5, 14, fill="white", sw=sw))
        s.append(line(cx + off, cy + dy * 10, cx + off + 3, cy + dy * 16, sw=2.2))


# ===========================================================================
# CATEGORY 3: JAGUARS & JUNGLE CATS (26 - 30)
# ===========================================================================

def draw_26_rainforest_clouded_cat():
    s = []
    page_frame(s, "clean")
    # Distant rolling rainforest canopy treetops & misty sky
    for cx, cy, rx, ry in ((128, 434, 82, 66), (254, 412, 96, 74), (410, 424, 92, 68), (496, 466, 58, 54)):
        s.append(oval(cx, cy, rx, ry, fill="white", sw=2.8))
    cloud_scroll(s, 174, 134, scale=0.92, sw=2.6)
    cloud_scroll(s, 432, 166, scale=0.82, sw=2.6)
    # Rocky jungle cliff outcrop in foreground
    cliff = [(48, 738), (48, 566), (176, 514), (356, 518), (456, 566), (546, 656), (546, 738)]
    s.append(poly(cliff, fill="white", sw=3.8))
    s.extend(open_curve([(96, 616), (236, 578), (398, 608)], sw=2.4))
    # Clouded Leopard perched alertly facing right with curled tufted tail!
    s.append(ribbon([(174, 456), (104, 424), (82, 344), (118, 286)], [16, 15, 13, 12], fill="white", sw=3.4))
    s.append(oval(122, 278, 18, 14, fill="white", sw=3.0))
    # Seated alert hindquarters & front straight legs
    body = [
        (166, 512), (156, 404), (218, 326), (318, 314),
        (366, 376), (344, 466), (274, 516),
    ]
    s.append(smooth_poly(body, fill="white", sw=3.8))
    # Signature large cloud-shaped saddle markings!
    for cx, cy, rx, ry, ang in ((232, 412, 36, 26, -18), (304, 404, 34, 24, 14), (242, 468, 28, 20, 6)):
        s.append(rot_oval(cx, cy, rx, ry, ang, fill="white", sw=2.8))
    # Front upright legs on cliff ledge
    s.append(ribbon([(316, 414), (336, 486), (344, 524)], [18, 14, 13], fill="white", sw=3.4))
    s.append(ribbon([(352, 404), (382, 476), (396, 522)], [17, 13, 12], fill="white", sw=3.4))
    # Head turned right watching the canopy
    s.append(oval(324, 254, 16, 20, fill="white", sw=3.2))
    s.append(oval(376, 256, 16, 20, fill="white", sw=3.2))
    s.append(oval(356, 304, 48, 42, fill="white", sw=3.8))
    s.append(oval(392, 322, 22, 16, fill="white", sw=3.2))
    _bird_eye(s, 368, 294, r=10)
    # Cliffside ferns
    _fern_frond(s, 72, 728, 226, 656, pairs=5, span=24)
    _hibiscus(s, 456, 676, r=34)
    return s


def draw_27_royal_amazon_jaguar():
    s = []
    page_frame(s, "double")
    # Stepped Amazon jungle river bank & shimmering water below
    s.append(poly([(48, 526), (226, 516), (318, 548), (48, 566)], fill="white", sw=3.4))
    s.append(line(48, 566, 552, 566, sw=3.4))
    # Water reflection ripples & floating lily pads
    for rx, ry, w in ((384, 616, 114), (242, 656, 146), (412, 686, 98), (186, 712, 112)):
        s.append(oval(rx, ry, w, 14, fill="white", sw=2.4))
    lotus_blossom(s, 474, 626, scale=0.82, sw=2.8)
    # Riverbank tall reeds & fronds on left
    for sx, tx, ty in ((74, 56, 286), (104, 126, 256), (518, 544, 296)):
        _jungle_leaf(s, sx, 544, tx, ty, width=16, veins=1, sw=2.6)
    # Royal Amazon Jaguar leaning down to drink peacefully at the river!
    # Tail curving upward on left
    s.append(ribbon([(132, 366), (86, 306), (104, 236), (156, 226)], [14, 13, 11, 9], fill="white", sw=3.4))
    # Hindquarters standing high on left bank
    s.append(ribbon([(154, 412), (144, 488), (154, 534)], [22, 15, 13], fill="white", sw=3.4))
    s.append(ribbon([(202, 416), (212, 488), (206, 534)], [20, 14, 13], fill="white", sw=3.4))
    # Bent front forelegs lowering shoulders toward the water
    s.append(ribbon([(316, 434), (308, 498), (288, 546)], [18, 14, 12], fill="white", sw=3.4))
    # Sloped muscular body leaning down-right
    body = [
        (134, 376), (176, 314), (274, 326), (366, 386),
        (386, 444), (326, 466), (226, 446), (148, 424),
    ]
    s.append(smooth_poly(body, fill="white", sw=3.8))
    # Rosettes on sloped back
    for sx, sy, r in ((186, 366, 15), (242, 366, 17), (298, 386, 16), (222, 408, 14), (276, 422, 14)):
        s.append(oval(sx, sy, r, r * 0.85, fill="white", sw=2.6))
        s.append(oval(sx, sy, r * 0.4, r * 0.35, fill="white", sw=2.0))
    # Lowered jaguar head drinking right over the water surface!
    s.append(oval(364, 412, 15, 18, fill="white", sw=3.2))
    s.append(oval(398, 476, 48, 42, fill="white", sw=3.8))
    s.append(oval(426, 514, 24, 18, fill="white", sw=3.2))
    _bird_eye(s, 404, 466, r=9)
    # Drinking ripples right under muzzle
    s.append(oval(426, 568, 48, 12, fill="white", sw=2.6))
    s.append(oval(426, 568, 24, 6, fill="white", sw=2.0))
    # Overhead jungle branch & hanging blossoms
    s.append(ribbon([(256, 98), (398, 114), (542, 92)], [14, 13, 12], fill="white", sw=3.4))
    _jungle_leaf(s, 366, 114, 312, 198, width=22, veins=2)
    _hibiscus(s, 456, 166, r=34)
    return s


def draw_28_twilight_ocelot_stalk():
    s = []
    page_frame(s, "corners")
    # Starry twilight sky with large crescent moon
    s.append(crescent_moon_poly(146, 144, 52, sw=3.4))
    for sx, sy, sr in ((266, 102, 14), (376, 86, 16), (484, 134, 14), (424, 186, 11)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 5), fill="white", sw=2.4))
    # Fluttering night jungle moth upper-right that the ocelot is watching!
    s.append(rot_oval(396, 266, 44, 26, -24, fill="white", sw=3.0))
    s.append(rot_oval(466, 266, 44, 26, 24, fill="white", sw=3.0))
    s.append(rot_oval(404, 306, 30, 18, 22, fill="white", sw=2.8))
    s.append(rot_oval(458, 306, 30, 18, -22, fill="white", sw=2.8))
    s.append(oval(431, 286, 10, 28, fill="white", sw=3.0))
    # Ocelot crouched low in ambush posture facing up-right!
    s.append(ribbon([(124, 544), (72, 504), (66, 434), (108, 396)], [14, 13, 11, 9], fill="white", sw=3.4))
    body = [
        (114, 544), (138, 454), (242, 436), (346, 466),
        (388, 526), (344, 588), (218, 594), (128, 578),
    ]
    s.append(smooth_poly(body, fill="white", sw=3.8))
    # Stretched front paws crouched low
    s.append(ribbon([(344, 544), (414, 566), (466, 576)], [16, 13, 12], fill="white", sw=3.4))
    # Elongated Ocelot coat bands
    for cx, cy, rx, ry, ang in ((194, 496, 30, 11, -14), (266, 494, 34, 12, 8), (232, 544, 28, 10, 2)):
        s.append(rot_oval(cx, cy, rx, ry, ang, fill="white", sw=2.6))
    # Alert head tilted upward looking at moth
    s.append(oval(338, 412, 16, 20, fill="white", sw=3.2))
    s.append(oval(388, 418, 16, 20, fill="white", sw=3.2))
    s.append(oval(372, 466, 46, 40, fill="white", sw=3.8))
    _bird_eye(s, 386, 454, r=11)
    # Tall jungle sawgrass blades rising across foreground bottom!
    for bx, tx, ty in (
        (68, 96, 546), (114, 152, 578), (168, 146, 558), (224, 266, 598),
        (294, 272, 574), (356, 398, 604), (424, 454, 564), (488, 526, 526), (528, 488, 548),
    ):
        s.append(poly([(bx - 16, 738), (tx, ty), (bx + 16, 738)], fill="white", sw=3.0))
    return s


def draw_29_foliage_framed_jaguar():
    s = []
    page_frame(s, "scroll")
    # Background jungle log across lower third
    s.append(ribbon([(52, 596), (300, 586), (548, 596)], [46, 44, 46], fill="white", sw=3.8))
    # Stealthy Jaguar head & shoulders peeking directly out from parted giant jungle leaves!
    s.append(oval(218, 256, 28, 32, fill="white", sw=3.6))
    s.append(oval(382, 256, 28, 32, fill="white", sw=3.6))
    s.append(oval(300, 366, 106, 94, fill="white", sw=4.0))
    # Big peeking feline eyes
    for side in (-1, 1):
        ex = 300 + side * 46
        s.append(smooth_poly([(ex - 26, 356), (ex, 336), (ex + 26, 356), (ex, 374)], fill="white", sw=3.4))
        s.append(oval(ex, 356, 10, 14, fill="#111111", sw=0))
        s.append(oval(ex - 3, 350, 3.5, 3.5, fill="white", sw=0))
    s.append(poly([(278, 396), (322, 396), (300, 424)], fill="white", sw=3.2))
    s.append(oval(274, 434, 28, 20, fill="white", sw=2.8))
    s.append(oval(326, 434, 28, 20, fill="white", sw=2.8))
    # Forehead rosettes
    for sx, sy, r in ((300, 304, 14), (248, 312, 12), (352, 312, 12)):
        s.append(oval(sx, sy, r, r * 0.85, fill="white", sw=2.4))
    # Giant elephant-ear foliage framing LEFT & RIGHT curtains!
    _jungle_leaf(s, 58, 412, 224, 156, width=54, veins=4, sw=3.6)
    _jungle_leaf(s, 542, 412, 376, 156, width=54, veins=4, sw=3.6)
    _jungle_leaf(s, 58, 556, 214, 466, width=48, veins=3, sw=3.6)
    _jungle_leaf(s, 542, 556, 386, 466, width=48, veins=3, sw=3.6)
    # Two big padded jaguar paws gripping the top of the foreground log!
    for side in (-1, 1):
        px = 300 + side * 98
        s.append(oval(px, 566, 44, 30, fill="white", sw=3.8))
        for off in (-18, 0, 18):
            s.append(line(px + off, 568, px + off, 594, sw=2.6))
    # Hanging orchid blooms framing bottom corners
    _hibiscus(s, 118, 686, r=36)
    _hibiscus(s, 482, 686, r=36)
    _jungle_leaf(s, 300, 732, 226, 656, width=24, veins=2)
    _jungle_leaf(s, 300, 732, 374, 656, width=24, veins=2)
    return s


def draw_30_canopy_big_cat_scout():
    s = []
    page_frame(s, "double")
    # Ancient stepped mossy Mayan/Aztec jungle temple stone platform at bottom!
    s.append(rrect(68, 656, 464, 72, 6, fill="white", sw=3.8))
    s.append(rrect(114, 586, 372, 70, 6, fill="white", sw=3.8))
    s.append(rrect(164, 524, 272, 62, 6, fill="white", sw=3.8))
    # Carved geometric step-fret relief squares on temple tiers
    for x0 in (104, 214, 324, 434):
        s.append(rrect(x0, 676, 56, 32, 4, fill="white", sw=2.6))
    for x0 in (154, 272, 390):
        s.append(rrect(x0, 606, 54, 30, 4, fill="white", sw=2.6))
    s.append(rrect(256, 540, 88, 30, 4, fill="white", sw=2.6))
    # Trailing mossy vines draping off temple stones
    _jungle_leaf(s, 164, 548, 86, 594, width=20, veins=2)
    _jungle_leaf(s, 436, 548, 514, 594, width=20, veins=2)
    # Proud Jaguar standing full-profile atop the temple facing right, tail raised in S-curve!
    s.append(ribbon([(186, 374), (118, 336), (104, 266), (146, 224)], [14, 13, 11, 9], fill="white", sw=3.4))
    # Muscular standing legs planted on top tier (y=524)
    s.append(ribbon([(204, 412), (192, 474), (202, 524)], [20, 14, 13], fill="white", sw=3.4))
    s.append(ribbon([(246, 416), (254, 476), (248, 524)], [18, 13, 12], fill="white", sw=3.4))
    s.append(ribbon([(336, 412), (332, 474), (338, 524)], [19, 14, 13], fill="white", sw=3.4))
    s.append(ribbon([(368, 404), (392, 466), (402, 524)], [18, 13, 12], fill="white", sw=3.4))
    body = [
        (178, 396), (206, 326), (308, 318), (386, 344),
        (398, 396), (344, 434), (236, 434),
    ]
    s.append(smooth_poly(body, fill="white", sw=3.8))
    for sx, sy, r in ((236, 366, 15), (294, 356, 17), (346, 372, 15), (268, 402, 13)):
        s.append(oval(sx, sy, r, r * 0.85, fill="white", sw=2.6))
        s.append(oval(sx, sy, r * 0.42, r * 0.36, fill="white", sw=2.0))
    # Proud upright head facing right
    s.append(oval(368, 256, 15, 19, fill="white", sw=3.2))
    s.append(oval(412, 260, 15, 19, fill="white", sw=3.2))
    s.append(oval(398, 304, 46, 40, fill="white", sw=3.8))
    s.append(oval(434, 320, 22, 16, fill="white", sw=3.2))
    _bird_eye(s, 412, 294, r=10)
    # Two flying tropical birds & jungle sun overhead
    s.append(oval(474, 126, 42, 42, fill="white", sw=3.0))
    for bx, by in ((218, 136), (304, 176)):
        s.append(arc(bx - 18, by, 18, 12, 180, 180, sw=2.8))
        s.append(arc(bx + 18, by, 18, 12, 180, 180, sw=2.8))
    return s


# ===========================================================================
# CATEGORY 4: SLOTHS & CANOPY MONKEYS (31 - 40)
# ===========================================================================

def draw_31_smiling_hanging_sloth():
    s = []
    page_frame(s, "double")
    # Knobby horizontal jungle branch across upper-middle
    s.append(ribbon([(52, 286), (218, 256), (398, 266), (546, 294)], [22, 24, 22, 20], fill="white", sw=4.0))
    _jungle_leaf(s, 118, 264, 62, 166, width=26, veins=3)
    _jungle_leaf(s, 476, 276, 536, 176, width=26, veins=3)
    _hibiscus(s, 132, 156, r=38)
    _hibiscus(s, 466, 156, r=38)
    # Four long fuzzy sloth limbs reaching up to grip the branch!
    s.append(ribbon([(212, 454), (176, 356), (176, 274)], [24, 20, 17], fill="white", sw=3.6))
    s.append(ribbon([(264, 434), (242, 344), (246, 266)], [22, 18, 16], fill="white", sw=3.6))
    s.append(ribbon([(344, 434), (366, 344), (364, 266)], [22, 18, 16], fill="white", sw=3.6))
    s.append(ribbon([(396, 454), (424, 356), (424, 278)], [24, 20, 17], fill="white", sw=3.6))
    # Signature three-toed claws hooking over top of branch!
    for cx, cy in ((176, 252), (246, 244), (364, 244), (424, 256)):
        _sloth_claw_hook(s, cx, cy, up=False, sw=2.8)
    # Plump happy upside-down sloth body hanging like a hammock!
    s.append(oval(308, 496, 128, 86, fill="white", sw=4.0))
    s.append(oval(308, 484, 84, 54, fill="white", sw=2.6))  # Belly fur patch
    # Cute furry head tilted happily on right side
    _sloth_face(s, 412, 464, r=58, sleeping=False, sw=3.8)
    # Lush ferns & hanging blossoms at bottom
    _fern_frond(s, 72, 724, 242, 636, pairs=5, span=26)
    _fern_frond(s, 528, 724, 358, 636, pairs=5, span=26)
    _hibiscus(s, 300, 678, r=40)
    return s


def draw_32_swinging_capuchin_monkey():
    s = []
    page_frame(s, "clean")
    # Sweeping curved liana vine hanging from top-left across to mid-right
    s.append(ribbon([(174, 52), (218, 224), (308, 396), (434, 566), (528, 718)], [10, 11, 11, 10, 9], fill="white", sw=3.4))
    _jungle_leaf(s, 198, 146, 118, 118, width=22, veins=2)
    _jungle_leaf(s, 212, 186, 286, 146, width=22, veins=2)
    _jungle_leaf(s, 464, 616, 536, 566, width=24, veins=2)
    # Playful Capuchin Monkey swinging mid-air from the vine!
    # Long curling prehensile tail looping dynamically on left!
    s.append(ribbon([(256, 474), (174, 496), (112, 444), (118, 376), (166, 366), (186, 404)], [13, 12, 11, 10, 9, 8], fill="white", sw=3.4))
    # Extended gripping arm reaching up to vine
    s.append(ribbon([(284, 376), (254, 296), (232, 236)], [16, 13, 12], fill="white", sw=3.4))
    s.append(oval(226, 228, 16, 14, fill="white", sw=3.0))
    # Second arm outstretched joyfully to right!
    s.append(ribbon([(344, 396), (424, 376), (484, 336)], [15, 13, 11], fill="white", sw=3.4))
    s.append(oval(492, 332, 15, 13, fill="white", sw=3.0))
    # Swinging legs tucked mid-leap
    s.append(ribbon([(288, 496), (264, 578), (222, 624)], [17, 14, 12], fill="white", sw=3.4))
    s.append(ribbon([(336, 496), (366, 578), (344, 636)], [17, 14, 12], fill="white", sw=3.4))
    # Compact monkey torso & chest patch
    s.append(rot_oval(308, 444, 68, 46, -74, fill="white", sw=3.8))
    s.append(rot_oval(316, 444, 44, 28, -74, fill="white", sw=2.6))
    # Capuchin head with signature dark cap crown & round ears!
    s.append(oval(276, 336, 18, 20, fill="white", sw=3.2))
    s.append(oval(394, 326, 18, 20, fill="white", sw=3.2))
    s.append(oval(336, 334, 54, 50, fill="white", sw=3.8))
    # Capuchin hood/cap dividing line across forehead
    s.append(arc(336, 316, 48, 26, 195, 150, sw=2.8))
    # Expressive face oval
    s.append(oval(340, 344, 38, 32, fill="white", sw=2.8))
    _bird_eye(s, 324, 334, r=9)
    _bird_eye(s, 356, 332, r=9)
    s.append(arc(340, 352, 20, 12, 15, 150, sw=2.8))
    # Background canopy clouds & jungle leaves
    cloud_scroll(s, 434, 144, scale=0.88, sw=2.6)
    _fern_frond(s, 68, 728, 232, 684, pairs=5, span=22)
    return s


def draw_33_three_toed_sloth_nap():
    s = []
    page_frame(s, "arch")
    # Giant Y-shaped mossy tree fork cradling a curled-up napping sloth!
    s.append(ribbon([(300, 742), (300, 566)], [62, 54], fill="white", sw=4.0))
    s.append(ribbon([(278, 578), (186, 424), (94, 246)], [42, 34, 26], fill="white", sw=4.0))
    s.append(ribbon([(322, 578), (414, 424), (506, 246)], [42, 34, 26], fill="white", sw=4.0))
    # Hanging Spanish moss drapes from left & right branches
    for mx, my in ((132, 344), (176, 424), (424, 424), (468, 344)):
        s.append(smooth_poly([(mx - 14, my), (mx + 14, my), (mx + 10, my + 78), (mx, my + 108), (mx - 10, my + 78)], fill="white", sw=2.6))
    # Curled-up round ball of napping Three-Toed Sloth nestled snugly in the tree fork!
    s.append(oval(300, 444, 114, 102, fill="white", sw=4.0))
    # Wrapped arms hugging knees peacefully
    s.append(ribbon([(216, 444), (242, 496), (318, 496)], [22, 20, 18], fill="white", sw=3.4))
    s.append(ribbon([(384, 444), (358, 496), (296, 496)], [22, 20, 18], fill="white", sw=3.4))
    # Resting peaceful sleeping face tucked on top
    _sloth_face(s, 300, 396, r=56, sleeping=True, sw=3.8)
    # Dreamy floating sleep clouds, crescent moon & stars above the canopy!
    cloud_scroll(s, 206, 166, scale=0.84, sw=2.6)
    cloud_scroll(s, 394, 166, scale=0.84, sw=2.6)
    s.append(crescent_moon_poly(300, 146, 36, sw=3.0))
    for sx, sy, sr in ((244, 234, 12), (356, 234, 12), (300, 266, 10)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 5), fill="white", sw=2.2))
    # Lush bottom leaves framing trunk base
    _jungle_leaf(s, 246, 706, 112, 646, width=28, veins=3)
    _jungle_leaf(s, 354, 706, 488, 646, width=28, veins=3)
    return s


def draw_34_playful_spider_monkey():
    s = []
    page_frame(s, "scroll")
    # High horizontal canopy branch across very top
    s.append(ribbon([(54, 126), (300, 114), (546, 126)], [18, 20, 18], fill="white", sw=3.8))
    _jungle_leaf(s, 118, 122, 62, 214, width=24, veins=2)
    _jungle_leaf(s, 482, 122, 538, 214, width=24, veins=2)
    # Spider Monkey hanging UPSIDE-DOWN solely by its long curled prehensile tail!
    s.append(ribbon([(300, 122), (318, 186), (294, 256), (304, 326)], [11, 11, 12, 12], fill="white", sw=3.4))
    # Tail tip wrapped tightly around top branch
    s.append(oval(300, 114, 20, 24, fill="white", sw=3.2))
    # Long gangly spider-monkey legs bent out symmetrically
    s.append(ribbon([(274, 336), (196, 296), (176, 366)], [14, 12, 11], fill="white", sw=3.4))
    s.append(ribbon([(326, 336), (404, 296), (424, 366)], [14, 12, 11], fill="white", sw=3.4))
    # Slender hanging torso upside-down
    s.append(oval(300, 396, 52, 76, fill="white", sw=3.8))
    s.append(oval(300, 396, 32, 52, fill="white", sw=2.6))
    # Very long spider-monkey arms waving playfully downward-outward!
    s.append(ribbon([(264, 434), (176, 476), (126, 544)], [13, 11, 10], fill="white", sw=3.4))
    s.append(ribbon([(336, 434), (424, 476), (464, 544)], [13, 11, 10], fill="white", sw=3.4))
    s.append(oval(122, 552, 15, 13, fill="white", sw=2.8))
    s.append(oval(468, 552, 15, 13, fill="white", sw=2.8))
    # Upside-down smiling monkey head!
    s.append(oval(244, 514, 17, 19, fill="white", sw=3.2))
    s.append(oval(356, 514, 17, 19, fill="white", sw=3.2))
    s.append(oval(300, 514, 52, 48, fill="white", sw=3.8))
    s.append(oval(300, 504, 36, 30, fill="white", sw=2.6))
    _bird_eye(s, 282, 518, r=9)
    _bird_eye(s, 318, 518, r=9)
    s.append(arc(300, 496, 22, 12, 195, 150, sw=2.8))
    # Friendly jungle butterfly hovering directly below the waving monkey!
    s.append(rot_oval(266, 646, 38, 22, -24, fill="white", sw=3.0))
    s.append(rot_oval(334, 646, 38, 22, 24, fill="white", sw=3.0))
    s.append(rot_oval(274, 682, 26, 16, 24, fill="white", sw=2.8))
    s.append(rot_oval(326, 682, 26, 16, -24, fill="white", sw=2.8))
    s.append(oval(300, 666, 8, 26, fill="white", sw=2.8))
    return s


def draw_35_blossom_branch_sloth():
    s = []
    page_frame(s, "double")
    # Vertical flowering Cecropia tree trunk on right side!
    s.append(ribbon([(446, 54), (434, 396), (456, 742)], [42, 46, 52], fill="white", sw=4.0))
    # Iconic star-shaped Cecropia palmate leaves fanning out on left & top!
    for cx, cy, r in ((166, 186, 86), (146, 596, 76)):
        for i in range(7):
            ang = math.radians(i * (360.0 / 7.0) - 90)
            _jungle_leaf(s, cx, cy, cx + math.cos(ang) * r, cy + math.sin(ang) * r, width=14, veins=1, sw=2.4)
        s.append(oval(cx, cy, 14, 14, fill="white", sw=2.6))
    # Side branch holding hibiscus blooms
    s.append(ribbon([(396, 246), (274, 214), (176, 196)], [14, 11, 8], fill="white", sw=3.4))
    _hibiscus(s, 304, 166, r=36)
    _hibiscus(s, 366, 636, r=38)
    # Sloth hugging the vertical tree trunk sideways, smiling over its shoulder!
    s.append(ribbon([(364, 344), (424, 316), (476, 336)], [22, 18, 15], fill="white", sw=3.4))
    s.append(ribbon([(364, 496), (424, 514), (476, 496)], [22, 18, 15], fill="white", sw=3.4))
    s.append(oval(326, 434, 78, 108, fill="white", sw=4.0))
    s.append(oval(346, 434, 44, 68, fill="white", sw=2.6))
    # Hugging front paw claws visible on right side of trunk
    for cy in (336, 496):
        for off in (-8, 0, 8):
            s.append(oval(482, cy + off, 12, 6, fill="white", sw=2.6))
    # Smiling sloth head looking cheerfully toward viewer!
    _sloth_face(s, 294, 326, r=60, sleeping=False, sw=3.8)
    return s


def draw_36_howler_monkey_canopy():
    s = []
    page_frame(s, "clean")
    # Rising morning sun on right side of sky!
    s.append(oval(456, 166, 56, 56, fill="white", sw=3.4))
    for i in range(8):
        a = math.radians(i * 45)
        s.append(line(456 + math.cos(a) * 66, 166 + math.sin(a) * 66,
                      456 + math.cos(a) * 90, 166 + math.sin(a) * 90, sw=2.6))
    # High thick jungle branch across bottom third
    s.append(ribbon([(52, 578), (242, 554), (434, 566), (546, 594)], [24, 22, 20, 18], fill="white", sw=3.8))
    _jungle_leaf(s, 114, 574, 62, 686, width=28, veins=3)
    _jungle_leaf(s, 466, 578, 534, 686, width=28, veins=3)
    # Stocky bearded Howler Monkey perched upright facing right, howling at dawn!
    s.append(ribbon([(174, 536), (112, 514), (82, 434), (118, 366), (156, 386)], [15, 14, 12, 11, 9], fill="white", sw=3.4))
    # Broad seated body & bent legs
    body = [
        (166, 548), (154, 434), (196, 336), (274, 326),
        (324, 396), (318, 514), (256, 556),
    ]
    s.append(smooth_poly(body, fill="white", sw=4.0))
    # Front arm resting firmly on branch
    s.append(ribbon([(284, 412), (326, 486), (344, 554)], [18, 15, 14], fill="white", sw=3.4))
    # Bearded Howler Monkey head tilted upward howling!
    # Iconic thick furry beard/throat pouch!
    beard = [(234, 296), (294, 366), (344, 344), (344, 286), (294, 234), (234, 246)]
    s.append(smooth_poly(beard, fill="white", sw=3.8))
    s.append(oval(236, 254, 18, 18, fill="white", sw=3.2))
    # Wide open howling O-shaped mouth!
    s.append(oval(328, 286, 24, 28, fill="white", sw=3.6))
    s.append(oval(328, 286, 13, 17, fill="#111111", sw=0))
    _bird_eye(s, 284, 264, r=10)
    # Concentric howling sound-wave arcs radiating toward morning sun!
    for r in (44, 72, 102):
        s.append(arc(348, 276, r, r * 0.86, -42, 84, sw=3.0))
    # Bottom forest fern
    _fern_frond(s, 186, 724, 412, 678, pairs=6, span=22)
    return s


def draw_37_peaceful_tree_sloth():
    s = []
    page_frame(s, "medallion")
    # Arched canopy limb across upper middle inside medallion
    s.append(ribbon([(68, 294), (218, 256), (382, 256), (532, 294)], [20, 22, 22, 20], fill="white", sw=3.8))
    # Hanging orchid sprays left & right
    for sx in (118, 482):
        s.extend(open_curve([(sx, 304), (sx - 8, 424), (sx + 8, 554)], sw=2.6))
        _hibiscus(s, sx, 466, r=28, sw=2.4)
        _hibiscus(s, sx + (10 if sx < 300 else -10), 548, r=24, sw=2.4)
    # Mother Sloth hanging horizontally cradling a tiny baby sloth on her belly!
    s.append(ribbon([(204, 444), (176, 344), (186, 266)], [22, 18, 15], fill="white", sw=3.4))
    s.append(ribbon([(396, 444), (424, 344), (414, 266)], [22, 18, 15], fill="white", sw=3.4))
    _sloth_claw_hook(s, 186, 246, up=False, sw=2.6)
    _sloth_claw_hook(s, 414, 246, up=False, sw=2.6)
    # Mother sloth hammock body
    s.append(oval(300, 488, 132, 74, fill="white", sw=4.0))
    # Mother sloth loving smiling head on left
    _sloth_face(s, 198, 456, r=54, sleeping=False, sw=3.6)
    # Tiny adorable BABY SLOTH curled snugly right on mother's tummy!
    s.append(oval(326, 424, 62, 44, fill="white", sw=3.4))
    _sloth_face(s, 366, 396, r=36, sleeping=True, sw=3.2)
    # Cute little heart hovering between mother & baby!
    heart = [(286, 366), (264, 336), (272, 316), (286, 326), (300, 316), (308, 336)]
    s.append(smooth_poly(heart, fill="white", sw=2.8))
    # Bottom foliage accent
    _jungle_leaf(s, 300, 686, 178, 636, width=24, veins=2)
    _jungle_leaf(s, 300, 686, 422, 636, width=24, veins=2)
    return s


def draw_38_banana_thief_monkey():
    s = []
    page_frame(s, "corners")
    # Sturdy mossy sitting branch
    s.append(ribbon([(56, 566), (300, 544), (544, 566)], [24, 26, 24], fill="white", sw=4.0))
    # Dangling peeled banana skin hanging over right edge of branch!
    s.append(smooth_poly([(464, 564), (434, 636), (456, 656), (474, 594), (492, 666), (514, 646), (484, 564)], fill="white", sw=3.0))
    # Curled monkey tail looping up left side
    s.append(ribbon([(206, 524), (118, 514), (82, 434), (118, 356), (166, 376)], [14, 13, 12, 10, 9], fill="white", sw=3.4))
    # Cheeky monkey sitting cross-legged on branch!
    s.append(oval(300, 444, 96, 104, fill="white", sw=3.8))
    # Crossed feet at base
    s.append(rot_oval(236, 526, 44, 22, 14, fill="white", sw=3.4))
    s.append(rot_oval(364, 526, 44, 22, -14, fill="white", sw=3.4))
    # Huge curved bunch of 4 big flood-fillable bananas hugged against chest!
    for idx, (dx, dy, ang) in enumerate(((-34, 10, -28), (-12, 2, -10), (12, 2, 10), (34, 10, 28))):
        s.append(rot_oval(300 + dx, 456 + dy, 22, 68, ang, fill="white", sw=3.2))
    s.append(rrect(276, 376, 48, 20, 6, fill="white", sw=3.2))  # Banana crown stem
    # Monkey arms wrapping fondly around the banana bunch!
    s.append(ribbon([(208, 412), (222, 466), (264, 476)], [16, 14, 13], fill="white", sw=3.4))
    s.append(ribbon([(392, 412), (378, 466), (336, 476)], [16, 14, 13], fill="white", sw=3.4))
    # Big grinning cheeky monkey head!
    s.append(oval(218, 266, 26, 28, fill="white", sw=3.4))
    s.append(oval(382, 266, 26, 28, fill="white", sw=3.4))
    s.append(oval(300, 268, 76, 68, fill="white", sw=4.0))
    s.append(oval(300, 284, 56, 44, fill="white", sw=2.8))
    _bird_eye(s, 274, 256, r=12)
    _bird_eye(s, 326, 256, r=12)
    s.append(arc(300, 286, 34, 20, 15, 150, sw=3.2))
    # Overhead palm leaves
    _jungle_leaf(s, 68, 68, 204, 144, width=26, veins=3)
    _jungle_leaf(s, 532, 68, 396, 144, width=26, veins=3)
    return s


def draw_39_baby_sloth_on_vine():
    s = []
    page_frame(s, "double")
    # Diagonal flowering vine stretching from bottom-left to top-right
    s.append(ribbon([(72, 686), (226, 514), (376, 336), (528, 126)], [16, 15, 14, 12], fill="white", sw=3.8))
    _hibiscus(s, 464, 186, r=36)
    _jungle_leaf(s, 424, 274, 524, 326, width=26, veins=3)
    _jungle_leaf(s, 146, 594, 62, 514, width=26, veins=3)
    # Adorable tiny Baby Sloth clinging vertically onto the diagonal vine!
    s.append(ribbon([(256, 376), (326, 344), (366, 356)], [18, 15, 12], fill="white", sw=3.4))
    s.append(ribbon([(218, 474), (274, 466), (304, 444)], [18, 15, 12], fill="white", sw=3.4))
    s.append(rot_oval(236, 424, 68, 52, -46, fill="white", sw=3.8))
    # Oversized cute baby sloth head with huge sparkling eyes!
    _sloth_face(s, 214, 306, r=66, sleeping=False, sw=3.8)
    # Little tuft of baby hair on top of head
    s.append(smooth_poly([(204, 246), (218, 214), (234, 244)], fill="white", sw=2.8))
    # Friendly spiral-shelled jungle snail crawling up the lower branch!
    s.append(oval(406, 656, 68, 22, fill="white", sw=3.4))
    s.append(oval(396, 616, 46, 44, fill="white", sw=3.6))
    s.append(oval(396, 616, 28, 26, fill="white", sw=2.6))
    s.append(oval(396, 616, 12, 12, fill="white", sw=2.2))
    s.append(line(456, 646, 472, 614, sw=2.6))
    s.append(line(468, 652, 488, 624, sw=2.6))
    s.append(oval(472, 612, 6, 6, fill="white", sw=2.2))
    s.append(oval(488, 622, 6, 6, fill="white", sw=2.2))
    s.append(ribbon([(264, 696), (406, 676), (542, 696)], [16, 16, 16], fill="white", sw=3.6))
    # Decorative sky butterflies
    s.append(rot_oval(118, 166, 28, 16, -24, fill="white", sw=2.6))
    s.append(rot_oval(156, 166, 28, 16, 24, fill="white", sw=2.6))
    s.append(oval(137, 172, 6, 18, fill="white", sw=2.6))
    return s


def draw_40_golden_tamarin_swing():
    s = []
    page_frame(s, "clean")
    # Two mossy branches left and right with a ripe jungle mango hanging on the right!
    s.append(ribbon([(52, 544), (176, 514), (242, 534)], [20, 18, 14], fill="white", sw=3.8))
    s.append(ribbon([(386, 488), (476, 466), (546, 474)], [14, 18, 20], fill="white", sw=3.8))
    # Hanging ripe jungle mango on right branch
    s.append(line(476, 478, 476, 532, sw=3.0))
    s.append(rot_oval(476, 586, 44, 58, 14, fill="white", sw=3.6))
    _jungle_leaf(s, 476, 522, 536, 554, width=20, veins=2)
    # Leaping Golden Lion Tamarin soaring between the branches!
    # Long flowing golden tail streaming behind on left
    s.append(ribbon([(226, 376), (146, 396), (86, 356), (68, 294)], [13, 12, 11, 9], fill="white", sw=3.4))
    # Outstretched hind & front legs in dynamic mid-air leap!
    s.append(ribbon([(244, 386), (176, 444), (132, 488)], [15, 12, 10], fill="white", sw=3.4))
    s.append(ribbon([(344, 344), (414, 326), (456, 356)], [14, 11, 10], fill="white", sw=3.4))
    # Sleek agile body angled slightly upward-right
    s.append(rot_oval(286, 356, 74, 38, -22, fill="white", sw=3.8))
    # Iconic grand SUNBURST LION MANE radiating around the Tamarin's face!
    mane_pts = star_pts(354, 276, 86, 58, 14)
    s.append(smooth_poly(mane_pts, fill="white", sw=3.6))
    # Expressive small tamarin face inside the grand sunburst mane
    s.append(oval(354, 276, 40, 38, fill="white", sw=3.4))
    _bird_eye(s, 340, 268, r=8)
    _bird_eye(s, 368, 268, r=8)
    s.append(arc(354, 286, 16, 10, 15, 150, sw=2.6))
    # Canopy ferns framing top & bottom
    _fern_frond(s, 68, 126, 264, 166, pairs=5, span=24)
    _fern_frond(s, 532, 114, 396, 156, pairs=4, span=22)
    _fern_frond(s, 72, 728, 304, 676, pairs=6, span=24)
    return s


# ===========================================================================
# CATEGORY 5: MORPHO BUTTERFLIES & BEETLES (41 - 50)
# ===========================================================================

def draw_41_blue_morpho_butterfly():
    s = []
    page_frame(s, "double")
    # Iconic grand symmetrical Blue Morpho Butterfly with stained-glass flood-fill cells!
    for side in (-1, 1):
        # Upper sweeping scalloped forewing
        fw = [
            (300 + side * 14, 336), (300 + side * 96, 196), (300 + side * 206, 164),
            (300 + side * 234, 244), (300 + side * 214, 344), (300 + side * 146, 404),
            (300 + side * 16, 404),
        ]
        s.append(smooth_poly(fw, fill="white", sw=4.0))
        # Inner Morpho iridescent wing panel (leaves bold dark margin border for coloring!)
        fw_in = [
            (300 + side * 24, 344), (300 + side * 94, 232), (300 + side * 184, 212),
            (300 + side * 196, 286), (300 + side * 146, 368), (300 + side * 26, 386),
        ]
        s.append(smooth_poly(fw_in, fill="white", sw=3.0))
        # Wing veins dividing iridescent cells
        s.append(line(300 + side * 24, 356, 300 + side * 176, 236, sw=2.4))
        s.append(line(300 + side * 26, 366, 300 + side * 190, 294, sw=2.4))
        s.append(line(300 + side * 26, 376, 300 + side * 154, 354, sw=2.4))
        # Dotted white border spots along forewing edge
        for dx, dy in ((204, 206), (218, 256), (208, 306), (186, 354)):
            s.append(oval(300 + side * dx, dy, 8, 8, fill="white", sw=2.2))
        # Lower scalloped hindwing
        hw = [
            (300 + side * 16, 412), (300 + side * 156, 416), (300 + side * 194, 496),
            (300 + side * 164, 594), (300 + side * 88, 636), (300 + side * 24, 566),
        ]
        s.append(smooth_poly(hw, fill="white", sw=4.0))
        hw_in = [
            (300 + side * 26, 424), (300 + side * 134, 434), (300 + side * 156, 504),
            (300 + side * 124, 578), (300 + side * 44, 554),
        ]
        s.append(smooth_poly(hw_in, fill="white", sw=3.0))
        s.append(line(300 + side * 28, 444, 300 + side * 148, 498, sw=2.4))
        s.append(line(300 + side * 28, 466, 300 + side * 118, 564, sw=2.4))
        for dx, dy in ((174, 496), (156, 556), (112, 606)):
            s.append(oval(300 + side * dx, dy, 8, 8, fill="white", sw=2.2))
        # Graceful curled antenna
        s.extend(open_curve([(300 + side * 10, 294), (300 + side * 34, 204), (300 + side * 74, 146)], sw=2.8))
        s.append(oval(300 + side * 76, 144, 7, 7, fill="white", sw=2.4))
    # Segmented butterfly head, thorax & abdomen
    s.append(oval(300, 306, 20, 18, fill="white", sw=3.6))
    s.append(oval(300, 366, 22, 46, fill="white", sw=3.6))
    s.append(oval(300, 486, 18, 84, fill="white", sw=3.6))
    for y in (436, 466, 496, 526):
        s.append(line(284, y, 316, y, sw=2.2))
    # Corner tropical blossoms
    _hibiscus(s, 108, 686, r=32)
    _hibiscus(s, 492, 686, r=32)
    return s


def draw_42_giant_rhinoceros_beetle():
    s = []
    page_frame(s, "arch")
    # Grooved diagonal bark branch that the massive Rhinoceros Beetle is climbing!
    s.append(ribbon([(66, 656), (242, 566), (414, 486), (536, 424)], [38, 36, 34, 30], fill="white", sw=4.0))
    s.extend(open_curve([(112, 636), (266, 558), (446, 466)], sw=2.4))
    # Six articulated spiky beetle legs gripping the branch
    for lx, ly, tx, ty in (
        (218, 496, 174, 578), (274, 474, 246, 554), (336, 434, 336, 514),
        (246, 386, 204, 316), (318, 356, 316, 276), (386, 336, 434, 276),
    ):
        s.append(ribbon([(lx, ly), ((lx + tx) * 0.5 - 12, (ly + ty) * 0.5 - 12), (tx, ty)], [11, 8, 6], fill="white", sw=3.2))
    # Massive domed armored elytra (wing covers) with longitudinal ridges
    s.append(rot_oval(256, 424, 118, 76, -28, fill="white", sw=4.0))
    s.extend(open_curve([(166, 474), (254, 426), (344, 378)], sw=2.8))
    s.extend(open_curve([(186, 494), (274, 446), (354, 404)], sw=2.2))
    s.extend(open_curve([(156, 446), (244, 398), (324, 356)], sw=2.2))
    # Armored pronotum thorax shield with dramatic forward dorsal horn!
    thorax = [
        (316, 356), (346, 294), (416, 286), (446, 336), (414, 396), (346, 404),
    ]
    s.append(smooth_poly(thorax, fill="white", sw=4.0))
    # Upper thoracic horn jutting forward
    s.append(smooth_poly([(386, 294), (446, 236), (484, 224), (456, 276), (414, 314)], fill="white", sw=3.4))
    # Massive iconic curved lower Rhino head horn sweeping upward-right!
    rhino_horn = [
        (414, 356), (484, 326), (528, 256), (518, 214),
        (492, 266), (456, 314), (404, 386),
    ]
    s.append(smooth_poly(rhino_horn, fill="white", sw=3.8))
    # Beetle eye & clubbed antenna
    s.append(oval(418, 356, 10, 10, fill="#111111", sw=0))
    s.extend(open_curve([(434, 376), (476, 396), (496, 386)], sw=2.6))
    # Forest ferns below branch & leaves top-left
    _jungle_leaf(s, 78, 126, 206, 214, width=28, veins=3)
    _fern_frond(s, 366, 728, 528, 616, pairs=5, span=26)
    return s


def draw_43_owl_eye_jungle_butterfly():
    s = []
    page_frame(s, "scroll")
    # Ripe sliced jungle papaya fruit resting on bottom-left plate/leaf!
    s.append(rot_oval(236, 616, 156, 64, 10, fill="white", sw=3.8))
    s.append(rot_oval(236, 616, 114, 38, 10, fill="white", sw=2.8))
    # Papaya seed pocket with round dark seeds
    for sx, sy in ((186, 608), (212, 612), (238, 616), (264, 620), (288, 622), (224, 628), (254, 632)):
        s.append(oval(sx, sy, 8, 8, fill="white", sw=2.4))
    # Side-profile Owl-Eye Butterfly perched with tall folded wings on top of the papaya!
    # Lower folded hindwing showcasing the GIGANTIC target owl-eye spot!
    hind = [
        (294, 526), (176, 514), (118, 434), (138, 336),
        (242, 314), (356, 396), (344, 504),
    ]
    s.append(smooth_poly(hind, fill="white", sw=4.0))
    # Upper folded forewing rising tall behind
    fore = [
        (218, 326), (174, 214), (242, 118), (344, 134),
        (424, 246), (414, 396), (336, 444),
    ]
    s.append(smooth_poly(fore, fill="white", sw=4.0))
    # Decorative wavy veins & scalloped wing-border bands on upper wing
    s.extend(open_curve([(246, 146), (318, 214), (376, 344)], sw=2.4))
    s.extend(open_curve([(214, 186), (284, 256), (344, 376)], sw=2.4))
    for cy in (196, 256, 316):
        s.append(oval(364, cy, 14, 12, fill="white", sw=2.4))
    # GIGANTIC CONCENTRIC TARGET OWL-EYE SPOT on folded hindwing!
    s.append(oval(236, 424, 66, 58, fill="white", sw=3.6))
    s.append(oval(236, 424, 46, 40, fill="white", sw=3.2))
    s.append(oval(236, 424, 24, 22, fill="#111111", sw=0))
    s.append(oval(226, 412, 9, 9, fill="white", sw=0))
    # Butterfly body & coiled proboscis sipping papaya nectar!
    s.append(rot_oval(356, 474, 58, 18, -32, fill="white", sw=3.6))
    s.append(oval(404, 444, 18, 16, fill="white", sw=3.6))
    s.extend(open_curve([(418, 456), (434, 514), (396, 566), (366, 566)], sw=2.8))
    s.extend(open_curve([(414, 434), (464, 366), (512, 336)], sw=2.6))
    s.extend(open_curve([(408, 428), (446, 344), (484, 306)], sw=2.6))
    # Companion corner fern
    _fern_frond(s, 532, 724, 386, 626, pairs=5, span=24)
    return s


def draw_44_hercules_canopy_beetle():
    s = []
    page_frame(s, "double")
    # Framing fern fronds left & right of symmetrical top-down Hercules Beetle!
    _fern_frond(s, 66, 706, 98, 134, pairs=7, span=28)
    _fern_frond(s, 534, 706, 502, 134, pairs=7, span=28)
    # Six symmetrical articulated gripping beetle legs
    for side in (-1, 1):
        # Front pair
        s.append(ribbon([(300 + side * 54, 356), (300 + side * 134, 294), (300 + side * 166, 226)], [12, 9, 6], fill="white", sw=3.2))
        # Mid pair
        s.append(ribbon([(300 + side * 74, 456), (300 + side * 164, 444), (300 + side * 194, 504)], [12, 9, 6], fill="white", sw=3.2))
        # Hind pair
        s.append(ribbon([(300 + side * 66, 566), (300 + side * 154, 616), (300 + side * 174, 696)], [12, 9, 6], fill="white", sw=3.2))
    # Towering symmetrical Hercules pincer horn reaching straight up!
    s.append(smooth_poly([(284, 314), (288, 174), (294, 86), (306, 86), (312, 174), (316, 314)], fill="white", sw=3.8))
    # Lower pincer tooth on horn
    s.append(poly([(276, 266), (264, 196), (284, 224)], fill="white", sw=3.0))
    s.append(poly([(324, 266), (336, 196), (316, 224)], fill="white", sw=3.0))
    # Armored hexagonal Pronotum shield
    pronotum = [(218, 412), (236, 326), (300, 294), (364, 326), (382, 412), (300, 434)]
    s.append(smooth_poly(pronotum, fill="white", sw=4.0))
    s.append(oval(300, 366, 32, 24, fill="white", sw=2.6))
    # Broad domed spotted Elytra wing covers with central seam!
    s.append(oval(300, 558, 108, 144, fill="white", sw=4.0))
    s.append(line(300, 416, 300, 700, sw=3.4))
    # Triangular scutellum plate at seam top
    s.append(poly([(274, 416), (326, 416), (300, 456)], fill="white", sw=3.2))
    # Iconic Hercules Beetle round spots on both wing covers!
    for side in (-1, 1):
        for dx, dy, r in ((44, 496, 16), (68, 558, 18), (38, 616, 15), (72, 636, 12), (56, 466, 11)):
            s.append(oval(300 + side * dx, dy, r, r * 0.9, fill="white", sw=2.6))
    return s


def draw_45_swallowtail_orchid_wing():
    s = []
    page_frame(s, "clean")
    # Graceful jungle orchid spray curving from bottom-left to mid-left
    s.extend(open_curve([(86, 728), (112, 578), (156, 456), (218, 356)], sw=3.4))
    for ox, oy, sc in ((126, 566, 0.92), (178, 444, 1.0), (224, 344, 0.78)):
        # 5-petal jungle orchid shape
        for ang_deg in (-90, -20, 45, 135, 200):
            rad = math.radians(ang_deg)
            s.append(rot_oval(ox + math.cos(rad) * 26 * sc, oy + math.sin(rad) * 26 * sc,
                              24 * sc, 13 * sc, ang_deg, fill="white", sw=2.8))
        s.append(oval(ox, oy + 6 * sc, 14 * sc, 16 * sc, fill="white", sw=2.8))
    # Graceful Swallowtail Butterfly hovering upper-right with elongated ribbon tails!
    # Left wing pair
    s.append(smooth_poly([(356, 266), (242, 144), (176, 118), (196, 214), (274, 294), (344, 314)], fill="white", sw=3.8))
    s.append(smooth_poly([(344, 326), (246, 326), (218, 412), (246, 496), (226, 586), (254, 594), (284, 496), (344, 434)], fill="white", sw=3.8))
    # Right wing pair
    s.append(smooth_poly([(386, 266), (484, 144), (538, 126), (528, 236), (464, 306), (398, 314)], fill="white", sw=3.8))
    s.append(smooth_poly([(398, 326), (496, 336), (524, 424), (484, 506), (506, 596), (476, 604), (446, 504), (398, 434)], fill="white", sw=3.8))
    # Decorative stained-glass wing cells & teardrop tail spots
    for cx, cy, rx, ry in (
        (256, 204, 32, 16), (286, 256, 24, 14), (276, 396, 24, 34),
        (466, 206, 32, 16), (446, 256, 24, 14), (456, 404, 24, 34),
    ):
        s.append(oval(cx, cy, rx, ry, fill="white", sw=2.6))
    for tx, ty in ((256, 474), (474, 484)):
        s.append(oval(tx, ty, 14, 16, fill="white", sw=2.6))
        s.append(oval(tx, ty, 6, 7, fill="white", sw=2.0))
    # Body & antennae
    s.append(oval(371, 266, 16, 14, fill="white", sw=3.4))
    s.append(oval(371, 356, 16, 72, fill="white", sw=3.6))
    s.extend(open_curve([(364, 254), (344, 196), (318, 166)], sw=2.6))
    s.extend(open_curve([(378, 254), (398, 196), (424, 166)], sw=2.6))
    return s


def draw_46_jewel_scarab_rainforest():
    s = []
    page_frame(s, "medallion")
    # Giant vertical ribbed tropical leaf serving as pedestal for the Jewel Scarab!
    leaf = [(300, 696), (166, 616), (118, 434), (156, 214), (300, 96), (444, 214), (482, 434), (434, 616)]
    s.append(smooth_poly(leaf, fill="white", sw=3.8))
    s.append(line(300, 114, 300, 686, sw=2.8))
    for y in (224, 344, 464, 578):
        s.append(line(300, y, 166, y - 34, sw=2.0))
        s.append(line(300, y, 434, y - 34, sw=2.0))
    # Ornate symmetrical Jewel Scarab Beetle centered on leaf!
    for side in (-1, 1):
        # Articulated scarab legs with serrated edges
        s.append(ribbon([(300 + side * 46, 336), (300 + side * 112, 286), (300 + side * 134, 236)], [10, 8, 6], fill="white", sw=3.0))
        s.append(ribbon([(300 + side * 66, 424), (300 + side * 136, 424), (300 + side * 154, 466)], [10, 8, 6], fill="white", sw=3.0))
        s.append(ribbon([(300 + side * 56, 514), (300 + side * 124, 558), (300 + side * 136, 616)], [10, 8, 6], fill="white", sw=3.0))
        # Iconic fan-tipped club antennae of scarabs!
        s.extend(open_curve([(300 + side * 24, 256), (300 + side * 58, 224)], sw=2.6))
        for k in (-1, 0, 1):
            s.append(rot_oval(300 + side * (72 + k * 6), 214 + k * 8, 14, 5, side * (30 + k * 15), fill="white", sw=2.2))
    # Scarab head & scalloped clypeus crown
    s.append(oval(300, 266, 42, 28, fill="white", sw=3.6))
    # Broad embossed thorax plate with jewel diamond
    s.append(smooth_poly([(218, 366), (236, 286), (300, 274), (364, 286), (382, 366), (300, 386)], fill="white", sw=3.8))
    s.append(poly(reg_poly(300, 332, 26, 4, 0), fill="white", sw=2.8))
    # Glossy oval scarab shell with geometric chevron jewel stripes!
    s.append(oval(300, 496, 94, 126, fill="white", sw=4.0))
    s.append(line(300, 374, 300, 620, sw=3.2))
    for y in (424, 474, 524, 574):
        s.append(line(224, y, 300, y + 22, sw=2.6))
        s.append(line(376, y, 300, y + 22, sw=2.6))
    # Sparkling dewdrops on leaf margin
    for dx, dy in ((156, 266), (444, 266), (156, 566), (444, 566)):
        s.append(oval(dx, dy, 12, 14, fill="white", sw=2.4))
    return s


def draw_47_sunlit_morpho_bloom():
    s = []
    page_frame(s, "scroll")
    # Giant dramatic tropical Passionflower centered in lower half!
    cx, cy = 300, 526
    for i in range(10):
        ang = math.radians(i * 36)
        px = cx + math.cos(ang) * 114
        py = cy + math.sin(ang) * 114
        s.append(rot_oval(px, py, 68, 26, i * 36, fill="white", sw=3.2))
    # Radial passionflower corona filament ring
    s.append(oval(cx, cy, 86, 86, fill="white", sw=3.2))
    for i in range(24):
        ang = math.radians(i * 15)
        s.append(line(cx + math.cos(ang) * 44, cy + math.sin(ang) * 44,
                      cx + math.cos(ang) * 84, cy + math.sin(ang) * 84, sw=2.0))
    s.append(oval(cx, cy, 42, 42, fill="white", sw=3.2))
    for i in range(5):
        ang = math.radians(i * 72 - 90)
        s.append(oval(cx + math.cos(ang) * 26, cy + math.sin(ang) * 26, 11, 7, fill="white", sw=2.4))
    # Curling passionflower tendrils & leaves left & right
    s.extend(open_curve([(112, 578), (74, 626), (96, 676), (132, 656), (114, 636)], sw=2.8))
    s.extend(open_curve([(488, 578), (526, 626), (504, 676), (468, 656), (486, 636)], sw=2.8))
    # Pair of TWO differently angled Morpho butterflies fluttering above the bloom!
    # Butterfly 1 (upper-left, angled down-right)
    s.append(rot_oval(138, 196, 62, 34, -42, fill="white", sw=3.4))
    s.append(rot_oval(224, 156, 58, 32, -12, fill="white", sw=3.4))
    s.append(rot_oval(146, 256, 44, 26, 26, fill="white", sw=3.2))
    s.append(rot_oval(222, 224, 42, 24, 48, fill="white", sw=3.2))
    s.append(rot_oval(184, 212, 12, 44, 34, fill="white", sw=3.2))
    # Butterfly 2 (upper-right, angled down-left)
    s.append(rot_oval(462, 214, 62, 34, 42, fill="white", sw=3.4))
    s.append(rot_oval(376, 174, 58, 32, 12, fill="white", sw=3.4))
    s.append(rot_oval(454, 274, 44, 26, -26, fill="white", sw=3.2))
    s.append(rot_oval(378, 242, 42, 24, -48, fill="white", sw=3.2))
    s.append(rot_oval(416, 230, 12, 44, -34, fill="white", sw=3.2))
    # Flutter trail arcs
    s.append(arc(300, 144, 68, 26, 190, 160, sw=2.2))
    return s


def draw_48_horned_goliath_beetle():
    s = []
    page_frame(s, "corners")
    # Horizontal mossy jungle log pedestal across bottom
    s.append(ribbon([(56, 646), (300, 616), (544, 646)], [42, 46, 42], fill="white", sw=3.8))
    # Massive broad Horned Goliath Beetle facing upward-center with dramatic racing stripes!
    for side in (-1, 1):
        # Heavy clawed legs
        s.append(ribbon([(300 + side * 66, 274), (300 + side * 144, 226), (300 + side * 184, 166)], [14, 11, 8], fill="white", sw=3.4))
        s.append(ribbon([(300 + side * 88, 386), (300 + side * 174, 396), (300 + side * 204, 456)], [14, 11, 8], fill="white", sw=3.4))
        s.append(ribbon([(300 + side * 78, 504), (300 + side * 164, 544), (300 + side * 184, 616)], [14, 11, 8], fill="white", sw=3.4))
    # Signature Y-shaped forked Goliath Beetle head horn!
    y_horn = [
        (284, 214), (274, 146), (236, 98), (254, 86), (294, 126),
        (306, 126), (346, 86), (364, 98), (326, 146), (316, 214),
    ]
    s.append(poly(y_horn, fill="white", sw=3.8))
    s.append(oval(300, 218, 42, 26, fill="white", sw=3.6))
    # Broad domed Thorax with iconic Goliath Beetle bold vertical racing stripes!
    thorax = [(194, 356), (218, 236), (300, 218), (382, 236), (406, 356), (300, 376)]
    s.append(smooth_poly(thorax, fill="white", sw=4.0))
    for dx in (-52, -24, 0, 24, 52):
        s.append(line(300 + dx, 234 + abs(dx) * 0.25, 300 + dx * 1.15, 366 - abs(dx) * 0.1, sw=3.2))
    # Massive rounded Elytra shell with bold geometric puzzle bands!
    s.append(oval(300, 496, 118, 134, fill="white", sw=4.0))
    s.append(line(300, 366, 300, 628, sw=3.6))
    s.append(poly([(268, 366), (332, 366), (300, 412)], fill="white", sw=3.2))
    for side in (-1, 1):
        s.append(rot_oval(300 + side * 56, 466, 36, 56, side * 12, fill="white", sw=2.8))
        s.append(rot_oval(300 + side * 48, 558, 28, 38, -side * 16, fill="white", sw=2.8))
    return s


def draw_49_emerald_swallowtail():
    s = []
    page_frame(s, "double")
    # Broad angled rainforest leaf from bottom-left to top-right
    leaf = [(66, 686), (118, 504), (242, 344), (406, 186), (528, 118), (496, 286), (376, 466), (226, 636)]
    s.append(smooth_poly(leaf, fill="white", sw=3.8))
    s.extend(open_curve([(86, 666), (266, 456), (498, 156)], sw=3.0))
    # Emerald Swallowtail Butterfly resting diagonally across center of the leaf!
    # Upper-left forewing
    s.append(smooth_poly([(284, 344), (146, 246), (86, 156), (186, 134), (294, 224), (326, 306)], fill="white", sw=3.8))
    # Lower-left hindwing with tail
    s.append(smooth_poly([(276, 366), (166, 366), (126, 454), (176, 526), (156, 586), (186, 594), (224, 514), (296, 444)], fill="white", sw=3.8))
    # Upper-right forewing
    s.append(smooth_poly([(336, 314), (414, 196), (496, 196), (476, 314), (404, 376), (344, 366)], fill="white", sw=3.8))
    # Lower-right hindwing with tail
    s.append(smooth_poly([(336, 376), (446, 386), (496, 474), (446, 544), (476, 616), (444, 624), (404, 544), (316, 456)], fill="white", sw=3.8))
    # Iconic bold emerald-band stripe cutting diagonally across ALL FOUR wings!
    s.append(ribbon([(146, 196), (242, 266), (296, 326)], [18, 16, 12], fill="white", sw=2.8))
    s.append(ribbon([(174, 466), (234, 424), (284, 386)], [18, 15, 11], fill="white", sw=2.8))
    s.append(ribbon([(456, 246), (404, 306), (356, 344)], [18, 15, 11], fill="white", sw=2.8))
    s.append(ribbon([(444, 486), (386, 444), (336, 404)], [18, 15, 11], fill="white", sw=2.8))
    # Butterfly body angled diagonally
    s.append(rot_oval(314, 386, 16, 78, -32, fill="white", sw=3.8))
    s.append(oval(276, 318, 16, 14, fill="white", sw=3.4))
    s.extend(open_curve([(268, 306), (236, 256), (218, 224)], sw=2.6))
    s.extend(open_curve([(282, 304), (274, 246), (276, 206)], sw=2.6))
    # Corner hibiscus accent
    _hibiscus(s, 468, 676, r=36)
    return s


def draw_50_forest_floor_beetle():
    s = []
    page_frame(s, "arch")
    # Forest floor moss, fallen leaf & cute mushrooms framing bottom
    s.append(line(52, 656, 548, 656, sw=3.4))
    for mx, my, rx in ((108, 616, 38), (492, 616, 38)):
        s.append(rrect(mx - 12, my, 24, 40, 8, fill="white", sw=3.0))
        s.append(oval(mx, my, rx, 22, fill="white", sw=3.2))
    # Longhorn Harlequin Beetle with HUGE sweeping curved segmented antennae!
    # Left & right dramatic overarching antennae sweeping across top half!
    s.append(ribbon([(274, 286), (176, 174), (96, 156), (66, 246), (96, 344)], [9, 8, 7, 6, 5], fill="white", sw=3.0))
    s.append(ribbon([(326, 286), (424, 174), (504, 156), (534, 246), (504, 344)], [9, 8, 7, 6, 5], fill="white", sw=3.0))
    # Extra-long harlequin front legs + mid/hind legs
    for side in (-1, 1):
        s.append(ribbon([(300 + side * 46, 344), (300 + side * 144, 314), (300 + side * 194, 246)], [11, 9, 7], fill="white", sw=3.2))
        s.append(ribbon([(300 + side * 66, 444), (300 + side * 154, 456), (300 + side * 184, 514)], [11, 9, 7], fill="white", sw=3.2))
        s.append(ribbon([(300 + side * 56, 536), (300 + side * 134, 578), (300 + side * 146, 646)], [11, 9, 7], fill="white", sw=3.2))
    # Harlequin head with mandibles
    s.append(oval(300, 304, 34, 26, fill="white", sw=3.6))
    s.append(poly([(282, 286), (274, 256), (294, 276)], fill="white", sw=2.8))
    s.append(poly([(318, 286), (326, 256), (306, 276)], fill="white", sw=2.8))
    # Spiked harlequin pronotum collar
    s.append(poly([(222, 366), (246, 324), (354, 324), (378, 366), (354, 404), (246, 404)], fill="white", sw=3.8))
    s.append(oval(300, 364, 34, 20, fill="white", sw=2.6))
    # Elongated Harlequin Beetle wing shell with bold geometric mosaic bands!
    s.append(rrect(218, 404, 164, 212, 64, fill="white", sw=4.0))
    s.append(line(300, 404, 300, 616, sw=3.4))
    # Bold wavy mosaic pattern bands across both elytra!
    for y in (454, 504, 554):
        s.extend(open_curve([(224, y), (262, y - 16), (300, y), (338, y - 16), (376, y)], sw=3.0))
    for side in (-1, 1):
        s.append(oval(300 + side * 42, 478, 16, 12, fill="white", sw=2.4))
        s.append(oval(300 + side * 42, 528, 16, 12, fill="white", sw=2.4))
    return s


PART_1B_ITEMS = [
    ("Rainforest Clouded Cat", "Jaguars & Jungle Cats", draw_26_rainforest_clouded_cat),
    ("Royal Amazon Jaguar", "Jaguars & Jungle Cats", draw_27_royal_amazon_jaguar),
    ("Twilight Ocelot Stalk", "Jaguars & Jungle Cats", draw_28_twilight_ocelot_stalk),
    ("Foliage Framed Jaguar", "Jaguars & Jungle Cats", draw_29_foliage_framed_jaguar),
    ("Canopy Big Cat Scout", "Jaguars & Jungle Cats", draw_30_canopy_big_cat_scout),
    ("Smiling Hanging Sloth", "Sloths & Canopy Monkeys", draw_31_smiling_hanging_sloth),
    ("Swinging Capuchin Monkey", "Sloths & Canopy Monkeys", draw_32_swinging_capuchin_monkey),
    ("Three-Toed Sloth Nap", "Sloths & Canopy Monkeys", draw_33_three_toed_sloth_nap),
    ("Playful Spider Monkey", "Sloths & Canopy Monkeys", draw_34_playful_spider_monkey),
    ("Blossom Branch Sloth", "Sloths & Canopy Monkeys", draw_35_blossom_branch_sloth),
    ("Howler Monkey Canopy", "Sloths & Canopy Monkeys", draw_36_howler_monkey_canopy),
    ("Peaceful Tree Sloth", "Sloths & Canopy Monkeys", draw_37_peaceful_tree_sloth),
    ("Banana Thief Monkey", "Sloths & Canopy Monkeys", draw_38_banana_thief_monkey),
    ("Baby Sloth on Vine", "Sloths & Canopy Monkeys", draw_39_baby_sloth_on_vine),
    ("Golden Tamarin Swing", "Sloths & Canopy Monkeys", draw_40_golden_tamarin_swing),
    ("Blue Morpho Butterfly", "Morpho Butterflies & Beetles", draw_41_blue_morpho_butterfly),
    ("Giant Rhinoceros Beetle", "Morpho Butterflies & Beetles", draw_42_giant_rhinoceros_beetle),
    ("Owl-Eye Jungle Butterfly", "Morpho Butterflies & Beetles", draw_43_owl_eye_jungle_butterfly),
    ("Hercules Canopy Beetle", "Morpho Butterflies & Beetles", draw_44_hercules_canopy_beetle),
    ("Swallowtail Orchid Wing", "Morpho Butterflies & Beetles", draw_45_swallowtail_orchid_wing),
    ("Jewel Scarab Rainforest", "Morpho Butterflies & Beetles", draw_46_jewel_scarab_rainforest),
    ("Sunlit Morpho Bloom", "Morpho Butterflies & Beetles", draw_47_sunlit_morpho_bloom),
    ("Horned Goliath Beetle", "Morpho Butterflies & Beetles", draw_48_horned_goliath_beetle),
    ("Emerald Swallowtail", "Morpho Butterflies & Beetles", draw_49_emerald_swallowtail),
    ("Forest Floor Beetle", "Morpho Butterflies & Beetles", draw_50_forest_floor_beetle),
]
