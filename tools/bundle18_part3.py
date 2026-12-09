#!/usr/bin/env python3
"""
Bundle 18 (Hard: Mythical Creatures & Legends) — Part 3 of 5 (Drawings 41–60).

20 genuinely bespoke, hand-crafted monochrome vector illustrations:
  - 41–50: Ocean & Abyssal Legends
  - 51–60: Asian & Folklore Spirits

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


def _waves_strip(s, y_base, amp=16, count=6, x_start=46, x_end=554, sw=3.0):
    """Layered flood-fillable wave crests across bottom/mid water."""
    step = (x_end - x_start) / float(count)
    pts = [(x_start, y_base + 54)]
    for i in range(count):
        x0 = x_start + i * step
        xm = x0 + step * 0.48
        x1 = x0 + step
        pts.append((x0, y_base + amp * 0.35))
        pts.append((xm, y_base - amp))
        pts.append((x1, y_base + amp * 0.25))
    pts.append((x_end, y_base + 54))
    s.append(poly(pts, fill="white", sw=sw))


# =============================================================================
# 41–50: OCEAN & ABYSSAL LEGENDS
# =============================================================================

def draw_41_sunken_ship_kraken():
    """41. Sunken Ship Kraken — colossal crowned kraken crushing a tilted wooden galleon."""
    s = []
    page_frame(s, "double")

    # Storm clouds at top
    cloud_scroll(s, 145, 92, 0.85, sw=2.6)
    cloud_scroll(s, 455, 96, 0.9, sw=2.6)

    # Tilted galleon ship mast & hull on upper-right / center
    # Mast pole
    s.append(ribbon([(388, 122), (354, 410)], [6, 9], fill="white", sw=3.0))
    # Crow's nest
    s.append(poly([(364, 152), (404, 156), (398, 180), (368, 176)], fill="white", sw=2.8))
    # Tattered upper sail
    s.append(smooth_poly([
        (308, 198), (448, 214), (442, 296), (416, 286), (382, 304), (344, 288), (304, 294)
    ], fill="white", sw=3.2))
    s.append(line(306, 206, 448, 222, sw=2.5))
    for vx in (342, 378, 412):
        s.append(line(vx, 208, vx - 6, 288, sw=2.0))

    # Tilted wooden galleon hull
    s.append(smooth_poly([
        (230, 396), (486, 424), (464, 518), (272, 502)
    ], fill="white", sw=3.8))
    s.append(line(242, 434, 478, 458, sw=2.5))
    s.append(line(258, 468, 470, 490, sw=2.5))
    # Portholes
    for px, py in ((312, 456), (366, 462), (420, 468)):
        s.append(oval(px, py, 13, 13, fill="white", sw=2.6))
        s.append(oval(px, py, 6, 6, fill="white", sw=2.0))

    # Giant Kraken mantle dome rising from left-center
    s.append(smooth_poly([
        (110, 342), (96, 226), (144, 134), (218, 114), (278, 158), (294, 258), (268, 362), (186, 392)
    ], fill="white", sw=4.0))
    # Armored ridges & crown plates on mantle
    s.extend(open_curve([(146, 154), (176, 212), (156, 284)], sw=2.6))
    s.extend(open_curve([(214, 136), (236, 202), (222, 276)], sw=2.6))
    for bx, by, r in ((138, 228, 14), (188, 198, 16), (242, 236, 13), (170, 274, 12)):
        s.append(oval(bx, by, r, r * 0.78, fill="white", sw=2.4))

    # Fierce Kraken brow & glowing eyes
    s.append(poly([(132, 316), (182, 336), (192, 352), (138, 342)], fill="white", sw=3.0))
    s.append(poly([(256, 326), (206, 338), (198, 354), (250, 350)], fill="white", sw=3.0))
    mythic_eye(s, 164, 344, 16, 9, dir_x=1, sw=3.0)
    mythic_eye(s, 226, 348, 16, 9, dir_x=-1, sw=3.0)

    # 6 Massive curling tentacles with suction cups
    tentacles = [
        ([(140, 380), (88, 444), (72, 540), (118, 608), (168, 578), (144, 524)], [24, 21, 18, 14, 10, 5]),
        ([(178, 392), (154, 496), (196, 616), (258, 650), (292, 604)], [24, 20, 16, 11, 5]),
        ([(216, 392), (264, 448), (344, 412), (432, 434), (496, 390), (518, 328)], [22, 19, 16, 13, 9, 5]),
        ([(248, 378), (332, 356), (402, 320), (464, 336), (484, 286)], [19, 16, 13, 9, 4]),
        ([(256, 408), (338, 524), (434, 562), (510, 514), (528, 456)], [21, 18, 14, 10, 5]),
        ([(126, 356), (68, 330), (62, 250), (96, 206)], [18, 14, 10, 4]),
    ]
    for path, widths in tentacles:
        s.append(ribbon(path, widths, fill="white", sw=3.4))
        pts = catmull_open(path, steps=4)
        for idx in range(2, len(pts) - 2, 3):
            sx, sy = pts[idx]
            s.append(oval(sx, sy + 7, 6.5, 4.5, fill="white", sw=2.0))

    # Storm waves at bottom
    _waves_strip(s, 650, amp=20, count=5, sw=3.2)
    _waves_strip(s, 696, amp=16, count=6, sw=3.4)
    for bx, by, br in ((82, 166, 9), (514, 178, 11), (506, 224, 7), (98, 622, 8)):
        s.append(oval(bx, by, br, br, fill="white", sw=2.2))
    return s


def draw_42_reef_scylla():
    """42. Six-Headed Reef Scylla — sea guardian flanked by 6 radiating serpent-hound necks."""
    s = []
    page_frame(s, "arch")

    # Craggy basalt sea cliffs on left & right base
    s.append(poly([(48, 742), (48, 560), (112, 520), (168, 594), (190, 742)], fill="white", sw=3.4))
    s.append(poly([(552, 742), (552, 550), (488, 512), (434, 590), (412, 742)], fill="white", sw=3.4))
    s.append(line(86, 540, 120, 720, sw=2.2))
    s.append(line(510, 535, 474, 720, sw=2.2))

    # Six radiating long serpent-hound necks & snarling heads
    head_targets = [
        (106, 266, -1), (156, 162, -1), (232, 116, -1),
        (368, 116, 1), (444, 162, 1), (494, 266, 1),
    ]
    for idx, (hx, hy, side) in enumerate(head_targets):
        mid_x = 300 + side * (58 + (idx % 3) * 32)
        mid_y = (hy + 420) * 0.52 - 18
        s.append(ribbon([(300 + side * 26, 438), (mid_x, mid_y), (hx, hy + 18)], [18, 13, 10], fill="white", sw=3.0))
        # Snarling canine-serpent head
        s.append(smooth_poly([
            (hx - side * 24, hy - 14),
            (hx + side * 26, hy - 18),
            (hx + side * 40, hy - 2),
            (hx + side * 22, hy + 8),
            (hx + side * 34, hy + 20),
            (hx - side * 14, hy + 22),
        ], fill="white", sw=3.0))
        # Sharp fin-ears
        s.append(poly([(hx - side * 10, hy - 14), (hx - side * 24, hy - 36), (hx + side * 4, hy - 16)], fill="white", sw=2.5))
        # Fangs
        s.append(poly([(hx + side * 24, hy + 2), (hx + side * 28, hy + 13), (hx + side * 18, hy + 4)], fill="white", sw=2.0))
        mythic_eye(s, hx + side * 4, hy - 4, 8, 5, dir_x=side, sw=2.4)

    # Coiled lower sea-serpent tails around base
    s.append(ribbon([(280, 492), (186, 566), (138, 650), (208, 706), (274, 668)], [30, 26, 22, 16, 8], fill="white", sw=3.4))
    s.append(ribbon([(320, 492), (414, 566), (462, 650), (392, 706), (326, 668)], [30, 26, 22, 16, 8], fill="white", sw=3.4))

    # Central Reef Guardian torso & shell breastplate
    s.append(smooth_poly([
        (252, 396), (348, 396), (364, 498), (300, 534), (236, 498)
    ], fill="white", sw=3.6))
    # Shell collar & waist belt
    for ang in (-50, -25, 0, 25, 50):
        rad = math.radians(ang + 90)
        s.append(rot_oval(300 + math.cos(rad) * 34, 434 + math.sin(rad) * 16, 20, 9, ang + 90, fill="white", sw=2.4))
    faceted_gem(s, 300, 488, 16, 22, sw=2.6)

    # Guardian head & coral diadem crown
    s.append(oval(300, 344, 38, 44, fill="white", sw=3.5))
    # Flowing sea hair
    s.append(ribbon([(266, 336), (232, 382), (242, 434)], [12, 10, 5], fill="white", sw=2.8))
    s.append(ribbon([(334, 336), (368, 382), (358, 434)], [12, 10, 5], fill="white", sw=2.8))
    # Coral crown prongs
    s.append(poly([
        (264, 314), (254, 268), (278, 294), (300, 250), (322, 294), (346, 268), (336, 314)
    ], fill="white", sw=3.0))
    mythic_eye(s, 284, 342, 10, 6, dir_x=1, sw=2.5)
    mythic_eye(s, 316, 342, 10, 6, dir_x=-1, sw=2.5)
    s.append(arc(300, 362, 12, 6, 10, 160, sw=2.5))

    _waves_strip(s, 700, amp=14, count=6, sw=3.0)
    return s


def draw_43_trident_mermaid_queen():
    """43. Trident Mermaid Queen — sovereign mermaid on giant clam throne with ornate trident."""
    s = []
    page_frame(s, "scroll")

    # Giant Scalloped Clam Shell Throne behind her
    s.append(smooth_poly([
        (110, 488), (94, 334), (168, 224), (300, 186), (432, 224), (506, 334), (490, 488), (300, 534)
    ], fill="white", sw=3.6))
    for ang_deg in range(-68, 72, 17):
        rad = math.radians(ang_deg - 90)
        s.append(line(300, 514, 300 + math.cos(rad) * 292, 514 + math.sin(rad) * 298, sw=2.2))

    # Diagonal Ornate Trident behind/held in right hand
    s.append(ribbon([(474, 152), (176, 672)], [6, 6], fill="white", sw=3.2))
    # Trident head prongs
    s.append(poly([(474, 152), (518, 92), (492, 158)], fill="white", sw=3.0))
    s.append(ribbon([(448, 172), (434, 126), (456, 84)], [7, 6, 3], fill="white", sw=2.8))
    s.append(ribbon([(488, 196), (528, 174), (542, 134)], [7, 6, 3], fill="white", sw=2.8))
    s.append(oval(470, 162, 16, 16, fill="white", sw=2.8))

    # Long sweeping Mermaid Tail curving S-style to bottom-right
    tail_spine = [(274, 412), (242, 502), (272, 594), (366, 636), (438, 608)]
    s.append(ribbon(tail_spine, [38, 36, 28, 20, 12], fill="white", sw=3.8))
    # Tail scale rows
    scale_arcs_in_oval(s, 266, 512, 34, 62, rows=5, sw=2.2)
    # Elaborate twin-lobed fluke tail fin
    s.append(smooth_poly([
        (428, 602), (494, 540), (534, 578), (488, 622), (446, 616)
    ], fill="white", sw=3.4))
    s.append(smooth_poly([
        (434, 614), (518, 646), (510, 706), (450, 682), (424, 624)
    ], fill="white", sw=3.4))
    s.append(line(440, 606, 510, 574, sw=2.0))
    s.append(line(440, 618, 496, 676, sw=2.0))

    # Waist hip fins
    s.append(smooth_poly([(240, 408), (186, 434), (206, 466), (252, 438)], fill="white", sw=2.8))
    s.append(smooth_poly([(314, 410), (364, 436), (344, 466), (302, 438)], fill="white", sw=2.8))

    # Torso & seashell bodice
    s.append(smooth_poly([(256, 304), (314, 304), (316, 412), (252, 412)], fill="white", sw=3.4))
    s.append(oval(270, 352, 18, 15, fill="white", sw=2.6))
    s.append(oval(302, 352, 18, 15, fill="white", sw=2.6))
    # Arms (right holding trident, left raised gracefully)
    s.append(ribbon([(312, 322), (370, 300), (416, 258)], [12, 10, 8], fill="white", sw=3.0))
    s.append(ribbon([(258, 324), (196, 354), (156, 316)], [12, 10, 8], fill="white", sw=3.0))

    # Flowing mermaid hair cascading behind shoulders
    s.append(smooth_poly([
        (246, 234), (192, 272), (174, 356), (198, 424), (242, 372),
        (334, 378), (374, 316), (346, 240), (290, 200)
    ], fill="white", sw=3.4))
    s.extend(open_curve([(224, 266), (204, 324), (214, 384)], sw=2.2))
    s.extend(open_curve([(342, 268), (350, 320), (332, 362)], sw=2.2))

    # Head & pearl tiara crown
    s.append(oval(286, 256, 36, 42, fill="white", sw=3.5))
    s.append(poly([
        (252, 228), (246, 184), (270, 206), (286, 166), (304, 206), (326, 184), (320, 228)
    ], fill="white", sw=3.0))
    for px, py in ((246, 180), (286, 162), (326, 180)):
        s.append(oval(px, py, 6, 6, fill="white", sw=2.2))
    mythic_eye(s, 272, 254, 9, 5.5, dir_x=1, sw=2.4)
    mythic_eye(s, 300, 254, 9, 5.5, dir_x=-1, sw=2.4)
    s.append(arc(286, 274, 11, 6, 15, 150, sw=2.4))

    # Pearls, coral branches & sea stars at bottom left
    for bx, by, r in ((128, 636, 16), (168, 668, 12), (108, 686, 14)):
        s.append(oval(bx, by, r, r, fill="white", sw=2.6))
    s.append(poly(star_pts(154, 584, 26, 11, 5, -18), fill="white", sw=2.8))
    s.append(poly(star_pts(482, 476, 20, 8, 5, 12), fill="white", sw=2.5))
    return s


def draw_44_jormungandr():
    """44. World Serpent Jormungandr — monumental Norse sea-serpent coiled in Ouroboros ring."""
    s = []
    page_frame(s, "corners")

    # Central carved Norse Rune Compass Stone framed inside the serpent loop
    s.append(oval(300, 420, 118, 118, fill="white", sw=3.4))
    s.append(oval(300, 420, 92, 92, fill="white", sw=2.6))
    s.append(poly(star_pts(300, 420, 82, 26, 8, 0), fill="white", sw=2.8))
    s.append(oval(300, 420, 26, 26, fill="white", sw=2.8))

    # Massive coiled sea-serpent body looping full circle around the rune medallion
    loop_pts = []
    widths = []
    steps = 22
    for i in range(steps + 1):
        t = i / float(steps)
        ang = math.radians(-110 + t * 320)
        rx = 202 + math.sin(t * math.pi * 4) * 14
        ry = 252 + math.cos(t * math.pi * 3) * 12
        px = 300 + math.cos(ang) * rx
        py = 420 + math.sin(ang) * ry
        loop_pts.append((px, py))
        widths.append(34 - t * 18)
    s.append(ribbon(loop_pts, widths, fill="white", sw=4.0))

    # Dorsal sea-dragon spine fins along the outer perimeter of the coil
    for i in range(1, steps - 1):
        px, py = loop_pts[i]
        ang = math.atan2(py - 420, px - 300)
        nx, ny = math.cos(ang), math.sin(ang)
        tx, ty = -ny, nx
        w = widths[i]
        fin_len = 26 + (i % 2) * 10
        s.append(poly([
            (px + nx * w - tx * 12, py + ny * w - ty * 12),
            (px + nx * (w + fin_len), py + ny * (w + fin_len)),
            (px + nx * w + tx * 12, py + ny * w + ty * 12),
        ], fill="white", sw=2.6))
        # Belly rib segment line across serpent coil
        s.append(line(
            px - nx * (w * 0.78), py - ny * (w * 0.78),
            px + nx * (w * 0.78), py + ny * (w * 0.78),
            sw=2.1,
        ))

    # Barbed tail tip curving up into the serpent's open jaws at top center
    tail_end = loop_pts[-1]
    s.append(smooth_poly([
        tail_end,
        (tail_end[0] + 46, tail_end[1] - 32),
        (tail_end[0] + 18, tail_end[1] - 58),
        (tail_end[0] - 8, tail_end[1] - 28),
    ], fill="white", sw=3.2))

    # Fierce Norse Dragon Head at top-left biting toward the tail tip
    hx, hy = 232, 166
    s.append(smooth_poly([
        (hx - 62, hy - 14), (hx - 24, hy - 54), (hx + 56, hy - 44),
        (hx + 102, hy - 12), (hx + 66, hy + 8), (hx + 88, hy + 34),
        (hx + 28, hy + 46), (hx - 48, hy + 32)
    ], fill="white", sw=4.0))
    # Swept Norse Viking horns
    s.append(ribbon([(hx - 34, hy - 44), (hx - 74, hy - 86), (hx - 118, hy - 74)], [12, 8, 3], fill="white", sw=3.2))
    s.append(ribbon([(hx - 8, hy - 48), (hx - 32, hy - 96), (hx - 68, hy - 98)], [11, 7, 3], fill="white", sw=3.0))
    # Beard barbels & interlocking fangs
    for fx in (hx + 46, hx + 66, hx + 84):
        s.append(poly([(fx, hy - 4), (fx + 5, hy + 14), (fx + 12, hy - 2)], fill="white", sw=2.2))
    mythic_eye(s, hx + 16, hy - 18, 16, 8, dir_x=1, sw=3.0)
    return s


def draw_45_rocky_selkie():
    """45. Rocky Selkie Maiden — enchanted seal-maiden on coastal cliff under crescent moon."""
    s = []
    page_frame(s, "clean")

    # Crescent moon & stars in upper-left sky
    s.append(crescent_moon_poly(126, 134, 52, sw=3.4))
    for sx, sy, sr in ((220, 102, 13), (272, 146, 10), (496, 114, 14), (446, 162, 9)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 5, -18), fill="white", sw=2.2))

    # Distant coastal lighthouse silhouette on right cliff
    s.append(poly([(468, 356), (484, 212), (516, 212), (532, 356)], fill="white", sw=3.0))
    s.append(rrect(476, 182, 48, 30, 5, fill="white", sw=2.8))
    s.append(poly([(472, 182), (500, 152), (528, 182)], fill="white", sw=2.8))
    s.append(line(476, 260, 524, 260, sw=2.4))
    s.append(line(472, 306, 528, 306, sw=2.4))
    s.append(poly([(428, 392), (464, 344), (550, 352), (550, 434), (420, 434)], fill="white", sw=3.0))

    # Stepped coastal rock formation center-left
    s.append(poly([
        (56, 680), (68, 520), (146, 466), (294, 476), (392, 548), (434, 686)
    ], fill="white", sw=3.8))
    s.append(line(146, 466, 178, 650, sw=2.4))
    s.append(line(294, 476, 268, 660, sw=2.4))

    # Flowing spotted Sealskin Cloak draped over maiden's shoulders down across rock
    s.append(smooth_poly([
        (216, 286), (148, 366), (112, 496), (176, 558), (288, 566),
        (360, 520), (344, 404), (298, 294)
    ], fill="white", sw=3.8))
    # Seal cloak spots
    for cx, cy, rx, ry in (
        (164, 424, 15, 10), (192, 488, 18, 12), (148, 504, 12, 9),
        (246, 514, 17, 11), (314, 472, 16, 11), (326, 412, 13, 9),
    ):
        s.append(rot_oval(cx, cy, rx, ry, -18, fill="white", sw=2.2))

    # Selkie Maiden torso, head & windswept hair
    s.append(smooth_poly([(228, 294), (288, 294), (298, 430), (214, 430)], fill="white", sw=3.4))
    # Hair swept rightward by ocean breeze
    s.append(smooth_poly([
        (220, 214), (274, 186), (346, 218), (392, 272), (356, 304), (306, 288), (222, 284)
    ], fill="white", sw=3.2))
    s.extend(open_curve([(284, 212), (336, 232), (370, 268)], sw=2.2))
    s.append(oval(256, 244, 34, 40, fill="white", sw=3.4))
    mythic_eye(s, 244, 242, 8, 5, dir_x=1, sw=2.4)
    mythic_eye(s, 270, 242, 8, 5, dir_x=-1, sw=2.4)
    s.append(arc(257, 262, 10, 5, 10, 160, sw=2.2))
    # Hands clasping shell brooch
    s.append(ribbon([(226, 314), (234, 372), (256, 384)], [10, 9, 8], fill="white", sw=2.8))
    s.append(ribbon([(288, 314), (280, 372), (258, 384)], [10, 9, 8], fill="white", sw=2.8))
    s.append(oval(258, 336, 14, 12, fill="white", sw=2.4))

    # Playful Seal Pup resting on lower-right ledge beside her
    s.append(smooth_poly([
        (366, 594), (424, 578), (484, 604), (518, 650), (470, 668), (382, 654)
    ], fill="white", sw=3.4))
    s.append(oval(388, 586, 26, 22, fill="white", sw=3.2))
    s.append(oval(376, 582, 5, 5, fill="#111111", sw=0))
    s.append(oval(364, 592, 6, 4, fill="#111111", sw=0))
    s.append(rot_oval(432, 646, 28, 11, 22, fill="white", sw=2.8))

    # Crashing surf waves across bottom
    _waves_strip(s, 668, amp=18, count=6, sw=3.4)
    _waves_strip(s, 712, amp=14, count=7, sw=3.2)
    return s


def draw_46_leviathan_whale_dragon():
    """46. Leviathan Whale-Dragon — colossal armored breaching whale-dragon with twin spouts."""
    s = []
    page_frame(s, "double")

    # Towering twin blowhole water-spouts fanning out at top-left
    s.append(ribbon([(178, 220), (144, 134), (92, 86)], [10, 14, 6], fill="white", sw=2.8))
    s.append(ribbon([(190, 216), (192, 122), (234, 82)], [10, 14, 6], fill="white", sw=2.8))
    for dx, dy, r in ((74, 108, 9), (124, 74, 8), (254, 102, 10), (210, 68, 7)):
        s.append(oval(dx, dy, r, r, fill="white", sw=2.2))

    # Colossal breaching Leviathan body arcing diagonally from bottom-right up to upper-left
    s.append(smooth_poly([
        (92, 326), (138, 232), (256, 206), (398, 276), (484, 412),
        (506, 558), (424, 594), (350, 496), (254, 456), (156, 444), (96, 394)
    ], fill="white", sw=4.2))

    # Segmented armored whale belly grooves
    s.extend(open_curve([(128, 398), (222, 416), (324, 454), (414, 536)], sw=2.8))
    s.extend(open_curve([(156, 424), (242, 438), (336, 476), (424, 558)], sw=2.4))
    for k in range(6):
        t = k / 5.0
        px = 166 + t * 224
        py = 380 + t * 124
        s.append(line(px, py, px - 18, py + 44, sw=2.2))

    # Dragon back armor plates & dorsal spines along arched spine
    spine_pts = [(192, 214), (256, 206), (322, 224), (382, 260), (434, 316), (474, 384), (498, 458)]
    for i in range(len(spine_pts) - 1):
        x1, y1 = spine_pts[i]
        x2, y2 = spine_pts[i + 1]
        mx, my = (x1 + x2) * 0.5, (y1 + y2) * 0.5
        ang = math.atan2(y2 - y1, x2 - x1) - math.pi / 2
        s.append(poly([
            (x1, y1),
            (mx + math.cos(ang) * 34, my + math.sin(ang) * 34),
            (x2, y2),
        ], fill="white", sw=2.8))

    # Gaping jaw & fierce fangs at upper-left
    s.append(smooth_poly([(94, 344), (218, 348), (234, 378), (112, 396)], fill="white", sw=3.4))
    for fx in (116, 138, 160, 182, 202):
        s.append(poly([(fx, 346), (fx + 7, 368), (fx + 14, 346)], fill="white", sw=2.2))
        s.append(poly([(fx + 4, 388), (fx + 11, 368), (fx + 17, 386)], fill="white", sw=2.0))

    # Dragon brow horn & fierce eye
    s.append(ribbon([(214, 246), (274, 214), (318, 174)], [13, 9, 4], fill="white", sw=3.0))
    mythic_eye(s, 182, 286, 18, 10, dir_x=-1, sw=3.2)

    # Massive wing-like webbed pectoral fin sweeping downward
    s.append(smooth_poly([
        (292, 398), (242, 514), (176, 586), (252, 578), (318, 526), (362, 434)
    ], fill="white", sw=3.6))
    s.append(line(304, 414, 206, 566, sw=2.4))
    s.append(line(326, 424, 260, 558, sw=2.2))

    # Split dragon-whale tail fluke rising at right
    s.append(smooth_poly([
        (486, 536), (546, 488), (542, 566), (500, 594), (546, 650), (470, 646), (434, 584)
    ], fill="white", sw=3.4))

    # Storm waves crashing below
    _waves_strip(s, 636, amp=24, count=5, sw=3.6)
    _waves_strip(s, 692, amp=18, count=6, sw=3.4)
    return s


def draw_47_whirlpool_charybdis():
    """47. Whirlpool Charybdis — dramatic full-page top-down abyssal vortex & toothed maw."""
    s = []
    page_frame(s, "clean")

    cx, cy = 300, 404

    # 6 Spiraling whirlpool foam ribbon arms wrapping around the central abyss
    for arm in range(6):
        base_ang = arm * 60.0
        pts = []
        ws = []
        for k in range(11):
            t = k / 10.0
            ang = math.radians(base_ang + t * 145.0)
            rad = 258 - t * 146
            pts.append((cx + math.cos(ang) * rad, cy + math.sin(ang) * (rad * 1.18)))
            ws.append(16 - t * 10)
        s.append(ribbon(pts, ws, fill="white", sw=3.0))

    # Outer & inner concentric jagged abyssal maw rings
    s.append(oval(cx, cy, 134, 148, fill="white", sw=4.0))
    s.append(oval(cx, cy, 98, 108, fill="white", sw=3.2))
    # Ring of 16 inward-pointing serrated vortex fangs
    for k in range(16):
        ang = math.radians(k * 22.5)
        a1 = math.radians(k * 22.5 - 9.5)
        a2 = math.radians(k * 22.5 + 9.5)
        s.append(poly([
            (cx + math.cos(a1) * 114, cy + math.sin(a1) * 126),
            (cx + math.cos(ang) * 62, cy + math.sin(ang) * 68),
            (cx + math.cos(a2) * 114, cy + math.sin(a2) * 126),
        ], fill="white", sw=2.6))
    # Second inner ring of fangs
    for k in range(10):
        ang = math.radians(k * 36 + 18)
        a1 = math.radians(k * 36 + 4)
        a2 = math.radians(k * 36 + 32)
        s.append(poly([
            (cx + math.cos(a1) * 64, cy + math.sin(a1) * 70),
            (cx + math.cos(ang) * 28, cy + math.sin(ang) * 32),
            (cx + math.cos(a2) * 64, cy + math.sin(a2) * 70),
        ], fill="white", sw=2.2))
    s.append(oval(cx, cy, 24, 26, fill="white", sw=3.0))

    # Drifting ship debris caught on the outer whirlpool rim:
    # Tilted wooden rowboat at top-left
    s.append(smooth_poly([(86, 146), (186, 118), (196, 152), (112, 184)], fill="white", sw=3.2))
    s.append(line(108, 156, 178, 136, sw=2.2))
    # Floating wooden barrel at bottom-right
    s.append(rot_oval(474, 654, 34, 24, -28, fill="white", sw=3.2))
    s.append(line(456, 636, 480, 678, sw=2.2))
    s.append(line(472, 628, 496, 670, sw=2.2))
    # Broken ship wheel at top-right
    wx, wy = 472, 150
    s.append(oval(wx, wy, 36, 36, fill="white", sw=3.0))
    s.append(oval(wx, wy, 14, 14, fill="white", sw=2.4))
    for k in range(8):
        ang = math.radians(k * 45)
        s.append(line(wx + math.cos(ang) * 14, wy + math.sin(ang) * 14, wx + math.cos(ang) * 48, wy + math.sin(ang) * 48, sw=2.6))
    # Sea star & bubbles at bottom-left
    s.append(poly(star_pts(124, 658, 30, 12, 5, 14), fill="white", sw=2.8))
    for bx, by, br in ((92, 586, 11), (176, 704, 9), (414, 706, 10), (264, 96, 10)):
        s.append(oval(bx, by, br, br, fill="white", sw=2.2))
    return s


def draw_48_jagged_spire_siren():
    """48. Jagged-Spire Siren — winged classical siren playing a golden lyre atop sea spires."""
    s = []
    page_frame(s, "arch")

    # Twin jagged coastal sea spires rising from stormy surf
    s.append(poly([(124, 728), (188, 520), (244, 484), (366, 492), (438, 728)], fill="white", sw=3.8))
    s.append(poly([(62, 728), (94, 566), (146, 608), (168, 728)], fill="white", sw=3.2))
    s.append(poly([(446, 728), (476, 548), (534, 604), (544, 728)], fill="white", sw=3.2))
    s.append(line(244, 484, 224, 700, sw=2.4))
    s.append(line(340, 492, 370, 706, sw=2.4))

    # Wide asymmetric feathered Siren wings spread behind shoulders
    feathered_wing_fan(s, 272, 314, side=-1, span=196, lift=-82, primary=7, secondary=5, sw=2.8)
    feathered_wing_fan(s, 326, 314, side=1, span=196, lift=-82, primary=7, secondary=5, sw=2.8)

    # Bird-taloned lower legs perched gripping the spire rock
    s.append(ribbon([(274, 434), (262, 486)], [12, 9], fill="white", sw=3.0))
    s.append(ribbon([(322, 434), (334, 486)], [12, 9], fill="white", sw=3.0))
    for fx in (262, 334):
        for dx in (-14, 0, 14):
            s.append(poly([(fx, 484), (fx + dx, 506), (fx + dx * 0.5 + 5, 488)], fill="white", sw=2.4))

    # Draped Grecian peplos tunic & feathered hip skirt
    s.append(smooth_poly([
        (258, 294), (338, 294), (358, 434), (242, 434)
    ], fill="white", sw=3.6))
    s.extend(open_curve([(272, 314), (268, 376), (256, 428)], sw=2.2))
    s.extend(open_curve([(322, 314), (326, 376), (340, 428)], sw=2.2))

    # Head, laurel wreath & singing expression
    s.append(oval(298, 236, 34, 40, fill="white", sw=3.4))
    # Flowing hair & ribbon
    s.append(ribbon([(268, 224), (222, 258), (200, 316)], [12, 9, 5], fill="white", sw=2.8))
    s.append(ribbon([(328, 224), (374, 260), (394, 316)], [12, 9, 5], fill="white", sw=2.8))
    # Laurel leaves crown
    for ang in (-50, -25, 0, 25, 50):
        rad = math.radians(ang - 90)
        s.append(rot_oval(298 + math.cos(rad) * 38, 218 + math.sin(rad) * 28, 12, 6, ang, fill="white", sw=2.2))
    mythic_eye(s, 286, 234, 8, 5, dir_x=1, sw=2.4)
    mythic_eye(s, 310, 234, 8, 5, dir_x=-1, sw=2.4)
    s.append(oval(298, 256, 7, 5, fill="white", sw=2.2))

    # Classical Golden Lyre held across her chest/right side
    lx, ly = 358, 356
    s.append(rrect(lx - 26, ly + 22, 52, 24, 10, fill="white", sw=3.0))
    s.append(ribbon([(lx - 22, ly + 24), (lx - 38, ly - 16), (lx - 18, ly - 44)], [7, 6, 5], fill="white", sw=2.8))
    s.append(ribbon([(lx + 22, ly + 24), (lx + 38, ly - 16), (lx + 18, ly - 44)], [7, 6, 5], fill="white", sw=2.8))
    s.append(rrect(lx - 30, ly - 48, 60, 10, 4, fill="white", sw=2.6))
    for sx in (-12, -4, 4, 12):
        s.append(line(lx + sx, ly - 38, lx + sx, ly + 22, sw=1.8))

    # Arms plucking the lyre strings
    s.append(ribbon([(262, 312), (288, 368), (336, 356)], [10, 9, 7], fill="white", sw=2.8))
    s.append(ribbon([(334, 312), (382, 344), (370, 366)], [10, 9, 7], fill="white", sw=2.8))

    # Musical wind-swirls & crashing waves
    s.extend(open_curve([(426, 214), (470, 186), (512, 206), (496, 242)], sw=2.4))
    s.extend(open_curve([(88, 198), (132, 174), (170, 196)], sw=2.4))
    _waves_strip(s, 694, amp=16, count=6, sw=3.4)
    return s


def draw_49_giant_nautilus_titan():
    """49. Giant Nautilus Titan — colossal chambered spiral shell clutching a sunken anchor."""
    s = []
    page_frame(s, "medallion")

    # Massive Logarithmic Chambered Nautilus Shell centered upper-left
    scx, scy = 266, 316
    shell_pts = []
    for k in range(32):
        t = k / 31.0
        ang = math.radians(-20 + t * 355)
        rad = 64 + 148 * (t ** 1.15)
        shell_pts.append((scx + math.cos(ang) * rad, scy + math.sin(ang) * rad))
    s.append(smooth_poly(shell_pts, fill="white", sw=4.2))

    # Inner spiral whorl & chambered septa ribs
    inner_spiral = []
    for k in range(28):
        t = k / 27.0
        ang = math.radians(40 + t * 520)
        rad = 18 + 132 * (t ** 1.25)
        inner_spiral.append((scx + math.cos(ang) * rad, scy + math.sin(ang) * rad))
    s.extend(open_curve(inner_spiral, sw=3.0, steps=3))

    # Curved chamber divider ribs radiating from spiral hub
    for k in range(14):
        ang = math.radians(k * 25.5)
        r0 = 42 + (k % 3) * 14
        r1 = 152 + k * 4.2
        r1 = min(r1, 204)
        s.extend(open_curve([
            (scx + math.cos(ang) * r0, scy + math.sin(ang) * r0),
            (scx + math.cos(ang + 0.14) * ((r0 + r1) * 0.52), scy + math.sin(ang + 0.14) * ((r0 + r1) * 0.52)),
            (scx + math.cos(ang) * r1, scy + math.sin(ang) * r1),
        ], sw=2.4, steps=3))

    # Armored cephalopod hood emerging from shell aperture (bottom-right)
    s.append(smooth_poly([
        (338, 396), (446, 386), (484, 444), (444, 514), (344, 512), (312, 456)
    ], fill="white", sw=3.8))
    # Hood armor plate lines
    s.append(line(354, 412, 464, 424, sw=2.4))
    s.append(line(342, 444, 472, 462, sw=2.4))
    mythic_eye(s, 408, 464, 20, 12, dir_x=1, sw=3.2)

    # Sunken iron Anchor gripped by tendrils on lower-left
    ax, ay = 166, 616
    s.append(oval(ax, ay - 76, 18, 18, fill="white", sw=3.2))
    s.append(rrect(ax - 8, ay - 58, 16, 124, 5, fill="white", sw=3.2))
    s.append(rrect(ax - 44, ay - 40, 88, 14, 5, fill="white", sw=3.0))
    s.append(ribbon([(ax - 62, ay + 30), (ax - 32, ay + 68), (ax, ay + 74), (ax + 32, ay + 68), (ax + 62, ay + 30)], [9, 10, 12, 10, 9], fill="white", sw=3.2))
    s.append(poly([(ax - 74, ay + 34), (ax - 56, ay + 12), (ax - 46, ay + 40)], fill="white", sw=2.8))
    s.append(poly([(ax + 74, ay + 34), (ax + 56, ay + 12), (ax + 46, ay + 40)], fill="white", sw=2.8))

    # 8 Flowing Nautilus Tendrils streaming outward & curling around the anchor
    tendril_paths = [
        [(364, 502), (308, 566), (234, 594), (164, 574)],
        [(392, 510), (354, 596), (288, 658), (226, 672)],
        [(422, 510), (410, 610), (366, 692), (324, 718)],
        [(450, 502), (474, 592), (450, 676), (414, 712)],
        [(468, 488), (518, 558), (522, 636), (492, 678)],
        [(334, 490), (266, 526), (192, 534), (126, 514)],
    ]
    for path in tendril_paths:
        s.append(ribbon(path, [13, 10, 7, 4], fill="white", sw=3.0))

    # Rising deep-sea bubbles
    for bx, by, r in ((494, 240, 14), (516, 186, 10), (466, 168, 8), (112, 444, 12)):
        s.append(oval(bx, by, r, r, fill="white", sw=2.4))
    return s


def draw_50_abyssal_lantern_angler():
    """50. Abyssal Lantern-Angler — deep-sea mythic anglerfish with glowing crystal lantern."""
    s = []
    page_frame(s, "corners")

    # Deep ocean trench rock arches framing top & bottom
    s.append(poly([(44, 744), (44, 650), (144, 616), (242, 668), (366, 640), (474, 674), (556, 624), (556, 744)], fill="white", sw=3.4))
    # Hydrothermal bubbles & trench kelp fronds
    for kx in (92, 134, 492, 522):
        s.append(ribbon([(kx, 656), (kx - 14, 586), (kx + 12, 518), (kx - 6, 464)], [9, 8, 6, 3], fill="white", sw=2.6))

    # Massive spiny Dorsal Fin & Caudal Tail Fin behind body
    s.append(smooth_poly([
        (256, 266), (344, 152), (402, 224), (434, 178), (446, 286), (376, 326)
    ], fill="white", sw=3.4))
    for rx, ry in ((344, 168), (382, 222), (424, 194)):
        s.append(line(326, 294, rx, ry, sw=2.4))

    # Sweeping Tattered Caudal Tail Fin on right
    s.append(smooth_poly([
        (444, 404), (538, 304), (516, 396), (546, 444), (508, 492), (534, 558), (438, 466)
    ], fill="white", sw=3.6))
    for ty in (344, 412, 468, 524):
        s.append(line(450, 434, 522, ty, sw=2.2))

    # Bulbous Armored Anglerfish Body
    s.append(smooth_poly([
        (114, 386), (168, 276), (308, 258), (426, 336), (464, 428),
        (416, 520), (288, 566), (154, 540), (102, 462)
    ], fill="white", sw=4.2))
    # Bioluminescent glowing flank spots & armored lateral rib
    s.extend(open_curve([(196, 356), (294, 344), (392, 386), (440, 428)], sw=2.6))
    for sx, sy, r in ((256, 396, 13), (306, 416, 15), (358, 432, 12), (284, 466, 11), (344, 480, 10)):
        s.append(oval(sx, sy, r, r, fill="white", sw=2.4))
        s.append(oval(sx, sy, r * 0.45, r * 0.45, fill="white", sw=1.8))

    # Pectoral side fin
    s.append(smooth_poly([(276, 456), (344, 514), (310, 568), (242, 516)], fill="white", sw=3.2))
    s.append(line(276, 474, 320, 534, sw=2.0))

    # Huge Underbite Jaw & Interlocking Translucent Needle Fangs
    s.append(smooth_poly([
        (106, 420), (228, 418), (242, 464), (176, 518), (94, 488)
    ], fill="white", sw=3.6))
    # Upper & lower sharp curved fangs
    for fx, length in ((118, 34), (142, 42), (168, 36), (194, 30), (216, 24)):
        s.append(poly([(fx, 420), (fx + 7, 420 + length), (fx + 14, 420)], fill="white", sw=2.2))
    for fx, length in ((108, 44), (132, 50), (158, 42), (184, 36), (208, 28)):
        s.append(poly([(fx, 496), (fx + 8, 496 - length), (fx + 16, 494)], fill="white", sw=2.4))

    # Fierce Abyssal Eye & Brow Spines
    s.append(poly([(170, 314), (218, 326), (196, 300)], fill="white", sw=2.6))
    mythic_eye(s, 198, 356, 20, 14, dir_x=-1, sw=3.2)

    # Iconic Curved Esca Stalk arcing over head with Faceted Glowing Crystal Lantern
    s.append(ribbon([(204, 280), (166, 174), (104, 166), (86, 232)], [11, 8, 6, 4], fill="white", sw=3.2))
    # Hanging crystal lantern orb + light rays
    lx, ly = 88, 276
    faceted_gem(s, lx, ly, 24, 34, sw=3.0)
    for ang_deg in range(0, 360, 45):
        rad = math.radians(ang_deg)
        s.append(line(lx + math.cos(rad) * 34, ly + math.sin(rad) * 40, lx + math.cos(rad) * 48, ly + math.sin(rad) * 54, sw=2.0))
    return s


# =============================================================================
# 51–60: ASIAN & FOLKLORE SPIRITS
# =============================================================================

def draw_51_torii_kitsune():
    """51. Torii-Gate Nine-Tail Kitsune — celestial fox spirit seated before a grand Torii gate."""
    s = []
    page_frame(s, "double")

    # Grand Shinto Torii Shrine Gate framing the background
    # Twin vertical pillars
    s.append(rrect(112, 174, 32, 548, 4, fill="white", sw=3.6))
    s.append(rrect(456, 174, 32, 548, 4, fill="white", sw=3.6))
    # Stone pillar bases
    s.append(rrect(100, 682, 56, 44, 6, fill="white", sw=3.4))
    s.append(rrect(444, 682, 56, 44, 6, fill="white", sw=3.4))
    # Lower horizontal tie beam (Nuki)
    s.append(rrect(76, 218, 448, 26, 4, fill="white", sw=3.4))
    # Curved top lintel (Kasagi)
    s.append(smooth_poly([
        (54, 134), (176, 152), (300, 156), (424, 152), (546, 134),
        (536, 180), (424, 188), (300, 190), (176, 188), (64, 180)
    ], fill="white", sw=4.0))
    # Center nameplate plaque
    s.append(rrect(276, 186, 48, 58, 4, fill="white", sw=3.0))
    # Sacred rope (shimenawa) & zigzag paper shide hanging from Nuki
    for sx in (198, 250, 350, 402):
        s.append(poly([
            (sx - 8, 244), (sx + 8, 244), (sx + 4, 262), (sx + 12, 266),
            (sx + 6, 286), (sx - 10, 282), (sx - 4, 266), (sx - 12, 262)
        ], fill="white", sw=2.2))

    # 9 Symmetrically fanned ornate Fox Tails forming a majestic radiant halo behind Kitsune
    for k in range(9):
        frac = (k - 4) / 4.0  # -1.0 .. +1.0
        ang = math.radians(-90 + frac * 84)
        length = 236 - abs(frac) * 34
        ctrl = [
            (300 + frac * 22, 564),
            (300 + math.cos(ang) * (length * 0.56) + frac * 18, 540 + math.sin(ang) * (length * 0.56)),
            (300 + math.cos(ang) * length, 530 + math.sin(ang) * length),
        ]
        s.append(ribbon(ctrl, [18, 28, 8], fill="white", sw=3.2))
        # Flame-tip collar band near each tail tip
        tx, ty = ctrl[2]
        mx, my = ctrl[1]
        s.append(line((tx + mx) * 0.5 - 12, (ty + my) * 0.5, (tx + mx) * 0.5 + 12, (ty + my) * 0.5, sw=2.2))

    # Seated graceful Kitsune Fox Body centered in foreground
    s.append(smooth_poly([
        (244, 480), (356, 480), (382, 650), (344, 706), (256, 706), (218, 650)
    ], fill="white", sw=3.8))
    # Fluffy ruffled chest ruff & sacred neck bell
    s.append(smooth_poly([
        (252, 466), (232, 514), (264, 536), (300, 560), (336, 536), (368, 514), (348, 466)
    ], fill="white", sw=3.4))
    s.append(oval(300, 502, 16, 16, fill="white", sw=2.8))
    s.append(line(292, 504, 308, 504, sw=2.2))
    # Front slender legs & neat paws
    s.append(ribbon([(272, 544), (268, 686)], [14, 11], fill="white", sw=3.2))
    s.append(ribbon([(328, 544), (332, 686)], [14, 11], fill="white", sw=3.2))
    s.append(oval(266, 696, 18, 11, fill="white", sw=3.0))
    s.append(oval(334, 696, 18, 11, fill="white", sw=3.0))

    # Noble Fox Head with tall pointed ears & forehead spirit mark
    s.append(smooth_poly([
        (244, 412), (266, 376), (334, 376), (356, 412), (322, 466), (300, 480), (278, 466)
    ], fill="white", sw=3.8))
    # Tall fox ears
    s.append(poly([(252, 396), (222, 306), (284, 376)], fill="white", sw=3.4))
    s.append(poly([(252, 386), (236, 330), (274, 376)], fill="white", sw=2.2))
    s.append(poly([(348, 396), (378, 306), (316, 376)], fill="white", sw=3.4))
    s.append(poly([(348, 386), (364, 330), (326, 376)], fill="white", sw=2.2))
    # Forehead flame jewel & eyes
    s.append(poly([(300, 386), (308, 404), (300, 416), (292, 404)], fill="white", sw=2.2))
    mythic_eye(s, 274, 424, 12, 6, dir_x=1, sw=2.6)
    mythic_eye(s, 326, 424, 12, 6, dir_x=-1, sw=2.6)
    s.append(poly([(294, 460), (306, 460), (300, 468)], fill="#111111", sw=0))

    # Floating Fox-Fire Spirit Orbs (Kitsunebi)
    flame_plume(s, 174, 462, 174, 398, width=18, sw=2.6)
    flame_plume(s, 426, 462, 426, 398, width=18, sw=2.6)
    return s


def draw_52_teapot_tanuki():
    """52. Teapot Trickster Tanuki — joyful raccoon-dog perched on an iron chagama kettle."""
    s = []
    page_frame(s, "scroll")

    # Autumn maple leaves drifting in upper corners
    for lx, ly in ((104, 134), (496, 146), (118, 236), (484, 248)):
        s.append(poly(star_pts(lx, ly, 24, 10, 5, -18), fill="white", sw=2.4))
        s.append(line(lx, ly, lx, ly + 28, sw=2.0))

    # Wooden hearth stand & glowing embers base
    s.append(rrect(134, 652, 332, 44, 12, fill="white", sw=3.6))
    s.append(rrect(164, 696, 42, 36, 6, fill="white", sw=3.2))
    s.append(rrect(394, 696, 42, 36, 6, fill="white", sw=3.2))

    # Large Round Iron Chagama Teapot-Kettle (Bunbuku Chagama)
    s.append(oval(300, 520, 152, 132, fill="white", sw=4.2))
    # Decorative kettle band & hobnail texture dots
    s.append(arc(300, 514, 150, 34, 12, 156, sw=2.8))
    s.append(arc(300, 548, 144, 32, 14, 152, sw=2.6))
    for bx in range(184, 420, 38):
        s.append(oval(bx, 560, 7, 7, fill="white", sw=2.2))
    # Curved teapot spout on left
    s.append(ribbon([(158, 502), (104, 466), (78, 418)], [24, 16, 10], fill="white", sw=3.4))
    s.append(oval(78, 416, 12, 7, fill="white", sw=2.6))
    # Striped bushy Tanuki tail curving out the right side of the kettle!
    s.append(ribbon([(444, 530), (506, 496), (528, 426), (496, 374)], [22, 32, 28, 12], fill="white", sw=3.6))
    s.append(line(476, 474, 524, 488, sw=2.6))
    s.append(line(496, 426, 536, 434, sw=2.6))

    # Cheerful Tanuki torso emerging from the kettle rim
    s.append(oval(300, 412, 84, 50, fill="white", sw=3.6))
    s.append(smooth_poly([(228, 396), (242, 304), (358, 304), (372, 396)], fill="white", sw=3.6))
    # Traditional checkered belly apron sash
    s.append(oval(300, 372, 48, 32, fill="white", sw=2.8))

    # Arms: left holding a round sake flask (tokkuri), right holding a paper lantern pole
    s.append(ribbon([(236, 324), (176, 346), (146, 326)], [16, 14, 12], fill="white", sw=3.2))
    # Sake gourd flask
    s.append(oval(134, 356, 22, 26, fill="white", sw=3.0))
    s.append(oval(134, 314, 15, 16, fill="white", sw=2.8))
    s.append(rrect(126, 290, 16, 14, 4, fill="white", sw=2.4))

    s.append(ribbon([(364, 324), (424, 336), (452, 296)], [16, 14, 12], fill="white", sw=3.2))
    # Hanging glowing paper lantern (chochin)
    s.append(line(452, 296, 486, 256, sw=2.8))
    s.append(oval(486, 316, 30, 42, fill="white", sw=3.2))
    s.append(rrect(470, 268, 32, 10, 3, fill="white", sw=2.6))
    s.append(rrect(470, 356, 32, 10, 3, fill="white", sw=2.6))
    for ly in (296, 316, 336):
        s.append(line(458, ly, 514, ly, sw=2.0))

    # Tanuki Head with raccoon-dog eye masks & round ears
    s.append(oval(300, 258, 60, 52, fill="white", sw=3.8))
    s.append(oval(248, 218, 20, 20, fill="white", sw=3.2))
    s.append(oval(352, 218, 20, 20, fill="white", sw=3.2))
    # Eye mask patches
    s.append(rot_oval(274, 254, 22, 15, -14, fill="white", sw=2.6))
    s.append(rot_oval(326, 254, 22, 15, 14, fill="white", sw=2.6))
    s.append(oval(276, 254, 7, 7, fill="#111111", sw=0))
    s.append(oval(324, 254, 7, 7, fill="#111111", sw=0))
    s.append(oval(300, 276, 10, 7, fill="#111111", sw=0))
    s.append(arc(300, 286, 18, 10, 10, 160, sw=2.6))

    # Wide Conical Woven Sedge Straw Hat (Kasa) tilted jauntily on head
    s.append(smooth_poly([
        (164, 212), (300, 118), (436, 212), (382, 226), (300, 214), (218, 226)
    ], fill="white", sw=4.0))
    for rx in (208, 246, 284, 316, 354, 392):
        s.append(line(300, 126, rx, 214, sw=2.0))
    return s


def draw_53_mountain_tengu():
    """53. Mountain Crow Tengu — winged mountain spirit warrior with feathered fan on pine bough."""
    s = []
    page_frame(s, "corners")

    # Swirling Eastern mountain clouds
    cloud_scroll(s, 124, 134, 0.85, sw=2.6)
    cloud_scroll(s, 476, 144, 0.85, sw=2.6)

    # Gnarled Japanese Mountain Pine Bough across bottom
    s.append(ribbon([(46, 694), (216, 654), (394, 668), (554, 622)], [26, 22, 18, 12], fill="white", sw=3.8))
    # Layered pine needle fan clusters
    for px, py in ((98, 646), (162, 628), (452, 616), (512, 594)):
        s.append(smooth_poly([
            (px - 34, py + 12), (px - 22, py - 18), (px, py - 26), (px + 22, py - 18), (px + 34, py + 12)
        ], fill="white", sw=2.6))

    # Wide arched Raven-Crow Tengu Wings
    feathered_wing_fan(s, 258, 326, side=-1, span=214, lift=-92, primary=8, secondary=5, sw=3.0)
    feathered_wing_fan(s, 342, 326, side=1, span=214, lift=-92, primary=8, secondary=5, sw=3.0)

    # Traditional Yamabushi Warrior Robe & pleated Hakama trousers
    s.append(smooth_poly([
        (240, 312), (360, 312), (394, 486), (206, 486)
    ], fill="white", sw=3.8))
    # Wide Hakama trousers legs & high wooden geta sandals
    s.append(poly([(214, 486), (294, 486), (278, 624), (194, 624)], fill="white", sw=3.4))
    s.append(poly([(306, 486), (386, 486), (406, 624), (322, 624)], fill="white", sw=3.4))
    # High single-tooth Tengu geta sandals
    for gx in (236, 364):
        s.append(rrect(gx - 34, 624, 68, 14, 4, fill="white", sw=3.0))
        s.append(rrect(gx - 10, 638, 20, 26, 3, fill="white", sw=2.8))
    # Pom-pom yamabushi cord sash across chest
    for py in (354, 394, 434):
        s.append(oval(266, py, 14, 14, fill="white", sw=2.4))
        s.append(oval(334, py, 14, 14, fill="white", sw=2.4))
    s.append(rrect(226, 456, 148, 28, 6, fill="white", sw=3.2))

    # Right arm brandishing iconic 7-lobed Feathered Hauchiwa Fan
    s.append(ribbon([(356, 336), (424, 376), (456, 434)], [16, 14, 11], fill="white", sw=3.2))
    fx, fy = 466, 444
    s.append(line(fx - 12, fy - 12, fx + 36, fy + 64, sw=4.0))
    for k in range(7):
        ang = math.radians(-110 + k * 28)
        s.append(rot_oval(fx + math.cos(ang) * 44, fy + math.sin(ang) * 44, 36, 14, math.degrees(ang), fill="white", sw=2.6))
    s.append(oval(fx, fy, 20, 20, fill="white", sw=2.8))

    # Left arm holding sacred warrior staff (shakujo)
    s.append(ribbon([(244, 336), (176, 374), (154, 432)], [16, 14, 11], fill="white", sw=3.2))
    s.append(line(154, 264, 154, 646, sw=4.2))
    s.append(oval(154, 240, 26, 34, fill="white", sw=3.2))
    for ry in (224, 244, 262):
        s.append(oval(134, ry, 7, 7, fill="white", sw=2.2))
        s.append(oval(174, ry, 7, 7, fill="white", sw=2.2))

    # Iconic Fierce Tengu Head with long nose, bushy brows, beard & red-hat tokin cap
    s.append(oval(300, 248, 46, 52, fill="white", sw=3.8))
    # Tokin miniature pillbox cap + headband cord
    s.append(rrect(280, 174, 40, 28, 6, fill="white", sw=3.2))
    s.append(line(256, 218, 344, 218, sw=2.8))
    # Fierce furrowed brows & eyes
    s.append(poly([(260, 224), (294, 238), (288, 246), (258, 236)], fill="white", sw=2.6))
    s.append(poly([(340, 224), (306, 238), (312, 246), (342, 236)], fill="white", sw=2.6))
    mythic_eye(s, 278, 248, 12, 7, dir_x=1, sw=2.8)
    mythic_eye(s, 322, 248, 12, 7, dir_x=-1, sw=2.8)
    # Iconic prominent long Tengu nose
    s.append(smooth_poly([(292, 250), (308, 250), (314, 294), (300, 304), (286, 294)], fill="white", sw=3.2))
    # Pointed warrior beard
    s.append(poly([(272, 292), (300, 336), (328, 292)], fill="white", sw=2.8))
    return s


def draw_54_foo_lion():
    """54. Temple Guardian Foo Lion — majestic Imperial Shishi lion with paw on brocade orb."""
    s = []
    page_frame(s, "double")

    # Carved Temple Stone Plinth Pedestal at bottom
    s.append(rrect(74, 618, 452, 34, 6, fill="white", sw=3.8))
    s.append(rrect(94, 652, 412, 78, 6, fill="white", sw=3.6))
    s.append(rrect(126, 668, 348, 46, 4, fill="white", sw=2.6))
    for rx in (200, 300, 400):
        s.append(poly(reg_poly(rx, 691, 14, 4, 0), fill="white", sw=2.2))

    # Flame-tufted Lion Tail curling grandly behind back
    s.append(ribbon([(428, 474), (502, 412), (518, 308), (476, 236)], [22, 26, 22, 12], fill="white", sw=3.8))
    flame_plume(s, 478, 248, 458, 146, width=28, sw=3.0)
    flame_plume(s, 488, 266, 526, 198, width=20, sw=2.6)

    # Muscular Seated Foo Lion Body in bold three-quarter profile
    s.append(smooth_poly([
        (218, 348), (376, 332), (452, 434), (446, 574), (362, 616), (254, 608), (204, 474)
    ], fill="white", sw=4.2))
    # Hind muscular thigh & spiral hip motif
    s.append(oval(396, 514, 54, 66, fill="white", sw=3.4))
    s.append(oval(396, 504, 24, 24, fill="white", sw=2.4))
    # Supporting right front leg standing firm on plinth
    s.append(ribbon([(316, 424), (326, 536), (318, 604)], [28, 24, 22], fill="white", sw=3.6))
    s.append(smooth_poly([(278, 594), (354, 594), (360, 618), (274, 618)], fill="white", sw=3.4))

    # Ornate Embroidered Brocade Ball (Temari Orb) on left plinth
    bx, by = 164, 558
    s.append(oval(bx, by, 60, 60, fill="white", sw=3.8))
    s.append(arc(bx, by, 60, 26, 0, 180, sw=2.4))
    s.append(arc(bx, by, 60, 26, 180, 180, sw=2.4))
    s.append(arc(bx, by, 26, 60, 90, 180, sw=2.4))
    s.append(arc(bx, by, 26, 60, 270, 180, sw=2.4))
    s.append(poly(reg_poly(bx, by, 18, 4, 0), fill="white", sw=2.6))

    # Left Mighty Front Paw resting proudly atop the brocade orb
    s.append(ribbon([(232, 412), (194, 466), (178, 500)], [26, 22, 18], fill="white", sw=3.6))
    s.append(smooth_poly([(132, 492), (206, 492), (212, 520), (128, 520)], fill="white", sw=3.4))
    for cx in (148, 168, 188):
        s.append(line(cx, 500, cx, 520, sw=2.4))

    # Iconic Curly Spiral Mane Ringlets encircling head
    mane_ring = []
    for k in range(14):
        ang = math.radians(k * (360.0 / 14.0))
        mx = 258 + math.cos(ang) * 102
        my = 266 + math.sin(ang) * 102
        mane_ring.append((mx, my))
    for mx, my in mane_ring:
        s.append(oval(mx, my, 28, 28, fill="white", sw=3.2))
        s.append(arc(mx, my, 14, 14, 30, 250, sw=2.2))

    # Bold Roaring Imperial Lion Head
    s.append(smooth_poly([
        (178, 222), (214, 174), (306, 174), (336, 226), (326, 308), (260, 344), (190, 306)
    ], fill="white", sw=4.0))
    # Flared nose bridge & curling nostrils
    s.append(smooth_poly([(230, 248), (288, 248), (298, 276), (260, 286), (220, 276)], fill="white", sw=3.2))
    # Roaring open jaws & teeth
    s.append(smooth_poly([(212, 288), (306, 288), (294, 330), (224, 330)], fill="white", sw=3.2))
    for fx in (228, 252, 276):
        s.append(poly([(fx, 288), (fx + 7, 308), (fx + 14, 288)], fill="white", sw=2.2))
    # Wide fierce eyes & spiral brows
    mythic_eye(s, 224, 228, 18, 12, dir_x=1, sw=3.0)
    mythic_eye(s, 294, 228, 18, 12, dir_x=-1, sw=3.0)
    # Collar with hanging bell
    s.append(oval(266, 390, 20, 20, fill="white", sw=3.0))
    return s


def draw_55_waterfall_koi_dragon():
    """55. Waterfall Koi-to-Dragon — legendary carp leaping up the Dragon Gate waterfall."""
    s = []
    page_frame(s, "arch")

    # Twin rocky cliff walls flanking the cascading Dragon Gate waterfall
    s.append(poly([(44, 742), (44, 270), (146, 246), (174, 412), (144, 594), (186, 742)], fill="white", sw=3.6))
    s.append(poly([(556, 742), (556, 258), (452, 238), (424, 404), (458, 588), (416, 742)], fill="white", sw=3.6))
    # Cascading vertical waterfall ribbons between cliffs
    for wx in (194, 232, 272, 314, 354, 396):
        s.extend(open_curve([(wx, 246), (wx + (wx % 3 - 1) * 10, 444), (wx, 672)], sw=2.4, steps=4))

    # Ethereal Dragon Head & Clouds emerging above the summit gate!
    cloud_scroll(s, 174, 146, 0.9, sw=2.8)
    cloud_scroll(s, 428, 146, 0.9, sw=2.8)
    # Celestial Dragon Head peeking above the summit crest
    s.append(smooth_poly([
        (246, 134), (274, 88), (332, 88), (358, 136), (334, 174), (268, 174)
    ], fill="white", sw=3.4))
    s.append(ribbon([(274, 98), (242, 62), (218, 72)], [8, 5, 3], fill="white", sw=2.6))
    s.append(ribbon([(328, 98), (360, 62), (384, 72)], [8, 5, 3], fill="white", sw=2.6))
    mythic_eye(s, 282, 128, 11, 6, dir_x=1, sw=2.6)
    mythic_eye(s, 320, 128, 11, 6, dir_x=-1, sw=2.6)
    s.extend(open_curve([(256, 152), (202, 176), (170, 212)], sw=2.4))
    s.extend(open_curve([(346, 152), (400, 176), (432, 212)], sw=2.4))

    # Giant Armored Leaping Koi Carp curving dynamically up the center waterfall
    koi_spine = [(296, 234), (246, 328), (276, 444), (352, 540), (316, 636)]
    s.append(ribbon(koi_spine, [32, 58, 52, 36, 18], fill="white", sw=4.2))
    # Detailed overlapping koi scales across torso
    scale_arcs_in_oval(s, 276, 404, 46, 98, rows=7, sw=2.4)

    # Flowing translucent ribbon pectoral fins
    s.append(smooth_poly([(218, 344), (118, 374), (138, 446), (222, 412)], fill="white", sw=3.2))
    s.append(line(214, 364, 138, 396, sw=2.0))
    s.append(line(214, 386, 148, 422, sw=2.0))
    s.append(smooth_poly([(324, 356), (436, 388), (414, 458), (324, 424)], fill="white", sw=3.2))
    s.append(line(330, 376, 414, 408, sw=2.0))
    s.append(line(330, 398, 402, 434, sw=2.0))

    # Sweeping fan tail splashing out of foaming pool
    s.append(smooth_poly([
        (316, 620), (234, 678), (276, 712), (318, 668), (376, 716), (410, 674), (334, 616)
    ], fill="white", sw=3.6))
    s.append(line(316, 636, 266, 694, sw=2.0))
    s.append(line(326, 636, 376, 696, sw=2.0))

    # Koi head, crown plate, whiskers & fierce eyes
    s.append(oval(292, 256, 38, 42, fill="white", sw=3.8))
    mythic_eye(s, 274, 248, 9, 6, dir_x=-1, sw=2.5)
    mythic_eye(s, 312, 248, 9, 6, dir_x=1, sw=2.5)
    # Flowing carp barbels (whiskers)
    s.extend(open_curve([(262, 240), (208, 258), (184, 304)], sw=2.6))
    s.extend(open_curve([(322, 240), (376, 258), (400, 304)], sw=2.6))

    # Foaming splash waves & droplets at bottom
    _waves_strip(s, 686, amp=22, count=5, sw=3.6)
    for dx, dy, r in ((208, 566, 10), (402, 544, 12), (186, 624, 8), (424, 616, 9)):
        s.append(oval(dx, dy, r, r, fill="white", sw=2.2))
    return s


def draw_56_thunder_drum_raijin():
    """56. Thunder-Drum Raijin — storm deity framed by a circular halo of 8 taiko drums."""
    s = []
    page_frame(s, "clean")

    cx, cy = 300, 344
    # Connecting storm-ring cord holding 8 Taiko Thunder Drums
    s.append(oval(cx, cy, 198, 198, fill="none", sw=5.0))
    for k in range(8):
        ang = math.radians(-90 + k * 45)
        dx = cx + math.cos(ang) * 198
        dy = cy + math.sin(ang) * 198
        s.append(oval(dx, dy, 40, 40, fill="white", sw=3.6))
        s.append(oval(dx, dy, 30, 30, fill="white", sw=2.4))
        # Iconic triple-swirl Mitsudomoe drum emblem inside each drum
        for m in range(3):
            ma = math.radians(m * 120 + k * 15)
            s.append(oval(dx + math.cos(ma) * 12, dy + math.sin(ma) * 12, 7, 7, fill="white", sw=2.2))

    # Jagged crackling lightning bolts radiating downward from the thundercloud
    bolts = [
        [(136, 564), (104, 628), (138, 636), (92, 728), (168, 650), (138, 642), (164, 570)],
        [(300, 588), (274, 648), (306, 656), (284, 742), (336, 666), (306, 658), (326, 588)],
        [(464, 564), (438, 636), (468, 644), (440, 728), (508, 646), (476, 638), (492, 568)],
    ]
    for b in bolts:
        s.append(poly(b, fill="white", sw=3.2))

    # Swirling Storm Cloud Throne under Raijin's feet
    cloud_scroll(s, 186, 558, 1.35, sw=3.4)
    cloud_scroll(s, 414, 558, 1.35, sw=3.4)
    cloud_scroll(s, 300, 578, 1.45, sw=3.6)

    # Billowing silk celestial scarf arcing over Raijin's shoulders
    s.append(ribbon([(186, 444), (162, 314), (222, 224), (378, 224), (438, 314), (414, 444)], [12, 16, 14, 14, 16, 12], fill="white", sw=3.0))

    # Muscular Storm Deity torso & tiger-skin waistcloth
    s.append(smooth_poly([(244, 316), (356, 316), (344, 446), (256, 446)], fill="white", sw=3.8))
    s.append(smooth_poly([(242, 434), (358, 434), (378, 514), (222, 514)], fill="white", sw=3.6))
    # Tiger stripes on waistcloth
    for sx in (254, 286, 318, 344):
        s.append(line(sx, 444, sx + 10, 502, sw=2.4))

    # Dynamic raised arms clutching twin taiko drumsticks
    s.append(ribbon([(246, 336), (186, 344), (176, 282)], [16, 14, 11], fill="white", sw=3.4))
    s.append(ribbon([(354, 336), (414, 344), (424, 282)], [16, 14, 11], fill="white", sw=3.4))
    # Twin drumsticks
    s.append(ribbon([(174, 286), (138, 214)], [6, 8], fill="white", sw=3.0))
    s.append(ribbon([(426, 286), (462, 214)], [6, 8], fill="white", sw=3.0))

    # Fierce Horned Raijin Head with spiky flame-hair
    s.append(oval(300, 274, 44, 46, fill="white", sw=3.8))
    # Twin curved demon horns
    s.append(poly([(272, 238), (254, 192), (288, 232)], fill="white", sw=3.0))
    s.append(poly([(328, 238), (346, 192), (312, 232)], fill="white", sw=3.0))
    # Spiky hair crown
    s.append(poly([(258, 246), (274, 210), (300, 224), (326, 210), (342, 246)], fill="white", sw=2.8))
    mythic_eye(s, 282, 268, 12, 8, dir_x=1, sw=2.8)
    mythic_eye(s, 318, 268, 12, 8, dir_x=-1, sw=2.8)
    s.append(smooth_poly([(276, 294), (324, 294), (316, 312), (284, 312)], fill="white", sw=2.8))
    return s


def draw_57_dream_eater_baku():
    """57. Dream-Eater Tapir Baku — whimsical dream spirit inhaling swirling star-cloud ribbons."""
    s = []
    page_frame(s, "scroll")

    # Swirling Dream-Mist Ribbon curving from upper-right sky into Baku's curved trunk!
    s.append(ribbon([(526, 134), (426, 112), (336, 174), (242, 166), (146, 236), (108, 336)], [28, 36, 26, 22, 16, 8], fill="white", sw=3.2))
    # Tiny moons, stars, and dream bubbles inside the dream stream
    s.append(crescent_moon_poly(464, 148, 26, sw=2.6))
    for sx, sy, sr in ((384, 138, 16), (296, 164, 14), (210, 184, 12), (496, 226, 15)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.44, 5, -18), fill="white", sw=2.4))
    for bx, by, r in ((342, 126, 14), (254, 122, 11), (164, 176, 13), (424, 214, 10)):
        s.append(oval(bx, by, r, r, fill="white", sw=2.2))

    # Striped Tiger-Legged Baku Body facing left on a celestial cloud floor
    cloud_scroll(s, 186, 686, 1.3, sw=3.2)
    cloud_scroll(s, 414, 686, 1.3, sw=3.2)
    cloud_scroll(s, 300, 700, 1.4, sw=3.4)

    # Tufted ox tail curling at right
    s.append(ribbon([(474, 466), (528, 434), (536, 368)], [10, 8, 6], fill="white", sw=3.2))
    s.append(smooth_poly([(520, 370), (546, 314), (554, 368), (534, 384)], fill="white", sw=2.8))

    # Four sturdy tiger-striped legs & claws
    for lx, ly_top in ((222, 536), (284, 550), (382, 548), (446, 536)):
        s.append(ribbon([(lx, ly_top), (lx - 6, 654)], [24, 18], fill="white", sw=3.6))
        s.append(oval(lx - 10, 662, 24, 13, fill="white", sw=3.2))
        s.append(line(lx - 16, 594, lx + 12, 588, sw=2.4))
        s.append(line(lx - 16, 622, lx + 10, 616, sw=2.4))

    # Plump Tapir Torso
    s.append(smooth_poly([
        (178, 416), (274, 344), (428, 354), (496, 444), (476, 552), (344, 574), (206, 548)
    ], fill="white", sw=4.2))

    # Ornate embroidered Dream-Keeper Saddle Blanket across back
    s.append(smooth_poly([
        (274, 350), (412, 356), (434, 488), (346, 514), (254, 486)
    ], fill="white", sw=3.4))
    s.append(smooth_poly([
        (292, 370), (394, 374), (410, 468), (346, 490), (276, 466)
    ], fill="white", sw=2.4))
    s.append(poly(star_pts(344, 428, 32, 14, 8, 0), fill="white", sw=2.4))
    # Fluffy cloud-tuft mane along neck & shoulders
    for mx, my in ((216, 362), (242, 344), (274, 336)):
        s.append(oval(mx, my, 22, 18, fill="white", sw=2.8))

    # Expressive Baku Head with Bear Ears & Curved Elephant-Tapir Trunk
    s.append(smooth_poly([
        (124, 366), (156, 314), (224, 322), (244, 386), (212, 448), (146, 434)
    ], fill="white", sw=3.8))
    # Rounded bear ears
    s.append(oval(172, 312, 18, 18, fill="white", sw=3.2))
    s.append(oval(214, 318, 18, 18, fill="white", sw=3.2))
    # Curved inhaling trunk curling upward toward dream stream
    s.append(ribbon([(138, 386), (86, 382), (68, 336), (98, 312)], [22, 16, 12, 9], fill="white", sw=3.6))
    s.append(line(98, 362, 108, 384, sw=2.2))
    s.append(line(82, 344, 96, 358, sw=2.2))
    # Gentle tusks & smiling sleepy eye
    s.append(poly([(144, 424), (118, 446), (158, 436)], fill="white", sw=2.6))
    mythic_eye(s, 178, 366, 13, 8, dir_x=-1, sw=2.8)
    return s


def draw_58_lily_pond_kappa():
    """58. Lily-Pond Kappa — Japanese river sprite with water-dish head & cucumber on lily pad."""
    s = []
    page_frame(s, "clean")

    # Blooming lotus flowers & reeds framing background pond
    for rx in (84, 114, 488, 518):
        s.append(ribbon([(rx, 588), (rx + (8 if rx < 300 else -8), 320)], [6, 3], fill="white", sw=2.6))
        s.append(rot_oval(rx + (6 if rx < 300 else -6), 286, 28, 10, 90, fill="white", sw=2.8))
    lotus_blossom(s, 124, 506, 0.92, sw=2.8)
    lotus_blossom(s, 478, 494, 0.92, sw=2.8)

    # Pond ripple rings across bottom water
    s.append(oval(300, 620, 246, 94, fill="white", sw=3.2))
    s.append(oval(300, 624, 214, 78, fill="white", sw=2.4))

    # Giant Veined Lotus Lily Pad supporting the seated Kappa
    s.append(smooth_poly([
        (114, 608), (146, 548), (274, 526), (434, 542), (488, 602),
        (434, 668), (316, 680), (300, 622), (274, 678), (156, 662)
    ], fill="white", sw=3.8))
    for ang_deg in (-150, -110, -70, -30, 15, 165):
        rad = math.radians(ang_deg)
        s.append(line(300, 606, 300 + math.cos(rad) * 158, 606 + math.sin(rad) * 56, sw=2.0))

    # Iconic Diamond-Patterned Turtle Shell peeking behind Kappa's shoulders
    s.append(oval(300, 444, 114, 126, fill="white", sw=4.0))
    s.append(oval(300, 444, 92, 102, fill="white", sw=2.8))
    for sy in (392, 444, 496):
        s.append(line(214, sy, 386, sy, sw=2.2))

    # Seated frog-like Kappa Torso & webbed cross-legged feet
    s.append(smooth_poly([(230, 386), (370, 386), (392, 546), (208, 546)], fill="white", sw=3.8))
    s.append(oval(300, 478, 56, 58, fill="white", sw=2.8))
    # Crossed legs & webbed feet
    s.append(rot_oval(222, 564, 54, 24, 18, fill="white", sw=3.4))
    s.append(rot_oval(378, 564, 54, 24, -18, fill="white", sw=3.4))
    s.append(poly([(164, 566), (138, 594), (168, 598), (192, 578)], fill="white", sw=2.8))
    s.append(poly([(436, 566), (462, 594), (432, 598), (408, 578)], fill="white", sw=2.8))

    # Arms clutching a crisp bumpy Japanese Cucumber across belly!
    s.append(ribbon([(236, 408), (196, 466), (236, 496)], [16, 14, 12], fill="white", sw=3.2))
    s.append(ribbon([(364, 408), (404, 466), (364, 496)], [16, 14, 12], fill="white", sw=3.2))
    # Cucumber held horizontally
    s.append(rot_oval(300, 496, 76, 20, -8, fill="white", sw=3.4))
    for cx in (254, 278, 302, 326, 346):
        s.append(oval(cx, 496 - (cx - 300) * 0.12, 4.5, 4.5, fill="white", sw=2.0))

    # Kappa Head with unmistakable Water-Dish (Sara) & Bobbed Hair Fringe
    s.append(oval(300, 294, 72, 64, fill="white", sw=4.0))
    # Bobbed hair fringe all around the water-dish rim
    for k in range(11):
        hx = 224 + k * 15.2
        s.append(poly([(hx - 8, 250), (hx, 282), (hx + 9, 250)], fill="white", sw=2.6))
    # Smooth oval water-filled dish (Sara) on crown + splash droplets
    s.append(oval(300, 236, 58, 22, fill="white", sw=3.8))
    s.append(oval(300, 236, 42, 13, fill="white", sw=2.4))
    for dx, dy, r in ((276, 184, 7), (304, 168, 9), (332, 188, 6)):
        s.append(oval(dx, dy, r, r, fill="white", sw=2.2))

    # Wide cheerful eyes & protruding turtle-bird beak
    s.append(oval(270, 304, 14, 14, fill="white", sw=2.8))
    s.append(oval(272, 304, 6, 6, fill="#111111", sw=0))
    s.append(oval(330, 304, 14, 14, fill="white", sw=2.8))
    s.append(oval(328, 304, 6, 6, fill="#111111", sw=0))
    # Beaked grin
    s.append(smooth_poly([(276, 326), (300, 314), (324, 326), (300, 348)], fill="white", sw=3.2))
    s.append(line(278, 328, 322, 328, sw=2.2))
    return s


def draw_59_origami_crane_spirit():
    """59. Origami Crane Spirit — geometric faceted celestial crane soaring past full moon."""
    s = []
    page_frame(s, "medallion")

    # Giant radiant Full Moon behind the soaring crane
    s.append(oval(312, 336, 178, 178, fill="white", sw=3.4))
    s.append(oval(312, 336, 158, 158, fill="none", sw=1.8))

    # Gnarled Plum Blossom Bough entering from bottom-left corner
    s.append(ribbon([(48, 712), (168, 646), (288, 622), (376, 578)], [16, 12, 8, 4], fill="white", sw=3.2))
    for bx, by, r in ((124, 624, 20), (206, 654, 18), (274, 596, 22), (348, 566, 16)):
        for k in range(5):
            ang = math.radians(k * 72 - 18)
            s.append(oval(bx + math.cos(ang) * (r * 0.65), by + math.sin(ang) * (r * 0.65), r * 0.48, r * 0.48, fill="white", sw=2.2))
        s.append(oval(bx, by, r * 0.34, r * 0.34, fill="white", sw=2.0))

    # Ethereal flowing silk spirit banners trailing behind the origami crane
    s.append(ribbon([(334, 412), (434, 488), (528, 474)], [10, 14, 5], fill="white", sw=2.6))
    s.append(ribbon([(316, 434), (404, 548), (496, 594)], [10, 13, 5], fill="white", sw=2.6))

    # Monumental Geometric Origami Crane Spirit soaring diagonally up-left
    # Back Far Wing (faceted origami triangles)
    s.append(poly([(284, 344), (356, 124), (484, 246), (344, 366)], fill="white", sw=3.8))
    s.append(line(356, 124, 344, 366, sw=2.4))
    s.append(line(284, 344, 484, 246, sw=2.2))

    # Central Diamond Folded Body
    s.append(poly([(224, 376), (308, 326), (386, 386), (304, 456)], fill="white", sw=4.0))
    s.append(line(224, 376, 386, 386, sw=2.4))
    s.append(line(308, 326, 304, 456, sw=2.4))

    # Long Angular Origami Neck & Pointed Beak Head
    s.append(poly([(236, 378), (146, 224), (178, 212), (274, 348)], fill="white", sw=3.8))
    s.append(poly([(146, 224), (78, 246), (168, 250), (178, 212)], fill="white", sw=3.6))
    s.append(oval(146, 232, 5, 5, fill="#111111", sw=0))

    # Tall Angular Origami Tail Spike
    s.append(poly([(364, 374), (506, 266), (486, 336), (376, 404)], fill="white", sw=3.6))
    s.append(line(364, 374, 486, 336, sw=2.2))

    # Foreground Sweeping Geometric Near Wing (multi-faceted prism folds)
    s.append(poly([(264, 386), (112, 474), (242, 566), (346, 424)], fill="white", sw=4.0))
    s.append(line(264, 386, 242, 566, sw=2.6))
    s.append(line(112, 474, 346, 424, sw=2.4))
    s.append(line(188, 430, 294, 496, sw=2.0))

    # 3 Mini Senbazuru Paper Cranes floating harmoniously around the sky
    for mx, my, sc in ((128, 128, 0.42), (486, 134, 0.38), (474, 676, 0.44)):
        s.append(poly([(mx - 44 * sc, my), (mx, my - 38 * sc), (mx + 44 * sc, my), (mx, my + 24 * sc)], fill="white", sw=2.4))
        s.append(poly([(mx - 14 * sc, my), (mx - 64 * sc, my - 26 * sc), (mx - 24 * sc, my + 12 * sc)], fill="white", sw=2.2))
        s.append(poly([(mx + 14 * sc, my), (mx + 64 * sc, my - 28 * sc), (mx + 24 * sc, my + 10 * sc)], fill="white", sw=2.2))
    return s


def draw_60_lunar_jade_rabbit():
    """60. Lunar Moon Jade Rabbit — folklore moon rabbit pounding elixir mortar in lunar halo."""
    s = []
    page_frame(s, "double")

    # Radiant Full-Moon Halo Medallion & Swirling Celestial Clouds
    s.append(oval(300, 384, 236, 236, fill="white", sw=3.8))
    s.append(oval(300, 384, 214, 214, fill="none", sw=2.2))
    cloud_scroll(s, 128, 632, 1.05, sw=3.0)
    cloud_scroll(s, 472, 632, 1.05, sw=3.0)
    cloud_scroll(s, 300, 678, 1.35, sw=3.4)

    # Hanging Osmanthus Blossom Branches framing top corners
    s.extend(open_curve([(48, 108), (124, 124), (194, 158)], sw=3.0))
    s.extend(open_curve([(552, 108), (476, 124), (406, 158)], sw=3.0))
    for fx, fy in ((92, 126), (144, 146), (186, 166), (508, 126), (456, 146), (414, 166)):
        s.append(poly(star_pts(fx, fy, 15, 7, 5, 0), fill="white", sw=2.2))

    # Ornate Carved Stone Elixir Mortar (Usu) resting on lower-left moon terrace
    mx, my = 204, 526
    s.append(smooth_poly([
        (mx - 68, my - 46), (mx + 68, my - 46), (mx + 56, my + 62), (mx - 56, my + 62)
    ], fill="white", sw=3.8))
    s.append(oval(mx, my - 46, 68, 18, fill="white", sw=3.4))
    s.append(rrect(mx - 64, my + 58, 128, 22, 6, fill="white", sw=3.4))
    # Carved cloud-band ornament on mortar
    s.append(line(mx - 62, my - 6, mx + 62, my - 6, sw=2.4))
    s.append(line(mx - 58, my + 28, mx + 58, my + 28, sw=2.4))
    for cx in (mx - 34, mx, mx + 34):
        s.append(oval(cx, my + 11, 10, 10, fill="white", sw=2.2))

    # Glowing Elixir Steam & Sparkles rising out of the mortar
    s.extend(open_curve([(mx - 14, my - 62), (mx - 36, my - 116), (mx - 10, my - 174)], sw=2.4))
    s.extend(open_curve([(mx + 14, my - 66), (mx + 34, my - 120), (mx + 12, my - 184)], sw=2.4))
    for sx, sy, sr in ((174, 304, 14), (218, 256, 11), (144, 366, 10)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 4, 0), fill="white", sw=2.2))

    # Wooden Elixir Pestle / Mallet held firmly by the Jade Rabbit
    s.append(ribbon([(204, 480), (274, 366), (314, 304)], [14, 10, 12], fill="white", sw=3.4))
    s.append(rot_oval(204, 476, 22, 14, -22, fill="white", sw=3.0))

    # Folklore Jade Rabbit standing upright on hind legs on right side
    # Fluffy round cottontail
    s.append(oval(456, 526, 32, 30, fill="white", sw=3.4))
    # Hind legs & long feet
    s.append(rot_oval(388, 548, 44, 52, -10, fill="white", sw=3.6))
    s.append(oval(364, 594, 46, 18, fill="white", sw=3.6))
    # Upright Rabbit Torso + flowing celestial jade ribbon scarf
    s.append(smooth_poly([
        (338, 354), (424, 364), (448, 514), (376, 562), (318, 506)
    ], fill="white", sw=4.0))
    s.append(ribbon([(416, 386), (484, 356), (512, 412), (476, 466)], [10, 12, 10, 5], fill="white", sw=2.6))
    # Decorative jade crescent chest medallion
    s.append(crescent_moon_poly(366, 424, 18, sw=2.4))

    # Forepaws gripping the wooden pestle
    s.append(ribbon([(344, 388), (294, 396), (264, 380)], [16, 14, 12], fill="white", sw=3.2))
    s.append(ribbon([(364, 416), (314, 424), (274, 404)], [16, 14, 12], fill="white", sw=3.2))

    # Graceful Jade Rabbit Head & Long Swept Ears
    s.append(oval(366, 304, 50, 44, fill="white", sw=3.8))
    # Long upright graceful rabbit ears
    s.append(rot_oval(358, 206, 22, 68, -14, fill="white", sw=3.6))
    s.append(rot_oval(358, 212, 10, 44, -14, fill="white", sw=2.2))
    s.append(rot_oval(404, 214, 22, 66, 14, fill="white", sw=3.6))
    s.append(rot_oval(404, 220, 10, 42, 14, fill="white", sw=2.2))
    # Kind expressive eye, twitching nose & smile
    mythic_eye(s, 344, 296, 12, 8, dir_x=-1, sw=2.8)
    s.append(oval(322, 314, 7, 5, fill="#111111", sw=0))
    s.append(arc(332, 326, 12, 7, 15, 145, sw=2.4))
    return s


# =============================================================================
# PART 3 EXPORT (EXACTLY 20 UNIQUE BESPOKE DRAWINGS: 41–60)
# =============================================================================

PART_3_ITEMS = [
    ("Sunken Ship Kraken", "Ocean Legends", draw_41_sunken_ship_kraken),
    ("Six-Headed Reef Scylla", "Ocean Legends", draw_42_reef_scylla),
    ("Trident Mermaid Queen", "Ocean Legends", draw_43_trident_mermaid_queen),
    ("World Serpent Jormungandr", "Ocean Legends", draw_44_jormungandr),
    ("Rocky Selkie Maiden", "Ocean Legends", draw_45_rocky_selkie),
    ("Leviathan Whale-Dragon", "Ocean Legends", draw_46_leviathan_whale_dragon),
    ("Whirlpool Charybdis", "Ocean Legends", draw_47_whirlpool_charybdis),
    ("Jagged-Spire Siren", "Ocean Legends", draw_48_jagged_spire_siren),
    ("Giant Nautilus Titan", "Ocean Legends", draw_49_giant_nautilus_titan),
    ("Abyssal Lantern-Angler", "Ocean Legends", draw_50_abyssal_lantern_angler),
    ("Torii-Gate Nine-Tail Kitsune", "Asian Folklore", draw_51_torii_kitsune),
    ("Teapot Trickster Tanuki", "Asian Folklore", draw_52_teapot_tanuki),
    ("Mountain Crow Tengu", "Asian Folklore", draw_53_mountain_tengu),
    ("Temple Guardian Foo Lion", "Asian Folklore", draw_54_foo_lion),
    ("Waterfall Koi-to-Dragon", "Asian Folklore", draw_55_waterfall_koi_dragon),
    ("Thunder-Drum Raijin", "Asian Folklore", draw_56_thunder_drum_raijin),
    ("Dream-Eater Tapir Baku", "Asian Folklore", draw_57_dream_eater_baku),
    ("Lily-Pond Kappa", "Asian Folklore", draw_58_lily_pond_kappa),
    ("Origami Crane Spirit", "Asian Folklore", draw_59_origami_crane_spirit),
    ("Lunar Moon Jade Rabbit", "Asian Folklore", draw_60_lunar_jade_rabbit),
]
