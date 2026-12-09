#!/usr/bin/env python3
"""
Bundle 18 (Hard: Mythical Creatures & Legends) — Part 5 of 5 (Drawings 81–100).

20 genuinely bespoke, hand-crafted monochrome vector illustrations:
  - 81–90: Underworld & Elemental Titans
  - 91–100: Mythic Realms & Relics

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


def _rune_diamond(s, cx, cy, r=14, sw=2.2):
    """Small diamond-framed arcane rune glyph."""
    s.append(poly(reg_poly(cx, cy, r, 4, 0), fill="white", sw=sw))
    s.append(line(cx, cy - r * 0.55, cx, cy + r * 0.55, sw=max(1.8, sw - 0.4)))
    s.append(line(cx - r * 0.4, cy - r * 0.15, cx + r * 0.4, cy + r * 0.15, sw=max(1.8, sw - 0.4)))


def _leaf_canopy(s, cx, cy, rx=56, ry=34, sw=2.8):
    """Scalloped canopy foliage dome."""
    s.append(smooth_poly([
        (cx - rx, cy + ry * 0.35),
        (cx - rx * 1.04, cy - ry * 0.25),
        (cx - rx * 0.58, cy - ry * 0.85),
        (cx, cy - ry),
        (cx + rx * 0.58, cy - ry * 0.85),
        (cx + rx * 1.04, cy - ry * 0.25),
        (cx + rx, cy + ry * 0.35),
    ], fill="white", sw=sw))
    s.append(arc(cx - rx * 0.35, cy - ry * 0.1, rx * 0.26, ry * 0.28, 190, 160, sw=max(2.0, sw - 0.6)))
    s.append(arc(cx + rx * 0.35, cy - ry * 0.1, rx * 0.26, ry * 0.28, 190, 160, sw=max(2.0, sw - 0.6)))


# =============================================================================
# 81–90: UNDERWORLD & ELEMENTAL TITANS
# =============================================================================

def draw_81_three_headed_cerberus():
    """81. Three-Headed Cerberus — guardian underworld hound before arched temple gate."""
    s = []
    page_frame(s, "arch")

    # Underworld stone archway pillars & twin iron braziers
    for px in (96, 504):
        s.append(rrect(px - 24, 210, 48, 510, 6, fill="white", sw=3.2))
        for ry in range(250, 700, 62):
            s.append(line(px - 24, ry, px + 24, ry, sw=2.2))
        # Brazier bowl + flame on pillar top
        s.append(poly([(px - 34, 186), (px + 34, 186), (px + 22, 210), (px - 22, 210)], fill="white", sw=3.0))
        flame_plume(s, px, 186, px, 108, width=22, sw=2.8)
        flame_plume(s, px - 14, 186, px - 24, 134, width=11, sw=2.2)
        flame_plume(s, px + 14, 186, px + 24, 134, width=11, sw=2.2)

    # Arched iron gate bars behind Cerberus
    for gx in range(158, 444, 46):
        s.append(line(gx, 148, gx, 640, sw=2.4))
    s.append(arc(300, 224, 174, 114, 180, 180, sw=3.4))

    # Stepped temple plinth floor
    s.append(rrect(64, 676, 472, 46, 8, fill="white", sw=3.6))
    s.append(rrect(94, 646, 412, 34, 6, fill="white", sw=3.2))

    # Whip-like serpentine tail curling right
    s.append(ribbon([(384, 594), (454, 578), (476, 514), (446, 456)], [16, 12, 9, 5], fill="white", sw=3.2))
    s.append(poly([(446, 456), (432, 434), (464, 438)], fill="white", sw=2.6))

    # Broad muscular seated hound body & haunches
    s.append(smooth_poly([
        (178, 410), (422, 410), (438, 578), (398, 650), (202, 650), (162, 578)
    ], fill="white", sw=4.0))
    # Chest armor-fur ruff
    s.append(smooth_poly([
        (216, 424), (384, 424), (356, 518), (300, 548), (244, 518)
    ], fill="white", sw=3.2))
    # Muscular front legs & clawed guardian paws
    for side in (-1, 1):
        lx = 300 + side * 66
        s.append(ribbon([(lx, 468), (lx + side * 8, 566), (lx + side * 12, 646)], [28, 22, 20], fill="white", sw=3.6))
        s.append(oval(lx + side * 12, 652, 32, 16, fill="white", sw=3.4))
        for k in (-14, 0, 14):
            s.append(line(lx + side * 12 + k, 642, lx + side * 12 + k, 666, sw=2.4))

    # Spiked triple iron collar band across shoulders
    s.append(smooth_poly([
        (172, 384), (300, 412), (428, 384), (422, 422), (300, 448), (178, 422)
    ], fill="white", sw=3.6))
    for sx, sy in ((210, 418), (254, 432), (300, 438), (346, 432), (390, 418)):
        s.append(poly([(sx - 9, sy - 6), (sx + 9, sy - 6), (sx, sy + 20)], fill="white", sw=2.6))

    # THREE DISTINCT HOUND HEADS
    def hound_head(cx, cy, tilt_x=0, scale=1.0):
        # Neck column
        s.append(ribbon([(300 + tilt_x * 68, 398), (cx, cy + 44 * scale)], [34 * scale, 26 * scale], fill="white", sw=3.4))
        # Pointed jackal/mastiff ears
        for es in (-1, 1):
            s.append(poly([
                (cx + es * 26 * scale, cy - 34 * scale),
                (cx + es * 56 * scale, cy - 92 * scale),
                (cx + es * 54 * scale, cy - 16 * scale),
            ], fill="white", sw=3.2))
            s.append(poly([
                (cx + es * 32 * scale, cy - 36 * scale),
                (cx + es * 48 * scale, cy - 72 * scale),
                (cx + es * 48 * scale, cy - 26 * scale),
            ], fill="white", sw=2.0))
        # Cranium + cheek ruff
        s.append(smooth_poly([
            (cx - 52 * scale, cy - 26 * scale),
            (cx, cy - 58 * scale),
            (cx + 52 * scale, cy - 26 * scale),
            (cx + 60 * scale, cy + 18 * scale),
            (cx + 32 * scale, cy + 54 * scale),
            (cx - 32 * scale, cy + 54 * scale),
            (cx - 60 * scale, cy + 18 * scale),
        ], fill="white", sw=3.6))
        # Snarling muzzle + nose + fangs
        s.append(smooth_poly([
            (cx - 28 * scale, cy + 6 * scale),
            (cx + 28 * scale, cy + 6 * scale),
            (cx + 36 * scale, cy + 44 * scale),
            (cx, cy + 64 * scale),
            (cx - 36 * scale, cy + 44 * scale),
        ], fill="white", sw=3.2))
        s.append(poly([
            (cx - 14 * scale, cy + 16 * scale),
            (cx + 14 * scale, cy + 16 * scale),
            (cx, cy + 32 * scale),
        ], fill="white", sw=2.6))
        # Open snarling jaw + 4 fangs
        s.append(smooth_poly([
            (cx - 24 * scale, cy + 38 * scale),
            (cx + 24 * scale, cy + 38 * scale),
            (cx + 18 * scale, cy + 56 * scale),
            (cx - 18 * scale, cy + 56 * scale),
        ], fill="white", sw=2.6))
        for fx in (-16, -6, 6, 16):
            s.append(poly([
                (cx + fx * scale - 4, cy + 38 * scale),
                (cx + fx * scale + 4, cy + 38 * scale),
                (cx + fx * scale, cy + 52 * scale),
            ], fill="white", sw=2.0))
        # Fierce eyes + furrowed brows
        mythic_eye(s, cx - 22 * scale, cy - 10 * scale, 13 * scale, 7 * scale, dir_x=1, sw=2.6)
        mythic_eye(s, cx + 22 * scale, cy - 10 * scale, 13 * scale, 7 * scale, dir_x=-1, sw=2.6)
        s.append(line(cx - 34 * scale, cy - 24 * scale, cx - 8 * scale, cy - 16 * scale, sw=2.8))
        s.append(line(cx + 34 * scale, cy - 24 * scale, cx + 8 * scale, cy - 16 * scale, sw=2.8))

    # Left & right angled heads behind center alpha head
    hound_head(164, 304, tilt_x=-1, scale=0.84)
    hound_head(436, 304, tilt_x=1, scale=0.84)
    hound_head(300, 242, tilt_x=0, scale=0.98)
    return s


def draw_82_serpent_crowned_medusa():
    """82. Serpent-Crowned Medusa — classical bust framed by 8 writhing vipers & Greek pediment."""
    s = []
    page_frame(s, "double")

    # Classical temple pediment & meander cornice
    s.append(poly([(64, 136), (300, 62), (536, 136)], fill="white", sw=3.6))
    s.append(poly([(106, 126), (300, 78), (494, 126)], fill="white", sw=2.4))
    s.append(oval(300, 108, 16, 16, fill="white", sw=2.4))
    s.append(rrect(64, 136, 472, 20, 4, fill="white", sw=3.0))
    # Fluted background columns
    for cx in (92, 508):
        s.append(rrect(cx - 22, 156, 44, 520, 4, fill="white", sw=3.0))
        s.append(line(cx - 8, 160, cx - 8, 672, sw=2.0))
        s.append(line(cx + 8, 160, cx + 8, 672, sw=2.0))

    # 8 Radiant Writhing Viper Snakes curving symmetrically from Medusa's crown
    viper_paths = [
        # Outer upper pair
        ([(254, 294), (192, 236), (138, 250), (118, 198)], -1),
        ([(346, 294), (408, 236), (462, 250), (482, 198)], 1),
        # Crown top pair
        ([(278, 272), (242, 202), (266, 156), (222, 166)], -1),
        ([(322, 272), (358, 202), (334, 156), (378, 166)], 1),
        # Mid-lateral swooping pair
        ([(224, 342), (146, 330), (124, 384), (156, 424)], -1),
        ([(376, 342), (454, 330), (476, 384), (444, 424)], 1),
        # Lower shoulder-framing pair
        ([(226, 408), (156, 456), (126, 512), (166, 542)], -1),
        ([(374, 408), (444, 456), (474, 512), (434, 542)], 1),
    ]
    for path, side in viper_paths:
        s.append(ribbon(path, [16, 13, 10, 7], fill="white", sw=3.0))
        hx, hy = path[-1]
        # Viper diamond head + eye + forked tongue
        s.append(rot_oval(hx, hy, 18, 11, 20 if side > 0 else 160, fill="white", sw=2.8))
        s.append(oval(hx + side * 4, hy - 3, 3.2, 3.2, fill="#111111", sw=0))
        s.append(line(hx + side * 14, hy + 4, hx + side * 26, hy + 10, sw=2.0))
        s.append(line(hx + side * 26, hy + 10, hx + side * 32, hy + 5, sw=1.8))
        s.append(line(hx + side * 26, hy + 10, hx + side * 31, hy + 16, sw=1.8))

    # Classical draped bust shoulders & Gorgon scale collar
    s.append(smooth_poly([
        (134, 686), (168, 566), (254, 534), (346, 534), (432, 566), (466, 686)
    ], fill="white", sw=3.8))
    # Armored gorgoneion collar & central brooch
    s.append(smooth_poly([
        (206, 554), (300, 614), (394, 554), (376, 620), (300, 666), (224, 620)
    ], fill="white", sw=3.2))
    faceted_gem(s, 300, 608, 20, 26, sw=2.8)
    # Draped fabric folds
    s.extend(open_curve([(184, 594), (218, 636), (226, 684)], sw=2.4))
    s.extend(open_curve([(416, 594), (382, 636), (374, 684)], sw=2.4))

    # Sculpted neck + collar band
    s.append(smooth_poly([(264, 474), (336, 474), (348, 548), (252, 548)], fill="white", sw=3.4))
    s.append(rrect(256, 522, 88, 20, 8, fill="white", sw=2.8))

    # Classical oval face + ornate golden diadem headband
    s.append(smooth_poly([
        (224, 330), (254, 276), (346, 276), (376, 330),
        (372, 418), (338, 480), (300, 496), (262, 480), (228, 418)
    ], fill="white", sw=4.0))
    # Diadem crown band across brow
    s.append(smooth_poly([
        (222, 326), (300, 294), (378, 326), (372, 348), (300, 320), (228, 348)
    ], fill="white", sw=3.2))
    s.append(poly(reg_poly(300, 308, 12, 4, 0), fill="white", sw=2.4))

    # Regal eyes, arched brows, straight Greek nose, sculpted lips
    s.extend(open_curve([(240, 366), (266, 354), (288, 364)], sw=2.8))
    s.extend(open_curve([(360, 366), (334, 354), (312, 364)], sw=2.8))
    mythic_eye(s, 266, 384, 19, 10, dir_x=1, sw=2.8)
    mythic_eye(s, 334, 384, 19, 10, dir_x=-1, sw=2.8)
    s.extend(open_curve([(300, 376), (294, 424), (308, 428)], sw=2.6))
    s.append(smooth_poly([
        (274, 452), (292, 444), (300, 448), (308, 444), (326, 452), (300, 468)
    ], fill="white", sw=2.8))

    # Pedestal base with Greek geometric fret blocks
    s.append(rrect(64, 676, 472, 54, 6, fill="white", sw=3.6))
    for bx in range(88, 512, 44):
        s.append(rrect(bx, 688, 28, 28, 4, fill="white", sw=2.2))
        s.append(rrect(bx + 8, 696, 12, 12, 2, fill="white", sw=1.8))
    return s


def draw_83_one_eyed_forge_cyclops():
    """83. One-Eyed Forge Cyclops — titan blacksmith hoisting rune hammer over thunderbolt anvil."""
    s = []
    page_frame(s, "corners")

    # Hanging forge chains & glowing ember sparks at top left/right
    for cx in (110, 490):
        for cy in range(62, 174, 24):
            s.append(oval(cx, cy, 8, 13, fill="white", sw=2.4))
    for sx, sy, sr in ((174, 118, 14), (424, 136, 16), (484, 262, 12), (112, 324, 11)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 4, 0), fill="white", sw=2.2))

    # Massive Cyclops torso & leather blacksmith apron
    s.append(smooth_poly([
        (162, 310), (438, 310), (456, 512), (412, 622), (188, 622), (144, 512)
    ], fill="white", sw=4.2))
    # Heavy studded leather apron & cross-strap
    s.append(smooth_poly([
        (216, 376), (384, 376), (404, 612), (196, 612)
    ], fill="white", sw=3.4))
    s.append(poly([(188, 314), (222, 314), (376, 474), (344, 494)], fill="white", sw=2.8))
    # Belt with rune buckle
    s.append(rrect(182, 488, 236, 34, 8, fill="white", sw=3.4))
    s.append(rrect(274, 482, 52, 46, 8, fill="white", sw=3.2))
    _rune_diamond(s, 300, 505, 13, sw=2.2)

    # Raised right arm wielding colossal runic war hammer
    s.append(ribbon([(396, 340), (476, 286), (452, 198)], [38, 30, 24], fill="white", sw=3.8))
    # Hammer shaft
    s.append(ribbon([(388, 248), (476, 164)], [11, 11], fill="white", sw=3.4))
    # Massive chamfered forge hammer head
    s.append(poly([
        (370, 92), (464, 186), (420, 232), (326, 138)
    ], fill="white", sw=4.0))
    s.append(line(354, 118, 434, 198, sw=2.6))
    s.append(oval(452, 196, 24, 20, fill="white", sw=3.4))  # Gripping fist

    # Left muscular arm holding glowing tongs over anvil
    s.append(ribbon([(204, 346), (118, 412), (156, 502)], [36, 28, 22], fill="white", sw=3.8))
    s.append(oval(162, 506, 22, 18, fill="white", sw=3.2))

    # Horned Bronze Forge Helmet & Giant One-Eyed Head
    s.append(smooth_poly([
        (216, 204), (300, 144), (384, 204), (376, 314), (300, 354), (224, 314)
    ], fill="white", sw=4.0))
    # Horned Viking-forge helmet cap
    s.append(smooth_poly([
        (206, 212), (242, 134), (300, 118), (358, 134), (394, 212), (300, 198)
    ], fill="white", sw=3.8))
    s.append(ribbon([(214, 178), (166, 144), (152, 86)], [16, 11, 4], fill="white", sw=3.4))
    s.append(ribbon([(386, 178), (434, 144), (448, 86)], [16, 11, 4], fill="white", sw=3.4))
    # Single Dramatic Central Cyclops Eye!
    s.append(smooth_poly([(244, 214), (300, 198), (356, 214), (348, 228), (300, 214), (252, 228)], fill="white", sw=3.0))
    mythic_eye(s, 300, 244, 36, 20, dir_x=1, sw=3.6)
    s.append(oval(300, 244, 16, 16, fill="none", sw=2.2))

    # Braided Full Titan Beard
    s.append(smooth_poly([
        (222, 294), (300, 308), (378, 294), (388, 366), (344, 418), (300, 444), (256, 418), (212, 366)
    ], fill="white", sw=3.6))
    for bx in (266, 300, 334):
        s.extend(open_curve([(bx, 318), (bx - 6, 366), (bx, 418)], sw=2.4))
    # Mustache arch & broad nose
    s.append(smooth_poly([(284, 272), (316, 272), (324, 302), (276, 302)], fill="white", sw=3.0))
    s.append(smooth_poly([(244, 314), (300, 296), (356, 314), (336, 334), (300, 318), (264, 334)], fill="white", sw=3.0))

    # Heavy Blacksmith Anvil in Foreground with Jagged Thunderbolt Blade
    s.append(poly([
        (78, 566), (256, 566), (308, 594), (242, 622), (222, 676), (264, 718),
        (96, 718), (138, 676), (126, 616)
    ], fill="white", sw=4.0))
    s.append(line(126, 616, 242, 616, sw=2.6))
    # Forged Zeus lightning bolt resting on anvil
    s.append(poly([
        (114, 544), (216, 524), (192, 548), (276, 536), (206, 566), (222, 550), (134, 562)
    ], fill="white", sw=3.0))
    # Glowing fire hearth stones bottom right
    s.append(rrect(322, 646, 206, 72, 10, fill="white", sw=3.6))
    for fx, fh in ((366, 566), (424, 540), (482, 574)):
        flame_plume(s, fx, 646, fx, fh, width=22, sw=2.8)
    return s


def draw_84_desert_sandworm_colossus():
    """84. Desert Sandworm Colossus — colossal segmented armored dune worm erupting from sand."""
    s = []
    page_frame(s, "scroll")

    # Blazing twin desert suns & heat rays in sky
    s.append(oval(146, 134, 40, 40, fill="white", sw=3.2))
    s.append(oval(146, 134, 24, 24, fill="white", sw=2.2))
    s.append(oval(464, 152, 24, 24, fill="white", sw=2.8))
    for k in range(8):
        a = math.radians(k * 45)
        s.append(line(146 + math.cos(a) * 48, 134 + math.sin(a) * 48, 146 + math.cos(a) * 66, 134 + math.sin(a) * 66, sw=2.2))

    # Flanking ancient desert obelisks emerging from distant dunes
    for ox, oy, oh in ((102, 420, 154), (498, 434, 142)):
        s.append(poly([
            (ox, oy - oh), (ox + 22, oy - oh + 30), (ox + 28, oy), (ox - 28, oy), (ox - 22, oy - oh + 30)
        ], fill="white", sw=3.2))
        s.append(line(ox, oy - oh, ox, oy, sw=2.2))
        for ry in range(oy - oh + 52, oy - 16, 28):
            s.append(line(ox - 16, ry, ox + 16, ry, sw=2.0))

    # Background sweeping desert sand dunes (kept cleanly inside scroll border)
    s.append(poly(
        catmull_open([(48, 524), (176, 464), (344, 504), (552, 460)], steps=6) + [(552, 728), (48, 728)],
        fill="white", sw=3.4
    ))

    # Colossal S-curving segmented armored sandworm body rising from lower left to upper right
    body_pts = [
        (146, 684), (178, 578), (294, 520), (402, 466), (414, 356), (324, 266)
    ]
    s.append(ribbon(body_pts, [92, 86, 82, 78, 76, 84], fill="white", sw=4.4))

    # Overlapping armored carapace ring segments along worm spine
    seg_specs = [
        (170, 620, 88, 28, 22),
        (216, 560, 84, 26, -24),
        (294, 518, 82, 26, -28),
        (368, 474, 80, 26, -34),
        (410, 404, 78, 26, -78),
        (388, 330, 78, 26, 48),
    ]
    for sx, sy, rx, ry, ang in seg_specs:
        s.append(rot_oval(sx, sy, rx, ry, ang, fill="white", sw=3.2))
        s.append(rot_oval(sx, sy, rx * 0.65, ry * 0.45, ang, fill="white", sw=2.2))

    # Dorsal jagged armor crest spines along the upper-right bend
    for px, py, dx, dy in (
        (468, 434, 44, -10), (482, 372, 46, -18), (464, 306, 42, -32), (420, 244, 34, -38)
    ):
        s.append(poly([(px - 14, py + 12), (px + dx, py + dy), (px - 16, py - 18)], fill="white", sw=3.0))

    # Giant Circular Triple-Ringed Fanged Maw centered at (300, 246)
    mcx, mcy = 300, 246
    s.append(oval(mcx, mcy, 114, 114, fill="white", sw=4.4))
    s.append(oval(mcx, mcy, 92, 92, fill="white", sw=3.4))
    s.append(oval(mcx, mcy, 62, 62, fill="white", sw=3.0))
    s.append(oval(mcx, mcy, 30, 30, fill="white", sw=2.6))
    # Outer ring of 16 inward-pointing razor fangs
    for k in range(16):
        a = math.radians(k * 22.5)
        a1 = math.radians(k * 22.5 - 7)
        a2 = math.radians(k * 22.5 + 7)
        p1 = (mcx + math.cos(a1) * 92, mcy + math.sin(a1) * 92)
        p2 = (mcx + math.cos(a2) * 92, mcy + math.sin(a2) * 92)
        tip = (mcx + math.cos(a) * 60, mcy + math.sin(a) * 60)
        s.append(poly([p1, tip, p2], fill="white", sw=2.4))
    # Inner ring of 10 needle teeth
    for k in range(10):
        a = math.radians(k * 36 + 18)
        a1 = math.radians(k * 36 + 10)
        a2 = math.radians(k * 36 + 26)
        s.append(poly([
            (mcx + math.cos(a1) * 60, mcy + math.sin(a1) * 60),
            (mcx + math.cos(a) * 32, mcy + math.sin(a) * 32),
            (mcx + math.cos(a2) * 60, mcy + math.sin(a2) * 60),
        ], fill="white", sw=2.2))

    # Foreground erupting sand wave spray & tumbling desert rocks (strictly inside frame)
    s.append(poly(
        catmull_open([(48, 654), (122, 604), (198, 646), (282, 604), (376, 648), (470, 604), (552, 650)], steps=5)
        + [(552, 728), (48, 728)],
        fill="white", sw=3.6
    ))
    s.extend(open_curve([(84, 694), (214, 666), (344, 704), (492, 672)], sw=2.4))
    for rx, ry, rr in ((94, 578, 16), (484, 558, 18), (356, 616, 14)):
        s.append(poly(reg_poly(rx, ry, rr, 6, 15), fill="white", sw=2.4))
    return s


def draw_85_lava_magma_salamander():
    """85. Lava Magma Salamander — volcanic obsidian-plated lizard perched on hexagonal basalt columns."""
    s = []
    page_frame(s, "clean")

    # Background volcanic peaks & billowing ash plume
    s.append(poly([(48, 376), (174, 154), (234, 154), (348, 376)], fill="white", sw=3.4))
    s.append(poly([(314, 376), (444, 198), (492, 198), (552, 376)], fill="white", sw=3.0))
    cloud_scroll(s, 204, 114, 0.95, sw=2.8)
    flame_plume(s, 204, 154, 196, 98, width=18, sw=2.6)

    # Hexagonal Basalt Columns Pedestal Base
    for bx, top_y, bw in (
        (82, 562, 72), (156, 526, 76), (236, 496, 82), (322, 504, 82), (408, 536, 76), (486, 574, 68)
    ):
        s.append(poly([
            (bx - bw * 0.5, top_y + 18),
            (bx, top_y),
            (bx + bw * 0.5, top_y + 18),
            (bx + bw * 0.5, 738),
            (bx - bw * 0.5, 738),
        ], fill="white", sw=3.2))
        s.append(line(bx, top_y + 32, bx, 738, sw=2.2))
        s.append(poly([(bx - bw * 0.5, top_y + 18), (bx, top_y), (bx + bw * 0.5, top_y + 18), (bx, top_y + 34)], fill="white", sw=2.6))

    # Fiery curled salamander tail looping dramatically around right side
    tail_ctrl = [(372, 466), (476, 452), (512, 362), (464, 286), (394, 314), (424, 366)]
    s.append(ribbon(tail_ctrl, [36, 28, 22, 16, 10, 5], fill="white", sw=3.6))
    # Flame plumes blazing off tail ridge
    flame_plume(s, 488, 412, 538, 372, width=14, sw=2.4)
    flame_plume(s, 494, 336, 534, 284, width=14, sw=2.4)
    flame_plume(s, 456, 288, 468, 226, width=13, sw=2.4)

    # Broad muscular crouching salamander torso
    s.append(smooth_poly([
        (164, 396), (264, 334), (378, 364), (416, 444), (362, 504), (218, 500), (156, 454)
    ], fill="white", sw=4.2))
    # Hexagonal obsidian armor plates across back (flood-fillable magma cells)
    for hx, hy, hr in ((236, 414, 24), (288, 398, 26), (342, 414, 24), (266, 454, 22), (322, 456, 22)):
        s.append(poly(reg_poly(hx, hy, hr, 6, 30), fill="white", sw=2.8))
        s.append(poly(reg_poly(hx, hy, hr * 0.5, 6, 30), fill="white", sw=2.0))

    # Dorsal blazing spine flames along upper back
    for fx, fy, tx, ty in ((242, 344, 248, 264), (294, 338, 314, 250), (346, 354, 376, 276)):
        flame_plume(s, fx, fy, tx, ty, width=17, sw=2.8)

    # Four sturdy splayed salamander legs gripping basalt tops
    for lx, ly, ex, ey in (
        (188, 470, 126, 548),
        (254, 484, 244, 564),
        (348, 484, 342, 568),
        (394, 474, 448, 558),
    ):
        s.append(ribbon([(lx, ly), ((lx + ex) * 0.5, ly + 42), (ex, ey)], [24, 18, 15], fill="white", sw=3.6))
        for td in (-18, 0, 18):
            s.append(poly([(ex + td - 5, ey - 4), (ex + td + 5, ey - 4), (ex + td * 1.4, ey + 24)], fill="white", sw=2.4))

    # Fierce crested volcanic salamander head facing left
    s.append(smooth_poly([
        (78, 396), (124, 344), (206, 334), (232, 386), (204, 444), (114, 446), (72, 422)
    ], fill="white", sw=4.0))
    # Swept volcanic crest horns behind head
    s.append(ribbon([(186, 342), (218, 294), (254, 274)], [14, 10, 4], fill="white", sw=3.0))
    s.append(ribbon([(204, 362), (242, 326), (272, 312)], [12, 8, 3], fill="white", sw=2.8))
    # Fierce eye, nostril, jagged grin & glowing tongue
    mythic_eye(s, 146, 378, 17, 10, dir_x=-1, sw=2.8)
    s.append(oval(98, 392, 6, 4, fill="white", sw=2.4))
    s.extend(open_curve([(80, 422), (128, 428), (186, 416)], sw=2.8))
    flame_plume(s, 82, 418, 46, 456, width=10, sw=2.2)
    return s


def draw_86_frost_glacier_yeti():
    """86. Frost Glacier Yeti — towering shaggy snow-mountain titan with ice crystal staff."""
    s = []
    page_frame(s, "corners")

    # Hanging stalactite icicles across top cave arch
    for ix, ih in ((78, 134), (126, 108), (178, 148), (422, 148), (474, 108), (522, 134)):
        s.append(poly([(ix - 20, 44), (ix + 20, 44), (ix, ih)], fill="white", sw=2.8))
        s.append(line(ix, 44, ix, ih - 12, sw=2.0))

    # Distant jagged glacial peaks & crystalline snowflakes
    s.append(poly([(46, 616), (138, 384), (232, 616)], fill="white", sw=3.0))
    s.append(poly([(368, 616), (464, 372), (554, 616)], fill="white", sw=3.0))
    for sx, sy, sr in ((124, 214, 18), (476, 206, 18)):
        for k in range(3):
            a = math.radians(k * 60)
            s.append(line(sx - math.cos(a) * sr, sy - math.sin(a) * sr, sx + math.cos(a) * sr, sy + math.sin(a) * sr, sw=2.4))
        s.append(oval(sx, sy, 5, 5, fill="white", sw=2.0))

    # Tall Frost Crystal Staff held in right hand (left side of viewer = x=112)
    s.append(rrect(104, 246, 16, 476, 6, fill="white", sw=3.2))
    # Faceted giant glacier crystal atop staff
    faceted_gem(s, 112, 206, 30, 52, sw=3.4)
    s.append(poly([(86, 224), (62, 178), (94, 194)], fill="white", sw=2.6))
    s.append(poly([(138, 224), (162, 178), (130, 194)], fill="white", sw=2.6))

    # Shaggy towering Yeti legs & massive clawed snow-feet
    for side in (-1, 1):
        lx = 300 + side * 74
        s.append(smooth_poly([
            (lx - 44, 514), (lx + 44, 514), (lx + 56, 668), (lx - 56, 668)
        ], fill="white", sw=3.8))
        s.append(smooth_poly([
            (lx - 58, 660), (lx + 58, 660), (lx + 68, 718), (lx - 68, 718)
        ], fill="white", sw=3.8))
        for cx in (-36, -12, 12, 36):
            s.append(poly([(lx + cx - 6, 706), (lx + cx + 6, 706), (lx + cx, 728)], fill="white", sw=2.4))

    # Massive Broad Shaggy Yeti Torso with layered fur-tuft bands
    s.append(smooth_poly([
        (162, 276), (300, 232), (438, 276), (464, 434), (416, 548), (184, 548), (136, 434)
    ], fill="white", sw=4.4))
    # Layered icicle-shaped fur chest fringe
    s.append(poly([
        (188, 368), (222, 424), (254, 384), (300, 444), (346, 384), (378, 424), (412, 368),
        (402, 326), (198, 326)
    ], fill="white", sw=3.2))
    # Ice-rune waist belt
    s.append(rrect(182, 496, 236, 36, 8, fill="white", sw=3.4))
    for rx in (224, 262, 300, 338, 376):
        _rune_diamond(s, rx, 514, 12, sw=2.2)

    # Left arm (viewer left) gripping crystal staff
    s.append(ribbon([(182, 314), (118, 378), (116, 434)], [40, 32, 26], fill="white", sw=4.0))
    s.append(oval(114, 436, 28, 22, fill="white", sw=3.4))
    # Right arm (viewer right) raised in triumphant roaring fist
    s.append(ribbon([(418, 314), (492, 344), (484, 246)], [40, 32, 26], fill="white", sw=4.0))
    s.append(oval(482, 236, 30, 26, fill="white", sw=3.6))
    for kx in (466, 482, 498):
        s.append(oval(kx, 222, 7, 10, fill="white", sw=2.4))

    # Horned Yeti Head with Fierce Roaring Fangs & Curved Ram-Ice Horns
    s.append(smooth_poly([
        (216, 212), (248, 152), (352, 152), (384, 212), (372, 308), (300, 342), (228, 308)
    ], fill="white", sw=4.2))
    # Curved ribbed frost horns
    s.append(ribbon([(232, 174), (176, 144), (168, 92)], [20, 14, 5], fill="white", sw=3.6))
    s.append(ribbon([(368, 174), (424, 144), (432, 92)], [20, 14, 5], fill="white", sw=3.6))
    # Furrowed brow + glowing eyes + broad nose + roaring tusked jaw
    s.append(smooth_poly([(236, 206), (300, 224), (364, 206), (358, 186), (300, 204), (242, 186)], fill="white", sw=3.0))
    mythic_eye(s, 264, 232, 16, 9, dir_x=1, sw=2.8)
    mythic_eye(s, 336, 232, 16, 9, dir_x=-1, sw=2.8)
    s.append(smooth_poly([(282, 246), (318, 246), (324, 268), (276, 268)], fill="white", sw=2.8))
    s.append(smooth_poly([(256, 282), (344, 282), (336, 322), (264, 322)], fill="white", sw=3.0))
    for tx in (272, 328):
        s.append(poly([(tx - 8, 318), (tx + 8, 318), (tx, 290)], fill="white", sw=2.4))
    return s


def draw_87_storm_cloud_djinn():
    """87. Storm Cloud Djinn — majestic Arabian genie rising in smoke vortex from embossed oil lamp."""
    s = []
    page_frame(s, "arch")

    # Starry Arabian night crescents & 8-pointed stars
    s.append(crescent_moon_poly(122, 134, 34, sw=3.0))
    for sx, sy, sr in ((478, 128, 22), (104, 242, 14), (496, 254, 16), (456, 366, 12)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 8, 0), fill="white", sw=2.4))

    # Fringed Persian Magic Carpet Pillow at base
    s.append(smooth_poly([
        (78, 696), (146, 656), (454, 656), (522, 696), (464, 730), (136, 730)
    ], fill="white", sw=3.6))
    s.append(smooth_poly([
        (124, 694), (168, 668), (432, 668), (476, 694), (436, 718), (164, 718)
    ], fill="white", sw=2.4))
    for tx in (86, 114, 486, 514):
        s.append(oval(tx, 712, 8, 12, fill="white", sw=2.2))

    # Ornate Embossed Brass Magic Oil Lamp resting on carpet
    s.append(smooth_poly([
        (216, 662), (384, 662), (362, 686), (238, 686)
    ], fill="white", sw=3.4))  # Lamp pedestal foot
    s.append(smooth_poly([
        (172, 608), (242, 594), (368, 594), (434, 566), (416, 616),
        (366, 664), (234, 664), (186, 632)
    ], fill="white", sw=3.8))
    # Scroll loop handle on left
    s.append(oval(184, 622, 34, 26, fill="none", sw=3.4))
    s.append(oval(184, 622, 18, 14, fill="white", sw=2.6))
    # Lamp lid dome & jewel finial
    s.append(smooth_poly([(260, 594), (300, 564), (340, 594)], fill="white", sw=3.2))
    s.append(oval(300, 558, 10, 10, fill="white", sw=2.6))
    # Embossed diamond filigree along lamp belly
    for lx in (256, 300, 344):
        s.append(poly(reg_poly(lx, 630, 14, 4, 0), fill="white", sw=2.2))

    # Swirling Genie Smoke Vortex emerging from lamp spout (x=426, y=574) into genie waist
    s.append(smooth_poly([
        (232, 396), (368, 396), (364, 434), (446, 474), (452, 536), (424, 574),
        (408, 558), (402, 514), (296, 496), (218, 454)
    ], fill="white", sw=3.8))
    cloud_scroll(s, 174, 476, 0.85, sw=2.8)
    cloud_scroll(s, 434, 456, 0.80, sw=2.8)
    s.extend(open_curve([(418, 558), (398, 504), (292, 464), (256, 424)], sw=2.4))

    # Broad Muscular Djinn Upper Torso & Sash
    s.append(smooth_poly([
        (184, 286), (300, 262), (416, 286), (386, 404), (214, 404)
    ], fill="white", sw=4.2))
    # Layered jeweled waist sash
    s.append(rrect(214, 376, 172, 34, 10, fill="white", sw=3.4))
    faceted_gem(s, 300, 393, 14, 16, sw=2.6)

    # Crossed Muscular Arms with Heavy Gold Bracers (clean 2-segment upper + forearm)
    for side in (-1, 1):
        # Upper bicep extending to elbow
        s.append(smooth_poly([
            (300 + side * 98, 284),
            (300 + side * 168, 326),
            (300 + side * 158, 382),
            (300 + side * 98, 356),
        ], fill="white", sw=3.8))
        # Crossed forearm folding cleanly inward across chest
        s.append(rrect(
            300 + side * 156 if side < 0 else 300 + side * 26,
            344, 130, 34, 14, fill="white", sw=3.6
        ))
    # Heavy engraved gold bracers & clenched fists
    s.append(rrect(214, 342, 34, 38, 6, fill="white", sw=3.2))
    s.append(rrect(352, 342, 34, 38, 6, fill="white", sw=3.2))
    s.append(line(226, 344, 226, 378, sw=2.2))
    s.append(line(374, 344, 374, 378, sw=2.2))

    # Regal Djinn Head, Pointed Ears, Curved Goatee & Jeweled Turban
    s.append(smooth_poly([
        (246, 198), (354, 198), (348, 274), (300, 306), (252, 274)
    ], fill="white", sw=3.8))
    # Pointed ears with gold hoop earrings
    for es in (-1, 1):
        s.append(poly([(300 + es * 52, 214), (300 + es * 76, 198), (300 + es * 54, 240)], fill="white", sw=2.8))
        s.append(oval(300 + es * 62, 250, 12, 12, fill="none", sw=2.8))
    # Expressive arched brows, fierce eyes, curled mustache & braided goatee
    s.extend(open_curve([(258, 216), (278, 206), (294, 216)], sw=2.8))
    s.extend(open_curve([(342, 216), (322, 206), (306, 216)], sw=2.8))
    mythic_eye(s, 276, 232, 14, 8, dir_x=1, sw=2.6)
    mythic_eye(s, 324, 232, 14, 8, dir_x=-1, sw=2.6)
    s.append(smooth_poly([(264, 266), (300, 254), (336, 266), (318, 276), (300, 268), (282, 276)], fill="white", sw=2.6))
    s.append(ribbon([(300, 294), (300, 326), (316, 342)], [10, 7, 3], fill="white", sw=2.6))

    # Ornate Pleated Sultan Turban with Faceted Brooch & Tall Feather Plume
    s.append(smooth_poly([
        (224, 198), (218, 144), (264, 112), (336, 112), (382, 144), (376, 198), (300, 184)
    ], fill="white", sw=4.0))
    s.extend(open_curve([(228, 174), (274, 142), (326, 120)], sw=2.4))
    s.extend(open_curve([(372, 174), (326, 142), (274, 120)], sw=2.4))
    # Rising plume feather
    s.append(smooth_poly([(300, 142), (276, 86), (306, 56), (334, 88)], fill="white", sw=3.2))
    s.append(line(300, 142, 304, 66, sw=2.2))
    faceted_gem(s, 300, 152, 14, 20, sw=2.8)
    return s


def draw_88_clockwork_stone_colossus():
    """88. Clockwork Stone Colossus — harbor titan holding lighthouse brazier above stone arch bridge."""
    s = []
    page_frame(s, "double")

    # Sunburst crown rays behind Colossus helmet
    for k in range(7):
        a = math.radians(-150 + k * 20)
        s.append(poly([
            (300 + math.cos(a - 0.06) * 58, 192 + math.sin(a - 0.06) * 58),
            (300 + math.cos(a) * 124, 192 + math.sin(a) * 124),
            (300 + math.cos(a + 0.06) * 58, 192 + math.sin(a + 0.06) * 58),
        ], fill="white", sw=2.6))

    # Harbor Stone Arch Bridge & Sailing Ship Silhouette Passing Beneath Legs
    s.append(rrect(52, 654, 496, 84, 6, fill="white", sw=3.6))
    s.append(arc(300, 738, 116, 72, 180, 180, sw=3.6))
    # Small wave ripples under arch
    for wy in (704, 722):
        s.extend(open_curve([(194, wy), (246, wy - 8), (300, wy + 6), (354, wy - 8), (406, wy)], sw=2.2))

    # Giant Straddling Armored Stone Legs planted on twin harbor piers
    for side in (-1, 1):
        # Upper thigh slab
        s.append(poly([
            (300 + side * 26, 466),
            (300 + side * 88, 466),
            (300 + side * 134, 656),
            (300 + side * 72, 656),
        ], fill="white", sw=4.0))
        # Circular knee gear joint
        s.append(oval(300 + side * 92, 560, 26, 26, fill="white", sw=3.2))
        s.append(oval(300 + side * 92, 560, 12, 12, fill="white", sw=2.2))
        # Armored greave sandal foot
        s.append(rrect(300 + side * 102 - 42, 636, 84, 24, 6, fill="white", sw=3.4))

    # Pleated Roman-Mechanical Armored Kilt (pteruges)
    s.append(poly([(212, 430), (388, 430), (412, 502), (188, 502)], fill="white", sw=3.6))
    for kx in range(214, 390, 28):
        s.append(line(kx, 432, kx + (kx - 300) * 0.12, 500, sw=2.4))

    # Sculpted Chiseled Stone-Bronze Breastplate with Glowing Rune Core
    s.append(poly([
        (182, 272), (418, 272), (392, 434), (208, 434)
    ], fill="white", sw=4.2))
    # Layered segmented shoulder pauldrons
    for side in (-1, 1):
        px = 300 + side * 124
        s.append(oval(px, 294, 44, 34, fill="white", sw=3.6))
        s.append(arc(px, 294, 30, 22, 0, 180, sw=2.4))
    # Central clockwork sun-core embedded in chest
    s.append(oval(300, 346, 42, 42, fill="white", sw=3.4))
    s.append(poly(star_pts(300, 346, 32, 16, 8, 0), fill="white", sw=2.6))
    s.append(oval(300, 346, 12, 12, fill="white", sw=2.2))

    # Right Arm (viewer right) raised skyward holding Giant Lighthouse Torch Brazier
    s.append(ribbon([(416, 302), (476, 244), (472, 152)], [30, 24, 20], fill="white", sw=3.8))
    s.append(poly([(434, 126), (510, 126), (496, 154), (448, 154)], fill="white", sw=3.2))
    flame_plume(s, 472, 126, 472, 54, width=28, sw=3.2)
    flame_plume(s, 452, 126, 438, 82, width=12, sw=2.4)
    flame_plume(s, 492, 126, 506, 82, width=12, sw=2.4)

    # Left Arm (viewer left) resting on giant stone runic tower shield
    s.append(ribbon([(184, 302), (124, 362), (132, 444)], [30, 24, 20], fill="white", sw=3.8))
    s.append(poly([
        (78, 412), (176, 412), (176, 556), (127, 608), (78, 556)
    ], fill="white", sw=3.8))
    s.append(poly([(94, 428), (160, 428), (160, 546), (127, 584), (94, 546)], fill="white", sw=2.4))
    _rune_diamond(s, 127, 494, 22, sw=2.6)

    # Sculpted Classical Titan Helmet Head
    s.append(smooth_poly([
        (252, 164), (348, 164), (356, 244), (300, 272), (244, 244)
    ], fill="white", sw=4.0))
    # Visor brow + nose guard + glowing slit eyes
    s.append(poly([(248, 196), (352, 196), (344, 214), (308, 214), (308, 244), (292, 244), (292, 214), (256, 214)], fill="white", sw=3.0))
    mythic_eye(s, 274, 226, 12, 6, dir_x=1, sw=2.4)
    mythic_eye(s, 326, 226, 12, 6, dir_x=-1, sw=2.4)
    return s


def draw_89_obsidian_shadow_gargantua():
    """89. Obsidian Shadow Gargantua — winged faceted crystal stag-beetle titan with ruby core."""
    s = []
    page_frame(s, "corners")

    # Twin Volcanic Jagged Crystal Spires framing bottom corners
    for sx, sy, sdir in ((92, 728, 1), (508, 728, -1)):
        s.append(poly([(sx - 34, sy), (sx - 12, sy - 168), (sx + 18, sy - 124), (sx + 38, sy)], fill="white", sw=3.2))
        s.append(line(sx - 12, sy - 168, sx, sy, sw=2.2))

    # Spread Angular Bat-Shard Wings (symmetric dramatic silhouette)
    bat_wing(s, 256, 338, side=-1, span=210, lift=-116, fingers=4, sw=3.4)
    bat_wing(s, 344, 338, side=1, span=210, lift=-116, fingers=4, sw=3.4)

    # Three Pairs of Articulated Armored Insectoid Legs
    for side in (-1, 1):
        # Top legs
        s.append(ribbon([(300 + side * 66, 376), (300 + side * 144, 356), (300 + side * 184, 424)], [16, 12, 7], fill="white", sw=3.4))
        # Mid legs
        s.append(ribbon([(300 + side * 78, 456), (300 + side * 164, 474), (300 + side * 198, 558)], [18, 13, 7], fill="white", sw=3.4))
        # Rear legs
        s.append(ribbon([(300 + side * 64, 542), (300 + side * 138, 594), (300 + side * 162, 686)], [18, 13, 7], fill="white", sw=3.4))

    # Segmented Armored Obsidian Abdomen & Split Wing Elytra
    s.append(smooth_poly([
        (216, 404), (384, 404), (412, 542), (366, 668), (300, 708), (234, 668), (188, 542)
    ], fill="white", sw=4.2))
    # Central vertical split + geometric crystal armor facets across carapace
    s.append(line(300, 404, 300, 706, sw=3.4))
    for fy in (466, 534, 602):
        s.append(line(204, fy, 300, fy + 20, sw=2.6))
        s.append(line(396, fy, 300, fy + 20, sw=2.6))

    # Broad Armored Thorax Plate with Glowing Faceted Crystal Heart
    s.append(poly([
        (214, 294), (300, 266), (386, 294), (402, 396), (300, 426), (198, 396)
    ], fill="white", sw=4.2))
    faceted_gem(s, 300, 346, 30, 44, sw=3.4)

    # Armored Beetle Head & Colossal Antlered Stag Mandibles Reaching to Top
    s.append(poly([
        (244, 214), (356, 214), (376, 286), (300, 308), (224, 286)
    ], fill="white", sw=4.0))
    # Twin curved serrated stag-beetle pincers arching toward top center
    for side in (-1, 1):
        s.append(ribbon([
            (300 + side * 44, 224),
            (300 + side * 96, 162),
            (300 + side * 86, 98),
            (300 + side * 26, 72),
        ], [20, 16, 12, 5], fill="white", sw=3.6))
        # Inner saw-tooth barbs on pincers
        for ty, tx_off in ((154, 72), (114, 64)):
            s.append(poly([
                (300 + side * tx_off, ty - 10),
                (300 + side * (tx_off - 28), ty + 2),
                (300 + side * tx_off, ty + 12),
            ], fill="white", sw=2.4))
    # Glowing faceted compound eyes + central horn spike
    mythic_eye(s, 260, 256, 15, 9, dir_x=1, sw=2.6)
    mythic_eye(s, 340, 256, 15, 9, dir_x=-1, sw=2.6)
    s.append(poly([(288, 224), (300, 166), (312, 224)], fill="white", sw=3.0))
    return s


def draw_90_pharaoh_anubis_jackal():
    """90. Pharaoh Anubis Jackal — Egyptian jackal guardian with Ankh, Was scepter & Maat scales."""
    s = []
    page_frame(s, "double")

    # Winged Egyptian Solar Disc spanning top temple lintel
    s.append(oval(300, 102, 26, 26, fill="white", sw=3.4))
    s.append(oval(300, 102, 14, 14, fill="white", sw=2.2))
    for side in (-1, 1):
        for k in range(3):
            y_off = 92 + k * 14
            length = 178 - k * 24
            s.append(poly([
                (300 + side * 28, y_off - 6),
                (300 + side * (28 + length), y_off - 12 + k * 6),
                (300 + side * (28 + length - 14), y_off + 8 + k * 4),
                (300 + side * 28, y_off + 8),
            ], fill="white", sw=2.6))

    # Tall Curved Egyptian Was Scepter on left (x=108)
    s.append(rrect(102, 184, 12, 536, 4, fill="white", sw=3.2))
    s.append(smooth_poly([(84, 168), (116, 152), (138, 174), (114, 198), (94, 192)], fill="white", sw=3.0))
    s.append(poly([(102, 712), (88, 738), (108, 720), (128, 738), (114, 712)], fill="white", sw=2.8))

    # Golden Scales of Maat on right (x=474)
    s.append(rrect(468, 434, 12, 286, 4, fill="white", sw=3.0))
    s.append(rrect(438, 706, 72, 18, 6, fill="white", sw=3.0))
    s.append(line(412, 456, 536, 456, sw=3.2))
    for pan_x in (422, 526):
        s.append(line(pan_x, 456, pan_x - 22, 534, sw=2.2))
        s.append(line(pan_x, 456, pan_x + 22, 534, sw=2.2))
        s.append(poly([(pan_x - 28, 534), (pan_x + 28, 534), (pan_x + 18, 550), (pan_x - 18, 550)], fill="white", sw=2.8))
    # Feather of Truth on right pan, Sacred Heart jar on left pan
    s.append(rot_oval(526, 514, 10, 26, 18, fill="white", sw=2.4))
    s.append(smooth_poly([(412, 534), (408, 508), (422, 502), (436, 508), (432, 534)], fill="white", sw=2.4))

    # Regal Standing Anubis Body + Pleated Shendyt Royal Kilt
    s.append(smooth_poly([
        (214, 344), (376, 344), (356, 504), (234, 504)
    ], fill="white", sw=4.0))
    # Striding legs
    s.append(ribbon([(254, 554), (242, 646), (236, 718)], [24, 18, 15], fill="white", sw=3.6))
    s.append(ribbon([(336, 554), (348, 646), (356, 718)], [24, 18, 15], fill="white", sw=3.6))
    # Royal pleated kilt + central hanging apron tab
    s.append(poly([(228, 496), (362, 496), (382, 608), (208, 608)], fill="white", sw=3.6))
    for px in range(232, 362, 20):
        s.append(line(px, 498, px, 606, sw=2.2))
    s.append(poly([(276, 496), (314, 496), (324, 636), (295, 658), (266, 636)], fill="white", sw=3.2))
    for ay in (534, 570, 606):
        s.append(line(272, ay, 318, ay, sw=2.2))

    # Broad Concentric Beaded Egyptian Wesekh Collar
    s.append(smooth_poly([
        (206, 336), (384, 336), (368, 412), (295, 434), (222, 412)
    ], fill="white", sw=3.4))
    s.append(arc(295, 340, 74, 54, 0, 180, sw=2.4))
    s.append(arc(295, 340, 52, 36, 0, 180, sw=2.4))

    # Left arm gripping Was Scepter, Right arm holding Golden Ankh Key of Life
    s.append(ribbon([(216, 362), (162, 412), (114, 404)], [24, 20, 16], fill="white", sw=3.6))
    s.append(ribbon([(374, 362), (416, 424), (398, 502)], [24, 20, 16], fill="white", sw=3.6))
    # Looped Ankh held in right hand (x=398, y=502)
    s.append(oval(398, 524, 16, 22, fill="none", sw=3.6))
    s.append(rrect(376, 548, 44, 10, 4, fill="white", sw=2.8))
    s.append(rrect(393, 548, 10, 44, 4, fill="white", sw=2.8))

    # Striped Nemes Pharaoh Headdress Framing Jackal Head
    s.append(smooth_poly([
        (224, 224), (366, 224), (396, 366), (354, 392), (344, 314), (246, 314), (236, 392), (194, 366)
    ], fill="white", sw=3.8))
    for hy in range(254, 376, 22):
        s.append(line(206, hy, 244, hy, sw=2.2))
        s.append(line(346, hy, 384, hy, sw=2.2))

    # Iconic Tall Pointed Jackal Ears & Sleek Profile-Front Jackal Head
    s.append(poly([(256, 232), (246, 128), (288, 224)], fill="white", sw=3.6))
    s.append(poly([(334, 232), (344, 128), (302, 224)], fill="white", sw=3.6))
    s.append(poly([(264, 224), (254, 156), (280, 220)], fill="white", sw=2.2))
    s.append(poly([(326, 224), (336, 156), (310, 220)], fill="white", sw=2.2))
    # Sleek jackal snout & kohl-lined Eye of Horus
    s.append(smooth_poly([
        (248, 224), (342, 224), (346, 286), (318, 336), (295, 348), (272, 336), (244, 286)
    ], fill="white", sw=4.0))
    mythic_eye(s, 274, 268, 14, 8, dir_x=1, sw=2.8)
    mythic_eye(s, 316, 268, 14, 8, dir_x=-1, sw=2.8)
    s.append(poly([(284, 326), (306, 326), (295, 342)], fill="white", sw=2.6))
    return s


# =============================================================================
# 91–100: MYTHIC REALMS & RELICS
# =============================================================================

def draw_91_sword_in_anvil_stone():
    """91. Sword in the Anvil Stone — Excalibur driven into faceted moss-cracked stone with sunburst."""
    s = []
    page_frame(s, "arch")

    # Radiant Sunburst Halo behind sword hilt
    for k in range(16):
        a = math.radians(k * 22.5)
        r_out = 186 if k % 2 == 0 else 132
        s.append(line(300 + math.cos(a) * 56, 248 + math.sin(a) * 56, 300 + math.cos(a) * r_out, 248 + math.sin(a) * r_out, sw=2.6))
    s.append(oval(300, 248, 108, 108, fill="none", sw=3.0))
    s.append(oval(300, 248, 86, 86, fill="none", sw=2.2))

    # Stepped Ancient Temple Pedestal & Faceted Boulder
    s.append(rrect(72, 686, 456, 44, 8, fill="white", sw=3.6))
    s.append(rrect(112, 646, 376, 42, 8, fill="white", sw=3.4))
    # Faceted mossy anvil stone block
    s.append(poly([
        (134, 646), (168, 514), (242, 474), (358, 474), (432, 514), (466, 646)
    ], fill="white", sw=4.2))
    # Angular rock facet ridges
    s.append(line(242, 474, 212, 646, sw=2.6))
    s.append(line(358, 474, 388, 646, sw=2.6))
    s.append(line(168, 514, 224, 566, sw=2.4))
    s.append(line(432, 514, 376, 566, sw=2.4))
    # Engraved stone anvil bronze plaque
    s.append(rrect(236, 544, 128, 64, 8, fill="white", sw=3.0))
    for rx in (264, 300, 336):
        _rune_diamond(s, rx, 576, 13, sw=2.2)

    # Intertwined Rose & Thorn Vines climbing left and right sides of stone
    for side in (-1, 1):
        s.extend(open_curve([
            (300 + side * 144, 646), (300 + side * 168, 578), (300 + side * 124, 518), (300 + side * 86, 466)
        ], sw=3.0))
        # Blooming heraldic roses along vines
        for rx, ry in ((300 + side * 154, 594), (300 + side * 116, 502)):
            s.append(oval(rx, ry, 20, 20, fill="white", sw=2.8))
            s.append(oval(rx, ry, 11, 11, fill="white", sw=2.2))
            s.append(rot_oval(rx + side * 22, ry - 12, 16, 8, side * -32, fill="white", sw=2.2))

    # Legendary Broadsword Excalibur Driven Deep Vertically Into Stone
    # Fullered steel blade
    s.append(poly([(272, 286), (328, 286), (322, 496), (278, 496)], fill="white", sw=4.0))
    s.append(line(300, 290, 300, 494, sw=2.8))
    # Engraved blade runes
    for ry in (334, 384, 434):
        s.append(poly(reg_poly(300, ry, 9, 4, 0), fill="white", sw=2.2))

    # Ornate Winged Crossguard Quillons
    s.append(smooth_poly([
        (162, 248), (228, 258), (300, 244), (372, 258), (438, 248),
        (416, 288), (344, 296), (300, 314), (256, 296), (184, 288)
    ], fill="white", sw=3.8))
    faceted_gem(s, 300, 278, 18, 22, sw=3.0)
    for side in (-1, 1):
        s.append(oval(300 + side * 126, 266, 14, 14, fill="white", sw=2.8))

    # Spiral-wrapped leather grip + Crowned Faceted Pommel
    s.append(rrect(284, 142, 32, 108, 8, fill="white", sw=3.6))
    for gy in range(158, 242, 18):
        s.append(line(284, gy, 316, gy + 10, sw=2.4))
    faceted_gem(s, 300, 114, 28, 34, sw=3.6)
    return s


def draw_92_wizards_arcane_spellbook():
    """92. Wizard's Arcane Spellbook — floating open grimoire with alchemical geometry & candles."""
    s = []
    page_frame(s, "scroll")

    # Rising Magical Ribbon Energy & Starry Arcane Sigils above open book
    s.extend(open_curve([(224, 304), (176, 214), (256, 152), (300, 96)], sw=3.0))
    s.extend(open_curve([(376, 304), (424, 214), (344, 152), (300, 96)], sw=3.0))
    # Floating levitating arcane crystal orb at apex
    s.append(oval(300, 134, 48, 48, fill="white", sw=3.6))
    s.append(poly(star_pts(300, 134, 36, 15, 8, 0), fill="white", sw=2.6))
    s.append(oval(300, 134, 12, 12, fill="white", sw=2.2))
    # Orbiting crescent moons & stars
    s.append(crescent_moon_poly(154, 152, 26, sw=2.8))
    s.append(poly(star_pts(448, 146, 24, 10, 6, 0), fill="white", sw=2.6))
    for sx, sy in ((198, 224), (402, 224), (118, 254), (482, 254)):
        s.append(poly(star_pts(sx, sy, 14, 6, 4, 0), fill="white", sw=2.2))

    # Flanking Tall Wax Drip Candles on Brass Candlesticks
    for cx in (96, 504):
        s.append(rrect(cx - 18, 524, 36, 168, 6, fill="white", sw=3.2))
        s.append(smooth_poly([(cx - 18, 534), (cx - 10, 566), (cx, 546), (cx + 12, 572), (cx + 18, 534)], fill="white", sw=2.4))
        s.append(poly([(cx - 32, 692), (cx + 32, 692), (cx + 22, 728), (cx - 22, 728)], fill="white", sw=3.2))
        flame_plume(s, cx, 524, cx, 456, width=16, sw=2.8)

    # Carved Stone Lectern Pedestal beneath floating grimoire
    s.append(poly([(228, 608), (372, 608), (344, 696), (406, 728), (194, 728), (256, 696)], fill="white", sw=3.6))
    _rune_diamond(s, 300, 654, 20, sw=2.6)

    # Thick Leather-Bound Open Grimoire Cover & Layered Page Edges
    s.append(smooth_poly([
        (66, 336), (292, 366), (308, 366), (534, 336),
        (518, 588), (308, 616), (292, 616), (82, 588)
    ], fill="white", sw=4.2))
    # Corner brass book clasps
    for cx, cy in ((82, 354), (518, 354), (96, 574), (504, 574)):
        s.append(poly(reg_poly(cx, cy, 16, 4, 0), fill="white", sw=2.6))

    # Left Curved Open Page (Alchemical Sacred Circle Diagram)
    s.append(smooth_poly([
        (86, 316), (292, 354), (292, 586), (98, 558)
    ], fill="white", sw=3.6))
    s.append(oval(192, 444, 66, 66, fill="white", sw=3.0))
    s.append(poly(reg_poly(192, 444, 58, 3, -90), fill="none", sw=2.4))
    s.append(poly(reg_poly(192, 444, 58, 3, 90), fill="none", sw=2.4))
    s.append(oval(192, 444, 20, 20, fill="white", sw=2.4))
    # Decorative rune rows below circle
    s.append(line(124, 528, 260, 544, sw=2.4))
    s.append(line(124, 544, 256, 558, sw=2.2))

    # Right Curved Open Page (Celestial Constellation & Spell Script)
    s.append(smooth_poly([
        (308, 354), (514, 316), (502, 558), (308, 586)
    ], fill="white", sw=3.6))
    # Illuminated drop-cap box
    s.append(rrect(332, 364, 54, 54, 6, fill="white", sw=2.8))
    s.append(poly(star_pts(359, 391, 18, 8, 5, -90), fill="white", sw=2.2))
    # Spell script lines & waxing/full/waning moon phases
    for ly in (374, 396, 418):
        s.append(line(402, ly, 488, ly - 10, sw=2.4))
    for ly in (452, 476, 500):
        s.append(line(332, ly, 484, ly - 14, sw=2.4))
    for mx in (354, 408, 462):
        s.append(oval(mx, 534 - (mx - 354) * 0.1, 14, 14, fill="white", sw=2.4))

    # Ribbon Bookmark Draping Over Bottom Spine
    s.append(ribbon([(300, 588), (294, 646), (274, 692)], [11, 10, 9], fill="white", sw=2.8))

    # Feather Quill Pen Resting Diagonally Across Right Margin
    s.append(ribbon([(444, 512), (484, 424), (538, 344)], [4, 14, 5], fill="white", sw=2.8))
    s.append(line(444, 512, 538, 344, sw=2.4))
    return s


def draw_93_floating_sky_island_castle():
    """93. Floating Sky Island Castle — fairy-tale spire fortress on craggy sky-isle with waterfalls."""
    s = []
    page_frame(s, "clean")

    # Drifting Storybook Clouds framing sky & abyss
    cloud_scroll(s, 118, 152, 0.92, sw=2.8)
    cloud_scroll(s, 482, 166, 0.92, sw=2.8)
    cloud_scroll(s, 112, 656, 1.05, sw=3.0)
    cloud_scroll(s, 486, 642, 1.05, sw=3.0)
    # Crescent moon + stars high above spire
    s.append(crescent_moon_poly(466, 94, 24, sw=2.6))
    for sx, sy in ((152, 88), (222, 106), (384, 96)):
        s.append(poly(star_pts(sx, sy, 12, 5, 4, 0), fill="white", sw=2.2))

    # Twin Cascading Waterfalls pouring off floating island cliffs into mist
    for wx in (176, 424):
        s.append(ribbon([(wx, 452), (wx + (wx - 300) * 0.08, 566), (wx + (wx - 300) * 0.12, 684)], [18, 15, 22], fill="white", sw=3.0))
        s.append(line(wx - 5, 466, wx - 5, 656, sw=2.0))
        s.append(line(wx + 5, 466, wx + 5, 656, sw=2.0))

    # Craggy Tapered Floating Sky-Island Rock Mass with Hanging Roots
    s.append(poly([
        (82, 434), (518, 434), (476, 512), (402, 562), (356, 648), (300, 728),
        (244, 648), (198, 562), (124, 512)
    ], fill="white", sw=4.2))
    # Rock facet lines & hovering rock shards
    s.append(line(204, 434, 244, 648, sw=2.6))
    s.append(line(396, 434, 356, 648, sw=2.6))
    s.append(line(300, 444, 300, 726, sw=2.6))
    s.append(line(124, 512, 236, 536, sw=2.4))
    s.append(line(476, 512, 364, 536, sw=2.4))
    for fx, fy, fr in ((128, 588, 22), (474, 580, 20), (226, 706, 16), (374, 702, 16)):
        s.append(poly(reg_poly(fx, fy, fr, 5, 18), fill="white", sw=2.6))

    # Lush grassy hilltop meadow ledge
    s.append(smooth_poly([
        (76, 436), (164, 408), (300, 402), (436, 408), (524, 436), (484, 456), (116, 456)
    ], fill="white", sw=3.6))

    # GRAND FAIRY-TALE CASTLE WITH CENTRAL KEEP & 4 SPIRES
    # Outer curtain wall & battlements
    s.append(rrect(134, 336, 332, 92, 6, fill="white", sw=3.6))
    for bx in range(142, 458, 28):
        s.append(rrect(bx, 322, 18, 18, 2, fill="white", sw=2.4))
    # Arched castle portcullis gatehouse
    s.append(rrect(266, 364, 68, 64, 24, fill="white", sw=3.2))
    for gx in (284, 300, 316):
        s.append(line(gx, 366, gx, 426, sw=2.2))
    s.append(line(268, 396, 332, 396, sw=2.2))

    # Side Flanking Turrets
    for tx, tw, th, roof_h in (
        (146, 54, 152, 78),
        (454, 54, 152, 78),
        (216, 62, 198, 92),
        (384, 62, 198, 92),
    ):
        top_y = 428 - th
        s.append(rrect(tx - tw * 0.5, top_y, tw, th, 4, fill="white", sw=3.4))
        s.append(poly([
            (tx - tw * 0.62, top_y + 4), (tx, top_y - roof_h), (tx + tw * 0.62, top_y + 4)
        ], fill="white", sw=3.4))
        # Pennant flag at roof apex
        s.append(line(tx, top_y - roof_h, tx, top_y - roof_h - 26, sw=2.4))
        s.append(poly([(tx, top_y - roof_h - 26), (tx + 26, top_y - roof_h - 18), (tx, top_y - roof_h - 10)], fill="white", sw=2.2))
        # Arched lancet window
        s.append(rrect(tx - 10, top_y + 26, 20, 34, 10, fill="white", sw=2.4))

    # Tall Central Sovereign Keep Spire
    s.append(rrect(264, 186, 72, 168, 6, fill="white", sw=3.8))
    s.append(poly([(254, 190), (300, 74), (346, 190)], fill="white", sw=3.8))
    s.append(line(300, 74, 300, 48, sw=2.6))
    s.append(poly([(300, 48), (334, 58), (300, 68)], fill="white", sw=2.4))
    # Central stained-glass rose window in keep
    s.append(oval(300, 246, 22, 22, fill="white", sw=2.8))
    s.append(poly(star_pts(300, 246, 16, 7, 8, 0), fill="white", sw=2.0))
    return s


def draw_94_runic_portal_archway():
    """94. Runic Portal Archway — monolith stargate with swirling vortex & twin temple braziers."""
    s = []
    page_frame(s, "double")

    # Stepped Ancient Temple Staircase leading up to portal
    for k, (w, y) in enumerate(((468, 696), (404, 662), (340, 628), (276, 596))):
        s.append(rrect(300 - w * 0.5, y, w, 34, 6, fill="white", sw=3.4))

    # Flanking Monolith Sentinel Braziers on carved plinths
    for bx in (96, 504):
        s.append(rrect(bx - 28, 546, 56, 150, 6, fill="white", sw=3.2))
        _rune_diamond(s, bx, 620, 14, sw=2.2)
        s.append(poly([(bx - 36, 514), (bx + 36, 514), (bx + 24, 546), (bx - 24, 546)], fill="white", sw=3.2))
        flame_plume(s, bx, 514, bx, 422, width=22, sw=2.8)

    # Massive Circular Carved Stone Portal Ring with 12 Geometric Rune Blocks
    pcx, pcy = 300, 356
    s.append(oval(pcx, pcy, 214, 214, fill="white", sw=4.4))
    s.append(oval(pcx, pcy, 156, 156, fill="white", sw=4.0))
    # 12 radial stone block dividers & inset rune medallions around outer ring
    for k in range(12):
        a = math.radians(k * 30)
        s.append(line(pcx + math.cos(a) * 156, pcy + math.sin(a) * 156, pcx + math.cos(a) * 214, pcy + math.sin(a) * 214, sw=2.8))
        ma = math.radians(k * 30 + 15)
        rx = pcx + math.cos(ma) * 185
        ry = pcy + math.sin(ma) * 185
        _rune_diamond(s, rx, ry, 13, sw=2.2)

    # Crown Keystone Arch Pediment atop portal
    s.append(poly([(246, 152), (300, 74), (354, 152), (336, 178), (264, 178)], fill="white", sw=3.8))
    faceted_gem(s, 300, 128, 16, 24, sw=2.8)

    # Swirling Concentric Dimensional Vortex Inside Portal Aperture
    for r in (134, 106, 78, 50, 24):
        s.append(oval(pcx, pcy, r, r, fill="none", sw=2.6))
    # 6 curving spiral vortex arms radiating from center
    for k in range(6):
        pts = []
        base_a = k * 60
        for step in range(6):
            rad = 18 + step * 26
            ang = math.radians(base_a + step * 24)
            pts.append((pcx + math.cos(ang) * rad, pcy + math.sin(ang) * rad))
        s.extend(open_curve(pts, sw=2.8))
    # Floating stars inside dimensional rift
    s.append(poly(star_pts(pcx, pcy, 18, 7, 8, 0), fill="white", sw=2.4))
    for sx, sy in ((242, 312), (362, 396), (254, 412), (352, 298)):
        s.append(poly(star_pts(sx, sy, 11, 5, 4, 0), fill="white", sw=2.0))
    return s


def draw_95_enchanted_crystal_goblet():
    """95. Enchanted Crystal Goblet — winged dragon-stem Holy Chalice with sunburst filigree."""
    s = []
    page_frame(s, "medallion")

    # Sparkling Magic Elixir Bubbles & Stars Rising Above Rim
    for bx, by, br in ((236, 134, 14), (300, 96, 18), (364, 138, 14), (272, 166, 10), (332, 168, 11)):
        s.append(oval(bx, by, br, br, fill="white", sw=2.6))
        s.append(oval(bx - br * 0.25, by - br * 0.25, br * 0.28, br * 0.28, fill="white", sw=1.8))
    for sx, sy, sr in ((176, 152, 18), (424, 152, 18), (300, 152, 14)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 4, 0), fill="white", sw=2.4))

    # Sweeping Ornate Feathered/Scroll Chalice Wings Flanking Cup
    for side in (-1, 1):
        s.append(smooth_poly([
            (300 + side * 96, 266),
            (300 + side * 188, 214),
            (300 + side * 214, 286),
            (300 + side * 182, 366),
            (300 + side * 102, 386),
        ], fill="white", sw=3.6))
        # Feather ribs inside chalice wing handle
        for k in range(3):
            s.append(line(
                300 + side * 104, 296 + k * 24,
                300 + side * (194 - k * 14), 258 + k * 42,
                sw=2.4
            ))

    # Flared Ornate Crystal Cup Bowl
    s.append(smooth_poly([
        (178, 212), (422, 212), (402, 366), (344, 434), (256, 434), (198, 366)
    ], fill="white", sw=4.2))
    # Jeweled Rim Band + Overflowing Potion Wave Lip
    s.append(rrect(172, 200, 256, 30, 12, fill="white", sw=3.6))
    for gx in (212, 256, 300, 344, 388):
        s.append(oval(gx, 215, 9, 9, fill="white", sw=2.4))
    # Central Faceted Ruby Crest + Fluted Cup Ribs
    faceted_gem(s, 300, 326, 32, 48, sw=3.4)
    s.extend(open_curve([(232, 232), (242, 344), (272, 426)], sw=2.6))
    s.extend(open_curve([(368, 232), (358, 344), (328, 426)], sw=2.6))

    # Sculpted Serpentine Coiled Stem & Knop Node
    s.append(rrect(274, 432, 52, 28, 10, fill="white", sw=3.4))
    s.append(ribbon([(300, 456), (276, 502), (324, 548), (300, 598)], [20, 18, 18, 22], fill="white", sw=3.8))
    s.append(oval(300, 524, 36, 24, fill="white", sw=3.4))
    s.append(poly(reg_poly(300, 524, 14, 4, 0), fill="white", sw=2.4))

    # Tiered Wide Ceremonial Chalice Foot with Filigree Arches
    s.append(smooth_poly([
        (246, 598), (354, 598), (426, 686), (174, 686)
    ], fill="white", sw=4.0))
    s.append(rrect(158, 682, 284, 32, 10, fill="white", sw=3.8))
    for ax in (216, 258, 300, 342, 384):
        s.append(arc(ax, 678, 18, 24, 180, 180, sw=2.4))
        s.append(oval(ax, 698, 7, 7, fill="white", sw=2.0))
    return s


def draw_96_alchemists_potion_laboratory():
    """96. Alchemist's Potion Laboratory — coiled distillation glassware, bubbling flasks & scales."""
    s = []
    page_frame(s, "corners")

    # Top Apothecary Shelf with Labeled Herb Jars & Hanging Botanical Bundles
    s.append(rrect(64, 152, 472, 18, 4, fill="white", sw=3.4))
    for jx, jw, jh in ((118, 44, 66), (186, 38, 56), (414, 38, 56), (482, 44, 66)):
        s.append(rrect(jx - jw * 0.5, 152 - jh, jw, jh, 8, fill="white", sw=3.0))
        s.append(rrect(jx - jw * 0.34, 152 - jh - 14, jw * 0.68, 14, 4, fill="white", sw=2.6))
        s.append(rrect(jx - jw * 0.36, 152 - jh * 0.6, jw * 0.72, 20, 3, fill="white", sw=2.0))
    # Hanging dried star-herb bundles under shelf
    for hx in (122, 478):
        s.append(line(hx, 170, hx, 212, sw=2.4))
        for ang in (-24, 0, 24):
            s.append(rot_oval(hx + ang * 0.6, 236, 10, 24, ang, fill="white", sw=2.4))

    # Central Swirling Alchemy Vapor Cloud rising from main boiling flask
    cloud_scroll(s, 300, 246, 1.15, sw=3.0)
    s.append(crescent_moon_poly(296, 114, 24, sw=2.8))
    s.append(poly(star_pts(354, 106, 16, 7, 5, -90), fill="white", sw=2.2))
    s.append(poly(star_pts(246, 110, 14, 6, 4, 0), fill="white", sw=2.2))

    # Heavy Oak Alchemist Workbench Tabletop
    s.append(rrect(52, 654, 496, 32, 6, fill="white", sw=3.8))
    s.append(rrect(74, 686, 452, 48, 4, fill="white", sw=3.4))
    s.append(rrect(212, 696, 176, 28, 4, fill="white", sw=2.6))
    s.append(oval(300, 710, 8, 8, fill="white", sw=2.4))

    # Coiled Glass Condenser Tubes linking Left Retort -> Center Boiling Flask -> Right Vial
    s.append(ribbon([(166, 386), (192, 314), (266, 336)], [9, 9, 9], fill="white", sw=2.8))
    s.append(ribbon([(334, 336), (396, 306), (434, 376)], [9, 9, 9], fill="white", sw=2.8))

    # Center Giant Round-Bottom Boiling Flask on Brass Tripod Stand & Spirit Burner
    s.append(line(238, 654, 262, 542, sw=3.6))
    s.append(line(362, 654, 338, 542, sw=3.6))
    s.append(rrect(244, 536, 112, 14, 6, fill="white", sw=3.2))
    # Spirit flame lamp under tripod
    s.append(rrect(276, 616, 48, 38, 8, fill="white", sw=3.0))
    flame_plume(s, 300, 616, 300, 562, width=16, sw=2.6)
    # Center Flask Body + Neck + Bubbling Potion
    s.append(rrect(278, 316, 44, 96, 8, fill="white", sw=3.6))
    s.append(rrect(268, 306, 64, 16, 6, fill="white", sw=3.4))
    s.append(oval(300, 466, 78, 78, fill="white", sw=4.0))
    s.extend(open_curve([(226, 466), (264, 454), (300, 472), (336, 454), (374, 466)], sw=2.8))
    for bx, by, br in ((276, 496, 12), (316, 506, 15), (298, 434, 9)):
        s.append(oval(bx, by, br, br, fill="white", sw=2.4))

    # Left Triangular Erlenmeyer Elixir Flask + Mortar & Pestle
    s.append(poly([(124, 386), (168, 386), (206, 542), (86, 542)], fill="white", sw=3.6))
    s.append(rrect(116, 374, 60, 14, 6, fill="white", sw=3.0))
    s.append(line(102, 482, 190, 482, sw=2.6))
    # Mortar & Pestle sitting front-left
    s.append(smooth_poly([(82, 578), (196, 578), (182, 654), (96, 654)], fill="white", sw=3.4))
    s.append(ribbon([(138, 578), (168, 534)], [10, 14], fill="white", sw=3.0))

    # Right Star-Shaped Potion Bottle + Wax-Sealed Scroll
    s.append(rrect(438, 376, 32, 56, 6, fill="white", sw=3.2))
    s.append(rrect(430, 366, 48, 14, 6, fill="white", sw=3.0))
    s.append(poly(star_pts(454, 514, 72, 42, 6, 30), fill="white", sw=3.6))
    s.append(oval(454, 514, 24, 24, fill="white", sw=2.6))
    # Rolled scroll front-right
    s.append(rrect(396, 608, 126, 44, 14, fill="white", sw=3.2))
    s.append(oval(406, 630, 10, 22, fill="white", sw=2.6))
    s.append(oval(462, 630, 12, 12, fill="white", sw=2.4))
    return s


def draw_97_sunken_atlantis_temple():
    """97. Sunken Atlantis Temple — underwater domed classical sanctuary with giant pearl shell."""
    s = []
    page_frame(s, "arch")

    # Sunbeam shafts piercing down through underwater ocean surface waves
    s.extend(open_curve([(46, 114), (168, 92), (300, 118), (432, 92), (554, 114)], sw=3.0))
    for rx1, rx2 in ((146, 94), (242, 206), (358, 394), (454, 506)):
        s.append(line(rx1, 112, rx2, 264, sw=2.2))

    # Rising Bubble Streams & Tiny Schooling Silhouette Fish
    for bx, by, br in ((104, 224, 12), (122, 184, 8), (496, 212, 13), (474, 174, 8), (114, 344, 10), (488, 326, 10)):
        s.append(oval(bx, by, br, br, fill="white", sw=2.4))

    # Grand Atlantis Dome + Trident Spire Finial
    s.append(arc(300, 274, 126, 102, 180, 180, sw=4.0))
    for dx in (-76, -38, 0, 38, 76):
        s.extend(open_curve([(300, 172), (300 + dx * 0.72, 214), (300 + dx, 274)], sw=2.2))
    # Trident finial crowning dome
    s.append(line(300, 172, 300, 112, sw=3.2))
    s.append(arc(300, 138, 24, 22, 0, 180, sw=3.0))
    s.append(line(276, 138, 276, 118, sw=2.8))
    s.append(line(324, 138, 324, 118, sw=2.8))

    # Triangular Classical Pediment & Entablature Cornice
    s.append(poly([(86, 336), (300, 244), (514, 336)], fill="white", sw=4.0))
    s.append(poly([(136, 322), (300, 260), (464, 322)], fill="white", sw=2.6))
    s.append(oval(300, 296, 18, 18, fill="white", sw=2.6))
    s.append(rrect(86, 336, 428, 26, 4, fill="white", sw=3.4))

    # Four Fluted Ionic Columns (with scroll volute capitals)
    for cx in (128, 218, 382, 472):
        s.append(rrect(cx - 22, 362, 44, 232, 4, fill="white", sw=3.4))
        s.append(line(cx - 8, 368, cx - 8, 590, sw=2.0))
        s.append(line(cx + 8, 368, cx + 8, 590, sw=2.0))
        # Ionic scroll volutes at top
        s.append(oval(cx - 22, 372, 12, 12, fill="white", sw=2.6))
        s.append(oval(cx + 22, 372, 12, 12, fill="white", sw=2.6))
        s.append(rrect(cx - 28, 588, 56, 16, 4, fill="white", sw=3.0))

    # Central Recessed Sanctum Archway + Glowing Atlantean Crystal Core
    s.append(rrect(256, 396, 88, 198, 42, fill="white", sw=3.4))
    faceted_gem(s, 300, 474, 24, 42, sw=3.2)

    # Stepped Sunken Temple Base & Seabed Coral/Kelp
    s.append(rrect(74, 604, 452, 28, 6, fill="white", sw=3.6))
    s.append(rrect(54, 632, 492, 32, 6, fill="white", sw=3.6))

    # Giant Open Scallop Pearl Shell resting center-front on steps
    s.append(smooth_poly([
        (222, 664), (242, 586), (300, 562), (358, 586), (378, 664), (300, 688)
    ], fill="white", sw=3.6))
    for sx in (248, 274, 300, 326, 352):
        s.append(line(300, 682, sx, 582, sw=2.2))
    # Luminous giant ocean pearl nestled inside shell
    s.append(oval(300, 646, 26, 26, fill="white", sw=3.4))
    s.append(oval(292, 638, 7, 7, fill="white", sw=2.0))

    # Swaying Seaweed Kelp Ribbons framing left and right foreground
    for side in (-1, 1):
        bx = 300 + side * 218
        s.append(ribbon([(bx, 738), (bx - side * 22, 644), (bx + side * 14, 554), (bx - side * 10, 466)], [14, 12, 10, 5], fill="white", sw=2.8))
        s.append(ribbon([(bx - side * 36, 738), (bx - side * 18, 672), (bx - side * 42, 606)], [11, 9, 5], fill="white", sw=2.6))
    s.append(smooth_poly([(44, 696), (174, 674), (300, 704), (426, 674), (556, 696), (556, 742), (44, 742)], fill="white", sw=3.4))
    return s


def draw_98_valkyrie_winged_helm_shield():
    """98. Valkyrie Winged Helm & Shield — Norse feathered helmet atop knotwork shield & crossed axes."""
    s = []
    page_frame(s, "corners")

    # Crossed Norse Rune Battleaxes Behind Shield
    for side in (-1, 1):
        # Long diagonal ashwood shaft
        s.append(ribbon([
            (300 - side * 176, 678), (300 + side * 176, 174)
        ], [12, 12], fill="white", sw=3.4))
        # Curved crescent bearded axe blade at upper tip
        ax = 300 + side * 156
        ay = 204
        s.append(smooth_poly([
            (ax - side * 12, ay - 22),
            (ax + side * 62, ay - 56),
            (ax + side * 74, ay + 18),
            (ax + side * 38, ay + 64),
            (ax - side * 8, ay + 16),
        ], fill="white", sw=3.6))
        s.append(arc(ax + side * 32, ay + 6, 26, 36, 120 if side > 0 else -60, 120, sw=2.4))

    # Grand Round Viking Shield Centered in Lower Half (cx=300, cy=526)
    scx, scy = 300, 526
    s.append(oval(scx, scy, 174, 174, fill="white", sw=4.4))
    s.append(oval(scx, scy, 144, 144, fill="white", sw=3.2))
    # 12 Shield Rim Rivet Studs
    for k in range(12):
        a = math.radians(k * 30)
        s.append(oval(scx + math.cos(a) * 159, scy + math.sin(a) * 159, 6, 6, fill="white", sw=2.2))
    # 8 Radiant Nordic Compass / Knotwork Spokes inside shield
    for k in range(8):
        a = math.radians(k * 45)
        s.append(line(scx + math.cos(a) * 48, scy + math.sin(a) * 48, scx + math.cos(a) * 144, scy + math.sin(a) * 144, sw=3.0))
    s.append(poly(star_pts(scx, scy, 128, 66, 8, 22.5), fill="white", sw=3.0))
    # Raised Steel Shield Boss Dome in center
    s.append(oval(scx, scy, 52, 52, fill="white", sw=3.8))
    s.append(oval(scx, scy, 26, 26, fill="white", sw=2.6))

    # Sweeping Layered Feathered Valkyrie Wings Sprouting From Helmet Sides
    feathered_wing_fan(s, 232, 232, side=-1, span=184, lift=-96, primary=6, secondary=4, sw=3.0)
    feathered_wing_fan(s, 368, 232, side=1, span=184, lift=-96, primary=6, secondary=4, sw=3.0)

    # Ornate Winged Valkyrie Steel Helmet Crowning Top of Shield
    s.append(smooth_poly([
        (216, 266), (222, 168), (264, 114), (300, 96), (336, 114), (378, 168), (384, 266), (300, 294)
    ], fill="white", sw=4.2))
    # Central raised steel comb crest + finial gem
    s.append(smooth_poly([(288, 94), (300, 56), (312, 94), (314, 256), (286, 256)], fill="white", sw=3.2))
    # Brow spectacle cheek-guards & Norse nasal guard
    s.append(smooth_poly([
        (206, 246), (300, 230), (394, 246), (388, 276), (344, 268),
        (334, 336), (312, 326), (300, 356), (288, 326), (266, 336), (256, 268), (212, 276)
    ], fill="white", sw=3.6))
    # Winged helmet wing-mount medallions
    for wx in (224, 376):
        s.append(oval(wx, 232, 16, 16, fill="white", sw=2.8))
        s.append(oval(wx, 232, 7, 7, fill="white", sw=2.0))
    return s


def draw_99_world_tree_yggdrasil():
    """99. World Tree Yggdrasil — monumental cosmic tree with braided roots, celestial orbs & summit eagle."""
    s = []
    page_frame(s, "double")

    # Outer Sacred Celestial Mandala Ring framing the cosmic canopy
    s.append(oval(300, 286, 224, 212, fill="none", sw=3.2))
    s.append(oval(300, 286, 204, 192, fill="none", sw=2.2))

    # Flanking Sun & Crescent Moon nestled in cosmic branches
    s.append(oval(122, 134, 34, 34, fill="white", sw=3.0))
    s.append(poly(star_pts(122, 134, 48, 32, 12, 0), fill="none", sw=2.2))
    s.append(crescent_moon_poly(476, 134, 34, sw=3.0))
    for sx, sy in ((82, 244), (518, 244), (104, 434), (496, 434)):
        s.append(poly(star_pts(sx, sy, 14, 6, 4, 0), fill="white", sw=2.2))

    # Subterranean Well of Urd Ringed Pool & Runestones at Bottom
    s.append(oval(300, 686, 206, 56, fill="white", sw=3.6))
    s.append(oval(300, 686, 152, 36, fill="white", sw=2.6))
    s.append(oval(300, 686, 88, 20, fill="white", sw=2.2))
    for rx, ry in ((114, 636), (486, 636)):
        s.append(poly([(rx - 22, ry + 34), (rx - 14, ry - 26), (rx + 14, ry - 26), (rx + 22, ry + 34)], fill="white", sw=3.0))
        _rune_diamond(s, rx, ry + 4, 11, sw=2.0)

    # Back Outer Cosmic Canopy Clusters (layered behind main boughs)
    _leaf_canopy(s, 142, 276, 84, 54, sw=3.4)
    _leaf_canopy(s, 458, 276, 84, 54, sw=3.4)
    _leaf_canopy(s, 206, 194, 90, 56, sw=3.4)
    _leaf_canopy(s, 394, 194, 90, 56, sw=3.4)
    _leaf_canopy(s, 300, 164, 104, 62, sw=3.6)

    # Braided Sweeping Roots Embracing the Well of Urd
    root_paths = [
        [(252, 542), (194, 598), (118, 646), (88, 694)],
        [(274, 554), (236, 624), (178, 676), (144, 718)],
        [(300, 562), (288, 636), (300, 718)],
        [(326, 554), (364, 624), (422, 676), (456, 718)],
        [(348, 542), (406, 598), (482, 646), (512, 694)],
    ]
    for rp in root_paths:
        s.append(ribbon(rp, [24, 18, 12, 6], fill="white", sw=3.4))

    # Mighty Twisting Intertwined Cosmic Tree Trunk & Sweeping Boughs
    s.append(smooth_poly([
        (232, 316), (368, 316), (344, 444), (374, 566), (226, 566), (256, 444)
    ], fill="white", sw=4.2))
    # Organic curved boughs fanning into canopy clusters
    for side in (-1, 1):
        s.append(ribbon([(300 + side * 38, 344), (300 + side * 112, 314), (300 + side * 164, 278)], [24, 15, 7], fill="white", sw=3.4))
        s.append(ribbon([(300 + side * 24, 330), (300 + side * 78, 274), (300 + side * 108, 224)], [20, 12, 6], fill="white", sw=3.2))
    # Foreground Center Canopy Dome tucking neatly over trunk crown
    _leaf_canopy(s, 300, 266, 98, 54, sw=3.4)
    # Braided Celtic-Norse trunk swirl ribbons
    s.extend(open_curve([(256, 336), (318, 412), (264, 496), (312, 562)], sw=3.0))
    s.extend(open_curve([(344, 336), (282, 412), (336, 496), (288, 562)], sw=3.0))

    # Glowing Nine-Realms Runic Heart Medallion in Trunk Center
    s.append(oval(300, 444, 38, 46, fill="white", sw=3.4))
    s.append(poly(star_pts(300, 444, 26, 12, 6, 30), fill="white", sw=2.4))
    s.append(oval(300, 444, 9, 9, fill="white", sw=2.0))

    # Mythic Summit Eagle Perched Proudly Atop Yggdrasil Crown (x=300, y=104)
    s.append(smooth_poly([(264, 108), (192, 64), (218, 124), (274, 126)], fill="white", sw=3.0))
    s.append(smooth_poly([(336, 108), (408, 64), (382, 124), (326, 126)], fill="white", sw=3.0))
    s.append(oval(300, 114, 24, 28, fill="white", sw=3.2))
    s.append(oval(300, 82, 16, 15, fill="white", sw=3.0))
    s.append(poly([(308, 78), (326, 86), (308, 92)], fill="white", sw=2.4))
    s.append(oval(304, 80, 3.2, 3.2, fill="#111111", sw=0))

    # Flanking Realm Clouds
    cloud_scroll(s, 126, 514, 0.80, sw=2.8)
    cloud_scroll(s, 474, 514, 0.80, sw=2.8)
    return s


def draw_100_sovereign_dragon_crown():
    """100. Sovereign Dragon Crown — grand finale jeweled crown with twin dragons & crossed scepters."""
    s = []
    page_frame(s, "scroll")

    # Crossed Royal Ceremonial Scepters Behind Cushion & Crown
    for side in (-1, 1):
        s.append(ribbon([(300 - side * 196, 686), (300 + side * 184, 142)], [10, 10], fill="white", sw=3.4))
        fx, fy = 300 + side * 190, 134
        s.append(poly(star_pts(fx, fy, 30, 14, 8, 0), fill="white", sw=2.8))
        s.append(oval(fx, fy, 10, 10, fill="white", sw=2.2))

    # Radiant Starburst Aura Crowning Top Gem
    for k in range(11):
        a = math.radians(-165 + k * 15)
        s.append(line(300 + math.cos(a) * 62, 232 + math.sin(a) * 62, 300 + math.cos(a) * 144, 232 + math.sin(a) * 144, sw=2.4))

    # Plump Royal Velvet Cushion Pillow with Corner Gold Tassels
    s.append(smooth_poly([
        (82, 548), (184, 514), (416, 514), (518, 548),
        (502, 684), (384, 718), (216, 718), (98, 684)
    ], fill="white", sw=4.2))
    # Braided gold trim cord along pillow edge
    s.append(smooth_poly([
        (112, 566), (196, 536), (404, 536), (488, 566),
        (474, 666), (376, 694), (224, 694), (126, 666)
    ], fill="none", sw=2.6))
    # Corner tassels
    for tx, ty in ((82, 564), (518, 564), (96, 694), (504, 694)):
        s.append(oval(tx, ty, 12, 12, fill="white", sw=2.8))
        s.append(poly([(tx - 10, ty + 10), (tx + 10, ty + 10), (tx + 16, ty + 38), (tx - 16, ty + 38)], fill="white", sw=2.6))
    # Central embroidered heraldic emblem on front of cushion
    s.append(poly(star_pts(300, 624, 34, 16, 8, 0), fill="white", sw=2.6))
    s.append(oval(300, 624, 12, 12, fill="white", sw=2.2))

    # GRAND SOVEREIGN DRAGON CROWN RESTING ON CUSHION
    # Inner Velvet Dome Cap inside Crown Arches
    s.append(smooth_poly([
        (154, 424), (178, 306), (300, 266), (422, 306), (446, 424)
    ], fill="white", sw=3.6))
    # Four Jeweled Crown Arches curving up to Central Sovereign Diamond
    for side in (-1, 1):
        s.append(ribbon([
            (300 + side * 144, 412), (300 + side * 124, 286), (300 + side * 24, 232)
        ], [16, 13, 10], fill="white", sw=3.4))
        s.append(ribbon([
            (300 + side * 78, 412), (300 + side * 64, 294), (300 + side * 12, 236)
        ], [14, 11, 9], fill="white", sw=3.2))

    # Twin Facing Sculpted Heraldic Dragon Crests Clasping Central Spire
    for side in (-1, 1):
        # Dragon curved neck + head facing inward toward central gem
        s.append(ribbon([
            (300 + side * 168, 416),
            (300 + side * 196, 336),
            (300 + side * 156, 266),
            (300 + side * 86, 256),
        ], [22, 18, 15, 11], fill="white", sw=3.4))
        # Dragon wing flare on outer side
        s.append(poly([
            (300 + side * 176, 366),
            (300 + side * 238, 294),
            (300 + side * 224, 376),
            (300 + side * 172, 416),
        ], fill="white", sw=3.2))
        s.append(line(300 + side * 176, 384, 300 + side * 224, 336, sw=2.2))
        # Dragon crest head + horn + eye
        hx, hy = 300 + side * 84, 256
        s.append(smooth_poly([
            (hx + side * 24, hy - 14),
            (hx - side * 24, hy - 6),
            (hx - side * 22, hy + 14),
            (hx + side * 22, hy + 16),
        ], fill="white", sw=3.0))
        s.append(line(hx + side * 14, hy - 12, hx + side * 34, hy - 34, sw=2.6))
        s.append(oval(hx, hy, 4, 4, fill="#111111", sw=0))

    # Towering Faceted Sovereign Diamond & Crossed Finial at Crown Summit
    faceted_gem(s, 300, 198, 34, 52, sw=3.8)
    s.append(poly(star_pts(300, 122, 26, 11, 4, 0), fill="white", sw=2.8))

    # Broad Heavy Gold Crown Circlet Band with Fleur-de-lis Battlements & Gems
    s.append(smooth_poly([
        (132, 424), (300, 404), (468, 424), (452, 526), (300, 548), (148, 526)
    ], fill="white", sw=4.4))
    # Upper & lower raised pearl trim bands
    s.extend(open_curve([(140, 448), (300, 430), (460, 448)], sw=3.0))
    s.extend(open_curve([(146, 504), (300, 522), (454, 504)], sw=3.0))
    # Five Large Inset Crown Jewels around Circlet
    faceted_gem(s, 300, 476, 22, 28, sw=3.2)
    for gx, gy in ((224, 472), (376, 472)):
        s.append(oval(gx, gy, 18, 22, fill="white", sw=3.0))
        s.append(oval(gx, gy, 9, 11, fill="white", sw=2.2))
    for gx, gy in ((168, 466), (432, 466)):
        s.append(poly(reg_poly(gx, gy, 15, 4, 0), fill="white", sw=2.8))
    return s


PART_5_ITEMS = [
    ("Three-Headed Cerberus", "Underworld & Elemental Titans", draw_81_three_headed_cerberus),
    ("Serpent-Crowned Medusa", "Underworld & Elemental Titans", draw_82_serpent_crowned_medusa),
    ("One-Eyed Forge Cyclops", "Underworld & Elemental Titans", draw_83_one_eyed_forge_cyclops),
    ("Desert Sandworm Colossus", "Underworld & Elemental Titans", draw_84_desert_sandworm_colossus),
    ("Lava Magma Salamander", "Underworld & Elemental Titans", draw_85_lava_magma_salamander),
    ("Frost Glacier Yeti", "Underworld & Elemental Titans", draw_86_frost_glacier_yeti),
    ("Storm Cloud Djinn", "Underworld & Elemental Titans", draw_87_storm_cloud_djinn),
    ("Clockwork Stone Colossus", "Underworld & Elemental Titans", draw_88_clockwork_stone_colossus),
    ("Obsidian Shadow Gargantua", "Underworld & Elemental Titans", draw_89_obsidian_shadow_gargantua),
    ("Pharaoh Anubis Jackal", "Underworld & Elemental Titans", draw_90_pharaoh_anubis_jackal),
    ("Sword in the Anvil Stone", "Mythic Realms & Relics", draw_91_sword_in_anvil_stone),
    ("Wizard's Arcane Spellbook", "Mythic Realms & Relics", draw_92_wizards_arcane_spellbook),
    ("Floating Sky Island Castle", "Mythic Realms & Relics", draw_93_floating_sky_island_castle),
    ("Runic Portal Archway", "Mythic Realms & Relics", draw_94_runic_portal_archway),
    ("Enchanted Crystal Goblet", "Mythic Realms & Relics", draw_95_enchanted_crystal_goblet),
    ("Alchemist's Potion Laboratory", "Mythic Realms & Relics", draw_96_alchemists_potion_laboratory),
    ("Sunken Atlantis Temple", "Mythic Realms & Relics", draw_97_sunken_atlantis_temple),
    ("Valkyrie Winged Helm & Shield", "Mythic Realms & Relics", draw_98_valkyrie_winged_helm_shield),
    ("World Tree Yggdrasil", "Mythic Realms & Relics", draw_99_world_tree_yggdrasil),
    ("Sovereign Dragon Crown", "Mythic Realms & Relics", draw_100_sovereign_dragon_crown),
]
