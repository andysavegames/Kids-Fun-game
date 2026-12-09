#!/usr/bin/env python3
"""
Medium Bundle 15: World Cultures & Global Traditions
PART 1A (Drawings 1–25 of 100):
  - 1–10: South Asian Heritage
  - 11–20: East Asian Traditions
  - 21–25: African Crafts & Heritage (First 5)

Bold Medium-level outlines, distinct iconic cultural silhouettes, generous flood-fillable
zones, and strictly bounded inside x=44..556, y=44..756.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
    arc,
    crescent_moon_poly,
    line,
    open_curve,
    oval,
    poly,
    reg_poly,
    rot_oval,
    rrect,
    smooth_poly,
    star_pts,
)


def pt(cx, cy, r, deg):
    rad = math.radians(deg)
    return (cx + r * math.cos(rad), cy + r * math.sin(rad))


def page_frame(s, style=0):
    s.append(rrect(22, 22, 556, 756, 18, fill="white", sw=4.2))
    if style == 1:
        s.append(rrect(36, 36, 528, 728, 12, fill="none", sw=2.2))
    elif style == 2:
        for cx, cy in ((54, 54), (546, 54), (54, 746), (546, 746)):
            s.append(oval(cx, cy, 10, 10, fill="white", sw=2.2))
    elif style == 3:
        for cx, cy in ((56, 56), (544, 56), (56, 744), (544, 744)):
            s.append(poly(reg_poly(cx, cy, 12, 4, 0), fill="white", sw=2.2))


def lotus_petal(cx, cy, r_in, r_out, deg, spread, sw=2.6):
    p0 = pt(cx, cy, r_in, deg)
    p1 = pt(cx, cy, r_in + (r_out - r_in) * 0.55, deg - spread)
    p2 = pt(cx, cy, r_out, deg)
    p3 = pt(cx, cy, r_in + (r_out - r_in) * 0.55, deg + spread)
    return poly([p0, p1, p2, p3], fill="white", sw=sw)


def flower_blossom(s, cx, cy, r_petal, count=6, r_center=10, sw=2.6):
    for i in range(count):
        ang = i * (360.0 / count) - 90
        px, py = pt(cx, cy, r_petal * 0.72, ang)
        s.append(rot_oval(px, py, r_petal * 0.62, r_petal * 0.36, ang, fill="white", sw=sw))
    s.append(oval(cx, cy, r_center, r_center, fill="white", sw=sw))


# === SOUTH ASIAN HERITAGE (1–10) ===

def draw_01_diwali_standing_lamp():
    """Diwali Brass Oil Lamp & Flame — standing Kuthuvilakku oil lamp."""
    s = []
    page_frame(s, style=1)
    for r in (110, 142):
        for i in range(9):
            a0 = 195 + i * 18
            p0 = pt(300, 178, r - 10, a0)
            p1 = pt(300, 178, r + 10, a0)
            s.append(line(p0[0], p0[1], p1[0], p1[1], sw=2.4))
    # Tiered circular pedestal
    s.append(poly([(150, 710), (450, 710), (430, 680), (170, 680)], fill="white", sw=3.8))
    s.append(poly([(180, 680), (420, 680), (398, 650), (202, 650)], fill="white", sw=3.6))
    for i in range(7):
        bx = 204 + i * 32
        s.append(poly([(bx - 16, 650), (bx, 628), (bx + 16, 650)], fill="white", sw=2.6))
    s.append(rrect(236, 614, 128, 22, 10, fill="white", sw=3.4))
    # Turned baluster brass pillar
    s.append(poly([(276, 614), (324, 614), (314, 518), (286, 518)], fill="white", sw=3.6))
    s.append(oval(300, 566, 36, 20, fill="white", sw=3.2))
    s.append(rrect(260, 500, 80, 20, 10, fill="white", sw=3.4))
    s.append(poly([(284, 500), (316, 500), (312, 396), (288, 396)], fill="white", sw=3.6))
    s.append(oval(300, 448, 34, 22, fill="white", sw=3.2))
    s.append(oval(300, 448, 16, 10, fill="white", sw=2.2))
    # Deep fluted oil basin
    s.append(poly([(140, 340), (460, 340), (426, 386), (370, 404), (230, 404), (174, 386)], fill="white", sw=3.8))
    s.append(rrect(152, 326, 296, 18, 8, fill="white", sw=3.4))
    for bx in (198, 248, 300, 352, 402):
        s.append(oval(bx, 370, 14, 18, fill="white", sw=2.4))
    # Side pointed oil spouts + twin side flames
    for sign in (-1, 1):
        sx = 300 + sign * 150
        s.append(poly([(sx, 328), (sx + sign * 48, 314), (sx + sign * 28, 344), (sx - sign * 8, 346)], fill="white", sw=3.4))
        fx = sx + sign * 44
        s.append(smooth_poly([(fx, 314), (fx - 18, 286), (fx, 240), (fx + 18, 286)], fill="white", sw=3.2))
        s.append(smooth_poly([(fx, 306), (fx - 8, 286), (fx, 262), (fx + 8, 286)], fill="white", sw=2.2))
    # Finial crown & grand central Diwali flame
    s.append(poly([(272, 326), (328, 326), (316, 256), (284, 256)], fill="white", sw=3.4))
    s.append(oval(300, 290, 26, 16, fill="white", sw=2.6))
    s.append(oval(300, 224, 34, 36, fill="white", sw=3.4))
    s.append(oval(300, 224, 18, 20, fill="white", sw=2.4))
    s.append(smooth_poly([(300, 204), (266, 164), (300, 86), (334, 164)], fill="white", sw=3.8))
    s.append(smooth_poly([(300, 192), (282, 164), (300, 120), (318, 164)], fill="white", sw=2.4))
    flower_blossom(s, 114, 666, 26, count=6, r_center=9, sw=2.6)
    flower_blossom(s, 486, 666, 26, count=6, r_center=9, sw=2.6)
    return s


def draw_02_festival_temple_elephant():
    """Festival Decorated Temple Elephant — caparisoned ceremonial elephant with umbrella."""
    s = []
    page_frame(s, style=2)
    s.append(rrect(58, 662, 484, 42, 10, fill="white", sw=3.6))
    for i in range(9):
        gx = 88 + i * 53
        s.append(poly([(gx - 14, 683), (gx, 668), (gx + 14, 683), (gx, 698)], fill="white", sw=2.2))
    s.extend(open_curve([(60, 96), (180, 134), (300, 92), (420, 134), (540, 96)], sw=3.2))
    for fx, fy in ((120, 126), (180, 144), (240, 124), (360, 124), (420, 144), (480, 126)):
        s.append(oval(fx, fy, 11, 14, fill="white", sw=2.4))
    # Ceremonial royal umbrella (chatri)
    s.append(rrect(288, 194, 14, 124, 5, fill="white", sw=3.2))
    s.append(smooth_poly([(194, 214), (242, 166), (295, 150), (348, 166), (396, 214)], fill="white", sw=3.8))
    s.append(oval(295, 140, 11, 11, fill="white", sw=3.0))
    for ux in (214, 246, 278, 312, 344, 376):
        s.append(oval(ux, 222, 14, 9, fill="white", sw=2.4))
        s.append(line(295, 156, ux, 212, sw=2.0))
    # Rear legs & tail
    s.append(rrect(210, 520, 58, 144, 14, fill="white", sw=3.8))
    s.append(rrect(356, 520, 58, 144, 14, fill="white", sw=3.8))
    s.extend(open_curve([(446, 444), (492, 488), (484, 558)], sw=4.0))
    s.append(smooth_poly([(484, 552), (468, 586), (488, 606), (506, 584)], fill="white", sw=3.0))
    # Main body
    s.append(smooth_poly([
        (166, 386), (222, 336), (346, 334), (434, 372),
        (456, 446), (442, 536), (360, 556), (210, 556), (160, 492)
    ], fill="white", sw=4.2))
    # Front legs with anklets
    for lx in (176, 392):
        s.append(rrect(lx, 514, 62, 150, 16, fill="white", sw=4.0))
        s.append(rrect(lx - 4, 604, 70, 18, 8, fill="white", sw=2.8))
        for nx in (lx + 12, lx + 30, lx + 48):
            s.append(oval(nx, 654, 8, 9, fill="white", sw=2.4))
    # Ornate saddle blanket (jhul)
    s.append(poly([(216, 338), (404, 344), (416, 502), (370, 522), (312, 502), (258, 522), (212, 498)], fill="white", sw=3.6))
    s.append(rrect(236, 362, 156, 114, 12, fill="white", sw=2.8))
    flower_blossom(s, 314, 418, 34, count=8, r_center=12, sw=2.4)
    for tx in (228, 258, 288, 318, 348, 378, 404):
        s.append(oval(tx, 528, 7, 10, fill="white", sw=2.2))
    s.append(rrect(240, 294, 124, 48, 12, fill="white", sw=3.6))
    s.append(rrect(254, 272, 96, 26, 12, fill="white", sw=3.0))
    # Head, curled trunk, Nettipattam gold crown-plate, tusk & ear
    s.append(smooth_poly([(124, 346), (174, 314), (228, 338), (234, 418), (194, 464), (144, 466), (112, 424)], fill="white", sw=4.2))
    s.append(smooth_poly([
        (126, 424), (104, 482), (82, 540), (96, 594),
        (134, 600), (148, 566), (124, 558), (116, 524), (144, 466)
    ], fill="white", sw=4.0))
    s.append(smooth_poly([(132, 330), (168, 326), (166, 418), (142, 434), (120, 408)], fill="white", sw=3.0))
    for fy in (350, 376, 402):
        s.append(oval(144, fy, 10, 7, fill="white", sw=2.2))
    s.append(smooth_poly([(136, 444), (84, 456), (92, 474), (150, 462)], fill="white", sw=3.2))
    s.append(oval(172, 386, 11, 13, fill="white", sw=3.0))
    s.append(oval(170, 386, 5, 6, fill="black", sw=1.5))
    s.append(smooth_poly([(198, 348), (254, 336), (274, 404), (250, 468), (206, 452)], fill="white", sw=3.8))
    s.append(smooth_poly([(214, 368), (246, 364), (256, 406), (240, 442), (218, 434)], fill="white", sw=2.4))
    return s


def draw_03_sacred_kalash_pot():
    """Sacred Coconut Kalash Pot — festive brass pot topped with mango leaves & coconut."""
    s = []
    page_frame(s, style=3)
    s.append(poly([(96, 650), (504, 650), (464, 694), (136, 694)], fill="white", sw=4.0))
    s.append(rrect(86, 634, 428, 22, 10, fill="white", sw=3.6))
    for rx in range(136, 470, 42):
        s.append(oval(rx, 672, 11, 11, fill="white", sw=2.4))
    # Five fanning mango leaves
    for ang in (-62, -32, 0, 32, 62):
        p0 = pt(300, 330, 12, ang - 90)
        p1 = pt(300, 330, 120, ang - 90 - 15)
        p2 = pt(300, 330, 212, ang - 90)
        p3 = pt(300, 330, 120, ang - 90 + 15)
        s.append(smooth_poly([p0, p1, p2, p3], fill="white", sw=3.6))
        p_mid = pt(300, 330, 182, ang - 90)
        s.append(line(p0[0], p0[1], p_mid[0], p_mid[1], sw=2.2))
    # Husked coconut nestled in mouth
    s.append(oval(300, 286, 78, 86, fill="white", sw=4.0))
    s.extend(open_curve([(256, 222), (246, 286), (262, 344)], sw=2.2))
    s.extend(open_curve([(344, 222), (354, 286), (338, 344)], sw=2.2))
    s.append(smooth_poly([(300, 240), (288, 276), (300, 314), (312, 276)], fill="white", sw=2.8))
    s.append(oval(300, 276, 8, 8, fill="white", sw=2.2))
    # Flared neck & sacred thread
    s.append(rrect(210, 336, 180, 28, 12, fill="white", sw=3.8))
    s.append(poly([(228, 364), (372, 364), (358, 404), (242, 404)], fill="white", sw=3.6))
    s.append(rrect(236, 384, 128, 16, 6, fill="white", sw=2.8))
    s.append(line(354, 392, 402, 434, sw=3.0))
    s.append(oval(406, 444, 11, 14, fill="white", sw=2.6))
    # Hammered brass Kalash belly
    s.append(oval(300, 514, 148, 128, fill="white", sw=4.2))
    for i in range(9):
        bx = 180 + i * 30
        s.append(poly([(bx - 15, 426), (bx, 456), (bx + 15, 426)], fill="white", sw=2.4))
    s.append(rrect(158, 496, 284, 52, 10, fill="white", sw=3.2))
    for i in range(6):
        dx = 188 + i * 44
        s.append(poly([(dx - 16, 522), (dx, 504), (dx + 16, 522), (dx, 540)], fill="white", sw=2.4))
    for i in range(7):
        bx = 204 + i * 32
        s.append(poly([(bx - 16, 600), (bx, 566), (bx + 16, 600)], fill="white", sw=2.4))
    # Twin miniature clay diyas on tray
    for sx in (132, 468):
        s.append(poly([(sx - 28, 614), (sx + 28, 614), (sx + 18, 634), (sx - 18, 634)], fill="white", sw=3.0))
        s.append(smooth_poly([(sx, 612), (sx - 12, 592), (sx, 562), (sx + 12, 592)], fill="white", sw=2.8))
    return s


def draw_04_rajasthani_camel():
    """Rajasthani Camel Caravan — tasseled desert festival camel beneath palace arch."""
    s = []
    page_frame(s, style=1)
    s.append(poly([(56, 704), (56, 174), (118, 174), (118, 704)], fill="white", sw=3.2))
    s.append(poly([(482, 704), (482, 174), (544, 174), (544, 704)], fill="white", sw=3.2))
    s.append(poly([
        (56, 174), (132, 174), (186, 114), (244, 96), (300, 68),
        (356, 96), (414, 114), (468, 174), (544, 174), (544, 60), (56, 60)
    ], fill="white", sw=3.4))
    s.append(oval(408, 224, 42, 42, fill="white", sw=3.0))
    s.extend(open_curve([(118, 618), (240, 588), (370, 622), (482, 596)], sw=3.0))
    s.append(line(118, 688, 482, 688, sw=3.4))
    # Camel legs
    for lx in (216, 250, 366, 400):
        s.append(rrect(lx, 492, 24, 186, 8, fill="white", sw=3.4))
        s.append(oval(lx + 12, 582, 16, 12, fill="white", sw=2.6))
        s.append(oval(lx + 12, 678, 18, 10, fill="white", sw=3.0))
    # Body & single hump
    s.append(smooth_poly([
        (196, 422), (242, 376), (314, 304), (374, 358),
        (434, 404), (442, 476), (392, 514), (236, 514), (188, 474)
    ], fill="white", sw=4.0))
    # Curved neck & head
    s.append(smooth_poly([(206, 434), (156, 412), (138, 344), (156, 272), (196, 272), (192, 348), (228, 396)], fill="white", sw=4.0))
    s.append(smooth_poly([(188, 256), (144, 248), (94, 272), (96, 302), (146, 308), (194, 294)], fill="white", sw=3.8))
    s.append(oval(156, 272, 9, 10, fill="white", sw=2.6))
    s.append(oval(154, 272, 4, 5, fill="black", sw=1.4))
    s.append(oval(184, 244, 10, 14, fill="white", sw=2.8))
    s.append(line(112, 266, 134, 306, sw=2.6))
    s.append(line(124, 286, 178, 282, sw=2.6))
    for ny, nx in ((334, 148), (362, 152), (390, 164), (416, 186)):
        s.append(oval(nx, ny, 11, 11, fill="white", sw=2.4))
    # Pushkar-fair saddle blanket & tassels
    s.append(poly([(246, 358), (314, 300), (382, 358), (396, 494), (314, 516), (232, 494)], fill="white", sw=3.6))
    s.append(rrect(260, 380, 108, 92, 10, fill="white", sw=2.8))
    s.append(poly([(314, 394), (344, 426), (314, 458), (284, 426)], fill="white", sw=2.6))
    s.append(oval(314, 426, 11, 11, fill="white", sw=2.2))
    for tx in (242, 268, 296, 332, 360, 386):
        s.append(line(tx, 504, tx, 536, sw=2.4))
        s.append(oval(tx, 542, 7, 9, fill="white", sw=2.2))
    return s


def draw_05_kathakali_dance_crown():
    """Kathakali Classical Dance Crown — circular carved Kireedam headdress & dance mask."""
    s = []
    page_frame(s, style=2)
    s.append(oval(300, 304, 224, 224, fill="white", sw=4.2))
    s.append(oval(300, 304, 194, 194, fill="white", sw=3.0))
    s.append(oval(300, 304, 158, 158, fill="white", sw=2.6))
    for i in range(20):
        ang = i * 18
        p0 = pt(300, 304, 158, ang)
        p1 = pt(300, 304, 194, ang)
        s.append(line(p0[0], p0[1], p1[0], p1[1], sw=2.2))
        px, py = pt(300, 304, 209, ang + 9)
        s.append(oval(px, py, 9, 9, fill="white", sw=2.0))
    # Stepped spire
    s.append(poly([(226, 306), (374, 306), (350, 226), (250, 226)], fill="white", sw=3.6))
    s.append(poly([(252, 226), (348, 226), (326, 158), (274, 158)], fill="white", sw=3.4))
    s.append(poly([(276, 158), (324, 158), (300, 102)], fill="white", sw=3.4))
    s.append(oval(300, 92, 12, 12, fill="white", sw=2.8))
    s.append(rrect(210, 302, 180, 34, 12, fill="white", sw=3.4))
    for jx in (236, 268, 300, 332, 364):
        s.append(oval(jx, 319, 10, 10, fill="white", sw=2.2))
    # Chutti paper ruff
    s.append(smooth_poly([
        (148, 424), (144, 544), (218, 638), (300, 666), (382, 638), (456, 544), (452, 424),
        (414, 446), (404, 544), (354, 604), (300, 620), (246, 604), (196, 544), (186, 446)
    ], fill="white", sw=4.0))
    for i in range(11):
        ang = 15 + i * 15
        p0 = pt(300, 474, 122, ang)
        p1 = pt(300, 474, 174, ang)
        s.append(line(p0[0], p0[1], p1[0], p1[1], sw=2.2))
    # Stylized Kathakali face
    s.append(smooth_poly([(214, 336), (386, 336), (402, 444), (376, 554), (300, 594), (224, 554), (198, 444)], fill="white", sw=4.0))
    for sign in (-1, 1):
        ex = 300 + sign * 50
        s.append(smooth_poly([(ex - sign * 36, 440), (ex, 418), (ex + sign * 42, 434), (ex, 456)], fill="white", sw=3.2))
        s.append(oval(ex, 438, 12, 12, fill="black", sw=1.5))
        s.append(oval(ex - 3, 435, 4, 4, fill="white", sw=1.0))
        s.extend(open_curve([(ex - sign * 34, 404), (ex, 388), (ex + sign * 42, 408)], sw=4.0))
        s.append(oval(300 + sign * 124, 454, 30, 30, fill="white", sw=3.4))
        s.append(oval(300 + sign * 124, 454, 14, 14, fill="white", sw=2.2))
    s.append(smooth_poly([(300, 346), (284, 386), (300, 402), (316, 386)], fill="white", sw=2.8))
    s.append(poly([(292, 454), (308, 454), (316, 498), (284, 498)], fill="white", sw=2.8))
    s.append(smooth_poly([(256, 534), (300, 518), (344, 534), (300, 558)], fill="white", sw=3.2))
    s.append(line(260, 534, 340, 534, sw=2.2))
    s.append(poly([(198, 650), (402, 650), (434, 718), (166, 718)], fill="white", sw=3.6))
    for nx in range(204, 400, 32):
        s.append(oval(nx, 686, 12, 14, fill="white", sw=2.4))
    return s


def draw_06_indian_auto_rickshaw():
    """Indian Auto-Rickshaw Parade — festive decorated front-view auto-rickshaw with garland."""
    s = []
    page_frame(s, style=1)
    s.append(line(54, 676, 546, 676, sw=4.0))
    for rx in (94, 210, 326, 442):
        s.append(rrect(rx, 696, 62, 12, 5, fill="white", sw=2.6))
    s.extend(open_curve([(54, 118), (300, 152), (546, 118)], sw=3.0))
    for i in range(9):
        bx = 82 + i * 54
        by = 124 + int(24 * math.sin(math.pi * i / 8.0))
        s.append(poly([(bx - 18, by), (bx + 18, by), (bx, by + 34)], fill="white", sw=2.6))
    for sign in (-1, 1):
        mx = 300 + sign * 212
        s.append(line(300 + sign * 164, 356, mx, 316, sw=3.4))
        s.append(rrect(mx - 22, 286, 44, 32, 10, fill="white", sw=3.4))
        s.append(rrect(300 + sign * 150 - 28, 534, 56, 134, 18, fill="white", sw=4.0))
        s.append(rrect(300 + sign * 150 - 14, 566, 28, 70, 8, fill="white", sw=2.4))
    # Canopy roof & rack
    s.append(smooth_poly([(134, 274), (176, 198), (300, 182), (424, 198), (466, 274), (456, 304), (144, 304)], fill="white", sw=4.2))
    s.append(rrect(198, 166, 204, 20, 8, fill="white", sw=3.2))
    for lx in (232, 266, 300, 334, 368):
        s.append(line(lx, 166, lx, 186, sw=2.4))
    # Cabin windshield + marigold garland
    s.append(poly([(136, 304), (464, 304), (478, 438), (122, 438)], fill="white", sw=4.0))
    s.append(rrect(158, 318, 284, 106, 14, fill="white", sw=3.4))
    s.append(line(300, 422, 232, 354, sw=3.2))
    s.append(oval(300, 344, 10, 10, fill="white", sw=2.4))
    for i in range(9):
        gx = 166 + i * 33
        gy = 324 + int(22 * math.sin(math.pi * i / 8.0))
        s.append(oval(gx, gy, 13, 13, fill="white", sw=2.6))
    # Lower painted cowl, headlights, bumper & front wheel
    s.append(rrect(116, 438, 368, 164, 26, fill="white", sw=4.2))
    s.append(rrect(126, 456, 348, 36, 10, fill="white", sw=3.0))
    for hx in (176, 424):
        s.append(oval(hx, 524, 36, 36, fill="white", sw=3.6))
        s.append(oval(hx, 524, 22, 22, fill="white", sw=2.4))
        s.append(line(hx - 14, 524, hx + 14, 524, sw=2.0))
    s.append(rrect(236, 504, 128, 36, 8, fill="white", sw=3.0))
    s.append(rrect(256, 514, 88, 16, 4, fill="white", sw=2.0))
    s.append(rrect(136, 580, 328, 24, 12, fill="white", sw=3.6))
    s.append(smooth_poly([(246, 574), (300, 544), (354, 574), (354, 608), (246, 608)], fill="white", sw=3.6))
    s.append(rrect(264, 578, 72, 100, 28, fill="white", sw=4.2))
    s.append(rrect(282, 598, 36, 60, 14, fill="white", sw=2.6))
    return s


def draw_07_bengali_dhak_drum():
    """Bengali Clay Durga Conch & Drum — ceremonial Dhak festival drum with tassels."""
    s = []
    page_frame(s, style=3)
    s.extend(open_curve([(112, 344), (210, 124), (390, 124), (488, 344)], sw=6.0))
    s.extend(open_curve([(126, 344), (218, 140), (382, 140), (474, 344)], sw=2.6))
    flower_blossom(s, 300, 134, 34, count=8, r_center=12, sw=2.8)
    s.append(smooth_poly([(106, 302), (300, 266), (494, 302), (494, 496), (300, 532), (106, 496)], fill="white", sw=4.2))
    for dx in (106, 494):
        s.append(oval(dx, 399, 40, 102, fill="white", sw=4.0))
        s.append(oval(dx, 399, 24, 74, fill="white", sw=2.6))
    rope_pts = [(148 + i * (304 / 6), 300 if i % 2 == 0 else 498) for i in range(7)]
    for i in range(6):
        s.append(line(rope_pts[i][0], rope_pts[i][1], rope_pts[i + 1][0], rope_pts[i + 1][1], sw=3.2))
    s.append(rrect(256, 276, 88, 246, 12, fill="white", sw=3.2))
    for cy in (316, 372, 428, 484):
        s.append(poly([(300, cy - 18), (322, cy), (300, cy + 18), (278, cy)], fill="white", sw=2.4))
    for tx in (154, 212, 270, 330, 388, 446):
        s.append(line(tx, 508, tx, 566, sw=2.8))
        s.append(poly([(tx - 14, 566), (tx + 14, 566), (tx + 20, 608), (tx - 20, 608)], fill="white", sw=2.6))
    # Crossed drumsticks & Shankha spiral conch shell
    s.append(poly([(136, 636), (318, 706), (312, 720), (130, 650)], fill="white", sw=3.2))
    s.append(poly([(464, 636), (282, 706), (288, 720), (470, 650)], fill="white", sw=3.2))
    s.append(smooth_poly([(246, 654), (288, 622), (344, 626), (372, 666), (344, 712), (278, 718), (232, 688)], fill="white", sw=3.6))
    s.extend(open_curve([(284, 646), (324, 646), (336, 678), (304, 696), (282, 676)], sw=2.6))
    return s


def draw_08_himalayan_prayer_wheel():
    """Himalayan Prayer Wheel & Flags — brass handheld prayer cylinder & prayer flags."""
    s = []
    page_frame(s, style=1)
    s.append(poly([(52, 714), (168, 564), (272, 714)], fill="white", sw=3.4))
    s.append(poly([(330, 714), (442, 548), (548, 714)], fill="white", sw=3.4))
    s.append(poly([(138, 602), (168, 564), (198, 602), (182, 616), (168, 604), (154, 616)], fill="white", sw=2.4))
    s.append(poly([(408, 594), (442, 548), (476, 594), (458, 608), (442, 596), (426, 608)], fill="white", sw=2.4))
    # Tibetan prayer flag string overhead
    s.extend(open_curve([(50, 94), (300, 166), (550, 94)], sw=3.2))
    for i in range(7):
        fx = 86 + i * 71
        fy = 104 + int(48 * math.sin(math.pi * i / 6.0))
        s.append(poly([(fx - 26, fy), (fx + 26, fy), (fx + 22, fy + 58), (fx - 22, fy + 58)], fill="white", sw=2.8))
        s.append(oval(fx, fy + 28, 12, 12, fill="white", sw=2.0))
    # Wooden handle & brass drum
    s.append(rrect(276, 514, 48, 210, 18, fill="white", sw=4.0))
    for hy in (558, 614, 670):
        s.append(rrect(268, hy, 64, 16, 7, fill="white", sw=2.8))
    s.append(rrect(246, 482, 108, 34, 12, fill="white", sw=3.6))
    s.append(rrect(198, 276, 204, 206, 18, fill="white", sw=4.2))
    s.append(rrect(186, 260, 228, 30, 12, fill="white", sw=3.6))
    s.append(rrect(186, 458, 228, 30, 12, fill="white", sw=3.6))
    s.append(poly([(256, 260), (344, 260), (322, 222), (278, 222)], fill="white", sw=3.4))
    s.append(oval(300, 206, 18, 18, fill="white", sw=3.2))
    s.append(poly([(288, 190), (312, 190), (300, 158)], fill="white", sw=3.0))
    s.append(rrect(214, 308, 172, 134, 10, fill="white", sw=3.0))
    for mx in (244, 300, 356):
        s.append(oval(mx, 375, 22, 44, fill="white", sw=2.6))
        s.append(oval(mx, 375, 10, 22, fill="white", sw=2.0))
    s.extend(open_curve([(402, 374), (464, 386), (484, 452)], sw=3.6))
    s.append(oval(488, 468, 24, 24, fill="white", sw=3.6))
    s.append(oval(488, 468, 10, 10, fill="white", sw=2.2))
    return s


def draw_09_marigold_toran_doorway():
    """Marigold Toran Doorway Garland — festive mango-leaf garland across wooden temple door."""
    s = []
    page_frame(s, style=1)
    s.append(rrect(64, 78, 472, 68, 10, fill="white", sw=4.0))
    for lx in range(96, 510, 46):
        s.append(oval(lx, 112, 13, 13, fill="white", sw=2.4))
    s.append(rrect(74, 146, 62, 578, 8, fill="white", sw=4.0))
    s.append(rrect(464, 146, 62, 578, 8, fill="white", sw=4.0))
    for px in (86, 476):
        for py in (188, 356, 524):
            s.append(rrect(px, py, 38, 138, 8, fill="white", sw=2.6))
    s.append(rrect(136, 146, 164, 578, 4, fill="white", sw=3.6))
    s.append(rrect(300, 146, 164, 578, 4, fill="white", sw=3.6))
    for dx in (160, 324):
        s.append(rrect(dx, 384, 116, 152, 10, fill="white", sw=2.8))
        s.append(rrect(dx, 558, 116, 136, 10, fill="white", sw=2.8))
    for kx in (264, 336):
        s.append(oval(kx, 464, 18, 18, fill="white", sw=3.2))
        s.append(oval(kx, 488, 16, 18, fill="none", sw=3.4))
    # 3 sweeping Toran festoons
    for sx_start, sx_end in ((128, 242), (242, 358), (358, 472)):
        for i in range(6):
            t = i / 5.0
            mx = sx_start + (sx_end - sx_start) * t
            my = 166 + 68 * math.sin(math.pi * t)
            s.append(smooth_poly([(mx, my + 8), (mx - 12, my + 44), (mx, my + 80), (mx + 12, my + 44)], fill="white", sw=2.6))
            s.append(oval(mx, my, 17, 17, fill="white", sw=3.0))
            s.append(oval(mx, my, 7, 7, fill="white", sw=2.0))
    for bx in (184, 416):
        s.append(line(bx, 242, bx, 294, sw=3.0))
        s.append(smooth_poly([(bx - 16, 294), (bx + 16, 294), (bx + 32, 354), (bx - 32, 354)], fill="white", sw=3.6))
        s.append(oval(bx, 360, 10, 10, fill="white", sw=2.8))
    s.append(line(300, 248, 300, 316, sw=3.0))
    flower_blossom(s, 300, 338, 28, count=8, r_center=10, sw=2.8)
    return s


def draw_10_jaipur_clay_matka_pots():
    """Jaipur Painted Clay Matka Pots — stacked trio of terracotta water pots on woven ring."""
    s = []
    page_frame(s, style=2)
    s.append(oval(300, 686, 128, 28, fill="white", sw=3.8))
    s.append(oval(300, 686, 86, 14, fill="white", sw=2.4))
    for i in range(10):
        rx = 192 + i * 24
        s.append(line(rx, 668, rx + 8, 706, sw=2.2))
    # Bottom large Matka
    s.append(oval(300, 566, 152, 118, fill="white", sw=4.2))
    s.append(rrect(218, 444, 164, 28, 12, fill="white", sw=3.8))
    s.append(rrect(156, 534, 288, 62, 12, fill="white", sw=3.0))
    for i in range(7):
        px = 186 + i * 38
        s.append(poly([(px - 18, 594), (px, 540), (px + 18, 594)], fill="white", sw=2.4))
        s.append(oval(px, 576, 6, 6, fill="white", sw=1.8))
    # Middle Matka
    s.append(oval(300, 368, 118, 92, fill="white", sw=4.2))
    s.append(rrect(236, 272, 128, 24, 10, fill="white", sw=3.6))
    s.append(line(188, 342, 412, 342, sw=2.8))
    s.append(line(188, 396, 412, 396, sw=2.8))
    for mx in (216, 258, 300, 342, 384):
        s.append(oval(mx, 369, 16, 16, fill="white", sw=2.4))
        s.append(oval(mx, 369, 6, 6, fill="white", sw=1.8))
    # Top smallest Matka with domed lid
    s.append(oval(300, 212, 82, 64, fill="white", sw=4.0))
    s.append(rrect(252, 144, 96, 20, 9, fill="white", sw=3.4))
    s.append(smooth_poly([(246, 146), (274, 114), (326, 114), (354, 146)], fill="white", sw=3.4))
    s.append(oval(300, 102, 14, 14, fill="white", sw=3.0))
    for tx in (254, 284, 316, 346):
        s.append(line(tx, 168, tx, 260, sw=2.4))
    s.append(poly([(86, 636), (146, 636), (136, 694), (96, 694)], fill="white", sw=3.4))
    s.append(line(92, 658, 140, 658, sw=2.2))
    flower_blossom(s, 472, 652, 30, count=6, r_center=10, sw=2.8)
    return s


# === EAST ASIAN TRADITIONS (11–20) ===

def draw_11_japanese_folding_fan():
    """Japanese Paper Folding Fan — open Sensu fan painted with Mt. Fuji & rising sun."""
    s = []
    page_frame(s, style=1)
    pivot_x, pivot_y = 300, 590
    outer_pts = [pt(pivot_x, pivot_y, 332, a) for a in range(222, 319, 4)]
    inner_pts = [pt(pivot_x, pivot_y, 136, a) for a in range(318, 221, -4)]
    s.append(poly(outer_pts + inner_pts, fill="white", sw=4.2))
    for i in range(13):
        ang = 222 + i * (96.0 / 12.0)
        p0 = pt(pivot_x, pivot_y, 14, ang)
        p1 = pt(pivot_x, pivot_y, 136, ang)
        s.append(line(p0[0], p0[1], p1[0], p1[1], sw=2.6))
        if i % 2 == 1:
            p2 = pt(pivot_x, pivot_y, 328, ang)
            s.append(line(p1[0], p1[1], p2[0], p2[1], sw=1.8))
    for ang in (222, 318):
        p0 = pt(pivot_x, pivot_y, 0, ang)
        p1 = pt(pivot_x, pivot_y, 336, ang)
        s.append(line(p0[0], p0[1], p1[0], p1[1], sw=5.4))
    # Mt. Fuji, snow cap & rising sun nestled inside fan paper
    s.append(oval(356, 326, 34, 34, fill="white", sw=3.2))
    s.append(poly([(196, 444), (272, 332), (328, 332), (404, 444)], fill="white", sw=3.6))
    s.append(poly([
        (272, 332), (328, 332), (348, 366), (328, 376), (314, 360),
        (300, 378), (286, 360), (272, 376), (252, 366)
    ], fill="white", sw=2.8))
    s.append(rrect(164, 366, 78, 20, 10, fill="white", sw=2.6))
    s.append(rrect(368, 376, 76, 20, 10, fill="white", sw=2.6))
    s.append(oval(pivot_x, pivot_y, 20, 20, fill="white", sw=3.6))
    s.append(oval(pivot_x, pivot_y, 8, 8, fill="white", sw=2.2))
    s.append(line(pivot_x, pivot_y + 20, pivot_x, 668, sw=3.2))
    s.append(poly([(284, 668), (316, 668), (328, 728), (272, 728)], fill="white", sw=3.0))
    for tx in (286, 300, 314):
        s.append(line(tx, 688, tx, 736, sw=2.0))
    flower_blossom(s, 116, 646, 30, count=5, r_center=9, sw=2.8)
    flower_blossom(s, 484, 646, 30, count=5, r_center=9, sw=2.8)
    return s


def draw_12_chinese_lion_dance():
    """Chinese Lion Dance Head — joyful festival puppet head with pompoms & curled mane."""
    s = []
    page_frame(s, style=2)
    for i in range(14):
        ang = i * (360.0 / 14.0)
        mx, my = pt(300, 386, 198, ang)
        s.append(oval(mx, my, 42, 42, fill="white", sw=3.4))
    s.append(poly([(164, 524), (436, 524), (474, 704), (384, 672), (300, 718), (216, 672), (126, 704)], fill="white", sw=4.0))
    for bx in (202, 250, 300, 350, 398):
        s.append(line(bx, 540, bx, 668, sw=2.6))
    for sign in (-1, 1):
        s.append(smooth_poly([
            (300 + sign * 124, 248), (300 + sign * 212, 206),
            (300 + sign * 228, 304), (300 + sign * 144, 336)
        ], fill="white", sw=3.8))
        s.append(smooth_poly([
            (300 + sign * 140, 266), (300 + sign * 194, 240),
            (300 + sign * 204, 294), (300 + sign * 150, 314)
        ], fill="white", sw=2.4))
    s.append(smooth_poly([(144, 384), (162, 244), (300, 196), (438, 244), (456, 384), (424, 512), (300, 548), (176, 512)], fill="white", sw=4.2))
    s.append(smooth_poly([(272, 212), (300, 114), (328, 212)], fill="white", sw=3.8))
    s.append(oval(300, 242, 28, 28, fill="white", sw=3.4))
    s.append(oval(300, 242, 14, 14, fill="white", sw=2.2))
    for sign in (-1, 1):
        ex = 300 + sign * 74
        s.append(oval(ex - sign * 18, 294, 28, 18, fill="white", sw=3.0))
        s.append(oval(ex + sign * 16, 288, 24, 16, fill="white", sw=3.0))
        s.append(oval(ex, 356, 42, 42, fill="white", sw=3.8))
        s.append(oval(ex, 356, 22, 22, fill="black", sw=1.5))
        s.append(oval(ex - 7, 348, 7, 7, fill="white", sw=1.0))
        s.append(oval(300 + sign * 116, 426, 24, 24, fill="white", sw=2.8))
        s.append(oval(300 + sign * 116, 426, 10, 10, fill="white", sw=2.0))
    s.append(oval(300, 418, 48, 34, fill="white", sw=3.8))
    s.append(oval(282, 418, 11, 8, fill="white", sw=2.4))
    s.append(oval(318, 418, 11, 8, fill="white", sw=2.4))
    s.append(smooth_poly([(194, 464), (300, 448), (406, 464), (392, 534), (300, 554), (208, 534)], fill="white", sw=3.8))
    for tx in (224, 254, 284, 314, 344, 374):
        s.append(rrect(tx - 12, 462, 24, 28, 6, fill="white", sw=2.6))
    s.append(oval(300, 526, 42, 20, fill="white", sw=2.8))
    for sign in (-1, 1):
        s.extend(open_curve([(300 + sign * 58, 212), (300 + sign * 96, 144)], sw=3.2))
        s.append(oval(300 + sign * 102, 134, 22, 22, fill="white", sw=3.2))
    return s


def draw_13_japanese_matcha_tea_set():
    """Japanese Ceramic Matcha Tea Set — cast-iron teapot, chawan bowl & bamboo whisk."""
    s = []
    page_frame(s, style=1)
    s.append(poly([(62, 616), (538, 616), (504, 694), (96, 694)], fill="white", sw=4.2))
    s.append(rrect(74, 602, 452, 20, 8, fill="white", sw=3.6))
    for sx in (212, 252, 412):
        s.extend(open_curve([(sx, 248), (sx - 18, 206), (sx + 16, 162), (sx - 8, 120)], sw=2.8))
    # Tetsubin iron teapot
    s.append(arc(224, 386, 118, 124, 185, 355, sw=8.0))
    s.append(smooth_poly([(134, 444), (76, 408), (74, 384), (110, 396), (144, 418)], fill="white", sw=3.8))
    s.append(smooth_poly([(124, 434), (160, 386), (288, 386), (324, 434), (320, 524), (274, 566), (174, 566), (128, 524)], fill="white", sw=4.2))
    s.append(smooth_poly([(164, 388), (194, 358), (254, 358), (284, 388)], fill="white", sw=3.4))
    s.append(oval(224, 344, 16, 14, fill="white", sw=3.2))
    for row_y in (432, 474, 516):
        for dx in range(158, 296, 32):
            s.append(oval(dx, row_y, 8, 8, fill="white", sw=2.2))
    # Matcha Chawan bowl
    s.append(poly([(338, 496), (512, 496), (496, 594), (456, 620), (394, 620), (354, 594)], fill="white", sw=4.2))
    s.append(rrect(386, 620, 78, 18, 5, fill="white", sw=3.4))
    s.append(oval(425, 496, 87, 18, fill="white", sw=3.4))
    s.extend(open_curve([(352, 554), (388, 536), (425, 564), (462, 536), (498, 554)], sw=2.6))
    # Chasen bamboo whisk & scoop
    s.append(rrect(438, 384, 48, 82, 12, fill="white", sw=3.4))
    s.append(smooth_poly([(438, 388), (414, 312), (434, 272), (490, 272), (510, 312), (486, 388)], fill="white", sw=3.6))
    for wx in (436, 448, 462, 476, 488):
        s.append(line(462, 384, wx, 278, sw=2.2))
    s.append(poly([(106, 636), (344, 646), (344, 660), (106, 650)], fill="white", sw=3.0))
    return s


def draw_14_koinobori_carp_windsock():
    """Koinobori Carp Windsock Pole — 3 Japanese Children's Day carp banners streaming."""
    s = []
    page_frame(s, style=2)
    s.append(rrect(94, 146, 22, 588, 8, fill="white", sw=3.8))
    for ny in (240, 360, 480, 600):
        s.append(line(90, ny, 120, ny, sw=3.4))
    s.append(oval(105, 92, 18, 18, fill="white", sw=3.4))
    for i in range(6):
        ang = i * 60
        s.append(poly([pt(105, 134, 10, ang), pt(105, 134, 38, ang - 18), pt(105, 134, 38, ang + 18)], fill="white", sw=2.4))
    s.append(oval(105, 134, 10, 10, fill="white", sw=2.6))
    carps = [(230, 152, 522, 66, 0.0), (416, 158, 492, 56, 12.0), (580, 166, 444, 46, -10.0)]
    for cy, x_head, x_tail, half_h, curve_y in carps:
        s.append(line(116, cy - 16, x_head, cy - half_h * 0.52, sw=2.6))
        s.append(line(116, cy + 16, x_head, cy + half_h * 0.52, sw=2.6))
        body_end = x_tail - 58
        s.append(poly([
            (body_end, cy - half_h * 0.45), (x_tail, cy - half_h * 0.92 + curve_y),
            (x_tail - 28, cy + curve_y), (x_tail, cy + half_h * 0.92 + curve_y),
            (body_end, cy + half_h * 0.45)
        ], fill="white", sw=3.6))
        s.append(smooth_poly([(x_head + 96, cy - half_h * 0.85), (x_head + 150, cy - half_h * 1.32), (x_head + 216, cy - half_h * 0.82)], fill="white", sw=3.2))
        s.append(smooth_poly([(x_head + 106, cy + half_h * 0.82), (x_head + 156, cy + half_h * 1.24), (x_head + 200, cy + half_h * 0.78)], fill="white", sw=3.2))
        s.append(smooth_poly([
            (x_head, cy - half_h * 0.62),
            (x_head + (body_end - x_head) * 0.35, cy - half_h + curve_y * 0.4),
            (body_end, cy - half_h * 0.48 + curve_y * 0.7),
            (body_end, cy + half_h * 0.48 + curve_y * 0.7),
            (x_head + (body_end - x_head) * 0.35, cy + half_h + curve_y * 0.4),
            (x_head, cy + half_h * 0.62),
        ], fill="white", sw=4.0))
        s.append(oval(x_head, cy, 16, half_h * 0.62, fill="white", sw=3.4))
        s.extend(open_curve([(x_head + 78, cy - half_h * 0.78), (x_head + 94, cy), (x_head + 78, cy + half_h * 0.78)], sw=3.0))
        s.append(oval(x_head + 48, cy - half_h * 0.14, 16, 16, fill="white", sw=3.0))
        s.append(oval(x_head + 46, cy - half_h * 0.14, 7, 7, fill="black", sw=1.5))
        for col in range(3):
            sx = x_head + 114 + col * 52
            if sx > body_end - 22:
                continue
            for row in (-1, 0, 1):
                s.append(arc(sx, cy + row * (half_h * 0.42), 22, 18, -70, 70, sw=2.4))
    s.append(rrect(370, 86, 128, 34, 16, fill="white", sw=2.8))
    return s


def draw_15_bamboo_paper_parasol():
    """Traditional Bamboo Paper Parasol — tilted Wagasa umbrella with sakura petals."""
    s = []
    page_frame(s, style=1)
    s.append(poly([(132, 686), (154, 698), (376, 316), (356, 304)], fill="white", sw=3.8))
    s.append(oval(140, 694, 16, 16, fill="white", sw=3.2))
    s.append(poly([(128, 708), (152, 708), (158, 744), (122, 744)], fill="white", sw=2.6))
    apex_x, apex_y = 352, 232
    rim_nodes = [(76, 326), (126, 376), (186, 420), (254, 456), (324, 486), (398, 504), (470, 508), (532, 484)]
    canopy_pts = [
        (76, 326), (128, 250), (218, 210), (352, 232), (456, 286), (522, 384), (532, 484),
        (470, 504), (398, 500), (324, 482), (254, 452), (186, 416), (126, 372)
    ]
    s.append(poly(canopy_pts, fill="white", sw=4.2))
    s.append(poly([(330, 224), (378, 246), (388, 218), (344, 198)], fill="white", sw=3.6))
    s.append(oval(368, 202, 12, 12, fill="white", sw=3.0))
    for rx, ry in rim_nodes[1:-1]:
        s.append(line(apex_x, apex_y, rx, ry, sw=2.6))
    s.extend(open_curve([(114, 304), (206, 374), (318, 424), (434, 450), (518, 434)], sw=2.8))
    flower_blossom(s, 236, 314, 30, count=5, r_center=9, sw=2.6)
    flower_blossom(s, 416, 386, 34, count=5, r_center=10, sw=2.6)
    flower_blossom(s, 336, 366, 22, count=5, r_center=7, sw=2.4)
    flower_blossom(s, 118, 152, 28, count=5, r_center=8, sw=2.6)
    flower_blossom(s, 486, 166, 24, count=5, r_center=7, sw=2.6)
    flower_blossom(s, 434, 646, 32, count=5, r_center=10, sw=2.8)
    for px, py, ang in ((96, 512, 24), (242, 628, -32), (348, 594, 42), (496, 586, -18)):
        s.append(rot_oval(px, py, 16, 9, ang, fill="white", sw=2.4))
    return s


def draw_16_maneki_neko_cat():
    """Lucky Beckoning Maneki-Neko Cat — seated lucky cat with raised paw & gold coin."""
    s = []
    page_frame(s, style=2)
    s.append(smooth_poly([(98, 636), (176, 610), (424, 610), (502, 636), (514, 686), (430, 718), (170, 718), (86, 686)], fill="white", sw=4.2))
    for tx in (94, 506):
        s.append(oval(tx, 666, 14, 14, fill="white", sw=2.8))
    s.append(rrect(164, 634, 272, 60, 18, fill="white", sw=2.6))
    s.append(smooth_poly([(168, 412), (218, 356), (382, 356), (432, 412), (456, 548), (422, 638), (178, 638), (144, 548)], fill="white", sw=4.2))
    s.append(smooth_poly([(178, 424), (112, 384), (96, 296), (124, 246), (172, 256), (186, 324), (206, 394)], fill="white", sw=4.0))
    s.append(oval(142, 286, 15, 13, fill="white", sw=2.4))
    for px, py in ((124, 266), (142, 260), (160, 268)):
        s.append(oval(px, py, 6, 7, fill="white", sw=2.0))
    # Koban lucky gold coin & hugging paw
    s.append(oval(338, 536, 64, 88, fill="white", sw=3.8))
    s.append(oval(338, 536, 48, 70, fill="white", sw=2.4))
    s.append(rrect(316, 496, 44, 80, 8, fill="white", sw=2.4))
    s.append(line(316, 524, 360, 524, sw=2.2))
    s.append(line(316, 550, 360, 550, sw=2.2))
    s.append(oval(404, 524, 32, 26, fill="white", sw=3.6))
    # Bib & jingle bell
    s.append(smooth_poly([(194, 366), (300, 394), (406, 366), (392, 434), (300, 456), (208, 434)], fill="white", sw=3.6))
    s.append(oval(300, 426, 28, 28, fill="white", sw=3.6))
    s.append(line(278, 432, 322, 432, sw=2.6))
    s.append(oval(300, 434, 7, 7, fill="black", sw=1.4))
    # Ears & round head
    for sign in (-1, 1):
        s.append(poly([(300 + sign * 48, 212), (300 + sign * 124, 132), (300 + sign * 136, 254)], fill="white", sw=4.0))
        s.append(poly([(300 + sign * 64, 212), (300 + sign * 114, 160), (300 + sign * 120, 240)], fill="white", sw=2.6))
    s.append(oval(300, 294, 134, 108, fill="white", sw=4.2))
    s.append(smooth_poly([(250, 192), (300, 186), (350, 192), (336, 224), (264, 224)], fill="white", sw=2.8))
    for sign in (-1, 1):
        ex = 300 + sign * 56
        s.append(arc(ex, 292, 26, 22, 195, 345, sw=4.2))
        s.append(oval(300 + sign * 84, 320, 16, 10, fill="white", sw=2.2))
        for wy in (304, 322, 340):
            s.append(line(300 + sign * 96, wy, 300 + sign * 144, wy + (wy - 322) * 0.4, sw=2.8))
    s.append(poly([(288, 314), (312, 314), (300, 328)], fill="white", sw=2.8))
    s.append(arc(284, 336, 16, 14, 10, 170, sw=3.2))
    s.append(arc(316, 336, 16, 14, 10, 170, sw=3.2))
    return s


def draw_17_korean_janggu_drum():
    """Korean Hanbok Royal Hairpin & Drum — hourglass Janggu waist drum with mallets."""
    s = []
    page_frame(s, style=3)
    s.append(poly([(96, 128), (476, 128), (508, 140), (476, 152), (96, 152)], fill="white", sw=3.6))
    flower_blossom(s, 118, 140, 38, count=6, r_center=14, sw=3.0)
    s.append(line(446, 152, 446, 206, sw=2.8))
    s.append(poly([(434, 206), (458, 206), (466, 260), (426, 260)], fill="white", sw=2.6))
    # Hourglass Janggu drum
    s.append(smooth_poly([
        (106, 286), (176, 294), (254, 368), (346, 368), (424, 294), (494, 286),
        (494, 526), (424, 518), (346, 444), (254, 444), (176, 518), (106, 526)
    ], fill="white", sw=4.2))
    s.append(rrect(268, 362, 64, 88, 10, fill="white", sw=3.2))
    s.append(oval(300, 406, 22, 22, fill="white", sw=2.6))
    s.extend(open_curve([(282, 406), (294, 392), (306, 420), (318, 406)], sw=2.4))
    for dx in (102, 498):
        s.append(oval(dx, 406, 36, 134, fill="white", sw=4.0))
        s.append(oval(dx, 406, 20, 106, fill="white", sw=2.6))
    for i in range(5):
        y_top = 294 + i * 54
        y_bot = y_top + 28
        s.append(line(126, y_top, 474, y_bot, sw=2.6))
        s.append(line(126, y_bot, 474, y_top, sw=2.6))
    for cy in (310, 364, 418, 472):
        s.append(rrect(188, cy - 10, 26, 20, 6, fill="white", sw=2.6))
        s.append(rrect(386, cy - 10, 26, 20, 6, fill="white", sw=2.6))
    s.append(poly([(124, 622), (444, 696), (440, 712), (120, 638)], fill="white", sw=3.4))
    s.append(oval(122, 630, 24, 24, fill="white", sw=3.4))
    s.append(poly([(478, 624), (156, 698), (160, 710), (482, 636)], fill="white", sw=3.2))
    s.append(rrect(76, 676, 74, 26, 12, fill="white", sw=2.6))
    s.append(rrect(450, 676, 74, 26, 12, fill="white", sw=2.6))
    return s


def draw_18_chinese_festival_lantern():
    """Chinese Moon-Festival Paper Lantern — round ribbed festival lantern with silk fringe."""
    s = []
    page_frame(s, style=1)
    s.append(rrect(196, 62, 208, 22, 8, fill="white", sw=3.6))
    s.append(line(300, 84, 300, 142, sw=4.0))
    s.append(oval(300, 134, 16, 16, fill="white", sw=3.2))
    s.append(rrect(210, 150, 180, 34, 10, fill="white", sw=3.8))
    s.append(rrect(210, 512, 180, 34, 10, fill="white", sw=3.8))
    for cx in (236, 268, 300, 332, 364):
        s.append(rrect(cx - 10, 158, 20, 18, 4, fill="white", sw=2.2))
        s.append(rrect(cx - 10, 520, 20, 18, 4, fill="white", sw=2.2))
    s.append(oval(300, 348, 206, 168, fill="white", sw=4.2))
    for rx in (148, 96, 44):
        s.append(oval(300, 348, rx, 168, fill="none", sw=2.6))
    s.append(oval(300, 348, 66, 66, fill="white", sw=3.6))
    s.append(oval(300, 348, 50, 50, fill="white", sw=2.4))
    flower_blossom(s, 300, 348, 32, count=8, r_center=11, sw=2.4)
    s.append(poly([(236, 546), (364, 546), (344, 586), (256, 586)], fill="white", sw=3.4))
    s.append(poly([(300, 586), (324, 610), (300, 634), (276, 610)], fill="white", sw=3.2))
    s.append(rrect(278, 634, 44, 16, 6, fill="white", sw=3.0))
    s.append(poly([(276, 650), (324, 650), (340, 742), (260, 742)], fill="white", sw=3.6))
    for tx in (276, 292, 308, 324):
        s.append(line(tx, 654, tx, 740, sw=2.2))
    s.append(crescent_moon_poly(104, 152, 42, 32, 16, -8, sw=3.2))
    s.append(poly(star_pts(494, 152, 26, 11, 5), fill="white", sw=2.8))
    s.append(poly(star_pts(98, 566, 20, 8, 5), fill="white", sw=2.6))
    s.append(poly(star_pts(502, 566, 22, 9, 5), fill="white", sw=2.6))
    return s


def draw_19_daruma_wishing_doll():
    """Daruma Wishing Doll Trio — roly-poly Japanese wishing doll framed by blossoms."""
    s = []
    page_frame(s, style=2)
    s.append(rrect(94, 652, 412, 42, 12, fill="white", sw=4.0))
    s.append(rrect(124, 694, 48, 24, 6, fill="white", sw=3.4))
    s.append(rrect(428, 694, 48, 24, 6, fill="white", sw=3.4))
    for mx in (134, 466):
        s.append(oval(mx, 586, 56, 66, fill="white", sw=3.6))
        s.append(oval(mx, 564, 34, 24, fill="white", sw=2.8))
        s.append(oval(mx - 12, 564, 7, 7, fill="white", sw=2.2))
        s.append(oval(mx + 12, 564, 7, 7, fill="white", sw=2.2))
        s.append(arc(mx, 574, 14, 8, 190, 350, sw=2.4))
    s.append(smooth_poly([
        (146, 392), (168, 224), (236, 158), (364, 158), (432, 224), (454, 392),
        (434, 578), (370, 652), (230, 652), (166, 578)
    ], fill="white", sw=4.4))
    s.append(smooth_poly([(194, 306), (228, 228), (372, 228), (406, 306), (392, 396), (300, 424), (208, 396)], fill="white", sw=3.8))
    for sign in (-1, 1):
        s.append(smooth_poly([(300 + sign * 12, 274), (300 + sign * 52, 242), (300 + sign * 92, 266), (300 + sign * 52, 266)], fill="white", sw=3.2))
        ex = 300 + sign * 48
        s.append(oval(ex, 314, 28, 28, fill="white", sw=3.6))
        if sign == -1:
            s.append(oval(ex, 314, 15, 15, fill="black", sw=1.5))
            s.append(oval(ex - 5, 308, 5, 5, fill="white", sw=1.0))
        s.append(smooth_poly([(300 + sign * 10, 360), (300 + sign * 54, 352), (300 + sign * 84, 378), (300 + sign * 44, 382)], fill="white", sw=2.8))
    s.append(oval(300, 336, 12, 16, fill="white", sw=2.8))
    s.append(arc(300, 388, 26, 14, 195, 345, sw=3.4))
    s.append(oval(300, 526, 78, 86, fill="white", sw=3.4))
    s.append(oval(300, 526, 56, 62, fill="white", sw=2.4))
    flower_blossom(s, 300, 526, 36, count=5, r_center=11, sw=2.6)
    for sx in (188, 214, 386, 412):
        s.append(line(sx, 434, sx, 620, sw=2.8))
    flower_blossom(s, 120, 134, 32, count=5, r_center=10, sw=2.8)
    flower_blossom(s, 480, 134, 32, count=5, r_center=10, sw=2.8)
    return s


def draw_20_vietnamese_non_la_lotus():
    """Vietnamese Non La Conical Hat & Lotus — woven palm-leaf hat over river lotuses."""
    s = []
    page_frame(s, style=1)
    for wy in (592, 642, 692):
        s.extend(open_curve([(58, wy), (140, wy - 16), (220, wy + 16), (300, wy - 16), (380, wy + 16), (460, wy - 16), (542, wy)], sw=2.8))
    apex = (284, 128)
    left_rim = (64, 416)
    right_rim = (534, 364)
    s.append(smooth_poly([left_rim, (186, 476), (344, 466), right_rim, (386, 386), (210, 404)], fill="white", sw=4.0))
    s.append(poly([apex, left_rim, (186, 444), (344, 432), right_rim], fill="white", sw=4.4))
    for t in (0.22, 0.40, 0.58, 0.76, 0.90):
        lx = apex[0] + (left_rim[0] - apex[0]) * t
        ly = apex[1] + (left_rim[1] - apex[1]) * t
        rx = apex[0] + (right_rim[0] - apex[0]) * t
        ry = apex[1] + (right_rim[1] - apex[1]) * t
        s.extend(open_curve([(lx, ly), ((lx + rx) * 0.5, (ly + ry) * 0.5 + 22 * t), (rx, ry)], sw=2.4))
    for frac in (0.2, 0.4, 0.6, 0.8):
        bx = left_rim[0] + (right_rim[0] - left_rim[0]) * frac
        by = left_rim[1] + (right_rim[1] - left_rim[1]) * frac + 28 * math.sin(math.pi * frac)
        s.append(line(apex[0], apex[1], bx, by, sw=2.0))
    s.extend(open_curve([(186, 456), (222, 540), (300, 544), (378, 526), (410, 440)], sw=3.6))
    s.append(smooth_poly([(300, 542), (242, 514), (246, 566)], fill="white", sw=3.0))
    s.append(smooth_poly([(300, 542), (358, 514), (354, 566)], fill="white", sw=3.0))
    s.append(oval(300, 542, 12, 12, fill="white", sw=2.8))
    for px, py, rx, ry in ((148, 636, 84, 34), (446, 624, 88, 36)):
        s.append(oval(px, py, rx, ry, fill="white", sw=3.4))
        s.append(line(px, py, px + rx * 0.78, py + 12, sw=2.8))
    for ang, r_out in ((-64, 72), (-32, 86), (0, 94), (32, 86), (64, 72)):
        s.append(lotus_petal(164, 626, 10, r_out, ang - 90, 18, sw=3.0))
    for ang, r_out in ((-55, 62), (-18, 76), (18, 76), (55, 62)):
        s.append(lotus_petal(444, 616, 8, r_out, ang - 90, 18, sw=3.0))
    return s


# === AFRICAN CRAFTS & HERITAGE (21–25) ===

def draw_21_west_african_wood_mask():
    """West African Ceremonial Wood Mask — elongated carved tribal mask with horned crest."""
    s = []
    page_frame(s, style=3)
    for sign in (-1, 1):
        s.append(smooth_poly([
            (300 + sign * 48, 224), (300 + sign * 116, 146),
            (300 + sign * 134, 72), (300 + sign * 78, 124), (300 + sign * 24, 212)
        ], fill="white", sw=4.0))
        for rstep in range(3):
            hx = 300 + sign * (66 + rstep * 18)
            hy = 178 - rstep * 24
            s.append(line(hx - sign * 16, hy - 8, hx + sign * 14, hy + 8, sw=2.4))
    s.append(poly([(278, 224), (322, 224), (314, 134), (300, 106), (286, 134)], fill="white", sw=3.4))
    for i in range(13):
        ang = 18 + i * 12
        p0 = pt(300, 464, 152, ang)
        p1 = pt(300, 464, 232, ang)
        s.append(line(p0[0], p0[1], p1[0], p1[1], sw=3.2))
    s.append(smooth_poly([
        (178, 286), (222, 208), (378, 208), (422, 286),
        (434, 424), (398, 566), (300, 646), (202, 566), (166, 424)
    ], fill="white", sw=4.4))
    s.append(rrect(210, 236, 180, 36, 10, fill="white", sw=3.0))
    for cx in (232, 266, 300, 334, 368):
        s.append(oval(cx, 254, 11, 15, fill="white", sw=2.4))
        s.append(line(cx, 242, cx, 266, sw=1.8))
    s.append(smooth_poly([
        (192, 344), (242, 294), (300, 326), (358, 294), (408, 344),
        (392, 368), (324, 348), (318, 496), (282, 496), (276, 348), (208, 368)
    ], fill="white", sw=3.8))
    for sign in (-1, 1):
        ex = 300 + sign * 64
        s.append(smooth_poly([(ex - 34, 386), (ex, 366), (ex + 34, 386), (ex, 404)], fill="white", sw=3.4))
        s.append(line(ex - 26, 386, ex + 26, 386, sw=2.6))
        for cy in (442, 474, 506):
            s.append(line(300 + sign * 48, cy, 300 + sign * 104, cy - 8, sw=3.0))
    s.append(rrect(246, 534, 108, 36, 12, fill="white", sw=3.6))
    for mx in (268, 290, 310, 332):
        s.append(line(mx, 536, mx, 568, sw=2.4))
    s.append(poly([(264, 594), (336, 594), (300, 628)], fill="white", sw=2.8))
    return s


def draw_22_djembe_goblet_drum():
    """Djembe Goblet Rope Drum — Malian hourglass carved wooden drum with tuning ropes."""
    s = []
    page_frame(s, style=1)
    for sign in (-1, 1):
        for r in (44, 72):
            s.append(arc(300 + sign * 184, 194, r, r, -45 if sign == 1 else 135, 45 if sign == 1 else 225, sw=3.0))
    s.append(smooth_poly([
        (132, 184), (468, 184), (456, 304), (412, 404), (350, 486), (366, 616),
        (398, 712), (202, 712), (234, 616), (250, 486), (188, 404), (144, 304)
    ], fill="white", sw=4.4))
    s.append(oval(300, 184, 168, 48, fill="white", sw=4.2))
    s.append(oval(300, 184, 142, 36, fill="white", sw=2.6))
    s.append(rrect(134, 214, 332, 24, 10, fill="white", sw=3.6))
    s.append(rrect(210, 444, 180, 24, 10, fill="white", sw=3.6))
    for tx, bx in zip([152, 188, 224, 262, 300, 338, 376, 412, 448], [220, 240, 260, 280, 300, 320, 340, 360, 380]):
        s.append(line(tx, 238, bx, 444, sw=2.8))
    s.extend(open_curve([(164, 332), (300, 356), (436, 332)], sw=3.4))
    s.extend(open_curve([(172, 356), (300, 380), (428, 356)], sw=3.4))
    s.append(rrect(244, 514, 112, 26, 6, fill="white", sw=2.8))
    s.append(rrect(224, 636, 152, 36, 8, fill="white", sw=3.0))
    for i in range(4):
        cx = 248 + i * 34
        s.append(poly([(cx - 14, 672), (cx, 640), (cx + 14, 672)], fill="white", sw=2.4))
    for dy in (566, 608):
        s.append(poly([(300, dy - 18), (332, dy), (300, dy + 18), (268, dy)], fill="white", sw=2.6))
    return s


def draw_23_zulu_woven_baskets():
    """Zulu Woven Telephone-Wire Basket Trio — 3 stacked geometric coiled harvest baskets."""
    s = []
    page_frame(s, style=2)
    s.append(oval(300, 706, 224, 26, fill="white", sw=3.6))
    # Bottom bowl basket
    s.append(smooth_poly([(96, 514), (504, 514), (476, 634), (414, 694), (186, 694), (124, 634)], fill="white", sw=4.2))
    s.append(oval(300, 514, 204, 36, fill="white", sw=3.8))
    zig = [(124 + i * 44, 584 if i % 2 == 0 else 638) for i in range(9)]
    for i in range(8):
        s.append(line(zig[i][0], zig[i][1], zig[i + 1][0], zig[i + 1][1], sw=3.6))
    s.append(line(122, 574, 478, 574, sw=2.8))
    s.append(line(146, 650, 454, 650, sw=2.8))
    # Middle globular basket
    s.append(oval(300, 404, 152, 114, fill="white", sw=4.2))
    s.append(oval(300, 314, 96, 26, fill="white", sw=3.6))
    s.append(line(156, 376, 444, 376, sw=2.8))
    s.append(line(156, 446, 444, 446, sw=2.8))
    for dx in (192, 246, 300, 354, 408):
        s.append(poly([(dx - 24, 411), (dx, 380), (dx + 24, 411), (dx, 442)], fill="white", sw=3.0))
        s.append(oval(dx, 411, 8, 8, fill="white", sw=2.2))
    # Top lidded conical basket
    s.append(smooth_poly([(214, 214), (386, 214), (376, 294), (344, 318), (256, 318), (224, 294)], fill="white", sw=4.0))
    s.append(smooth_poly([(206, 216), (252, 134), (300, 102), (348, 134), (394, 216)], fill="white", sw=4.0))
    s.append(oval(300, 94, 16, 16, fill="white", sw=3.2))
    s.append(line(228, 184, 372, 184, sw=2.6))
    s.append(line(252, 148, 348, 148, sw=2.6))
    for tx in (248, 282, 318, 352):
        s.append(poly([(tx - 16, 276), (tx, 232), (tx + 16, 276)], fill="white", sw=2.4))
    return s


def draw_24_maasai_shield_spears():
    """Maasai Cowhide Shield & Crossed Spears — warrior shield with geometric quadrants."""
    s = []
    page_frame(s, style=3)
    for sign in (-1, 1):
        p_top = (300 + sign * 184, 164)
        p_bot = (300 - sign * 184, 686)
        dx, dy = p_bot[0] - p_top[0], p_bot[1] - p_top[1]
        length = math.hypot(dx, dy)
        nx, ny = -dy / length * 7, dx / length * 7
        s.append(poly([
            (p_top[0] + nx, p_top[1] + ny), (p_top[0] - nx, p_top[1] - ny),
            (p_bot[0] - nx, p_bot[1] - ny), (p_bot[0] + nx, p_bot[1] + ny)
        ], fill="white", sw=3.4))
        tip = (300 + sign * 224, 82)
        base = (300 + sign * 156, 220)
        s.append(poly([tip, (p_top[0] + nx * 3.0, p_top[1] + ny * 3.0), base, (p_top[0] - nx * 3.0, p_top[1] - ny * 3.0)], fill="white", sw=3.8))
        s.append(line(tip[0], tip[1], base[0], base[1], sw=2.4))
        tail = (300 - sign * 212, 738)
        s.append(poly([tail, (p_bot[0] + nx * 1.8, p_bot[1] + ny * 1.8), (p_bot[0] - nx * 1.8, p_bot[1] - ny * 1.8)], fill="white", sw=3.2))
    s.append(smooth_poly([(300, 114), (424, 212), (452, 400), (424, 588), (300, 686), (176, 588), (148, 400), (176, 212)], fill="white", sw=4.6))
    s.append(smooth_poly([(300, 140), (402, 228), (426, 400), (402, 572), (300, 660), (198, 572), (174, 400), (198, 228)], fill="white", sw=3.0))
    s.append(rrect(284, 146, 32, 508, 8, fill="white", sw=3.0))
    s.append(rrect(176, 384, 248, 32, 8, fill="white", sw=3.0))
    for qx, qy, a0, a1 in ((234, 286, -60, 60), (366, 286, 120, 240), (234, 514, -60, 60), (366, 514, 120, 240)):
        s.append(arc(qx, qy, 44, 68, a0, a1, sw=4.0))
        s.append(oval(qx, qy, 16, 16, fill="white", sw=2.8))
    s.append(oval(300, 400, 44, 58, fill="white", sw=3.8))
    s.append(poly([(300, 356), (330, 400), (300, 444), (270, 400)], fill="white", sw=2.8))
    s.append(oval(300, 400, 12, 12, fill="white", sw=2.2))
    return s


def draw_25_ndebele_painted_homestead():
    """Ndebele Geometric Painted Homestead — stepped courtyard wall & thatched rondavel."""
    s = []
    page_frame(s, style=1)
    s.append(oval(472, 126, 38, 38, fill="white", sw=3.4))
    for i in range(8):
        p0 = pt(472, 126, 46, i * 45)
        p1 = pt(472, 126, 62, i * 45)
        s.append(line(p0[0], p0[1], p1[0], p1[1], sw=2.8))
    s.append(rrect(86, 98, 128, 32, 16, fill="white", sw=2.8))
    s.append(poly([(136, 364), (300, 164), (464, 364)], fill="white", sw=4.2))
    s.append(oval(300, 156, 18, 14, fill="white", sw=3.2))
    for ty, half_w in ((228, 52), (278, 92), (324, 132)):
        s.append(line(300 - half_w, ty, 300 + half_w, ty, sw=2.6))
    s.append(rrect(164, 364, 272, 126, 4, fill="white", sw=3.8))
    for wx in (202, 344):
        s.append(rrect(wx, 392, 54, 54, 6, fill="white", sw=3.0))
        s.append(line(wx + 27, 392, wx + 27, 446, sw=2.4))
        s.append(line(wx, 419, wx + 54, 419, sw=2.4))
    s.append(poly([(54, 718), (54, 486), (118, 486), (118, 450), (192, 450), (192, 486), (246, 486), (246, 718)], fill="white", sw=4.2))
    s.append(poly([(354, 718), (354, 486), (408, 486), (408, 450), (482, 450), (482, 486), (546, 486), (546, 718)], fill="white", sw=4.2))
    s.append(rrect(246, 464, 108, 254, 6, fill="white", sw=3.8))
    arch_pts = [(264, 718)] + [(300 + 36 * math.cos(math.radians(a)), 558 + 38 * math.sin(math.radians(a))) for a in range(180, 361, 18)] + [(336, 718)]
    s.append(poly(arch_pts, fill="white", sw=3.6))
    s.append(rrect(264, 478, 72, 26, 6, fill="white", sw=2.6))
    for base_x in (68, 368):
        s.append(rrect(base_x, 514, 164, 86, 4, fill="white", sw=3.2))
        s.append(poly([
            (base_x, 557), (base_x + 42, 514), (base_x + 82, 557), (base_x + 122, 514),
            (base_x + 164, 557), (base_x + 122, 600), (base_x + 82, 557), (base_x + 42, 600)
        ], fill="white", sw=2.6))
        s.append(rrect(base_x, 616, 164, 84, 4, fill="white", sw=3.2))
        s.append(poly([(base_x, 700), (base_x + 82, 620), (base_x + 164, 700)], fill="white", sw=2.8))
        s.append(poly([(base_x + 38, 700), (base_x + 82, 654), (base_x + 126, 700)], fill="white", sw=2.4))
    return s


PART_1A_ITEMS = [
    ("Diwali Brass Oil Lamp & Flame", "South Asian Heritage", draw_01_diwali_standing_lamp),
    ("Festival Decorated Temple Elephant", "South Asian Heritage", draw_02_festival_temple_elephant),
    ("Sacred Coconut Kalash Pot", "South Asian Heritage", draw_03_sacred_kalash_pot),
    ("Rajasthani Camel Caravan", "South Asian Heritage", draw_04_rajasthani_camel),
    ("Kathakali Classical Dance Crown", "South Asian Heritage", draw_05_kathakali_dance_crown),
    ("Indian Auto-Rickshaw Parade", "South Asian Heritage", draw_06_indian_auto_rickshaw),
    ("Bengali Clay Durga Conch & Drum", "South Asian Heritage", draw_07_bengali_dhak_drum),
    ("Himalayan Prayer Wheel & Flags", "South Asian Heritage", draw_08_himalayan_prayer_wheel),
    ("Marigold Toran Doorway Garland", "South Asian Heritage", draw_09_marigold_toran_doorway),
    ("Jaipur Painted Clay Matka Pots", "South Asian Heritage", draw_10_jaipur_clay_matka_pots),
    ("Japanese Paper Folding Fan", "East Asian Traditions", draw_11_japanese_folding_fan),
    ("Chinese Lion Dance Head", "East Asian Traditions", draw_12_chinese_lion_dance),
    ("Japanese Ceramic Matcha Tea Set", "East Asian Traditions", draw_13_japanese_matcha_tea_set),
    ("Koinobori Carp Windsock Pole", "East Asian Traditions", draw_14_koinobori_carp_windsock),
    ("Traditional Bamboo Paper Parasol", "East Asian Traditions", draw_15_bamboo_paper_parasol),
    ("Lucky Beckoning Maneki-Neko Cat", "East Asian Traditions", draw_16_maneki_neko_cat),
    ("Korean Hanbok Royal Hairpin & Drum", "East Asian Traditions", draw_17_korean_janggu_drum),
    ("Chinese Moon-Festival Paper Lantern", "East Asian Traditions", draw_18_chinese_festival_lantern),
    ("Daruma Wishing Doll Trio", "East Asian Traditions", draw_19_daruma_wishing_doll),
    ("Vietnamese Non La Conical Hat & Lotus", "East Asian Traditions", draw_20_vietnamese_non_la_lotus),
    ("West African Ceremonial Wood Mask", "African Crafts & Heritage", draw_21_west_african_wood_mask),
    ("Djembe Goblet Rope Drum", "African Crafts & Heritage", draw_22_djembe_goblet_drum),
    ("Zulu Woven Telephone-Wire Basket Trio", "African Crafts & Heritage", draw_23_zulu_woven_baskets),
    ("Maasai Cowhide Shield & Crossed Spears", "African Crafts & Heritage", draw_24_maasai_shield_spears),
    ("Ndebele Geometric Painted Homestead", "African Crafts & Heritage", draw_25_ndebele_painted_homestead),
]
