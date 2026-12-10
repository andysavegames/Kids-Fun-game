#!/usr/bin/env python3
"""
Medium Bundle 12: Wild Habitats & Wildlife Scenes — Part 1B (Drawings 26-50)
Biomes:
  26-30: Alpine Peaks (second 5)
  31-40: Polar Tundra
  41-50: Woodland Forest

Every drawing pairs a genuinely hand-crafted species with layered biome scenery,
bold flood-fill coloring regions, and strict frame bounds inside x=36..564, y=36..764.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
    crescent_moon_poly,
    line,
    open_curve,
    oval,
    poly,
    reg_poly,
    ribbon,
    rot_oval,
    rrect,
    smooth_poly,
    star_pts,
)
from bundle12_part1a import (
    _clamp_pt,
    _eye,
    _grass_tuft,
    _leaf,
    _pine_tree,
    arc,
    cloud_puff,
    page_frame,
)


def _snowflake(s, cx, cy, r=16, sw=2.0):
    for a in (0, 60, 120):
        rad = math.radians(a)
        dx, dy = math.cos(rad) * r, math.sin(rad) * r
        s.append(line(cx - dx, cy - dy, cx + dx, cy + dy, sw=sw))
    s.append(oval(cx, cy, r * 0.25, r * 0.25, fill="white", sw=sw))


def _mushroom(s, cx, base_y, cap_rx=38, cap_ry=28, stem_h=46, sw=2.8):
    cap_y = base_y - stem_h
    s.append(poly([
        (cx - cap_rx * 0.30, cap_y + 6), (cx + cap_rx * 0.30, cap_y + 6),
        (cx + cap_rx * 0.42, base_y), (cx - cap_rx * 0.42, base_y),
    ], fill="white", sw=sw))
    pts = []
    for k in range(13):
        ang = math.pi + k * (math.pi / 12.0)
        pts.append(_clamp_pt(cx + math.cos(ang) * cap_rx, cap_y + 6 + math.sin(ang) * cap_ry))
    s.append(poly(pts, fill="white", sw=sw + 0.2))
    for dx, dy in ((-0.36, -0.26), (0.0, -0.52), (0.36, -0.26)):
        s.append(oval(cx + dx * cap_rx, cap_y + 6 + dy * cap_ry, cap_rx * 0.14, cap_ry * 0.16, fill="white", sw=1.8))


# ===========================================================================
# BIOME 3: ALPINE PEAKS (26 - 30, Part 1B)
# ===========================================================================

def draw_26_mountain_marmot_on_sunny_boulder():
    """Chubby whistling alpine marmot standing upright atop a warm sunlit boulder surrounded by alpine wildflowers."""
    s = page_frame("scroll")
    # Distant sunlit alpine meadow peaks & bright morning sun
    s.append(oval(454, 152, 50, 50, fill="white", sw=3.0))
    s.append(poly([(50, 396), (176, 206), (316, 366), (446, 224), (550, 386), (550, 566), (50, 566)], fill="white", sw=3.2))
    # Big warm sun-baked alpine granite boulder in foreground
    boulder = [
        (74, 744), (96, 566), (192, 512), (408, 512), (504, 566), (526, 744),
    ]
    s.append(poly(boulder, fill="white", sw=4.0))
    s.append(line(146, 616, 274, 594, sw=2.2))
    s.append(line(336, 648, 466, 624, sw=2.2))
    # Bushy marmot tail curled beside hind feet
    s.append(rot_oval(206, 512, 48, 22, 16, fill="white", sw=3.4))
    # Chubby pear-shaped standing alpine marmot torso & cream belly oval
    s.append(oval(300, 424, 96, 114, fill="white", sw=4.0))
    s.append(oval(300, 444, 58, 76, fill="white", sw=2.4))
    # Cute little forepaws tucked happily against chest holding a mountain dandelion stalk!
    s.append(rot_oval(266, 404, 34, 18, 26, fill="white", sw=3.2))
    s.append(rot_oval(334, 404, 34, 18, -26, fill="white", sw=3.2))
    s.append(line(326, 426, 368, 344, sw=2.6))
    for k in range(8):
        a = math.radians(k * 45)
        s.append(rot_oval(372 + math.cos(a) * 16, 336 + math.sin(a) * 16, 12, 6, k * 45, fill="white", sw=2.0))
    s.append(oval(372, 336, 9, 9, fill="white", sw=2.2))
    # Hind feet planted firmly on granite rock
    s.append(oval(266, 524, 28, 14, fill="white", sw=3.2))
    s.append(oval(334, 524, 28, 14, fill="white", sw=3.2))
    # Round chubby-cheeked whistling marmot head with tiny round ears & cute buck teeth!
    hx, hy = 300, 294
    s.append(oval(hx - 48, hy - 34, 15, 16, fill="white", sw=3.2))
    s.append(oval(hx + 48, hy - 34, 15, 16, fill="white", sw=3.2))
    s.append(oval(hx, hy, 64, 56, fill="white", sw=4.0))
    s.append(oval(hx - 18, hy + 18, 20, 16, fill="white", sw=2.6))
    s.append(oval(hx + 18, hy + 18, 20, 16, fill="white", sw=2.6))
    s.append(oval(hx, hy + 6, 13, 10, fill="white", sw=2.6))
    s.append(rrect(hx - 9, hy + 28, 9, 13, 2, fill="white", sw=2.2))
    s.append(rrect(hx, hy + 28, 9, 13, 2, fill="white", sw=2.2))
    _eye(s, hx - 24, hy - 10, r=8)
    _eye(s, hx + 24, hy - 10, r=8)
    # Alpine meadow flower clumps blooming around rock base
    for fx, fy in ((118, 696), (482, 696)):
        for p in range(6):
            a = math.radians(p * 60)
            s.append(oval(fx + math.cos(a) * 16, fy + math.sin(a) * 16, 11, 11, fill="white", sw=2.2))
        s.append(oval(fx, fy, 9, 9, fill="white", sw=2.2))
    return s


def draw_27_mountain_cougar_on_canyon_ridge():
    """Sleek tawny mountain cougar perched boldly on a high stepped rocky canyon overlook."""
    s = page_frame("double")
    # Dramatic deep alpine canyon walls receding into valley mist
    s.append(poly([(50, 244), (168, 356), (254, 486), (50, 566)], fill="white", sw=3.2))
    s.append(poly([(550, 224), (434, 344), (356, 486), (550, 566)], fill="white", sw=3.2))
    # Crescent moon & canyon sky clouds
    s.append(crescent_moon_poly(134, 152, 42, sw=3.0))
    cloud_puff(s, 424, 152, 138, 48, sw=2.4)
    # Prominent foreground rocky canyon overlook jutting in from right
    ridge = [(144, 548), (550, 514), (550, 744), (192, 744), (168, 636)]
    s.append(poly(ridge, fill="white", sw=4.0))
    s.append(line(206, 616, 518, 594, sw=2.4))
    # Long thick dark-tipped cougar tail curving dramatically behind hind legs
    s.append(ribbon([(416, 444), (484, 474), (512, 548), (476, 612)], [18, 16, 15, 14], fill="white", sw=3.6))
    # Seated regal mountain lion / cougar facing LEFT (distinct orientation from snow leopard!)
    # Muscular crouched haunches & upright sturdy forelegs
    s.append(rot_oval(376, 474, 68, 86, 18, fill="white", sw=3.8))
    s.append(rot_oval(312, 434, 96, 62, 22, fill="white", sw=4.0))
    s.append(ribbon([(256, 434), (236, 496), (222, 544)], [32, 24, 18], fill="white", sw=3.8))
    s.append(ribbon([(284, 444), (274, 502), (266, 544)], [28, 22, 16], fill="white", sw=3.6))
    for px in (216, 262, 366):
        s.append(oval(px, 544, 24, 13, fill="white", sw=3.0))
    # Keen angular cougar head facing left with tufted ears & whiskers
    hx, hy = 236, 336
    s.append(poly([(hx - 36, hy - 34), (hx - 48, hy - 74), (hx - 10, hy - 48)], fill="white", sw=3.2))
    s.append(poly([(hx + 12, hy - 48), (hx + 46, hy - 74), (hx + 36, hy - 34)], fill="white", sw=3.2))
    s.append(oval(hx, hy, 54, 48, fill="white", sw=4.0))
    s.append(rot_oval(hx - 36, hy + 12, 28, 22, -10, fill="white", sw=3.4))
    s.append(poly([(hx - 62, hy + 4), (hx - 48, hy + 4), (hx - 56, hy + 16)], fill="white", sw=2.6))
    _eye(s, hx - 16, hy - 8, r=7.5)
    for dy in (-4, 8):
        s.append(line(hx - 44, hy + 14 + dy, hx - 86, hy + 10 + dy * 1.4, sw=1.8))
    _pine_tree(s, 96, 706, h=144, w=78, sw=2.8)
    return s


def draw_28_bighorn_sheep_on_rocky_summit():
    """Stocky Rocky Mountain bighorn sheep with massive spiral-curled ram horns on a craggy alpine summit."""
    s = page_frame("double")
    # Crisp snow-dusted mountain ridges across upper horizon
    s.append(poly([(50, 396), (186, 178), (318, 326), (456, 168), (550, 366), (550, 566), (50, 566)], fill="white", sw=3.4))
    # Stepped rocky granite summit slabs in foreground
    s.append(poly([(50, 586), (176, 544), (424, 544), (550, 586), (550, 744), (50, 744)], fill="white", sw=4.0))
    s.append(line(124, 646, 476, 646, sw=2.2))
    # Four strong sturdy ram legs planted confidently
    for lx, rx in ((164, 194), (212, 242), (318, 348), (362, 392)):
        s.append(rrect(lx, 466, 30, 128, 8, fill="white", sw=3.4))
        s.append(rrect(lx - 2, 586, 34, 18, 4, fill="white", sw=3.0))
    # Heavy muscular woolly bighorn sheep barrel body & white rump patch
    s.append(rot_oval(276, 424, 126, 74, -4, fill="white", sw=4.0))
    s.append(oval(166, 424, 24, 34, fill="white", sw=2.4))
    # Thick neck & bold bighorn ram head facing right
    s.append(ribbon([(356, 404), (394, 344), (414, 304)], [46, 38, 30], fill="white", sw=3.8))
    s.append(rot_oval(436, 316, 54, 34, 22, fill="white", sw=4.0))
    _eye(s, 424, 304, r=7)
    s.append(oval(478, 332, 7, 5, fill="white", sw=2.2))
    # ICONIC MASSIVE FULL-CURL SPIRAL BIGHORN RAM HORN (huge unmistakable silhouette!)
    horn_outer = []
    horn_inner = []
    for k in range(20):
        t = k / 19.0
        ang = math.radians(-115 + t * 295)
        r_out = 78 - t * 26
        r_in = 42 - t * 14
        horn_outer.append(_clamp_pt(386 + math.cos(ang) * r_out, 306 + math.sin(ang) * r_out))
        horn_inner.append(_clamp_pt(386 + math.cos(ang) * r_in, 306 + math.sin(ang) * r_in))
    s.append(poly(horn_outer + list(reversed(horn_inner)), fill="white", sw=3.8))
    # Textured curved growth rings along spiral ram horn
    for k in range(2, 18, 3):
        s.append(line(*horn_outer[k], *horn_inner[k], sw=2.2))
    # Second back horn peeking cleanly above forehead
    s.append(arc(424, 266, 34, 28, 190, 350, sw=3.6))
    for gx in (96, 152, 446, 504):
        _grass_tuft(s, gx, 696, h=30)
    return s


def draw_29_andean_condor_above_cloud_valley():
    """Giant Andean condor with signature white neck ruff and huge fingered wings gliding across an Andean cloud valley."""
    s = page_frame("arch")
    # Billowing sea of fluffy Andean mountain clouds filling lower valley
    cloud_puff(s, 146, 636, 198, 92, sw=3.2)
    cloud_puff(s, 300, 668, 224, 98, sw=3.2)
    cloud_puff(s, 454, 636, 198, 92, sw=3.2)
    # Sharp distant Andean volcanic peaks piercing through the clouds
    s.append(poly([(68, 594), (144, 446), (222, 594)], fill="white", sw=3.2))
    s.append(poly([(378, 594), (456, 434), (532, 594)], fill="white", sw=3.2))
    # Diagonal gliding Andean condor spanning corner-to-corner across the upper sky!
    # Left soaring wing (high upper-left sweep with 5 long slotted finger primaries!)
    l_wing = [
        (294, 344), (206, 224), (108, 144), (66, 166), (112, 204),
        (68, 222), (118, 254), (82, 282), (146, 316), (236, 378),
    ]
    s.append(poly(l_wing, fill="white", sw=3.8))
    # Right soaring wing (sweeping down-right with matching slotted primaries!)
    r_wing = [
        (336, 326), (434, 276), (528, 256), (536, 294), (484, 316),
        (526, 344), (466, 366), (496, 396), (414, 412), (344, 394),
    ]
    s.append(poly(r_wing, fill="white", sw=3.8))
    # Crisp wing-panel stripe divisions for iconic condor silver-white wing patches
    s.append(line(266, 326, 134, 186, sw=2.4))
    s.append(line(364, 344, 496, 294, sw=2.4))
    # Compact tail fan & heavy gliding condor torso
    s.append(poly([(236, 404), (294, 424), (244, 514), (186, 476)], fill="white", sw=3.4))
    s.append(rot_oval(312, 376, 76, 46, -24, fill="white", sw=4.0))
    # Signature fluffy white collar ruff encircling the condor's neck!
    cloud_puff(s, 366, 336, 74, 56, sw=3.4)
    # Distinctive bare condor head with royal scalloped fleshy crest comb & hooked beak
    hx, hy = 414, 296
    s.append(oval(hx, hy, 34, 28, fill="white", sw=3.8))
    # Iconic male Andean condor comb crest along top of beak/forehead
    s.append(poly([(hx - 14, hy - 22), (hx + 4, hy - 44), (hx + 24, hy - 38), (hx + 34, hy - 14)], fill="white", sw=3.0))
    s.append(poly([(hx + 28, hy - 12), (hx + 68, hy + 2), (hx + 58, hy + 26), (hx + 26, hy + 14)], fill="white", sw=3.6))
    _eye(s, hx + 8, hy - 4, r=6.5)
    return s


def draw_30_shaggy_himalayan_yak_pass():
    """Shaggy long-skirted Himalayan yak with sweeping lyre horns standing on a snowy mountain pass with prayer flags."""
    s = page_frame("corners")
    # Colorful Himalayan prayer-flag banner strung diagonally across upper mountain pass!
    s.extend(open_curve([(56, 136), (300, 186), (544, 124)], sw=2.6))
    for k in range(7):
        t = (k + 0.5) / 7.0
        fx = 74 + t * 452
        fy = 142 + math.sin(t * math.pi) * 38
        s.append(poly([(fx - 20, fy), (fx + 20, fy), (fx + 18, fy + 44), (fx - 18, fy + 44)], fill="white", sw=2.4))
    # Snow-capped Himalayan ridge behind pass
    s.append(poly([(50, 466), (176, 266), (300, 396), (434, 244), (550, 456), (550, 624), (50, 624)], fill="white", sw=3.4))
    s.append(poly([(50, 616), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Yak hooves peeking beneath its long shaggy wool skirt
    for lx in (144, 198, 306, 356):
        s.append(rrect(lx, 566, 34, 86, 8, fill="white", sw=3.4))
        s.append(rrect(lx - 2, 642, 38, 16, 4, fill="white", sw=3.0))
    # Bushy horse-like yak tail cascading on left
    s.append(ribbon([(132, 434), (96, 512), (104, 608)], [24, 30, 26], fill="white", sw=3.4))
    # Massive high-humped shaggy yak body with long wavy wool fringe skirt!
    yak_body = [
        (134, 424), (192, 366), (294, 336), (386, 366), (406, 558),
        (372, 586), (336, 558), (300, 588), (262, 558), (224, 586),
        (188, 558), (152, 582), (124, 544),
    ]
    s.append(poly(yak_body, fill="white", sw=4.0))
    # Shaggy vertical wool texture lines along skirt
    for wx in (176, 232, 294, 352):
        s.extend(open_curve([(wx, 444), (wx - 8, 502), (wx + 4, 554)], sw=2.0))
    # Broad shaggy yak head lowered slightly on right with dramatic sweeping wide-curved horns!
    hx, hy = 426, 444
    s.append(oval(hx, hy, 58, 66, fill="white", sw=4.0))
    # Forehead shaggy curly bangs
    cloud_puff(s, hx, hy - 44, 96, 44, sw=3.0)
    # Huge sweeping upward-curving Himalayan yak horns!
    s.append(ribbon([(hx - 32, hy - 48), (hx - 78, hy - 86), (hx - 62, hy - 144)], [20, 15, 9], fill="white", sw=3.6))
    s.append(ribbon([(hx + 32, hy - 48), (hx + 84, hy - 86), (hx + 72, hy - 144)], [20, 15, 9], fill="white", sw=3.6))
    _eye(s, hx - 20, hy - 4, r=7)
    _eye(s, hx + 20, hy - 4, r=7)
    s.append(oval(hx, hy + 34, 36, 22, fill="white", sw=3.2))
    s.append(oval(hx - 12, hy + 32, 6, 5, fill="white", sw=2.2))
    s.append(oval(hx + 12, hy + 32, 6, 5, fill="white", sw=2.2))
    return s


# ===========================================================================
# BIOME 4: POLAR TUNDRA (31 - 40)
# ===========================================================================

def draw_31_polar_bear_on_arctic_ice_floe():
    """Great white polar bear striding across a floating jagged Arctic ice floe beneath falling snowflakes."""
    s = page_frame("double")
    # Crisp angular Arctic icebergs floating along the polar sea horizon
    s.append(poly([(50, 386), (118, 224), (196, 316), (254, 386)], fill="white", sw=3.2))
    s.append(poly([(386, 386), (456, 198), (528, 326), (550, 386)], fill="white", sw=3.2))
    # Polar ocean water bands filling lower half
    s.append(poly([(50, 386), (550, 386), (550, 744), (50, 744)], fill="white", sw=3.2))
    # Floating thick sculpted ice floe platform supporting the polar bear
    floe_top = [(74, 594), (156, 558), (444, 558), (526, 594), (476, 636), (124, 636)]
    floe_side = [(74, 594), (124, 636), (476, 636), (526, 594), (506, 668), (456, 686), (144, 686), (94, 668)]
    s.append(poly(floe_side, fill="white", sw=3.8))
    s.append(poly(floe_top, fill="white", sw=3.8))
    # Polar bear thick snow-padded legs stepping across floe
    for lx, rx in ((168, 222), (318, 372)):
        s.append(rrect(lx, 466, 54, 134, 16, fill="white", sw=3.6))
    # Elongated streamlined polar bear torso & tiny round puff tail
    s.append(oval(122, 444, 18, 16, fill="white", sw=3.2))
    s.append(rot_oval(256, 424, 134, 82, -4, fill="white", sw=4.0))
    # Foreground paws
    s.append(rrect(136, 476, 56, 136, 16, fill="white", sw=3.8))
    s.append(rrect(288, 476, 56, 136, 16, fill="white", sw=3.8))
    # Long graceful polar bear neck & tapered streamlined Arctic bear snout
    s.append(ribbon([(344, 412), (404, 386), (446, 376)], [54, 44, 34], fill="white", sw=3.8))
    s.append(oval(406, 336, 14, 14, fill="white", sw=3.2))
    s.append(oval(432, 338, 14, 14, fill="white", sw=3.2))
    s.append(rot_oval(462, 386, 48, 28, 14, fill="white", sw=3.8))
    s.append(oval(504, 392, 11, 9, fill="white", sw=2.8))
    _eye(s, 446, 368, r=6.5)
    # Arctic sea wave ripples & delicate snowflakes
    for wy in (708, 732):
        s.extend(open_curve([(76, wy), (196, wy - 10), (324, wy + 10), (496, wy - 8)], sw=2.4))
    for sx, sy in ((112, 128), (288, 118), (376, 166), (496, 134)):
        _snowflake(s, sx, sy, r=18)
    return s


def draw_32_emperor_penguin_on_glacier_shelf():
    """Tall dignified emperor penguin and fluffy baby chick standing together on a sparkling Antarctic glacier shelf."""
    s = page_frame("arch")
    # Towering crystal glacier ice wall & pale polar sun
    s.append(oval(156, 174, 48, 48, fill="white", sw=2.8))
    s.append(poly([(50, 476), (134, 344), (244, 424), (398, 286), (512, 386), (550, 466), (550, 616), (50, 616)], fill="white", sw=3.4))
    # Foreground glacier ice shelf ledge
    s.append(poly([(50, 586), (550, 586), (550, 744), (50, 744)], fill="white", sw=3.8))
    s.append(line(86, 654, 514, 654, sw=2.2))
    # Tall regal Emperor Penguin standing left-center
    px = 236
    # Webbed orange feet
    s.append(poly([(px - 56, 616), (px - 8, 602), (px - 6, 624), (px - 58, 626)], fill="white", sw=3.2))
    s.append(poly([(px + 8, 602), (px + 58, 616), (px + 58, 626), (px + 6, 624)], fill="white", sw=3.2))
    # Sleek upright teardrop Emperor penguin body with crisp tuxedo belly outline
    s.append(oval(px, 444, 96, 166, fill="white", sw=4.0))
    s.append(oval(px + 12, 466, 66, 134, fill="white", sw=2.8))
    # Sweeping arched flipper wings
    s.append(rot_oval(px - 88, 456, 26, 98, 16, fill="white", sw=3.6))
    s.append(rot_oval(px + 88, 456, 26, 98, -16, fill="white", sw=3.6))
    # Emperor penguin head with signature golden cheek ear-patch & long slender curved beak
    s.append(oval(px + 6, 266, 56, 54, fill="white", sw=4.0))
    s.append(rot_oval(px + 22, 288, 24, 32, -16, fill="white", sw=2.4))
    s.append(poly([(px + 54, 256), (px + 118, 274), (px + 54, 288)], fill="white", sw=3.4))
    s.append(line(px + 56, 274, px + 112, 274, sw=2.0))
    _eye(s, px + 26, 254, r=7.5)
    # Adorable fluffy Emperor Penguin Chick snuggled happily on the right!
    cx = 408
    s.append(oval(cx - 18, 616, 18, 10, fill="white", sw=2.8))
    s.append(oval(cx + 18, 616, 18, 10, fill="white", sw=2.8))
    s.append(oval(cx, 536, 58, 76, fill="white", sw=3.6))
    s.append(oval(cx, 548, 38, 52, fill="white", sw=2.2))
    s.append(rot_oval(cx - 56, 536, 16, 44, 26, fill="white", sw=3.0))
    s.append(rot_oval(cx + 56, 536, 16, 44, -26, fill="white", sw=3.0))
    s.append(oval(cx, 452, 42, 38, fill="white", sw=3.6))
    s.append(oval(cx, 456, 30, 26, fill="white", sw=2.4))
    s.append(poly([(cx - 38, 452), (cx - 66, 462), (cx - 36, 470)], fill="white", sw=2.8))
    _eye(s, cx - 14, 448, r=6)
    for sx, sy in ((356, 144), (476, 178), (96, 274)):
        _snowflake(s, sx, sy, r=16)
    return s


def draw_33_arctic_fox_under_northern_lights():
    """Fluffy white Arctic fox with an enormous curled tail sitting on snowy tundra beneath flowing aurora borealis ribbons."""
    s = page_frame("double")
    # Sweeping wavy Northern Lights (Aurora Borealis) curtains shimmering across the starry sky!
    for ay in (134, 186, 242):
        s.extend(open_curve([(64, ay + 24), (176, ay - 26), (318, ay + 26), (434, ay - 24), (536, ay + 14)], sw=2.8))
    for k in range(8):
        vx = 96 + k * 58
        s.append(line(vx, 128 + (k % 2) * 18, vx, 246 + (k % 3) * 12, sw=1.6))
    for sx, sy, sr in ((104, 102, 14), (244, 92, 12), (396, 98, 15), (496, 114, 12)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 4), fill="white", sw=2.0))
    # Rolling snowy polar tundra hillocks
    s.append(poly([(50, 594), (192, 558), (388, 566), (550, 594), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Giant luxuriously fluffy Arctic fox tail curling warmly right across foreground paws!
    tail = [
        (336, 566), (446, 526), (492, 434), (444, 386), (376, 456),
        (344, 526), (254, 578), (274, 636), (394, 636), (476, 578),
    ]
    s.append(smooth_poly(tail, fill="white", sw=3.8))
    # Seated graceful Arctic fox torso & delicate upright forelegs
    s.append(rot_oval(294, 502, 74, 108, 10, fill="white", sw=4.0))
    s.append(rrect(226, 486, 28, 126, 12, fill="white", sw=3.4))
    s.append(rrect(264, 496, 28, 122, 12, fill="white", sw=3.4))
    # Fluffy winter chest ruff
    cloud_puff(s, 256, 456, 94, 62, sw=3.0)
    # Alert triangular Arctic fox head with rounded winter ears & keen nose pointing left
    hx, hy = 256, 362
    s.append(poly([(hx - 36, hy - 28), (hx - 46, hy - 84), (hx - 8, hy - 44)], fill="white", sw=3.4))
    s.append(poly([(hx + 8, hy - 44), (hx + 46, hy - 84), (hx + 36, hy - 28)], fill="white", sw=3.4))
    s.append(poly([
        (hx - 54, hy - 14), (hx, hy - 46), (hx + 54, hy - 14),
        (hx + 38, hy + 34), (hx, hy + 52), (hx - 38, hy + 34),
    ], fill="white", sw=4.0))
    s.append(oval(hx, hy + 42, 12, 9, fill="white", sw=2.8))
    _eye(s, hx - 20, hy - 4, r=7.5)
    _eye(s, hx + 20, hy - 4, r=7.5)
    return s


def draw_34_snowy_owl_on_frozen_branch():
    """Regal barred snowy owl perched on a snow-laden pine bough with icicles dangling beneath."""
    s = page_frame("medallion")
    # Snow-laden frozen tundra branch crossing lower-middle with sparkling crystal icicles!
    s.append(ribbon([(74, 566), (266, 536), (434, 548), (526, 514)], [30, 26, 24, 20], fill="white", sw=4.0))
    # Dangling crystal icicles beneath frozen bough
    for ix, iy, ih in ((124, 568, 56), (168, 562, 42), (376, 558, 64), (424, 554, 48), (474, 544, 52)):
        s.append(poly([(ix - 9, iy), (ix + 9, iy), (ix, iy + ih)], fill="white", sw=2.6))
    # Tail feathers hanging cleanly behind branch
    s.append(poly([(254, 534), (346, 534), (332, 654), (268, 654)], fill="white", sw=3.4))
    for tx in (284, 300, 316):
        s.append(line(tx, 548, tx, 652, sw=2.0))
    # Plump feathered snowy owl body with scalloped winter-barring feather arcs!
    s.append(oval(300, 412, 108, 134, fill="white", sw=4.0))
    # Folded layered owl wings hugging both sides
    s.append(rot_oval(202, 424, 38, 108, 14, fill="white", sw=3.6))
    s.append(rot_oval(398, 424, 38, 108, -14, fill="white", sw=3.6))
    # Feathered winter-white belly barring scallops (super satisfying to color!)
    for row_y in (376, 418, 460, 502):
        for dx in (-44, 0, 44):
            s.append(arc(300 + dx, row_y, 18, 12, 15, 165, sw=2.2))
    # Fluffy snow-feathered talons gripping branch
    for tx in (264, 336):
        s.append(oval(tx, 536, 22, 16, fill="white", sw=3.2))
    # Iconic smooth dome-shaped snowy owl head (no ear tufts — distinct from Great Horned Owl!)
    hx, hy = 300, 248
    s.append(oval(hx, hy, 78, 68, fill="white", sw=4.0))
    # Heart-shaped facial disc framing giant golden owl eyes
    s.append(oval(hx - 28, hy, 34, 32, fill="white", sw=2.6))
    s.append(oval(hx + 28, hy, 34, 32, fill="white", sw=2.6))
    s.append(oval(hx - 28, hy, 18, 18, fill="white", sw=3.2))
    s.append(oval(hx + 28, hy, 18, 18, fill="white", sw=3.2))
    s.append(oval(hx - 28, hy, 8, 8, fill="white", sw=2.4))
    s.append(oval(hx + 28, hy, 8, 8, fill="white", sw=2.4))
    # Small hooked owl beak centered neatly between facial discs
    s.append(poly([(hx - 14, hy + 14), (hx + 14, hy + 14), (hx, hy + 42)], fill="white", sw=3.2))
    for sx, sy in ((134, 186), (466, 186), (124, 344), (476, 344)):
        _snowflake(s, sx, sy, r=16)
    return s


def draw_35_tusked_walrus_on_iceberg_shore():
    """Jolly whiskered walrus with two long ivory tusks lounging comfortably atop a sunlit Arctic iceberg shore."""
    s = page_frame("double")
    # Faceted Arctic iceberg backdrop & icy sea waves
    s.append(poly([(50, 412), (168, 174), (274, 336), (344, 244), (456, 412)], fill="white", sw=3.4))
    s.append(poly([(50, 412), (550, 412), (550, 744), (50, 744)], fill="white", sw=3.4))
    # Large sloped iceberg haul-out shelf on foreground shore
    shelf = [(56, 566), (446, 544), (528, 616), (476, 686), (86, 686)]
    s.append(poly(shelf, fill="white", sw=4.0))
    # Massive blubbery lounging walrus body & folded broad tail flippers on left
    s.append(poly([(124, 526), (68, 496), (62, 566), (118, 578)], fill="white", sw=3.4))
    s.append(rot_oval(256, 496, 146, 94, -8, fill="white", sw=4.0))
    # Broad flat paddle front flippers propping walrus proudly upright
    s.append(rot_oval(346, 578, 56, 24, 18, fill="white", sw=3.6))
    s.append(rot_oval(236, 588, 54, 22, -12, fill="white", sw=3.4))
    # Wrinkled neck skin folds
    s.append(arc(346, 456, 46, 54, -40, 65, sw=2.4))
    # Round jolly walrus head facing viewer-right with HUGE iconic twin ivory tusks & bristled mustache!
    hx, hy = 408, 376
    s.append(oval(hx, hy, 64, 58, fill="white", sw=4.0))
    # Two long dramatic curved ivory walrus tusks hanging straight down!
    s.append(poly([(hx - 24, hy + 34), (hx - 6, hy + 34), (hx - 14, hy + 162)], fill="white", sw=3.6))
    s.append(poly([(hx + 6, hy + 34), (hx + 24, hy + 34), (hx + 18, hy + 162)], fill="white", sw=3.6))
    # Big puffy walrus whisker pads (mystacial mustache cushions!)
    s.append(oval(hx - 26, hy + 22, 30, 24, fill="white", sw=3.4))
    s.append(oval(hx + 26, hy + 22, 30, 24, fill="white", sw=3.4))
    # Bristled mustache whiskers radiating out
    for side in (-1, 1):
        for dy in (-10, 0, 10):
            s.append(line(hx + side * 36, hy + 22 + dy, hx + side * 74, hy + 18 + dy * 1.6, sw=2.0))
    _eye(s, hx - 22, hy - 14, r=7)
    _eye(s, hx + 22, hy - 14, r=7)
    # Arctic wave curls along bottom sea edge
    for wy in (712, 734):
        s.extend(open_curve([(76, wy), (196, wy - 12), (324, wy + 12), (514, wy - 10)], sw=2.4))
    return s


def draw_36_arctic_caribou_across_tundra():
    """Graceful Arctic caribou (reindeer) with sweeping forward-palmate antlers crossing a snowy tundra plain."""
    s = page_frame("corners")
    # Pale Arctic low winter sun & gentle rolling snowy tundra mounds
    s.append(oval(146, 186, 54, 54, fill="white", sw=2.8))
    s.append(poly([(50, 566), (224, 536), (414, 554), (550, 534), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Striding caribou legs with wide crescent-shaped snowshoe hooves!
    s.append(ribbon([(186, 486), (156, 578), (134, 654)], [24, 16, 12], fill="white", sw=3.4))
    s.append(ribbon([(216, 496), (224, 586), (236, 668)], [24, 16, 12], fill="white", sw=3.4))
    s.append(ribbon([(336, 486), (366, 578), (398, 654)], [24, 16, 12], fill="white", sw=3.4))
    s.append(ribbon([(312, 496), (318, 586), (312, 668)], [24, 16, 12], fill="white", sw=3.4))
    for hx, hy in ((134, 662), (236, 676), (312, 676), (398, 662)):
        s.append(oval(hx, hy, 18, 10, fill="white", sw=2.8))
    # Sturdy tundra caribou torso, white throat-beard mane & fluffy white bobtail
    s.append(oval(146, 444, 18, 14, fill="white", sw=3.0))
    s.append(rot_oval(266, 456, 114, 64, -4, fill="white", sw=4.0))
    # Long fluffy white winter throat mane hanging beneath caribou neck
    s.append(poly([(336, 412), (388, 344), (414, 376), (394, 466), (356, 496), (336, 466)], fill="white", sw=3.6))
    # Elongated gentle caribou head & ears
    s.append(rot_oval(436, 336, 48, 26, 18, fill="white", sw=3.8))
    s.append(rot_oval(392, 306, 12, 24, -28, fill="white", sw=2.8))
    _eye(s, 428, 326, r=6.5)
    # ICONIC sweeping C-curved caribou antlers WITH forward-pointing brow shovel tine!
    s.append(ribbon([(404, 304), (356, 224), (326, 152), (366, 98)], [14, 12, 10, 7], fill="white", sw=3.4))
    # Forward brow shovel palm over nose (signature caribou/reindeer feature!)
    s.append(poly([(386, 266), (456, 232), (484, 246), (464, 266), (412, 276)], fill="white", sw=3.0))
    # Upper crown palmate tines
    for bx, by, tx, ty in ((346, 198, 294, 174), (334, 166, 276, 134), (348, 126, 308, 92), (366, 106, 404, 88)):
        s.append(line(bx, by, tx, ty, sw=3.6))
    # Tundra snow lichen tufts & snowflakes
    for sx, sy in ((224, 134), (486, 152)):
        _snowflake(s, sx, sy, r=16)
    return s


def draw_37_tundra_musk_ox_in_winter_wind():
    """Ancient shaggy tundra musk ox with curved helmet-boss horns braving swirling winter wind gusts."""
    s = page_frame("scroll")
    # Swirling horizontal Arctic blizzard wind curls across upper sky
    for wy in (134, 198, 266):
        s.extend(open_curve([(68, wy), (186, wy - 20), (312, wy + 18), (446, wy - 16), (528, wy)], sw=2.4))
        s.append(arc(518, wy - 16, 16, 16, -90, 140, sw=2.2))
    # Drifted snowbanks at bottom
    s.append(poly([(50, 616), (204, 594), (398, 608), (550, 588), (550, 744), (50, 744)], fill="white", sw=3.8))
    # Four short sturdy legs peeking below dramatic floor-length qiviut wool cape!
    for lx in (144, 206, 326, 384):
        s.append(rrect(lx, 566, 36, 76, 8, fill="white", sw=3.4))
    # Giant low-slung woolly musk ox body with sweeping ground-skimming cape fringe
    ox_body = [
        (96, 444), (156, 366), (266, 326), (376, 344), (434, 412),
        (444, 578), (398, 598), (356, 572), (312, 598), (266, 572),
        (222, 598), (176, 572), (132, 596), (86, 566),
    ]
    s.append(poly(ox_body, fill="white", sw=4.0))
    # Sweeping windblown wool hair streaks along body
    for wy in (424, 474, 524):
        s.extend(open_curve([(134, wy), (244, wy + 10), (366, wy - 6)], sw=2.0))
    # Broad muscular lowered musk ox head facing viewer-right with ICONIC flat boss helmet horns!
    hx, hy = 426, 466
    s.append(oval(hx, hy, 62, 68, fill="white", sw=4.0))
    # Iconic thick central forehead horn boss curving DOWN along cheeks then hooking sharply UP!
    l_horn = [(hx, hy - 58), (hx - 54, hy - 48), (hx - 82, hy + 12), (hx - 98, hy - 22), (hx - 64, hy + 42), (hx - 36, hy - 14), (hx, hy - 26)]
    r_horn = [(hx, hy - 58), (hx + 54, hy - 48), (hx + 82, hy + 12), (hx + 98, hy - 22), (hx + 64, hy + 42), (hx + 36, hy - 14), (hx, hy - 26)]
    s.append(poly(l_horn, fill="white", sw=3.6))
    s.append(poly(r_horn, fill="white", sw=3.6))
    _eye(s, hx - 22, hy - 2, r=7)
    _eye(s, hx + 22, hy - 2, r=7)
    s.append(oval(hx, hy + 38, 34, 22, fill="white", sw=3.2))
    s.append(oval(hx - 12, hy + 36, 5.5, 4.5, fill="white", sw=2.2))
    s.append(oval(hx + 12, hy + 36, 5.5, 4.5, fill="white", sw=2.2))
    return s


def draw_38_harp_seal_pup_on_snow_drift():
    """Adorable fluffy white harp seal pup with huge glistening eyes lounging on a sunlit snow drift."""
    s = page_frame("medallion")
    # Soft rolling Arctic snow drifts & distant crystal ice peaks
    s.append(poly([(68, 578), (222, 536), (398, 548), (532, 578), (532, 668), (68, 668)], fill="white", sw=3.6))
    s.append(poly([(96, 424), (174, 312), (246, 404)], fill="white", sw=2.6))
    s.append(poly([(384, 412), (456, 294), (512, 412)], fill="white", sw=2.6))
    # Fluffy plump curved harp seal pup body & fanned twin tail flippers curling on right!
    s.append(poly([(414, 496), (496, 434), (484, 514), (512, 566), (424, 558)], fill="white", sw=3.6))
    s.append(rot_oval(312, 488, 134, 84, 12, fill="white", sw=4.0))
    # Cute scalloped front flippers tucked cleanly against fluffy belly
    s.append(rot_oval(224, 556, 54, 24, -18, fill="white", sw=3.6))
    s.append(rot_oval(334, 566, 48, 22, 22, fill="white", sw=3.4))
    # Huge irresistibly cute round seal pup head facing viewer-left!
    hx, hy = 206, 396
    s.append(oval(hx, hy, 82, 74, fill="white", sw=4.0))
    # Giant glossy seal pup eyes with cute sparkle highlights!
    s.append(oval(hx - 28, hy - 12, 20, 22, fill="white", sw=3.4))
    s.append(oval(hx + 28, hy - 12, 20, 22, fill="white", sw=3.4))
    s.append(oval(hx - 24, hy - 18, 7, 7, fill="white", sw=2.2))
    s.append(oval(hx + 32, hy - 18, 7, 7, fill="white", sw=2.2))
    # Plump muzzle cheeks, cute heart nose & curling whiskers
    s.append(oval(hx - 18, hy + 24, 22, 16, fill="white", sw=2.8))
    s.append(oval(hx + 18, hy + 24, 22, 16, fill="white", sw=2.8))
    s.append(poly([(hx - 14, hy + 8), (hx + 14, hy + 8), (hx, hy + 22)], fill="white", sw=2.8))
    for side in (-1, 1):
        for dy in (-6, 6):
            s.append(line(hx + side * 32, hy + 24 + dy, hx + side * 66, hy + 20 + dy * 1.4, sw=1.8))
    # Gentle floating snowflakes around the seal pup
    for sx, sy in ((152, 198), (300, 152), (446, 206)):
        _snowflake(s, sx, sy, r=18)
    return s


def draw_39_beluga_whale_beneath_ice_arch():
    """Smiling white beluga whale gliding gracefully beneath a giant sculpted crystal Arctic sea-ice arch."""
    s = page_frame("double")
    # Giant natural frozen Arctic sea-ice arch spanning across the top & sides of canvas!
    arch_outer = [
        (50, 744), (50, 96), (550, 96), (550, 744),
        (456, 744), (476, 512), (456, 326), (386, 212),
        (300, 174), (214, 212), (144, 326), (124, 512), (144, 744),
    ]
    s.append(poly(arch_outer, fill="white", sw=4.0))
    # Faceted crystal ice lines across arch pillars
    s.append(line(50, 266, 156, 286, sw=2.2))
    s.append(line(444, 286, 550, 266, sw=2.2))
    s.append(line(174, 152, 236, 212, sw=2.2))
    s.append(line(426, 152, 364, 212, sw=2.2))
    # Swirling underwater Arctic current ribbons & rising air bubbles
    for by in (646, 694):
        s.extend(open_curve([(164, by), (266, by - 14), (356, by + 14), (446, by - 10)], sw=2.4))
    for bx, by, br in ((384, 344, 14), (408, 304, 10), (376, 266, 12), (212, 312, 10)):
        s.append(oval(bx, by, br, br, fill="white", sw=2.2))
    # Graceful curving Beluga Whale gliding diagonally upward-right through the ice arch!
    # Broad scalloped tail fluke sweeping on lower left
    fluke = [(194, 526), (134, 556), (146, 608), (212, 578), (244, 624), (266, 586), (224, 536)]
    s.append(poly(fluke, fill="white", sw=3.6))
    # Sleek undulating beluga body with smooth rounded melon forehead!
    s.append(ribbon([(204, 536), (266, 444), (354, 412)], [28, 72, 64], fill="white", sw=4.0))
    # Rounded paddle pectoral flippers
    s.append(rot_oval(324, 488, 52, 24, 42, fill="white", sw=3.6))
    s.append(rot_oval(266, 424, 42, 18, -32, fill="white", sw=3.2))
    # Iconic bulbous smiling Beluga melon head & gentle upward smile!
    s.append(rot_oval(396, 412, 58, 50, 12, fill="white", sw=4.0))
    s.append(rot_oval(436, 434, 32, 18, 12, fill="white", sw=3.6))
    s.append(arc(424, 434, 24, 12, 15, 165, sw=2.6))
    _eye(s, 396, 412, r=7)
    # Pair of tiny Arctic cod swimming playfully below the beluga
    for fx, fy in ((376, 586), (312, 618)):
        s.append(oval(fx, fy, 22, 10, fill="white", sw=2.4))
        s.append(poly([(fx - 20, fy), (fx - 34, fy - 10), (fx - 34, fy + 10)], fill="white", sw=2.4))
    return s


def draw_40_arctic_puffin_on_frozen_sea_stack():
    """Charming striped-beak Arctic puffin holding tiny silver fish while perched atop a snowy ocean sea stack."""
    s = page_frame("clean")
    # Polar ocean waves & distant sea stack spire
    s.append(poly([(50, 566), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.2))
    s.append(poly([(446, 566), (476, 366), (512, 366), (534, 566)], fill="white", sw=3.0))
    # Tall foreground basalt sea stack rock column with snow cap
    stack = [(124, 744), (156, 536), (384, 536), (416, 744)]
    s.append(poly(stack, fill="white", sw=4.0))
    cloud_puff(s, 270, 544, 236, 46, sw=3.4)
    # Bright webbed puffin feet gripping snowy rock ledge
    s.append(poly([(204, 536), (254, 536), (242, 514), (218, 514)], fill="white", sw=3.0))
    s.append(poly([(284, 536), (336, 536), (324, 514), (298, 514)], fill="white", sw=3.0))
    # Plump tuxedo puffin body with clean crisp white chest & dark wing coat
    s.append(oval(266, 396, 94, 126, fill="white", sw=4.0))
    s.append(oval(292, 408, 62, 106, fill="white", sw=2.8))
    s.append(rot_oval(204, 412, 42, 92, 12, fill="white", sw=3.6))
    # Round puffin head with iconic clown-cheek mask & bold striped triangular parrot-beak!
    hx, hy = 276, 246
    s.append(oval(hx, hy, 64, 58, fill="white", sw=4.0))
    s.append(oval(hx + 16, hy + 4, 38, 36, fill="white", sw=2.6))
    _eye(s, hx + 16, hy - 4, r=8)
    # ICONIC tall triangular striped Arctic puffin beak!
    beak = [(hx + 46, hy - 22), (hx + 118, hy + 8), (hx + 46, hy + 42)]
    s.append(poly(beak, fill="white", sw=3.8))
    # Crisp paintable stripes across beak
    s.append(arc(hx + 72, hy + 8, 18, 34, -75, 75, sw=2.4))
    s.append(arc(hx + 94, hy + 8, 14, 24, -75, 75, sw=2.4))
    # Three tiny silver sand-eel fish dangling crosswise from puffin's proud beak!
    for dy in (-6, 8, 22):
        s.append(rot_oval(hx + 96, hy + 24 + dy, 34, 7, 14 + dy * 0.4, fill="white", sw=2.2))
    # Rolling Arctic sea waves in foreground
    for wy in (654, 706):
        s.extend(open_curve([(68, wy), (186, wy - 14), (318, wy + 12), (484, wy - 14)], sw=2.6))
    return s


# ===========================================================================
# BIOME 5: WOODLAND FOREST (41 - 50)
# ===========================================================================

def draw_41_red_fox_by_mossy_hollow_log():
    """Clever woodland red fox peeking playfully beside a mossy hollow oak log with forest mushrooms & ferns."""
    s = page_frame("double")
    # Tall woodland tree trunks & autumn oak canopy framing top
    s.append(rrect(68, 66, 48, 496, 6, fill="white", sw=3.0))
    s.append(rrect(484, 66, 48, 496, 6, fill="white", sw=3.0))
    for lx, ly, ang in ((134, 114, 24), (244, 96, -18), (356, 96, 18), (466, 114, -24)):
        _leaf(s, lx, ly, 58, 24, ang, sw=2.6)
    # Woodland forest floor
    s.append(poly([(50, 594), (222, 566), (414, 578), (550, 560), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Hollow mossy forest log resting on left foreground
    s.append(poly([(68, 536), (266, 514), (266, 636), (68, 658)], fill="white", sw=3.8))
    s.append(oval(266, 575, 28, 62, fill="white", sw=3.6))
    s.append(oval(266, 575, 14, 38, fill="white", sw=2.4))
    _mushroom(s, 134, 528, cap_rx=32, cap_ry=24, stem_h=34, sw=2.6)
    # Huge white-tipped bushy red fox tail sweeping up gracefully on right!
    s.append(ribbon([(386, 526), (484, 496), (512, 386), (456, 336)], [34, 42, 38, 24], fill="white", sw=3.8))
    # Zigzag line marking iconic white tail tip
    s.append(poly([(466, 384), (484, 396), (496, 376)], fill="white", sw=2.4))
    # Graceful trotting/seated woodland red fox standing right-center facing viewer
    s.append(rot_oval(346, 476, 86, 66, -12, fill="white", sw=4.0))
    # Slender dark-socked fox legs
    for lx, ly in ((286, 502), (324, 512), (376, 506)):
        s.append(rrect(lx, ly, 24, 114, 10, fill="white", sw=3.4))
        s.append(line(lx, ly + 72, lx + 24, ly + 72, sw=2.4))
    # Fluffy white bib chest & pointed expressive fox face with tall triangular ears!
    hx, hy = 308, 356
    s.append(poly([(hx - 44, hy - 28), (hx - 58, hy - 102), (hx - 8, hy - 48)], fill="white", sw=3.6))
    s.append(poly([(hx + 8, hy - 48), (hx + 58, hy - 102), (hx + 44, hy - 28)], fill="white", sw=3.6))
    s.append(poly([(hx - 62, hy - 8), (hx, hy - 54), (hx + 62, hy - 8), (hx + 42, hy + 34), (hx, hy + 56), (hx - 42, hy + 34)], fill="white", sw=4.0))
    # Iconic white cheek-mask curves separating orange forehead from white muzzle
    s.extend(open_curve([(hx - 60, hy - 4), (hx - 24, hy + 18), (hx, hy + 46)], sw=2.4))
    s.extend(open_curve([(hx + 60, hy - 4), (hx + 24, hy + 18), (hx, hy + 46)], sw=2.4))
    s.append(oval(hx, hy + 46, 12, 9, fill="white", sw=2.8))
    _eye(s, hx - 22, hy - 8, r=7.5)
    _eye(s, hx + 22, hy - 8, r=7.5)
    for gx in (104, 216, 434, 496):
        _grass_tuft(s, gx, 696, h=32)
    return s


def draw_42_forest_stag_in_sunlit_glade():
    """Noble white-tailed forest stag standing gracefully in a sunbeam-lit woodland glade with ferns."""
    s = page_frame("arch")
    # Diagonal sunbeams streaming through cathedral-like forest trees
    s.append(line(124, 86, 256, 366, sw=2.0))
    s.append(line(186, 76, 318, 366, sw=2.0))
    _pine_tree(s, 108, 566, h=224, w=96, sw=2.8)
    _pine_tree(s, 492, 566, h=224, w=96, sw=2.8)
    # Sunlit meadow clearing floor
    s.append(poly([(50, 586), (222, 558), (398, 566), (550, 586), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Slender elegant deer legs
    for lx, rx in ((198, 220), (232, 254), (326, 348), (360, 382)):
        s.append(poly([(lx, 496), (rx, 496), (rx - 4, 676), (lx + 4, 676)], fill="white", sw=3.4))
        s.append(rrect(lx + 2, 668, 18, 16, 4, fill="white", sw=2.8))
    # Graceful white-tailed deer torso & fluffy raised white tail flag!
    s.append(poly([(184, 444), (144, 396), (176, 474)], fill="white", sw=3.2))
    s.append(rot_oval(286, 464, 108, 58, -4, fill="white", sw=4.0))
    # Tall poised neck & alert noble stag head facing viewer-front!
    s.append(ribbon([(336, 434), (324, 366), (300, 312)], [42, 34, 28], fill="white", sw=3.8))
    hx, hy = 300, 294
    s.append(rot_oval(hx - 48, hy - 22, 26, 12, -24, fill="white", sw=3.0))
    s.append(rot_oval(hx + 48, hy - 22, 26, 12, 24, fill="white", sw=3.0))
    s.append(oval(hx, hy, 44, 54, fill="white", sw=4.0))
    s.append(oval(hx, hy + 34, 14, 10, fill="white", sw=2.8))
    _eye(s, hx - 18, hy - 8, r=7)
    _eye(s, hx + 18, hy - 8, r=7)
    # Symmetrical cathedral-like forward-arching white-tailed deer antlers!
    for side in (-1, 1):
        s.append(ribbon([(hx + side * 14, hy - 44), (hx + side * 86, hy - 96), (hx + side * 124, hy - 166), (hx + side * 84, hy - 204)], [12, 10, 8, 6], fill="white", sw=3.2))
        s.append(line(hx + side * 52, hy - 74, hx + side * 42, hy - 134, sw=3.6))
        s.append(line(hx + side * 96, hy - 118, hx + side * 82, hy - 178, sw=3.6))
        s.append(line(hx + side * 116, hy - 154, hx + side * 144, hy - 196, sw=3.4))
    # Woodland daisies & fern tufts in sunlit clearing
    for gx in (124, 274, 456):
        _grass_tuft(s, gx, 696, h=30)
    return s


def draw_43_masked_raccoon_by_forest_tree():
    """Mischievous ringed-tail woodland raccoon hugging a gnarled oak tree trunk with wild forest berries."""
    s = page_frame("double")
    # Big gnarled woodland oak trunk rising up the left third with leafy bough above
    s.append(poly([(50, 62), (206, 62), (186, 366), (212, 654), (50, 654)], fill="white", sw=4.0))
    s.append(ribbon([(186, 206), (344, 166), (512, 196)], [28, 22, 16], fill="white", sw=3.6))
    for lx, ly, ang in ((286, 134, -26), (398, 128, 22), (486, 146, 38)):
        _leaf(s, lx, ly, 58, 24, ang, sw=2.6)
    s.append(poly([(50, 636), (550, 636), (550, 744), (50, 744)], fill="white", sw=3.6))
    # ICONIC plump striped raccoon tail curving grandly behind on right!
    s.append(ribbon([(386, 566), (484, 544), (512, 434), (476, 344)], [32, 38, 36, 26], fill="white", sw=3.8))
    # Distinct banded rings across raccoon tail (classic paintable stripes!)
    for rx, ry, ang in ((436, 548, -68), (488, 496, -32), (506, 434, 8), (492, 382, 32)):
        r = math.radians(ang)
        s.append(line(rx - math.cos(r) * 32, ry - math.sin(r) * 32, rx + math.cos(r) * 32, ry + math.sin(r) * 32, sw=3.4))
    # Plump sitting raccoon torso leaning mischievously beside the oak trunk
    s.append(oval(324, 496, 102, 114, fill="white", sw=4.0))
    # Little nimble raccoon paws — left paw touching tree bark, right paw clutching a berry sprig!
    s.append(rot_oval(222, 466, 44, 22, -16, fill="white", sw=3.4))
    s.append(rot_oval(376, 496, 42, 22, 22, fill="white", sw=3.4))
    s.append(oval(276, 616, 32, 16, fill="white", sw=3.2))
    s.append(oval(368, 616, 32, 16, fill="white", sw=3.2))
    # Round bandit-masked raccoon face with cute pointed nose & rounded ears!
    hx, hy = 312, 344
    s.append(oval(hx - 48, hy - 48, 20, 22, fill="white", sw=3.4))
    s.append(oval(hx + 48, hy - 48, 20, 22, fill="white", sw=3.4))
    s.append(oval(hx, hy, 74, 60, fill="white", sw=4.0))
    # Iconic Zorro bandit eye-mask patches across raccoon cheeks!
    s.append(rot_oval(hx - 32, hy - 2, 30, 22, -14, fill="white", sw=3.0))
    s.append(rot_oval(hx + 32, hy - 2, 30, 22, 14, fill="white", sw=3.0))
    _eye(s, hx - 28, hy - 4, r=8)
    _eye(s, hx + 28, hy - 4, r=8)
    s.append(poly([(hx - 14, hy + 22), (hx + 14, hy + 22), (hx, hy + 42)], fill="white", sw=3.0))
    # Woodland mushrooms by oak root
    _mushroom(s, 134, 678, cap_rx=34, cap_ry=24, stem_h=38, sw=2.6)
    return s


def draw_44_great_horned_owl_in_oak_canopy():
    """Fierce tufted Great Horned Owl with dramatic sweeping ear-plumes perched inside a moonlit oak hollow."""
    s = page_frame("corners")
    # Glowing full woodland moon behind upper oak leaves
    s.append(oval(446, 174, 62, 62, fill="white", sw=3.0))
    # Sweeping oak branch & scalloped autumn oak leaves framing upper arch
    s.append(ribbon([(50, 594), (244, 558), (414, 566), (550, 536)], [34, 30, 28, 24], fill="white", sw=4.0))
    for lx, ly, ang in ((108, 152, 24), (176, 114, 48), (112, 466, -34), (496, 466, 34)):
        _leaf(s, lx, ly, 66, 28, ang, sw=2.6)
    # Tail feathers beneath oak branch
    s.append(poly([(256, 566), (344, 566), (326, 696), (274, 696)], fill="white", sw=3.4))
    # Broad muscular Great Horned Owl torso with bold horizontal chest bars
    s.append(oval(300, 424, 114, 142, fill="white", sw=4.0))
    s.append(rot_oval(196, 434, 38, 112, 12, fill="white", sw=3.6))
    s.append(rot_oval(404, 434, 38, 112, -12, fill="white", sw=3.6))
    # Crisp horizontal barred plumage stripes across chest (distinct from Snowy Owl scallops!)
    for by in (366, 404, 442, 480, 514):
        s.append(line(236, by, 364, by, sw=2.2))
    # Sharp clutching owl talons on oak limb
    for tx in (256, 344):
        for dx in (-14, 0, 14):
            s.append(oval(tx + dx, 556, 8, 16, fill="white", sw=2.6))
    # Dramatic tufted Great Horned Owl head with HUGE sweeping feathered ear-horns!
    hx, hy = 300, 244
    s.append(poly([(hx - 36, hy - 34), (hx - 108, hy - 114), (hx - 14, hy - 56)], fill="white", sw=3.8))
    s.append(poly([(hx + 36, hy - 34), (hx + 108, hy - 114), (hx + 14, hy - 56)], fill="white", sw=3.8))
    s.append(oval(hx, hy, 78, 66, fill="white", sw=4.0))
    # Bold V-shaped furrowed brow ridge giving fierce wise expression!
    s.append(oval(hx - 28, hy, 22, 22, fill="white", sw=3.4))
    s.append(oval(hx + 28, hy, 22, 22, fill="white", sw=3.4))
    s.append(oval(hx - 28, hy, 9, 9, fill="white", sw=2.4))
    s.append(oval(hx + 28, hy, 9, 9, fill="white", sw=2.4))
    s.append(poly([(hx - 62, hy - 26), (hx, hy + 4), (hx + 62, hy - 26), (hx, hy - 12)], fill="white", sw=3.0))
    s.append(poly([(hx - 14, hy + 14), (hx + 14, hy + 14), (hx, hy + 44)], fill="white", sw=3.2))
    return s


def draw_45_spiky_hedgehog_in_mushroom_patch():
    """Adorable spiky woodland hedgehog sniffing a big spotted forest toadstool surrounded by fallen leaves & acorns."""
    s = page_frame("double")
    # Overarching woodland oak canopy branch & sun in upper third for balanced full-page composition
    s.append(oval(446, 152, 46, 46, fill="white", sw=2.8))
    s.append(ribbon([(50, 174), (192, 156), (326, 198)], [24, 18, 12], fill="white", sw=3.4))
    for lx, ly, ang in ((114, 126, -24), (206, 118, 18), (288, 152, -14), (168, 212, 34), (354, 232, -32)):
        _leaf(s, lx, ly, 46, 20, ang, sw=2.4)
    # Fluttering woodland butterfly hovering above mushroom patch
    s.append(rot_oval(326, 306, 24, 16, -28, fill="white", sw=2.4))
    s.append(rot_oval(364, 306, 24, 16, 28, fill="white", sw=2.4))
    s.append(rot_oval(332, 326, 16, 12, 24, fill="white", sw=2.2))
    s.append(rot_oval(358, 326, 16, 12, -24, fill="white", sw=2.2))
    s.append(oval(345, 316, 6, 20, fill="white", sw=2.4))
    # Rolling mossy forest floor & cozy woodland background
    s.append(poly([(50, 594), (212, 566), (404, 578), (550, 560), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Towering spotted fairy toadstools rising on right & far left of patch
    _mushroom(s, 456, 616, cap_rx=84, cap_ry=66, stem_h=196, sw=3.6)
    _mushroom(s, 376, 636, cap_rx=54, cap_ry=42, stem_h=108, sw=3.2)
    _mushroom(s, 114, 616, cap_rx=58, cap_ry=46, stem_h=126, sw=3.2)
    # Adorable round spiky hedgehog walking right to sniff the toadstool!
    hx, hy = 236, 514
    # Multi-layered sunburst spiky quill coat dome!
    quill_pts = []
    for k in range(25):
        ang = math.radians(175 + k * (205 / 24.0))
        rad = (128 if k % 2 == 0 else 98)
        quill_pts.append(_clamp_pt(hx - 12 + math.cos(ang) * rad, hy + math.sin(ang) * (rad * 0.88)))
    quill_pts.extend([(hx + 86, hy + 56), (hx - 108, hy + 56)])
    s.append(poly(quill_pts, fill="white", sw=3.8))
    # Inner textured quill rows for crisp detail
    for r_row in (82, 56):
        s.append(arc(hx - 14, hy + 8, r_row, r_row * 0.80, 195, 345, sw=2.2))
    # Soft snout & cheek face peeking cheerfully out right side of quills
    face = [(hx + 54, hy - 34), (hx + 114, hy + 4), (hx + 146, hy + 26), (hx + 114, hy + 58), (hx + 46, hy + 58)]
    s.append(poly(face, fill="white", sw=3.8))
    s.append(oval(hx + 148, hy + 24, 12, 10, fill="white", sw=2.8))
    s.append(oval(hx + 64, hy - 14, 16, 18, fill="white", sw=3.0))
    _eye(s, hx + 96, hy + 10, r=7.5)
    s.append(arc(hx + 112, hy + 38, 18, 10, 10, 165, sw=2.4))
    # Four tiny trotting hedgehog feet
    for fx in (144, 186, 256, 298):
        s.append(oval(fx, 578, 18, 12, fill="white", sw=3.0))
    # Fallen autumn leaves & cute apple/leaf riding on hedgehog's quills!
    _leaf(s, 214, 386, 36, 16, -24, sw=2.4)
    _leaf(s, 174, 678, 46, 20, 14, sw=2.4)
    _leaf(s, 336, 694, 48, 20, -18, sw=2.4)
    return s


def draw_46_busy_beaver_at_timber_stream_dam():
    """Cheerful buck-toothed woodland beaver with a cross-hatched paddle tail building a woven log dam across a forest stream."""
    s = page_frame("scroll")
    # Evergreen forest bank & clear woodland stream behind dam
    _pine_tree(s, 104, 444, h=184, w=88, sw=2.8)
    _pine_tree(s, 496, 444, h=184, w=88, sw=2.8)
    s.append(poly([(50, 444), (550, 444), (550, 744), (50, 744)], fill="white", sw=3.4))
    # Crisscrossing stacked timber log beaver dam spanning the stream!
    dam_logs = [
        (64, 526, 536, 536, 26),
        (56, 566, 544, 558, 28),
        (74, 606, 526, 616, 26),
        (68, 646, 534, 636, 26),
    ]
    for x1, y1, x2, y2, w in dam_logs:
        s.append(ribbon([(x1, y1), ((x1 + x2) * 0.5, (y1 + y2) * 0.5 + 8), (x2, y2)], [w, w, w], fill="white", sw=3.4))
    # Diagonal interlaced dam sticks
    for dx in (134, 244, 366, 466):
        s.append(line(dx, 512, dx + 38, 654, sw=3.2))
    # ICONIC flat oval cross-hatched scaly beaver paddle tail sweeping behind on left!
    s.append(rot_oval(146, 496, 86, 36, -14, fill="white", sw=3.8))
    for k in range(-3, 4):
        s.append(line(146 + k * 20, 468, 146 + k * 20 - 16, 524, sw=1.8))
        s.append(line(146 + k * 20 - 16, 468, 146 + k * 20 + 14, 524, sw=1.8))
    # Plump sturdy beaver body sitting atop its log dam chewing a fresh birch branch!
    s.append(oval(294, 444, 108, 96, fill="white", sw=4.0))
    # Cute paw holding a gnawed wooden birch stick diagonally
    s.append(ribbon([(312, 466), (414, 424), (496, 386)], [18, 16, 14], fill="white", sw=3.4))
    _leaf(s, 504, 368, 26, 12, -32, sw=2.2)
    s.append(oval(346, 456, 24, 16, fill="white", sw=3.2))
    s.append(oval(396, 434, 22, 16, fill="white", sw=3.2))
    # Round smiling beaver head with tiny ears, big button nose & TWO iconic buck teeth!
    hx, hy = 312, 316
    s.append(oval(hx - 44, hy - 42, 16, 16, fill="white", sw=3.2))
    s.append(oval(hx + 44, hy - 42, 16, 16, fill="white", sw=3.2))
    s.append(oval(hx, hy, 64, 56, fill="white", sw=4.0))
    s.append(oval(hx - 18, hy + 18, 20, 16, fill="white", sw=2.6))
    s.append(oval(hx + 18, hy + 18, 20, 16, fill="white", sw=2.6))
    s.append(oval(hx, hy + 6, 15, 11, fill="white", sw=2.8))
    # Iconic large beaver chisel buck teeth!
    s.append(rrect(hx - 14, hy + 28, 14, 24, 3, fill="white", sw=2.8))
    s.append(rrect(hx, hy + 28, 14, 24, 3, fill="white", sw=2.8))
    _eye(s, hx - 22, hy - 12, r=7.5)
    _eye(s, hx + 22, hy - 12, r=7.5)
    # Bubbling stream ripples below the log dam
    for wy in (694, 722):
        s.extend(open_curve([(76, wy), (196, wy - 12), (336, wy + 12), (514, wy - 10)], sw=2.4))
    return s


def draw_47_timber_wolf_under_harvest_moon():
    """Noble grey timber wolf howling skyward from a mossy forest outcrop beneath a giant glowing harvest moon."""
    s = page_frame("medallion")
    # Giant luminous Harvest Moon filling upper background behind wolf's howling silhouette!
    s.append(oval(300, 244, 152, 152, fill="white", sw=3.2))
    # Subtle lunar craters & starry night sparkles
    s.append(oval(244, 206, 22, 18, fill="white", sw=1.8))
    s.append(oval(364, 256, 28, 24, fill="white", sw=1.8))
    s.append(oval(336, 168, 16, 14, fill="white", sw=1.8))
    # Silhouette evergreen pine forest flanking bottom of medallion
    _pine_tree(s, 118, 624, h=174, w=82, sw=2.8)
    _pine_tree(s, 482, 624, h=174, w=82, sw=2.8)
    # Rocky forest cliff outcrop at bottom center
    s.append(poly([(104, 678), (196, 566), (404, 566), (496, 678)], fill="white", sw=4.0))
    # Bushy wolf tail sweeping down behind seated haunches
    s.append(ribbon([(206, 548), (144, 588), (124, 636)], [24, 28, 20], fill="white", sw=3.4))
    # Seated proud howling timber wolf torso & upright forelegs
    s.append(rot_oval(256, 488, 72, 108, -14, fill="white", sw=4.0))
    s.append(rrect(284, 466, 30, 118, 10, fill="white", sw=3.6))
    s.append(rrect(322, 474, 28, 114, 10, fill="white", sw=3.4))
    # Shaggy wolf shoulder ruff
    cloud_puff(s, 294, 412, 108, 66, sw=3.2)
    # Dramatic upward-tilted howling wolf head & muzzle pointed right at the harvest moon!
    s.append(ribbon([(294, 404), (308, 336), (326, 286)], [46, 36, 28], fill="white", sw=3.8))
    # Swept-back pointed wolf ears & raised howling snout
    s.append(poly([(284, 296), (254, 246), (308, 276)], fill="white", sw=3.4))
    s.append(poly([(298, 284), (274, 232), (324, 266)], fill="white", sw=3.2))
    s.append(rot_oval(338, 264, 54, 26, -54, fill="white", sw=4.0))
    # Open howling wolf jaw & closed serene howling eye!
    s.append(rot_oval(364, 286, 32, 12, -32, fill="white", sw=3.4))
    s.append(arc(322, 286, 12, 7, 195, 345, sw=2.6))
    s.append(oval(366, 218, 8, 7, fill="white", sw=2.4))
    return s


def draw_48_acorn_squirrel_on_woodland_branch():
    """Cheerful bushy-tailed autumn squirrel sitting on a leafy oak branch nibbling a plump acorn."""
    s = page_frame("double")
    # Sweeping mossy oak bough crossing lower-middle with lush oak leaves
    s.append(ribbon([(50, 608), (244, 566), (424, 578), (550, 536)], [34, 30, 26, 22], fill="white", sw=4.0))
    for lx, ly, ang in ((114, 144, 34), (192, 108, 56), (484, 152, -32), (456, 654, 24), (144, 676, -24)):
        _leaf(s, lx, ly, 62, 26, ang, sw=2.6)
    # ENORMOUS S-curved fluffy plume squirrel tail rising dramatically behind on left!
    tail = [
        (224, 544), (134, 514), (86, 404), (104, 266), (174, 198),
        (244, 224), (236, 312), (176, 366), (196, 466), (254, 496),
    ]
    s.append(smooth_poly(tail, fill="white", sw=4.0))
    # Flowing fur curl accent inside tail
    s.extend(open_curve([(146, 456), (132, 344), (174, 256)], sw=2.2))
    # Seated round squirrel torso & cream belly
    s.append(rot_oval(300, 474, 82, 102, 12, fill="white", sw=4.0))
    s.append(rot_oval(336, 486, 46, 74, 10, fill="white", sw=2.4))
    # Bent strong hind leg resting on oak branch
    s.append(rot_oval(276, 548, 54, 28, -8, fill="white", sw=3.6))
    s.append(oval(324, 566, 26, 12, fill="white", sw=3.2))
    # Expressive squirrel head facing right with tufted ears & bright sparkly eye
    hx, hy = 336, 326
    s.append(poly([(hx - 32, hy - 34), (hx - 44, hy - 86), (hx - 6, hy - 48)], fill="white", sw=3.4))
    s.append(poly([(hx - 6, hy - 46), (hx + 16, hy - 88), (hx + 28, hy - 38)], fill="white", sw=3.4))
    s.append(rot_oval(hx + 8, hy, 56, 48, 8, fill="white", sw=4.0))
    s.append(oval(hx + 62, hy + 4, 10, 8, fill="white", sw=2.8))
    _eye(s, hx + 22, hy - 8, r=8.5)
    # Little front paws clutching a GIANT cross-hatched oak acorn right in front of its nose!
    s.append(rot_oval(376, 412, 34, 16, -12, fill="white", sw=3.2))
    # Giant prized acorn
    ax, ay = 424, 404
    s.append(rot_oval(ax, ay + 12, 32, 38, -14, fill="white", sw=3.6))
    s.append(rot_oval(ax - 6, ay - 22, 38, 20, -14, fill="white", sw=3.6))
    s.append(line(ax - 10, ay - 40, ax - 16, ay - 62, sw=3.2))
    for dx in (-18, 0, 18):
        s.append(line(ax - 6 + dx, ay - 36, ax - 2 + dx, ay - 8, sw=1.8))
    return s


def draw_49_wild_boar_on_forest_fern_trail():
    """Bristled woodland wild boar with curved tusks and shaggy shoulder mane trotting down a fern-lined forest trail."""
    s = page_frame("corners")
    # Tall woodland tree trunks & winding fern-bordered forest path
    s.append(rrect(68, 68, 44, 444, 6, fill="white", sw=2.8))
    s.append(rrect(488, 68, 44, 444, 6, fill="white", sw=2.8))
    s.append(poly([(50, 566), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Winding forest trail ribbon receding into woods
    s.append(poly([(256, 486), (344, 486), (484, 744), (116, 744)], fill="white", sw=2.6))
    # Wild boar curly little rope tail on left
    s.append(arc(114, 456, 24, 24, 30, 310, sw=3.2))
    # Four sturdy trotting boar legs with cloven woodland hooves
    for lx, rx in ((156, 188), (204, 236), (318, 350), (366, 398)):
        s.append(poly([(lx, 502), (rx, 502), (rx - 4, 636), (lx + 4, 636)], fill="white", sw=3.4))
        s.append(rrect(lx + 1, 628, 28, 16, 4, fill="white", sw=2.8))
    # Heavy high-shouldered wedge-shaped European wild boar torso with bristled ridge mane!
    boar_body = [
        (124, 466), (176, 386), (288, 344), (394, 366), (434, 456),
        (396, 536), (254, 548), (144, 526),
    ]
    s.append(poly(boar_body, fill="white", sw=4.0))
    # Spiky coarse ridge bristles along boar's neck & spine
    for k in range(8):
        bx = 166 + k * 32
        by = 396 - int(math.sin(k * 0.45) * 44)
        s.append(poly([(bx - 10, by + 10), (bx, by - 22), (bx + 12, by + 10)], fill="white", sw=2.6))
    # Long sloping tapered wild boar wedge snout & upward lower tusks!
    head = [(376, 378), (446, 404), (512, 466), (496, 514), (414, 514), (366, 476)]
    s.append(poly(head, fill="white", sw=4.0))
    s.append(rot_oval(508, 490, 14, 24, 22, fill="white", sw=3.4))
    # Sharp curved white boar tusks protruding upward from lower jaw
    s.append(poly([(454, 506), (492, 466), (476, 512)], fill="white", sw=3.0))
    # Fuzzy upright boar ears & focused woodland eye
    s.append(poly([(384, 384), (366, 326), (412, 368)], fill="white", sw=3.2))
    s.append(poly([(404, 384), (402, 332), (434, 378)], fill="white", sw=3.0))
    _eye(s, 424, 434, r=7)
    # Lush woodland ferns framing both sides of the trail
    for fx, fy, ang in ((104, 678, -36), (168, 706, -12), (434, 706, 12), (496, 678, 36)):
        _leaf(s, fx, fy, 64, 24, ang, sw=2.6)
    return s


def draw_50_striped_badger_by_woodland_burrow():
    """Iconic black-and-white striped European badger emerging warmly beside a cozy tree-root woodland sett burrow."""
    s = page_frame("double")
    # Massive ancient woodland tree roots forming an arched underground badger sett tunnel on left!
    s.append(poly([(50, 96), (266, 96), (244, 326), (344, 556), (50, 556)], fill="white", sw=3.8))
    s.append(poly([(50, 548), (550, 548), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Cozy arched underground burrow sett doorway nestled under tree roots
    s.append(oval(156, 556, 78, 96, fill="white", sw=3.8))
    s.append(oval(156, 574, 54, 74, fill="white", sw=2.6))
    # Low-slung sturdy stocky woodland badger walking right from its burrow!
    # Digging clawed badger legs
    for lx, rx in ((224, 266), (344, 386)):
        s.append(rrect(lx, 514, 42, 92, 12, fill="white", sw=3.6))
        for cx in (lx + 10, lx + 21, lx + 32):
            s.append(line(cx, 604, cx + 4, 622, sw=2.6))
    # Low broad oval badger body & short bushy tail
    s.append(oval(186, 514, 26, 18, fill="white", sw=3.2))
    s.append(rot_oval(304, 488, 124, 74, 4, fill="white", sw=4.0))
    # ICONIC bold wedge-shaped striped badger head facing viewer-right!
    hx, hy = 434, 456
    s.append(oval(hx - 24, hy - 48, 16, 16, fill="white", sw=3.2))
    s.append(oval(hx + 24, hy - 48, 16, 16, fill="white", sw=3.2))
    head_pts = [
        (hx - 62, hy - 22), (hx, hy - 54), (hx + 62, hy - 22),
        (hx + 46, hy + 34), (hx, hy + 56), (hx - 46, hy + 34),
    ]
    s.append(poly(head_pts, fill="white", sw=4.0))
    # Signature twin bold vertical dark stripes running over both eyes (super fun crisp color-fill regions!)
    s.append(poly([(hx - 38, hy - 42), (hx - 14, hy - 50), (hx - 14, hy + 42), (hx - 36, hy + 34)], fill="white", sw=3.0))
    s.append(poly([(hx + 14, hy - 50), (hx + 38, hy - 42), (hx + 36, hy + 34), (hx + 14, hy + 42)], fill="white", sw=3.0))
    _eye(s, hx - 26, hy - 8, r=7)
    _eye(s, hx + 26, hy - 8, r=7)
    s.append(oval(hx, hy + 46, 14, 10, fill="white", sw=2.8))
    # Woodland ferns, mushrooms & bright wildflower meadow in upper-right clearing
    _pine_tree(s, 466, 404, h=224, w=108, sw=2.8)
    _mushroom(s, 484, 686, cap_rx=38, cap_ry=28, stem_h=44, sw=2.8)
    for gx in (104, 244, 386):
        _grass_tuft(s, gx, 696, h=30)
    return s


PART_1B_ITEMS = [
    ("Mountain Marmot on Sunny Boulder", "Alpine Peaks", draw_26_mountain_marmot_on_sunny_boulder),
    ("Mountain Cougar on Canyon Ridge", "Alpine Peaks", draw_27_mountain_cougar_on_canyon_ridge),
    ("Bighorn Sheep on Rocky Summit", "Alpine Peaks", draw_28_bighorn_sheep_on_rocky_summit),
    ("Andean Condor Above Cloud Valley", "Alpine Peaks", draw_29_andean_condor_above_cloud_valley),
    ("Shaggy Himalayan Yak Pass", "Alpine Peaks", draw_30_shaggy_himalayan_yak_pass),
    ("Polar Bear on Arctic Ice Floe", "Polar Tundra", draw_31_polar_bear_on_arctic_ice_floe),
    ("Emperor Penguin on Glacier Shelf", "Polar Tundra", draw_32_emperor_penguin_on_glacier_shelf),
    ("Arctic Fox Under Northern Lights", "Polar Tundra", draw_33_arctic_fox_under_northern_lights),
    ("Snowy Owl on Frozen Branch", "Polar Tundra", draw_34_snowy_owl_on_frozen_branch),
    ("Tusked Walrus on Iceberg Shore", "Polar Tundra", draw_35_tusked_walrus_on_iceberg_shore),
    ("Arctic Caribou Across Tundra", "Polar Tundra", draw_36_arctic_caribou_across_tundra),
    ("Tundra Musk Ox in Winter Wind", "Polar Tundra", draw_37_tundra_musk_ox_in_winter_wind),
    ("Harp Seal Pup on Snow Drift", "Polar Tundra", draw_38_harp_seal_pup_on_snow_drift),
    ("Beluga Whale Beneath Ice Arch", "Polar Tundra", draw_39_beluga_whale_beneath_ice_arch),
    ("Arctic Puffin on Frozen Sea Stack", "Polar Tundra", draw_40_arctic_puffin_on_frozen_sea_stack),
    ("Red Fox by Mossy Hollow Log", "Woodland Forest", draw_41_red_fox_by_mossy_hollow_log),
    ("Forest Stag in Sunlit Glade", "Woodland Forest", draw_42_forest_stag_in_sunlit_glade),
    ("Masked Raccoon by Forest Tree", "Woodland Forest", draw_43_masked_raccoon_by_forest_tree),
    ("Great Horned Owl in Oak Canopy", "Woodland Forest", draw_44_great_horned_owl_in_oak_canopy),
    ("Spiky Hedgehog in Mushroom Patch", "Woodland Forest", draw_45_spiky_hedgehog_in_mushroom_patch),
    ("Busy Beaver at Timber Stream Dam", "Woodland Forest", draw_46_busy_beaver_at_timber_stream_dam),
    ("Timber Wolf Under Harvest Moon", "Woodland Forest", draw_47_timber_wolf_under_harvest_moon),
    ("Acorn Squirrel on Woodland Branch", "Woodland Forest", draw_48_acorn_squirrel_on_woodland_branch),
    ("Wild Boar on Forest Fern Trail", "Woodland Forest", draw_49_wild_boar_on_forest_fern_trail),
    ("Striped Badger by Woodland Burrow", "Woodland Forest", draw_50_striped_badger_by_woodland_burrow),
]
