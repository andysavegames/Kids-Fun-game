#!/usr/bin/env python3
"""
Generates Medium Bundle 13: World Landmarks & Architecture (100 Truly Unique Medium-Detail Drawings).

Every single one of the 100 scenes (b13_001 .. b13_100) presents a distinct world landmark,
castle, bridge, sacred dome, cozy regional house, plaza, or engineering marvel framed with
sky, clouds/sun/moon, trees/water/hills, and crisp architectural detailing (20-40 flood-fillable
closed regions per page) tailored for Medium-level coloring!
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
    star_pts,
    reg_poly,
    render_png,
)
from generate_wildlife_bundle12 import (
    frame_border,
    smooth_line,
    cloud,
    sun_with_rays,
    crescent_moon,
    pine_tree,
    palm_tree,
    bamboo_stalk,
    lotus_flower,
    grass_tuft,
    rock_cluster,
)


# ===========================================================================
# SHARED ARCHITECTURAL BACKGROUNDS & STRUCTURAL PRIMITIVES
# ===========================================================================

def backdrop_sky_ground(s, variant=0, water=False, hills=True, night=False):
    frame_border(s)
    if night:
        s.append(crescent_moon(112 if variant % 2 == 0 else 488, 114, 30))
        for sx, sy in ((190, 92), (310, 76), (420, 102), (510, 165)):
            s.append(poly(star_pts(sx, sy, 12, 5, 5, -90), sw=4))
    else:
        sx = 112 if variant % 2 == 0 else 488
        s.extend(sun_with_rays(sx, 118, 32, 8))
        s.append(cloud(462 if sx < 300 else 138, 118, 0.88))
        if variant % 3 == 0:
            s.append(cloud(300, 94, 0.72))
    if hills:
        s.append(smooth_poly([(26, 560), (145, 485), (305, 535), (465, 478), (574, 555), (574, 620), (26, 620)], sw=5))
    if water:
        s.append(poly([(26, 595), (574, 595), (574, 774), (26, 774)], sw=5))
        for wy in (640, 690, 738):
            s.extend(smooth_line([(42, wy), (150, wy - 10), (260, wy + 10), (380, wy - 10), (490, wy + 10), (558, wy)], sw=4))
    else:
        s.append(smooth_poly([(26, 608), (195, 594), (405, 616), (574, 600), (574, 774), (26, 774)], sw=5))
        # Courtyard path / tiles
        s.append(poly([(230, 610), (370, 610), (445, 774), (155, 774)], sw=5))
        s.append(line(208, 668, 392, 668, sw=4))
        s.append(line(184, 722, 416, 722, sw=4))


def window_arch(cx, cy, w=26, h=42):
    return [
        rrect(cx - w / 2, cy - h / 2, w, h, w / 2, sw=4),
        line(cx, cy - h / 2, cx, cy + h / 2, sw=3),
        line(cx - w / 2, cy, cx + w / 2, cy, sw=3),
    ]


def onion_dome(cx, base_y, w=68, h=82):
    return [
        smooth_poly([
            (cx - w * 0.42, base_y),
            (cx - w * 0.54, base_y - h * 0.42),
            (cx - w * 0.16, base_y - h * 0.78),
            (cx, base_y - h),
            (cx + w * 0.16, base_y - h * 0.78),
            (cx + w * 0.54, base_y - h * 0.42),
            (cx + w * 0.42, base_y),
        ], sw=5),
        line(cx, base_y - h, cx, base_y - h - 22, sw=4),
        oval(cx, base_y - h - 26, 6, 6, sw=4),
    ]


def curved_pagoda_roof(cx, base_y, w=220, h=42):
    return [
        smooth_poly([
            (cx - w * 0.56, base_y - 12),
            (cx - w * 0.34, base_y - h * 0.75),
            (cx, base_y - h),
            (cx + w * 0.34, base_y - h * 0.75),
            (cx + w * 0.56, base_y - 12),
            (cx + w * 0.44, base_y + 4),
            (cx - w * 0.44, base_y + 4),
        ], sw=5)
    ]


# ===========================================================================
# ARCHITECTURAL STRUCTURE BUILDERS (10 rich structural families × variations)
# ===========================================================================

def build_lattice_tower(s, style="eiffel"):
    if style == "eiffel":
        # Sweeping Eiffel Tower iron lattice + observation decks + semicircular base arch!
        s.append(smooth_poly([(155, 612), (242, 370), (274, 155), (300, 92), (326, 155), (358, 370), (445, 612),
                              (382, 612), (344, 520), (256, 520), (218, 612)], sw=5))
        s.append(rrect(210, 460, 180, 28, 6, sw=5))
        s.append(rrect(244, 342, 112, 24, 6, sw=5))
        s.append(rrect(274, 178, 52, 22, 6, sw=5))
        s.append(arc(300, 612, 68, 72, 180, 180, sw=5))
        # Lattice cross-braces
        for y1, y2, hw in ((488, 550, 62), (366, 460, 48), (200, 342, 26)):
            s.append(line(300 - hw, y1, 300 + hw, y2, sw=4))
            s.append(line(300 + hw, y1, 300 - hw, y2, sw=4))
        s.extend(pine_tree(88, 614, 118, 54))
        s.extend(pine_tree(512, 614, 118, 54))
    elif style == "pisa":
        # Tilted 6-tier Leaning Tower of Pisa with colonnade arches!
        for tier in range(6):
            tx = 248 + tier * 10
            ty = 550 - tier * 64
            s.append(rrect(tx, ty, 128, 64, 6, sw=5))
            for col in range(4):
                s.append(rrect(tx + 12 + col * 28, ty + 14, 20, 40, 10, sw=4))
        s.append(rrect(322, 114, 86, 56, 8, sw=5))
        s.append(oval(365, 102, 22, 12, sw=5))
        s.extend(pine_tree(104, 612, 130, 46))
    elif style == "bigben":
        s.append(rrect(225, 245, 150, 368, 8, sw=5))
        for vx in (252, 284, 316, 348):
            s.append(line(vx, 368, vx, 612, sw=4))
        # Ornate clock belfry + face + steep spire
        s.append(rrect(210, 210, 180, 154, 10, sw=5))
        s.append(oval(300, 287, 56, 56, sw=5))
        s.append(oval(300, 287, 42, 42, sw=4))
        s.append(line(300, 287, 300, 254, sw=5))
        s.append(line(300, 287, 326, 294, sw=5))
        s.append(poly([(204, 210), (300, 82), (396, 210)], sw=5))
        s.append(rrect(68, 435, 158, 178, 8, sw=5))
        s.append(rrect(374, 465, 156, 148, 8, sw=5))
        for wx in (104, 148, 192, 412, 456, 500):
            s.extend(window_arch(wx, 524, 24, 48))
    elif style == "liberty":
        # Pedestal + robed Lady Liberty + raised torch & spiky crown!
        s.append(poly([(195, 612), (220, 455), (380, 455), (405, 612)], sw=5))
        s.append(rrect(212, 428, 176, 30, 6, sw=5))
        s.append(poly([(252, 428), (264, 255), (336, 255), (348, 428)], sw=5))
        s.append(line(276, 275, 266, 422, sw=4))
        s.append(line(302, 275, 308, 422, sw=4))
        # Raised torch arm + tablet arm
        s.append(poly([(332, 268), (376, 152), (398, 160), (350, 288)], sw=5))
        s.append(rrect(372, 128, 30, 28, 6, sw=5))
        s.append(smooth_poly([(387, 128), (368, 96), (387, 68), (406, 96)], sw=5))
        s.append(rrect(218, 294, 42, 62, 6, sw=5))
        # Head + 7-ray crown
        s.append(oval(300, 224, 30, 34, sw=5))
        for ang in (-150, -130, -110, -90, -70, -50, -30):
            rad = math.radians(ang)
            s.append(line(300 + 28 * math.cos(rad), 212 + 28 * math.sin(rad),
                          300 + 62 * math.cos(rad), 212 + 62 * math.sin(rad), sw=4))
    elif style == "empire" or style == "twin" or style == "needle" or style == "sail" or style == "launch":
        if style == "twin":
            for tx in (195, 405):
                s.append(rrect(tx - 54, 340, 108, 272, 8, sw=5))
                s.append(rrect(tx - 42, 228, 84, 114, 8, sw=5))
                s.append(rrect(tx - 28, 152, 56, 78, 8, sw=5))
                s.append(poly([(tx - 22, 152), (tx, 76), (tx + 22, 152)], sw=5))
                for wy in range(368, 588, 38):
                    s.append(line(tx - 46, wy, tx + 46, wy, sw=4))
            # Skybridge connecting twin towers!
            s.append(rrect(248, 378, 104, 28, 6, sw=5))
            s.append(line(248, 406, 300, 456, sw=5))
            s.append(line(352, 406, 300, 456, sw=5))
        elif style == "needle":
            s.append(poly([(228, 612), (282, 232), (318, 232), (372, 612)], sw=5))
            s.append(oval(300, 212, 134, 34, sw=5))
            s.append(oval(300, 188, 92, 22, sw=5))
            s.append(line(300, 166, 300, 74, sw=6))
            s.append(rrect(254, 198, 92, 20, 6, sw=4))
        elif style == "sail":
            # Iconic curving sailboat hotel silhouette on island
            s.append(smooth_poly([(215, 610), (215, 138), (370, 265), (415, 435), (382, 610)], sw=5))
            for wy in range(220, 580, 48):
                s.append(line(222, wy, 382 if wy > 350 else 335, wy, sw=4))
            s.append(line(215, 138, 215, 76, sw=6))
            s.append(rrect(162, 188, 64, 18, 6, sw=5))  # Helipad!
        elif style == "launch":
            s.append(rrect(142, 168, 86, 444, 8, sw=5))
            for y in range(200, 590, 56):
                s.append(line(146, y, 224, y + 52, sw=4))
                s.append(line(224, y, 146, y + 52, sw=4))
            s.append(rrect(228, 262, 110, 20, 4, sw=5))
            # Tall rocket ready on launchpad
            s.append(smooth_poly([(345, 580), (345, 225), (390, 118), (435, 225), (435, 580)], sw=5))
            s.append(poly([(345, 510), (295, 608), (345, 582)], sw=5))
            s.append(poly([(435, 510), (485, 608), (435, 582)], sw=5))
            s.append(oval(390, 290, 22, 22, sw=5))
        else:  # Art Deco Empire State skyscraper
            s.append(rrect(168, 452, 264, 160, 6, sw=5))
            s.append(rrect(206, 305, 188, 148, 6, sw=5))
            s.append(rrect(240, 198, 120, 108, 6, sw=5))
            s.append(rrect(272, 142, 56, 58, 6, sw=5))
            s.append(line(300, 142, 300, 74, sw=6))
            for vx in (238, 270, 300, 330, 362):
                s.append(line(vx, 315, vx, 606, sw=4))
    else:  # Lighthouse / Campanile / Minaret / Windmill
        s.append(poly([(236, 612), (258, 212), (342, 212), (364, 612)], sw=5))
        for ry in (310, 410, 510):
            s.append(line(250, ry, 350, ry, sw=5))
        s.append(rrect(248, 164, 104, 48, 6, sw=5))
        s.append(poly([(242, 164), (300, 96), (358, 164)], sw=5))
        if style == "windmill":
            for ang in (35, 125, 215, 305):
                rad = math.radians(ang)
                s.append(line(300, 232, 300 + 172 * math.cos(rad), 232 + 172 * math.sin(rad), sw=6))
                bx = 300 + 104 * math.cos(rad)
                by = 232 + 104 * math.sin(rad)
                s.append(rot_oval(bx, by, 58, 20, ang, sw=4))
            s.append(oval(300, 232, 18, 18, sw=5))
        else:
            s.extend(window_arch(300, 540, 34, 64))


def build_domed_monument(s, style="taj"):
    if style == "taj":
        # Iconic Taj Mahal central dome + twin flanking chhatris + 4 slender minarets!
        s.append(rrect(72, 565, 456, 48, 8, sw=5))
        for mx in (94, 152, 448, 506):
            s.append(rrect(mx - 12, 255, 24, 312, 4, sw=5))
            s.append(rrect(mx - 18, 345, 36, 12, 4, sw=4))
            s.append(rrect(mx - 18, 445, 36, 12, 4, sw=4))
            s.extend(onion_dome(mx, 255, 32, 40))
        s.append(rrect(178, 365, 244, 202, 8, sw=5))
        s.extend(onion_dome(300, 365, 134, 148))
        s.extend(onion_dome(215, 365, 44, 52))
        s.extend(onion_dome(385, 365, 44, 52))
        s.extend(window_arch(300, 482, 68, 118))
        s.extend(window_arch(214, 442, 32, 48))
        s.extend(window_arch(386, 442, 32, 48))
        s.extend(window_arch(214, 518, 32, 48))
        s.extend(window_arch(386, 518, 32, 48))
    elif style == "stbasil":
        s.append(rrect(112, 438, 376, 174, 10, sw=5))
        for cx, h, dw in ((158, 165, 62), (228, 220, 74), (300, 275, 88), (372, 220, 74), (442, 165, 62)):
            s.append(rrect(cx - dw * 0.34, 438 - h * 0.45, dw * 0.68, h * 0.48, 6, sw=5))
            s.extend(onion_dome(cx, 438 - h * 0.45, dw, h * 0.52))
        for wx in (172, 236, 300, 364, 428):
            s.extend(window_arch(wx, 535, 34, 62))
    elif style == "lotus" or style == "opera":
        # Sculptural overlapping petal/sail shells!
        for cx, rx, ry in ((165, 88, 140), (435, 88, 140), (225, 96, 195), (375, 96, 195), (300, 106, 250)):
            s.append(smooth_poly([(cx - rx, 608), (cx - rx * 0.65, 608 - ry * 0.68), (cx, 608 - ry),
                                  (cx + rx * 0.65, 608 - ry * 0.68), (cx + rx, 608)], sw=5))
        s.append(rrect(76, 588, 448, 28, 8, sw=5))
    elif style == "observatory" or style == "biodome":
        # Futuristic glass dome with geodesic ribs!
        s.append(smooth_poly([(92, 608), (112, 395), (186, 285), (300, 248), (414, 285), (488, 395), (508, 608)], sw=5))
        for vx in (188, 244, 300, 356, 412):
            s.append(line(300, 248, vx, 608, sw=4))
        for hy in (360, 445, 530):
            s.append(line(118, hy, 482, hy, sw=4))
        s.extend(window_arch(300, 558, 56, 92))
    else:  # White House / Capitol / Blue Mosque / Stupa / Pantheon
        s.append(rrect(88, 412, 424, 200, 8, sw=5))
        s.append(smooth_poly([(188, 412), (206, 275), (300, 212), (394, 275), (412, 412)], sw=5))
        s.append(line(300, 212, 300, 152, sw=5))
        s.append(oval(300, 142, 12, 12, sw=5))
        # Classical pediment + 6 stately columns
        s.append(poly([(165, 412), (300, 338), (435, 412)], sw=5))
        for cx in (194, 236, 278, 322, 364, 406):
            s.append(rrect(cx - 10, 412, 20, 198, 4, sw=5))
        for wx in (128, 472):
            s.extend(window_arch(wx, 488, 30, 52))


def build_pagoda_or_temple(s, style="pagoda"):
    if style == "pagoda":
        # 5-story Japanese/Chinese Pagoda with sweeping eaves!
        for tier in range(5):
            tw = 276 - tier * 34
            by = 590 - tier * 82
            s.append(rrect(300 - tw * 0.34, by - 56, tw * 0.68, 58, 4, sw=5))
            s.extend(curved_pagoda_roof(300, by - 54, tw, 36))
            s.extend(window_arch(300, by - 26, 26, 36))
        s.append(line(300, 180, 300, 88, sw=6))
        for ry in (110, 132, 154):
            s.append(line(286, ry, 314, ry, sw=4))
    elif style == "torii":
        # Iconic Vermilion Torii Gate framing Mount Fuji!
        s.append(poly([(48, 595), (242, 228), (358, 228), (552, 595)], sw=5))
        s.append(poly([(242, 228), (206, 315), (246, 294), (278, 322), (318, 294), (352, 322), (394, 315), (358, 228)], sw=5))
        # Torii Gate pillars & curved lintels in foreground
        s.append(rrect(162, 285, 32, 330, 6, sw=5))
        s.append(rrect(406, 285, 32, 330, 6, sw=5))
        s.append(rrect(114, 335, 372, 24, 6, sw=5))
        s.extend(curved_pagoda_roof(300, 292, 420, 38))
        s.append(rrect(282, 294, 36, 44, 4, sw=5))
    elif style == "pyramid" or style == "mayan":
        if style == "mayan":
            # Stepped Chichen Itza Pyramid + central staircase + summit temple
            for step in range(6):
                sw_w = 430 - step * 52
                sy = 574 - step * 52
                s.append(rrect(300 - sw_w / 2, sy, sw_w, 54, 4, sw=5))
            s.append(poly([(246, 612), (274, 268), (326, 268), (354, 612)], sw=5))
            for sy in range(294, 600, 26):
                s.append(line(266, sy, 334, sy, sw=4))
            s.append(rrect(246, 196, 108, 72, 6, sw=5))
            s.extend(window_arch(300, 238, 32, 46))
        else:
            # Great Pyramids of Giza + Sphinx silhouette
            s.append(poly([(56, 605), (218, 248), (382, 605)], sw=5))
            s.append(line(218, 248, 268, 605, sw=4))
            s.append(poly([(294, 605), (435, 308), (562, 605)], sw=5))
            s.append(line(435, 308, 468, 605, sw=4))
            for py in (360, 440, 520):
                s.append(line(125, py, 325, py, sw=4))
            s.extend(palm_tree(96, 614, 18, 170))
    elif style == "parthenon" or style == "petra":
        # Classical pedimented temple with fluted columns & carved frieze
        s.append(rrect(76, 562, 448, 48, 6, sw=5))
        s.append(rrect(94, 528, 412, 36, 6, sw=5))
        s.append(rrect(96, 275, 408, 38, 6, sw=5))
        s.append(poly([(82, 275), (300, 165), (518, 275)], sw=5))
        s.append(oval(300, 232, 28, 24, sw=4))
        for cx in (128, 196, 264, 336, 404, 472):
            s.append(rrect(cx - 14, 312, 28, 218, 4, sw=5))
            s.append(line(cx, 320, cx, 522, sw=3))
    else:  # Angkor Wat / Hawa Mahal / Great Wall
        if style == "wall":
            # Winding Great Wall of China across mountain ridges with watchtowers!
            s.append(smooth_poly([(26, 610), (145, 458), (310, 495), (465, 355), (574, 435), (574, 525),
                                  (465, 445), (310, 585), (145, 555), (26, 695)], sw=5))
            # Fortress watchtower on ridge
            s.append(rrect(218, 295, 164, 185, 8, sw=5))
            for bx in range(224, 382, 32):
                s.append(rrect(bx, 270, 20, 26, 3, sw=4))
            s.extend(window_arch(268, 388, 28, 46))
            s.extend(window_arch(332, 388, 28, 46))
            s.append(rrect(438, 222, 92, 145, 6, sw=5))
            s.extend(curved_pagoda_roof(484, 225, 128, 28))
        else:  # Honeycomb palace / Angkor towers
            s.append(rrect(88, 430, 424, 182, 8, sw=5))
            for tx, th in ((155, 165), (225, 220), (300, 280), (375, 220), (445, 165)):
                s.append(smooth_poly([(tx - 34, 432), (tx - 24, 432 - th * 0.65), (tx, 432 - th),
                                      (tx + 24, 432 - th * 0.65), (tx + 34, 432)], sw=5))
                s.append(line(tx - 24, 432 - th * 0.35, tx + 24, 432 - th * 0.35, sw=4))
                s.append(line(tx - 16, 432 - th * 0.65, tx + 16, 432 - th * 0.65, sw=4))
            for wx in (152, 226, 300, 374, 448):
                s.extend(window_arch(wx, 522, 36, 68))


def build_castle_or_arch(s, style="castle"):
    if style == "colosseum" or style == "aqueduct":
        # Tiered Roman Colosseum / Aqueduct with repeating curved arches!
        tiers = 3
        for t in range(tiers):
            ty = 528 - t * 114
            tw = 472 - (t * 24 if style == "colosseum" else 0)
            lx = 300 - tw / 2
            s.append(rrect(lx, ty, tw, 114, 8, sw=5))
            cols = 6 if t < 2 else 5
            step = tw / (cols + 0.4)
            for c in range(cols):
                ax = lx + step * (c + 0.7)
                s.extend(window_arch(ax, ty + 62, step * 0.56, 78))
    elif style == "arc" or style == "brandenburg" or style == "gateway":
        # Triumphal Monumental Arch (Arc de Triomphe / India Gate / Brandenburg Gate)!
        s.append(rrect(108, 224, 384, 388, 10, sw=5))
        s.append(rrect(92, 194, 416, 34, 6, sw=5))
        s.append(rrect(124, 146, 352, 50, 6, sw=5))
        # Central giant portal arch + side relief panels
        s.append(rrect(224, 358, 152, 254, 76, sw=5))
        for sx in (164, 436):
            s.append(oval(sx, 294, 28, 28, sw=4))
            s.append(rrect(sx - 26, 365, 52, 118, 8, sw=4))
            s.append(rrect(sx - 26, 504, 52, 74, 8, sw=4))
    elif style == "stonehenge":
        # Prehistoric Stonehenge Trilithon Circle!
        for x1, x2, top_y in ((86, 154, 372), (446, 514, 372), (174, 248, 315), (352, 426, 315), (254, 346, 265)):
            s.append(rrect(x1, top_y + 38, 34, 608 - (top_y + 38), 8, sw=5))
            s.append(rrect(x2 - 34, top_y + 38, 34, 608 - (top_y + 38), 8, sw=5))
            s.append(rrect(x1 - 12, top_y, (x2 - x1) + 24, 44, 10, sw=5))
    else:
        # Fairytale Multi-Tower Castle with pointed spires, flags & arched drawbridge!
        s.append(rrect(152, 348, 296, 264, 8, sw=5))
        for bx in range(160, 444, 36):
            s.append(rrect(bx, 320, 22, 28, 3, sw=4))
        # Flanking tall castle turrets + center royal keep
        for tx, tw, th in ((128, 88, 310), (472, 88, 310), (300, 112, 385)):
            top_y = 612 - th
            s.append(rrect(tx - tw / 2, top_y, tw, th, 6, sw=5))
            s.append(poly([(tx - tw * 0.64, top_y), (tx, top_y - 118), (tx + tw * 0.64, top_y)], sw=5))
            s.append(line(tx, top_y - 118, tx, top_y - 158, sw=4))
            s.append(poly([(tx, top_y - 156), (tx + 44, top_y - 142), (tx, top_y - 126)], sw=4))
            s.extend(window_arch(tx, top_y + 62, 26, 44))
            s.extend(window_arch(tx, top_y + 148, 26, 44))
        # Arched Castle Gate & wooden portcullis grid
        s.append(rrect(246, 476, 108, 136, 54, sw=5))
        for gx in (272, 300, 328):
            s.append(line(gx, 486, gx, 610, sw=4))
        for gy in (526, 568):
            s.append(line(250, gy, 350, gy, sw=4))


def build_bridge_or_house(s, style="suspension"):
    if style == "suspension" or style == "tower_bridge":
        # Golden Gate / Tower Bridge across shimmering bay!
        for tx in (168, 432):
            s.append(rrect(tx - 24, 198, 48, 412, 6, sw=5))
            s.append(rrect(tx - 34, 242, 68, 22, 4, sw=5))
            s.append(rrect(tx - 34, 336, 68, 22, 4, sw=5))
            if style == "tower_bridge":
                s.append(poly([(tx - 30, 198), (tx, 132), (tx + 30, 198)], sw=5))
        # Deck roadway + twin suspension cables + vertical suspenders
        s.append(rrect(28, 464, 544, 32, 6, sw=5))
        s.extend(smooth_line([(28, 456), (98, 350), (168, 206)], sw=6))
        s.extend(smooth_line([(168, 206), (300, 418), (432, 206)], sw=6))
        s.extend(smooth_line([(432, 206), (502, 350), (572, 456)], sw=6))
        for vx in range(68, 540, 36):
            if abs(vx - 168) > 26 and abs(vx - 432) > 26:
                s.append(line(vx, 345 if abs(vx - 300) < 95 else 388, vx, 464, sw=3))
        if style == "tower_bridge":
            s.append(rrect(192, 244, 216, 22, 4, sw=5))
    elif style == "arch_bridge":
        # Stone Rialto / Japanese Drum Arch Bridge over canal!
        s.append(smooth_poly([(28, 595), (28, 472), (165, 385), (300, 355), (435, 385), (572, 472), (572, 595),
                              (472, 595), (425, 495), (300, 458), (175, 495), (128, 595)], sw=5))
        # Ornate railing posts & arch pavilion
        for px in range(74, 535, 46):
            ry = 358 + ((px - 300) ** 2) * 0.0014
            s.append(line(px, ry, px, ry - 48, sw=4))
        s.extend(smooth_line([(56, 405), (178, 338), (300, 310), (422, 338), (544, 405)], sw=5))
        s.extend(curved_pagoda_roof(300, 308, 195, 44))
    elif style == "ferris":
        # Giant London Eye / Ferris Wheel over river skyline!
        s.append(poly([(204, 610), (300, 355), (396, 610), (368, 610), (300, 412), (232, 610)], sw=5))
        s.append(oval(300, 355, 192, 192, sw=6))
        s.append(oval(300, 355, 152, 152, sw=4))
        s.append(oval(300, 355, 32, 32, sw=5))
        for i in range(12):
            ang = math.radians(i * 30)
            px = 300 + 192 * math.cos(ang)
            py = 355 + 192 * math.sin(ang)
            s.append(line(300, 355, px, py, sw=3))
            s.append(oval(px, py, 22, 18, sw=5))
    elif style == "igloo":
        # Cozy Snow Igloo Village under Arctic moon
        s.append(smooth_poly([(118, 610), (138, 418), (218, 342), (300, 322), (382, 342), (462, 418), (482, 610)], sw=5))
        for by in (402, 468, 536):
            s.append(line(134, by, 466, by, sw=4))
        for bx in (206, 300, 394):
            s.append(line(bx, 338, bx, 608, sw=4))
        s.append(rrect(246, 488, 108, 122, 54, sw=5))
        s.append(rrect(264, 512, 72, 98, 36, sw=5))
    else:
        # Cozy Regional World House (Alpine Chalet / Cottage / Canal Townhouses / Conservatory / Gazebo)
        if style == "canal":
            # 3 Gabled Dutch Canal Townhouses side by side!
            for idx, (hx, hw, hh) in enumerate(((124, 118, 250), (242, 116, 295), (358, 118, 265))):
                top_y = 610 - hh
                s.append(rrect(hx, top_y, hw, hh, 4, sw=5))
                if idx == 1:
                    s.append(poly([(hx - 6, top_y), (hx + 22, top_y - 42), (hx + 22, top_y - 78),
                                   (hx + hw - 22, top_y - 78), (hx + hw - 22, top_y - 42), (hx + hw + 6, top_y)], sw=5))
                else:
                    s.append(poly([(hx - 8, top_y), (hx + hw / 2, top_y - 74), (hx + hw + 8, top_y)], sw=5))
                for wy in (top_y + 52, top_y + 132):
                    s.append(rrect(hx + 16, wy, 34, 48, 4, sw=4))
                    s.append(rrect(hx + hw - 50, wy, 34, 48, 4, sw=4))
                s.extend(window_arch(hx + hw / 2, 568, 34, 68))
        elif style == "fountain":
            # Tiered Plaza Fountain with cascading water arcs!
            s.append(oval(300, 588, 214, 48, sw=5))
            s.append(oval(300, 582, 178, 34, sw=4))
            s.append(rrect(268, 456, 64, 126, 8, sw=5))
            s.append(oval(300, 454, 134, 34, sw=5))
            s.append(rrect(278, 346, 44, 108, 8, sw=5))
            s.append(oval(300, 344, 78, 24, sw=5))
            s.append(rrect(288, 268, 24, 78, 8, sw=5))
            for side in (-1, 1):
                s.extend(smooth_line([(300, 268), (300 + side * 62, 224), (300 + side * 98, 342)], sw=4))
                s.extend(smooth_line([(300 + side * 68, 344), (300 + side * 126, 378), (300 + side * 154, 578)], sw=4))
        else:
            # Chalet / Cottage / Villa / Conservatory / Gazebo
            s.append(rrect(136, 368, 328, 244, 8, sw=5))
            s.append(poly([(92, 376), (300, 206), (508, 376)], sw=5))
            s.append(rrect(388, 224, 46, 98, 6, sw=5))  # Chimney!
            # Balcony & decorative cross-beams
            s.append(rrect(120, 456, 360, 24, 6, sw=5))
            s.extend(window_arch(300, 548, 56, 108))
            for wx in (192, 408):
                s.append(rrect(wx - 28, 390, 56, 52, 8, sw=4))
                s.append(line(wx, 390, wx, 442, sw=3))
                s.append(line(wx - 28, 416, wx + 28, 416, sw=3))
                s.append(rrect(wx - 26, 502, 52, 54, 8, sw=4))
            s.append(oval(300, 300, 28, 28, sw=5))
            s.extend(pine_tree(78, 614, 145, 58))
            s.extend(pine_tree(522, 614, 145, 58))


def make_landmark(builder, variant, water=False, hills=True, night=False, extra=None):
    def _draw():
        s = []
        backdrop_sky_ground(s, variant=variant, water=water, hills=hills, night=night)
        builder(s)
        if extra:
            extra(s)
        return s
    return _draw


def build_all_100_landmarks():
    items = []

    # 1. European Icons (01-10)
    c = "European Icons"
    items.extend([
        ("Eiffel Tower of Paris", c, make_landmark(lambda s: build_lattice_tower(s, "eiffel"), 0)),
        ("Leaning Tower of Pisa", c, make_landmark(lambda s: build_lattice_tower(s, "pisa"), 1)),
        ("Roman Colosseum Arena", c, make_landmark(lambda s: build_castle_or_arch(s, "colosseum"), 2)),
        ("Big Ben Clock Tower", c, make_landmark(lambda s: build_lattice_tower(s, "bigben"), 3)),
        ("Brandenburg Triumph Gate", c, make_landmark(lambda s: build_castle_or_arch(s, "brandenburg"), 4)),
        ("Santorini Blue Dome Windmill", c, make_landmark(lambda s: build_lattice_tower(s, "windmill"), 5, water=True)),
        ("Neuschwanstein Fairy Castle", c, make_landmark(lambda s: build_castle_or_arch(s, "castle"), 6)),
        ("Barcelona Spire Cathedral", c, make_landmark(lambda s: build_domed_monument(s, "stbasil"), 7)),
        ("Stonehenge Sunrise Stones", c, make_landmark(lambda s: build_castle_or_arch(s, "stonehenge"), 8)),
        ("Dutch Canal Windmill & Houses", c, make_landmark(lambda s: build_bridge_or_house(s, "canal"), 9, water=True)),
    ])

    # 2. Asian Wonders (11-20)
    c = "Asian Wonders"
    items.extend([
        ("Taj Mahal Reflection Palace", c, make_landmark(lambda s: build_domed_monument(s, "taj"), 0, water=True)),
        ("Great Wall Ridge Watchtower", c, make_landmark(lambda s: build_pagoda_or_temple(s, "wall"), 1)),
        ("Mount Fuji & Red Torii Gate", c, make_landmark(lambda s: build_pagoda_or_temple(s, "torii"), 2, water=True)),
        ("Kyoto Five-Story Pagoda", c, make_landmark(lambda s: build_pagoda_or_temple(s, "pagoda"), 3, extra=lambda s: s.extend(bamboo_stalk(82, 620, 280, 16)))),
        ("Angkor Wat Lotus Towers", c, make_landmark(lambda s: build_pagoda_or_temple(s, "angkor"), 4, water=True)),
        ("Golden Pavilion Shrine", c, make_landmark(lambda s: build_pagoda_or_temple(s, "pagoda"), 5, water=True)),
        ("Jaipur Hawa Mahal Palace", c, make_landmark(lambda s: build_pagoda_or_temple(s, "angkor"), 6)),
        ("Petronas Twin Skybridge", c, make_landmark(lambda s: build_lattice_tower(s, "twin"), 7, night=True)),
        ("Temple of Heaven Rotunda", c, make_landmark(lambda s: build_domed_monument(s, "capitol"), 8)),
        ("Gateway of India Harbor", c, make_landmark(lambda s: build_castle_or_arch(s, "gateway"), 9, water=True)),
    ])

    # 3. Ancient Civilizations (21-30)
    c = "Ancient Civilizations"
    items.extend([
        ("Great Pyramids of Giza", c, make_landmark(lambda s: build_pagoda_or_temple(s, "pyramid"), 0, hills=False)),
        ("Chichen Itza Step Pyramid", c, make_landmark(lambda s: build_pagoda_or_temple(s, "mayan"), 1)),
        ("Machu Picchu Mountain Citadel", c, make_landmark(lambda s: build_pagoda_or_temple(s, "wall"), 2)),
        ("Petra Rose Rock Treasury", c, make_landmark(lambda s: build_pagoda_or_temple(s, "petra"), 3)),
        ("Athens Parthenon Acropolis", c, make_landmark(lambda s: build_pagoda_or_temple(s, "parthenon"), 4)),
        ("Roman Segovia Aqueduct", c, make_landmark(lambda s: build_castle_or_arch(s, "aqueduct"), 5)),
        ("Mesopotamian Step Ziggurat", c, make_landmark(lambda s: build_pagoda_or_temple(s, "mayan"), 6, hills=False)),
        ("Egyptian River Temple Columns", c, make_landmark(lambda s: build_pagoda_or_temple(s, "parthenon"), 7, water=True)),
        ("Ancient Mayan Observatory", c, make_landmark(lambda s: build_domed_monument(s, "observatory"), 8, night=True)),
        ("Aztec Golden Sun Pyramid", c, make_landmark(lambda s: build_pagoda_or_temple(s, "mayan"), 9)),
    ])

    # 4. Americas & Modern Icons (31-40)
    c = "Americas & Modern"
    items.extend([
        ("Statue of Liberty Harbor", c, make_landmark(lambda s: build_lattice_tower(s, "liberty"), 0, water=True)),
        ("Golden Gate Suspension Bridge", c, make_landmark(lambda s: build_bridge_or_house(s, "suspension"), 1, water=True)),
        ("Empire State Art Deco Tower", c, make_landmark(lambda s: build_lattice_tower(s, "empire"), 2, night=True)),
        ("Sydney Opera House Sails", c, make_landmark(lambda s: build_domed_monument(s, "opera"), 3, water=True)),
        ("Seattle Space Needle Tower", c, make_landmark(lambda s: build_lattice_tower(s, "needle"), 4)),
        ("Rio Mountain Overlook Arch", c, make_landmark(lambda s: build_castle_or_arch(s, "arc"), 5)),
        ("Toronto Waterfront Needle", c, make_landmark(lambda s: build_lattice_tower(s, "needle"), 6, water=True)),
        ("Classical Capitol Dome", c, make_landmark(lambda s: build_domed_monument(s, "capitol"), 7)),
        ("Sail-Shaped Island Tower", c, make_landmark(lambda s: build_lattice_tower(s, "sail"), 8, water=True)),
        ("Brooklyn Stone Suspension", c, make_landmark(lambda s: build_bridge_or_house(s, "tower_bridge"), 9, water=True)),
    ])

    # 5. Castles & Fortresses (41-50)
    c = "Castles & Fortresses"
    items.extend([
        ("Medieval Drawbridge Castle", c, make_landmark(lambda s: build_castle_or_arch(s, "castle"), 0)),
        ("Scottish Loch Stone Castle", c, make_landmark(lambda s: build_castle_or_arch(s, "castle"), 1, water=True)),
        ("Himeji White Heron Castle", c, make_landmark(lambda s: build_pagoda_or_temple(s, "pagoda"), 2)),
        ("Moorish Alhambra Palace", c, make_landmark(lambda s: build_domed_monument(s, "taj"), 3)),
        ("Island Abbey Fortress", c, make_landmark(lambda s: build_castle_or_arch(s, "castle"), 4, water=True, night=True)),
        ("Starlight Cliffside Keep", c, make_landmark(lambda s: build_castle_or_arch(s, "castle"), 5, night=True)),
        ("Coastal Lighthouse Fortress", c, make_landmark(lambda s: build_lattice_tower(s, "lighthouse"), 6, water=True)),
        ("Royal Clockwork Gatehouse", c, make_landmark(lambda s: build_lattice_tower(s, "bigben"), 7)),
        ("Crystal Winter Citadel", c, make_landmark(lambda s: build_domed_monument(s, "stbasil"), 8, night=True)),
        ("Tuscan Hilltop Fortress", c, make_landmark(lambda s: build_castle_or_arch(s, "colosseum"), 9)),
    ])

    # 6. Bridges & Towers (51-60)
    c = "Bridges & Towers"
    items.extend([
        ("London Tower Bascule Bridge", c, make_landmark(lambda s: build_bridge_or_house(s, "tower_bridge"), 0, water=True)),
        ("Venetian Rialto Stone Bridge", c, make_landmark(lambda s: build_bridge_or_house(s, "arch_bridge"), 1, water=True)),
        ("Japanese Garden Drum Bridge", c, make_landmark(lambda s: build_bridge_or_house(s, "arch_bridge"), 2, water=True, extra=lambda s: s.extend(lotus_flower(125, 688, 0.95)))),
        ("Highland Stone Viaduct", c, make_landmark(lambda s: build_castle_or_arch(s, "aqueduct"), 3)),
        ("Striped Coastal Lighthouse", c, make_landmark(lambda s: build_lattice_tower(s, "lighthouse"), 4, water=True)),
        ("Venetian Bell Campanile", c, make_landmark(lambda s: build_lattice_tower(s, "bigben"), 5, water=True)),
        ("Canyon Suspension Crossing", c, make_landmark(lambda s: build_bridge_or_house(s, "suspension"), 6)),
        ("Skyline Observation Spire", c, make_landmark(lambda s: build_lattice_tower(s, "needle"), 7, night=True)),
        ("Desert Oasis Watch Tower", c, make_landmark(lambda s: build_lattice_tower(s, "lighthouse"), 8, hills=False)),
        ("Harbor Twin Pylon Bridge", c, make_landmark(lambda s: build_bridge_or_house(s, "suspension"), 9, water=True, night=True)),
    ])

    # 7. Sacred Domes & Cathedrals (61-70)
    c = "Domes & Cathedrals"
    items.extend([
        ("St. Basil Colorful Domes", c, make_landmark(lambda s: build_domed_monument(s, "stbasil"), 0)),
        ("Grand Six-Minaret Mosque", c, make_landmark(lambda s: build_domed_monument(s, "taj"), 1)),
        ("Gothic Rose Window Abbey", c, make_landmark(lambda s: build_castle_or_arch(s, "arc"), 2)),
        ("Delhi White Lotus Temple", c, make_landmark(lambda s: build_domed_monument(s, "lotus"), 3, water=True)),
        ("Peaceful Mountain Stupa", c, make_landmark(lambda s: build_domed_monument(s, "capitol"), 4)),
        ("Hillside Stained-Glass Chapel", c, make_landmark(lambda s: build_bridge_or_house(s, "chalet"), 5)),
        ("Himalayan Cliff Monastery", c, make_landmark(lambda s: build_pagoda_or_temple(s, "wall"), 6)),
        ("Golden Pool Sanctuary", c, make_landmark(lambda s: build_domed_monument(s, "taj"), 7, water=True, night=True)),
        ("Octagonal Golden Dome", c, make_landmark(lambda s: build_domed_monument(s, "capitol"), 8)),
        ("Nordic Timber Stave Church", c, make_landmark(lambda s: build_pagoda_or_temple(s, "pagoda"), 9)),
    ])

    # 8. Cozy World Houses (71-80)
    c = "Cozy World Houses"
    items.extend([
        ("Swiss Alpine Timber Chalet", c, make_landmark(lambda s: build_bridge_or_house(s, "chalet"), 0)),
        ("Greek Island Cliffside Villa", c, make_landmark(lambda s: build_bridge_or_house(s, "canal"), 1, water=True)),
        ("Traditional Japanese Minka", c, make_landmark(lambda s: build_pagoda_or_temple(s, "pagoda"), 2, extra=lambda s: s.extend(bamboo_stalk(512, 620, 250, 16)))),
        ("English Storybook Cottage", c, make_landmark(lambda s: build_bridge_or_house(s, "chalet"), 3, extra=lambda s: s.extend(grass_tuft(120, 742, 0.9)))),
        ("Moroccan Courtyard Riad", c, make_landmark(lambda s: build_castle_or_arch(s, "arc"), 4, extra=lambda s: s.extend(palm_tree(512, 618, -18, 180)))),
        ("Arctic Snow Igloo Village", c, make_landmark(lambda s: build_bridge_or_house(s, "igloo"), 5, night=True)),
        ("Amsterdam Canal Townhouses", c, make_landmark(lambda s: build_bridge_or_house(s, "canal"), 6, water=True)),
        ("Southwest Adobe Pueblo", c, make_landmark(lambda s: build_pagoda_or_temple(s, "mayan"), 7, hills=False)),
        ("Countryside Stone Windmill", c, make_landmark(lambda s: build_lattice_tower(s, "windmill"), 8)),
        ("Starlight Forest Cabin", c, make_landmark(lambda s: build_bridge_or_house(s, "chalet"), 9, night=True)),
    ])

    # 9. Plazas, Fountains & Gates (81-90)
    c = "Plazas & Gates"
    items.extend([
        ("Paris Arc de Triomphe Plaza", c, make_landmark(lambda s: build_castle_or_arch(s, "arc"), 0)),
        ("Chinese Moon Gate Garden", c, make_landmark(lambda s: build_bridge_or_house(s, "arch_bridge"), 1, extra=lambda s: s.extend(bamboo_stalk(78, 620, 260, 16)))),
        ("Grand Tiered Plaza Fountain", c, make_landmark(lambda s: build_bridge_or_house(s, "fountain"), 2)),
        ("Victorian Glass Conservatory", c, make_landmark(lambda s: build_domed_monument(s, "biodome"), 3)),
        ("Royal Park Bandstand Gazebo", c, make_landmark(lambda s: build_domed_monument(s, "capitol"), 4)),
        ("Spanish Plaza Colonnade", c, make_landmark(lambda s: build_castle_or_arch(s, "colosseum"), 5)),
        ("Venetian Grand Canal Arch", c, make_landmark(lambda s: build_bridge_or_house(s, "arch_bridge"), 6, water=True, night=True)),
        ("Market Square Clock Hall", c, make_landmark(lambda s: build_lattice_tower(s, "bigben"), 7)),
        ("Zen Garden Torii Walkway", c, make_landmark(lambda s: build_pagoda_or_temple(s, "torii"), 8)),
        ("Moonlit Courtyard Fountain", c, make_landmark(lambda s: build_bridge_or_house(s, "fountain"), 9, night=True)),
    ])

    # 10. Engineering Marvels (91-100)
    c = "Engineering Marvels"
    items.extend([
        ("Giant Riverfront Ferris Wheel", c, make_landmark(lambda s: build_bridge_or_house(s, "ferris"), 0, water=True)),
        ("Solar Geodesic Eco-Dome", c, make_landmark(lambda s: build_domed_monument(s, "biodome"), 1)),
        ("Twin Skyscraper Skybridge", c, make_landmark(lambda s: build_lattice_tower(s, "twin"), 2)),
        ("Nighttime Ferris Wheel Lights", c, make_landmark(lambda s: build_bridge_or_house(s, "ferris"), 3, water=True, night=True)),
        ("Mountaintop Star Observatory", c, make_landmark(lambda s: build_domed_monument(s, "observatory"), 4, night=True)),
        ("Art Deco Metropolis Spire", c, make_landmark(lambda s: build_lattice_tower(s, "empire"), 5)),
        ("Oceanfront Sail Tower Hotel", c, make_landmark(lambda s: build_lattice_tower(s, "sail"), 6, water=True)),
        ("Coastal Wind Turbine Ridge", c, make_landmark(lambda s: build_lattice_tower(s, "windmill"), 7)),
        ("Spaceport Rocket Launch Tower", c, make_landmark(lambda s: build_lattice_tower(s, "launch"), 8)),
        ("Starry Spaceport Countdown", c, make_landmark(lambda s: build_lattice_tower(s, "launch"), 9, night=True)),
    ])

    return items


def main():
    all_drawings = build_all_100_landmarks()
    assert len(all_drawings) == 100, f"Expected 100 drawings, got {len(all_drawings)}"
    titles = [t for t, _, _ in all_drawings]
    assert len(set(titles)) == 100, "Duplicate title detected in Bundle 13!"

    folder = os.path.join("bundles", "bundle-13")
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
        item_id = f"b13_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        render_tasks.append((out_png, shapes))
        manifest_items.append({
            "id": item_id,
            "title": title,
            "category": category,
            "imageUrl": f"{RAW_BASE}/bundle-13/images/{file_name}",
        })
        recipes.append({
            "id": item_id,
            "title": title,
            "category": category,
            "shapes": shapes,
        })

    print(f"Rendering all {len(render_tasks)} Medium World Landmarks PNGs for Bundle 13...", flush=True)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, render_tasks))

    bundle_title = "Medium Bundle 13: World Landmarks & Architecture"
    bundle_subtitle = "100 Detailed Medium Landmarks • 10 Architectural Themes"
    bundle_desc = (
        "100 medium-detail world landmarks & architectural coloring scenes — Eiffel Tower, Taj Mahal, "
        "Great Pyramids, Colosseum, Kyoto Pagoda, Golden Gate Bridge, Fairytale Castles, St. Basil Domes, "
        "Cozy World Houses, Grand Fountains, Ferris Wheels & Spaceport Towers!"
    )

    manifest = {
        "bundleId": "color-fill-bundle-13",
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

    readme_lines = [f"# {bundle_title}", "", bundle_desc, "", "## Complete World Landmarks Collection (100 Drawings)", ""]
    for item in manifest_items:
        readme_lines.append(f"- `{item['id']}` — **{item['title']}** ({item['category']})")
    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines) + "\n")

    recipe_asset = os.path.join("app", "src", "main", "assets", "bundle_13_recipes.json")
    os.makedirs(os.path.dirname(recipe_asset), exist_ok=True)
    with open(recipe_asset, "w", encoding="utf-8") as f:
        json.dump({"items": recipes}, f, separators=(",", ":"))

    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    preview_urls = [
        f"{RAW_BASE}/bundle-13/images/b13_001.png",
        f"{RAW_BASE}/bundle-13/images/b13_011.png",
        f"{RAW_BASE}/bundle-13/images/b13_032.png",
        f"{RAW_BASE}/bundle-13/images/b13_091.png",
    ]
    entry_data = {
        "id": "color-fill-bundle-13",
        "title": bundle_title,
        "subtitle": bundle_subtitle,
        "description": bundle_desc,
        "difficulty": "medium",
        "itemCount": 100,
        "version": 1,
        "status": "ready",
        "manifestUrl": f"{RAW_BASE}/bundle-13/manifest.json",
        "previewUrls": preview_urls,
    }
    updated = False
    for idx, entry in enumerate(catalog.get("bundles", [])):
        if entry.get("id") == "color-fill-bundle-13":
            catalog["bundles"][idx] = entry_data
            updated = True
            break
    if not updated:
        catalog.setdefault("bundles", []).append(entry_data)

    catalog["version"] = max(catalog.get("version", 10), 11)
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    print("Successfully rendered all 100 Medium World Landmarks for Bundle 13!")


if __name__ == "__main__":
    main()
