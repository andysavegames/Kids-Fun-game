#!/usr/bin/env python3
"""
Generates 5 additional prebuilt Color Fill Bundles (Bundles 2 through 6),
50 unique crisp 600x800 black-and-white drawings each (250 new drawings,
350 total alongside Bundle 1):
  - Bundle 2: Festival & Holiday Fun (50 drawings)
  - Bundle 3: ABC Letters & 123 Numbers (50 drawings)
  - Bundle 4: Fairy Tales & Fantasy (50 drawings)
  - Bundle 5: Cute Animals & Farm Friends (50 drawings)
  - Bundle 6: World Landmarks, Vehicles & Jobs (50 drawings)

Outputs:
  - bundles/bundle-2/ .. bundles/bundle-6/ (manifest.json + images/*.png)
  - bundles/catalog.json (updated with all 6 bundles)
  - app/src/main/assets/bundle_2_recipes.json .. bundle_6_recipes.json
"""

import json
import math
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

W, H = 600, 800
RAW_BASE = "https://raw.githubusercontent.com/andysavegames/Kids-Fun-game/main/bundles"


# --- Geometry helpers ---
def oval(cx, cy, rx, ry, fill="white", sw=9):
    return {"t": "oval", "cx": round(cx, 1), "cy": round(cy, 1), "rx": round(rx, 1), "ry": round(ry, 1), "fill": fill, "sw": sw}


def rrect(x, y, w, h, r=18, fill="white", sw=9):
    return {"t": "rrect", "x": round(x, 1), "y": round(y, 1), "w": round(w, 1), "h": round(h, 1), "r": round(r, 1), "fill": fill, "sw": sw}


def poly(pts, fill="white", sw=9):
    return {"t": "poly", "pts": [[round(x, 1), round(y, 1)] for x, y in pts], "fill": fill, "sw": sw}


def line(x1, y1, x2, y2, sw=9):
    return {"t": "line", "x1": round(x1, 1), "y1": round(y1, 1), "x2": round(x2, 1), "y2": round(y2, 1), "sw": sw}


def arc(cx, cy, rx, ry, sa, swp, sw=9):
    return {"t": "arc", "cx": round(cx, 1), "cy": round(cy, 1), "rx": round(rx, 1), "ry": round(ry, 1), "sa": sa, "swp": swp, "sw": sw}


def star_pts(cx, cy, r_out, r_in, n=5, start_deg=-90):
    pts = []
    for i in range(n * 2):
        ang = math.radians(start_deg + i * 180.0 / n)
        r = r_out if i % 2 == 0 else r_in
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    return pts


def reg_poly(cx, cy, r, n, start_deg=-90):
    return [(cx + r * math.cos(math.radians(start_deg + i * 360.0 / n)),
             cy + r * math.sin(math.radians(start_deg + i * 360.0 / n))) for i in range(n)]


def heart_pts(cx, cy, scale=1.0):
    pts = []
    for i in range(28):
        t = (i / 28.0) * 2.0 * math.pi
        x = 16.0 * (math.sin(t) ** 3)
        y = -(13.0 * math.cos(t) - 5.0 * math.cos(2 * t) - 2.0 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((cx + x * scale, cy + y * scale))
    return pts


def cloud_shapes(cx, cy, s=1.0):
    return [
        oval(cx - 70 * s, cy + 12 * s, 58 * s, 44 * s),
        oval(cx + 70 * s, cy + 12 * s, 58 * s, 44 * s),
        oval(cx, cy - 16 * s, 72 * s, 56 * s),
        rrect(cx - 95 * s, cy + 8 * s, 190 * s, 48 * s, 22 * s),
    ]


def cute_eyes(cx, cy, spread=36, r=10):
    return [
        oval(cx - spread, cy, r, r, fill="#111111", sw=0),
        oval(cx + spread, cy, r, r, fill="#111111", sw=0),
        oval(cx - spread - r * 0.25, cy - r * 0.25, r * 0.3, r * 0.3, fill="white", sw=0),
        oval(cx + spread - r * 0.25, cy - r * 0.25, r * 0.3, r * 0.3, fill="white", sw=0),
    ]


def smiley_face(cx, cy, spread=38, r=10, mouth_y_off=28, mouth_w=28):
    return cute_eyes(cx, cy, spread, r) + [arc(cx, cy + mouth_y_off, mouth_w, mouth_w * 0.65, 15, 150, 7)]


def thick_letter_blocks(ch, cx=300, cy=405, scale=1.0):
    """Builds bold hollow block/bubble-style letter or digit outlines ready for coloring."""
    s = scale
    # Map 5x7 grid cells to chunky connected rounded boxes + decorative badge frame
    # Using clean vector strokes with wide hollow rectangles so kids can flood-fill inside letters!
    shapes = [
        rrect(58, 78, 484, 644, 42),
        rrect(82, 102, 436, 596, 30),
        poly(star_pts(135, 155, 28, 12, 5)),
        poly(star_pts(465, 155, 28, 12, 5)),
        poly(star_pts(135, 645, 28, 12, 5)),
        poly(star_pts(465, 645, 28, 12, 5)),
    ]

    # Clean hollow geometric shapes for each letter A-Z and digit 0-9
    L, R, T, B, M, C = 175, 425, 200, 610, 405, 300
    Wbar = 54

    def bar(x, y, w, h, rad=16):
        return rrect(x, y, w, h, rad)

    letter_map = {
        "A": [
            poly([(C, T), (L, B), (L + 62, B), (C, T + 130), (R - 62, B), (R, B)]),
            bar(215, 435, 170, 50, 14),
            poly([(C, T + 100), (255, 420), (345, 420)]),
        ],
        "B": [
            bar(L, T, 68, B - T, 18),
            rrect(L + 42, T, 210, 212, 85),
            rrect(L + 42, M - 12, 224, 217, 90),
            rrect(L + 84, T + 52, 106, 104, 42),
            rrect(L + 84, M + 42, 120, 110, 46),
        ],
        "C": [
            oval(C + 10, M, 155, 205),
            oval(C + 18, M, 88, 134),
            rrect(365, 330, 110, 150, 10, fill="white", sw=0),
            line(372, 330, 442, 330),
            line(372, 480, 442, 480),
        ],
        "D": [
            bar(L, T, 68, B - T, 18),
            rrect(L + 42, T, 216, B - T, 140),
            rrect(L + 86, T + 64, 114, B - T - 128, 72),
        ],
        "E": [
            bar(L, T, 68, B - T, 18),
            bar(L + 42, T, 210, 64, 16),
            bar(L + 42, M - 32, 175, 62, 16),
            bar(L + 42, B - 64, 210, 64, 16),
        ],
        "F": [
            bar(L, T, 68, B - T, 18),
            bar(L + 42, T, 210, 64, 16),
            bar(L + 42, M - 32, 168, 62, 16),
        ],
        "G": [
            oval(C, M, 155, 205),
            oval(C, M, 86, 134),
            rrect(355, 265, 115, 125, 8, fill="white", sw=0),
            bar(C, M - 24, 145, 58, 14),
            bar(385, M - 24, 62, 185, 14),
        ],
        "H": [
            bar(L, T, 66, B - T, 18),
            bar(R - 66, T, 66, B - T, 18),
            bar(L + 44, M - 32, R - L - 88, 64, 14),
        ],
        "I": [
            bar(L + 22, T, 206, 62, 16),
            bar(C - 35, T + 45, 70, B - T - 90, 14),
            bar(L + 22, B - 62, 206, 62, 16),
        ],
        "J": [
            bar(L + 22, T, 206, 62, 16),
            bar(C + 10, T + 45, 68, 285, 16),
            oval(C - 22, B - 92, 108, 92),
            oval(C - 22, B - 96, 46, 42),
            rrect(168, 415, 110, 95, 8, fill="white", sw=0),
        ],
        "K": [
            bar(L, T, 68, B - T, 18),
            poly([(L + 60, M - 20), (R - 55, T), (R + 10, T), (L + 115, M + 15)]),
            poly([(L + 85, M - 10), (R + 15, B), (R - 55, B), (L + 60, M + 35)]),
        ],
        "L": [
            bar(L + 15, T, 68, B - T, 18),
            bar(L + 15, B - 68, 225, 68, 18),
        ],
        "M": [
            bar(155, T, 64, B - T, 16),
            bar(381, T, 64, B - T, 16),
            poly([(175, T), (225, T), (C, 420), (C, 505), (175, 310)]),
            poly([(425, T), (375, T), (C, 420), (C, 505), (425, 310)]),
        ],
        "N": [
            bar(165, T, 66, B - T, 16),
            bar(369, T, 66, B - T, 16),
            poly([(180, T), (236, T), (420, B), (364, B)]),
        ],
        "O": [
            oval(C, M, 152, 204),
            oval(C, M, 84, 132),
        ],
        "P": [
            bar(L + 10, T, 68, B - T, 18),
            rrect(L + 50, T, 200, 224, 96),
            rrect(L + 92, T + 54, 104, 114, 48),
        ],
        "Q": [
            oval(C, M - 10, 148, 192),
            oval(C, M - 10, 80, 122),
            poly([(320, 495), (368, 460), (455, 600), (402, 628)]),
        ],
        "R": [
            bar(L + 5, T, 68, B - T, 18),
            rrect(L + 46, T, 200, 214, 92),
            rrect(L + 88, T + 52, 104, 108, 46),
            poly([(280, 405), (345, 395), (435, B), (368, B)]),
        ],
        "S": [
            oval(C, 305, 128, 106),
            oval(C, 500, 134, 110),
            oval(C, 305, 62, 46),
            oval(C, 500, 68, 48),
            bar(210, 376, 180, 56, 24),
        ],
        "T": [
            bar(155, T, 290, 68, 18),
            bar(C - 36, T + 52, 72, B - T - 52, 18),
        ],
        "U": [
            bar(L, T, 66, 285, 18),
            bar(R - 66, T, 66, 285, 18),
            oval(C, B - 118, 125, 118),
            oval(C, B - 122, 60, 56),
            rrect(L + 66, T, R - L - 132, 250, 8, fill="white", sw=0),
        ],
        "V": [
            poly([(155, T), (225, T), (C, B - 95), (375, T), (445, T), (C + 36, B), (C - 36, B)]),
        ],
        "W": [
            poly([(135, T), (196, T), (236, 495), (274, 330), (326, 330), (364, 495), (404, T), (465, T),
                  (398, B), (336, B), (C, 455), (264, B), (202, B)]),
        ],
        "X": [
            poly([(165, T), (235, T), (435, B), (365, B)]),
            poly([(365, T), (435, T), (235, B), (165, B)]),
        ],
        "Y": [
            poly([(155, T), (228, T), (C, 375), (372, T), (445, T), (C + 36, 425), (C - 36, 425)]),
            bar(C - 36, 395, 72, B - 395, 18),
        ],
        "Z": [
            bar(165, T, 270, 64, 16),
            poly([(360, T + 48), (432, T + 48), (242, B - 48), (170, B - 48)]),
            bar(165, B - 64, 270, 64, 16),
        ],
        "0": [
            oval(C, M, 138, 202),
            oval(C, M, 72, 130),
        ],
        "1": [
            poly([(215, 275), (315, T), (345, T), (345, 290), (245, 330)]),
            bar(268, T, 76, B - T - 45, 16),
            bar(185, B - 62, 235, 62, 16),
        ],
        "2": [
            oval(C, 305, 128, 104),
            oval(C, 305, 64, 46),
            poly([(385, 345), (428, 380), (245, B - 40), (175, B - 40)]),
            bar(172, B - 66, 260, 66, 16),
        ],
        "3": [
            oval(C + 8, 305, 122, 102),
            oval(C + 10, 502, 130, 108),
            oval(C + 8, 305, 58, 46),
            oval(C + 10, 502, 64, 52),
            bar(240, 376, 140, 54, 16),
        ],
        "4": [
            poly([(315, T), (378, T), (218, 455), (155, 455)]),
            bar(155, 422, 285, 64, 16),
            bar(315, T, 68, B - T, 16),
        ],
        "5": [
            bar(185, T, 232, 64, 16),
            bar(185, T, 66, 215, 16),
            oval(C + 8, 492, 132, 118),
            oval(C + 8, 492, 66, 56),
        ],
        "6": [
            oval(C, 488, 136, 122),
            oval(C, 488, 68, 58),
            poly([(175, 455), (275, T), (345, T), (245, 455)]),
        ],
        "7": [
            bar(168, T, 268, 66, 16),
            poly([(366, T + 48), (436, T + 48), (288, B), (214, B)]),
        ],
        "8": [
            oval(C, 305, 118, 102),
            oval(C, 502, 134, 108),
            oval(C, 305, 56, 46),
            oval(C, 502, 68, 52),
        ],
        "9": [
            oval(C, 318, 134, 118),
            oval(C, 318, 66, 56),
            poly([(355, 355), (425, 355), (322, B), (252, B)]),
        ],
    }

    shapes.extend(letter_map.get(ch, [oval(C, M, 140, 190)]))

    # Add counting dots for digits 1..9!
    if ch.isdigit() and int(ch) > 0:
        n = int(ch)
        for i in range(n):
            dot_x = 125 + (i % 5) * 86
            dot_y = 670 if i < 5 else 135
            shapes.append(oval(dot_x, dot_y, 17, 17))
    return shapes


# ==============================================================================
# BUNDLE 2: FESTIVAL & HOLIDAY FUN (50 drawings)
# ==============================================================================
def build_bundle_2():
    items = []
    # --- Diwali & Lights (10) ---
    # 1. Glowing Diya Lamp
    items.append(("Diwali Diya Lamp", "Diwali & Lights", [
        oval(300, 265, 58, 105),
        oval(300, 285, 28, 54),
        poly([(110, 445), (490, 445), (420, 610), (180, 610)]),
        oval(300, 445, 190, 42),
        rrect(200, 610, 200, 48, 18),
        poly(star_pts(150, 220, 34, 14, 5)),
        poly(star_pts(450, 220, 34, 14, 5)),
        oval(240, 525, 28, 22), oval(300, 535, 32, 24), oval(360, 525, 28, 22),
    ]))
    # 2. Rangoli Mandala Star
    items.append(("Rangoli Mandala", "Diwali & Lights", [
        oval(300, 400, 240, 240),
        poly(star_pts(300, 400, 220, 130, 8)),
        poly(star_pts(300, 400, 150, 82, 8, -67.5)),
        oval(300, 400, 74, 74),
        oval(300, 400, 34, 34),
    ] + [oval(300 + 188 * math.cos(math.radians(a)), 400 + 188 * math.sin(math.radians(a)), 24, 24) for a in range(0, 360, 45)]))
    # 3. Festive Sky Lantern
    items.append(("Festive Lantern", "Diwali & Lights", [
        line(300, 90, 300, 175),
        rrect(225, 175, 150, 44, 14),
        poly([(215, 219), (385, 219), (445, 390), (385, 560), (215, 560), (155, 390)]),
        line(245, 219, 245, 560), line(355, 219, 355, 560),
        rrect(235, 560, 130, 40, 14),
        poly([(255, 600), (235, 700), (285, 670), (300, 715), (315, 670), (365, 700), (345, 600)]),
        poly(star_pts(300, 390, 48, 20, 6)),
    ]))
    # 4. Celebration Fireworks
    items.append(("Fireworks Sky", "Diwali & Lights", [
        poly(star_pts(300, 280, 145, 55, 10)),
        oval(300, 280, 52, 52),
        poly(star_pts(155, 495, 86, 36, 8)),
        poly(star_pts(445, 495, 86, 36, 8)),
        poly(star_pts(300, 620, 72, 30, 6)),
        oval(135, 200, 26, 26), oval(465, 200, 26, 26),
    ]))
    # 5. Decorative Clay Pot
    items.append(("Festive Kalash Pot", "Diwali & Lights", [
        oval(300, 245, 68, 86),
        poly([(180, 295), (245, 265), (275, 340), (210, 345)]),
        poly([(420, 295), (355, 265), (325, 340), (390, 345)]),
        rrect(210, 330, 180, 55, 18),
        oval(300, 525, 165, 145),
        rrect(165, 495, 270, 58, 16),
        poly(star_pts(300, 524, 34, 15, 5)),
        rrect(205, 650, 190, 42, 14),
    ]))
    # 6. Golden Candle Stand
    items.append(("Festive Candle", "Diwali & Lights", [
        oval(300, 200, 42, 82),
        oval(300, 218, 20, 40),
        rrect(235, 285, 130, 255, 22),
        rrect(175, 535, 250, 44, 16),
        rrect(265, 579, 70, 72, 12),
        poly([(165, 695), (435, 695), (385, 645), (215, 645)]),
        poly(star_pts(300, 410, 44, 18, 5)),
    ]))
    # 7. Marigold Flower Garland
    items.append(("Flower Garland", "Diwali & Lights", [
        rrect(80, 120, 440, 48, 16),
    ] + [oval(135 + i * 82, 235 + (abs(2 - i) * -22 + 55), 42, 42) for i in range(5)]
      + [oval(135 + i * 82, 235 + (abs(2 - i) * -22 + 55), 18, 18) for i in range(5)]
      + [poly([(260, 430), (340, 430), (300, 560)]),
         oval(300, 615, 55, 55),
         oval(180, 470, 42, 42), oval(420, 470, 42, 42)]))
    # 8. Sparkler Wand
    items.append(("Sparkler Star", "Diwali & Lights", [
        rrect(282, 395, 36, 305, 14),
        poly(star_pts(300, 285, 185, 78, 12)),
        poly(star_pts(300, 285, 105, 48, 6)),
        oval(300, 285, 46, 46),
        poly(star_pts(135, 535, 42, 18, 5)),
        poly(star_pts(465, 535, 42, 18, 5)),
    ]))
    # 9. Sweets Platter
    items.append(("Festive Sweets Tray", "Diwali & Lights", [
        oval(300, 555, 235, 95),
        oval(300, 535, 190, 68),
        oval(215, 470, 46, 46), oval(300, 475, 46, 46), oval(385, 470, 46, 46),
        oval(258, 405, 46, 46), oval(342, 405, 46, 46),
        oval(300, 340, 46, 46),
        poly(star_pts(300, 215, 44, 18, 5)),
    ]))
    # 10. Lotus Diya
    items.append(("Lotus Diya", "Diwali & Lights", [
        oval(300, 255, 48, 88),
        poly([(300, 355), (225, 520), (375, 520)]),
        poly([(165, 415), (255, 540), (135, 565)]),
        poly([(435, 415), (345, 540), (465, 565)]),
        poly([(95, 495), (235, 575), (145, 625)]),
        poly([(505, 495), (365, 575), (455, 625)]),
        rrect(155, 595, 290, 56, 24),
    ]))

    # --- Christmas & Winter (10) ---
    # 11. Christmas Tree
    items.append(("Christmas Tree", "Christmas & Winter", [
        rrect(258, 595, 84, 105, 14),
        poly([(300, 175), (175, 365), (425, 365)]),
        poly([(300, 275), (140, 485), (460, 485)]),
        poly([(300, 385), (105, 605), (495, 605)]),
        poly(star_pts(300, 148, 54, 24, 5)),
        oval(265, 330, 22, 22), oval(335, 330, 22, 22),
        oval(235, 445, 24, 24), oval(305, 445, 24, 24), oval(368, 445, 24, 24),
        oval(205, 555, 26, 26), oval(300, 555, 26, 26), oval(395, 555, 26, 26),
    ]))
    # 12. Happy Snowman
    items.append(("Happy Snowman", "Christmas & Winter", [
        oval(300, 575, 145, 125),
        oval(300, 395, 108, 95),
        oval(300, 255, 82, 76),
        rrect(218, 165, 164, 28, 12),
        rrect(245, 92, 110, 76, 14),
        rrect(215, 315, 170, 34, 14),
        rrect(325, 345, 42, 85, 14),
        poly([(300, 258), (380, 274), (300, 284)]),
        oval(300, 390, 14, 14), oval(300, 440, 14, 14), oval(300, 545, 14, 14),
    ] + cute_eyes(300, 238, 28, 8)))
    # 13. Santa Hat
    items.append(("Santa Hat", "Christmas & Winter", [
        poly([(130, 535), (275, 185), (445, 305), (470, 535)]),
        rrect(105, 515, 390, 95, 44),
        oval(465, 335, 56, 56),
        poly(star_pts(265, 390, 42, 18, 5)),
    ]))
    # 14. Gingerbread House
    items.append(("Gingerbread House", "Christmas & Winter", [
        rrect(135, 345, 330, 330, 20),
        poly([(95, 365), (300, 155), (505, 365)]),
        rrect(245, 505, 110, 170, 52),
        oval(195, 435, 36, 36), oval(405, 435, 36, 36),
        oval(300, 275, 42, 42),
        rrect(385, 180, 56, 105, 10),
        oval(245, 355, 22, 22), oval(300, 355, 22, 22), oval(355, 355, 22, 22),
    ]))
    # 15. Candy Cane
    items.append(("Candy Cane", "Christmas & Winter", [
        oval(285, 265, 130, 130),
        oval(285, 265, 62, 62),
        rrect(145, 265, 285, 155, 8, fill="white", sw=0),
        rrect(348, 265, 68, 410, 32),
        rrect(155, 265, 68, 95, 32),
        line(348, 340, 416, 365), line(348, 425, 416, 450),
        line(348, 510, 416, 535), line(348, 595, 416, 620),
        poly([(270, 390), (205, 345), (205, 435)]),
        poly([(270, 390), (335, 345), (335, 435)]),
        oval(270, 390, 24, 24),
    ]))
    # 16. Jingle Bell
    items.append(("Holiday Bell", "Christmas & Winter", [
        oval(300, 155, 38, 38),
        poly([(225, 200), (375, 200), (465, 545), (135, 545)]),
        oval(300, 545, 165, 42),
        oval(300, 610, 48, 48),
        rrect(175, 450, 250, 42, 12),
        poly(star_pts(300, 345, 48, 20, 5)),
    ]))
    # 17. Holiday Wreath
    items.append(("Holiday Wreath", "Christmas & Winter", [
        oval(300, 405, 215, 215),
        oval(300, 405, 115, 115),
        poly([(300, 215), (225, 150), (225, 275)]),
        poly([(300, 215), (375, 150), (375, 275)]),
        oval(300, 215, 30, 30),
    ] + [oval(300 + 165 * math.cos(math.radians(a)), 405 + 165 * math.sin(math.radians(a)), 24, 24) for a in range(30, 360, 45)]))
    # 18. Winter Mittens
    items.append(("Cozy Mitten", "Christmas & Winter", [
        rrect(185, 160, 220, 390, 110),
        rrect(365, 320, 110, 165, 52),
        rrect(165, 530, 260, 110, 24),
        poly(star_pts(295, 325, 62, 26, 6)),
        line(185, 585, 425, 585),
    ]))
    # 19. Cute Reindeer
    items.append(("Cute Reindeer", "Christmas & Winter", [
        poly([(205, 240), (145, 115), (195, 155), (235, 115), (245, 240)]),
        poly([(395, 240), (455, 115), (405, 155), (365, 115), (355, 240)]),
        oval(175, 305, 56, 30), oval(425, 305, 56, 30),
        oval(300, 395, 145, 165),
        oval(300, 470, 92, 68),
        oval(300, 455, 38, 34),
        rrect(205, 565, 190, 105, 36),
    ] + cute_eyes(300, 345, 48, 12)))
    # 20. Snowflake Crystal
    items.append(("Giant Snowflake", "Christmas & Winter", [
        poly(reg_poly(300, 400, 86, 6)),
        poly(star_pts(300, 400, 235, 115, 6)),
        oval(300, 400, 44, 44),
    ] + [oval(300 + 215 * math.cos(math.radians(a)), 400 + 215 * math.sin(math.radians(a)), 26, 26) for a in range(-90, 270, 60)]))

    # --- Birthday & Party (10) ---
    # 21. Birthday Cake
    items.append(("Birthday Cake", "Birthday & Party", [
        rrect(115, 480, 370, 175, 22),
        rrect(165, 340, 270, 145, 20),
        rrect(225, 225, 32, 115, 10),
        rrect(284, 210, 32, 130, 10),
        rrect(343, 225, 32, 115, 10),
        oval(241, 185, 20, 34), oval(300, 170, 20, 34), oval(359, 185, 20, 34),
        rrect(115, 545, 370, 42, 12),
        rrect(165, 400, 270, 34, 12),
        oval(210, 566, 16, 16), oval(300, 566, 16, 16), oval(390, 566, 16, 16),
    ]))
    # 22. Balloon Bunch
    items.append(("Party Balloons", "Birthday & Party", [
        line(210, 415, 300, 665), line(300, 365, 300, 665), line(390, 415, 300, 665),
        oval(205, 315, 86, 108),
        oval(395, 315, 86, 108),
        oval(300, 245, 96, 120),
        poly(star_pts(300, 245, 44, 18, 5)),
        oval(205, 315, 36, 36),
        poly(heart_pts(395, 315, 2.4)),
        rrect(265, 650, 70, 36, 14),
    ]))
    # 23. Party Hat
    items.append(("Birthday Hat", "Birthday & Party", [
        poly([(300, 155), (135, 635), (465, 635)]),
        oval(300, 145, 48, 48),
        rrect(115, 605, 370, 54, 24),
        line(235, 340, 365, 340),
        line(185, 485, 415, 485),
        oval(300, 265, 22, 22), oval(255, 415, 26, 26), oval(345, 415, 26, 26),
        oval(225, 545, 28, 28), oval(300, 545, 28, 28), oval(375, 545, 28, 28),
    ]))
    # 24. Gift Box
    items.append(("Surprise Gift Box", "Birthday & Party", [
        rrect(135, 330, 330, 335, 22),
        rrect(110, 265, 380, 82, 18),
        rrect(265, 265, 70, 400, 8),
        rrect(135, 465, 330, 64, 8),
        oval(245, 210, 68, 48), oval(355, 210, 68, 48),
        oval(300, 230, 34, 34),
    ]))
    # 25. Party Cupcake
    items.append(("Party Cupcake", "Birthday & Party", [
        poly([(165, 465), (435, 465), (395, 675), (205, 675)]),
        line(240, 465, 255, 675), line(300, 465, 300, 675), line(360, 465, 345, 675),
        oval(205, 430, 74, 58), oval(395, 430, 74, 58),
        oval(300, 375, 118, 92),
        oval(300, 285, 78, 62),
        oval(300, 195, 38, 38),
        oval(235, 395, 14, 14), oval(365, 395, 14, 14), oval(300, 335, 14, 14),
    ]))
    # 26. Ice Cream Sundae
    items.append(("Ice Cream Sundae", "Birthday & Party", [
        poly([(165, 430), (435, 430), (375, 595), (225, 595)]),
        rrect(272, 595, 56, 75, 10),
        rrect(185, 655, 230, 42, 18),
        oval(235, 380, 74, 72), oval(365, 380, 74, 72),
        oval(300, 295, 82, 78),
        oval(300, 200, 34, 34),
        rrect(365, 205, 34, 145, 12),
    ]))
    # 27. Party Pennant Banner
    items.append(("Party Banner", "Birthday & Party", [
        line(70, 195, 530, 195),
        poly([(90, 195), (195, 195), (142, 345)]),
        poly([(195, 195), (300, 195), (247, 345)]),
        poly([(300, 195), (405, 195), (352, 345)]),
        poly([(405, 195), (510, 195), (457, 345)]),
        line(70, 435, 530, 435),
        poly([(120, 435), (240, 435), (180, 610)]),
        poly([(240, 435), (360, 435), (300, 610)]),
        poly([(360, 435), (480, 435), (420, 610)]),
        poly(star_pts(300, 500, 32, 14, 5)),
    ]))
    # 28. Star Pinata
    items.append(("Star Pinata", "Birthday & Party", [
        line(300, 80, 300, 185),
        poly(star_pts(300, 405, 225, 112, 7)),
        oval(300, 405, 100, 100),
        oval(300, 405, 48, 48),
    ]))
    # 29. Party Horn
    items.append(("Party Horn", "Birthday & Party", [
        poly([(125, 585), (435, 205), (505, 275), (165, 625)]),
        oval(470, 240, 58, 58),
        poly(star_pts(205, 220, 44, 18, 5)),
        poly(star_pts(345, 165, 36, 15, 5)),
        oval(485, 430, 34, 34), oval(385, 530, 28, 28),
    ]))
    # 30. Celebration Trophy Cake
    items.append(("Sweet Lollipop", "Birthday & Party", [
        rrect(284, 475, 32, 235, 14),
        oval(300, 315, 175, 175),
        oval(300, 315, 130, 130),
        oval(300, 315, 84, 84),
        oval(300, 315, 40, 40),
        poly([(300, 515), (225, 475), (225, 555)]),
        poly([(300, 515), (375, 475), (375, 555)]),
        oval(300, 515, 24, 24),
    ]))

    # --- Spring & Easter (10) ---
    # 31. Decorated Easter Egg
    items.append(("Easter Egg", "Spring & Easter", [
        oval(300, 415, 185, 245),
        line(128, 345, 472, 345),
        line(118, 475, 482, 475),
        poly([(132, 345), (190, 410), (245, 345), (300, 410), (355, 345), (410, 410), (468, 345)], fill="none"),
        oval(220, 265, 26, 26), oval(300, 245, 28, 28), oval(380, 265, 26, 26),
        oval(215, 555, 28, 28), oval(300, 575, 30, 30), oval(385, 555, 28, 28),
    ]))
    # 32. Easter Bunny
    items.append(("Easter Bunny", "Spring & Easter", [
        oval(235, 210, 42, 125), oval(365, 210, 42, 125),
        oval(235, 215, 20, 82), oval(365, 215, 20, 82),
        oval(300, 540, 145, 155),
        oval(300, 555, 86, 102),
        oval(300, 365, 118, 108),
        poly([(285, 385), (315, 385), (300, 405)]),
        oval(215, 675, 54, 34), oval(385, 675, 54, 34),
    ] + cute_eyes(300, 345, 42, 11)))
    # 33. Egg Basket
    items.append(("Egg Basket", "Spring & Easter", [
        oval(300, 335, 175, 195, fill="none"),
        oval(300, 335, 145, 165, fill="none"),
        oval(215, 375, 52, 74), oval(300, 360, 54, 78), oval(385, 375, 52, 74),
        poly([(115, 415), (485, 415), (435, 665), (165, 665)]),
        rrect(100, 405, 400, 48, 20),
        line(140, 505, 460, 505), line(155, 585, 445, 585),
        line(245, 453, 255, 665), line(355, 453, 345, 665),
    ]))
    # 34. Hatching Spring Chick
    items.append(("Spring Chick", "Spring & Easter", [
        oval(300, 345, 118, 118),
        poly([(270, 370), (330, 370), (300, 410)]),
        oval(175, 385, 46, 26), oval(425, 385, 46, 26),
        poly([(145, 445), (210, 495), (265, 445), (300, 495), (345, 445), (395, 495), (455, 445), (430, 640), (300, 685), (170, 640)]),
    ] + cute_eyes(300, 330, 42, 10)))
    # 35. Flying Kite
    items.append(("Spring Kite", "Spring & Easter", [
        poly([(300, 120), (475, 335), (300, 555), (125, 335)]),
        line(300, 120, 300, 555),
        line(125, 335, 475, 335),
        arc(355, 635, 75, 85, 110, 175),
        poly([(300, 605), (260, 575), (260, 635)]),
        poly([(300, 605), (340, 575), (340, 635)]),
        poly([(395, 675), (355, 645), (355, 705)]),
        poly([(395, 675), (435, 645), (435, 705)]),
    ]))
    # 36. Tulip Flower Pot
    items.append(("Tulip Pot", "Spring & Easter", [
        rrect(286, 355, 28, 155, 10),
        poly([(286, 445), (180, 375), (225, 475)]),
        poly([(314, 445), (420, 375), (375, 475)]),
        poly([(185, 200), (245, 265), (300, 175), (355, 265), (415, 200), (395, 355), (205, 355)]),
        rrect(155, 495, 290, 54, 16),
        poly([(175, 549), (425, 549), (390, 695), (210, 695)]),
    ]))
    # 37. Spinning Pinwheel
    items.append(("Pinwheel", "Spring & Easter", [
        rrect(286, 385, 28, 315, 12),
        poly([(300, 345), (300, 145), (445, 205)]),
        poly([(300, 345), (500, 345), (440, 490)]),
        poly([(300, 345), (300, 545), (155, 485)]),
        poly([(300, 345), (100, 345), (160, 200)]),
        oval(300, 345, 38, 38),
    ]))
    # 38. Rainbow Clouds
    items.append(("Spring Rainbow", "Spring & Easter", [
        arc(300, 545, 235, 235, 180, 180, 12),
        arc(300, 545, 190, 190, 180, 180, 12),
        arc(300, 545, 145, 145, 180, 180, 12),
        arc(300, 545, 100, 100, 180, 180, 12),
        arc(300, 545, 55, 55, 180, 180, 12),
    ] + cloud_shapes(145, 560, 0.72) + cloud_shapes(455, 560, 0.72)
      + [poly(star_pts(300, 185, 44, 18, 5))]))
    # 39. Garden Birdhouse
    items.append(("Garden Birdhouse", "Spring & Easter", [
        rrect(275, 575, 50, 130, 10),
        rrect(165, 310, 270, 275, 18),
        poly([(115, 325), (300, 145), (485, 325)]),
        oval(300, 415, 58, 58),
        rrect(240, 505, 120, 28, 12),
        poly(heart_pts(300, 255, 2.2)),
    ]))
    # 40. Watering Can
    items.append(("Watering Can", "Spring & Easter", [
        oval(175, 445, 95, 115, fill="none"),
        oval(175, 445, 65, 85, fill="none"),
        rrect(185, 345, 225, 250, 26),
        rrect(225, 295, 145, 56, 18),
        poly([(410, 495), (515, 335), (545, 365), (410, 565)]),
        oval(530, 345, 26, 46),
        poly(star_pts(298, 470, 54, 24, 5)),
    ]))

    # --- Halloween & Costumes (10) ---
    # 41. Smiling Pumpkin
    items.append(("Happy Pumpkin", "Halloween & Costumes", [
        rrect(278, 155, 44, 88, 16),
        oval(205, 445, 118, 185),
        oval(395, 445, 118, 185),
        oval(300, 445, 115, 200),
        poly([(215, 365), (255, 365), (235, 325)]),
        poly([(345, 365), (385, 365), (365, 325)]),
        poly([(282, 435), (318, 435), (300, 400)]),
        poly([(195, 485), (245, 535), (355, 535), (405, 485), (345, 505), (255, 505)]),
    ]))
    # 42. Friendly Ghost
    items.append(("Friendly Ghost", "Halloween & Costumes", [
        poly([(145, 365), (145, 625), (205, 575), (255, 635), (300, 575), (345, 635), (395, 575), (455, 625), (455, 365)]),
        oval(300, 355, 155, 165),
        rrect(152, 355, 296, 195, 6, fill="white", sw=0),
        oval(245, 335, 26, 32), oval(355, 335, 26, 32),
        oval(300, 425, 32, 40),
        poly(star_pts(120, 205, 36, 15, 5)),
        poly(star_pts(480, 205, 36, 15, 5)),
    ]))
    # 43. Witch Hat
    items.append(("Wizard Hat", "Halloween & Costumes", [
        oval(300, 565, 235, 68),
        poly([(155, 555), (295, 135), (445, 555)]),
        rrect(175, 475, 250, 62, 14),
        rrect(265, 468, 70, 76, 12),
        poly(star_pts(300, 335, 46, 20, 5)),
    ]))
    # 44. Friendly Bat
    items.append(("Cute Bat", "Halloween & Costumes", [
        poly([(230, 390), (85, 280), (115, 465), (175, 435), (225, 485)]),
        poly([(370, 390), (515, 280), (485, 465), (425, 435), (375, 485)]),
        poly([(235, 315), (215, 205), (280, 275)]),
        poly([(365, 315), (385, 205), (320, 275)]),
        oval(300, 415, 102, 118),
        oval(300, 455, 56, 48),
    ] + smiley_face(300, 375, 36, 11, 42, 26)))
    # 45. Magic Cauldron
    items.append(("Magic Cauldron", "Halloween & Costumes", [
        oval(235, 225, 38, 38), oval(315, 175, 48, 48), oval(375, 245, 32, 32),
        oval(300, 495, 185, 165),
        rrect(155, 315, 290, 58, 22),
        oval(185, 650, 36, 36), oval(415, 650, 36, 36),
        poly(star_pts(300, 505, 58, 24, 5)),
    ]))
    # 46. Wise Owl
    items.append(("Night Owl", "Halloween & Costumes", [
        poly([(185, 225), (165, 135), (250, 195)]),
        poly([(415, 225), (435, 135), (350, 195)]),
        oval(300, 425, 155, 210),
        oval(240, 325, 58, 58), oval(360, 325, 58, 58),
        oval(240, 325, 24, 24, fill="#111111", sw=0),
        oval(360, 325, 24, 24, fill="#111111", sw=0),
        poly([(275, 375), (325, 375), (300, 425)]),
        oval(300, 520, 92, 82),
        rrect(115, 625, 370, 36, 14),
    ]))
    # 47. Spider Web
    items.append(("Spider Web", "Halloween & Costumes", [
        poly(reg_poly(300, 400, 235, 8)),
        poly(reg_poly(300, 400, 175, 8)),
        poly(reg_poly(300, 400, 115, 8)),
        poly(reg_poly(300, 400, 56, 8)),
    ] + [line(300, 400, 300 + 235 * math.cos(math.radians(a)), 400 + 235 * math.sin(math.radians(a))) for a in range(0, 360, 45)]))
    # 48. Candy Bucket
    items.append(("Candy Bucket", "Halloween & Costumes", [
        arc(300, 315, 145, 155, 180, 180, 10),
        oval(225, 325, 38, 38), oval(300, 315, 42, 42), oval(375, 325, 38, 38),
        poly([(135, 355), (465, 355), (425, 655), (175, 655)]),
        rrect(120, 345, 360, 48, 18),
        poly(star_pts(300, 515, 68, 28, 5)),
    ]))
    # 49. Costume Mask
    items.append(("Hero Mask", "Halloween & Costumes", [
        poly([(90, 310), (225, 270), (300, 330), (375, 270), (510, 310),
              (470, 470), (365, 505), (300, 455), (235, 505), (130, 470)]),
        oval(215, 390, 56, 36), oval(385, 390, 56, 36),
        poly(star_pts(300, 395, 34, 14, 5)),
    ]))
    # 50. Moonlit Tower
    items.append(("Moonlit Tower", "Halloween & Costumes", [
        oval(445, 195, 76, 76),
        rrect(195, 315, 210, 370, 16),
        poly([(155, 325), (300, 130), (445, 325)]),
        rrect(250, 535, 100, 150, 48),
        oval(300, 415, 46, 56),
        rrect(115, 650, 370, 44, 16),
    ]))
    return items


# ==============================================================================
# BUNDLE 3: ABC LETTERS & 123 NUMBERS (50 drawings)
# ==============================================================================
def build_bundle_3():
    items = []
    # 1..26: Alphabet A-Z
    for code in range(ord("A"), ord("Z") + 1):
        ch = chr(code)
        items.append((f"Letter {ch}", "Alphabet A–Z", thick_letter_blocks(ch)))

    # 27..36: Numbers 0-9
    for d in range(10):
        ch = str(d)
        items.append((f"Number {ch}", "Numbers 0–9", thick_letter_blocks(ch)))

    # 37..43: Geometric Shapes (7)
    items.append(("Circle Buddy", "Shapes", [
        oval(300, 400, 210, 210),
        oval(300, 400, 155, 155),
    ] + smiley_face(300, 385, 46, 13, 45, 36)))
    items.append(("Square Buddy", "Shapes", [
        rrect(115, 215, 370, 370, 28),
        rrect(160, 260, 280, 280, 20),
    ] + smiley_face(300, 385, 48, 13, 45, 36)))
    items.append(("Triangle Buddy", "Shapes", [
        poly([(300, 145), (510, 615), (90, 615)]),
        poly([(300, 240), (435, 565), (165, 565)]),
    ] + smiley_face(300, 455, 42, 12, 38, 30)))
    items.append(("Star Buddy", "Shapes", [
        poly(star_pts(300, 405, 235, 112, 5)),
    ] + smiley_face(300, 395, 40, 12, 38, 28)))
    items.append(("Heart Buddy", "Shapes", [
        poly(heart_pts(300, 415, 13.5)),
    ] + smiley_face(300, 385, 44, 12, 42, 32)))
    items.append(("Diamond Gem", "Shapes", [
        poly([(300, 145), (495, 400), (300, 655), (105, 400)]),
        poly([(300, 225), (425, 400), (300, 575), (175, 400)]),
        line(105, 400, 495, 400),
        line(300, 145, 300, 655),
    ]))
    items.append(("Hexagon Hive", "Shapes", [
        poly(reg_poly(300, 400, 225, 6)),
        poly(reg_poly(300, 400, 145, 6)),
        poly(reg_poly(300, 400, 72, 6)),
    ]))

    # 44..50: School & Classroom (7)
    items.append(("Giant Pencil", "School & Classroom", [
        rrect(225, 120, 150, 78, 22),
        rrect(225, 190, 150, 46, 8),
        rrect(225, 236, 150, 315, 8),
        line(275, 236, 275, 551), line(325, 236, 325, 551),
        poly([(225, 551), (375, 551), (300, 700)]),
        poly([(274, 648), (326, 648), (300, 700)], fill="#111111"),
    ]))
    items.append(("School Backpack", "School & Classroom", [
        oval(300, 200, 64, 58, fill="none"),
        rrect(140, 225, 320, 435, 95),
        rrect(180, 435, 240, 175, 32),
        rrect(195, 465, 210, 28, 10),
        poly(star_pts(300, 340, 52, 22, 5)),
    ]))
    items.append(("World Globe", "School & Classroom", [
        oval(300, 345, 175, 175),
        arc(300, 345, 212, 212, -55, 230, 12),
        rrect(275, 550, 50, 88, 10),
        rrect(175, 635, 250, 48, 20),
        oval(245, 300, 52, 62), oval(365, 385, 58, 52),
    ]))
    items.append(("Open Storybook", "School & Classroom", [
        rrect(90, 215, 210, 365, 20),
        rrect(300, 215, 210, 365, 20),
        line(125, 285, 265, 285), line(125, 345, 265, 345), line(125, 405, 265, 405),
        poly(star_pts(405, 345, 58, 24, 5)),
        rrect(340, 445, 130, 82, 14),
    ]))
    items.append(("Crayon Box", "School & Classroom", [
        poly([(175, 275), (205, 170), (235, 275)]),
        poly([(235, 275), (265, 160), (295, 275)]),
        poly([(295, 275), (325, 170), (355, 275)]),
        poly([(355, 275), (385, 160), (415, 275)]),
        rrect(145, 275, 310, 395, 22),
        rrect(145, 380, 310, 130, 10),
        oval(300, 445, 95, 46),
    ]))
    items.append(("Classroom Board", "School & Classroom", [
        rrect(85, 185, 430, 315, 20),
        rrect(115, 215, 370, 255, 10),
        rrect(210, 500, 44, 175, 10),
        rrect(346, 500, 44, 175, 10),
        poly(star_pts(205, 340, 48, 20, 5)),
        oval(385, 340, 52, 52),
    ]))
    items.append(("Teacher Apple", "School & Classroom", [
        rrect(288, 165, 24, 92, 10),
        oval(355, 205, 58, 28),
        oval(235, 435, 128, 178),
        oval(365, 435, 128, 178),
        rrect(225, 315, 150, 260, 20, fill="white", sw=0),
        oval(245, 395, 28, 56),
    ]))
    return items


# ==============================================================================
# BUNDLE 4: FAIRY TALES & FANTASY (50 drawings)
# ==============================================================================
def build_bundle_4():
    items = []
    # --- Unicorns & Ponies (10) ---
    for idx, (title, horn, wings, crown, stars) in enumerate([
        ("Magic Unicorn", True, False, False, True),
        ("Flying Pegasus", False, True, False, True),
        ("Royal Unicorn", True, False, True, False),
        ("Winged Unicorn", True, True, False, True),
        ("Baby Pony", False, False, False, False),
        ("Starlight Unicorn", True, False, False, True),
        ("Cloud Pony", False, True, False, False),
        ("Princess Unicorn", True, False, True, True),
        ("Rainbow Foal", False, False, True, True),
        ("Dream Unicorn", True, True, True, False),
    ]):
        s = []
        if wings:
            s += [poly([(270, 430), (105, 275), (145, 455), (240, 475)]),
                  poly([(330, 430), (495, 275), (455, 455), (360, 475)])]
        s += [
            rrect(195, 415, 215, 135, 56),
            rrect(205, 535, 42, 135, 16), rrect(260, 535, 42, 135, 16),
            rrect(325, 535, 42, 135, 16), rrect(368, 535, 42, 135, 16),
            rrect(215, 265, 86, 175, 34),
            oval(245, 270, 92, 68),
            poly([(255, 210), (275, 150), (305, 210)]),
            poly([(410, 450), (495, 415), (480, 545), (410, 520)]),
            oval(205, 255, 11, 11, fill="#111111", sw=0),
        ]
        if horn:
            s.append(poly([(195, 225), (135, 110), (235, 200)]))
        if crown:
            s.append(poly([(225, 195), (235, 135), (270, 170), (300, 125), (330, 170), (350, 195)]))
        if stars:
            s.append(poly(star_pts(445, 195 + (idx % 3) * 30, 42, 18, 5)))
        items.append((title, "Unicorns & Ponies", s))

    # --- Dragons & Knights (10) ---
    items.append(("Baby Dragon", "Dragons & Knights", [
        poly([(210, 415), (95, 305), (125, 485), (210, 485)]),
        poly([(390, 415), (505, 305), (475, 485), (390, 485)]),
        oval(300, 505, 130, 145),
        oval(300, 525, 76, 92),
        oval(300, 305, 108, 94),
        poly([(230, 235), (195, 155), (265, 215)]),
        poly([(370, 235), (405, 155), (335, 215)]),
        oval(220, 645, 48, 32), oval(380, 645, 48, 32),
    ] + smiley_face(300, 290, 38, 11, 34, 28)))
    items.append(("Knight Shield", "Dragons & Knights", [
        poly([(125, 165), (475, 165), (475, 445), (300, 675), (125, 445)]),
        poly([(165, 205), (435, 205), (435, 430), (300, 620), (165, 430)]),
        line(300, 205, 300, 620),
        line(165, 375, 435, 375),
        poly(star_pts(300, 375, 56, 24, 5)),
    ]))
    items.append(("Knight Helmet", "Dragons & Knights", [
        poly([(265, 195), (300, 95), (385, 145), (345, 215)]),
        oval(300, 395, 165, 205),
        rrect(165, 435, 270, 185, 28),
        rrect(195, 370, 210, 46, 14),
        line(245, 470, 245, 585), line(300, 470, 300, 585), line(355, 470, 355, 585),
    ]))
    items.append(("Magic Sword", "Dragons & Knights", [
        poly([(260, 475), (260, 205), (300, 105), (340, 205), (340, 475)]),
        line(300, 145, 300, 475),
        rrect(165, 470, 270, 52, 22),
        rrect(272, 522, 56, 128, 14),
        oval(300, 675, 44, 44),
        poly(star_pts(300, 496, 28, 12, 5)),
    ]))
    items.append(("Dragon Egg", "Dragons & Knights", [
        oval(300, 415, 178, 240),
        poly([(155, 345), (225, 405), (300, 335), (375, 405), (445, 345)], fill="none"),
        poly([(145, 495), (225, 555), (300, 485), (375, 555), (455, 495)], fill="none"),
        poly(reg_poly(300, 270, 42, 6)),
        poly(reg_poly(230, 445, 36, 6)),
        poly(reg_poly(370, 445, 36, 6)),
    ]))
    items.append(("Royal Banner", "Dragons & Knights", [
        rrect(105, 135, 390, 38, 14),
        poly([(145, 173), (455, 173), (455, 545), (300, 685), (145, 545)]),
        poly([(185, 210), (415, 210), (415, 525), (300, 635), (185, 525)]),
        poly(star_pts(300, 385, 86, 38, 5)),
    ]))
    items.append(("Treasure Key", "Dragons & Knights", [
        oval(300, 245, 118, 118),
        oval(300, 245, 56, 56),
        rrect(272, 355, 56, 325, 16),
        rrect(328, 525, 92, 46, 12),
        rrect(328, 605, 112, 46, 12),
        poly(heart_pts(300, 245, 2.5)),
    ]))
    items.append(("Castle Gate", "Dragons & Knights", [
        rrect(115, 235, 370, 445, 16),
        rrect(105, 175, 76, 75, 10), rrect(262, 175, 76, 75, 10), rrect(419, 175, 76, 75, 10),
        rrect(195, 375, 210, 305, 105),
        line(245, 385, 245, 680), line(300, 375, 300, 680), line(355, 385, 355, 680),
        line(195, 490, 405, 490), line(195, 585, 405, 585),
    ]))
    items.append(("Fire Dragon Head", "Dragons & Knights", [
        poly([(165, 225), (125, 120), (225, 195)]),
        poly([(435, 225), (475, 120), (375, 195)]),
        rrect(155, 215, 290, 265, 85),
        rrect(195, 375, 210, 125, 48),
        oval(245, 425, 16, 16), oval(355, 425, 16, 16),
        poly([(235, 515), (300, 685), (365, 515)]),
        poly([(265, 515), (300, 620), (335, 515)]),
    ] + cute_eyes(300, 315, 56, 14)))
    items.append(("Knight Tower", "Dragons & Knights", [
        rrect(185, 285, 230, 395, 16),
        poly([(155, 295), (300, 125), (445, 295)]),
        poly([(300, 125), (300, 75), (395, 100), (300, 125)]),
        rrect(250, 520, 100, 160, 48),
        rrect(260, 355, 80, 95, 38),
    ]))

    # --- Mermaids & Sea Magic (10) ---
    items.append(("Mermaid Tail", "Mermaids & Sea Magic", [
        poly([(210, 165), (390, 165), (355, 505), (245, 505)]),
        poly([(300, 495), (125, 635), (225, 685), (300, 585), (375, 685), (475, 635)]),
        arc(255, 255, 38, 28, 0, 180), arc(345, 255, 38, 28, 0, 180),
        arc(300, 335, 38, 28, 0, 180),
        arc(265, 415, 36, 26, 0, 180), arc(335, 415, 36, 26, 0, 180),
    ]))
    items.append(("Pearl Clam", "Mermaids & Sea Magic", [
        oval(300, 355, 215, 155),
        oval(300, 545, 205, 110),
        oval(300, 455, 76, 76),
        line(300, 200, 300, 365), line(200, 235, 265, 385), line(400, 235, 335, 385),
    ]))
    items.append(("Sea Crown", "Mermaids & Sea Magic", [
        poly([(115, 545), (145, 265), (235, 395), (300, 205), (365, 395), (455, 265), (485, 545)]),
        rrect(115, 515, 370, 76, 24),
        oval(300, 365, 36, 48), oval(195, 445, 28, 34), oval(405, 445, 28, 34),
        oval(300, 185, 26, 26), oval(145, 245, 22, 22), oval(455, 245, 22, 22),
    ]))
    items.append(("Treasure Chest", "Mermaids & Sea Magic", [
        rrect(115, 365, 370, 265, 22),
        rrect(115, 215, 370, 165, 75),
        rrect(115, 345, 370, 42, 10),
        rrect(265, 335, 70, 88, 16),
        oval(300, 385, 18, 18),
        line(205, 225, 205, 630), line(395, 225, 395, 630),
    ]))
    items.append(("Magic Seashell", "Mermaids & Sea Magic", [
        poly([(300, 145), (495, 445), (395, 645), (205, 645), (105, 445)]),
        line(300, 145, 300, 645),
        line(300, 145, 205, 645), line(300, 145, 395, 645),
        line(300, 145, 145, 535), line(300, 145, 455, 535),
        rrect(220, 625, 160, 48, 18),
    ]))
    items.append(("Message Bottle", "Mermaids & Sea Magic", [
        rrect(255, 130, 90, 68, 14),
        rrect(240, 190, 120, 44, 14),
        rrect(255, 234, 90, 88, 12),
        rrect(165, 315, 270, 355, 72),
        rrect(225, 395, 150, 215, 22),
        line(255, 445, 345, 445), line(255, 495, 345, 495), line(255, 545, 345, 545),
    ]))
    items.append(("Starfish Wand", "Mermaids & Sea Magic", [
        rrect(282, 415, 36, 285, 14),
        poly(star_pts(300, 285, 165, 76, 5)),
        oval(300, 285, 48, 48),
        oval(300, 185, 16, 16), oval(225, 265, 16, 16), oval(375, 265, 16, 16),
    ]))
    items.append(("Coral Castle", "Mermaids & Sea Magic", [
        rrect(155, 345, 290, 325, 20),
        rrect(125, 235, 86, 435, 24),
        rrect(389, 235, 86, 435, 24),
        poly([(115, 245), (168, 135), (221, 245)]),
        poly([(379, 245), (432, 135), (485, 245)]),
        rrect(250, 505, 100, 165, 48),
        oval(300, 415, 46, 46),
        oval(105, 165, 22, 22), oval(495, 165, 22, 22),
    ]))
    items.append(("Sea Horse", "Mermaids & Sea Magic", [
        oval(275, 225, 86, 72),
        rrect(145, 215, 85, 38, 16),
        oval(315, 415, 92, 135),
        oval(285, 595, 76, 76),
        oval(285, 595, 34, 34),
        poly([(385, 355), (465, 395), (395, 455)]),
        oval(245, 210, 12, 12, fill="#111111", sw=0),
    ]))
    items.append(("Ocean Trident", "Mermaids & Sea Magic", [
        rrect(282, 225, 36, 475, 14),
        rrect(145, 345, 310, 42, 18),
        rrect(145, 195, 38, 185, 16),
        rrect(417, 195, 38, 185, 16),
        poly([(135, 205), (164, 120), (193, 205)]),
        poly([(270, 235), (300, 105), (330, 235)]),
        poly([(407, 205), (436, 120), (465, 205)]),
    ]))

    # --- Fairies & Magic (10) ---
    items.append(("Fairy Wings", "Fairies & Magic", [
        oval(195, 295, 125, 145), oval(405, 295, 125, 145),
        oval(215, 525, 95, 125), oval(385, 525, 95, 125),
        oval(195, 295, 56, 68), oval(405, 295, 56, 68),
        rrect(278, 235, 44, 355, 22),
        poly(star_pts(300, 175, 46, 20, 5)),
    ]))
    items.append(("Toadstool House", "Fairies & Magic", [
        rrect(195, 415, 210, 255, 24),
        oval(300, 355, 235, 155),
        rrect(85, 385, 430, 52, 24),
        rrect(252, 515, 96, 155, 46),
        oval(205, 305, 38, 34), oval(310, 265, 44, 38), oval(405, 315, 34, 32),
        oval(215, 535, 26, 26), oval(385, 535, 26, 26),
    ]))
    items.append(("Magic Wand", "Fairies & Magic", [
        rrect(282, 365, 36, 335, 16),
        poly(star_pts(300, 255, 155, 68, 5)),
        poly(star_pts(300, 255, 86, 38, 5)),
        poly(star_pts(135, 425, 36, 15, 5)),
        poly(star_pts(465, 425, 36, 15, 5)),
    ]))
    items.append(("Crystal Ball", "Fairies & Magic", [
        oval(300, 345, 185, 185),
        poly(star_pts(300, 345, 78, 32, 6)),
        oval(215, 265, 28, 28), oval(385, 265, 22, 22),
        rrect(175, 515, 250, 58, 18),
        poly([(135, 655), (465, 655), (415, 573), (185, 573)]),
    ]))
    items.append(("Potion Bottle", "Fairies & Magic", [
        rrect(255, 125, 90, 68, 14),
        rrect(235, 185, 130, 44, 14),
        rrect(260, 229, 80, 82, 10),
        oval(300, 485, 175, 185),
        poly(heart_pts(300, 495, 5.2)),
        oval(225, 395, 24, 24), oval(375, 395, 20, 20),
    ]))
    items.append(("Fairy Lantern", "Fairies & Magic", [
        oval(300, 145, 46, 46, fill="none"),
        poly([(175, 245), (300, 175), (425, 245)]),
        rrect(165, 245, 270, 345, 24),
        rrect(145, 585, 310, 58, 18),
        poly(star_pts(300, 415, 74, 30, 6)),
        oval(220, 325, 18, 18), oval(380, 325, 18, 18),
    ]))
    items.append(("Magic Spell Book", "Fairies & Magic", [
        rrect(135, 155, 330, 495, 28),
        rrect(135, 155, 62, 495, 18),
        rrect(225, 205, 205, 395, 18),
        poly(star_pts(328, 365, 76, 32, 5)),
        rrect(255, 495, 145, 48, 14),
    ]))
    items.append(("Enchanted Tree", "Fairies & Magic", [
        poly([(215, 685), (245, 435), (355, 435), (385, 685)]),
        rrect(268, 565, 64, 120, 32),
        oval(205, 335, 105, 95), oval(395, 335, 105, 95),
        oval(300, 245, 128, 112),
        poly(star_pts(300, 245, 44, 18, 5)),
        oval(195, 345, 26, 26), oval(405, 345, 26, 26),
    ]))
    items.append(("Princess Tiara", "Fairies & Magic", [
        poly([(105, 535), (145, 335), (225, 435), (300, 215), (375, 435), (455, 335), (495, 535)]),
        rrect(105, 510, 390, 62, 24),
        poly(heart_pts(300, 395, 3.8)),
        oval(185, 455, 26, 26), oval(415, 455, 26, 26),
    ]))
    items.append(("Magic Carpet", "Fairies & Magic", [
        rrect(115, 175, 370, 450, 24),
        rrect(155, 215, 290, 370, 16),
        rrect(195, 255, 210, 290, 12),
        poly(star_pts(300, 400, 82, 36, 8)),
        oval(115, 175, 24, 24), oval(485, 175, 24, 24),
        oval(115, 625, 24, 24), oval(485, 625, 24, 24),
    ]))

    # --- Princes & Castles (10) ---
    items.append(("Royal Carriage", "Princes & Castles", [
        oval(300, 375, 185, 165),
        rrect(245, 315, 110, 115, 24),
        oval(185, 575, 76, 76), oval(185, 575, 30, 30),
        oval(415, 575, 76, 76), oval(415, 575, 30, 30),
        poly([(255, 215), (275, 155), (300, 195), (325, 155), (345, 215)]),
        rrect(145, 515, 310, 34, 14),
    ]))
    items.append(("Golden Crown", "Princes & Castles", [
        poly([(115, 535), (115, 275), (215, 395), (300, 225), (385, 395), (485, 275), (485, 535)]),
        rrect(115, 505, 370, 82, 18),
        oval(115, 255, 26, 26), oval(300, 205, 32, 32), oval(485, 255, 26, 26),
        oval(210, 546, 22, 22), oval(300, 546, 26, 26), oval(390, 546, 22, 22),
    ]))
    items.append(("Magic Mirror", "Princes & Castles", [
        oval(300, 315, 165, 195),
        oval(300, 315, 118, 148),
        rrect(268, 500, 64, 195, 28),
        poly(star_pts(300, 315, 56, 24, 5)),
        oval(300, 110, 32, 32),
    ]))
    items.append(("Royal Throne", "Princes & Castles", [
        rrect(185, 155, 230, 315, 95),
        rrect(145, 445, 310, 88, 22),
        rrect(135, 365, 56, 165, 20),
        rrect(409, 365, 56, 165, 20),
        rrect(165, 533, 46, 135, 14),
        rrect(389, 533, 46, 135, 14),
        poly(star_pts(300, 295, 58, 24, 5)),
    ]))
    items.append(("Rose in Dome", "Princes & Castles", [
        rrect(145, 155, 310, 445, 155),
        rrect(115, 585, 370, 68, 22),
        rrect(288, 355, 24, 230, 10),
        oval(300, 315, 68, 68),
        oval(300, 315, 36, 36),
        poly([(288, 465), (205, 420), (235, 495)]),
        poly([(312, 465), (395, 420), (365, 495)]),
    ]))
    items.append(("Storybook Castle", "Princes & Castles", [
        rrect(145, 365, 310, 315, 16),
        rrect(115, 265, 76, 415, 14),
        rrect(409, 265, 76, 415, 14),
        rrect(255, 215, 90, 205, 14),
        poly([(105, 270), (153, 175), (201, 270)]),
        poly([(399, 270), (447, 175), (495, 270)]),
        poly([(245, 220), (300, 115), (355, 220)]),
        rrect(250, 515, 100, 165, 48),
    ]))
    items.append(("Feather Quill", "Princes & Castles", [
        poly([(165, 655), (265, 495), (345, 525), (165, 655)]),
        oval(355, 335, 115, 215),
        line(185, 625, 425, 145),
        rrect(145, 635, 145, 56, 18),
    ]))
    items.append(("Glass Slipper", "Princes & Castles", [
        poly([(125, 435), (215, 435), (275, 565), (465, 565), (485, 625), (135, 625)]),
        rrect(135, 545, 48, 125, 12),
        poly(heart_pts(425, 535, 3.0)),
        poly(star_pts(245, 265, 48, 20, 5)),
        poly(star_pts(395, 295, 36, 15, 5)),
    ]))
    items.append(("Royal Drum", "Princes & Castles", [
        rrect(135, 295, 330, 265, 20),
        oval(300, 295, 165, 46),
        oval(300, 560, 165, 46),
        poly([(145, 330), (225, 545), (300, 330), (375, 545), (455, 330)], fill="none"),
        line(155, 165, 335, 295), oval(148, 158, 22, 22),
        line(445, 165, 265, 295), oval(452, 158, 22, 22),
    ]))
    items.append(("Royal Goblet", "Princes & Castles", [
        poly([(165, 165), (435, 165), (395, 425), (205, 425)]),
        rrect(272, 425, 56, 175, 14),
        rrect(175, 595, 250, 58, 24),
        poly(star_pts(300, 295, 58, 24, 5)),
    ]))
    return items


# ==============================================================================
# BUNDLE 5: CUTE ANIMALS & FARM FRIENDS (50 drawings)
# ==============================================================================
def build_bundle_5():
    items = []
    # --- Farmyard (10) ---
    items.append(("Happy Cow", "Farmyard", [
        oval(175, 235, 54, 28), oval(425, 235, 54, 28),
        poly([(215, 205), (185, 130), (245, 185)]),
        poly([(385, 205), (415, 130), (355, 185)]),
        oval(300, 325, 138, 128),
        oval(300, 395, 108, 66),
        oval(265, 395, 14, 14), oval(335, 395, 14, 14),
        rrect(175, 445, 250, 195, 65),
        oval(240, 525, 42, 34), oval(360, 555, 38, 30),
    ] + cute_eyes(300, 295, 46, 12)))
    items.append(("Fluffy Sheep", "Farmyard", [
        oval(215, 395, 86, 86), oval(385, 395, 86, 86),
        oval(300, 345, 105, 95), oval(225, 515, 86, 82), oval(375, 515, 86, 82),
        oval(300, 485, 118, 105),
        oval(165, 355, 56, 26), oval(435, 355, 56, 26),
        oval(300, 395, 92, 82),
        rrect(215, 590, 38, 86, 14), rrect(347, 590, 38, 86, 14),
    ] + smiley_face(300, 385, 32, 10, 28, 22)))
    items.append(("Red Barn", "Farmyard", [
        poly([(105, 355), (175, 205), (300, 135), (425, 205), (495, 355)]),
        rrect(125, 345, 350, 325, 14),
        rrect(215, 455, 170, 215, 12),
        line(215, 455, 385, 670), line(385, 455, 215, 670),
        rrect(260, 255, 80, 72, 10),
    ]))
    items.append(("Farm Tractor", "Farmyard", [
        rrect(165, 245, 155, 165, 18),
        rrect(190, 275, 105, 95, 12),
        rrect(310, 325, 175, 155, 22),
        rrect(415, 225, 34, 105, 10),
        oval(215, 535, 108, 108), oval(215, 535, 48, 48),
        oval(435, 575, 66, 66), oval(435, 575, 26, 26),
        rrect(125, 465, 355, 44, 14),
    ]))
    items.append(("Little Piggy", "Farmyard", [
        poly([(185, 275), (155, 175), (255, 225)]),
        poly([(415, 275), (445, 175), (345, 225)]),
        oval(300, 415, 185, 185),
        oval(300, 445, 76, 56),
        oval(276, 445, 14, 18), oval(324, 445, 14, 18),
        rrect(205, 580, 48, 76, 18), rrect(347, 580, 48, 76, 18),
    ] + cute_eyes(300, 355, 54, 12)))
    items.append(("Farm Rooster", "Farmyard", [
        oval(255, 215, 28, 36), oval(300, 195, 30, 42), oval(345, 215, 28, 36),
        oval(300, 325, 96, 92),
        poly([(155, 325), (215, 305), (215, 355)]),
        oval(325, 505, 145, 125),
        poly([(455, 445), (535, 345), (505, 525), (445, 525)]),
        line(275, 625, 275, 695), line(355, 625, 355, 695),
        oval(275, 310, 12, 12, fill="#111111", sw=0),
    ]))
    items.append(("Pond Duckling", "Farmyard", [
        oval(265, 275, 96, 92),
        oval(145, 295, 56, 26),
        oval(325, 465, 158, 118),
        oval(335, 465, 86, 54),
        arc(205, 620, 95, 32, 0, 180), arc(395, 620, 95, 32, 0, 180),
        oval(245, 260, 12, 12, fill="#111111", sw=0),
    ]))
    items.append(("Farm Windmill", "Farmyard", [
        poly([(215, 685), (255, 345), (345, 345), (385, 685)]),
        rrect(265, 555, 70, 130, 34),
        poly([(300, 345), (145, 190), (205, 155), (300, 345)]),
        poly([(300, 345), (455, 190), (490, 250), (300, 345)]),
        poly([(300, 345), (145, 500), (110, 440), (300, 345)]),
        poly([(300, 345), (455, 500), (395, 535), (300, 345)]),
        oval(300, 345, 44, 44),
    ]))
    items.append(("Happy Horse", "Farmyard", [
        poly([(210, 235), (185, 145), (255, 205)]),
        poly([(390, 235), (415, 145), (345, 205)]),
        rrect(195, 205, 210, 245, 88),
        oval(300, 405, 96, 68),
        rrect(215, 455, 170, 205, 55),
        oval(268, 405, 14, 14), oval(332, 405, 14, 14),
    ] + cute_eyes(300, 310, 48, 12)))
    items.append(("Farm Silo", "Farmyard", [
        oval(300, 245, 145, 118),
        rrect(155, 245, 290, 425, 16),
        line(155, 365, 445, 365), line(155, 485, 445, 485), line(155, 595, 445, 595),
        rrect(255, 535, 90, 135, 16),
    ]))

    # --- Pets & Babies (10) ---
    items.append(("Playful Puppy", "Pets & Babies", [
        oval(155, 335, 58, 108), oval(445, 335, 58, 108),
        oval(300, 325, 135, 128),
        oval(300, 545, 135, 135),
        oval(300, 375, 42, 30),
        oval(215, 655, 48, 32), oval(385, 655, 48, 32),
        rrect(225, 435, 150, 34, 14),
        oval(300, 478, 22, 22),
    ] + cute_eyes(300, 300, 46, 12)))
    items.append(("Fluffy Kitten", "Pets & Babies", [
        poly([(175, 275), (165, 155), (265, 225)]),
        poly([(425, 275), (435, 155), (335, 225)]),
        oval(300, 335, 135, 118),
        oval(300, 545, 128, 135),
        poly([(285, 355), (315, 355), (300, 375)]),
        line(125, 345, 215, 355), line(125, 385, 215, 375),
        line(385, 355, 475, 345), line(385, 375, 475, 385),
    ] + cute_eyes(300, 315, 46, 12)))
    items.append(("Goldfish Bowl", "Pets & Babies", [
        oval(300, 435, 215, 195),
        rrect(195, 215, 210, 48, 20),
        oval(285, 445, 76, 48),
        poly([(355, 445), (425, 395), (425, 495)]),
        oval(255, 435, 10, 10, fill="#111111", sw=0),
        oval(245, 335, 20, 20), oval(295, 295, 24, 24),
    ]))
    items.append(("Cute Hamster", "Pets & Babies", [
        oval(185, 225, 48, 48), oval(415, 225, 48, 48),
        oval(300, 435, 175, 215),
        oval(300, 515, 108, 115),
        oval(205, 375, 46, 38), oval(395, 375, 46, 38),
        oval(300, 365, 22, 16),
    ] + cute_eyes(300, 315, 52, 13)))
    items.append(("Puppy House", "Pets & Babies", [
        rrect(135, 355, 330, 315, 20),
        poly([(95, 375), (300, 165), (505, 375)]),
        rrect(225, 465, 150, 205, 75),
        rrect(215, 295, 170, 48, 16),
        oval(215, 319, 26, 26), oval(385, 319, 26, 26),
    ]))
    items.append(("Talkative Parrot", "Pets & Babies", [
        oval(300, 255, 92, 92),
        poly([(215, 255), (155, 285), (215, 325)]),
        oval(315, 455, 105, 145),
        oval(355, 465, 64, 105),
        poly([(285, 595), (345, 595), (375, 715), (305, 695)]),
        rrect(125, 595, 350, 34, 14),
        oval(275, 235, 12, 12, fill="#111111", sw=0),
    ]))
    items.append(("Pet Tortoise", "Pets & Babies", [
        oval(300, 445, 185, 145),
        rrect(115, 475, 370, 56, 24),
        oval(485, 445, 68, 56),
        rrect(175, 530, 58, 86, 20), rrect(365, 530, 58, 86, 20),
        poly(reg_poly(300, 425, 62, 6)),
        oval(505, 435, 10, 10, fill="#111111", sw=0),
    ]))
    items.append(("Yarn Ball", "Pets & Babies", [
        oval(300, 405, 195, 195),
        arc(225, 405, 145, 185, -70, 140),
        arc(375, 405, 145, 185, 110, 140),
        arc(300, 285, 185, 105, 20, 140),
        arc(300, 525, 185, 105, 200, 140),
    ]))
    items.append(("Fluffy Bunny", "Pets & Babies", [
        oval(235, 195, 42, 118), oval(365, 195, 42, 118),
        oval(300, 365, 128, 118),
        oval(300, 555, 145, 128),
        oval(455, 585, 44, 44),
    ] + smiley_face(300, 355, 44, 12, 34, 24)))
    items.append(("Guinea Pig", "Pets & Babies", [
        oval(300, 435, 215, 155),
        oval(165, 345, 42, 48), oval(245, 325, 42, 48),
        oval(365, 435, 86, 135),
        rrect(175, 565, 54, 42, 16), rrect(375, 565, 54, 42, 16),
        oval(175, 415, 13, 13, fill="#111111", sw=0),
    ]))

    # --- Jungle & Safari (10) ---
    items.append(("Tall Giraffe", "Jungle & Safari", [
        rrect(255, 275, 86, 265, 24),
        oval(300, 235, 96, 82),
        rrect(245, 115, 22, 68, 8), oval(256, 112, 20, 20),
        rrect(333, 115, 22, 68, 8), oval(344, 112, 20, 20),
        oval(195, 205, 44, 24), oval(405, 205, 44, 24),
        rrect(195, 515, 210, 155, 54),
        oval(298, 385, 26, 22), oval(285, 455, 28, 22), oval(255, 585, 32, 26), oval(345, 585, 32, 26),
    ] + cute_eyes(300, 225, 38, 10)))
    items.append(("Safari Zebra", "Jungle & Safari", [
        oval(195, 215, 42, 58), oval(405, 215, 42, 58),
        oval(300, 325, 128, 135),
        oval(300, 405, 92, 64),
        rrect(195, 455, 210, 210, 62),
        line(195, 515, 285, 535), line(315, 535, 405, 515),
        line(195, 585, 285, 605), line(315, 605, 405, 585),
    ] + cute_eyes(300, 305, 44, 12)))
    items.append(("Happy Hippo", "Jungle & Safari", [
        oval(205, 215, 38, 38), oval(395, 215, 38, 38),
        oval(300, 325, 145, 128),
        oval(300, 425, 175, 108),
        oval(235, 405, 22, 18), oval(365, 405, 22, 18),
        rrect(225, 485, 38, 42, 8), rrect(337, 485, 38, 42, 8),
        rrect(185, 525, 230, 145, 52),
    ] + cute_eyes(300, 295, 48, 12)))
    items.append(("Jungle Monkey", "Jungle & Safari", [
        oval(145, 325, 58, 58), oval(455, 325, 58, 58),
        oval(300, 335, 135, 125),
        oval(300, 375, 96, 72),
        oval(300, 545, 125, 135),
        oval(300, 555, 76, 86),
    ] + smiley_face(300, 325, 40, 11, 55, 34)))
    items.append(("Tiger Cub", "Jungle & Safari", [
        oval(195, 215, 48, 48), oval(405, 215, 48, 48),
        oval(300, 345, 155, 145),
        oval(300, 555, 135, 128),
        poly([(285, 365), (315, 365), (300, 388)]),
        line(265, 215, 275, 265), line(300, 200, 300, 265), line(335, 215, 325, 265),
        line(155, 345, 205, 345), line(395, 345, 445, 345),
    ] + cute_eyes(300, 325, 48, 12)))
    items.append(("Tropical Toucan", "Jungle & Safari", [
        oval(245, 275, 92, 92),
        poly([(320, 215), (515, 265), (485, 345), (320, 335)]),
        line(435, 245, 425, 340),
        oval(255, 485, 108, 145),
        oval(245, 485, 62, 95),
        rrect(115, 615, 370, 36, 14),
        oval(245, 265, 14, 14, fill="#111111", sw=0),
    ]))
    items.append(("Sleepy Koala", "Jungle & Safari", [
        oval(145, 305, 76, 82), oval(455, 305, 76, 82),
        oval(145, 305, 42, 46), oval(455, 305, 42, 46),
        oval(300, 345, 145, 135),
        oval(300, 375, 38, 56),
        oval(300, 565, 135, 118),
    ] + cute_eyes(300, 325, 56, 12)))
    items.append(("Desert Camel", "Jungle & Safari", [
        oval(300, 385, 145, 115),
        oval(245, 315, 74, 86), oval(355, 315, 74, 86),
        rrect(145, 245, 68, 185, 28),
        oval(145, 255, 68, 48),
        rrect(195, 485, 38, 185, 14), rrect(260, 485, 38, 185, 14),
        rrect(325, 485, 38, 185, 14), rrect(385, 485, 38, 185, 14),
        oval(125, 245, 10, 10, fill="#111111", sw=0),
    ]))
    items.append(("Happy Rhino", "Jungle & Safari", [
        oval(275, 445, 185, 135),
        oval(445, 425, 96, 86),
        poly([(505, 395), (565, 295), (535, 425)]),
        poly([(465, 375), (495, 320), (495, 385)]),
        rrect(155, 545, 58, 115, 18), rrect(355, 545, 58, 115, 18),
        oval(455, 405, 12, 12, fill="#111111", sw=0),
    ]))
    items.append(("Hanging Sloth", "Jungle & Safari", [
        rrect(75, 165, 450, 42, 18),
        rrect(165, 185, 46, 185, 20), rrect(389, 185, 46, 185, 20),
        oval(300, 435, 165, 145),
        oval(300, 365, 115, 96),
        oval(255, 355, 34, 24), oval(345, 355, 34, 24),
    ] + smiley_face(300, 355, 42, 10, 34, 26)))

    # --- Arctic & Forest (10) ---
    items.append(("Polar Bear", "Arctic & Forest", [
        oval(195, 215, 46, 46), oval(405, 215, 46, 46),
        oval(300, 335, 145, 135),
        oval(300, 385, 76, 56),
        oval(300, 365, 26, 20),
        oval(300, 555, 155, 135),
        oval(215, 655, 48, 36), oval(385, 655, 48, 36),
    ] + cute_eyes(300, 310, 46, 12)))
    items.append(("Arctic Fox", "Arctic & Forest", [
        poly([(185, 275), (155, 135), (275, 225)]),
        poly([(415, 275), (445, 135), (325, 225)]),
        poly([(145, 335), (300, 455), (455, 335), (395, 235), (205, 235)]),
        oval(300, 565, 128, 125),
        oval(435, 595, 86, 54),
        oval(300, 435, 22, 18, fill="#111111", sw=0),
    ] + cute_eyes(300, 325, 48, 12)))
    items.append(("Forest Deer", "Arctic & Forest", [
        poly([(225, 235), (155, 115), (205, 155), (245, 115), (255, 235)]),
        poly([(375, 235), (445, 115), (395, 155), (355, 115), (345, 235)]),
        oval(300, 335, 115, 128),
        rrect(215, 465, 170, 205, 65),
        oval(265, 545, 24, 24), oval(335, 545, 24, 24), oval(300, 605, 24, 24),
        oval(300, 405, 26, 20),
    ] + cute_eyes(300, 315, 44, 12)))
    items.append(("Cute Hedgehog", "Arctic & Forest", [
        poly(star_pts(300, 425, 235, 175, 14)),
        oval(300, 455, 145, 145),
        oval(300, 495, 26, 20, fill="#111111", sw=0),
        oval(215, 605, 42, 32), oval(385, 605, 42, 32),
    ] + cute_eyes(300, 425, 46, 12)))
    items.append(("Bushy Squirrel", "Arctic & Forest", [
        oval(425, 365, 118, 175),
        oval(425, 365, 62, 115),
        oval(235, 285, 86, 82),
        poly([(195, 225), (185, 165), (235, 205)]),
        poly([(255, 225), (275, 165), (295, 215)]),
        oval(245, 495, 108, 135),
        oval(175, 485, 48, 56),
        oval(215, 275, 12, 12, fill="#111111", sw=0),
    ]))
    items.append(("Forest Raccoon", "Arctic & Forest", [
        poly([(185, 265), (165, 165), (265, 225)]),
        poly([(415, 265), (435, 165), (335, 225)]),
        oval(300, 345, 155, 128),
        oval(235, 335, 58, 38), oval(365, 335, 58, 38),
        oval(300, 415, 26, 20),
        oval(300, 565, 135, 125),
    ] + cute_eyes(300, 335, 64, 12)))
    items.append(("Arctic Seal", "Arctic & Forest", [
        oval(300, 475, 175, 135),
        oval(300, 275, 108, 102),
        oval(300, 315, 62, 38),
        oval(300, 295, 22, 16),
        poly([(145, 535), (85, 605), (195, 605)]),
        poly([(455, 535), (515, 605), (405, 605)]),
    ] + cute_eyes(300, 265, 38, 11)))
    items.append(("Snowy Owl", "Arctic & Forest", [
        oval(300, 415, 165, 215),
        oval(245, 305, 56, 56), oval(355, 305, 56, 56),
        poly([(275, 355), (325, 355), (300, 405)]),
        oval(300, 515, 102, 86),
        oval(165, 455, 48, 115), oval(435, 455, 48, 115),
    ] + cute_eyes(300, 305, 55, 14)))
    items.append(("Happy Moose", "Arctic & Forest", [
        oval(165, 195, 96, 56), oval(435, 195, 96, 56),
        rrect(210, 245, 180, 245, 78),
        oval(300, 435, 118, 72),
        rrect(205, 495, 190, 175, 55),
        oval(265, 435, 16, 16), oval(335, 435, 16, 16),
    ] + cute_eyes(300, 335, 46, 12)))
    items.append(("Happy Beaver", "Arctic & Forest", [
        oval(205, 235, 38, 38), oval(395, 235, 38, 38),
        oval(300, 345, 138, 128),
        rrect(274, 415, 26, 46, 8), rrect(300, 415, 26, 46, 8),
        oval(300, 555, 145, 125),
        oval(465, 605, 86, 42),
    ] + cute_eyes(300, 325, 46, 12)))

    # --- Bugs & Garden (10) ---
    items.append(("Lucky Ladybug", "Bugs & Garden", [
        oval(300, 245, 102, 76),
        oval(300, 455, 185, 205),
        line(300, 265, 300, 660),
        oval(215, 375, 34, 34), oval(385, 375, 34, 34),
        oval(195, 485, 38, 38), oval(405, 485, 38, 38),
        oval(235, 585, 30, 30), oval(365, 585, 30, 30),
        line(245, 185, 215, 125), line(355, 185, 385, 125),
    ] + cute_eyes(300, 235, 36, 10)))
    items.append(("Buzzy Bee", "Bugs & Garden", [
        oval(215, 255, 92, 62), oval(385, 255, 92, 62),
        oval(300, 435, 165, 185),
        rrect(155, 385, 290, 46, 12),
        rrect(155, 485, 290, 46, 12),
        poly([(275, 615), (325, 615), (300, 685)]),
        line(245, 265, 215, 185), line(355, 265, 385, 185),
    ] + smiley_face(300, 315, 38, 10, 32, 24)))
    items.append(("Cute Caterpillar", "Bugs & Garden", [
        oval(145, 445, 76, 76),
        oval(235, 475, 72, 72),
        oval(325, 445, 72, 72),
        oval(415, 475, 72, 72),
        oval(485, 435, 64, 64),
        line(115, 375, 95, 295), line(175, 375, 195, 295),
        oval(95, 290, 16, 16), oval(195, 290, 16, 16),
    ] + smiley_face(145, 435, 24, 9, 24, 20)))
    items.append(("Garden Snail", "Bugs & Garden", [
        oval(335, 375, 155, 155),
        oval(335, 375, 105, 105),
        oval(335, 375, 56, 56),
        rrect(115, 515, 365, 96, 48),
        oval(165, 475, 68, 72),
        line(135, 415, 115, 335), oval(115, 325, 18, 18),
        line(185, 415, 205, 335), oval(205, 325, 18, 18),
    ]))
    items.append(("Dragonfly", "Bugs & Garden", [
        oval(175, 315, 118, 44), oval(425, 315, 118, 44),
        oval(185, 415, 108, 40), oval(415, 415, 108, 40),
        oval(300, 225, 62, 56),
        rrect(275, 275, 50, 395, 24),
        line(275, 385, 325, 385), line(275, 475, 325, 475), line(275, 565, 325, 565),
    ] + cute_eyes(300, 215, 26, 11)))
    items.append(("Smiling Spider", "Bugs & Garden", [
        line(300, 80, 300, 255),
        oval(300, 415, 145, 145),
        line(165, 365, 85, 305), line(155, 415, 75, 415), line(165, 465, 85, 525), line(205, 525, 125, 605),
        line(435, 365, 515, 305), line(445, 415, 525, 415), line(435, 465, 515, 525), line(395, 525, 475, 605),
    ] + smiley_face(300, 395, 44, 14, 48, 34)))
    items.append(("Shiny Beetle", "Bugs & Garden", [
        oval(300, 245, 96, 72),
        oval(300, 465, 175, 205),
        line(300, 285, 300, 670),
        poly([(255, 185), (215, 105), (275, 165)]),
        poly([(345, 185), (385, 105), (325, 165)]),
        rrect(195, 385, 76, 155, 32), rrect(329, 385, 76, 155, 32),
    ]))
    items.append(("Glowing Firefly", "Bugs & Garden", [
        oval(205, 315, 95, 58), oval(395, 315, 95, 58),
        oval(300, 255, 78, 72),
        oval(300, 415, 92, 115),
        oval(300, 565, 96, 86),
        poly(star_pts(300, 565, 52, 22, 6)),
    ] + cute_eyes(300, 245, 28, 10)))
    items.append(("Happy Ant", "Bugs & Garden", [
        oval(175, 395, 76, 76),
        oval(300, 435, 66, 62),
        oval(435, 415, 92, 82),
        line(145, 325, 115, 255), line(205, 325, 235, 255),
        line(265, 495, 225, 595), line(300, 495, 300, 595), line(335, 495, 375, 595),
    ] + cute_eyes(175, 385, 24, 9)))
    items.append(("Grasshopper", "Bugs & Garden", [
        oval(185, 375, 72, 64),
        oval(335, 425, 145, 68),
        poly([(285, 425), (385, 255), (465, 535), (435, 545), (375, 325), (325, 445)]),
        line(155, 315, 105, 245), line(205, 315, 235, 245),
        oval(165, 365, 11, 11, fill="#111111", sw=0),
    ]))
    return items


# ==============================================================================
# BUNDLE 6: WORLD LANDMARKS, VEHICLES & JOBS (50 drawings)
# ==============================================================================
def build_bundle_6():
    items = []
    # --- World Landmarks (10) ---
    items.append(("Eiffel Tower", "World Landmarks", [
        poly([(278, 115), (322, 115), (365, 465), (475, 685), (385, 685), (345, 565), (255, 565), (215, 685), (125, 685), (235, 465)]),
        rrect(215, 355, 170, 38, 10),
        rrect(175, 485, 250, 44, 12),
        arc(300, 685, 105, 95, 180, 180, 10),
    ]))
    items.append(("Taj Mahal", "World Landmarks", [
        rrect(115, 625, 370, 56, 14),
        rrect(165, 375, 270, 250, 14),
        oval(300, 315, 108, 118),
        rrect(250, 475, 100, 150, 48),
        rrect(105, 315, 44, 310, 10), oval(127, 295, 28, 32),
        rrect(451, 315, 44, 310, 10), oval(473, 295, 28, 32),
        line(300, 135, 300, 198),
    ]))
    items.append(("Great Pyramids", "World Landmarks", [
        oval(455, 195, 68, 68),
        poly([(105, 635), (285, 255), (465, 635)]),
        poly([(325, 635), (445, 385), (535, 635)]),
        line(285, 255, 345, 635),
        rrect(75, 625, 450, 48, 16),
    ]))
    items.append(("Pagoda Temple", "World Landmarks", [
        poly([(115, 555), (485, 555), (435, 485), (165, 485)]),
        rrect(185, 555, 230, 115, 12),
        poly([(145, 425), (455, 425), (405, 355), (195, 355)]),
        rrect(215, 425, 170, 72, 10),
        poly([(175, 305), (425, 305), (300, 175)]),
        rrect(235, 305, 130, 62, 10),
        rrect(270, 585, 60, 85, 10),
    ]))
    items.append(("Clock Tower", "World Landmarks", [
        rrect(195, 265, 210, 415, 16),
        poly([(185, 265), (300, 115), (415, 265)]),
        oval(300, 385, 78, 78),
        line(300, 385, 300, 330), line(300, 385, 345, 385),
        rrect(235, 515, 130, 165, 16),
    ]))
    items.append(("Coastal Lighthouse", "World Landmarks", [
        poly([(215, 665), (250, 265), (350, 265), (385, 665)]),
        rrect(230, 205, 140, 65, 12),
        poly([(215, 205), (300, 125), (385, 205)]),
        rrect(235, 385, 130, 62, 8),
        rrect(225, 515, 150, 62, 8),
        rrect(115, 650, 370, 44, 18),
    ]))
    items.append(("Snow Igloo", "World Landmarks", [
        oval(300, 545, 225, 215),
        rrect(65, 555, 470, 220, 8, fill="white", sw=0),
        line(75, 555, 525, 555),
        rrect(225, 425, 150, 135, 72),
        rrect(250, 455, 100, 100, 48),
        line(115, 445, 485, 445), line(155, 375, 445, 375),
    ]))
    items.append(("Suspension Bridge", "World Landmarks", [
        rrect(75, 495, 450, 48, 12),
        rrect(165, 215, 48, 455, 12),
        rrect(387, 215, 48, 455, 12),
        arc(300, 245, 115, 245, 0, 180, 10),
        line(75, 495, 185, 225), line(415, 225, 525, 495),
        line(245, 495, 245, 415), line(300, 495, 300, 445), line(355, 495, 355, 415),
    ]))
    items.append(("Liberty Torch", "World Landmarks", [
        oval(300, 215, 72, 118),
        oval(300, 235, 34, 62),
        rrect(205, 335, 190, 56, 18),
        poly([(235, 391), (365, 391), (335, 675), (265, 675)]),
        rrect(235, 655, 130, 42, 16),
    ]))
    items.append(("Stone Arch", "World Landmarks", [
        rrect(115, 215, 370, 465, 20),
        rrect(95, 185, 410, 56, 14),
        rrect(215, 405, 170, 275, 85),
        rrect(145, 285, 310, 72, 14),
    ]))

    # --- Rescue & City Vehicles (10) ---
    items.append(("Fire Truck", "Rescue & City Vehicles", [
        rrect(105, 355, 390, 195, 24),
        rrect(355, 285, 130, 115, 20),
        rrect(380, 310, 82, 68, 12),
        rrect(115, 295, 225, 44, 12),
        oval(195, 565, 64, 64), oval(195, 565, 26, 26),
        oval(415, 565, 64, 64), oval(415, 565, 26, 26),
        oval(405, 265, 28, 22),
    ]))
    items.append(("Police Car", "Rescue & City Vehicles", [
        rrect(95, 405, 410, 145, 34),
        poly([(165, 405), (225, 285), (375, 285), (435, 405)]),
        rrect(272, 245, 56, 40, 14),
        oval(185, 565, 62, 62), oval(185, 565, 26, 26),
        oval(415, 565, 62, 62), oval(415, 565, 26, 26),
        poly(star_pts(300, 475, 38, 16, 5)),
    ]))
    items.append(("Ambulance", "Rescue & City Vehicles", [
        rrect(105, 315, 385, 235, 28),
        rrect(375, 345, 92, 86, 14),
        rrect(215, 375, 42, 115, 10),
        rrect(178, 412, 116, 42, 10),
        oval(185, 565, 62, 62), oval(185, 565, 26, 26),
        oval(415, 565, 62, 62), oval(415, 565, 26, 26),
        oval(300, 295, 34, 22),
    ]))
    items.append(("School Bus", "Rescue & City Vehicles", [
        rrect(85, 315, 430, 235, 28),
        rrect(115, 355, 76, 78, 12), rrect(208, 355, 76, 78, 12),
        rrect(301, 355, 76, 78, 12), rrect(394, 355, 92, 78, 12),
        rrect(85, 455, 430, 34, 8),
        oval(175, 565, 62, 62), oval(175, 565, 26, 26),
        oval(425, 565, 62, 62), oval(425, 565, 26, 26),
    ]))
    items.append(("Dump Truck", "Rescue & City Vehicles", [
        poly([(105, 295), (345, 295), (315, 475), (135, 475)]),
        rrect(345, 345, 145, 185, 22),
        rrect(375, 375, 86, 76, 12),
        rrect(115, 475, 375, 68, 18),
        oval(195, 565, 66, 66), oval(195, 565, 28, 28),
        oval(415, 565, 66, 66), oval(415, 565, 28, 28),
    ]))
    items.append(("Bulldozer", "Rescue & City Vehicles", [
        rrect(155, 315, 195, 195, 24),
        rrect(185, 345, 115, 95, 14),
        rrect(115, 505, 285, 96, 48),
        oval(175, 553, 32, 32), oval(255, 553, 32, 32), oval(335, 553, 32, 32),
        poly([(400, 525), (495, 415), (515, 575), (415, 575)]),
    ]))
    items.append(("Excavator", "Rescue & City Vehicles", [
        rrect(135, 345, 185, 165, 22),
        rrect(165, 375, 115, 86, 12),
        rrect(105, 505, 245, 92, 46),
        poly([(315, 415), (415, 225), (455, 245), (355, 435)]),
        poly([(425, 235), (505, 415), (465, 435), (395, 255)]),
        poly([(455, 435), (535, 455), (505, 545), (435, 505)]),
    ]))
    items.append(("Tow Truck", "Rescue & City Vehicles", [
        rrect(255, 325, 225, 205, 24),
        rrect(355, 355, 95, 82, 12),
        rrect(115, 445, 365, 86, 18),
        line(245, 445, 125, 255), line(125, 255, 125, 365),
        oval(125, 385, 24, 24),
        oval(185, 555, 60, 60), oval(415, 555, 60, 60),
    ]))
    items.append(("City Taxi", "Rescue & City Vehicles", [
        rrect(95, 415, 410, 135, 34),
        poly([(175, 415), (235, 295), (365, 295), (425, 415)]),
        rrect(255, 255, 90, 42, 12),
        rrect(145, 465, 44, 34, 4), rrect(233, 465, 44, 34, 4),
        rrect(321, 465, 44, 34, 4), rrect(409, 465, 44, 34, 4),
        oval(185, 565, 60, 60), oval(415, 565, 60, 60),
    ]))
    items.append(("Steam Roller", "Rescue & City Vehicles", [
        rrect(165, 325, 215, 175, 22),
        rrect(205, 355, 105, 86, 12),
        oval(445, 525, 88, 88), oval(445, 525, 38, 38),
        oval(195, 555, 62, 62), oval(195, 555, 26, 26),
        rrect(145, 475, 285, 48, 16),
    ]))

    # --- Air & Sea Travel (10) ---
    items.append(("Vintage Biplane", "Air & Sea Travel", [
        rrect(115, 245, 370, 46, 20),
        rrect(115, 375, 370, 46, 20),
        oval(300, 345, 76, 92),
        oval(300, 345, 26, 26),
        line(185, 291, 185, 375), line(415, 291, 415, 375),
        oval(215, 525, 44, 44), oval(385, 525, 44, 44),
        line(245, 425, 215, 525), line(355, 425, 385, 525),
    ]))
    items.append(("Cruise Ship", "Air & Sea Travel", [
        rrect(215, 195, 56, 105, 10), rrect(329, 195, 56, 105, 10),
        rrect(165, 295, 270, 95, 16),
        rrect(135, 385, 330, 88, 16),
        poly([(95, 473), (505, 473), (445, 625), (155, 625)]),
        oval(205, 535, 24, 24), oval(300, 535, 24, 24), oval(395, 535, 24, 24),
    ]))
    items.append(("Jet Plane", "Air & Sea Travel", [
        oval(300, 395, 56, 255),
        poly([(255, 355), (85, 465), (85, 515), (255, 455)]),
        poly([(345, 355), (515, 465), (515, 515), (345, 455)]),
        poly([(268, 575), (195, 645), (195, 675), (275, 635)]),
        poly([(332, 575), (405, 645), (405, 675), (325, 635)]),
        oval(300, 235, 24, 38),
    ]))
    items.append(("Parachute", "Air & Sea Travel", [
        oval(300, 315, 215, 155),
        rrect(75, 325, 450, 165, 8, fill="white", sw=0),
        line(85, 325, 515, 325),
        line(115, 325, 265, 565), line(225, 325, 285, 565),
        line(375, 325, 315, 565), line(485, 325, 335, 565),
        rrect(245, 565, 110, 96, 20),
        line(215, 175, 215, 325), line(300, 160, 300, 325), line(385, 175, 385, 325),
    ]))
    items.append(("Sailing Yacht", "Air & Sea Travel", [
        rrect(290, 145, 20, 355, 8),
        poly([(290, 165), (125, 465), (290, 465)]),
        poly([(310, 195), (465, 465), (310, 465)]),
        poly([(105, 505), (495, 505), (435, 625), (165, 625)]),
        oval(245, 565, 22, 22), oval(355, 565, 22, 22),
    ]))
    items.append(("Sky Blimp", "Air & Sea Travel", [
        oval(300, 355, 225, 135),
        poly([(465, 275), (535, 225), (515, 325)]),
        poly([(465, 435), (535, 485), (515, 385)]),
        rrect(225, 485, 150, 72, 22),
        line(115, 355, 485, 355),
        poly(star_pts(300, 355, 46, 20, 5)),
    ]))
    items.append(("Cargo Ship", "Air & Sea Travel", [
        rrect(135, 355, 92, 92, 10), rrect(235, 355, 92, 92, 10), rrect(185, 265, 92, 92, 10),
        rrect(345, 245, 105, 205, 16),
        rrect(368, 285, 58, 52, 10),
        poly([(95, 445), (505, 445), (445, 615), (155, 615)]),
    ]))
    items.append(("Paddle Kayak", "Air & Sea Travel", [
        oval(300, 435, 245, 76),
        oval(300, 435, 108, 44),
        line(165, 215, 435, 655),
        oval(155, 205, 42, 24), oval(445, 665, 42, 24),
    ]))
    items.append(("Speed Boat", "Air & Sea Travel", [
        poly([(95, 485), (505, 485), (445, 605), (135, 605)]),
        poly([(185, 485), (275, 355), (435, 355), (465, 485)]),
        rrect(285, 385, 125, 62, 14),
        line(145, 545, 455, 545),
    ]))
    items.append(("Glider Plane", "Air & Sea Travel", [
        poly([(300, 145), (515, 465), (300, 385), (85, 465)]),
        line(300, 145, 300, 595),
        poly([(300, 595), (225, 665), (375, 665)]),
    ]))

    # --- Community Helpers (10) ---
    items.append(("Doctor Medical Kit", "Community Helpers", [
        rrect(225, 215, 150, 76, 24),
        rrect(115, 285, 370, 325, 34),
        rrect(268, 355, 64, 185, 14),
        rrect(208, 415, 184, 64, 14),
    ]))
    items.append(("Chef Hat", "Community Helpers", [
        oval(205, 275, 92, 92), oval(395, 275, 92, 92),
        oval(300, 225, 108, 102),
        rrect(165, 335, 270, 255, 22),
        rrect(165, 495, 270, 95, 16),
        line(235, 345, 235, 495), line(300, 345, 300, 495), line(365, 345, 365, 495),
    ]))
    items.append(("Firefighter Helmet", "Community Helpers", [
        oval(300, 435, 185, 185),
        rrect(95, 485, 410, 76, 36),
        poly([(245, 335), (355, 335), (345, 465), (300, 495), (255, 465)]),
        poly(star_pts(300, 405, 36, 16, 5)),
    ]))
    items.append(("Astronaut Helmet", "Community Helpers", [
        oval(300, 405, 205, 205),
        rrect(175, 285, 250, 195, 76),
        rrect(165, 575, 270, 76, 28),
        oval(235, 345, 26, 46),
        poly(star_pts(365, 395, 34, 14, 5)),
    ]))
    items.append(("Painter Palette", "Community Helpers", [
        oval(300, 415, 225, 195),
        oval(215, 505, 42, 42),
        oval(205, 335, 34, 34), oval(295, 275, 34, 34),
        oval(395, 315, 34, 34), oval(435, 415, 34, 34), oval(385, 515, 34, 34),
    ]))
    items.append(("Builder Hard Hat", "Community Helpers", [
        oval(300, 445, 195, 185),
        rrect(95, 485, 410, 62, 28),
        rrect(265, 255, 70, 235, 24),
        rrect(105, 545, 390, 95, 8, fill="white", sw=0),
        line(105, 545, 495, 545),
    ]))
    items.append(("Police Badge", "Community Helpers", [
        poly([(145, 185), (455, 185), (475, 445), (300, 665), (125, 445)]),
        poly(star_pts(300, 395, 118, 52, 5)),
        oval(300, 395, 48, 48),
    ]))
    items.append(("Farmer Sun Hat", "Community Helpers", [
        oval(300, 475, 235, 92),
        oval(300, 365, 135, 135),
        rrect(165, 415, 270, 48, 16),
        poly(star_pts(300, 325, 44, 18, 5)),
    ]))
    items.append(("Mail Letter", "Community Helpers", [
        rrect(95, 245, 410, 315, 24),
        poly([(95, 245), (300, 435), (505, 245)], fill="none"),
        line(95, 560, 235, 415), line(505, 560, 365, 415),
        poly(heart_pts(300, 425, 3.2)),
    ]))
    items.append(("Science Flask", "Community Helpers", [
        rrect(255, 145, 90, 185, 16),
        rrect(235, 135, 130, 38, 14),
        poly([(255, 325), (345, 325), (465, 645), (135, 645)]),
        line(175, 535, 425, 535),
        oval(265, 585, 22, 22), oval(335, 565, 26, 26), oval(300, 475, 20, 20),
    ]))

    # --- Houses Around the World (10) ---
    items.append(("Cozy Treehouse", "Houses Around the World", [
        rrect(245, 485, 110, 215, 14),
        oval(175, 325, 115, 105), oval(425, 325, 115, 105), oval(300, 235, 135, 115),
        rrect(195, 335, 210, 175, 16),
        poly([(165, 345), (300, 245), (435, 345)]),
        rrect(265, 415, 70, 95, 12),
    ]))
    items.append(("Country Cottage", "Houses Around the World", [
        rrect(145, 355, 310, 315, 18),
        poly([(105, 375), (300, 165), (495, 375)]),
        rrect(385, 195, 56, 115, 10),
        rrect(255, 505, 90, 165, 44),
        rrect(175, 415, 68, 68, 12), rrect(357, 415, 68, 68, 12),
    ]))
    items.append(("Camping Tent", "Houses Around the World", [
        poly([(95, 625), (300, 205), (505, 625)]),
        poly([(225, 625), (300, 415), (375, 625)]),
        line(300, 205, 300, 415),
        poly(star_pts(155, 215, 38, 16, 5)),
        oval(455, 215, 48, 48),
    ]))
    items.append(("Native Tipi", "Houses Around the World", [
        line(245, 125, 325, 245), line(355, 125, 275, 245),
        poly([(115, 655), (300, 195), (485, 655)]),
        poly([(235, 655), (300, 465), (365, 655)]),
        line(185, 455, 415, 455),
        poly(star_pts(300, 345, 42, 18, 5)),
    ]))
    items.append(("Log Cabin", "Houses Around the World", [
        rrect(135, 365, 330, 305, 16),
        poly([(95, 375), (300, 175), (505, 375)]),
        line(135, 435, 465, 435), line(135, 505, 465, 505), line(135, 575, 465, 575),
        rrect(255, 495, 90, 175, 12),
        rrect(165, 405, 68, 68, 10), rrect(367, 405, 68, 68, 10),
    ]))
    items.append(("City Skyscraper", "Houses Around the World", [
        rrect(175, 195, 250, 485, 16),
        rrect(225, 135, 150, 68, 12),
        line(300, 75, 300, 135),
    ] + [rrect(205 + c * 68, 235 + r * 78, 48, 52, 8) for r in range(4) for c in range(3)]
      + [rrect(260, 565, 80, 115, 12)]))
    items.append(("Houseboat", "Houses Around the World", [
        poly([(95, 515), (505, 515), (445, 625), (155, 625)]),
        rrect(155, 345, 290, 175, 18),
        poly([(135, 355), (300, 235), (465, 355)]),
        rrect(205, 395, 76, 76, 12), rrect(319, 395, 76, 76, 12),
    ]))
    items.append(("Beach Hut", "Houses Around the World", [
        rrect(165, 365, 270, 295, 16),
        poly([(105, 385), (300, 185), (495, 385)]),
        line(215, 275, 385, 275), line(165, 330, 435, 330),
        rrect(250, 485, 100, 175, 48),
    ]))
    items.append(("Windmill Home", "Houses Around the World", [
        rrect(185, 325, 230, 345, 20),
        oval(300, 325, 115, 85),
        line(125, 185, 475, 485), line(475, 185, 125, 485),
        oval(300, 335, 38, 38),
        rrect(255, 515, 90, 155, 44),
    ]))
    items.append(("Castle Keep", "Houses Around the World", [
        rrect(135, 275, 330, 395, 16),
        rrect(125, 215, 76, 72, 10), rrect(262, 215, 76, 72, 10), rrect(399, 215, 76, 72, 10),
        rrect(240, 485, 120, 185, 58),
        rrect(175, 345, 68, 86, 32), rrect(357, 345, 68, 86, 32),
    ]))
    return items


def to_mvg(shapes):
    cmds = []
    for s in shapes:
        t = s["t"]
        sw = s.get("sw", 9)
        stroke = "#111111" if sw > 0 else "none"
        fill = s.get("fill", "white")
        if t == "oval":
            cmds.append(
                f"fill {fill} stroke {stroke} stroke-width {sw} "
                f"ellipse {s['cx']},{s['cy']} {s['rx']},{s['ry']} 0,360"
            )
        elif t == "rrect":
            x1, y1 = s["x"], s["y"]
            x2, y2 = x1 + s["w"], y1 + s["h"]
            r = min(s["r"], s["w"] / 2.0, s["h"] / 2.0)
            cmds.append(
                f"fill {fill} stroke {stroke} stroke-width {sw} "
                f"roundrectangle {x1},{y1} {x2},{y2} {r},{r}"
            )
        elif t == "poly":
            pts_str = " ".join(f"{x},{y}" for x, y in s["pts"])
            cmds.append(
                f"fill {fill} stroke {stroke} stroke-width {sw} stroke-linejoin round "
                f"polygon {pts_str}"
            )
        elif t == "line":
            cmds.append(
                f"fill none stroke {stroke} stroke-width {sw} stroke-linecap round "
                f"line {s['x1']},{s['y1']} {s['x2']},{s['y2']}"
            )
        elif t == "arc":
            sa = s["sa"]
            ea = sa + s["swp"]
            cmds.append(
                f"fill none stroke {stroke} stroke-width {sw} stroke-linecap round "
                f"ellipse {s['cx']},{s['cy']} {s['rx']},{s['ry']} {sa},{ea}"
            )
    return "\n".join(cmds)


def render_png(args):
    out_png, shapes = args
    mvg = to_mvg(shapes)
    subprocess.run(
        [
            "convert",
            "-size", f"{W}x{H}",
            "xc:white",
            "-antialias",
            "-draw", mvg,
            "-depth", "8",
            f"png:{out_png}"
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True
    )
    return out_png


BUNDLES_SPEC = [
    {
        "num": 2,
        "id": "color-fill-bundle-2",
        "folder": "bundle-2",
        "prefix": "b2",
        "title": "Color Fill Bundle 2: Festivals & Holidays",
        "subtitle": "50 Festive Drawings • 5 Themes",
        "description": "Diwali & Lights, Christmas & Winter, Birthday & Party, Spring & Easter, and Halloween Costumes! Usable across Fill the Color, Color by Number, Speed Color & Trace.",
        "builder": build_bundle_2,
        "preview_indices": [1, 11, 21, 31],
    },
    {
        "num": 3,
        "id": "color-fill-bundle-3",
        "folder": "bundle-3",
        "prefix": "b3",
        "title": "Color Fill Bundle 3: ABC & 123 Learning",
        "subtitle": "50 Classroom Drawings • A–Z, 0–9, Shapes & School",
        "description": "Complete Alphabet A–Z, Numbers 0–9 with counting dots, Geometric Shape Buddies, and School Classroom objects for Classes 1–5!",
        "builder": build_bundle_3,
        "preview_indices": [1, 2, 28, 44],
    },
    {
        "num": 4,
        "id": "color-fill-bundle-4",
        "folder": "bundle-4",
        "prefix": "b4",
        "title": "Color Fill Bundle 4: Fairy Tales & Fantasy",
        "subtitle": "50 Magical Drawings • 5 Themes",
        "description": "Unicorns & Ponies, Dragons & Knights, Mermaids & Sea Magic, Fairies & Magic, and Royal Castles! Ready for all split-screen art games.",
        "builder": build_bundle_4,
        "preview_indices": [1, 11, 21, 32],
    },
    {
        "num": 5,
        "id": "color-fill-bundle-5",
        "folder": "bundle-5",
        "prefix": "b5",
        "title": "Color Fill Bundle 5: Animals & Farm Friends",
        "subtitle": "50 Cute Animal Drawings • 5 Themes",
        "description": "Farmyard Animals, Pets & Babies, Jungle & Safari, Arctic & Forest, and Garden Bugs! Bold outlines made for classroom smart-boards.",
        "builder": build_bundle_5,
        "preview_indices": [1, 11, 21, 41],
    },
    {
        "num": 6,
        "id": "color-fill-bundle-6",
        "folder": "bundle-6",
        "prefix": "b6",
        "title": "Color Fill Bundle 6: World, Vehicles & Jobs",
        "subtitle": "50 Explorer Drawings • 5 Themes",
        "description": "World Landmarks, Rescue & City Vehicles, Air & Sea Travel, Community Helpers, and Houses Around the World!",
        "builder": build_bundle_6,
        "preview_indices": [1, 11, 21, 31],
    },
]


def main():
    os.makedirs("app/src/main/assets", exist_ok=True)

    # Load existing catalog to keep Bundle 1 intact
    catalog_path = "bundles/catalog.json"
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    existing_by_id = {b["id"]: b for b in catalog.get("bundles", [])}

    for spec in BUNDLES_SPEC:
        drawings = spec["builder"]()
        assert len(drawings) == 50, f"Bundle {spec['num']} expected 50 drawings, got {len(drawings)}"

        folder = os.path.join("bundles", spec["folder"])
        img_dir = os.path.join(folder, "images")
        os.makedirs(img_dir, exist_ok=True)

        tasks = []
        manifest_items = []
        recipes = []

        for i, (title, category, shapes) in enumerate(drawings, start=1):
            item_id = f"{spec['prefix']}_{i:03d}"
            file_name = f"{item_id}.png"
            out_png = os.path.join(img_dir, file_name)
            tasks.append((out_png, shapes))
            manifest_items.append({
                "id": item_id,
                "title": title,
                "category": category,
                "imageUrl": f"{RAW_BASE}/{spec['folder']}/images/{file_name}"
            })
            recipes.append({
                "id": item_id,
                "title": title,
                "category": category,
                "shapes": shapes
            })

        print(f"Rendering Bundle {spec['num']} ({len(tasks)} PNGs)...", flush=True)
        with ThreadPoolExecutor(max_workers=8) as pool:
            list(pool.map(render_png, tasks))

        manifest = {
            "bundleId": spec["id"],
            "title": spec["title"],
            "version": 1,
            "itemCount": len(manifest_items),
            "description": spec["description"],
            "items": manifest_items
        }
        with open(os.path.join(folder, "manifest.json"), "w", encoding="utf-8") as f:
            json.dump(manifest, f, indent=2)

        recipe_asset = f"app/src/main/assets/bundle_{spec['num']}_recipes.json"
        with open(recipe_asset, "w", encoding="utf-8") as f:
            json.dump({"items": recipes}, f, separators=(",", ":"))

        preview_urls = [
            f"{RAW_BASE}/{spec['folder']}/images/{spec['prefix']}_{idx:03d}.png"
            for idx in spec["preview_indices"]
        ]
        existing_by_id[spec["id"]] = {
            "id": spec["id"],
            "title": spec["title"],
            "subtitle": spec["subtitle"],
            "description": spec["description"],
            "itemCount": len(manifest_items),
            "version": 1,
            "manifestUrl": f"{RAW_BASE}/{spec['folder']}/manifest.json",
            "previewUrls": preview_urls
        }

    # Sort bundles in order 1..6
    ordered_ids = [
        "color-fill-bundle-1",
        "color-fill-bundle-2",
        "color-fill-bundle-3",
        "color-fill-bundle-4",
        "color-fill-bundle-5",
        "color-fill-bundle-6",
    ]
    catalog["version"] = 2
    catalog["bundles"] = [existing_by_id[bid] for bid in ordered_ids if bid in existing_by_id]
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    print("Successfully generated Bundles 2–6 (250 new PNGs, updated catalog.json, and offline recipes)!")


if __name__ == "__main__":
    main()
