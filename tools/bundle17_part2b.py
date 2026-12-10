#!/usr/bin/env python3
"""
Medium Bundle 17: Rainforest Life & Jungle Canopy — Part 2B (Drawings 76-100)
Categories:
  76-80:  Chameleons & Reptiles (second 5)
  81-90:  Jungle Orchids & Hummingbirds
  91-100: Forest Floor Friends

Every drawing is hand-crafted with unique silhouette, pose, and clean flood-fill regions.
All non-frame shapes stay cleanly inside x=36..564, y=36..764.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle17_part1a import _bird_eye, _fern_frond, _frog_eye, _hibiscus, _jungle_leaf
from bundle17_part1b import _sloth_face
from bundle17_part2a import _chameleon_spiral_tail, _river_wave_band
from bundle_uniqueness import (
    arc,
    cloud_scroll,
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


def _orchid_flower(s, cx, cy, sc=1.0, sw=2.8):
    """5-petal Cattleya jungle orchid with ruffled lip."""
    for ang_deg, rx, ry in ((-90, 30, 16), (-18, 32, 17), (198, 32, 17), (52, 26, 14), (128, 26, 14)):
        rad = math.radians(ang_deg)
        s.append(rot_oval(cx + math.cos(rad) * 30 * sc, cy + math.sin(rad) * 30 * sc,
                          rx * sc, ry * sc, ang_deg, fill="white", sw=sw))
    # Ornate ruffled labellum (orchid lip)
    s.append(oval(cx, cy + 12 * sc, 20 * sc, 24 * sc, fill="white", sw=sw))
    s.append(oval(cx, cy + 8 * sc, 9 * sc, 11 * sc, fill="white", sw=max(2.0, sw - 0.6)))


def _hummingbird(s, cx, cy, facing=1, sc=1.0, sw=3.4):
    """Graceful hovering hummingbird with swept layered wings & needle beak."""
    # Back swept wing
    s.append(rot_oval(cx - facing * 42 * sc, cy - 58 * sc, 72 * sc, 24 * sc, facing * 42, fill="white", sw=sw))
    # Front swept wing
    s.append(rot_oval(cx - facing * 14 * sc, cy - 68 * sc, 78 * sc, 26 * sc, facing * 64, fill="white", sw=sw))
    # Feather quill lines on wings
    s.append(line(cx - facing * 20 * sc, cy - 20 * sc, cx - facing * 82 * sc, cy - 96 * sc, sw=2.0))
    s.append(line(cx - facing * 6 * sc, cy - 22 * sc, cx - facing * 34 * sc, cy - 118 * sc, sw=2.0))
    # Spread tail feathers
    for dy, ang in ((-12, 16), (12, -10)):
        s.append(rot_oval(cx - facing * 68 * sc, cy + (42 + dy) * sc, 48 * sc, 12 * sc, facing * (145 + ang), fill="white", sw=sw - 0.4))
    # Sleek hummingbird body
    s.append(rot_oval(cx, cy + 12 * sc, 54 * sc, 28 * sc, facing * -34, fill="white", sw=sw + 0.4))
    # Patterned throat gorget
    s.append(oval(cx + facing * 32 * sc, cy - 8 * sc, 20 * sc, 16 * sc, fill="white", sw=2.4))
    # Head
    s.append(oval(cx + facing * 44 * sc, cy - 24 * sc, 24 * sc, 21 * sc, fill="white", sw=sw))
    # Long needle-thin beak
    s.append(poly([
        (cx + facing * 62 * sc, cy - 28 * sc),
        (cx + facing * 142 * sc, cy - 20 * sc),
        (cx + facing * 62 * sc, cy - 18 * sc),
    ], fill="white", sw=sw - 0.4))
    _bird_eye(s, cx + facing * 48 * sc, cy - 26 * sc, r=7 * sc)


# ===========================================================================
# CATEGORY 8: CHAMELEONS & REPTILES (76 - 80)
# ===========================================================================

def draw_76_sunlit_iguana_perch():
    s = []
    page_frame(s, "clean")
    # Radiant sunlit sky & warm cliff rock perch
    s.append(oval(476, 134, 48, 48, fill="white", sw=3.2))
    for i in range(8):
        a = math.radians(i * 45)
        s.append(line(476 + math.cos(a) * 58, 134 + math.sin(a) * 58,
                      476 + math.cos(a) * 78, 134 + math.sin(a) * 78, sw=2.4))
    rock = [(54, 728), (74, 578), (218, 536), (434, 544), (546, 616), (546, 728)]
    s.append(poly(rock, fill="white", sw=3.8))
    # Majestic Green Iguana perched proudly facing left with tall dorsal spines & dewlap!
    # Long banded whip tail curving down-right
    s.append(ribbon([(386, 486), (484, 514), (518, 594), (446, 666), (344, 676)], [16, 13, 10, 8, 6], fill="white", sw=3.4))
    # Row of iconic tall iguana dorsal comb spines running along back!
    for idx, (sx, sy) in enumerate(((214, 344), (244, 348), (274, 356), (304, 372), (334, 392), (364, 418))):
        h = 34 - idx * 3
        s.append(poly([(sx - 10, sy + 6), (sx, sy - h), (sx + 10, sy + 6)], fill="white", sw=2.6))
    # Stout clawed iguana legs planted on warm rock
    s.append(ribbon([(218, 456), (194, 518), (176, 554)], [18, 14, 11], fill="white", sw=3.4))
    s.append(ribbon([(344, 486), (356, 538), (376, 566)], [18, 14, 11], fill="white", sw=3.4))
    # Heavy iguana torso
    body = [(186, 434), (206, 344), (318, 366), (396, 444), (386, 514), (256, 514)]
    s.append(smooth_poly(body, fill="white", sw=4.0))
    # Vertical rib stripes along flank
    for x in (236, 276, 316, 356):
        s.append(line(x, 386, x - 8, 496, sw=2.2))
    # Iconic hanging throat DEWLAP fan & cheek subtympanic shield scale!
    s.append(smooth_poly([(186, 412), (144, 474), (174, 504), (214, 446)], fill="white", sw=3.4))
    head = [(196, 336), (132, 344), (86, 386), (104, 424), (196, 434)]
    s.append(smooth_poly(head, fill="white", sw=3.8))
    s.append(oval(172, 404, 16, 16, fill="white", sw=2.6))  # Iconic large cheek scale!
    _bird_eye(s, 146, 372, r=11)
    # Jungle ferns at base of rock
    _fern_frond(s, 68, 724, 246, 656, pairs=5, span=22)
    return s


def draw_77_rainbow_stripe_chameleon():
    s = []
    page_frame(s, "medallion")
    # Circular leafy botanical medallion framing a curved Rainbow-Striped Chameleon!
    for i in range(10):
        ang = math.radians(i * 36)
        cx = 300 + math.cos(ang) * 204
        cy = 400 + math.sin(ang) * 246
        tx = 300 + math.cos(ang + 0.25) * 224
        ty = 400 + math.sin(ang + 0.25) * 264
        if 42 <= tx <= 558 and 42 <= ty <= 758:
            _jungle_leaf(s, cx, cy, tx, ty, width=16, veins=1, sw=2.4)
    # Curved inner branch ring segment
    s.append(ribbon([(112, 466), (256, 514), (446, 496)], [16, 17, 15], fill="white", sw=3.6))
    # Huge spiral tail filling lower-left of medallion!
    _chameleon_spiral_tail(s, 196, 496, dir_x=-1, r0=54, sw=3.6)
    # High curved rainbow-chevron striped chameleon body!
    body = [(196, 466), (186, 336), (274, 256), (376, 276), (414, 386), (344, 474), (236, 486)]
    s.append(smooth_poly(body, fill="white", sw=4.0))
    # Bold concentric rainbow chevron arcs across the back for joyful coloring!
    for r in (44, 72, 100, 128):
        s.append(arc(300, 466, r, r * 1.32, 210, 120, sw=2.8))
    # Head facing right with tall helmet
    s.append(smooth_poly([(386, 314), (424, 226), (476, 306), (474, 376), (404, 396)], fill="white", sw=3.8))
    s.append(oval(432, 326, 22, 22, fill="white", sw=3.2))
    s.append(oval(436, 326, 7, 7, fill="#111111", sw=0))
    # Feet clutching branch
    s.append(ribbon([(254, 466), (252, 514)], [15, 13], fill="white", sw=3.2))
    s.append(ribbon([(364, 456), (374, 504)], [15, 13], fill="white", sw=3.2))
    return s


def draw_78_leaf_crest_chameleon():
    s = []
    page_frame(s, "corners")
    # Arched canopy twig bridging the page with TWO chameleons facing each other!
    s.append(ribbon([(56, 456), (206, 412), (394, 412), (544, 456)], [16, 16, 16, 16], fill="white", sw=3.8))
    # Giant central hibiscus blossom perched between the two chameleons!
    _hibiscus(s, 300, 326, r=52, sw=3.2)
    s.append(line(300, 376, 300, 412, sw=3.0))
    # Left Leaf-Crest Chameleon facing right
    _chameleon_spiral_tail(s, 118, 456, dir_x=-1, r0=36, sw=3.2)
    s.append(smooth_poly([(118, 424), (118, 336), (176, 294), (226, 336), (218, 404), (156, 424)], fill="white", sw=3.6))
    s.append(smooth_poly([(214, 336), (256, 314), (266, 366), (224, 386)], fill="white", sw=3.4))
    s.append(oval(240, 348, 14, 14, fill="white", sw=2.8))
    s.append(oval(243, 348, 5, 5, fill="#111111", sw=0))
    s.append(ribbon([(186, 396), (192, 422)], [11, 10], fill="white", sw=2.8))
    # Right Leaf-Crest Chameleon facing left
    _chameleon_spiral_tail(s, 482, 456, dir_x=1, r0=36, sw=3.2)
    s.append(smooth_poly([(482, 424), (482, 336), (424, 294), (374, 336), (382, 404), (444, 424)], fill="white", sw=3.6))
    s.append(smooth_poly([(386, 336), (344, 314), (334, 366), (376, 386)], fill="white", sw=3.4))
    s.append(oval(360, 348, 14, 14, fill="white", sw=2.8))
    s.append(oval(357, 348, 5, 5, fill="#111111", sw=0))
    s.append(ribbon([(414, 396), (408, 422)], [11, 10], fill="white", sw=2.8))
    # Leaf-crest ridge dots along both backs
    for cx, cy in ((144, 306), (174, 292), (426, 292), (456, 306)):
        s.append(oval(cx, cy, 10, 10, fill="white", sw=2.4))
    # Lush bottom hanging orchid spray & ferns
    _orchid_flower(s, 300, 616, sc=1.15, sw=3.0)
    _fern_frond(s, 68, 724, 218, 656, pairs=5, span=22)
    _fern_frond(s, 532, 724, 382, 656, pairs=5, span=22)
    return s


def draw_79_orchid_twig_reptile():
    s = []
    page_frame(s, "double")
    # Horizontal branch across upper-center holding a coiled EMERALD TREE BOA!
    s.append(ribbon([(52, 366), (300, 354), (548, 366)], [18, 20, 18], fill="white", sw=3.8))
    # Iconic neat hanging saddle-coils of an Emerald Tree Boa draped symmetrically over the branch!
    for dx, depth in ((-116, 176), (-58, 214), (0, 234), (58, 214), (116, 176)):
        coil = [
            (300 + dx - 26, 336), (300 + dx - 32, 366 + depth * 0.6),
            (300 + dx, 366 + depth), (300 + dx + 32, 366 + depth * 0.6),
            (300 + dx + 26, 336),
        ]
        s.append(smooth_poly(coil, fill="white", sw=3.6))
        # Iconic white lightning/diamond dorsal patches on Emerald Tree Boa coils!
        s.append(poly(reg_poly(300 + dx, 366 + depth * 0.66, 15, 4, 0), fill="white", sw=2.4))
    # Triangular Emerald Tree Boa head resting calmly right on top of the center coil!
    head = [(242, 294), (266, 226), (334, 226), (358, 294), (300, 344)]
    s.append(smooth_poly(head, fill="white", sw=4.0))
    _frog_eye(s, 272, 274, r=14)
    _frog_eye(s, 328, 274, r=14)
    # Cute forked boa tongue flicking gently below snout
    s.append(line(300, 344, 300, 384, sw=2.6))
    s.append(line(300, 384, 288, 398, sw=2.4))
    s.append(line(300, 384, 312, 398, sw=2.4))
    # Trailing jungle orchids framing left & right corners!
    _orchid_flower(s, 126, 186, sc=0.92, sw=2.8)
    _orchid_flower(s, 474, 186, sc=0.92, sw=2.8)
    _jungle_leaf(s, 68, 724, 196, 636, width=28, veins=3)
    _jungle_leaf(s, 532, 724, 404, 636, width=28, veins=3)
    return s


def draw_80_tropical_lizard_study():
    s = []
    page_frame(s, "clean")
    # Giant broad ribbed tropical leaf sweeping diagonally from bottom-left to top-right
    leaf = [(68, 696), (118, 496), (256, 314), (424, 166), (528, 126), (504, 306), (376, 496), (218, 666)]
    s.append(smooth_poly(leaf, fill="white", sw=3.8))
    s.extend(open_curve([(86, 676), (274, 456), (508, 156)], sw=2.8))
    # Spiny-Tailed Rainforest Agamid Lizard perched diagonally facing up-right!
    # Long segmented spiny tail curving toward bottom-left
    s.append(ribbon([(244, 486), (174, 578), (118, 646), (166, 686)], [16, 12, 9, 6], fill="white", sw=3.4))
    # Four splayed gripping lizard limbs
    for lx, ly, tx, ty in (
        (294, 344, 236, 294), (356, 386, 418, 376),
        (236, 444, 184, 424), (294, 486, 356, 526),
    ):
        s.append(ribbon([(lx, ly), (tx, ty)], [14, 9], fill="white", sw=3.2))
    # Diamond-patterned agamid body angled diagonally up-right!
    s.append(rot_oval(296, 424, 96, 42, -46, fill="white", sw=4.0))
    for cx, cy in ((266, 456), (296, 424), (326, 392)):
        s.append(poly(reg_poly(cx, cy, 18, 4, 0), fill="white", sw=2.6))
    # Alert triangular lizard head looking up-right!
    head = [(336, 356), (366, 286), (434, 266), (414, 336), (366, 376)]
    s.append(smooth_poly(head, fill="white", sw=3.8))
    _bird_eye(s, 386, 314, r=10)
    # Companion corner fern & blossom
    _hibiscus(s, 464, 656, r=40)
    _fern_frond(s, 68, 126, 224, 206, pairs=5, span=22)
    return s


# ===========================================================================
# CATEGORY 9: JUNGLE ORCHIDS & HUMMINGBIRDS (81 - 90)
# ===========================================================================

def draw_81_hummingbird_orchid_spray():
    s = []
    page_frame(s, "double")
    # Lush hanging 3-blossom jungle orchid spray curving down right side!
    s.extend(open_curve([(496, 64), (476, 214), (446, 386), (474, 578), (434, 718)], sw=3.6))
    _orchid_flower(s, 434, 214, sc=1.05, sw=3.0)
    _orchid_flower(s, 396, 396, sc=1.22, sw=3.2)
    _orchid_flower(s, 444, 586, sc=1.0, sw=3.0)
    _jungle_leaf(s, 476, 146, 542, 236, width=22, veins=2)
    _jungle_leaf(s, 456, 486, 536, 466, width=22, veins=2)
    # Dynamic hovering Hummingbird on left sipping nectar directly from center orchid!
    _hummingbird(s, 204, 424, facing=1, sc=1.24, sw=3.6)
    # Delicate motion-flutter wing arcs
    s.append(arc(154, 286, 68, 36, 200, 120, sw=2.2))
    s.append(arc(186, 266, 78, 38, 210, 110, sw=2.0))
    # Lower-left foliage balance
    _fern_frond(s, 68, 724, 256, 656, pairs=5, span=24)
    return s


def draw_82_ruby_throat_hovering():
    s = []
    page_frame(s, "arch")
    # Hanging trumpet-vine flowers descending from upper-left!
    s.extend(open_curve([(72, 126), (146, 196), (174, 314)], sw=3.4))
    _jungle_leaf(s, 112, 166, 204, 118, width=22, veins=2)
    for tx, ty, ang in ((146, 336, 18), (118, 444, -12)):
        # Bell-shaped trumpet flower!
        bell = [
            (tx - 38, ty - 24), (tx + 12, ty - 16), (tx + 54, ty - 42),
            (tx + 46, ty + 42), (tx + 12, ty + 16), (tx - 38, ty + 24),
        ]
        s.append(smooth_poly(bell, fill="white", sw=3.4))
        s.append(oval(tx + 50, ty, 14, 38, fill="white", sw=2.8))
    # Large close-up Ruby-Throated Hummingbird hovering facing LEFT toward trumpet vine!
    _hummingbird(s, 376, 366, facing=-1, sc=1.35, sw=3.8)
    # Patterned scalloped gorget throat feathers!
    for row in range(2):
        s.append(arc(336, 356 + row * 12, 16, 8, 0, 180, sw=2.2))
    # Bottom jungle blooms & leaves
    _hibiscus(s, 146, 656, r=38)
    _hibiscus(s, 456, 656, r=38)
    _jungle_leaf(s, 300, 728, 196, 646, width=24, veins=2)
    _jungle_leaf(s, 300, 728, 404, 646, width=24, veins=2)
    return s


def draw_83_wild_vanilla_orchid():
    s = []
    page_frame(s, "scroll")
    # Climbing Wild Vanilla Orchid vine weaving vertically through center!
    s.append(ribbon([(284, 738), (336, 544), (264, 344), (316, 118)], [14, 13, 12, 10], fill="white", sw=3.6))
    # Broad glossy vanilla vine leaves alternating left & right
    _jungle_leaf(s, 316, 616, 486, 554, width=36, veins=3)
    _jungle_leaf(s, 296, 466, 114, 412, width=36, veins=3)
    _jungle_leaf(s, 286, 266, 466, 196, width=34, veins=3)
    # Hanging clusters of iconic long slender VANILLA BEAN PODS!
    for bx, by, ang in ((174, 596, 108), (196, 614, 96), (222, 604, 84)):
        s.append(rot_oval(bx, by, 72, 12, ang, fill="white", sw=3.0))
    # TWO HUGE OPEN STAR-SHAPED WILD VANILLA ORCHID BLOSSOMS!
    for vx, vy, r in ((214, 246, 98), (386, 456, 94)):
        for i in range(5):
            ang = math.radians(i * 72 - 90)
            s.append(rot_oval(vx + math.cos(ang) * r * 0.54, vy + math.sin(ang) * r * 0.54,
                              r * 0.56, r * 0.24, i * 72 - 90, fill="white", sw=3.2))
        # Tubular ruffled vanilla orchid trumpet center!
        s.append(oval(vx, vy, r * 0.34, r * 0.34, fill="white", sw=3.2))
        s.append(poly(star_pts(vx, vy, r * 0.26, r * 0.14, 8), fill="white", sw=2.4))
    return s


def draw_84_emerald_hummingbird_sip():
    s = []
    page_frame(s, "clean")
    # Hanging pendant Heliconia / Fuchsia bell-flower descending straight from top-center!
    s.append(ribbon([(296, 58), (304, 156), (300, 214)], [9, 8, 8], fill="white", sw=3.2))
    _jungle_leaf(s, 296, 118, 166, 76, width=24, veins=2)
    _jungle_leaf(s, 304, 118, 434, 76, width=24, veins=2)
    # Inverted pendant bell blossom with sweeping upturned sepals!
    s.append(oval(300, 224, 24, 18, fill="white", sw=3.2))
    for side in (-1, 1):
        s.append(smooth_poly([
            (300 + side * 12, 234), (300 + side * 96, 214), (300 + side * 144, 166),
            (300 + side * 104, 266), (300 + side * 24, 274),
        ], fill="white", sw=3.4))
    # Hanging bell corolla skirt & stamens
    bell = [(256, 264), (344, 264), (376, 366), (300, 386), (224, 366)]
    s.append(smooth_poly(bell, fill="white", sw=3.6))
    for dx in (-26, 0, 26):
        s.append(line(300 + dx, 376, 300 + dx * 1.15, 424, sw=2.4))
        s.append(oval(300 + dx * 1.15, 428, 7, 7, fill="white", sw=2.2))
    # Emerald Hummingbird hovering almost VERTICALLY right beneath the flower sipping UPWARD!
    # Wide fanned horizontal wings left & right!
    s.append(rot_oval(166, 526, 108, 32, -16, fill="white", sw=3.6))
    s.append(rot_oval(434, 526, 108, 32, 16, fill="white", sw=3.6))
    s.append(rot_oval(186, 566, 86, 24, 14, fill="white", sw=3.2))
    s.append(rot_oval(414, 566, 86, 24, -14, fill="white", sw=3.2))
    # Upright teardrop body & spread tail fan below
    for dx, ang in ((-24, 108), (0, 90), (24, 72)):
        s.append(rot_oval(300 + dx, 676, 54, 14, ang, fill="white", sw=3.0))
    s.append(oval(300, 566, 44, 76, fill="white", sw=3.8))
    s.append(oval(300, 486, 28, 24, fill="white", sw=3.6))
    # Vertical needle beak reaching straight UP into the bell blossom!
    s.append(poly([(292, 466), (300, 382), (308, 466)], fill="white", sw=3.2))
    _bird_eye(s, 288, 484, r=7)
    _bird_eye(s, 312, 484, r=7)
    return s


def draw_85_tropical_blossom_branch():
    s = []
    page_frame(s, "double")
    # Lush arched rainforest branch laden with Red Ginger cones, passionflowers & giant leaves!
    s.append(ribbon([(56, 544), (218, 474), (394, 466), (544, 526)], [20, 19, 18, 16], fill="white", sw=3.8))
    # Tall tiered RED GINGER torch cones rising on left & right!
    for gx, gy in ((156, 296), (444, 314)):
        s.append(line(gx, gy + 166, gx, gy - 114, sw=3.4))
        for k in range(5):
            y = gy + 74 - k * 38
            w = 54 - k * 8
            s.append(smooth_poly([(gx - w, y + 18), (gx, y - 24), (gx + w, y + 18), (gx, y + 32)], fill="white", sw=3.2))
    # Large central Passionflower blooming atop the arch!
    cx, cy = 300, 356
    for i in range(8):
        ang = math.radians(i * 45)
        s.append(rot_oval(cx + math.cos(ang) * 72, cy + math.sin(ang) * 72, 46, 18, i * 45, fill="white", sw=3.0))
    s.append(oval(cx, cy, 48, 48, fill="white", sw=3.0))
    s.append(oval(cx, cy, 22, 22, fill="white", sw=2.6))
    # Broad tropical leaves & lower blossoms
    _jungle_leaf(s, 134, 514, 68, 676, width=32, veins=3)
    _jungle_leaf(s, 466, 514, 532, 676, width=32, veins=3)
    _orchid_flower(s, 300, 626, sc=1.08, sw=3.0)
    return s


def draw_86_sunlit_orchid_nectar():
    s = []
    page_frame(s, "medallion")
    # Giant radiant sunlit central Hibiscus blossom with TWO symmetrical hummingbirds sipping left & right!
    s.append(ribbon([(300, 728), (300, 486)], [14, 11], fill="white", sw=3.6))
    _jungle_leaf(s, 300, 656, 174, 596, width=28, veins=3)
    _jungle_leaf(s, 300, 656, 426, 596, width=28, veins=3)
    # Huge centerpiece tropical blossom
    cx, cy = 300, 412
    for i in range(5):
        ang = math.radians(i * 72 - 90)
        s.append(rot_oval(cx + math.cos(ang) * 76, cy + math.sin(ang) * 76, 66, 48, i * 72 - 90, fill="white", sw=3.6))
    s.append(oval(cx, cy, 32, 32, fill="white", sw=3.4))
    # Symmetrical twin hummingbirds sipping from opposite sides of the blossom!
    _hummingbird(s, 146, 256, facing=1, sc=0.86, sw=3.2)
    _hummingbird(s, 454, 256, facing=-1, sc=0.86, sw=3.2)
    # Glowing sun rays behind upper medallion
    for ang_deg in (-125, -108, -90, -72, -55):
        rad = math.radians(ang_deg)
        s.append(line(300 + math.cos(rad) * 168, 344 + math.sin(rad) * 168,
                      300 + math.cos(rad) * 214, 344 + math.sin(rad) * 214, sw=2.6))
    return s


def draw_87_jewel_wing_hummingbird():
    s = []
    page_frame(s, "scroll")
    # Graceful Long-Tailed Streamertail Hummingbird swooping diagonally across the page!
    # TWO EXTRA-LONG FLOWING RIBBON TAIL STREAMERS curving gracefully in S-waves!
    s.append(ribbon([(256, 386), (166, 474), (104, 586), (176, 686), (274, 656)], [10, 9, 8, 12, 16], fill="white", sw=3.2))
    s.append(ribbon([(276, 404), (214, 514), (218, 616), (326, 696), (424, 646)], [10, 9, 8, 12, 16], fill="white", sw=3.2))
    # Swooping jeweled hummingbird high-center facing right!
    _hummingbird(s, 336, 294, facing=1, sc=1.22, sw=3.8)
    # Jewel-like geometric facet scales inside wings
    s.append(poly(reg_poly(286, 214, 18, 4, 0), fill="white", sw=2.4))
    s.append(poly(reg_poly(316, 206, 16, 4, 0), fill="white", sw=2.4))
    # Corner jungle flowers framing swoop
    _hibiscus(s, 118, 156, r=36)
    _orchid_flower(s, 466, 486, sc=0.92, sw=2.8)
    return s


def draw_88_canopy_orchid_cluster():
    s = []
    page_frame(s, "double")
    # Abundant circular floral bouquet of 5 layered Cattleya jungle orchids & glossy leaves!
    for ang_deg in (-150, -110, -70, -30, 10, 50, 90, 130, 170, 210):
        rad = math.radians(ang_deg)
        tx = max(56, min(544, 300 + math.cos(rad) * 234))
        ty = max(68, min(732, 400 + math.sin(rad) * 256))
        _jungle_leaf(s, 300, 400, tx, ty, width=28, veins=2, sw=2.8)
    # Outer ring of 4 lush orchids + 1 grand centerpiece orchid!
    _orchid_flower(s, 204, 246, sc=1.08, sw=3.2)
    _orchid_flower(s, 396, 246, sc=1.08, sw=3.2)
    _orchid_flower(s, 196, 526, sc=1.08, sw=3.2)
    _orchid_flower(s, 404, 526, sc=1.08, sw=3.2)
    _orchid_flower(s, 300, 386, sc=1.35, sw=3.6)
    # Decorative unopened orchid buds top & bottom
    for bx, by in ((300, 126), (300, 676)):
        s.append(oval(bx, by, 24, 34, fill="white", sw=3.2))
        s.append(line(bx, by - 28, bx, by + 28, sw=2.2))
    return s


def draw_89_dawn_jungle_hummingbird():
    s = []
    page_frame(s, "arch")
    # Rising dawn sun behind flowering jungle branch
    s.append(oval(446, 156, 52, 52, fill="white", sw=3.2))
    # Forked mossy branch cradling a woven cup nest!
    s.append(ribbon([(56, 544), (242, 496), (434, 496), (544, 536)], [22, 20, 18, 16], fill="white", sw=3.8))
    _jungle_leaf(s, 126, 526, 62, 412, width=26, veins=2)
    _hibiscus(s, 466, 424, r=38)
    # Woven mossy hummingbird cup nest resting securely on branch!
    nest = [(186, 424), (414, 424), (394, 524), (300, 554), (206, 524)]
    s.append(smooth_poly(nest, fill="white", sw=4.0))
    # Cross-hatched woven twigs across nest exterior
    for y in (454, 488, 518):
        s.extend(open_curve([(202, y), (300, y + 18), (398, y)], sw=2.4))
    for x in (244, 296, 352):
        s.append(line(x, 428, x - 12, 534, sw=2.2))
    # Two tiny speckled hummingbird eggs peeking beside the mother bird!
    s.append(rot_oval(346, 412, 20, 28, 16, fill="white", sw=3.0))
    s.append(rot_oval(376, 418, 18, 26, 26, fill="white", sw=3.0))
    # Cute mother Hummingbird nestled calmly inside the woven nest facing right!
    s.append(rot_oval(218, 396, 58, 16, -24, fill="white", sw=3.2))
    s.append(oval(266, 386, 62, 44, fill="white", sw=3.8))
    s.append(oval(316, 336, 32, 28, fill="white", sw=3.8))
    s.append(poly([(344, 326), (434, 314), (344, 342)], fill="white", sw=3.4))
    _bird_eye(s, 322, 332, r=9)
    # Bottom forest ferns
    _fern_frond(s, 72, 718, 276, 646, pairs=5, span=24)
    _fern_frond(s, 528, 718, 324, 646, pairs=5, span=24)
    return s


def draw_90_paradise_flower_spray():
    s = []
    page_frame(s, "clean")
    # Dramatic exotic bouquet: Hanging HELICONIA LOBSTER-CLAW bracts + Heart-shaped ANTHURIUMS!
    # Hanging Lobster-Claw Heliconia stem descending on left!
    s.append(ribbon([(166, 72), (178, 314), (174, 594)], [9, 8, 7], fill="white", sw=3.2))
    for k in range(5):
        side = -1 if k % 2 == 0 else 1
        y = 166 + k * 84
        claw = [
            (174, y), (174 + side * 88, y + 18), (174 + side * 112, y + 48),
            (174 + side * 66, y + 66), (174, y + 36),
        ]
        s.append(smooth_poly(claw, fill="white", sw=3.4))
    # Pair of glossy Heart-Shaped ANTHURIUM flowers rising on right!
    for ax, ay, sc in ((406, 266, 1.1), (424, 496, 0.96)):
        s.append(line(ax, ay + 64 * sc, ax - 24, 728, sw=3.4))
        heart = [
            (ax, ay + 86 * sc), (ax - 74 * sc, ay + 24 * sc), (ax - 84 * sc, ay - 44 * sc),
            (ax - 36 * sc, ay - 78 * sc), (ax, ay - 36 * sc), (ax + 36 * sc, ay - 78 * sc),
            (ax + 84 * sc, ay - 44 * sc), (ax + 74 * sc, ay + 24 * sc),
        ]
        s.append(smooth_poly(heart, fill="white", sw=3.8))
        # Iconic protruding Anthurium spadix spike!
        s.append(ribbon([(ax, ay - 16 * sc), (ax + 44 * sc, ay - 78 * sc)], [11 * sc, 7 * sc], fill="white", sw=3.2))
    # Lush ferns tying the bottom bouquet together
    _fern_frond(s, 296, 728, 86, 656, pairs=5, span=24)
    _fern_frond(s, 304, 728, 514, 656, pairs=5, span=24)
    return s


# ===========================================================================
# CATEGORY 10: FOREST FLOOR FRIENDS (91 - 100)
# ===========================================================================

def draw_91_malayan_tapir_meadow():
    s = []
    page_frame(s, "double")
    # Lush jungle meadow clearing with ferns & hibiscus framing a MALAYAN TAPIR!
    s.append(line(52, 608, 548, 608, sw=3.4))
    _fern_frond(s, 68, 724, 246, 656, pairs=5, span=24)
    _fern_frond(s, 532, 724, 354, 656, pairs=5, span=24)
    _hibiscus(s, 300, 684, r=36)
    # Sturdy Malayan Tapir walking right across the jungle meadow!
    # Four stout hooves/legs planted on meadow
    for lx in (166, 224, 326, 384):
        s.append(ribbon([(lx, 486), (lx + (8 if lx > 280 else -6), 604)], [22, 18], fill="white", sw=3.6))
        s.append(oval(lx + (8 if lx > 280 else -6), 604, 20, 10, fill="white", sw=3.0))
    # Rounded barrel Malayan Tapir torso
    body = [
        (124, 444), (144, 336), (256, 304), (376, 318),
        (424, 396), (404, 496), (256, 514), (146, 496),
    ]
    s.append(smooth_poly(body, fill="white", sw=4.0))
    # Iconic high-contrast Malayan Tapir WHITE SADDLE BAND across middle of body!
    saddle = [(214, 314), (326, 312), (336, 506), (206, 506)]
    s.append(smooth_poly(saddle, fill="white", sw=3.4))
    # Cute rounded white-tipped ears & curved flexible tapir proboscis snout!
    s.append(oval(404, 306, 18, 22, fill="white", sw=3.4))
    s.append(oval(444, 312, 16, 20, fill="white", sw=3.4))
    head = [
        (396, 336), (456, 326), (508, 366), (528, 434),
        (498, 456), (476, 412), (434, 434), (386, 424),
    ]
    s.append(smooth_poly(head, fill="white", sw=4.0))
    _bird_eye(s, 446, 366, r=10)
    # Overhead jungle canopy leaves
    _jungle_leaf(s, 68, 86, 218, 174, width=28, veins=3)
    _jungle_leaf(s, 532, 86, 382, 174, width=28, veins=3)
    return s


def draw_92_giant_fern_tapir_walk():
    s = []
    page_frame(s, "arch")
    # Towering overarching giant tree-ferns forming a lush cathedral over a South American Tapir!
    s.append(ribbon([(86, 738), (96, 486), (112, 236)], [22, 18, 14], fill="white", sw=3.6))
    s.append(ribbon([(514, 738), (504, 486), (488, 236)], [22, 18, 14], fill="white", sw=3.6))
    _fern_frond(s, 112, 246, 312, 146, pairs=6, span=26)
    _fern_frond(s, 488, 246, 288, 146, pairs=6, span=26)
    _fern_frond(s, 106, 336, 266, 286, pairs=5, span=22)
    _fern_frond(s, 494, 336, 334, 286, pairs=5, span=22)
    # Peaceful Tapir walking LEFT beneath the giant tree ferns!
    for lx in (218, 274, 356, 406):
        s.append(ribbon([(lx, 544), (lx, 666)], [19, 15], fill="white", sw=3.4))
    s.append(smooth_poly([(176, 486), (226, 412), (344, 404), (424, 456), (414, 554), (226, 566)], fill="white", sw=4.0))
    # Tapir head facing left with floppy trunk-snout
    s.append(oval(218, 404, 15, 19, fill="white", sw=3.2))
    s.append(smooth_poly([(224, 424), (166, 424), (118, 474), (138, 506), (174, 486), (224, 504)], fill="white", sw=3.8))
    _bird_eye(s, 186, 456, r=9)
    # Cute little jungle songbird perched happily right on top of the tapir's back!
    s.append(oval(314, 386, 26, 20, fill="white", sw=3.2))
    s.append(oval(292, 366, 16, 15, fill="white", sw=3.2))
    s.append(poly([(276, 364), (258, 370), (276, 376)], fill="white", sw=2.6))
    s.append(poly([(338, 384), (366, 366), (358, 396)], fill="white", sw=2.8))
    s.append(oval(288, 364, 4, 4, fill="#111111", sw=0))
    # Trail ground line & flowers
    s.append(line(56, 672, 544, 672, sw=3.4))
    _hibiscus(s, 300, 706, r=26)
    return s


def draw_93_amazon_tapir_glade():
    s = []
    page_frame(s, "clean")
    # Shallow sparkling Amazon stream with smooth river stones & overhanging vines!
    s.append(line(52, 566, 548, 566, sw=3.4))
    _river_wave_band(s, 626, amp=12, crests=4, sw=2.8)
    _river_wave_band(s, 686, amp=10, crests=4, sw=2.6)
    # Hanging vines across top
    for vx in (118, 246, 396, 496):
        s.extend(open_curve([(vx, 54), (vx - 10, 146), (vx + 8, 224)], sw=2.6))
        _jungle_leaf(s, vx, 156, vx + 36, 186, width=16, veins=1, sw=2.2)
    # Friendly Tapir wading waist-deep happily in the cool jungle stream facing right!
    s.append(ribbon([(174, 504), (166, 594)], [20, 16], fill="white", sw=3.4))
    s.append(ribbon([(336, 504), (344, 594)], [20, 16], fill="white", sw=3.4))
    # Splash rings around wading legs
    s.append(oval(166, 596, 46, 14, fill="white", sw=2.6))
    s.append(oval(344, 596, 46, 14, fill="white", sw=2.6))
    # Tapir body & raised joyful snout splashing water drops!
    s.append(smooth_poly([(126, 456), (156, 356), (274, 336), (376, 366), (394, 486), (256, 514), (144, 496)], fill="white", sw=4.0))
    s.append(oval(376, 336, 16, 20, fill="white", sw=3.2))
    s.append(smooth_poly([(366, 366), (434, 356), (496, 336), (508, 366), (456, 412), (376, 444)], fill="white", sw=3.8))
    _bird_eye(s, 414, 386, r=10)
    # Playful water droplets spraying off upturned snout!
    for dx, dy in ((514, 296), (484, 256), (528, 344)):
        s.append(smooth_poly([(dx, dy - 12), (dx + 8, dy + 4), (dx, dy + 12), (dx - 8, dy + 4)], fill="white", sw=2.4))
    return s


def draw_94_rainforest_capybara_rest():
    s = []
    page_frame(s, "scroll")
    # Peaceful jungle hot-spring / pond bank with a CHILL CAPYBARA & tiny frog on its head!
    s.append(oval(300, 646, 224, 68, fill="white", sw=3.4))
    lotus_blossom(s, 134, 636, scale=0.84, sw=2.8)
    lotus_blossom(s, 466, 636, scale=0.84, sw=2.8)
    # Plump cozy rectangular-rounded Capybara resting peacefully facing right!
    body = [
        (118, 566), (114, 444), (176, 356), (318, 356),
        (396, 412), (404, 544), (344, 586), (174, 586),
    ]
    s.append(smooth_poly(body, fill="white", sw=4.0))
    # Tucked resting capybara paws
    s.append(oval(364, 578, 34, 18, fill="white", sw=3.2))
    # Iconic boxy-gentle Capybara head with calm sleepy smile!
    s.append(oval(376, 314, 16, 18, fill="white", sw=3.2))
    head = [(364, 344), (424, 326), (496, 356), (504, 434), (434, 466), (366, 444)]
    s.append(smooth_poly(head, fill="white", sw=4.0))
    # Calm chill half-closed capybara eye & sweet gentle smile!
    s.append(line(412, 376, 444, 376, sw=3.2))
    s.append(arc(428, 376, 14, 10, 0, 180, sw=2.6))
    s.append(oval(488, 386, 10, 12, fill="white", sw=2.6))
    s.extend(open_curve([(446, 434), (476, 434), (496, 422)], sw=2.8))
    # ADORABLE TINY TREE FROG perched calmly right on top of the Capybara's head!!
    s.append(oval(426, 294, 34, 24, fill="white", sw=3.4))
    _frog_eye(s, 412, 266, r=12)
    _frog_eye(s, 440, 266, r=12)
    s.append(arc(426, 294, 18, 10, 15, 150, sw=2.4))
    # Lush canopy leaves overhead
    _jungle_leaf(s, 68, 118, 226, 196, width=28, veins=3)
    _jungle_leaf(s, 532, 118, 396, 186, width=26, veins=2)
    return s


def draw_95_understory_fern_trail():
    s = []
    page_frame(s, "double")
    # Mossy rainforest floor trail with an iconic GIANT ANTEATER walking right!
    s.append(line(52, 594, 548, 594, sw=3.4))
    # HUGE FLUFFY SWEEPING FAN TAIL of the Giant Anteater filling left half!
    tail = [
        (218, 434), (118, 356), (62, 412), (68, 526),
        (134, 578), (218, 514),
    ]
    s.append(smooth_poly(tail, fill="white", sw=3.8))
    for ang_deg in (148, 168, 188, 208):
        rad = math.radians(ang_deg)
        s.append(line(206, 466, 206 + math.cos(rad) * 124, 466 + math.sin(rad) * 98, sw=2.2))
    # Four sturdy clawed walking legs
    for lx in (236, 286, 356, 396):
        s.append(ribbon([(lx, 496), (lx, 592)], [18, 14], fill="white", sw=3.4))
    # Sloped Giant Anteater torso with signature bold DIAGONAL SHOULDER STRIPE!
    body = [(204, 444), (256, 366), (366, 376), (424, 444), (396, 514), (236, 514)]
    s.append(smooth_poly(body, fill="white", sw=4.0))
    # Bold diagonal white-bordered black wedge stripe across shoulder!
    s.append(poly([(284, 372), (376, 486), (344, 508), (256, 386)], fill="white", sw=3.2))
    # Iconic EXTRA-LONG TUBULAR ANTEATER SNOUT reaching right toward a termite mound!
    snout = [(404, 412), (464, 424), (534, 466), (528, 486), (456, 466), (396, 466)]
    s.append(smooth_poly(snout, fill="white", sw=3.8))
    s.append(oval(418, 404, 12, 14, fill="white", sw=3.0))
    s.append(oval(446, 434, 6, 6, fill="#111111", sw=0))
    # Forest floor ferns & mushrooms below trail
    _fern_frond(s, 72, 724, 276, 656, pairs=5, span=24)
    _fern_frond(s, 528, 724, 324, 656, pairs=5, span=24)
    _jungle_leaf(s, 300, 68, 196, 174, width=28, veins=3)
    _jungle_leaf(s, 300, 68, 404, 174, width=28, veins=3)
    return s


def draw_96_blossom_patch_tapir():
    s = []
    page_frame(s, "corners")
    # Giant blooming RAFFLESIA / jungle floor flower centered at bottom-right!
    cx, cy = 386, 606
    for i in range(5):
        ang = math.radians(i * 72 - 90)
        s.append(rot_oval(cx + math.cos(ang) * 74, cy + math.sin(ang) * 56, 56, 42, i * 72 - 90, fill="white", sw=3.4))
    s.append(oval(cx, cy, 42, 32, fill="white", sw=3.4))
    s.append(oval(cx, cy, 22, 16, fill="white", sw=2.6))
    # Curious front-three-quarter Tapir leaning down from left sniffing the giant flower!
    s.append(oval(196, 412, 108, 126, fill="white", sw=4.0))
    s.append(ribbon([(134, 496), (126, 626)], [22, 18], fill="white", sw=3.6))
    s.append(ribbon([(236, 496), (242, 626)], [22, 18], fill="white", sw=3.6))
    # Curious big tapir head & flexible snout extending right toward blossom!
    s.append(oval(218, 256, 20, 24, fill="white", sw=3.4))
    s.append(oval(312, 266, 20, 24, fill="white", sw=3.4))
    s.append(smooth_poly([(204, 326), (246, 266), (324, 286), (376, 396), (366, 474), (324, 466), (296, 412), (218, 396)], fill="white", sw=4.0))
    _bird_eye(s, 276, 326, r=11)
    # Scent swirl curls drifting up from flower to tapir's nose!
    s.extend(open_curve([(386, 526), (372, 496), (394, 474), (378, 448)], sw=2.4))
    # Framing top leaves
    _jungle_leaf(s, 68, 86, 196, 176, width=28, veins=3)
    _jungle_leaf(s, 532, 86, 404, 176, width=28, veins=3)
    return s


def draw_97_shady_jungle_clearing():
    s = []
    page_frame(s, "arch")
    # Forest floor mushrooms on right & NINE-BANDED JUNGLE ARMADILLO exploring left-center!
    s.append(line(56, 608, 544, 608, sw=3.4))
    for mx, my, rx in ((434, 544, 48), (496, 566, 34)):
        s.append(rrect(mx - 12, my, 24, 64 if rx > 40 else 42, 8, fill="white", sw=3.2))
        s.append(oval(mx, my, rx, 24, fill="white", sw=3.4))
    # Long banded armored tail curving on left
    s.append(ribbon([(154, 544), (82, 566), (62, 604)], [16, 11, 7], fill="white", sw=3.4))
    # Four clawed burrowing armadillo legs
    for lx in (186, 236, 296, 344):
        s.append(ribbon([(lx, 544), (lx, 604)], [14, 11], fill="white", sw=3.2))
    # Iconic DOMED BANDED ARMADILLO SHELL with crisp flood-fill armor plates!
    shell = [(134, 544), (144, 434), (218, 376), (318, 376), (376, 454), (376, 544)]
    s.append(smooth_poly(shell, fill="white", sw=4.0))
    # Neat vertical armor bands across the mid-shell!
    for x in (206, 232, 258, 284, 310):
        s.append(line(x, 382, x, 544, sw=2.8))
    # Geometric mosaic dots on front & rear armored shields!
    for sx, sy in ((166, 466), (176, 506), (344, 476), (346, 514)):
        s.append(oval(sx, sy, 10, 10, fill="white", sw=2.2))
    # Pointed armadillo head & tall rabbit-like ears sniffing mushrooms!
    s.append(rot_oval(376, 386, 16, 34, -18, fill="white", sw=3.2))
    s.append(rot_oval(404, 392, 15, 32, 12, fill="white", sw=3.2))
    s.append(smooth_poly([(366, 456), (414, 456), (464, 506), (456, 526), (386, 524)], fill="white", sw=3.8))
    _bird_eye(s, 404, 484, r=8)
    # Lush canopy arch foliage overhead
    _fern_frond(s, 68, 224, 286, 146, pairs=6, span=26)
    _fern_frond(s, 532, 224, 314, 146, pairs=6, span=26)
    _hibiscus(s, 146, 686, r=36)
    return s


def draw_98_spotted_calf_tapir():
    s = []
    page_frame(s, "double")
    # Playful STRIPED & SPOTTED BABY TAPIR CALF trotting happily in a flower meadow!
    s.append(line(52, 608, 548, 608, sw=3.4))
    # Trotting baby tapir legs (dynamic playful stride!)
    s.append(ribbon([(196, 514), (166, 594)], [16, 13], fill="white", sw=3.4))
    s.append(ribbon([(246, 514), (274, 594)], [16, 13], fill="white", sw=3.4))
    s.append(ribbon([(336, 514), (318, 594)], [16, 13], fill="white", sw=3.4))
    s.append(ribbon([(376, 504), (424, 586)], [16, 13], fill="white", sw=3.4))
    # Cute compact rounded baby tapir body
    s.append(oval(286, 444, 122, 84, fill="white", sw=4.0))
    # Iconic BABY TAPIR watermelon camouflage stripes & spots!
    for y in (414, 444, 474):
        for x in (214, 274, 334):
            s.append(oval(x, y, 22, 9, fill="white", sw=2.4))
    # Big cute baby tapir head & bouncy little trunk-nose!
    s.append(oval(376, 314, 18, 22, fill="white", sw=3.4))
    s.append(oval(424, 318, 18, 22, fill="white", sw=3.4))
    s.append(smooth_poly([(364, 356), (424, 336), (484, 376), (496, 434), (464, 444), (434, 412), (386, 434)], fill="white", sw=4.0))
    _bird_eye(s, 424, 376, r=12)
    # Fluttering butterfly friend & cheerful blossoms around baby tapir!
    s.append(rot_oval(476, 206, 34, 20, -24, fill="white", sw=3.0))
    s.append(rot_oval(516, 224, 28, 16, 24, fill="white", sw=3.0))
    s.append(oval(492, 222, 7, 20, fill="white", sw=2.8))
    _hibiscus(s, 134, 676, r=36)
    _hibiscus(s, 300, 684, r=34)
    _hibiscus(s, 466, 676, r=36)
    cloud_scroll(s, 174, 134, scale=0.92, sw=2.8)
    return s


def draw_99_mossy_floor_explorer():
    s = []
    page_frame(s, "clean")
    # Fallen mossy jungle log spanning lower half
    s.append(ribbon([(52, 578), (286, 544), (546, 566)], [34, 36, 34], fill="white", sw=3.8))
    # Adorable RING-TAILED COATI (Coatimundi) exploring the log with tall upright striped tail!
    # Iconic tall upright RINGED COATI TAIL rising like a flag on the left!
    s.append(ribbon([(186, 444), (146, 336), (138, 214), (166, 136)], [18, 16, 14, 12], fill="white", sw=3.6))
    for ty in (176, 224, 274, 324, 374):
        s.append(line(128, ty, 174, ty, sw=2.6))
    # Agile legs stepping along log
    for lx in (206, 256, 336, 384):
        s.append(ribbon([(lx, 496), (lx + 6, 554)], [16, 13], fill="white", sw=3.4))
    # Elongated furry Coati torso
    s.append(rot_oval(286, 456, 108, 52, -4, fill="white", sw=4.0))
    # Cute pointed upturned sniffing Coati head with raccoon-like face mask!
    s.append(oval(376, 376, 15, 18, fill="white", sw=3.2))
    head = [(366, 412), (414, 386), (484, 396), (512, 376), (504, 414), (446, 456), (376, 456)]
    s.append(smooth_poly(head, fill="white", sw=3.8))
    s.append(oval(506, 386, 10, 10, fill="#111111", sw=0))
    _bird_eye(s, 424, 412, r=10)
    # Juicy wild berries on right end of log that Coati is sniffing!
    for bx, by in ((476, 514), (506, 514), (492, 488)):
        s.append(oval(bx, by, 16, 16, fill="white", sw=3.0))
    _fern_frond(s, 72, 724, 266, 656, pairs=5, span=24)
    _hibiscus(s, 444, 676, r=38)
    _jungle_leaf(s, 532, 86, 366, 176, width=28, veins=3)
    return s


def draw_100_deep_rainforest_sanctuary():
    s = []
    page_frame(s, "double")
    # GRAND FINALE PANORAMA uniting ALL rainforest layers: Canopy, Mid-story & Forest Floor!
    # Radiant jungle sun positioned cleanly at upper-right clear of the toucan!
    s.append(oval(358, 108, 36, 36, fill="white", sw=3.2))
    for i in range(8):
        a = math.radians(i * 45)
        s.append(line(358 + math.cos(a) * 44, 108 + math.sin(a) * 44,
                      358 + math.cos(a) * 58, 108 + math.sin(a) * 58, sw=2.2))
    # Towering Kapok tree trunks framing left & right edges + leafy canopy crowns!
    s.append(ribbon([(72, 738), (82, 412), (96, 134)], [28, 24, 20], fill="white", sw=3.8))
    s.append(ribbon([(528, 738), (518, 412), (504, 134)], [28, 24, 20], fill="white", sw=3.8))
    s.append(oval(104, 114, 48, 34, fill="white", sw=3.2))
    s.append(oval(496, 114, 48, 34, fill="white", sw=3.2))
    s.append(ribbon([(86, 214), (242, 186), (396, 196), (514, 224)], [16, 15, 15, 16], fill="white", sw=3.6))
    # LAYER 1 (CANOPY): Mini Toco Toucan perched on upper-left branch + Hanging Sloth on upper-right!
    s.append(oval(176, 152, 26, 34, fill="white", sw=3.2))
    s.append(smooth_poly([(196, 132), (248, 132), (260, 154), (196, 160)], fill="white", sw=3.0))
    _bird_eye(s, 186, 140, r=6)
    # Cute hanging sloth on right canopy branch
    s.append(ribbon([(386, 266), (376, 206)], [10, 8], fill="white", sw=2.8))
    s.append(ribbon([(444, 266), (454, 214)], [10, 8], fill="white", sw=2.8))
    s.append(oval(414, 286, 48, 32, fill="white", sw=3.4))
    _sloth_face(s, 376, 276, r=26, sleeping=False, sw=2.8)
    # LAYER 2 (MID-STORY): Graceful Blue Morpho Butterfly fluttering right through center!
    for side in (-1, 1):
        s.append(rot_oval(300 + side * 52, 376, 52, 32, side * -24, fill="white", sw=3.4))
        s.append(rot_oval(300 + side * 42, 424, 38, 24, side * 26, fill="white", sw=3.2))
    s.append(oval(300, 404, 10, 44, fill="white", sw=3.2))
    # LAYER 3 (FOREST FLOOR & RIVER): Sparkling river + smiling tree frog on lily pad + peaceful capybara!
    s.append(line(72, 578, 528, 578, sw=3.2))
    # Peaceful resting capybara on left bank with ear & gentle smile
    s.append(oval(206, 544, 68, 42, fill="white", sw=3.4))
    s.append(oval(258, 486, 9, 10, fill="white", sw=2.8))
    s.append(oval(276, 514, 32, 26, fill="white", sw=3.4))
    s.append(line(274, 506, 290, 506, sw=2.4))
    s.append(arc(284, 520, 12, 7, 15, 150, sw=2.2))
    # Smiling tiny frog on giant lotus lily pad on right river!
    s.append(oval(404, 646, 78, 30, fill="white", sw=3.2))
    s.append(oval(404, 616, 32, 24, fill="white", sw=3.2))
    _frog_eye(s, 390, 594, r=10)
    _frog_eye(s, 418, 594, r=10)
    # River ripples & corner tropical hibiscus blooms
    _river_wave_band(s, 706, amp=10, crests=4, sw=2.6)
    _hibiscus(s, 146, 666, r=32)
    _jungle_leaf(s, 118, 296, 186, 256, width=20, veins=2)
    _jungle_leaf(s, 482, 356, 414, 396, width=20, veins=2)
    return s


PART_2B_ITEMS = [
    ("Sunlit Iguana Perch", "Chameleons & Reptiles", draw_76_sunlit_iguana_perch),
    ("Rainbow Stripe Chameleon", "Chameleons & Reptiles", draw_77_rainbow_stripe_chameleon),
    ("Leaf-Crest Chameleon", "Chameleons & Reptiles", draw_78_leaf_crest_chameleon),
    ("Orchid Twig Reptile", "Chameleons & Reptiles", draw_79_orchid_twig_reptile),
    ("Tropical Lizard Study", "Chameleons & Reptiles", draw_80_tropical_lizard_study),
    ("Hummingbird & Orchid Spray", "Jungle Orchids & Hummingbirds", draw_81_hummingbird_orchid_spray),
    ("Ruby-Throat Hovering", "Jungle Orchids & Hummingbirds", draw_82_ruby_throat_hovering),
    ("Wild Vanilla Orchid", "Jungle Orchids & Hummingbirds", draw_83_wild_vanilla_orchid),
    ("Emerald Hummingbird Sip", "Jungle Orchids & Hummingbirds", draw_84_emerald_hummingbird_sip),
    ("Tropical Blossom Branch", "Jungle Orchids & Hummingbirds", draw_85_tropical_blossom_branch),
    ("Sunlit Orchid Nectar", "Jungle Orchids & Hummingbirds", draw_86_sunlit_orchid_nectar),
    ("Jewel-Wing Hummingbird", "Jungle Orchids & Hummingbirds", draw_87_jewel_wing_hummingbird),
    ("Canopy Orchid Cluster", "Jungle Orchids & Hummingbirds", draw_88_canopy_orchid_cluster),
    ("Dawn Jungle Hummingbird", "Jungle Orchids & Hummingbirds", draw_89_dawn_jungle_hummingbird),
    ("Paradise Flower Spray", "Jungle Orchids & Hummingbirds", draw_90_paradise_flower_spray),
    ("Malayan Tapir Meadow", "Forest Floor Friends", draw_91_malayan_tapir_meadow),
    ("Giant Fern Tapir Walk", "Forest Floor Friends", draw_92_giant_fern_tapir_walk),
    ("Amazon Tapir Glade", "Forest Floor Friends", draw_93_amazon_tapir_glade),
    ("Rainforest Capybara Rest", "Forest Floor Friends", draw_94_rainforest_capybara_rest),
    ("Understory Fern Trail", "Forest Floor Friends", draw_95_understory_fern_trail),
    ("Blossom Patch Tapir", "Forest Floor Friends", draw_96_blossom_patch_tapir),
    ("Shady Jungle Clearing", "Forest Floor Friends", draw_97_shady_jungle_clearing),
    ("Spotted Calf Tapir", "Forest Floor Friends", draw_98_spotted_calf_tapir),
    ("Mossy Floor Explorer", "Forest Floor Friends", draw_99_mossy_floor_explorer),
    ("Deep Rainforest Sanctuary", "Forest Floor Friends", draw_100_deep_rainforest_sanctuary),
]
