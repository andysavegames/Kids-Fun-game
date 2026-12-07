#!/usr/bin/env python3
"""
Generates metadata, contributor checklists, preview placeholder PNGs, and
offline color-fillable placeholder recipe structures for 5 new themed bundles
(Bundles 7 through 11, 100 images each = 500 structured entries), fully aligned
with Drawable's existing bundle architecture and color-fill mechanics:

  - Bundle 7  (bundle-7):  Underwater & Marine Adventures (100 items)
  - Bundle 8  (bundle-8):  Outer Space & Sci-Fi Explorers (100 items)
  - Bundle 9  (bundle-9):  Yummy Food, Baking & Kitchen (100 items)
  - Bundle 10 (bundle-10): Mandalas, Patterns & Nature Art (100 items)
  - Bundle 11 (bundle-11): Superheroes, Sports & Music Stars (100 items)

Preserves Bundles 1 through 6 untouched and appends Bundles 7 through 11 to
bundles/catalog.json (version 3).
"""

import json
import math
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor

W, H = 600, 800
RAW_BASE = "https://raw.githubusercontent.com/andysavegames/Kids-Fun-game/main/bundles"

CANVAS_SPEC = {
    "width": W,
    "height": H,
    "format": "png",
    "background": "#FFFFFF",
    "outlineColor": "#111111",
    "minStrokeWidthPx": 8,
    "style": "black_and_white_closed_line_art"
}

GAME_COMPATIBILITY = [
    "fill_color",
    "color_by_number",
    "speed_color",
    "trace_shapes"
]


# --- Geometry helpers matching BundleOneDrawingEngine.kt ---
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
    return [
        (cx + r * math.cos(math.radians(start_deg + i * 360.0 / n)),
         cy + r * math.sin(math.radians(start_deg + i * 360.0 / n)))
        for i in range(n)
    ]


def heart_pts(cx, cy, scale=1.0):
    pts = []
    for i in range(28):
        t = (i / 28.0) * 2.0 * math.pi
        x = 16.0 * (math.sin(t) ** 3)
        y = -(13.0 * math.cos(t) - 5.0 * math.cos(2 * t) - 2.0 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((cx + x * scale, cy + y * scale))
    return pts


def cute_eyes(cx, cy, spread=34, r=10):
    return [
        oval(cx - spread, cy, r, r, fill="#111111", sw=0),
        oval(cx + spread, cy, r, r, fill="#111111", sw=0),
        oval(cx - spread - r * 0.25, cy - r * 0.25, r * 0.3, r * 0.3, fill="white", sw=0),
        oval(cx + spread - r * 0.25, cy - r * 0.25, r * 0.3, r * 0.3, fill="white", sw=0),
    ]


# --- Decorative corner/frame accents for deterministic variety per item (0..9) ---
def corner_accents(variant, style="stars"):
    v = variant % 10
    shapes = []
    if style == "bubbles":
        positions = [(105, 130, 26), (495, 145, 22), (115, 675, 24), (485, 665, 28)]
        for idx, (bx, by, br) in enumerate(positions):
            shift = ((v + idx) % 3) * 8 - 8
            shapes.append(oval(bx + shift, by - shift, br + (v % 3) * 3, br + (v % 3) * 3))
        if v % 2 == 0:
            shapes.append(oval(155, 180, 14, 14))
            shapes.append(oval(445, 610, 15, 15))
    elif style == "space":
        for idx, (sx, sy) in enumerate([(105, 135), (495, 145), (105, 665), (495, 665)]):
            pts = 4 + ((v + idx) % 3)
            shapes.append(poly(star_pts(sx, sy, 26 + (v % 3) * 3, 11, pts)))
        if v % 2 == 1:
            shapes.append(oval(485, 230, 18, 18))
            shapes.append(oval(115, 580, 16, 16))
    elif style == "food":
        for idx, (fx, fy) in enumerate([(105, 135), (495, 135), (105, 665), (495, 665)]):
            if (v + idx) % 2 == 0:
                shapes.append(poly(heart_pts(fx, fy, 1.45)))
            else:
                shapes.append(poly(star_pts(fx, fy, 24, 11, 5)))
    elif style == "mandala":
        for sx, sy in [(105, 125), (495, 125), (105, 675), (495, 675)]:
            shapes.append(poly(reg_poly(sx, sy, 26 + (v % 3) * 3, 6 + (v % 3))))
    else:  # hero/sports/music
        for idx, (sx, sy) in enumerate([(108, 132), (492, 132), (108, 668), (492, 668)]):
            if (v + idx) % 2 == 0:
                shapes.append(poly(star_pts(sx, sy, 28, 12, 5)))
            else:
                shapes.append(poly(reg_poly(sx, sy, 24, 6)))
    return shapes


# --- Closed-outline themed placeholder generators (100% flood-fillable!) ---
def make_marine_shapes(cat_idx, item_idx):
    v = item_idx % 10
    s = [rrect(46, 56, 508, 688, 40)] + corner_accents(v, "bubbles")
    if cat_idx in (0, 1, 3):  # Fish / Whale / Shark silhouette with fins & stripes
        body_rx = 150 + (v % 3) * 14
        body_ry = 96 + (v % 4) * 10
        s += [
            poly([(420, 400), (520, 315 - (v % 3) * 12), (505, 400), (520, 485 + (v % 3) * 12)]),
            poly([(250, 310), (315, 225 - (v % 3) * 10), (365, 315)]),
            poly([(255, 488), (310, 565 + (v % 2) * 14), (355, 485)]),
            oval(270, 400, body_rx, body_ry),
            rrect(250, 318, 42, 164, 16),
            rrect(318, 326, 38, 148, 16),
            oval(188, 385, 22, 22),
            oval(184, 385, 10, 10, fill="#111111", sw=0),
            arc(178, 425, 36, 20, 15, 150, 8),
        ]
    elif cat_idx == 2:  # Sea Turtle / Ray
        s += [
            oval(300, 215, 58, 66),
            oval(148, 345, 72, 38),
            oval(452, 345, 72, 38),
            oval(172, 535, 58, 34),
            oval(428, 535, 58, 34),
            oval(300, 420, 138, 162),
            poly(reg_poly(300, 420, 68 + (v % 3) * 6, 6)),
            poly(reg_poly(300, 320, 34, 6)),
            poly(reg_poly(300, 520, 34, 6)),
            poly(reg_poly(220, 420, 32, 6)),
            poly(reg_poly(380, 420, 32, 6)),
        ] + cute_eyes(300, 204, spread=22, r=8)
    elif cat_idx == 4:  # Crab & Shellfish
        s += [
            oval(160, 270, 52, 46),
            oval(440, 270, 52, 46),
            rrect(155, 308, 34, 72, 12),
            rrect(411, 308, 34, 72, 12),
            oval(300, 440, 155, 112),
            oval(300, 455, 95, 62),
            rrect(128, 485, 62, 28, 12),
            rrect(410, 485, 62, 28, 12),
            rrect(142, 530, 62, 28, 12),
            rrect(396, 530, 62, 28, 12),
        ] + cute_eyes(300, 395, spread=42, r=10) + [arc(300, 435, 34, 18, 15, 150, 8)]
    elif cat_idx == 5:  # Jellyfish & Seahorses
        s += [
            oval(300, 315, 148, 118),
            rrect(152, 315, 296, 62, 20),
            oval(220, 290, 28, 28),
            oval(300, 268, 34, 34),
            oval(380, 290, 28, 28),
            rrect(180, 372, 34, 210 + (v % 3) * 18, 16),
            rrect(246, 372, 34, 238 - (v % 3) * 12, 16),
            rrect(318, 372, 34, 232 + (v % 2) * 20, 16),
            rrect(386, 372, 34, 198 + (v % 3) * 14, 16),
        ] + cute_eyes(300, 338, spread=36, r=9)
    elif cat_idx in (6, 7):  # Submarines, Divers, Ships & Treasure
        s += [
            rrect(274, 185, 52, 92, 14),
            rrect(274, 185, 96, 36, 14),
            rrect(225, 255, 150, 74, 26),
            oval(300, 430, 190, 118),
            oval(210, 430, 40, 40),
            oval(300, 430, 44, 44),
            oval(390, 430, 40, 40),
            poly([(480, 430), (532, 372), (532, 488)]),
            rrect(170, 565, 260, 44, 18),
        ]
    else:  # Beach, Tide Pools & Polar Sea Life
        s += [
            poly([(300, 185), (145, 515), (455, 515)]),
            oval(300, 395, 145, 125),
            oval(300, 395, 92, 78),
            oval(300, 395, 44, 38),
            rrect(118, 540, 364, 56, 24),
            oval(195, 622, 56, 26),
            oval(300, 622, 62, 28),
            oval(405, 622, 56, 26),
        ]
    return s


def make_space_shapes(cat_idx, item_idx):
    v = item_idx % 10
    s = [rrect(46, 56, 508, 688, 40)] + corner_accents(v, "space")
    if cat_idx == 0:  # Rockets & Shuttles
        s += [
            poly([(195, 470), (122, 595), (218, 558)]),
            poly([(405, 470), (478, 595), (382, 558)]),
            poly([(255, 565), (300, 668 + (v % 3) * 12), (345, 565)]),
            poly([(272, 565), (300, 632), (328, 565)]),
            poly([(300, 140), (210, 275), (390, 275)]),
            rrect(210, 270, 180, 298, 22),
            oval(300, 365, 52, 52),
            oval(300, 365, 30, 30),
            rrect(214, 458, 172, 46, 10),
        ]
    elif cat_idx in (1, 7):  # Planets, Moons & Constellations
        s += [
            oval(300, 410, 215, 62),
            oval(300, 410, 138 + (v % 3) * 8, 138 + (v % 3) * 8),
            oval(252, 362, 32, 26),
            oval(346, 438, 38, 30),
            oval(276, 468, 22, 20),
            poly(star_pts(165, 235, 34, 14, 5)),
            poly(star_pts(445, 585, 36, 15, 5)),
        ]
    elif cat_idx in (2, 3):  # Astronauts & Friendly Aliens
        s += [
            rrect(200, 420, 200, 195, 38),
            rrect(128, 435, 72, 44, 18),
            rrect(400, 435, 72, 44, 18),
            rrect(215, 608, 66, 76, 20),
            rrect(319, 608, 66, 76, 20),
            oval(300, 295, 118, 112),
            rrect(218, 240, 164, 108, 44),
            rrect(246, 462, 108, 86, 18),
            oval(278, 504, 16, 16),
            oval(322, 504, 16, 16),
        ] + cute_eyes(300, 286, spread=32, r=9) + [arc(300, 318, 26, 14, 15, 150, 7)]
    elif cat_idx == 4:  # UFOs & Starships
        s += [
            poly([(225, 455), (165, 655), (435, 655), (375, 455)]),
            oval(300, 325, 112, 92),
            oval(300, 395, 205, 68),
            oval(185, 395, 24, 24),
            oval(260, 405, 24, 24),
            oval(340, 405, 24, 24),
            oval(415, 395, 24, 24),
            oval(300, 315, 56, 48),
        ] + cute_eyes(300, 310, spread=20, r=7)
    elif cat_idx in (5, 8):  # Space Stations, Rovers & Bases
        s += [
            rrect(92, 320, 116, 140, 14),
            rrect(392, 320, 116, 140, 14),
            line(150, 320, 150, 460),
            line(450, 320, 450, 460),
            line(92, 390, 208, 390),
            line(392, 390, 508, 390),
            rrect(208, 275, 184, 230, 30),
            oval(300, 365, 54, 54),
            oval(222, 555, 44, 44),
            oval(378, 555, 44, 44),
            rrect(222, 505, 156, 42, 14),
        ]
    else:  # Robots, Mech Buddies & Futuristic Gadgets
        s += [
            line(300, 148, 300, 202),
            oval(300, 134, 22, 22),
            rrect(195, 202, 210, 150, 32),
            rrect(225, 240, 150, 62, 16),
            rrect(175, 368, 250, 210, 30),
            rrect(112, 392, 64, 130, 22),
            rrect(424, 392, 64, 130, 22),
            rrect(210, 412, 180, 115, 18),
            rrect(206, 576, 68, 88, 20),
            rrect(326, 576, 68, 88, 20),
        ] + cute_eyes(300, 270, spread=36, r=10)
    return s


def make_food_shapes(cat_idx, item_idx):
    v = item_idx % 10
    s = [rrect(46, 56, 508, 688, 40)] + corner_accents(v, "food")
    if cat_idx in (0, 1):  # Fresh Fruits & Garden Vegetables
        s += [
            rrect(284, 155, 32, 92, 12),
            oval(356, 205, 58, 28),
            oval(300, 435, 166 + (v % 3) * 8, 178 - (v % 2) * 14),
            oval(245, 390, 48, 72),
            oval(355, 390, 48, 72),
            oval(300, 515, 92, 52),
        ] + cute_eyes(300, 405, spread=42, r=10) + [arc(300, 448, 36, 20, 15, 150, 8)]
    elif cat_idx == 2:  # Cupcakes & Cakes
        s += [
            poly([(178, 420), (218, 622), (382, 622), (422, 420)]),
            line(252, 422, 266, 620),
            line(300, 422, 300, 620),
            line(348, 422, 334, 620),
            oval(215, 378, 76, 64),
            oval(385, 378, 76, 64),
            oval(300, 325, 126, 86),
            oval(300, 232, 44, 44),
            line(300, 188, 325, 148),
            rrect(168, 405, 264, 42, 18),
        ]
    elif cat_idx == 3:  # Ice Cream & Sweets
        s += [
            poly([(205, 425), (300, 668), (395, 425)]),
            line(232, 485, 368, 485),
            line(255, 545, 345, 545),
            line(276, 602, 324, 602),
            oval(232, 382, 74, 72),
            oval(368, 382, 74, 72),
            oval(300, 295, 96, 92),
            oval(300, 195, 34, 34),
        ]
    elif cat_idx in (4, 5, 6):  # Breakfast, Pizza, Lunchbox & World Meals
        s += [
            oval(300, 415, 195, 195),
            oval(300, 415, 156, 156),
            line(300, 259, 300, 571),
            line(144, 415, 456, 415),
            line(190, 305, 410, 525),
            line(410, 305, 190, 525),
            oval(252, 358, 24, 24),
            oval(348, 358, 24, 24),
            oval(252, 472, 24, 24),
            oval(348, 472, 24, 24),
        ]
    elif cat_idx == 7:  # Drinks & Smoothies
        s += [
            rrect(325, 145, 30, 140, 10),
            oval(300, 285, 128, 52),
            poly([(180, 292), (218, 635), (382, 635), (420, 292)]),
            rrect(198, 405, 204, 110, 18),
            oval(300, 460, 46, 40),
        ] + cute_eyes(300, 452, spread=26, r=8)
    else:  # Baking, Kitchen Tools & Picnic
        s += [
            rrect(162, 335, 276, 260, 26),
            rrect(142, 305, 316, 48, 18),
            oval(300, 272, 78, 36),
            rrect(112, 395, 52, 95, 20),
            rrect(436, 395, 52, 95, 20),
            rrect(206, 410, 188, 130, 22),
            poly(heart_pts(300, 475, 2.2)),
        ]
    return s


def make_mandala_shapes(cat_idx, item_idx):
    v = item_idx % 10
    s = [rrect(46, 56, 508, 688, 40)] + corner_accents(v, "mandala")
    cx, cy = 300, 400
    n_petals = 6 + (cat_idx % 4) * 2
    rot = (v * 15) % 45

    if cat_idx in (0, 1, 6):  # Flower, Star & Rangoli Mandalas
        s.append(oval(cx, cy, 210, 210))
        for i in range(n_petals):
            ang = math.radians(rot + i * (360.0 / n_petals))
            px = cx + 132 * math.cos(ang)
            py = cy + 132 * math.sin(ang)
            s.append(oval(px, py, 56, 56))
        s.append(poly(star_pts(cx, cy, 138, 68, n_petals, start_deg=-90 + rot)))
        s.append(oval(cx, cy, 62, 62))
        s.append(poly(reg_poly(cx, cy, 34, n_petals)))
    elif cat_idx in (2, 7):  # Geometric Tiles & Stained Glass
        s += [
            rrect(110, 165, 380, 470, 24),
            poly([(300, 165), (490, 400), (300, 635), (110, 400)]),
            rrect(185, 260, 230, 280, 18),
            oval(300, 400, 108, 108),
            poly(star_pts(300, 400, 96, 44, 6 + (v % 3))),
            oval(300, 400, 38, 38),
        ]
    elif cat_idx in (3, 8):  # Butterfly & Animal Symmetry
        s += [
            oval(195, 315, 108, 92),
            oval(405, 315, 108, 92),
            oval(205, 495, 92, 82),
            oval(395, 495, 92, 82),
            oval(195, 315, 52, 44),
            oval(405, 315, 52, 44),
            oval(205, 495, 42, 38),
            oval(395, 495, 42, 38),
            rrect(274, 240, 52, 330, 26),
            oval(300, 220, 40, 38),
            line(284, 186, 245, 132),
            line(316, 186, 355, 132),
            oval(240, 128, 14, 14),
            oval(360, 128, 14, 14),
        ]
    else:  # Leaf, Ocean Wave & Zen Doodle Art
        s += [
            oval(300, 400, 205, 245),
            oval(300, 400, 152, 186),
            oval(300, 400, 98, 122),
            poly(star_pts(300, 400, 178, 86, 8, start_deg=rot)),
            oval(300, 400, 54, 54),
            oval(300, 225, 42, 42),
            oval(300, 575, 42, 42),
            oval(155, 400, 42, 42),
            oval(445, 400, 42, 42),
        ]
    return s


def make_hero_sports_music_shapes(cat_idx, item_idx):
    v = item_idx % 10
    s = [rrect(46, 56, 508, 688, 40)] + corner_accents(v, "hero")
    if cat_idx in (0, 1):  # Kid Superheroes & Hero Badges/Shields
        s += [
            poly([(135, 195), (465, 195), (445, 455), (300, 640), (155, 455)]),
            poly([(175, 232), (425, 232), (408, 438), (300, 592), (192, 438)]),
            oval(300, 385, 108, 108),
            poly(star_pts(300, 385, 92, 40, 5 + (v % 2))),
            rrect(210, 246, 180, 36, 12),
        ]
    elif cat_idx in (2, 3, 4, 5):  # Sports Balls, Cycling, Skating & Gymnastics
        s += [
            oval(300, 385, 178, 178),
            poly(reg_poly(300, 385, 64, 5 + (v % 2))),
            poly(reg_poly(300, 250, 40, 5)),
            poly(reg_poly(428, 342, 40, 5)),
            poly(reg_poly(378, 492, 40, 5)),
            poly(reg_poly(222, 492, 40, 5)),
            poly(reg_poly(172, 342, 40, 5)),
            rrect(168, 595, 264, 54, 22),
        ]
    elif cat_idx in (6, 7, 8):  # Guitars, Keyboards, Drums & Singing Stage
        s += [
            rrect(272, 148, 56, 225, 16),
            rrect(254, 132, 92, 54, 14),
            oval(300, 425, 125, 102),
            oval(300, 535, 164, 128),
            oval(300, 468, 54, 54),
            rrect(236, 562, 128, 36, 12),
            line(286, 186, 286, 562, 6),
            line(314, 186, 314, 562, 6),
        ]
    else:  # Trophies & Medals
        s += [
            oval(162, 315, 58, 72),
            oval(438, 315, 58, 72),
            poly([(175, 210), (425, 210), (388, 442), (212, 442)]),
            rrect(266, 442, 68, 92, 14),
            rrect(190, 534, 220, 48, 16),
            rrect(155, 582, 290, 62, 18),
            poly(star_pts(300, 322, 66, 28, 5)),
        ]
    return s


# --- 500 Unique Kid-Friendly Titles (5 Bundles x 10 Categories x 10 Items) ---
BUNDLES_7_TO_11 = [
    {
        "num": 7,
        "id": "color-fill-bundle-7",
        "folder": "bundle-7",
        "prefix": "b7",
        "title": "Color Fill Bundle 7: Underwater & Marine Adventures",
        "subtitle": "100 Ocean Drawings • 10 Marine Themes",
        "description": "Coral Reef Fish, Whales & Dolphins, Sea Turtles, Sharks & Octopuses, Crabs, Jellyfish, Submarines, Sunken Ships, Tide Pools, and Polar Sea Life! Ready for all 4 color-fill games.",
        "shape_fn": make_marine_shapes,
        "preview_indices": [1, 26, 51, 76],
        "categories": [
            ("Coral Reef Fish", [
                "Happy Clownfish", "Blue Tang Swimmer", "Striped Angelfish", "Puffy Pufferfish",
                "Butterfly Fish Pair", "Golden Lionfish", "Rainbow Parrotfish", "Tiny Seahorse Reef",
                "Coral Garden Fish", "Smiling Goldfish"
            ]),
            ("Whales & Dolphins", [
                "Jumping Bottlenose Dolphin", "Gentle Blue Whale", "Spouting Humpback Whale", "Baby Beluga Whale",
                "Playful Orca Whale", "Narwhal with Horn", "Twin Dancing Dolphins", "Singing Whale Family",
                "Dolphin Through Hoop", "Sleepy Baby Whale"
            ]),
            ("Sea Turtles & Rays", [
                "Smiling Sea Turtle", "Baby Hatchling Turtle", "Gliding Manta Ray", "Spotted Stingray",
                "Coral Shell Turtle", "Swimming Eagle Ray", "Turtle & Starfish", "Happy Loggerhead",
                "Giant Ocean Tortoise", "Ocean Glider Duo"
            ]),
            ("Sharks & Octopuses", [
                "Friendly Baby Shark", "Hammerhead Swimmer", "Gentle Whale Shark", "Eight-Arm Octopus",
                "Waving Giant Squid", "Silly Cuttlefish", "Surfing Shark Pal", "Octopus Playing Drums",
                "Curious Reef Shark", "Bubble-Blowing Octopus"
            ]),
            ("Crabs & Shellfish", [
                "Pinchy Beach Crab", "Hermit Crab Shell", "Happy Red Lobster", "Pearl Oyster Shell",
                "Spiral Conch Shell", "Scallop Fan Shell", "Dancing Sand Crab", "Smiling Shrimp Buddy",
                "Clam with Shiny Pearl", "Starfish & Shells"
            ]),
            ("Jellyfish & Seahorses", [
                "Floating Bell Jellyfish", "Glowing Moon Jelly", "Curly Tail Seahorse", "Seahorse Crown",
                "Twirling Jellyfish Trio", "Sea Anemone Home", "Ribbon Sea Dragon", "Starry Jellyfish",
                "Bubble Seahorse", "Coral Kelp Forest"
            ]),
            ("Submarines & Divers", [
                "Yellow Explorer Submarine", "Mini Bubble Sub", "Scuba Diver Wave", "Deep-Sea Helmet Diver",
                "Underwater Camera Sub", "Ocean Research Boat", "Snorkel Kid Swimmer", "Submarine Periscope",
                "Diving Bell Explorer", "Robot Ocean Rover"
            ]),
            ("Sunken Ships & Treasure", [
                "Pirate Treasure Chest", "Sunken Galleon Ship", "Golden Anchor & Rope", "Message in a Bottle",
                "Ship Steering Wheel", "Lost Royal Crown", "Spyglass & Compass", "Coral Covered Cannon",
                "Sunken Lighthouse Bell", "Hidden Cave Gems"
            ]),
            ("Beach & Tide Pools", [
                "Sandy Beach Castle", "Beach Umbrella & Ball", "Tide Pool Starfish", "Lighthouse on Cliff",
                "Sailboat on Waves", "Pelican on Pier", "Seagull Over Waves", "Bucket & Spade Set",
                "Flip-Flops & Sunglasses", "Palm Island Cove"
            ]),
            ("Polar Sea Life", [
                "Waddling Emperor Penguin", "Happy Baby Seal", "Whiskered Walrus", "Swimming Polar Bear",
                "Iceberg & Penguin Trio", "Arctic Puffin Bird", "Sea Otter Holding Shell", "Playful Sea Lion",
                "Snowy Whale Tail", "Polar Explorer Ship"
            ]),
        ]
    },
    {
        "num": 8,
        "id": "color-fill-bundle-8",
        "folder": "bundle-8",
        "prefix": "b8",
        "title": "Color Fill Bundle 8: Outer Space & Sci-Fi Explorers",
        "subtitle": "100 Cosmic Drawings • 10 Space Themes",
        "description": "Rockets & Shuttles, Planets & Moons, Astronauts, Friendly Aliens, UFOs, Space Stations, Robots, Constellations, Moon Bases, and Futuristic Gadgets! Compatible with all color-fill modes.",
        "shape_fn": make_space_shapes,
        "preview_indices": [1, 26, 51, 76],
        "categories": [
            ("Rockets & Shuttles", [
                "Blast-Off Space Rocket", "Twin Booster Shuttle", "Retro Moon Rocket", "Star Cruiser Ship",
                "Launchpad Countdown", "Mini Pocket Rocket", "Orbital Cargo Shuttle", "Comet Chaser Jet",
                "Supersonic Space Plane", "Double-Fin Explorer"
            ]),
            ("Planets & Moons", [
                "Ringed Planet Saturn", "Smiling Planet Earth", "Cratered Full Moon", "Red Planet Mars",
                "Swirling Gas Jupiter", "Ice Giant Neptune", "Crescent Sleepy Moon", "Solar System Parade",
                "Twin Moons Orbit", "Bright Blazing Sun"
            ]),
            ("Astronauts & Spacewalks", [
                "Waving Kid Astronaut", "Moon Flag Explorer", "Floating Spacewalker", "Jetpack Astronaut",
                "Space Dog in Helmet", "Space Cat Explorer", "Astronaut Taking Photo", "Zero-Gravity Jump",
                "Moon Rock Collector", "Space Helmet Portrait"
            ]),
            ("Friendly Aliens", [
                "Three-Eyed Happy Alien", "Antenna Mars Buddy", "Dancing Green Martian", "Tentacle Space Friend",
                "Alien Holding Star", "Baby Alien in Pod", "Smiling Moon Monster", "Music-Loving Alien",
                "Alien Picnic Family", "Waving Galaxy Pal"
            ]),
            ("UFOs & Starships", [
                "Classic Flying Saucer", "Beam-Up UFO Ship", "Starlight Cruiser", "Galaxy Explorer Saucer",
                "Twin-Dome Spaceship", "Rainbow Trail UFO", "Interstellar Voyager", "Mini Scout Saucer",
                "Crystal Star Fighter", "Orbital Ring Ship"
            ]),
            ("Space Stations & Rovers", [
                "Solar Panel Space Station", "Six-Wheel Mars Rover", "Orbiting Satellite Dish", "Space Telescope Lens",
                "Moon Buggy Explorer", "Docking Space Module", "Antenna Relay Tower", "Cargo Drone Pod",
                "Gravity Wheel Station", "Solar Sail Craft"
            ]),
            ("Robots & Mech Buddies", [
                "Smiling Helper Robot", "Hovering Drone Bot", "Repair Wrench Robot", "Square Retro Bot",
                "Roller-Skate Robot", "Mega Friendly Mech", "Mini Cube Companion", "Music Speaker Bot",
                "Astro-Pet Robo Pup", "Jet-Boost Robot"
            ]),
            ("Stars & Constellations", [
                "Shooting Star Trail", "Smiling Five-Point Star", "Big Dipper Sky Map", "Glowing Comet Tail",
                "Spiral Galaxy Swirl", "Meteor Shower Night", "Crescent & Stars Mobile", "Orion Star Pattern",
                "Nebula Cloud Burst", "Wishing Star Lantern"
            ]),
            ("Space Bases & Domes", [
                "Glass Moon Greenhouse", "Mars Habitat Dome", "Crater Radar Base", "Spaceport Control Tower",
                "Lunar Fuel Depot", "Floating Sky Colony", "Asteroid Mining Camp", "Stargazer Observatory",
                "Solar Farm Array", "Welcome to Mars Sign"
            ]),
            ("Futuristic Gadgets", [
                "Space Laser Compass", "Holo-Map Wristwatch", "Anti-Gravity Boots", "Starlight Jetpack",
                "Cosmic Ray Scanner", "Energy Crystal Cell", "Teleport Pad Portal", "Hover Skateboard",
                "Translator Earbuds", "Galaxy Badge Emblem"
            ]),
        ]
    },
    {
        "num": 9,
        "id": "color-fill-bundle-9",
        "folder": "bundle-9",
        "prefix": "b9",
        "title": "Color Fill Bundle 9: Yummy Food, Baking & Kitchen",
        "subtitle": "100 Tasty Drawings • 10 Food Themes",
        "description": "Fresh Fruits, Garden Vegetables, Cupcakes & Cakes, Ice Cream & Sweets, Breakfast, Pizza, World Snacks, Smoothies, Baking Tools, and Picnic Cafes! Built for classroom art games.",
        "shape_fn": make_food_shapes,
        "preview_indices": [1, 26, 51, 76],
        "categories": [
            ("Fresh Fruits", [
                "Crunchy Red Apple", "Bunch of Sweet Grapes", "Smiling Yellow Banana", "Juicy Watermelon Slice",
                "Tropical Crown Pineapple", "Berry Sweet Strawberry", "Sunny Orange Slice", "Twin Cherries Stem",
                "Golden Mango Fruit", "Fuzzy Kiwi Half"
            ]),
            ("Garden Vegetables", [
                "Crunchy Orange Carrot", "Fluffy Broccoli Tree", "Plump Garden Tomato", "Sweet Corn on Cob",
                "Smiling Bell Pepper", "Purple Eggplant", "Crisp Pea Pod Trio", "Round Pumpkin Harvest",
                "Leafy Lettuce Head", "Cute Button Mushroom"
            ]),
            ("Cupcakes & Cakes", [
                "Sprinkle Swirl Cupcake", "Three-Tier Birthday Cake", "Cherry-Topped Muffin", "Strawberry Shortcake",
                "Chocolate Layer Slice", "Star Cookie Cake", "Rainbow Frosting Cupcake", "Heart Bakery Cake",
                "Mini Donut Tower", "Candles Celebration Cake"
            ]),
            ("Ice Cream & Sweets", [
                "Triple Scoop Waffle Cone", "Swirly Soft-Serve Cone", "Fruity Striped Popsicle", "Big Swirl Lollipop",
                "Ice Cream Sundae Bowl", "Glazed Sprinkle Donut", "Wrapped Candy Piece", "Chocolate Bar Squares",
                "Cotton Candy Cloud", "Gingerbread Cookie Pal"
            ]),
            ("Breakfast Favorites", [
                "Stack of Fluffy Pancakes", "Golden Crispy Waffle", "Sunny-Side Egg & Toast", "Bowl of Cereal & Spoon",
                "Warm Buttered Croissant", "Blueberry Bagel Half", "Fruit Yogurt Parfait", "Oatmeal Bowl & Berries",
                "French Toast Squares", "Breakfast Tray Set"
            ]),
            ("Pizza & Lunchbox", [
                "Cheesy Pepperoni Pizza", "Triangular Pizza Slice", "Stacked Veggie Burger", "Club Sandwich Layers",
                "Crunchy French Fries", "Happy Bento Lunchbox", "Grilled Cheese Toast", "Hot Dog with Mustard",
                "Crispy Chicken Nuggets", "Pasta Bowl & Fork"
            ]),
            ("World Snacks & Meals", [
                "Steaming Noodle Bowl", "Crunchy Folded Taco", "Cute Sushi Roll Trio", "Crispy Samosa Plate",
                "Warm Soft Pretzel", "Steamed Dumpling Basket", "Fluffy Idli & Bowl", "Veggie Wrap Roll",
                "Popcorn Movie Bucket", "Cheese Nachos Dip"
            ]),
            ("Drinks & Smoothies", [
                "Berry Smoothie & Straw", "Milkshake with Cherry", "Warm Cocoa Mug", "Fresh Lemonade Pitcher",
                "Coconut Beach Drink", "Juice Box with Straw", "Bubble Boba Tea Cup", "Teapot & Teacup Pair",
                "Watermelon Cooler Glass", "Milk Bottle & Cookie"
            ]),
            ("Baking & Kitchen Tools", [
                "Wooden Rolling Pin", "Chef Hat & Whisk", "Mixing Bowl & Spoon", "Cookie Cutter Stars",
                "Classic Kitchen Toaster", "Whistling Tea Kettle", "Baking Oven Mitt", "Measuring Cup Set",
                "Frying Pan & Spatula", "Birthday Cake Stand"
            ]),
            ("Picnic & Cafes", [
                "Woven Picnic Basket", "Ice Cream Cart Stand", "Bakery Shop Awning", "Lemonade Stand Sign",
                "Food Truck Window", "Cafe Table & Umbrellas", "Picnic Blanket Feast", "Fruit Market Stall",
                "Chef Serving Platter", "Farmers Market Crate"
            ]),
        ]
    },
    {
        "num": 10,
        "id": "color-fill-bundle-10",
        "folder": "bundle-10",
        "prefix": "b10",
        "title": "Color Fill Bundle 10: Mandalas, Patterns & Nature Art",
        "subtitle": "100 Pattern Drawings • 10 Art Themes",
        "description": "Flower Mandalas, Star & Sun Mandalas, Geometric Tiles, Butterfly Symmetry, Leaf Patterns, Ocean Waves, Rangoli, Stained Glass, Animal Silhouettes, and Zen Doodles!",
        "shape_fn": make_mandala_shapes,
        "preview_indices": [1, 26, 51, 76],
        "categories": [
            ("Flower Mandalas", [
                "Lotus Blossom Mandala", "Daisy Ring Mandala", "Sunflower Burst Art", "Rose Petal Medallion",
                "Tulip Circle Pattern", "Garden Bloom Wheel", "Hibiscus Radial Art", "Marigold Garland Ring",
                "Spring Blossom Crest", "Eight-Petal Floral Star"
            ]),
            ("Star & Sun Mandalas", [
                "Radiant Sunburst Wheel", "North Star Compass Art", "Moon & Stars Mandala", "Twelve-Ray Golden Sun",
                "Twinkling Galaxy Wheel", "Diamond Star Medallion", "Eclipse Circle Pattern", "Shooting Star Ring",
                "Celestial Halo Design", "Sparkle Burst Mandala"
            ]),
            ("Geometric Tiles", [
                "Hexagon Honeycomb Tile", "Checkerboard Diamond Grid", "Pinwheel Triangle Mosaic", "Nested Square Frame",
                "Octagon Star Quilt", "Chevron Zigzag Tile", "Kite & Rhombus Mosaic", "Concentric Circle Grid",
                "Kaleidoscope Window", "Tessellated Arrow Tile"
            ]),
            ("Butterfly Symmetry", [
                "Monarch Wing Symmetry", "Swallowtail Pattern Wings", "Floral Heart Butterfly", "Starry Moth Mandala",
                "Twin Dragonfly Symmetry", "Stained Glass Butterfly", "Geometric Wing Mosaic", "Garden Pollinator Pair",
                "Crown Butterfly Crest", "Sunbeam Wing Design"
            ]),
            ("Leaf & Tree Patterns", [
                "Tree of Life Circle", "Autumn Maple Leaf Art", "Fern Frond Symmetry", "Oak Leaf & Acorn Ring",
                "Bamboo Grove Frame", "Tropical Palm Mandala", "Clover Four-Leaf Crest", "Pinecone Radial Pattern",
                "Vine & Berry Wreath", "Forest Canopy Circle"
            ]),
            ("Ocean Wave Art", [
                "Swirling Sea Wave Circle", "Seashell Spiral Pattern", "Starfish Radial Mosaic", "Coral Reef Medallion",
                "Whale Tail Wave Frame", "Fish Scale Pattern Tile", "Lighthouse Sunbeam Ring", "Anchor & Rope Crest",
                "Bubble Cascade Mandala", "Surfing Wave Medallion"
            ]),
            ("Paisley & Rangoli", [
                "Festive Peacock Rangoli", "Classic Diya Ring Art", "Teardrop Paisley Wheel", "Welcome Doorstep Rangoli",
                "Lotus Kolam Symmetry", "Festival Lantern Mandala", "Swirl Paisley Medallion", "Eight-Point Rangoli Star",
                "Temple Arch Pattern", "Celebration Floral Kolam"
            ]),
            ("Stained Glass Frames", [
                "Cathedral Rose Window", "Rainbow Arch Glass", "Sunlit Meadow Window", "Castle Crest Glass",
                "Heart Medallion Glass", "Lighthouse Glass Panel", "Garden Gate Stained Art", "Snowflake Window Pane",
                "Music Note Glass Frame", "Birdhouse Glass Window"
            ]),
            ("Animal Silhouettes", [
                "Patterned Wise Owl", "Mosaic Sea Turtle", "Mandala Elephant Crest", "Geometric Friendly Fox",
                "Starry Sitting Cat", "Floral Roaring Lion", "Zentangle Happy Whale", "Patterned Peacock Tail",
                "Symmetry Panda Badge", "Mosaic Jumping Dolphin"
            ]),
            ("Zen Doodle Shapes", [
                "Spiral Ribbon Heart", "Layered Rainbow Arch", "Calm Mountain Peaks", "Hot Air Balloon Mosaic",
                "Feather Plume Pattern", "Dreamcatcher Web Ring", "Hourglass Sand Pattern", "Crown Jewel Medallion",
                "Compass Rose Emblem", "Peace Dove Mosaic"
            ]),
        ]
    },
    {
        "num": 11,
        "id": "color-fill-bundle-11",
        "folder": "bundle-11",
        "prefix": "b11",
        "title": "Color Fill Bundle 11: Superheroes, Sports & Music Stars",
        "subtitle": "100 Action Drawings • 10 Active Themes",
        "description": "Kid Superheroes, Hero Shields, Cricket & Football, Basketball & Tennis, Cycling & Skating, Swimming & Gymnastics, Guitars, Drums, Dance Stage, and Trophies & Medals!",
        "shape_fn": make_hero_sports_music_shapes,
        "preview_indices": [1, 26, 51, 76],
        "categories": [
            ("Kid Superheroes", [
                "Flying Cape Kid Hero", "Lightning Bolt Hero", "Star Shield Defender", "Super Reader Hero",
                "Eco Planet Protector", "Rocket Boots Kid", "Rainbow Power Hero", "Super Science Kid",
                "Masked Ninja Hero", "Super Pet Sidekick"
            ]),
            ("Hero Badges & Shields", [
                "Star Power Emblem", "Lightning Crest Shield", "Winged Victory Badge", "Diamond Hero Shield",
                "Flame Burst Emblem", "Heart Courage Crest", "Super Mask & Cape", "Justice Star Medallion",
                "Cosmic Hero Ring", "Team Captain Patch"
            ]),
            ("Cricket & Football", [
                "Cricket Bat & Ball", "Cricket Wickets & Bails", "Classic Soccer Ball", "Soccer Goal Net",
                "Championship Cleats", "Goalkeeper Gloves", "Cricket Helmet & Pad", "Stadium Corner Flag",
                "Whistle & Scoreboard", "Soccer Jersey Number"
            ]),
            ("Basketball & Tennis", [
                "Bouncing Basketball", "Basketball Hoop & Net", "Tennis Racket & Ball", "Badminton Shuttlecock",
                "Table Tennis Paddle", "Volleyball Over Net", "Baseball Bat & Glove", "Hockey Stick & Puck",
                "Bowling Pins & Ball", "Sports Water Bottle"
            ]),
            ("Cycling & Skating", [
                "Speedy Kids Bicycle", "Kick Scooter Ride", "Trick Skateboard Deck", "Quad Roller Skates",
                "Inline Racing Skates", "Safety Bike Helmet", "BMX Ramp Jump", "Ice Skating Boots",
                "Unicycle Circus Bike", "Finish Line Checkered Flag"
            ]),
            ("Swimming & Gymnastics", [
                "Swimming Goggles & Cap", "Kickboard & Pool Lanes", "Ribbon Dance Gymnast", "Balance Beam Star",
                "Jump Rope Workout", "Karate Belt & Uniform", "Archery Target & Bow", "Yoga Lotus Pose",
                "Track Hurdle Runner", "Diving Board Splash"
            ]),
            ("Guitars & Keyboards", [
                "Acoustic Six-String Guitar", "Rock Electric Guitar", "Mini Island Ukulele", "Grand Concert Piano",
                "Electronic Synth Keyboard", "Classical Violin & Bow", "Golden Jazz Saxophone", "Shiny Brass Trumpet",
                "Orchestra Harp Strings", "Wooden Recorder Flute"
            ]),
            ("Drums & Percussion", [
                "Marching Snare Drum", "Full Rock Drum Kit", "Jingle Tambourine Ring", "Pair of Party Maracas",
                "Colorful Xylophone Bars", "Bongo Drum Duo", "Crash Cymbals Pair", "Orchestra Triangle",
                "Traditional Tabla Pair", "Wooden Castanets"
            ]),
            ("Singing & Dance Stage", [
                "Retro Stage Microphone", "Studio Headphones", "Music Notes Ribbon", "Boombox Stereo Player",
                "Spotlight Dance Stage", "Ballet Slippers Pair", "Hip-Hop Cap & Mic", "Vinyl Record Disc",
                "Speaker & Sound Waves", "Rockstar Sunglasses"
            ]),
            ("Trophies & Medals", [
                "First-Place Gold Cup", "Ribbon Star Medal", "Winner Podium Steps", "Champion Laurel Wreath",
                "Blue Ribbon Rosette", "Star Performer Award", "Team Spirit Banner", "Golden Crown Trophy",
                "Stopwatch Best Time", "Celebration Confetti Cup"
            ]),
        ]
    },
]


def to_mvg(shapes):
    cmds = []
    for s in shapes:
        t = s["t"]
        sw = s.get("sw", 9)
        fill = s.get("fill", "white")
        stroke = "#111111" if sw > 0 else "none"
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


def write_bundle_readme(folder, spec, manifest_items):
    preview_files = ", ".join(f"{spec['prefix']}_{idx:03d}.png" for idx in spec["preview_indices"])
    lines = [
        f"# {spec['title']}",
        "",
        f"- **Bundle ID:** `{spec['id']}`",
        f"- **Total Slots:** `{len(manifest_items)}` drawings (10 themes x 10 drawings)",
        f"- **Status:** Placeholder metadata + offline color-fillable vector recipes ready; 4 preview PNGs rendered (`{preview_files}`).",
        f"- **Compatible Modes:** Fill the Color (with 80% background unlock), Color by Number, Speed Color Challenge, Trace Shapes.",
        "",
        "## Artwork Replacement Spec",
        "",
        "- Canvas: `600 x 800` px PNG, pure `#FFFFFF` white background",
        "- Line Art: `#111111` closed outlines (`>= 8px` stroke) so flood-fill stays neatly inside each region",
        "- Drop final PNGs into `images/<id>.png` and change `\"status\": \"ready\"` in `manifest.json`.",
        "",
        "## 100 Image Slot Checklist",
        "",
        "| Slot | File | Title | Category |",
        "|------|------|-------|----------|",
    ]
    for item in manifest_items:
        lines.append(f"| `{item['id']}` | `images/{item['id']}.png` | {item['title']} | {item['category']} |")
    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main():
    os.makedirs("app/src/main/assets", exist_ok=True)
    catalog_path = "bundles/catalog.json"
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    existing_by_id = {b["id"]: b for b in catalog.get("bundles", [])}
    preview_render_tasks = []

    for spec in BUNDLES_7_TO_11:
        folder = os.path.join("bundles", spec["folder"])
        img_dir = os.path.join(folder, "images")
        os.makedirs(img_dir, exist_ok=True)

        # Keep images/ tracked in git even before all 100 final PNGs are added
        gitkeep_path = os.path.join(img_dir, ".gitkeep")
        with open(gitkeep_path, "w", encoding="utf-8") as gk:
            gk.write("# Place final 600x800 B&W line-art PNGs (bN_001.png .. bN_100.png) here.\n")

        manifest_items = []
        recipes = []
        preview_set = set(spec["preview_indices"])

        counter = 0
        for cat_idx, (category_name, titles) in enumerate(spec["categories"]):
            assert len(titles) == 10, f"{spec['id']} category {category_name} must have 10 titles"
            for item_idx, title in enumerate(titles):
                counter += 1
                item_id = f"{spec['prefix']}_{counter:03d}"
                file_name = f"{item_id}.png"
                shapes = spec["shape_fn"](cat_idx, item_idx)

                is_preview = counter in preview_set
                if is_preview:
                    preview_render_tasks.append((os.path.join(img_dir, file_name), shapes))

                manifest_items.append({
                    "id": item_id,
                    "title": title,
                    "category": category_name,
                    "imageUrl": f"{RAW_BASE}/{spec['folder']}/images/{file_name}",
                    "status": "preview_placeholder" if is_preview else "placeholder",
                    "compatibleGames": GAME_COMPATIBILITY
                })
                recipes.append({
                    "id": item_id,
                    "title": title,
                    "category": category_name,
                    "shapes": shapes
                })

        assert counter == 100, f"Bundle {spec['num']} expected 100 items, got {counter}"

        manifest = {
            "bundleId": spec["id"],
            "title": spec["title"],
            "version": 1,
            "itemCount": len(manifest_items),
            "status": "placeholder",
            "description": spec["description"],
            "canvasSpec": CANVAS_SPEC,
            "compatibleGames": GAME_COMPATIBILITY,
            "items": manifest_items
        }
        with open(os.path.join(folder, "manifest.json"), "w", encoding="utf-8") as f:
            json.dump(manifest, f, indent=2)

        write_bundle_readme(folder, spec, manifest_items)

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
            "status": "placeholder",
            "manifestUrl": f"{RAW_BASE}/{spec['folder']}/manifest.json",
            "previewUrls": preview_urls
        }

    print(f"Rendering {len(preview_render_tasks)} preview placeholder PNGs (600x800)...", flush=True)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, preview_render_tasks))

    ordered_ids = [f"color-fill-bundle-{n}" for n in range(1, 12)]
    catalog["version"] = 3
    catalog["bundles"] = [existing_by_id[bid] for bid in ordered_ids if bid in existing_by_id]
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    print("Successfully generated Bundles 7-11 (500 structured placeholder entries, 20 preview PNGs, offline recipes, and catalog.json v3)!")


if __name__ == "__main__":
    main()
