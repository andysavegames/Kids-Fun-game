#!/usr/bin/env python3
"""
Bundle 18 (Hard: Mythical Creatures & Legends) — Part 4 of 5 (Drawings 61–80).

20 genuinely bespoke, hand-crafted monochrome vector illustrations:
  - 61–70: Forest & Ancient Guardians
  - 71–80: Celestial & Cosmic Beasts

Every drawing has a unique silhouette, pose, composition, and flood-fillable
intricate Hard-level linework kept cleanly inside the 600x800 page frame.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
    arc,
    bat_wing,
    catmull_closed,
    catmull_open,
    cloud_scroll,
    crescent_moon_poly,
    faceted_gem,
    feathered_wing_fan,
    flame_plume,
    line,
    lotus_blossom,
    mythic_eye,
    open_curve,
    oval,
    page_frame,
    poly,
    reg_poly,
    ribbon,
    rot_oval,
    rrect,
    scale_arcs_in_oval,
    smooth_poly,
    star_pts,
)


def _gear_poly(cx, cy, r_out, r_in, teeth=10, rot_deg=0):
    """Closed flood-fillable cogwheel / clockwork gear polygon."""
    pts = []
    step = 360.0 / float(teeth)
    for k in range(teeth):
        a0 = math.radians(rot_deg + k * step)
        a1 = math.radians(rot_deg + k * step + step * 0.22)
        a2 = math.radians(rot_deg + k * step + step * 0.50)
        a3 = math.radians(rot_deg + k * step + step * 0.72)
        pts.append((cx + math.cos(a0) * r_in, cy + math.sin(a0) * r_in))
        pts.append((cx + math.cos(a1) * r_out, cy + math.sin(a1) * r_out))
        pts.append((cx + math.cos(a2) * r_out, cy + math.sin(a2) * r_out))
        pts.append((cx + math.cos(a3) * r_in, cy + math.sin(a3) * r_in))
    return pts


def _leaf_cluster(s, cx, cy, scale=1.0, sw=2.6):
    """Layered oak-leaf / foliage tuft cluster."""
    r = scale
    s.append(smooth_poly([
        (cx - 48 * r, cy + 16 * r),
        (cx - 56 * r, cy - 12 * r),
        (cx - 32 * r, cy - 32 * r),
        (cx, cy - 42 * r),
        (cx + 32 * r, cy - 32 * r),
        (cx + 56 * r, cy - 12 * r),
        (cx + 48 * r, cy + 16 * r),
    ], fill="white", sw=sw))
    s.append(arc(cx - 18 * r, cy - 4 * r, 14 * r, 10 * r, 190, 170, sw=max(2.0, sw - 0.5)))
    s.append(arc(cx + 18 * r, cy - 4 * r, 14 * r, 10 * r, 190, 170, sw=max(2.0, sw - 0.5)))


# =============================================================================
# 61–70: FOREST & ANCIENT GUARDIANS
# =============================================================================

def draw_61_ancient_oak_treant():
    """61. Ancient Oak Treant — towering living oak guardian with leafy crown & shoulder owl."""
    s = []
    page_frame(s, "corners")

    # Lush layered canopy crown clusters across top
    _leaf_cluster(s, 148, 178, 1.35, sw=3.2)
    _leaf_cluster(s, 452, 178, 1.35, sw=3.2)
    _leaf_cluster(s, 236, 128, 1.45, sw=3.4)
    _leaf_cluster(s, 364, 128, 1.45, sw=3.4)
    _leaf_cluster(s, 300, 104, 1.55, sw=3.6)

    # Spreading gnarled oak branch arms extending left & right
    s.append(ribbon([(226, 366), (134, 314), (74, 246)], [28, 18, 8], fill="white", sw=3.6))
    s.append(ribbon([(374, 366), (466, 314), (526, 246)], [28, 18, 8], fill="white", sw=3.6))
    # Hanging forest spirit lanterns dangling from branch tips
    for lx in (96, 504):
        s.append(line(lx, 276, lx, 332, sw=2.4))
        s.append(poly([(lx - 18, 332), (lx + 18, 332), (lx + 24, 376), (lx, 396), (lx - 24, 376)], fill="white", sw=2.8))
        s.append(oval(lx, 360, 9, 12, fill="white", sw=2.2))

    # Mighty gnarled oak trunk body flaring into gripping root-feet
    s.append(smooth_poly([
        (216, 212), (384, 212), (406, 444), (484, 624), (534, 718),
        (434, 718), (376, 616), (300, 650), (224, 616), (166, 718),
        (66, 718), (116, 624), (194, 444)
    ], fill="white", sw=4.2))
    # Vertical bark grain furrows
    s.extend(open_curve([(242, 236), (232, 386), (178, 636)], sw=2.4))
    s.extend(open_curve([(358, 236), (368, 386), (422, 636)], sw=2.4))
    s.extend(open_curve([(300, 486), (294, 574), (300, 646)], sw=2.4))

    # Wise Ancient Bark Face carved in upper trunk
    # Thick leafy eyebrows
    s.append(smooth_poly([(222, 286), (288, 298), (282, 318), (220, 310)], fill="white", sw=3.0))
    s.append(smooth_poly([(378, 286), (312, 298), (318, 318), (380, 310)], fill="white", sw=3.0))
    mythic_eye(s, 258, 332, 18, 11, dir_x=1, sw=3.0)
    mythic_eye(s, 342, 332, 18, 11, dir_x=-1, sw=3.0)
    # Gnarled bark nose & long flowing moss-beard tendrils
    s.append(smooth_poly([(288, 326), (312, 326), (322, 386), (300, 398), (278, 386)], fill="white", sw=3.2))
    s.append(smooth_poly([
        (232, 394), (274, 404), (326, 404), (368, 394),
        (360, 474), (330, 526), (300, 548), (270, 526), (240, 474)
    ], fill="white", sw=3.4))
    s.extend(open_curve([(268, 418), (264, 478), (276, 524)], sw=2.2))
    s.extend(open_curve([(332, 418), (336, 478), (324, 524)], sw=2.2))

    # Cute tiny woodland Owl perched inside left-shoulder hollow!
    s.append(oval(172, 344, 24, 28, fill="white", sw=3.0))
    s.append(oval(172, 312, 20, 18, fill="white", sw=2.8))
    s.append(oval(164, 310, 5, 5, fill="#111111", sw=0))
    s.append(oval(180, 310, 5, 5, fill="#111111", sw=0))
    s.append(poly([(168, 318), (176, 318), (172, 326)], fill="white", sw=2.0))

    # Mossy forest boulders & toadstools between root-feet
    s.append(oval(300, 704, 56, 30, fill="white", sw=3.2))
    for mx, my, r in ((218, 706, 20), (382, 706, 22)):
        s.append(rrect(mx - 6, my - 10, 12, 24, 3, fill="white", sw=2.4))
        s.append(smooth_poly([(mx - r, my - 8), (mx, my - r * 1.4), (mx + r, my - 8)], fill="white", sw=2.6))
    return s


def draw_62_lantern_moss_golem():
    """62. Lantern Moss Golem — sculpted granite woodland golem cradling a tiny hanging lantern."""
    s = []
    page_frame(s, "double")

    # Forest background pines & ferns
    for px in (88, 134, 488, 524):
        s.append(poly([(px, 210), (px - 36, 366), (px + 36, 366)], fill="white", sw=2.6))
        s.append(poly([(px, 286), (px - 44, 456), (px + 44, 456)], fill="white", sw=2.6))

    # Ground mossy clearing
    s.append(smooth_poly([(46, 668), (186, 646), (414, 646), (554, 668), (554, 742), (46, 742)], fill="white", sw=3.4))

    # Massive faceted stone legs & planted slab feet
    s.append(poly([(194, 514), (284, 514), (274, 678), (178, 678)], fill="white", sw=4.0))
    s.append(poly([(316, 514), (406, 514), (422, 678), (326, 678)], fill="white", sw=4.0))
    s.append(rrect(164, 654, 118, 38, 8, fill="white", sw=3.6))
    s.append(rrect(318, 654, 118, 38, 8, fill="white", sw=3.6))

    # Colossal Faceted Granite Torso & Mossy Boulder Shoulders
    s.append(poly([
        (134, 248), (224, 198), (376, 198), (466, 248),
        (444, 444), (394, 528), (206, 528), (156, 444)
    ], fill="white", sw=4.4))
    # Stone facet crack lines
    s.append(line(166, 336, 246, 366, sw=2.6))
    s.append(line(434, 336, 354, 366, sw=2.6))
    s.append(line(214, 444, 386, 444, sw=2.6))

    # Glowing Hexagonal Carved Rune Crystal embedded in center of chest
    faceted_gem(s, 300, 376, 38, 52, sw=3.4)
    # Swirling ancient runes flanking the chest crystal
    s.append(poly(reg_poly(224, 386, 18, 4, 0), fill="white", sw=2.4))
    s.append(poly(reg_poly(376, 386, 18, 4, 0), fill="white", sw=2.4))

    # Sprouting Moss Tuft & Toadstool Cap Mushrooms growing atop stone shoulders!
    _leaf_cluster(s, 182, 206, 0.92, sw=2.8)
    _leaf_cluster(s, 418, 206, 0.92, sw=2.8)
    for mx, my, mr in ((152, 168, 22), (434, 164, 24), (462, 186, 16)):
        s.append(rrect(mx - 6, my, 12, 26, 3, fill="white", sw=2.6))
        s.append(smooth_poly([(mx - mr, my + 4), (mx, my - mr * 1.15), (mx + mr, my + 4)], fill="white", sw=2.8))

    # Blocky Sculpted Ancient Golem Head inset between massive shoulders
    s.append(poly([(244, 192), (356, 192), (374, 266), (344, 304), (256, 304), (226, 266)], fill="white", sw=4.0))
    s.append(oval(276, 248, 13, 13, fill="white", sw=3.0))
    s.append(oval(324, 248, 13, 13, fill="white", sw=3.0))
    s.append(oval(276, 248, 5, 5, fill="#111111", sw=0))
    s.append(oval(324, 248, 5, 5, fill="#111111", sw=0))
    s.append(line(268, 282, 332, 282, sw=2.8))

    # Left colossal arm hanging down beside boulder knee
    s.append(poly([(144, 286), (84, 336), (66, 514), (126, 536), (168, 412)], fill="white", sw=4.0))
    s.append(rrect(62, 504, 72, 62, 12, fill="white", sw=3.6))

    # Right colossal arm reaching outward holding a tiny glowing iron Forest Lantern!
    s.append(poly([(456, 286), (518, 344), (528, 478), (470, 492), (436, 396)], fill="white", sw=4.0))
    s.append(rrect(456, 466, 76, 52, 12, fill="white", sw=3.6))
    # Tiny delicate glowing lantern dangling from golem's stone fingers
    lx, ly = 494, 576
    s.append(line(lx, 518, lx, 540, sw=2.8))
    s.append(poly([(lx - 22, 540), (lx + 22, 540), (lx + 28, 600), (lx, 622), (lx - 28, 600)], fill="white", sw=3.0))
    s.append(oval(lx, 578, 11, 16, fill="white", sw=2.4))
    return s


def draw_63_crowned_stag_leshy():
    """63. Crowned Stag Leshy — tall Slavic forest spirit with giant branching antlers & staff."""
    s = []
    page_frame(s, "arch")

    # Monumental Branching Tree-Antler Crown spanning the upper arch
    s.append(ribbon([(274, 214), (212, 152), (132, 118), (78, 148)], [13, 10, 7, 4], fill="white", sw=3.4))
    s.append(ribbon([(212, 152), (178, 92)], [9, 4], fill="white", sw=2.8))
    s.append(ribbon([(154, 126), (112, 82)], [8, 4], fill="white", sw=2.8))
    s.append(ribbon([(326, 214), (388, 152), (468, 118), (522, 148)], [13, 10, 7, 4], fill="white", sw=3.4))
    s.append(ribbon([(388, 152), (422, 92)], [9, 4], fill="white", sw=2.8))
    s.append(ribbon([(446, 126), (488, 82)], [8, 4], fill="white", sw=2.8))
    # Hanging tiny woodland bells & oak leaves dangling from antlers
    for bx, by in ((132, 156), (194, 186), (406, 186), (468, 156)):
        s.append(line(bx, by - 26, bx, by, sw=2.0))
        s.append(oval(bx, by + 10, 10, 12, fill="white", sw=2.4))

    # Two perched woodland songbirds resting on the upper antlers
    for sx, side in ((164, 1), (436, -1)):
        s.append(rot_oval(sx, 118, 18, 12, -12 * side, fill="white", sw=2.6))
        s.append(oval(sx + side * 14, 108, 10, 10, fill="white", sw=2.4))
        s.append(poly([(sx + side * 22, 106), (sx + side * 32, 110), (sx + side * 22, 114)], fill="white", sw=2.0))

    # Tall Layered Pine-Needle Woodland Cloak & Hooded Shoulders
    s.append(smooth_poly([
        (232, 286), (368, 286), (446, 718), (154, 718)
    ], fill="white", sw=4.0))
    # Layered leafy pine-bough mantle tiers across shoulders & skirt
    for tier_y, half_w in ((344, 102), (434, 116), (540, 134), (642, 146)):
        pts = [(300 - half_w, tier_y)]
        for k in range(7):
            fx = (300 - half_w) + k * (half_w * 2 / 6.0)
            pts.append((fx, tier_y + (26 if k % 2 == 1 else 0)))
        pts.append((300 + half_w, tier_y))
        s.extend(open_curve(pts, sw=2.8, steps=2))

    # Noble Stag-Skull / Woodland Spirit Mask Face
    s.append(smooth_poly([
        (252, 214), (348, 214), (358, 286), (324, 344), (300, 356), (276, 344), (242, 286)
    ], fill="white", sw=3.8))
    mythic_eye(s, 276, 270, 14, 8, dir_x=1, sw=2.8)
    mythic_eye(s, 324, 270, 14, 8, dir_x=-1, sw=2.8)
    s.append(poly([(300, 224), (312, 246), (300, 260), (288, 246)], fill="white", sw=2.4))
    # Flowing leaf-beard
    s.append(poly([(264, 328), (300, 398), (336, 328)], fill="white", sw=3.0))

    # Twisted Shepherd Spirit Crook Staff held firmly in right hand
    s.append(ribbon([(448, 720), (444, 480), (464, 336), (496, 274), (456, 250), (434, 286)], [10, 10, 9, 8, 7, 5], fill="white", sw=3.4))
    # Floating glowing forest crystal inside staff crook
    faceted_gem(s, 466, 294, 14, 20, sw=2.4)
    # Reaching arms
    s.append(ribbon([(364, 336), (414, 386), (448, 412)], [18, 15, 12], fill="white", sw=3.2))
    s.append(ribbon([(236, 336), (174, 394), (144, 444)], [18, 15, 12], fill="white", sw=3.2))
    # Glowing acorn charm in left palm
    s.append(oval(134, 466, 18, 22, fill="white", sw=2.8))
    s.append(arc(134, 454, 20, 12, 180, 180, sw=2.8))
    return s


def draw_64_blossom_dryad():
    """64. Blossom Dryad Nymph — tree spirit rising from a spiraling willow trunk with butterflies."""
    s = []
    page_frame(s, "scroll")

    # Swirling Spiraling Living Willow Trunk forming the Dryad's lower body & pedestal
    s.append(smooth_poly([
        (112, 724), (174, 624), (218, 496), (254, 404), (346, 404),
        (382, 496), (426, 624), (488, 724), (364, 724), (300, 678), (236, 724)
    ], fill="white", sw=4.0))
    # Spiral wood grain ribbons twisting up trunk
    s.extend(open_curve([(164, 714), (226, 616), (256, 504), (324, 424)], sw=2.6))
    s.extend(open_curve([(436, 714), (374, 616), (344, 504), (276, 424)], sw=2.6))
    s.extend(open_curve([(234, 706), (296, 614), (336, 526)], sw=2.2))

    # Cascading Willow Vine Hair & Cherry Blossom Crown framing her silhouette
    s.append(smooth_poly([
        (228, 206), (146, 256), (112, 396), (144, 536), (206, 466),
        (246, 394), (354, 394), (394, 466), (456, 536), (488, 396), (454, 256), (372, 206)
    ], fill="white", sw=3.4))
    s.extend(open_curve([(174, 274), (146, 376), (154, 488)], sw=2.2))
    s.extend(open_curve([(426, 274), (454, 376), (446, 488)], sw=2.2))

    # Graceful Dryad Upper Torso & Leaf-Petal Gown
    s.append(smooth_poly([(256, 286), (344, 286), (350, 412), (250, 412)], fill="white", sw=3.6))
    for lx, ang in ((268, -24), (300, 0), (332, 24)):
        s.append(rot_oval(lx, 366, 16, 32, ang, fill="white", sw=2.6))

    # Outstretched Arms cradling a floating Woodland Crystal Sphere above center-left
    s.append(ribbon([(256, 306), (186, 294), (156, 242)], [12, 10, 8], fill="white", sw=3.0))
    s.append(ribbon([(344, 306), (414, 294), (444, 242)], [12, 10, 8], fill="white", sw=3.0))

    # Dryad Head & Five-Petal Blossom Diadem Crown
    s.append(oval(300, 234, 38, 44, fill="white", sw=3.6))
    mythic_eye(s, 284, 234, 9, 5.5, dir_x=1, sw=2.5)
    mythic_eye(s, 316, 234, 9, 5.5, dir_x=-1, sw=2.5)
    s.append(arc(300, 254, 11, 6, 15, 150, sw=2.4))
    # Blooming 5-petal cherry blossoms crowning her head & vines
    for fx, fy, r in ((256, 192, 18), (300, 174, 22), (344, 192, 18), (186, 468, 16), (414, 468, 16)):
        for k in range(5):
            ang = math.radians(k * 72 - 18)
            s.append(oval(fx + math.cos(ang) * (r * 0.68), fy + math.sin(ang) * (r * 0.68), r * 0.48, r * 0.48, fill="white", sw=2.2))
        s.append(oval(fx, fy, r * 0.34, r * 0.34, fill="white", sw=2.0))

    # Floating Forest Butterflies fluttering near her hands
    for bx, by, sc in ((134, 168, 1.0), (466, 168, 1.0), (118, 604, 0.85), (482, 604, 0.85)):
        s.append(rot_oval(bx - 18 * sc, by - 10 * sc, 22 * sc, 15 * sc, -24, fill="white", sw=2.6))
        s.append(rot_oval(bx + 18 * sc, by - 10 * sc, 22 * sc, 15 * sc, 24, fill="white", sw=2.6))
        s.append(rot_oval(bx - 14 * sc, by + 12 * sc, 16 * sc, 11 * sc, 24, fill="white", sw=2.4))
        s.append(rot_oval(bx + 14 * sc, by + 12 * sc, 16 * sc, 11 * sc, -24, fill="white", sw=2.4))
        s.append(oval(bx, by, 4 * sc, 18 * sc, fill="white", sw=2.2))
    return s


def draw_65_crystal_cave_troll():
    """65. Crystal Cave Troll — subterranean cavern guardian bristling with giant quartz crystals."""
    s = []
    page_frame(s, "double")

    # Hanging cavern stalactites along top border
    s.append(poly([
        (46, 46), (554, 46), (554, 124), (504, 178), (468, 116),
        (414, 156), (376, 98), (300, 144), (224, 98), (186, 156), (132, 116), (96, 178), (46, 124)
    ], fill="white", sw=3.2))

    # Giant Jagged Quartz Crystal Spires erupting from the Troll's massive hunched back!
    crystals = [
        [(184, 286), (126, 156), (168, 134), (226, 256)],
        [(234, 256), (228, 112), (274, 112), (284, 246)],
        [(316, 246), (326, 112), (372, 112), (366, 256)],
        [(374, 256), (432, 134), (474, 156), (416, 286)],
    ]
    for c in crystals:
        s.append(poly(c, fill="white", sw=3.6))
        mx1, my1 = (c[0][0] + c[3][0]) * 0.5, (c[0][1] + c[3][1]) * 0.5
        mx2, my2 = (c[1][0] + c[2][0]) * 0.5, (c[1][1] + c[2][1]) * 0.5
        s.append(line(mx1, my1, mx2, my2, sw=2.2))

    # Hulking Seated Cave Troll Body & Heavy Crossed Legs
    s.append(smooth_poly([
        (144, 304), (224, 248), (376, 248), (456, 304),
        (484, 514), (414, 650), (186, 650), (116, 514)
    ], fill="white", sw=4.2))
    # Stone-textured belly & leather belt
    s.append(oval(300, 488, 112, 104, fill="white", sw=3.0))
    s.append(rrect(176, 566, 248, 34, 8, fill="white", sw=3.4))
    faceted_gem(s, 300, 583, 18, 22, sw=2.6)

    # Massive Planted Stone Feet at bottom
    s.append(oval(184, 678, 66, 38, fill="white", sw=3.8))
    s.append(oval(416, 678, 66, 38, fill="white", sw=3.8))
    for tx in (144, 174, 204, 396, 426, 456):
        s.append(oval(tx, 698, 12, 10, fill="white", sw=2.4))

    # Huge Muscular Arms — right arm gripping a giant Faceted Crystal Battle-Club!
    s.append(ribbon([(166, 344), (98, 434), (114, 558)], [34, 30, 26], fill="white", sw=3.8))
    s.append(ribbon([(434, 344), (502, 434), (486, 548)], [34, 30, 26], fill="white", sw=3.8))
    # Giant crystal club angled across right side
    s.append(poly([(486, 548), (454, 412), (518, 246), (552, 268), (528, 434), (512, 556)], fill="white", sw=3.6))
    s.append(line(518, 246, 496, 466, sw=2.2))

    # Fierce Horned & Tusked Cave Troll Head
    s.append(smooth_poly([
        (224, 304), (256, 256), (344, 256), (376, 304), (364, 396), (300, 424), (236, 396)
    ], fill="white", sw=4.0))
    # Pointed wide goblin-troll ears
    s.append(poly([(226, 326), (176, 314), (222, 360)], fill="white", sw=3.2))
    s.append(poly([(374, 326), (424, 314), (378, 360)], fill="white", sw=3.2))
    # Fierce eyes, broad bulbous nose & twin upturned lower tusks
    mythic_eye(s, 268, 326, 16, 9, dir_x=1, sw=2.8)
    mythic_eye(s, 332, 326, 16, 9, dir_x=-1, sw=2.8)
    s.append(oval(300, 356, 20, 14, fill="white", sw=2.8))
    s.append(arc(300, 386, 42, 16, 190, 160, sw=3.0))
    s.append(poly([(256, 394), (246, 354), (274, 388)], fill="white", sw=2.8))
    s.append(poly([(344, 394), (354, 354), (326, 388)], fill="white", sw=2.8))

    # Ground crystal clusters flanking feet
    s.append(poly([(62, 720), (84, 624), (114, 720)], fill="white", sw=3.0))
    s.append(poly([(538, 720), (516, 624), (486, 720)], fill="white", sw=3.0))
    return s


def draw_66_horned_pan_satyr():
    """66. Horned Pan Satyr — leaping classical forest satyr playing a 7-pipe pan flute."""
    s = []
    page_frame(s, "clean")

    # Broken Classical Fluted Marble Column on left background
    s.append(rrect(68, 434, 96, 276, 6, fill="white", sw=3.6))
    s.append(rrect(56, 694, 120, 28, 6, fill="white", sw=3.4))
    s.append(poly([(68, 434), (96, 404), (126, 424), (164, 396), (164, 434)], fill="white", sw=3.2))
    for cx in (92, 116, 140):
        s.append(line(cx, 444, cx, 692, sw=2.2))

    # Swinging Musical Wind Ribbons & Grapevine Clusters in upper-right sky
    s.extend(open_curve([(384, 246), (452, 196), (528, 224), (496, 276)], sw=2.8))
    s.extend(open_curve([(404, 192), (464, 134), (534, 148)], sw=2.4))
    for gx, gy in ((464, 134), (484, 146), (474, 164), (496, 162)):
        s.append(oval(gx, gy, 10, 10, fill="white", sw=2.2))

    # Dynamic Leaping Goat Legs & Cloven Hooves
    s.append(ribbon([(274, 456), (224, 540), (266, 616), (226, 696)], [28, 22, 16, 13], fill="white", sw=3.8))
    s.append(ribbon([(336, 456), (404, 526), (384, 616), (446, 678)], [28, 22, 16, 13], fill="white", sw=3.8))
    # Cloven hooves
    s.append(poly([(204, 686), (244, 686), (252, 720), (200, 720)], fill="white", sw=3.2))
    s.append(poly([(428, 668), (468, 660), (482, 696), (434, 704)], fill="white", sw=3.2))
    # Shaggy tufted goat-fur trousers at upper thighs
    s.append(smooth_poly([(236, 424), (376, 424), (394, 514), (336, 496), (306, 526), (274, 496), (220, 514)], fill="white", sw=3.6))

    # Agile Torso with grape-leaf shoulder sash
    s.append(smooth_poly([(254, 294), (358, 294), (366, 434), (246, 434)], fill="white", sw=3.8))
    s.append(ribbon([(264, 300), (312, 366), (356, 424)], [12, 12, 12], fill="white", sw=2.6))

    # Joyful Satyr Head with Sweeping Curved Ram Horns & Goatee
    s.append(oval(304, 232, 42, 46, fill="white", sw=3.8))
    # Pointed satyr ears
    s.append(poly([(264, 226), (232, 206), (262, 248)], fill="white", sw=2.8))
    s.append(poly([(344, 226), (376, 206), (346, 248)], fill="white", sw=2.8))
    # Grand Spiraling Ribbed Ram Horns
    s.append(ribbon([(276, 194), (214, 146), (174, 192), (204, 246)], [16, 13, 9, 5], fill="white", sw=3.4))
    s.append(ribbon([(332, 194), (394, 146), (434, 192), (404, 246)], [16, 13, 9, 5], fill="white", sw=3.4))
    # Curly wreath & cheerful eyes
    mythic_eye(s, 290, 226, 9, 6, dir_x=1, sw=2.5)
    mythic_eye(s, 320, 226, 9, 6, dir_x=-1, sw=2.5)
    s.append(poly([(292, 274), (304, 306), (316, 274)], fill="white", sw=2.6))

    # 7-Pipe Wooden Pan Flute held up to his lips!
    fx, fy = 342, 266
    for k in range(7):
        pipe_h = 68 - k * 6.5
        s.append(rrect(fx + k * 11, fy, 10, pipe_h, 3, fill="white", sw=2.4))
    s.append(rrect(fx - 4, fy + 16, 84, 11, 4, fill="white", sw=2.6))

    # Both arms raised holding the Pan Flute
    s.append(ribbon([(256, 316), (274, 344), (344, 300)], [13, 11, 9], fill="white", sw=3.0))
    s.append(ribbon([(354, 316), (414, 336), (414, 294)], [13, 11, 9], fill="white", sw=3.0))

    # Woodland meadow ferns at bottom
    _leaf_cluster(s, 326, 720, 1.15, sw=2.8)
    return s


def draw_67_mushroom_cap_gnome():
    """67. Mushroom Cap Gnome — elder woodland gnome perched atop a giant toadstool cottage."""
    s = []
    page_frame(s, "scroll")

    # Giant Storybook Toadstool Cottage filling lower half of page
    # Curved Mushroom Stem Cottage Wall
    s.append(smooth_poly([
        (184, 496), (416, 496), (446, 718), (154, 718)
    ], fill="white", sw=4.0))
    # Arched Hobbit-style wooden cottage door & round window
    s.append(smooth_poly([(252, 718), (252, 594), (300, 566), (348, 594), (348, 718)], fill="white", sw=3.4))
    s.append(line(300, 566, 300, 718, sw=2.4))
    s.append(oval(322, 654, 7, 7, fill="white", sw=2.2))
    s.append(oval(206, 616, 22, 22, fill="white", sw=2.8))
    s.append(line(184, 616, 228, 616, sw=2.0))
    s.append(line(206, 594, 206, 638, sw=2.0))
    s.append(oval(394, 616, 22, 22, fill="white", sw=2.8))
    s.append(line(372, 616, 416, 616, sw=2.0))
    s.append(line(394, 594, 394, 638, sw=2.0))

    # Giant Spotted Toadstool Canopy Roof with pleated gills underneath
    s.append(smooth_poly([
        (68, 496), (96, 376), (206, 314), (394, 314), (504, 376), (532, 496), (300, 524)
    ], fill="white", sw=4.2))
    # Big toadstool spots on roof
    for sx, sy, rx, ry in ((144, 434, 28, 22), (224, 378, 24, 18), (376, 378, 24, 18), (456, 434, 28, 22), (300, 456, 32, 20)):
        s.append(oval(sx, sy, rx, ry, fill="white", sw=2.8))
    # Cute crooked stone chimney puffing smoke on right slope
    s.append(poly([(434, 356), (444, 294), (484, 294), (492, 366)], fill="white", sw=3.2))
    for cx, cy, r in ((472, 260, 14), (496, 226, 18), (476, 186, 22)):
        s.append(oval(cx, cy, r, r * 0.85, fill="white", sw=2.4))

    # Elder Forest Gnome seated proudly atop the mushroom roof crest!
    # Gnome tunic & buckled belt
    s.append(smooth_poly([(242, 246), (358, 246), (378, 344), (222, 344)], fill="white", sw=3.6))
    s.append(rrect(236, 306, 128, 22, 5, fill="white", sw=2.8))
    s.append(rrect(286, 302, 28, 30, 4, fill="white", sw=2.8))
    # Stubby boots hanging over the mushroom cap
    s.append(rot_oval(252, 354, 26, 16, 16, fill="white", sw=3.2))
    s.append(rot_oval(348, 354, 26, 16, -16, fill="white", sw=3.2))

    # Long Braided Spiral Beard & Round Rosy Nose
    s.append(smooth_poly([
        (246, 226), (354, 226), (366, 294), (300, 348), (234, 294)
    ], fill="white", sw=3.6))
    s.extend(open_curve([(272, 248), (266, 294), (284, 328)], sw=2.2))
    s.extend(open_curve([(328, 248), (334, 294), (316, 328)], sw=2.2))
    # Big round gnome nose & twinkling eyes peeking under cap
    s.append(oval(300, 226, 20, 15, fill="white", sw=3.2))
    s.append(oval(276, 214, 6, 6, fill="#111111", sw=0))
    s.append(oval(324, 214, 6, 6, fill="#111111", sw=0))

    # Tall Curled Pointed Woodland Gnome Hat
    s.append(smooth_poly([
        (216, 206), (254, 114), (324, 68), (378, 108), (336, 134), (384, 206), (300, 196)
    ], fill="white", sw=3.8))
    s.append(oval(376, 112, 12, 12, fill="white", sw=2.6))

    # Gnome right hand holding a glowing Acorn Lantern on a twig
    s.append(ribbon([(244, 266), (176, 256), (144, 226)], [14, 12, 10], fill="white", sw=3.0))
    s.append(line(144, 226, 116, 274, sw=2.6))
    s.append(oval(116, 304, 20, 24, fill="white", sw=3.0))
    s.append(arc(116, 286, 22, 12, 180, 180, sw=3.0))
    return s


def draw_68_bramble_dire_wolf():
    """68. Bramble Dire Wolf — armored woodland dire wolf howling on a cliff wrapped in rose vines."""
    s = []
    page_frame(s, "double")

    # Giant Full Moon behind howling wolf head
    s.append(oval(224, 186, 104, 104, fill="white", sw=3.4))
    s.append(oval(224, 186, 86, 86, fill="none", sw=1.8))

    # Jagged Rocky Forest Cliff Crag rising diagonally across bottom
    s.append(poly([
        (46, 742), (46, 616), (156, 548), (344, 526), (484, 586), (554, 668), (554, 742)
    ], fill="white", sw=4.0))
    s.append(line(156, 548, 196, 728, sw=2.6))
    s.append(line(344, 526, 326, 728, sw=2.6))

    # Bushy Sweeping Wolf Tail rising on right
    s.append(ribbon([(444, 444), (514, 424), (542, 336), (496, 276)], [22, 32, 26, 10], fill="white", sw=3.8))

    # Powerful Standing Dire Wolf Legs planted on cliff ridge
    s.append(ribbon([(224, 434), (206, 514), (194, 566)], [22, 17, 14], fill="white", sw=3.6))
    s.append(ribbon([(274, 444), (266, 516), (254, 560)], [22, 17, 14], fill="white", sw=3.6))
    s.append(ribbon([(388, 434), (414, 516), (394, 578)], [24, 18, 14], fill="white", sw=3.6))
    s.append(ribbon([(436, 444), (464, 524), (450, 584)], [24, 18, 14], fill="white", sw=3.6))

    # Muscular Dire Wolf Body & Layered Shaggy Shoulder Ruff
    s.append(smooth_poly([
        (184, 344), (284, 326), (446, 366), (476, 444), (414, 496), (224, 488), (174, 424)
    ], fill="white", sw=4.2))
    # Jagged shoulder mane fur locks
    s.append(poly([
        (178, 314), (264, 304), (316, 348), (284, 386), (314, 424),
        (256, 444), (224, 474), (174, 434), (154, 376)
    ], fill="white", sw=3.6))

    # Upward Howling Wolf Head & Snout lifted toward the full moon!
    s.append(smooth_poly([
        (166, 336), (176, 246), (224, 184), (268, 152), (288, 174),
        (254, 214), (286, 224), (264, 294), (236, 344)
    ], fill="white", sw=4.0))
    # Swept pointed wolf ears
    s.append(poly([(184, 256), (138, 198), (206, 224)], fill="white", sw=3.4))
    s.append(poly([(174, 286), (124, 244), (194, 256)], fill="white", sw=3.2))
    # Closed serene howling eye & fangs
    s.append(arc(224, 224, 16, 8, 200, 140, sw=3.0))
    s.append(poly([(256, 178), (264, 194), (272, 176)], fill="white", sw=2.0))

    # Woven Thorny Briar Rose Vines curling across the wolf's back & blooming roses!
    s.append(ribbon([(206, 386), (294, 366), (376, 424), (456, 396)], [8, 9, 8, 6], fill="white", sw=2.8))
    # Three ornate Spiral Briar Roses along the vine
    for rx, ry, rr in ((236, 384, 22), (336, 398, 26), (424, 412, 20)):
        s.append(oval(rx, ry, rr, rr, fill="white", sw=3.0))
        s.append(oval(rx, ry, rr * 0.62, rr * 0.62, fill="white", sw=2.4))
        s.append(oval(rx, ry, rr * 0.28, rr * 0.28, fill="white", sw=2.0))
    return s


def draw_69_golden_fleece_ram():
    """69. Golden Fleece Ram — winged mythic ram leaping over a Grecian olive-wreath altar."""
    s = []
    page_frame(s, "arch")

    # Carved Classical Grecian Stone Altar at bottom
    s.append(rrect(112, 624, 376, 32, 4, fill="white", sw=3.6))
    s.append(rrect(134, 656, 332, 74, 4, fill="white", sw=3.6))
    # Garland swags draped across altar front
    s.append(arc(224, 672, 74, 34, 10, 160, sw=2.8))
    s.append(arc(376, 672, 74, 34, 10, 160, sw=2.8))
    s.append(oval(300, 692, 18, 18, fill="white", sw=2.6))

    # Sweeping Winged Golden Ram Wings fanned behind shoulders
    feathered_wing_fan(s, 274, 344, side=-1, span=194, lift=-112, primary=7, secondary=4, sw=3.0)
    feathered_wing_fan(s, 336, 344, side=1, span=194, lift=-112, primary=7, secondary=4, sw=3.0)

    # Leaping Powerful Ram Legs & Hooves clearing the altar
    s.append(ribbon([(244, 444), (176, 516), (138, 578)], [22, 16, 12], fill="white", sw=3.6))
    s.append(ribbon([(284, 456), (236, 536), (218, 598)], [22, 16, 12], fill="white", sw=3.6))
    s.append(ribbon([(388, 444), (446, 514), (478, 586)], [24, 18, 12], fill="white", sw=3.6))
    s.append(ribbon([(416, 456), (484, 504), (522, 558)], [22, 16, 12], fill="white", sw=3.6))

    # Sculpted Fluffy Golden Fleece Torso covered in intricate Spiral Wool Curls!
    s.append(smooth_poly([
        (194, 356), (284, 324), (414, 344), (464, 424), (424, 488), (264, 496), (186, 434)
    ], fill="white", sw=4.2))
    # Fluffy wool curl medallions covering the Golden Fleece
    for wx, wy in (
        (244, 376), (296, 366), (348, 376), (402, 392),
        (234, 428), (288, 424), (342, 428), (396, 438),
        (274, 468), (336, 468),
    ):
        s.append(oval(wx, wy, 24, 22, fill="white", sw=2.6))
        s.append(arc(wx, wy, 12, 12, 20, 240, sw=2.0))

    # Proud Ram Neck & Noble Head facing left
    s.append(ribbon([(236, 386), (194, 314), (174, 266)], [34, 26, 20], fill="white", sw=3.8))
    s.append(smooth_poly([
        (114, 276), (144, 232), (206, 226), (224, 276), (184, 318), (126, 314)
    ], fill="white", sw=3.8))
    mythic_eye(s, 174, 264, 12, 7, dir_x=-1, sw=2.6)

    # Grand Doubly-Spiraled Ribbed Golden Ram Horn curling dramatically around ear
    horn_pts = []
    horn_w = []
    for k in range(14):
        t = k / 13.0
        ang = math.radians(-110 + t * 330)
        rad = 56 - t * 24
        horn_pts.append((208 + math.cos(ang) * rad, 244 + math.sin(ang) * rad))
        horn_w.append(18 - t * 13)
    s.append(ribbon(horn_pts, horn_w, fill="white", sw=3.6))
    for k in range(1, 11, 2):
        hx, hy = horn_pts[k]
        s.append(oval(hx, hy, 7, 7, fill="white", sw=2.0))

    # Radiating solar halo rays behind ram
    for ang_deg in range(-150, -25, 25):
        rad = math.radians(ang_deg)
        s.append(line(300 + math.cos(rad) * 124, 294 + math.sin(rad) * 124, 300 + math.cos(rad) * 184, 294 + math.sin(rad) * 184, sw=2.2))
    return s


def draw_70_labyrinth_minotaur():
    """70. Labyrinth Minotaur — bronze-armored Cretan bull warrior with double-bladed Labrys axe."""
    s = []
    page_frame(s, "corners")

    # Geometric Greek Key / Labyrinth Maze Stone Archway framing background
    s.append(rrect(68, 76, 464, 646, 6, fill="none", sw=3.0))
    s.append(rrect(108, 116, 384, 566, 6, fill="none", sw=2.4))
    # Greek maze brick lines along left & right stone walls
    for my in (186, 286, 386, 486, 586):
        s.append(line(68, my, 108, my, sw=2.4))
        s.append(line(492, my, 532, my, sw=2.4))

    # Monumental Double-Bladed Cretan Labrys Battle-Axe held diagonally across body
    s.append(ribbon([(134, 650), (434, 214)], [9, 9], fill="white", sw=3.4))
    # Twin crescent battle-axe blades at upper-right
    ax, ay = 408, 252
    s.append(smooth_poly([
        (ax - 12, ay - 24), (ax - 76, ay - 96), (ax - 96, ay - 16), (ax - 44, ay + 24), (ax - 6, ay + 12)
    ], fill="white", sw=3.6))
    s.append(smooth_poly([
        (ax + 12, ay - 12), (ax + 86, ay - 26), (ax + 98, ay + 54), (ax + 24, ay + 66), (ax - 4, ay + 24)
    ], fill="white", sw=3.6))
    s.append(oval(ax, ay + 6, 18, 18, fill="white", sw=3.0))

    # Powerful Armored Legs & Hooved Greaves striding forward
    s.append(ribbon([(256, 504), (218, 616), (206, 704)], [30, 24, 18], fill="white", sw=3.8))
    s.append(ribbon([(344, 504), (382, 616), (394, 704)], [30, 24, 18], fill="white", sw=3.8))
    s.append(poly([(176, 694), (234, 694), (242, 728), (170, 728)], fill="white", sw=3.4))
    s.append(poly([(366, 694), (424, 694), (430, 728), (358, 728)], fill="white", sw=3.4))

    # Pleated Bronze Gladiator Kilt (Pteruges)
    s.append(smooth_poly([(218, 474), (382, 474), (408, 566), (192, 566)], fill="white", sw=3.8))
    for kx in (236, 268, 300, 332, 364):
        s.append(line(kx, 478, kx, 562, sw=2.4))
    s.append(rrect(212, 452, 176, 28, 6, fill="white", sw=3.4))

    # Broad Muscular Minotaur Chest & Bronze Pauldron Armor
    s.append(smooth_poly([
        (178, 304), (422, 304), (386, 456), (214, 456)
    ], fill="white", sw=4.2))
    # Crossed leather armor straps & central bull medallion
    s.append(ribbon([(204, 314), (300, 386), (396, 314)], [14, 14, 14], fill="white", sw=2.8))
    s.append(oval(300, 386, 28, 28, fill="white", sw=3.0))
    # Sculpted shoulder pauldrons & muscular arms
    s.append(oval(176, 326, 46, 36, fill="white", sw=3.8))
    s.append(oval(424, 326, 46, 36, fill="white", sw=3.8))
    s.append(ribbon([(166, 356), (154, 444), (218, 496)], [26, 22, 18], fill="white", sw=3.6))
    s.append(ribbon([(434, 356), (436, 434), (366, 412)], [26, 22, 18], fill="white", sw=3.6))

    # Fierce Snorting Bull Head with Sweeping Curved Horns & Bronze Nose-Ring!
    s.append(smooth_poly([
        (234, 214), (366, 214), (376, 286), (344, 344), (256, 344), (224, 286)
    ], fill="white", sw=4.2))
    # Sweeping massive upward bull horns
    s.append(ribbon([(246, 224), (166, 198), (138, 126)], [18, 14, 5], fill="white", sw=3.8))
    s.append(ribbon([(354, 224), (434, 198), (462, 126)], [18, 14, 5], fill="white", sw=3.8))
    # Wide bull ears
    s.append(rot_oval(214, 246, 24, 12, -20, fill="white", sw=3.0))
    s.append(rot_oval(386, 246, 24, 12, 20, fill="white", sw=3.0))
    # Fierce eyes, flared snout & heavy bronze nose-ring
    mythic_eye(s, 272, 260, 15, 9, dir_x=1, sw=2.8)
    mythic_eye(s, 328, 260, 15, 9, dir_x=-1, sw=2.8)
    s.append(oval(300, 314, 38, 24, fill="white", sw=3.4))
    s.append(oval(284, 312, 7, 5, fill="#111111", sw=0))
    s.append(oval(316, 312, 7, 5, fill="#111111", sw=0))
    s.append(oval(300, 342, 18, 18, fill="none", sw=4.2))
    return s


# =============================================================================
# 71–80: CELESTIAL & COSMIC BEASTS
# =============================================================================

def draw_71_zodiac_star_lion():
    """71. Zodiac Star Lion — radiant Leo constellation lion bounding through an astrolabe ring."""
    s = []
    page_frame(s, "medallion")

    # Grand Zodiac Astrolabe Compass Ring behind the bounding lion
    s.append(oval(300, 396, 224, 224, fill="none", sw=3.8))
    s.append(oval(300, 396, 194, 194, fill="none", sw=2.4))
    for k in range(12):
        ang = math.radians(k * 30)
        s.append(line(
            300 + math.cos(ang) * 194, 396 + math.sin(ang) * 194,
            300 + math.cos(ang) * 224, 396 + math.sin(ang) * 224,
            sw=2.4,
        ))

    # Sweeping tufted Star-Lion Tail arcing high at right
    s.append(ribbon([(444, 434), (506, 386), (524, 294)], [14, 11, 8], fill="white", sw=3.2))
    s.append(poly(star_pts(524, 274, 32, 14, 6, 0), fill="white", sw=2.8))

    # Dynamic Bounding Lion Legs leaping up-left across the zodiac ring
    s.append(ribbon([(226, 444), (156, 488), (104, 528)], [24, 18, 14], fill="white", sw=3.6))
    s.append(ribbon([(256, 466), (218, 556), (176, 608)], [24, 18, 14], fill="white", sw=3.6))
    s.append(ribbon([(396, 466), (434, 558), (476, 616)], [26, 20, 14], fill="white", sw=3.6))
    s.append(ribbon([(426, 456), (496, 514), (534, 556)], [24, 18, 14], fill="white", sw=3.6))

    # Sleek Celestial Lion Torso with Constellation Star Map etched on flank
    s.append(smooth_poly([
        (196, 366), (314, 344), (446, 376), (464, 456), (396, 502), (244, 496), (186, 434)
    ], fill="white", sw=4.2))
    # Leo Constellation Star-Line Diagram inside lion torso
    leo_stars = [(296, 396), (336, 412), (376, 398), (414, 424), (364, 456), (316, 452)]
    for i in range(len(leo_stars) - 1):
        s.append(line(leo_stars[i][0], leo_stars[i][1], leo_stars[i + 1][0], leo_stars[i + 1][1], sw=2.0))
    for sx, sy in leo_stars:
        s.append(poly(star_pts(sx, sy, 12, 5, 4, 0), fill="white", sw=2.0))

    # Radiant Solar Sunburst Mane radiating 16 golden spikes around Lion Head!
    hx, hy = 216, 314
    s.append(poly(star_pts(hx, hy, 124, 72, 16, 11), fill="white", sw=3.6))
    s.append(oval(hx, hy, 70, 68, fill="white", sw=3.6))
    # Regal Lion Face facing slightly left
    s.append(oval(hx - 14, hy - 54, 18, 18, fill="white", sw=3.0))
    s.append(oval(hx + 34, hy - 54, 18, 18, fill="white", sw=3.0))
    mythic_eye(s, hx - 20, hy - 8, 14, 8, dir_x=-1, sw=2.8)
    mythic_eye(s, hx + 22, hy - 8, 14, 8, dir_x=1, sw=2.8)
    s.append(poly([(hx - 12, hy + 14), (hx + 12, hy + 14), (hx, hy + 28)], fill="white", sw=2.6))
    s.append(arc(hx - 12, hy + 34, 12, 8, 10, 160, sw=2.4))
    s.append(arc(hx + 12, hy + 34, 12, 8, 10, 160, sw=2.4))

    # Hanging cosmic stars around top & bottom corners
    for sx, sy, sr in ((108, 134, 20), (492, 134, 20), (116, 688, 18), (484, 688, 18)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.4, 5, -18), fill="white", sw=2.6))
    return s


def draw_72_nebula_cosmic_whale():
    """72. Nebula Cosmic Whale — serene astral humpback whale gliding through ringed planets."""
    s = []
    page_frame(s, "double")

    # Ringed Saturn-like Planets & Crescent Moon floating in deep space
    # Upper-right ringed planet
    px, py = 466, 168
    s.append(oval(px, py, 44, 44, fill="white", sw=3.2))
    s.append(rot_oval(px, py, 82, 20, -22, fill="none", sw=3.2))
    # Lower-left ringed planet
    px2, py2 = 134, 646
    s.append(oval(px2, py2, 34, 34, fill="white", sw=3.0))
    s.append(rot_oval(px2, py2, 64, 16, 18, fill="none", sw=2.8))
    # Crescent moon top-left
    s.append(crescent_moon_poly(126, 152, 46, sw=3.2))

    # Sweeping Starlight Nebula Stream arcing diagonally across the sky
    s.append(ribbon([(56, 266), (206, 214), (384, 286), (544, 246)], [16, 22, 18, 10], fill="white", sw=2.6))

    # Giant Serene Cosmic Humpback Whale gliding left-to-right on a gentle S-curve
    s.append(smooth_poly([
        (68, 412), (124, 326), (266, 304), (406, 366), (486, 466),
        (444, 514), (336, 496), (206, 516), (94, 488)
    ], fill="white", sw=4.2))
    # Graceful sweeping cosmic tail flukes at bottom-right
    s.append(smooth_poly([
        (466, 488), (546, 456), (542, 536), (496, 544), (534, 624), (454, 594), (434, 512)
    ], fill="white", sw=3.6))

    # Pleated astral whale belly lines & serene gentle eye
    s.extend(open_curve([(84, 456), (176, 482), (284, 474), (386, 468)], sw=2.4))
    s.extend(open_curve([(114, 478), (206, 498), (306, 488)], sw=2.2))
    mythic_eye(s, 146, 412, 14, 9, dir_x=-1, sw=2.8)

    # Ornate Star-Chart Compass & Constellation Map inlaid across the whale's sweeping back!
    s.append(oval(284, 396, 56, 56, fill="white", sw=3.0))
    s.append(poly(star_pts(284, 396, 46, 15, 8, 0), fill="white", sw=2.4))
    s.append(crescent_moon_poly(206, 376, 20, sw=2.4))
    for sx, sy in ((366, 404), (414, 434), (386, 464)):
        s.append(poly(star_pts(sx, sy, 14, 6, 4, 0), fill="white", sw=2.2))

    # Long Elegant Wing-like Pectoral Fin sweeping downward
    s.append(smooth_poly([
        (224, 474), (186, 578), (242, 650), (288, 594), (286, 484)
    ], fill="white", sw=3.8))
    s.append(line(248, 496, 238, 616, sw=2.2))

    # Floating cosmic stars & stardust bubbles
    for sx, sy, sr in ((266, 134, 18), (356, 186, 14), (366, 668, 22), (476, 686, 15), (96, 566, 14)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 5, -18), fill="white", sw=2.4))
    return s


def draw_73_eclipse_shadow_panther():
    """73. Eclipse Shadow Panther — sleek nocturnal panther framed by a solar eclipse corona."""
    s = []
    page_frame(s, "clean")

    # Dramatic Solar Eclipse Corona Halo behind the panther's upper shoulders
    ex, ey = 300, 246
    s.append(poly(star_pts(ex, ey, 186, 134, 24, 0), fill="white", sw=3.0))
    s.append(oval(ex, ey, 128, 128, fill="white", sw=3.8))
    # Diamond-ring eclipse flare jewel at top-right rim
    s.append(poly(star_pts(ex + 92, ey - 86, 34, 11, 4, 0), fill="white", sw=2.8))

    # Diagonal Crescent Moonbeam Slope the panther prowls gracefully downward along
    s.append(ribbon([(56, 488), (256, 548), (456, 646), (544, 712)], [26, 22, 18, 14], fill="white", sw=3.6))

    # Long Sinuous Whip-like Panther Tail curling gracefully upward at right
    s.append(ribbon([(416, 444), (496, 434), (534, 356), (484, 304), (456, 336)], [14, 12, 10, 8, 5], fill="white", sw=3.4))

    # Sleek Prowling Panther Legs & Clawed Paws stepping down the moonbeam
    s.append(ribbon([(216, 424), (144, 474), (104, 514)], [22, 16, 14], fill="white", sw=3.6))
    s.append(ribbon([(264, 444), (242, 536), (222, 566)], [22, 16, 14], fill="white", sw=3.6))
    s.append(ribbon([(366, 466), (344, 558), (374, 608)], [24, 18, 14], fill="white", sw=3.6))
    s.append(ribbon([(414, 456), (446, 548), (476, 624)], [24, 18, 14], fill="white", sw=3.6))

    # Muscular Sleek Stalking Panther Body
    s.append(smooth_poly([
        (184, 344), (274, 336), (414, 396), (446, 466), (376, 504), (236, 466), (174, 412)
    ], fill="white", sw=4.2))
    # Crescent moon & star celestial markings etched along panther's coat
    s.append(crescent_moon_poly(316, 416, 24, sw=2.6))
    s.append(poly(star_pts(366, 444, 16, 7, 5, 0), fill="white", sw=2.2))
    s.append(poly(star_pts(266, 412, 14, 6, 5, 0), fill="white", sw=2.2))

    # Fierce Stalking Panther Head lowered forward toward bottom-left
    s.append(smooth_poly([
        (114, 366), (154, 314), (224, 316), (244, 376), (206, 424), (134, 416)
    ], fill="white", sw=4.0))
    # Swept feline ears
    s.append(poly([(164, 322), (176, 276), (204, 316)], fill="white", sw=3.2))
    s.append(poly([(196, 322), (224, 282), (232, 326)], fill="white", sw=3.2))
    # Glowing fierce slit eye, fangs & forehead crescent
    mythic_eye(s, 168, 362, 16, 9, dir_x=-1, sw=3.0)
    s.append(crescent_moon_poly(196, 344, 12, sw=2.2))
    s.append(poly([(124, 404), (130, 424), (140, 406)], fill="white", sw=2.2))

    # Night sky stars & clouds at bottom-left
    cloud_scroll(s, 146, 686, 1.15, sw=3.0)
    for sx, sy, sr in ((96, 134, 18), (504, 134, 18), (504, 526, 14)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 5, -18), fill="white", sw=2.4))
    return s


def draw_74_comet_star_fox():
    """74. Comet-Tail Star Fox — agile leaping celestial fox with blazing shooting-star tail."""
    s = []
    page_frame(s, "corners")

    # Sweeping Diagonal Comet-Ribbon Tail curving from bottom-left up to upper-right!
    s.append(ribbon([
        (336, 444), (394, 548), (336, 650), (196, 694), (86, 636)
    ], [24, 44, 38, 22, 8], fill="white", sw=3.8))
    # Secondary inner stardust streamer ribbons splitting from the comet tail
    s.append(ribbon([(376, 514), (484, 586), (528, 688)], [16, 12, 5], fill="white", sw=3.0))
    s.append(ribbon([(284, 624), (176, 586), (78, 536)], [14, 10, 4], fill="white", sw=2.8))
    # Trailing 5-pointed stars bursting inside the comet tail
    for sx, sy, sr in ((344, 586, 22), (244, 668, 20), (134, 646, 16), (464, 616, 18), (144, 558, 14)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 5, -18), fill="white", sw=2.4))

    # Agile Leaping Celestial Fox Body arcing upward diagonally from center to top-left
    s.append(smooth_poly([
        (214, 314), (316, 294), (396, 376), (366, 466), (274, 444), (206, 386)
    ], fill="white", sw=4.0))
    # Outstretched graceful leaping front & hind paws
    s.append(ribbon([(226, 356), (146, 366), (86, 344)], [16, 12, 9], fill="white", sw=3.4))
    s.append(ribbon([(246, 386), (176, 424), (118, 434)], [16, 12, 9], fill="white", sw=3.4))
    s.append(ribbon([(366, 412), (456, 424), (522, 466)], [18, 14, 10], fill="white", sw=3.4))
    s.append(ribbon([(344, 444), (414, 496), (464, 536)], [18, 14, 10], fill="white", sw=3.4))

    # Ornate Crescent Moon Collar around Fox Neck
    s.append(ribbon([(216, 324), (264, 376)], [12, 12], fill="white", sw=2.8))
    s.append(crescent_moon_poly(234, 374, 18, sw=2.4))

    # Expressive Sleek Fox Head with Tall Pointed Ears leaping toward upper-left
    s.append(smooth_poly([
        (114, 246), (176, 212), (254, 224), (268, 286), (218, 324), (154, 296)
    ], fill="white", sw=3.8))
    # Huge pointed star-fox ears
    s.append(poly([(196, 222), (218, 114), (252, 220)], fill="white", sw=3.6))
    s.append(poly([(206, 214), (222, 146), (242, 214)], fill="white", sw=2.2))
    s.append(poly([(236, 232), (296, 144), (274, 256)], fill="white", sw=3.6))
    s.append(poly([(246, 228), (284, 172), (268, 244)], fill="white", sw=2.2))
    # Bright almond fox eye & dark nose tip
    mythic_eye(s, 186, 256, 14, 8, dir_x=-1, sw=2.8)
    s.append(oval(118, 252, 8, 6, fill="#111111", sw=0))

    # Giant Shining North Star & Celestial Rings in upper-right corner
    s.append(oval(446, 186, 66, 66, fill="none", sw=2.6))
    s.append(poly(star_pts(446, 186, 56, 18, 8, 0), fill="white", sw=3.0))
    return s


def draw_75_clockwork_brass_owl():
    """75. Clockwork Brass Owl — mechanical steampunk celestial owl on a crescent pendulum."""
    s = []
    page_frame(s, "double")

    # Giant Interlocking Mechanical Wings fanned symmetrically wide!
    for side in (-1, 1):
        # Mechanical shoulder gear joint
        gx = 300 + side * 86
        gy = 336
        s.append(poly(_gear_poly(gx, gy, 34, 26, 8), fill="white", sw=2.8))
        # Articulated riveted brass wing blades (6 layered feathers)
        for k in range(6):
            ang_deg = -44 + k * 21
            if side < 0:
                ang_deg = 180 - ang_deg
            rad = math.radians(ang_deg)
            length = 204 - k * 14
            fx = gx + math.cos(rad) * (length * 0.56)
            fy = gy + math.sin(rad) * (length * 0.56)
            s.append(rot_oval(fx, fy, length * 0.48, 16, ang_deg, fill="white", sw=3.0))
            s.append(line(gx + math.cos(rad) * 28, gy + math.sin(rad) * 28, gx + math.cos(rad) * (length * 0.92), gy + math.sin(rad) * (length * 0.92), sw=2.0))

    # Symmetrical U-shaped Crescent Moon Perch & Brass Pendulum below mechanical talons
    s.append(smooth_poly([
        (174, 536), (224, 594), (300, 614), (376, 594), (426, 536),
        (398, 616), (300, 654), (202, 616)
    ], fill="white", sw=3.8))
    s.append(line(300, 654, 300, 712, sw=3.6))
    s.append(oval(300, 718, 24, 24, fill="white", sw=3.4))
    s.append(oval(300, 718, 10, 10, fill="white", sw=2.2))

    # Armored Clockwork Owl Torso with exposed interlocking Brass Gears in chest!
    s.append(oval(300, 412, 92, 124, fill="white", sw=4.2))
    s.append(oval(300, 416, 70, 96, fill="white", sw=3.0))
    # 3 Interlocking Clockwork Cogwheels inside chest window
    s.append(poly(_gear_poly(282, 386, 36, 27, 10, 0), fill="white", sw=2.6))
    s.append(oval(282, 386, 12, 12, fill="white", sw=2.2))
    s.append(poly(_gear_poly(328, 428, 30, 22, 8, 22), fill="white", sw=2.6))
    s.append(oval(328, 428, 10, 10, fill="white", sw=2.2))
    s.append(poly(_gear_poly(284, 466, 24, 17, 8, 10), fill="white", sw=2.4))
    s.append(oval(284, 466, 8, 8, fill="white", sw=2.0))

    # Articulated Brass Talons gripping the crescent perch
    for tx in (264, 336):
        s.append(rrect(tx - 10, 514, 20, 36, 4, fill="white", sw=3.0))
        for dx in (-14, 0, 14):
            s.append(poly([(tx + dx - 5, 548), (tx + dx + 5, 548), (tx + dx, 574)], fill="white", sw=2.4))

    # Sculpted Mechanical Owl Head with Horned Ear-Tufts & Telescopic Lens Eyes!
    s.append(oval(300, 246, 78, 66, fill="white", sw=4.2))
    # Horned riveted ear-tufts
    s.append(poly([(236, 206), (196, 144), (274, 192)], fill="white", sw=3.4))
    s.append(poly([(364, 206), (404, 144), (326, 192)], fill="white", sw=3.4))
    # Giant Concentric Telescopic Brass Goggle Eyes
    for ex in (264, 336):
        s.append(oval(ex, 246, 32, 32, fill="white", sw=3.4))
        s.append(oval(ex, 246, 21, 21, fill="white", sw=2.6))
        s.append(oval(ex, 246, 10, 10, fill="#111111", sw=0))
        s.append(oval(ex - 5, 241, 4, 4, fill="white", sw=0))
    # Sharp brass diamond beak
    s.append(poly([(286, 266), (314, 266), (300, 304)], fill="white", sw=3.2))
    # Clockwork halo crown gear behind owl head
    s.append(poly(_gear_poly(300, 152, 34, 25, 10, 15), fill="white", sw=2.6))
    s.append(oval(300, 152, 12, 12, fill="white", sw=2.2))
    return s


def draw_76_aurora_polar_bear():
    """76. Aurora Polar Bear — spirit bear standing on a faceted iceberg under Northern Lights."""
    s = []
    page_frame(s, "arch")

    # Sweeping Northern Lights (Aurora Borealis) Ribbon Curtains waving across upper sky
    s.append(ribbon([(56, 186), (168, 124), (296, 174), (424, 114), (544, 166)], [24, 32, 26, 32, 22], fill="white", sw=2.8))
    for ax in range(86, 526, 34):
        s.append(line(ax, 118 + (ax % 3) * 14, ax, 216 + (ax % 4) * 10, sw=1.8))
    # Arctic Star Compass floating at top center
    s.append(poly(star_pts(300, 112, 34, 12, 8, 0), fill="white", sw=2.8))

    # Floating Faceted Geometric Iceberg Pedestal rising from arctic waves
    s.append(poly([
        (74, 650), (144, 578), (300, 566), (456, 578), (526, 650),
        (466, 734), (300, 742), (134, 734)
    ], fill="white", sw=4.0))
    s.append(line(144, 578, 224, 728, sw=2.4))
    s.append(line(300, 566, 300, 738, sw=2.4))
    s.append(line(456, 578, 376, 728, sw=2.4))

    # Majestic Spirit Polar Bear striding powerfully in three-quarter profile across iceberg!
    # Four sturdy thick fur legs & giant snow paws
    s.append(ribbon([(186, 466), (166, 558), (154, 616)], [34, 28, 24], fill="white", sw=3.8))
    s.append(ribbon([(256, 474), (264, 566), (274, 624)], [32, 26, 24], fill="white", sw=3.8))
    s.append(ribbon([(366, 474), (356, 566), (344, 616)], [34, 28, 24], fill="white", sw=3.8))
    s.append(ribbon([(434, 466), (456, 558), (466, 616)], [34, 28, 24], fill="white", sw=3.8))
    for px in (150, 274, 344, 466):
        s.append(oval(px, 624, 28, 14, fill="white", sw=3.2))

    # Broad Muscular Polar Bear Body & Fluffy Tail
    s.append(oval(476, 424, 22, 20, fill="white", sw=3.2))
    s.append(smooth_poly([
        (134, 366), (218, 294), (376, 304), (476, 376), (464, 496), (316, 514), (166, 488)
    ], fill="white", sw=4.4))

    # Swirling Aurora Spirit Armor & Snowflake Crest etched across bear's flank & shoulder!
    s.append(ribbon([(186, 376), (284, 344), (394, 396), (454, 376)], [14, 16, 14, 10], fill="white", sw=2.6))
    # Geometric 6-point Snowflake Spirit Medallion on shoulder
    fx, fy = 264, 412
    s.append(oval(fx, fy, 42, 42, fill="white", sw=2.8))
    for k in range(6):
        ang = math.radians(k * 60)
        s.append(line(fx, fy, fx + math.cos(ang) * 34, fy + math.sin(ang) * 34, sw=2.4))

    # Noble Polar Bear Head & Muzzle facing left
    s.append(smooth_poly([
        (68, 366), (112, 314), (186, 304), (214, 356), (178, 414), (96, 408)
    ], fill="white", sw=4.0))
    # Rounded bear ears
    s.append(oval(156, 304, 18, 18, fill="white", sw=3.2))
    s.append(oval(196, 312, 18, 18, fill="white", sw=3.2))
    mythic_eye(s, 138, 348, 12, 7, dir_x=-1, sw=2.8)
    s.append(oval(78, 376, 13, 10, fill="#111111", sw=0))
    s.append(arc(96, 396, 16, 8, 15, 145, sw=2.4))

    # Arctic ice floes & stars
    for sx, sy, sr in ((96, 246, 16), (504, 246, 16)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 4, 0), fill="white", sw=2.4))
    return s


def draw_77_solar_scarab_guardian():
    """77. Solar Scarab Guardian — regal symmetrical Egyptian winged scarab holding a sun disk."""
    s = []
    page_frame(s, "double")

    # Grand Radiant Egyptian Sun Disk crowned between the scarab's forelegs at top center
    sx, sy = 300, 178
    s.append(poly(star_pts(sx, sy, 104, 72, 16, 0), fill="white", sw=2.8))
    s.append(oval(sx, sy, 68, 68, fill="white", sw=3.8))
    s.append(oval(sx, sy, 48, 48, fill="white", sw=2.4))
    # Twin sacred Uraeus cobra hoods flanking the sun disk
    s.append(ribbon([(232, 206), (186, 186), (194, 144)], [12, 10, 8], fill="white", sw=3.0))
    s.append(ribbon([(368, 206), (414, 186), (406, 144)], [12, 10, 8], fill="white", sw=3.0))

    # Monumental Symmetrical Stained-Glass Egyptian Falcon Wings spanning the entire page!
    for side in (-1, 1):
        # Upper wing arch frame
        s.append(smooth_poly([
            (300 + side * 66, 356),
            (300 + side * 166, 266),
            (300 + side * 244, 304),
            (300 + side * 224, 488),
            (300 + side * 134, 526),
            (300 + side * 62, 456),
        ], fill="white", sw=3.8))
        # Tiered geometric stained-glass feather bands (3 concentric tiers)
        for tier in (0.38, 0.68):
            x_in = 300 + side * (64 + 172 * tier)
            s.append(line(x_in, 294 + tier * 20, x_in - side * 22, 496 - tier * 14, sw=2.6))
        for fy in (344, 396, 448):
            s.append(line(300 + side * 72, fy, 300 + side * 232, fy + 16, sw=2.4))

    # Six Articulated Royal Scarab Legs grasping the sun disk above & lotus orb below
    # Forelegs cradling sun disk
    s.append(ribbon([(256, 324), (218, 266), (236, 214)], [14, 11, 8], fill="white", sw=3.2))
    s.append(ribbon([(344, 324), (382, 266), (364, 214)], [14, 11, 8], fill="white", sw=3.2))
    # Hind legs cradling a sacred Egyptian Ankh / Lotus orb at bottom!
    s.append(ribbon([(246, 526), (214, 594), (244, 650)], [14, 11, 8], fill="white", sw=3.2))
    s.append(ribbon([(354, 526), (386, 594), (356, 650)], [14, 11, 8], fill="white", sw=3.2))
    # Sacred Ankh symbol at bottom center
    s.append(oval(300, 624, 28, 34, fill="white", sw=3.6))
    s.append(oval(300, 624, 14, 18, fill="white", sw=2.4))
    s.append(rrect(264, 656, 72, 16, 4, fill="white", sw=3.2))
    s.append(rrect(290, 656, 20, 74, 4, fill="white", sw=3.2))

    # Central Jeweled Scarab Beetle Carapace (Head, Pronotum Shield & Split Wing-Cases)
    s.append(oval(300, 444, 78, 108, fill="white", sw=4.4))
    # Pronotum upper shield plate
    s.append(smooth_poly([(226, 376), (300, 344), (374, 376), (366, 424), (234, 424)], fill="white", sw=3.6))
    # Elytra center seam & inlaid faceted jewel ornaments
    s.append(line(300, 424, 300, 550, sw=3.2))
    for rx, ry in ((264, 466), (336, 466), (268, 514), (332, 514)):
        s.append(poly(reg_poly(rx, ry, 18, 4, 0), fill="white", sw=2.4))
    faceted_gem(s, 300, 386, 18, 24, sw=2.8)
    # Scarab horned crown head
    s.append(smooth_poly([(256, 344), (268, 294), (332, 294), (344, 344)], fill="white", sw=3.6))
    s.append(poly([(268, 296), (254, 266), (284, 288)], fill="white", sw=2.8))
    s.append(poly([(332, 296), (346, 266), (316, 288)], fill="white", sw=2.8))
    return s


def draw_78_constellation_sky_stag():
    """78. Constellation Sky Stag — ethereal star-deer cradling a full moon in towering antlers."""
    s = []
    page_frame(s, "scroll")

    # Giant Glowing Full Moon cradled directly inside the Sky Stag's sweeping antlers!
    s.append(oval(244, 186, 78, 78, fill="white", sw=3.6))
    s.append(oval(244, 186, 60, 60, fill="none", sw=2.0))

    # Towering Symmetrical Celestial Antlers curving around the full moon with hanging star chimes!
    s.append(ribbon([(236, 286), (174, 224), (118, 152), (168, 86)], [11, 9, 7, 4], fill="white", sw=3.4))
    s.append(ribbon([(174, 224), (104, 214)], [8, 4], fill="white", sw=2.8))
    s.append(ribbon([(256, 286), (324, 224), (376, 146), (326, 86)], [11, 9, 7, 4], fill="white", sw=3.4))
    s.append(ribbon([(324, 224), (404, 198)], [8, 4], fill="white", sw=2.8))
    # Hanging tiny 4-point star charms dangling from antler branches
    for sx, sy in ((118, 192), (166, 134), (332, 134), (384, 236)):
        s.append(line(sx, sy - 34, sx, sy, sw=1.8))
        s.append(poly(star_pts(sx, sy + 12, 15, 6, 4, 0), fill="white", sw=2.2))

    # Cloud Bank across bottom horizon
    cloud_scroll(s, 144, 686, 1.25, sw=3.0)
    cloud_scroll(s, 456, 686, 1.25, sw=3.0)
    cloud_scroll(s, 300, 704, 1.4, sw=3.2)

    # Graceful Leaping Sky Stag Legs bounding diagonally upward-left
    s.append(ribbon([(236, 474), (174, 526), (144, 594)], [16, 12, 8], fill="white", sw=3.4))
    s.append(ribbon([(274, 488), (226, 566), (236, 646)], [16, 12, 8], fill="white", sw=3.4))
    s.append(ribbon([(396, 496), (456, 566), (496, 636)], [18, 13, 8], fill="white", sw=3.4))
    s.append(ribbon([(426, 474), (496, 526), (534, 578)], [16, 12, 8], fill="white", sw=3.4))

    # Slender Ethereal Sky Stag Torso & Flowing Star-Ribbon Tail
    s.append(ribbon([(444, 444), (506, 412), (536, 356)], [14, 12, 5], fill="white", sw=3.0))
    s.append(smooth_poly([
        (214, 386), (306, 386), (434, 404), (456, 474), (386, 524), (244, 504), (196, 444)
    ], fill="white", sw=4.0))
    # Star-Chart Constellation Map across the stag's flank
    stag_stars = [(266, 444), (316, 424), (366, 444), (414, 434), (356, 486), (296, 484)]
    for i in range(len(stag_stars) - 1):
        s.append(line(stag_stars[i][0], stag_stars[i][1], stag_stars[i + 1][0], stag_stars[i + 1][1], sw=2.0))
    for sx, sy in stag_stars:
        s.append(poly(star_pts(sx, sy, 12, 5, 4, 0), fill="white", sw=2.0))

    # Long Graceful Arched Stag Neck & Noble Profile Head
    s.append(ribbon([(236, 424), (224, 344), (236, 294)], [28, 22, 18], fill="white", sw=3.8))
    s.append(smooth_poly([
        (164, 314), (206, 276), (264, 286), (268, 326), (218, 344), (174, 336)
    ], fill="white", sw=3.6))
    # Pointed stag ears
    s.append(rot_oval(268, 286, 22, 10, -28, fill="white", sw=2.8))
    mythic_eye(s, 218, 306, 10, 6, dir_x=-1, sw=2.6)

    # Flowing cosmic ribbon scarf swirling behind stag
    s.append(ribbon([(246, 356), (336, 324), (434, 344), (514, 294)], [10, 12, 10, 5], fill="white", sw=2.4))
    return s


def draw_79_prism_crystal_moth():
    """79. Prism Crystal Moth — full-page symmetrical lunar moth with faceted crystal wings."""
    s = []
    page_frame(s, "double")

    # Feathery Comb Lunar Moth Antennae arcing gracefully at top
    s.append(ribbon([(284, 214), (242, 126), (174, 96)], [8, 6, 3], fill="white", sw=3.0))
    s.append(ribbon([(316, 214), (358, 126), (426, 96)], [8, 6, 3], fill="white", sw=3.0))
    for k in range(5):
        t = (k + 1) / 6.0
        lx = 284 - t * 96
        ly = 214 - t * 108
        s.append(line(lx, ly, lx - 18, ly - 10, sw=2.2))
        rx = 316 + t * 96
        s.append(line(rx, ly, rx + 18, ly - 10, sw=2.2))

    # Radiant Star Crown floating between antennae
    s.append(poly(star_pts(300, 118, 34, 12, 8, 0), fill="white", sw=2.8))

    # Sweeping Symmetrical Forewings (faceted stained-glass crystal panels!)
    for side in (-1, 1):
        # Upper Forewing Silhouette
        s.append(smooth_poly([
            (300 + side * 34, 276),
            (300 + side * 144, 166),
            (300 + side * 246, 198),
            (300 + side * 232, 344),
            (300 + side * 156, 424),
            (300 + side * 36, 396),
        ], fill="white", sw=4.0))
        # Geometric Crystal Prism Vein Facets inside forewing
        s.append(line(300 + side * 38, 304, 300 + side * 238, 224, sw=2.4))
        s.append(line(300 + side * 38, 336, 300 + side * 224, 326, sw=2.4))
        s.append(line(300 + side * 38, 366, 300 + side * 176, 404, sw=2.4))
        # Glowing Crescent Moon & Faceted Gem Eyespot on each forewing
        s.append(crescent_moon_poly(300 + side * 156, 266, 32, sw=2.8))
        faceted_gem(s, 300 + side * 144, 356, 22, 28, sw=2.6)

        # Lower Scalloped Hindwing with Long Swallowtail Streamer!
        s.append(smooth_poly([
            (300 + side * 34, 412),
            (300 + side * 168, 444),
            (300 + side * 184, 578),
            (300 + side * 124, 650),
            (300 + side * 144, 728),
            (300 + side * 96, 686),
            (300 + side * 66, 594),
            (300 + side * 28, 536),
        ], fill="white", sw=3.8))
        # Hindwing teardrop crystal medallion & veins
        s.append(oval(300 + side * 108, 526, 28, 36, fill="white", sw=2.8))
        s.append(oval(300 + side * 108, 526, 14, 18, fill="white", sw=2.2))
        s.append(line(300 + side * 36, 444, 300 + side * 156, 556, sw=2.2))

    # Central Fluffy Moth Thorax, Segmented Crystal Abdomen & Head
    s.append(oval(300, 236, 32, 28, fill="white", sw=3.6))
    s.append(oval(282, 232, 8, 8, fill="#111111", sw=0))
    s.append(oval(318, 232, 8, 8, fill="#111111", sw=0))
    # Velvet thorax with faceted star gem
    s.append(oval(300, 324, 44, 62, fill="white", sw=4.0))
    faceted_gem(s, 300, 324, 20, 32, sw=2.8)
    # Tapered segmented abdomen
    s.append(smooth_poly([(268, 384), (332, 384), (320, 536), (300, 578), (280, 536)], fill="white", sw=3.8))
    for ay in (416, 448, 480, 512):
        s.append(arc(300, ay, 26, 10, 15, 150, sw=2.4))

    # Starry corner accents
    for sx, sy in ((84, 686), (516, 686), (84, 118), (516, 118)):
        s.append(poly(star_pts(sx, sy, 20, 8, 4, 0), fill="white", sw=2.4))
    return s


def draw_80_astral_hourglass_serpent():
    """80. Astral Hourglass Serpent — cosmic winged serpent coiled around a celestial hourglass."""
    s = []
    page_frame(s, "medallion")

    # Zodiac Halo Ring behind upper bulb of the hourglass
    s.append(oval(300, 256, 166, 166, fill="none", sw=3.0))
    s.append(oval(300, 256, 144, 144, fill="none", sw=2.0))
    for k in range(8):
        ang = math.radians(k * 45)
        s.append(poly(star_pts(300 + math.cos(ang) * 155, 256 + math.sin(ang) * 155, 11, 4.5, 4, 0), fill="white", sw=1.8))

    # Tall Ornate Celestial Brass-and-Glass Hourglass centered vertically
    # Top & Bottom Carved Brass Caps + Twin Side Pillars
    s.append(rrect(154, 118, 292, 28, 8, fill="white", sw=3.8))
    s.append(rrect(176, 146, 248, 16, 4, fill="white", sw=3.0))
    s.append(rrect(154, 654, 292, 28, 8, fill="white", sw=3.8))
    s.append(rrect(176, 638, 248, 16, 4, fill="white", sw=3.0))
    # Side brass frame rods
    s.append(rrect(178, 162, 14, 476, 4, fill="white", sw=3.2))
    s.append(rrect(408, 162, 14, 476, 4, fill="white", sw=3.2))

    # Upper & Lower Glass Hourglass Bulbs
    s.append(smooth_poly([
        (206, 164), (394, 164), (384, 286), (318, 396), (282, 396), (216, 286)
    ], fill="white", sw=3.8))
    s.append(smooth_poly([
        (282, 404), (318, 404), (384, 514), (394, 636), (206, 636), (216, 514)
    ], fill="white", sw=3.8))
    # Starlight sand pile & falling stream of tiny stars inside bulbs
    s.append(smooth_poly([(224, 634), (300, 536), (376, 634)], fill="white", sw=2.6))
    s.append(line(300, 396, 300, 540, sw=2.4))
    for sy in (266, 314, 456, 502):
        s.append(poly(star_pts(300, sy, 12, 5, 4, 0), fill="white", sw=2.0))

    # Mystical Cosmic Serpent Coiling in Figure-8 around the Hourglass!
    serpent_pts = [
        (264, 198), (144, 256), (134, 366), (246, 424),
        (424, 456), (476, 548), (376, 624), (218, 608), (118, 536)
    ]
    serpent_w = [20, 24, 24, 22, 22, 20, 16, 12, 6]
    s.append(ribbon(serpent_pts, serpent_w, fill="white", sw=4.0))
    # Celestial star-scale markings along coiled serpent
    for sx, sy in ((156, 314), (244, 424), (424, 466), (456, 558), (344, 616)):
        s.append(poly(star_pts(sx, sy, 12, 5, 4, 0), fill="white", sw=2.0))

    # Tiny Feathered Astral Wings sprouting behind serpent's neck at upper-left
    feathered_wing_fan(s, 174, 236, side=-1, span=124, lift=-66, primary=5, secondary=3, sw=2.6)
    feathered_wing_fan(s, 426, 466, side=1, span=114, lift=-52, primary=5, secondary=3, sw=2.6)

    # Crowned Celestial Serpent Head hovering proudly above upper bulb!
    hx, hy = 300, 196
    s.append(smooth_poly([
        (hx - 48, hy - 14), (hx - 14, hy - 44), (hx + 46, hy - 34),
        (hx + 76, hy - 4), (hx + 44, hy + 18), (hx - 28, hy + 26)
    ], fill="white", sw=3.8))
    # Feathered head crest & crescent crown
    s.append(ribbon([(hx - 24, hy - 36), (hx - 66, hy - 74), (hx - 98, hy - 56)], [10, 7, 3], fill="white", sw=2.8))
    s.append(crescent_moon_poly(hx + 4, hy - 58, 22, sw=2.6))
    mythic_eye(s, hx + 14, hy - 12, 13, 7, dir_x=1, sw=2.8)
    # Forked starlight tongue
    s.append(line(hx + 72, hy + 2, hx + 104, hy + 6, sw=2.4))
    s.append(line(hx + 104, hy + 6, hx + 116, hy - 4, sw=2.2))
    s.append(line(hx + 104, hy + 6, hx + 116, hy + 16, sw=2.2))
    return s


# =============================================================================
# PART 4 EXPORT (EXACTLY 20 UNIQUE BESPOKE DRAWINGS: 61–80)
# =============================================================================

PART_4_ITEMS = [
    ("Ancient Oak Treant", "Forest Guardians", draw_61_ancient_oak_treant),
    ("Lantern Moss Golem", "Forest Guardians", draw_62_lantern_moss_golem),
    ("Crowned Stag Leshy", "Forest Guardians", draw_63_crowned_stag_leshy),
    ("Blossom Dryad Nymph", "Forest Guardians", draw_64_blossom_dryad),
    ("Crystal Cave Troll", "Forest Guardians", draw_65_crystal_cave_troll),
    ("Horned Pan Satyr", "Forest Guardians", draw_66_horned_pan_satyr),
    ("Mushroom Cap Gnome", "Forest Guardians", draw_67_mushroom_cap_gnome),
    ("Bramble Dire Wolf", "Forest Guardians", draw_68_bramble_dire_wolf),
    ("Golden Fleece Ram", "Forest Guardians", draw_69_golden_fleece_ram),
    ("Labyrinth Minotaur", "Forest Guardians", draw_70_labyrinth_minotaur),
    ("Zodiac Star Lion", "Celestial Beasts", draw_71_zodiac_star_lion),
    ("Nebula Cosmic Whale", "Celestial Beasts", draw_72_nebula_cosmic_whale),
    ("Eclipse Shadow Panther", "Celestial Beasts", draw_73_eclipse_shadow_panther),
    ("Comet-Tail Star Fox", "Celestial Beasts", draw_74_comet_star_fox),
    ("Clockwork Brass Owl", "Celestial Beasts", draw_75_clockwork_brass_owl),
    ("Aurora Polar Bear", "Celestial Beasts", draw_76_aurora_polar_bear),
    ("Solar Scarab Guardian", "Celestial Beasts", draw_77_solar_scarab_guardian),
    ("Constellation Sky Stag", "Celestial Beasts", draw_78_constellation_sky_stag),
    ("Prism Crystal Moth", "Celestial Beasts", draw_79_prism_crystal_moth),
    ("Astral Hourglass Serpent", "Celestial Beasts", draw_80_astral_hourglass_serpent),
]
