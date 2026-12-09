#!/usr/bin/env python3
"""
Bundle 18: Mythical Creatures & Legends — Part 1 (Drawings 1–20 of 100).

20 genuinely bespoke, hand-authored Hard-level black-and-white vector illustrations:
  - 01..10: Dragons & Drakes (10 completely distinct dragon species, poses & habitats)
  - 11..20: Phoenixes & Solar Birds (10 completely distinct mythic birds & aerial scenes)

Zero recycled templates, zero label-only variants.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
    oval,
    rrect,
    poly,
    line,
    arc,
    rot_oval,
    smooth_poly,
    ribbon,
    open_curve,
    star_pts,
    reg_poly,
    page_frame,
    mythic_eye,
    crescent_moon_poly,
    bat_wing,
    feathered_wing_fan,
    cloud_scroll,
    flame_plume,
    faceted_gem,
    scale_arcs_in_oval,
    lotus_blossom,
    peacock_feather,
)


# ===========================================================================
# DRAGONS & DRAKES (01–10)
# ===========================================================================

def draw_01_armored_castle_dragon():
    """Side-profile medieval armored dragon perched atop crenellated castle battlements."""
    s = []
    page_frame(s, "arch")
    # Night sky moon & stars
    s.append(crescent_moon_poly(126, 152, 46, sw=3.5))
    for sx, sy, sr in ((208, 128, 13), (464, 146, 15), (496, 212, 10)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 5, -90), sw=2.5))
    # Distant turret spire with heraldic pennant
    s.append(rrect(448, 324, 62, 198, 4, sw=3.5))
    s.append(poly([(440, 324), (479, 242), (518, 324)], sw=3.5))
    s.append(line(479, 242, 479, 198, sw=3.0))
    s.append(poly([(479, 198), (528, 212), (479, 226)], sw=2.8))
    s.append(rrect(468, 356, 22, 44, 11, sw=2.8))
    # Main stone battlement wall at base
    s.append(rrect(48, 542, 504, 196, 6, sw=4.0))
    for bx in range(56, 510, 68):
        s.append(rrect(bx, 508, 44, 38, 4, sw=3.5))
    # Stone brick courses
    for row, by in enumerate((576, 616, 656, 696)):
        s.append(line(48, by, 552, by, sw=2.2))
        offset = 34 if row % 2 else 0
        for vx in range(88 + offset, 520, 74):
            s.append(line(vx, by, vx, by + 40, sw=2.2))
    # Arched wooden portcullis gate centered under dragon
    s.append(rrect(244, 606, 112, 132, 52, sw=3.5))
    for gx in (272, 300, 328):
        s.append(line(gx, 616, gx, 738, sw=2.5))
    # Dragon's sweeping back wing (left) & foreground wing (right)
    bat_wing(s, 232, 368, side=-1, span=178, lift=-132, fingers=4, sw=3.5)
    bat_wing(s, 286, 358, side=1, span=188, lift=-116, fingers=4, sw=3.5)
    # Coiling spiked tail wrapping down left side of castle wall
    s.append(ribbon(
        [(208, 466), (132, 488), (94, 544), (138, 594), (194, 578)],
        [20, 15, 11, 8, 5], sw=3.5
    ))
    s.append(poly([(190, 578), (228, 562), (218, 596)], sw=3.2))  # Tail spade
    # Muscular standing dragon torso (side-profile facing right)
    s.append(smooth_poly([
        (194, 446), (232, 376), (316, 364), (356, 412),
        (344, 482), (272, 502), (204, 488)
    ], sw=4.0))
    # Segmented belly plates
    for py in (398, 424, 450, 474):
        s.append(arc(312, py, 36, 12, 10, 140, sw=2.6))
    # Armored haunch & hind leg + clawed foot gripping battlements
    s.append(rot_oval(224, 474, 42, 30, 22, sw=3.5))
    s.append(poly([(198, 496), (236, 496), (242, 536), (186, 536)], sw=3.5))
    for cx in (194, 212, 230):
        s.append(poly([(cx, 534), (cx + 12, 534), (cx + 8, 554)], sw=2.8))
    # Strong foreleg perched on merlon
    s.append(poly([(308, 468), (344, 468), (356, 534), (316, 534)], sw=3.5))
    for cx in (320, 336, 352):
        s.append(poly([(cx, 532), (cx + 12, 532), (cx + 10, 552)], sw=2.8))
    # Long S-curved neck with dorsal spine plates
    neck_pts = [(302, 378), (324, 314), (308, 254), (348, 224)]
    s.append(ribbon(neck_pts, [26, 22, 19, 17], sw=4.0))
    for sx, sy in ((296, 344), (294, 306), (290, 270), (306, 234)):
        s.append(poly([(sx, sy), (sx - 24, sy - 10), (sx + 4, sy - 18)], sw=2.8))
    # Fierce dragon head facing right + sweeping swept-back horns + jaw flames
    s.append(smooth_poly([
        (326, 206), (374, 192), (438, 214), (446, 234),
        (392, 246), (426, 260), (416, 274), (342, 266), (320, 238)
    ], sw=4.0))
    # Sweeping horns
    s.append(ribbon([(342, 204), (304, 152), (268, 134)], [9, 6, 2.5], sw=3.2))
    s.append(ribbon([(364, 198), (344, 146), (318, 122)], [8, 5.5, 2.5], sw=3.2))
    mythic_eye(s, 366, 218, rx=12, ry=6.5, dir_x=1, sw=2.8)
    # Teeth & nostril
    for tx in (392, 408, 424):
        s.append(poly([(tx, 238), (tx + 8, 238), (tx + 4, 252)], sw=2.2))
    s.append(oval(426, 218, 4, 3, fill="#111111", sw=0))
    # Fiery breath puff to right
    flame_plume(s, 444, 246, 540, 228, width=22, sw=3.0)
    return s


def draw_02_eastern_cloud_lung():
    """Sinuous Chinese Celestial Lung Dragon weaving through layered clouds with flaming pearl."""
    s = []
    page_frame(s, "scroll")
    # Background auspicious clouds
    cloud_scroll(s, 142, 162, scale=0.88, sw=3.0)
    cloud_scroll(s, 464, 232, scale=0.92, sw=3.0)
    cloud_scroll(s, 138, 492, scale=0.95, sw=3.0)
    cloud_scroll(s, 448, 616, scale=0.95, sw=3.0)
    # Sacred Flaming Pearl of Wisdom in upper-right
    s.append(oval(456, 144, 34, 34, sw=3.5))
    s.append(oval(456, 144, 18, 18, sw=2.5))
    for deg in range(0, 360, 45):
        rad = math.radians(deg)
        flame_plume(
            s,
            456 + math.cos(rad) * 32, 144 + math.sin(rad) * 32,
            456 + math.cos(rad) * 62, 144 + math.sin(rad) * 62,
            width=8, sw=2.4
        )
    # Huge S-curved serpentine dragon body across the whole page
    body_cl = [
        (206, 212), (326, 232), (412, 312), (324, 396),
        (178, 434), (168, 544), (314, 594), (446, 682), (326, 708)
    ]
    s.append(ribbon(body_cl, [24, 28, 30, 28, 26, 24, 20, 14, 7], sw=4.0))
    # Cross-segmented belly bands & dorsal fin ridges along body
    for idx in range(len(body_cl) - 1):
        p1, p2 = body_cl[idx], body_cl[idx + 1]
        for f in (0.33, 0.67):
            mx = p1[0] + (p2[0] - p1[0]) * f
            my = p1[1] + (p2[1] - p1[1]) * f
            dx, dy = p2[0] - p1[0], p2[1] - p1[1]
            L = math.hypot(dx, dy) or 1.0
            nx, ny = -dy / L, dx / L
            s.append(line(mx - nx * 20, my - ny * 20, mx + nx * 20, my + ny * 20, sw=2.4))
            # Flame dorsal fin crest
            s.append(poly([
                (mx + nx * 22, my + ny * 22),
                (mx + nx * 42 - (dx / L) * 10, my + ny * 42 - (dy / L) * 10),
                (mx + nx * 24 + (dx / L) * 14, my + ny * 24 + (dy / L) * 14),
            ], sw=2.4))
    # Fan tail plume at bottom center-left
    for ang in (145, 175, 205):
        rad = math.radians(ang)
        s.append(rot_oval(318 + math.cos(rad) * 34, 706 + math.sin(rad) * 34, 34, 14, ang, sw=3.0))
    # Four clawed dragon limbs reaching out
    for lx, ly, dx, dy in (
        (366, 264, 56, -42),
        (246, 378, -58, -28),
        (214, 536, -54, 44),
        (376, 616, 64, -30),
    ):
        s.append(ribbon([(lx, ly), (lx + dx * 0.55, ly + dy * 0.55), (lx + dx, ly + dy)], [12, 9, 6], sw=3.2))
        ex, ey = lx + dx, ly + dy
        for ca in (-36, -12, 12, 36):
            rad = math.radians(math.degrees(math.atan2(dy, dx)) + ca)
            s.append(line(ex, ey, ex + math.cos(rad) * 24, ey + math.sin(rad) * 24, sw=2.8))
    # Ornate Whiskered Eastern Dragon Head (upper left facing right toward pearl)
    s.append(smooth_poly([
        (114, 212), (144, 176), (206, 174), (242, 204),
        (232, 246), (174, 258), (118, 244)
    ], sw=4.0))
    # Stag-like branching imperial antlers
    s.append(ribbon([(164, 182), (142, 114), (112, 84)], [7, 5, 2.5], sw=3.0))
    s.append(line(142, 114, 176, 94, sw=3.0))
    s.append(ribbon([(196, 178), (206, 108), (236, 78)], [7, 5, 2.5], sw=3.0))
    s.append(line(206, 108, 182, 86, sw=3.0))
    # Flowing dragon mane & long sweeping whiskers
    for my in (188, 206, 224, 242):
        s.append(rot_oval(122, my, 24, 10, -25, sw=2.6))
    s.extend(open_curve([(232, 216), (294, 176), (344, 188), (376, 162)], sw=3.0))
    s.extend(open_curve([(228, 236), (288, 266), (342, 252)], sw=3.0))
    mythic_eye(s, 188, 206, rx=13, ry=8, dir_x=1, sw=2.8)
    s.append(oval(224, 204, 7, 5, sw=2.4))
    return s


def draw_03_twin_headed_wyvern():
    """Symmetrical two-headed fire wyvern perched on jagged volcanic peak breathing twin flames."""
    s = []
    page_frame(s, "double")
    # Jagged volcanic mountain crags at bottom
    s.append(poly([(44, 744), (126, 616), (218, 654), (300, 588), (382, 654), (474, 616), (556, 744)], sw=4.0))
    s.append(line(300, 588, 274, 744, sw=2.5))
    s.append(line(300, 588, 336, 744, sw=2.5))
    s.append(line(126, 616, 164, 744, sw=2.5))
    s.append(line(474, 616, 436, 744, sw=2.5))
    # Huge symmetrical outstretched wyvern wings
    bat_wing(s, 252, 396, side=-1, span=214, lift=-136, fingers=4, sw=3.8)
    bat_wing(s, 348, 396, side=1, span=214, lift=-136, fingers=4, sw=3.8)
    # Coiled barbed tail looping behind rocky perch
    s.append(ribbon([(300, 526), (242, 616), (306, 668), (394, 646), (434, 594)], [16, 12, 10, 7, 4], sw=3.4))
    s.append(poly([(434, 594), (464, 566), (458, 608)], sw=3.0))
    # Broad heraldic wyvern torso & chest shield scales
    s.append(oval(300, 446, 68, 94, sw=4.0))
    scale_arcs_in_oval(s, 300, 448, 60, 82, rows=5, sw=2.5)
    # Two powerful taloned hind legs gripping the summit
    for side in (-1, 1):
        s.append(rot_oval(300 + side * 46, 524, 34, 24, side * 35, sw=3.5))
        s.append(poly([
            (300 + side * 36, 540), (300 + side * 64, 540),
            (300 + side * 74, 596), (300 + side * 40, 596)
        ], sw=3.5))
        for k in (-1, 0, 1):
            tx = 300 + side * 56 + k * 14
            s.append(poly([(tx - 5, 594), (tx + 5, 594), (tx, 616)], sw=2.6))
    # Diverging Twin Serpentine Necks & Heads
    for side in (-1, 1):
        npts = [
            (300 + side * 24, 372),
            (300 + side * 56, 294),
            (300 + side * 88, 224),
            (300 + side * 124, 188),
        ]
        s.append(ribbon(npts, [22, 18, 16, 14], sw=3.8))
        # Neck armor plates
        for fx, fy in ((44, 326), (68, 268), (94, 222)):
            s.append(line(300 + side * (fx - 14), fy, 300 + side * (fx + 14), fy + 8, sw=2.4))
        # Head facing outward
        hx = 300 + side * 144
        hy = 186
        s.append(smooth_poly([
            (hx - side * 34, hy - 22), (hx + side * 14, hy - 28),
            (hx + side * 58, hy - 4), (hx + side * 44, hy + 18),
            (hx + side * 12, hy + 14), (hx + side * 36, hy + 34),
            (hx - side * 24, hy + 28)
        ], sw=3.8))
        # Twin curved horns on each head
        s.append(ribbon([
            (hx - side * 12, hy - 24),
            (hx - side * 36, hy - 74),
            (hx - side * 66, hy - 94)
        ], [7, 4.5, 2], sw=3.0))
        mythic_eye(s, hx + side * 8, hy - 6, rx=10, ry=6, dir_x=side, sw=2.6)
        # Twin roaring fire plumes crossing in top sky!
        flame_plume(s, hx + side * 44, hy + 14, 300 + side * 242, 114, width=22, sw=2.8)
    # Central glowing star emblem between the two necks
    s.append(poly(star_pts(300, 214, 36, 15, 8, 0), sw=3.0))
    s.append(oval(300, 214, 12, 12, sw=2.5))
    return s


def draw_04_sleeping_treasure_dragon():
    """Peaceful curled-up dragon sleeping around a glittering hoard inside a stalactite cavern."""
    s = []
    page_frame(s, "clean")
    # Cavern arched ceiling with jagged stalactites
    s.append(poly([
        (26, 26), (574, 26), (574, 246),
        (524, 174), (484, 256), (434, 146), (386, 224),
        (336, 118), (288, 212), (240, 126), (186, 232),
        (134, 154), (82, 246), (26, 198)
    ], sw=3.5))
    # Pile of treasure coins & jewels forming a curved mound across the lower half
    s.append(smooth_poly([
        (46, 738), (66, 616), (174, 546), (300, 524),
        (434, 552), (536, 622), (554, 738)
    ], sw=3.8))
    # Open iron-bound treasure chest overflowing on lower-right
    s.append(rrect(396, 608, 126, 86, 8, sw=3.5))
    s.append(poly([(396, 608), (416, 554), (540, 566), (522, 608)], sw=3.5))
    s.append(rrect(448, 636, 24, 28, 4, sw=2.8))  # Lock plate
    s.append(line(426, 608, 426, 694, sw=2.6))
    s.append(line(492, 608, 492, 694, sw=2.6))
    # Royal goblet & faceted gemstones tucked in treasure mound
    faceted_gem(s, 126, 668, rx=22, ry=28, sw=3.0)
    faceted_gem(s, 294, 684, rx=26, ry=22, sw=3.0)
    # Crown on the treasure pile
    s.append(poly([
        (178, 664), (170, 618), (200, 638), (218, 606),
        (236, 638), (266, 618), (258, 664)
    ], sw=3.2))
    # Scattered gold coins
    for cx, cy in (
        (96, 706), (156, 712), (206, 696), (248, 716), (346, 712),
        (376, 676), (344, 638), (434, 594), (476, 592), (512, 714)
    ):
        s.append(oval(cx, cy, 16, 11, sw=2.6))
        s.append(oval(cx, cy, 8, 5, sw=2.0))
    # Curled sleeping dragon body wrapped protectively around the top of the hoard
    s.append(ribbon(
        [(142, 486), (118, 376), (212, 294), (358, 288), (464, 366), (456, 486), (348, 554), (214, 542)],
        [34, 42, 46, 44, 38, 30, 22, 13], sw=4.0
    ))
    # Folded sleepy bat wing draped over dragon's back
    s.append(smooth_poly([
        (214, 314), (308, 236), (416, 268), (446, 368),
        (376, 388), (318, 364), (254, 382)
    ], sw=3.8))
    for rx, ry in ((308, 236), (376, 256), (416, 268)):
        s.append(line(276, 336, rx, ry, sw=2.8))
    # Belly ridges along inner coil
    for cx, cy in ((192, 366), (242, 338), (302, 334), (366, 348), (414, 404)):
        s.append(arc(cx, cy, 24, 14, 20, 140, sw=2.5))
    # Resting dragon head tucked peacefully on forepaws at lower-left
    s.append(smooth_poly([
        (134, 456), (206, 434), (284, 458), (294, 496),
        (246, 524), (166, 522), (126, 492)
    ], sw=4.0))
    # Closed serene sleeping eye arc + gentle smoke curl from nostril
    s.append(arc(224, 474, 20, 12, 10, 160, sw=3.2))
    s.append(ribbon([(172, 446), (118, 412), (82, 424)], [8, 5, 2], sw=3.0))
    s.append(ribbon([(196, 438), (154, 396), (118, 396)], [7, 4.5, 2], sw=3.0))
    # Peaceful smoke rings rising from nose
    s.append(oval(304, 454, 10, 8, sw=2.4))
    s.append(oval(322, 426, 15, 11, sw=2.4))
    s.append(oval(344, 392, 20, 14, sw=2.4))
    return s


def draw_05_frost_crystal_wyrm():
    """Geometric ice-dragon rising vertically out of jagged hexagonal glaciers with crystal wings."""
    s = []
    page_frame(s, "corners")
    # Intricate snowflake medallions in arctic sky
    for sx, sy, sr in ((118, 146, 34), (484, 156, 38), (108, 336, 22), (492, 346, 22)):
        for k in range(6):
            rad = math.radians(k * 60)
            s.append(line(sx, sy, sx + math.cos(rad) * sr, sy + math.sin(rad) * sr, sw=2.6))
            mx, my = sx + math.cos(rad) * sr * 0.62, sy + math.sin(rad) * sr * 0.62
            for da in (-40, 40):
                ar = math.radians(k * 60 + da)
                s.append(line(mx, my, mx + math.cos(ar) * sr * 0.3, my + math.sin(ar) * sr * 0.3, sw=2.0))
        s.append(poly(reg_poly(sx, sy, sr * 0.28, 6, 0), sw=2.2))
    # Jagged hexagonal ice crystal fortress spires at bottom
    crystal_specs = [
        (86, 536, 56, 212), (164, 596, 66, 152), (434, 586, 68, 162),
        (514, 524, 54, 224), (242, 644, 116, 104),
    ]
    for cx, top_y, w, h in crystal_specs:
        hw = w * 0.5
        s.append(poly([
            (cx, top_y), (cx + hw, top_y + 38), (cx + hw, top_y + h),
            (cx - hw, top_y + h), (cx - hw, top_y + 38)
        ], sw=3.5))
        s.append(line(cx, top_y, cx, top_y + h, sw=2.4))
        s.append(line(cx - hw, top_y + 38, cx + hw, top_y + 38, sw=2.2))
    # Faceted Crystal Prism Wings (distinct angular shard fans — NOT smooth bat wings!)
    for side in (-1, 1):
        for k in range(5):
            ang = math.radians((-32 + k * 24) if side > 0 else (212 - k * 24))
            length = 216 - k * 22
            bx, by = 300 + side * 44, 386
            tx, ty = bx + math.cos(ang) * length, by + math.sin(ang) * length
            perp = ang + math.pi / 2.0
            hw = 17 - k * 1.4
            mx, my = bx + math.cos(ang) * (length * 0.62), by + math.sin(ang) * (length * 0.62)
            s.append(poly([
                (bx, by),
                (mx + math.cos(perp) * hw, my + math.sin(perp) * hw),
                (tx, ty),
                (mx - math.cos(perp) * hw, my - math.sin(perp) * hw),
            ], sw=3.2))
            s.append(line(bx, by, tx, ty, sw=2.2))
    # Upright angular crystalline Wyrm body rising from glacier center
    s.append(poly([
        (234, 654), (218, 486), (254, 344), (346, 344), (382, 486), (366, 654)
    ], sw=4.0))
    # Diamond ice-armor chest plates down center
    for iy in (392, 456, 520, 584):
        s.append(poly([(300, iy - 30), (344, iy), (300, iy + 30), (256, iy)], sw=3.0))
        s.append(poly([(300, iy - 15), (322, iy), (300, iy + 15), (278, iy)], sw=2.2))
    # Faceted angular Wyrm head & icicle beard crown
    s.append(poly([
        (300, 152), (366, 214), (344, 304), (300, 346), (256, 304), (234, 214)
    ], sw=4.0))
    # Geometric crown of 5 tall ice crystal horns
    for dx, hy, w in ((-56, 108, 16), (-26, 86, 18), (0, 68, 22), (26, 86, 18), (56, 108, 16)):
        s.append(poly([
            (300 + dx - w, 206), (300 + dx, hy), (300 + dx + w, 206)
        ], sw=3.2))
        s.append(line(300 + dx, hy, 300 + dx, 206, sw=2.2))
    # Piercing diamond eyes & icicle chin spikes
    for side in (-1, 1):
        s.append(poly([
            (300 + side * 16, 246), (300 + side * 36, 232),
            (300 + side * 52, 246), (300 + side * 34, 258)
        ], sw=3.0))
        s.append(oval(300 + side * 34, 245, 5, 8, fill="#111111", sw=0))
    for bx, bl in ((266, 38), (288, 52), (312, 52), (334, 38)):
        s.append(poly([(bx - 9, 314), (bx + 9, 314), (bx, 314 + bl)], sw=2.6))
    return s


def draw_06_five_headed_hydra():
    """Legendary Five-Headed Swamp Hydra rising from bubbling marsh reeds with 5 distinct necks."""
    s = []
    page_frame(s, "clean")
    # Swamp marsh horizon, cattails & hanging willow tendrils
    s.append(line(36, 616, 564, 616, sw=3.2))
    for rx in (72, 104, 496, 528):
        s.append(line(rx, 744, rx, 514, sw=3.0))
        s.append(rrect(rx - 8, 492, 16, 54, 8, sw=3.0))
        s.append(line(rx, 492, rx, 468, sw=2.5))
    # Water ripples & lily pads at bottom
    for wy in (644, 686, 724):
        for wx in range(74, 540, 76):
            s.append(arc(wx, wy, 36, 12, 180, 180, sw=2.5))
    # Heavy scaled swamp Hydra torso partially submerged
    s.append(smooth_poly([
        (158, 626), (176, 506), (254, 444), (346, 444),
        (424, 506), (442, 626), (300, 646)
    ], sw=4.2))
    scale_arcs_in_oval(s, 300, 546, 124, 84, rows=4, sw=2.6)
    # 5 Distinct Radiating Serpentine Necks & Fierce Heads!
    neck_configs = [
        # (centerline, head_x, head_y, face_dir)
        ([(214, 488), (132, 412), (98, 316), (112, 232)], 104, 214, -1),
        ([(246, 466), (194, 356), (186, 242), (196, 152)], 192, 134, -1),
        ([(300, 456), (294, 336), (306, 224), (300, 124)], 300, 102, 0),
        ([(354, 466), (406, 356), (414, 242), (404, 152)], 408, 134, 1),
        ([(386, 488), (468, 412), (502, 316), (488, 232)], 496, 214, 1),
    ]
    for cl, hx, hy, fdir in neck_configs:
        s.append(ribbon(cl, [20, 16, 14, 11], sw=3.6))
        # Neck cross-rings for flood-fill segments
        for k in range(1, len(cl)):
            mx = (cl[k - 1][0] + cl[k][0]) * 0.5
            my = (cl[k - 1][1] + cl[k][1]) * 0.5
            s.append(oval(mx, my, 12, 7, sw=2.2))
        if fdir == 0:
            # Center roaring front-facing head
            s.append(poly([(hx - 32, hy - 14), (hx, hy - 44), (hx + 32, hy - 14), (hx + 22, hy + 28), (hx - 22, hy + 28)], sw=3.6))
            s.append(poly([(hx - 24, hy - 26), (hx - 42, hy - 66), (hx - 10, hy - 34)], sw=2.8))
            s.append(poly([(hx + 24, hy - 26), (hx + 42, hy - 66), (hx + 10, hy - 34)], sw=2.8))
            mythic_eye(s, hx - 12, hy - 4, rx=8, ry=5, dir_x=-1, sw=2.4)
            mythic_eye(s, hx + 12, hy - 4, rx=8, ry=5, dir_x=1, sw=2.4)
        else:
            # Profile heads facing left or right
            s.append(smooth_poly([
                (hx - fdir * 26, hy - 22), (hx + fdir * 12, hy - 24),
                (hx + fdir * 46, hy - 2), (hx + fdir * 34, hy + 16),
                (hx + fdir * 8, hy + 12), (hx + fdir * 26, hy + 26),
                (hx - fdir * 22, hy + 22)
            ], sw=3.5))
            s.append(poly([
                (hx - fdir * 10, hy - 22),
                (hx - fdir * 36, hy - 56),
                (hx - fdir * 24, hy - 14)
            ], sw=2.6))
            mythic_eye(s, hx + fdir * 6, hy - 5, rx=8, ry=5, dir_x=fdir, sw=2.4)
            # Forked tongue
            s.append(line(hx + fdir * 38, hy + 10, hx + fdir * 58, hy + 14, sw=2.2))
            s.append(line(hx + fdir * 58, hy + 14, hx + fdir * 68, hy + 6, sw=2.0))
            s.append(line(hx + fdir * 58, hy + 14, hx + fdir * 68, hy + 22, sw=2.0))
    return s


def draw_07_sea_wing_leviathan_drake():
    """Aquatic dragon with manta-fin wings arching out of crashing waves near a cliff lighthouse."""
    s = []
    page_frame(s, "double")
    # Compass rose medallion in upper-left sky
    s.append(oval(116, 134, 46, 46, sw=3.0))
    s.append(poly(star_pts(116, 134, 42, 12, 8, 0), sw=2.6))
    s.append(oval(116, 134, 10, 10, sw=2.4))
    # Rocky cliff & striped lighthouse on far right horizon
    s.append(poly([(446, 514), (484, 412), (556, 396), (556, 544), (434, 544)], sw=3.4))
    s.append(poly([(486, 412), (496, 266), (528, 266), (538, 412)], sw=3.4))
    for ly in (306, 344, 380):
        s.append(line(492, ly, 532, ly, sw=2.4))
    s.append(rrect(492, 236, 40, 30, 4, sw=3.0))
    s.append(poly([(488, 236), (512, 206), (536, 236)], sw=3.0))
    # Sweeping aquatic manta-fin wings (curved fin rays instead of bat claws)
    for side, span in ((-1, 186), (1, 164)):
        s.append(smooth_poly([
            (272 + side * 24, 336),
            (272 + side * (span * 0.55), 224),
            (272 + side * span, 276),
            (272 + side * (span * 0.72), 386),
            (272 + side * 26, 406),
        ], sw=3.8))
        for k in range(1, 5):
            fx = 272 + side * (span * (0.28 + k * 0.16))
            fy = 252 + k * 24
            s.append(line(272 + side * 24, 356, fx, fy, sw=2.4))
    # Arching dolphin-like scaled dragon body leaping over waves
    body_cl = [(96, 544), (138, 426), (254, 356), (344, 326), (386, 246)]
    s.append(ribbon(body_cl, [14, 24, 38, 30, 18], sw=4.0))
    # Wide crescent whale-dragon tail fluke splashing on left
    s.append(smooth_poly([
        (96, 544), (48, 476), (76, 456), (124, 502),
        (164, 476), (144, 534)
    ], sw=3.6))
    # Sleek hydro-dragon head with fanned gill frills facing right
    s.append(smooth_poly([
        (356, 224), (402, 198), (464, 212), (452, 244),
        (398, 256), (354, 252)
    ], sw=4.0))
    for k in range(4):
        ang = math.radians(150 + k * 22)
        s.append(rot_oval(356 + math.cos(ang) * 26, 232 + math.sin(ang) * 26, 26, 9, 150 + k * 22, sw=2.6))
    mythic_eye(s, 404, 220, rx=11, ry=6.5, dir_x=1, sw=2.8)
    # Scale arcs on leaping arch
    scale_arcs_in_oval(s, 264, 368, 48, 32, rows=3, sw=2.4)
    # Dramatic layered curling ocean waves across entire lower third
    for row_idx, wy in enumerate((534, 602, 672)):
        s.append(smooth_poly([
            (38, 744), (38, wy),
            (116, wy - 36), (168, wy + 12),
            (248, wy - 44), (308, wy + 14),
            (388, wy - 40), (454, wy + 12),
            (524, wy - 32), (562, wy + 8),
            (562, 744)
        ], sw=3.5))
        for cx in (116, 248, 388, 514):
            s.append(oval(cx, wy - 12, 14, 14, sw=2.4))
    return s


def draw_08_moss_forest_dragon():
    """Gentle nature dragon striding left with tree-branch antlers, butterfly wings & mushrooms."""
    s = []
    page_frame(s, "scroll")
    # Lush woodland floor, curved ancient root & spotted toadstool mushrooms
    s.append(smooth_poly([(38, 738), (38, 636), (194, 594), (386, 614), (562, 576), (562, 738)], sw=3.8))
    for mx, my, mr in ((96, 654, 38), (154, 682, 24), (484, 638, 42), (434, 676, 22)):
        s.append(rrect(mx - mr * 0.28, my, mr * 0.56, mr * 0.95, 6, sw=3.0))
        s.append(arc(mx, my + 4, mr, mr * 0.65, 180, 180, sw=3.4))
        s.append(line(mx - mr, my + 4, mx + mr, my + 4, sw=3.0))
        s.append(oval(mx - mr * 0.35, my - mr * 0.25, mr * 0.16, mr * 0.14, sw=2.2))
        s.append(oval(mx + mr * 0.32, my - mr * 0.22, mr * 0.14, mr * 0.12, sw=2.2))
    # Fern fronds framing bottom corners
    for fx, fdir in ((74, 1), (526, -1)):
        for k in range(4):
            s.append(rot_oval(fx + fdir * (24 + k * 14), 564 - k * 24, 24, 9, fdir * (-30 + k * 8), sw=2.5))
    # Delicate Leaf-Veined Botanical Butterfly-Dragon Wings
    s.append(smooth_poly([
        (304, 396), (366, 214), (488, 198), (524, 294), (464, 384), (356, 412)
    ], sw=3.8))
    s.append(smooth_poly([
        (324, 416), (456, 396), (506, 476), (436, 526), (344, 464)
    ], sw=3.6))
    # Leaf midrib & veins inside wings
    s.append(line(324, 396, 496, 242, sw=3.0))
    for vx, vy in ((384, 342), (424, 306), (462, 272)):
        s.append(line(vx, vy, vx - 14, vy - 56, sw=2.2))
        s.append(line(vx, vy, vx + 48, vy + 18, sw=2.2))
    s.append(line(344, 434, 476, 466, sw=2.6))
    # Graceful quadrupedal forest dragon body facing LEFT
    s.append(smooth_poly([
        (208, 434), (274, 384), (382, 396), (422, 464),
        (386, 524), (254, 524), (194, 488)
    ], sw=4.0))
    # Vine-wrapped tail curling right with blooming lotus tip
    s.append(ribbon([(408, 476), (486, 504), (524, 556), (466, 588)], [16, 12, 9, 5], sw=3.4))
    lotus_blossom(s, 464, 582, scale=0.55, sw=2.6)
    # Four slender striding legs
    for lx in (218, 258, 356, 396):
        s.append(rrect(lx - 14, 504, 28, 108, 10, sw=3.5))
        s.append(oval(lx - 4, 612, 18, 10, sw=3.0))
    # Arched neck & gentle deer-like dragon head facing LEFT
    s.append(ribbon([(226, 434), (194, 356), (186, 286)], [24, 20, 16], sw=3.8))
    s.append(smooth_poly([
        (214, 266), (174, 254), (108, 278), (114, 308),
        (166, 316), (218, 298)
    ], sw=4.0))
    mythic_eye(s, 166, 280, rx=11, ry=7, dir_x=-1, sw=2.6)
    # Branching Living Oak Tree Antlers sprouting leaves & blossoms!
    for base_x, dir_x in ((184, -1), (206, 1)):
        s.append(ribbon([
            (base_x, 262), (base_x + dir_x * 26, 186), (base_x + dir_x * 64, 122)
        ], [7, 5, 2.5], sw=3.0))
        s.append(line(base_x + dir_x * 26, 186, base_x + dir_x * 68, 174, sw=2.8))
        s.append(line(base_x + dir_x * 46, 154, base_x + dir_x * 22, 114, sw=2.6))
        for lx, ly in (
            (base_x + dir_x * 64, 122),
            (base_x + dir_x * 68, 174),
            (base_x + dir_x * 22, 114),
        ):
            s.append(rot_oval(lx, ly, 18, 9, dir_x * 35, sw=2.4))
    # Floral wreath around neck
    for k in range(4):
        s.append(oval(188 + k * 14, 354 + k * 8, 12, 12, sw=2.5))
    return s


def draw_09_canyon_desert_dragon():
    """Muscular ram-horned canyon dragon crouched on stepped mesas under a blazing geometric sun."""
    s = []
    page_frame(s, "clean")
    # Blazing geometric Mayan/Southwest desert sun disk in upper center
    s.append(oval(300, 198, 96, 96, sw=3.8))
    s.append(oval(300, 198, 66, 66, sw=2.8))
    s.append(poly(star_pts(300, 198, 144, 102, 12, 0), sw=3.0))
    # Distant stepped red-rock canyon mesas & saguaro cacti
    s.append(poly([(38, 434), (96, 336), (184, 336), (218, 434)], sw=3.2))
    s.append(poly([(386, 434), (424, 314), (512, 314), (562, 434)], sw=3.2))
    # Saguaro cacti left & right
    for cx, cy in ((86, 486), (516, 476)):
        s.append(rrect(cx - 12, cy - 88, 24, 146, 12, sw=3.2))
        s.append(rrect(cx - 42, cy - 48, 30, 18, 8, sw=2.8))
        s.append(rrect(cx - 42, cy - 84, 16, 52, 8, sw=2.8))
        s.append(rrect(cx + 12, cy - 32, 30, 18, 8, sw=2.8))
        s.append(rrect(cx + 26, cy - 72, 16, 56, 8, sw=2.8))
    # Stepped canyon rock ledge across bottom
    s.append(poly([(36, 744), (36, 584), (168, 564), (426, 564), (564, 594), (564, 744)], sw=4.0))
    for ly in (624, 674, 714):
        s.append(line(44, ly, 556, ly, sw=2.4))
    # Heavy low crouched quadrupedal armored desert dragon facing right
    # Spined back crest + broad ribbed torso
    for sx in range(178, 370, 28):
        s.append(poly([(sx, 438), (sx + 14, 404), (sx + 26, 438)], sw=2.8))
    s.append(smooth_poly([
        (134, 488), (194, 428), (356, 424), (416, 476),
        (384, 544), (214, 548), (144, 526)
    ], sw=4.2))
    # Geometric diamond osteoderm armor tiles along flank
    for dx in (204, 254, 304, 354):
        s.append(poly([(dx, 454), (dx + 22, 484), (dx, 514), (dx - 22, 484)], sw=2.6))
    # Armored segmented rattle-tail curling low on left
    s.append(ribbon([(144, 504), (82, 534), (68, 608), (138, 636)], [18, 14, 11, 8], sw=3.6))
    for k in range(4):
        s.append(oval(146 + k * 14, 636, 9, 13, sw=2.6))
    # Short folded desert wings tucked close to flanks
    s.append(poly([(226, 444), (274, 356), (344, 386), (314, 456)], sw=3.5))
    s.append(line(274, 356, 266, 446, sw=2.4))
    s.append(line(274, 356, 304, 452, sw=2.4))
    # Heavy crouching fore & hind legs
    for lx in (176, 366):
        s.append(rrect(lx - 22, 508, 44, 68, 12, sw=3.8))
        for cx in (-14, 0, 14):
            s.append(poly([(lx + cx - 5, 574), (lx + cx + 5, 574), (lx + cx, 594)], sw=2.6))
    # Broad armored horned dragon head facing right with big spiral ram horns
    s.append(smooth_poly([
        (386, 434), (446, 412), (518, 442), (514, 478),
        (456, 496), (392, 486)
    ], sw=4.0))
    # Sweeping spiral ram horn curling around cheek
    s.append(ribbon([
        (424, 422), (394, 364), (346, 376), (348, 424), (384, 428)
    ], [12, 10, 8, 6, 3.5], sw=3.2))
    mythic_eye(s, 456, 442, rx=11, ry=6, dir_x=1, sw=2.8)
    # Chin beard spikes
    for cx in (424, 446, 468):
        s.append(poly([(cx, 490), (cx + 14, 490), (cx + 4, 516)], sw=2.4))
    return s


def draw_10_baby_dragon_hatchling():
    """Close-up adorable yet detailed baby dragon hatching from a massive jeweled runic egg."""
    s = []
    page_frame(s, "medallion")
    # Floating magical sparkles around hatchling
    for sx, sy, sr in ((114, 186, 20), (486, 174, 22), (104, 366, 14), (498, 356, 16), (300, 102, 18)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.36, 4, 0), sw=2.6))
    # Woven twig & crystal nest at bottom
    s.append(oval(300, 654, 212, 68, sw=4.0))
    for k in range(-3, 4):
        s.append(rot_oval(300 + k * 54, 662 + abs(k) * 4, 46, 12, k * 8, sw=2.6))
    # Massive Lower Cracked Ornamental Dragon Egg Shell
    s.append(smooth_poly([
        (132, 464), (176, 514), (224, 456), (274, 518), (324, 456),
        (376, 514), (424, 462), (468, 492), (456, 626), (376, 686),
        (224, 686), (144, 626)
    ], sw=4.2))
    # Intricate horizontal mosaic scale & diamond bands on the egg shell!
    s.append(arc(300, 566, 164, 36, 0, 180, sw=3.0))
    s.append(arc(300, 616, 152, 34, 0, 180, sw=3.0))
    for gx in (194, 264, 336, 406):
        s.append(poly([(gx, 544), (gx + 22, 572), (gx, 600), (gx - 22, 572)], sw=2.6))
        s.append(oval(gx, 572, 7, 7, sw=2.2))
    # Tiny cute outstretched baby bat-wings popping over egg rim
    bat_wing(s, 216, 412, side=-1, span=124, lift=-68, fingers=3, sw=3.2)
    bat_wing(s, 384, 412, side=1, span=124, lift=-68, fingers=3, sw=3.2)
    # Plump baby dragon chest & neck emerging from inside cracked egg
    s.append(oval(300, 446, 86, 78, sw=3.8))
    for by in (418, 444, 470):
        s.append(arc(300, by, 54, 14, 0, 180, sw=2.6))
    # Two little clawed baby paws gripping the jagged egg edge!
    for side in (-1, 1):
        px = 300 + side * 86
        s.append(oval(px, 486, 28, 22, sw=3.5))
        for k in (-1, 0, 1):
            s.append(oval(px + k * 14, 502, 7, 11, sw=2.6))
    # Expressive big-eyed baby dragon head + cracked top eggshell cap tilted like a hat!
    s.append(smooth_poly([
        (216, 304), (246, 234), (354, 234), (384, 304),
        (366, 386), (300, 408), (234, 386)
    ], sw=4.0))
    # Big joyful wide eyes
    for side in (-1, 1):
        ex = 300 + side * 44
        s.append(oval(ex, 314, 24, 28, sw=3.4))
        s.append(oval(ex + side * 3, 314, 14, 18, fill="#111111", sw=0))
        s.append(oval(ex - 5, 304, 6, 6, fill="white", sw=0))
        # Little stubby horns & leafy ears
        s.append(poly([(300 + side * 66, 294), (300 + side * 108, 274), (300 + side * 82, 326)], sw=3.0))
    # Cute snout nostrils & cheerful grin
    s.append(oval(282, 356, 6, 5, fill="#111111", sw=0))
    s.append(oval(318, 356, 6, 5, fill="#111111", sw=0))
    s.append(arc(300, 368, 34, 18, 10, 160, sw=3.2))
    # Tilted cracked top eggshell hat perched on head!
    s.append(smooth_poly([
        (214, 242), (246, 152), (336, 142), (386, 226),
        (344, 254), (314, 222), (284, 254), (252, 224)
    ], sw=3.8))
    s.append(poly(star_pts(296, 188, 22, 9, 6, 0), sw=2.4))
    return s


# ===========================================================================
# PHOENIXES & SOLAR BIRDS (11–20)
# ===========================================================================

def draw_11_rising_sun_phoenix():
    """Front-facing majestic phoenix launching straight upward from a lotus chalice of flames."""
    s = []
    page_frame(s, "arch")
    # Radiant 16-ray solar mandala halo behind head
    s.append(poly(star_pts(300, 268, 178, 126, 16, 0), sw=2.8))
    s.append(oval(300, 268, 122, 122, sw=3.5))
    s.append(oval(300, 268, 96, 96, sw=2.5))
    # Symmetrical double-tiered feathered phoenix wings sweeping upward
    feathered_wing_fan(s, 252, 328, side=-1, span=214, lift=-110, primary=7, secondary=5, sw=3.0)
    feathered_wing_fan(s, 348, 328, side=1, span=214, lift=-110, primary=7, secondary=5, sw=3.0)
    # Lotus flame chalice & billowing layered embers at base
    lotus_blossom(s, 300, 696, scale=1.55, sw=3.4)
    for fx, tx, w in ((214, 156, 20), (254, 212, 22), (346, 388, 22), (386, 444, 20)):
        flame_plume(s, fx, 686, tx, 544, width=w, sw=2.8)
    # Graceful cascading triple ribbon tail plumes
    for side in (-1, 0, 1):
        cl = [
            (300 + side * 14, 448),
            (300 + side * 56, 536),
            (300 + side * 32, 624),
            (300 + side * 66, 704),
        ]
        s.append(ribbon(cl, [14, 11, 8, 4], sw=3.0))
        s.append(oval(300 + side * 66, 712, 16, 24, sw=2.8))
        s.append(oval(300 + side * 66, 712, 7, 11, sw=2.2))
    # Sculpted upward-soaring phoenix torso, chest plumage & royal crest head
    s.append(oval(300, 366, 52, 88, sw=4.0))
    scale_arcs_in_oval(s, 300, 376, 42, 68, rows=4, sw=2.4)
    s.append(ribbon([(300, 294), (300, 232)], [22, 16], sw=3.8))
    s.append(oval(300, 212, 34, 34, sw=4.0))
    # Hooked solar beak turned right + regal 3-plume head crest
    s.append(poly([(324, 204), (366, 216), (324, 228)], sw=3.4))
    mythic_eye(s, 310, 208, rx=9, ry=6, dir_x=1, sw=2.5)
    for cx, cy in ((274, 134), (300, 112), (326, 134)):
        s.append(line(300, 182, cx, cy, sw=2.8))
        s.append(oval(cx, cy, 11, 16, sw=2.6))
    return s


def draw_12_peacock_plume_firebird():
    """Side-profile royal firebird perched on a flowering branch with 9 huge peacock-eye tail plumes."""
    s = []
    page_frame(s, "scroll")
    # Enormous sweeping fan of 9 ocellated peacock-eye tail feathers filling upper & right canvas!
    tail_origin = (234, 464)
    for k in range(9):
        ang = math.radians(-115 + k * 21)
        length = 315 if k % 2 == 0 else 258
        tx = tail_origin[0] + math.cos(ang) * length
        ty = tail_origin[1] + math.sin(ang) * length
        peacock_feather(s, tail_origin[0], tail_origin[1], tx, ty, sw=2.8)
    # Gnarled flowering tree branch across bottom
    s.append(ribbon([(42, 626), (194, 594), (376, 616), (558, 566)], [18, 15, 13, 9], sw=3.8))
    # Blossoms & leaves on branch
    for bx, by in ((108, 612), (434, 594), (506, 574)):
        lotus_blossom(s, bx, by - 12, scale=0.62, sw=2.6)
    for lx, ly, ang in ((154, 626, 35), (344, 636, -25), (464, 614, 28)):
        s.append(rot_oval(lx, ly, 26, 11, ang, sw=2.6))
    # Perched Firebird body in profile (facing left, elegant curved neck)
    s.append(rot_oval(236, 488, 76, 46, -24, sw=4.0))
    # Folded ornate wing layered over flank
    s.append(smooth_poly([
        (196, 456), (274, 434), (326, 476), (266, 514), (206, 496)
    ], sw=3.5))
    for k in range(4):
        s.append(line(214 + k * 22, 464, 246 + k * 18, 498, sw=2.4))
    # Long graceful legs gripping the branch
    for lx in (218, 254):
        s.append(line(lx, 526, lx - 6, 596, sw=4.0))
        s.append(oval(lx - 6, 598, 14, 8, sw=2.8))
    # Elegant S-curved neck & crowned head facing left
    s.append(ribbon([(186, 466), (144, 396), (168, 326), (146, 276)], [22, 16, 14, 12], sw=3.8))
    s.append(oval(144, 266, 32, 28, sw=3.8))
    s.append(poly([(114, 262), (76, 274), (116, 284)], sw=3.4))
    mythic_eye(s, 136, 264, rx=9, ry=6, dir_x=-1, sw=2.6)
    # Delicate 4-bead royal feather crown
    for k in range(4):
        cx = 148 + k * 15
        cy = 204 + abs(k - 1.5) * 10
        s.append(line(148, 238, cx, cy, sw=2.4))
        s.append(oval(cx, cy, 8, 8, sw=2.4))
    return s


def draw_13_carved_thunderbird():
    """Bold Pacific Northwest carved geometric Thunderbird totem with lightning bolts & rain clouds."""
    s = []
    page_frame(s, "corners")
    # Rain-cloud layered bands at base with falling diagonal rain bars
    for row_y in (664, 706):
        for cx in range(86, 530, 86):
            s.append(arc(cx, row_y, 44, 28, 180, 180, sw=3.4))
    # Zig-zag lightning bolts shooting down from talons left & right
    for side in (-1, 1):
        s.append(poly([
            (300 + side * 74, 544), (300 + side * 144, 586), (300 + side * 112, 608),
            (300 + side * 194, 676), (300 + side * 114, 628), (300 + side * 138, 602),
            (300 + side * 66, 566)
        ], sw=3.2))
    # Stepped Carved Blocky Thunderbird Wings with ovoid & U-form motifs!
    for side in (-1, 1):
        s.append(poly([
            (300 + side * 56, 294), (300 + side * 246, 214),
            (300 + side * 246, 336), (300 + side * 198, 356),
            (300 + side * 218, 424), (300 + side * 158, 444),
            (300 + side * 168, 496), (300 + side * 56, 476)
        ], sw=4.0))
        # Carved Haida/Northwest ovoid blocks inside wings
        s.append(rrect(300 + (78 if side > 0 else -186), 274, 108, 56, 24, sw=3.2))
        s.append(rrect(300 + (98 if side > 0 else -166), 288, 68, 28, 12, sw=2.6))
        for k in range(3):
            y = 354 + k * 40
            x_in = 300 + side * 72
            x_out = 300 + side * (196 - k * 22)
            s.append(line(x_in, y, x_out, y, sw=3.0))
    # Trapezoidal carved totem torso with solar diamond & face ovoid on chest
    s.append(poly([(226, 294), (374, 294), (394, 544), (206, 544)], sw=4.2))
    s.append(rrect(246, 336, 108, 146, 28, sw=3.4))
    s.append(poly([(300, 354), (342, 408), (300, 464), (258, 408)], sw=3.0))
    s.append(oval(300, 408, 20, 20, sw=2.8))
    # Fan of 5 geometric stepped tail feathers
    for k in range(-2, 3):
        tx = 300 + k * 34
        s.append(poly([(tx - 15, 544), (tx + 15, 544), (tx + 9, 646), (tx - 9, 646)], sw=3.2))
        s.append(oval(tx, 616, 6, 12, sw=2.2))
    # Bold Totem Thunderbird Head + Tall Ear Horns + Heavy Hooked Beak
    s.append(rrect(236, 156, 128, 138, 26, sw=4.2))
    for side in (-1, 1):
        s.append(poly([
            (300 + side * 34, 156), (300 + side * 86, 86), (300 + side * 66, 174)
        ], sw=3.8))
        s.append(rrect(300 + (12 if side > 0 else -54), 192, 42, 32, 14, sw=3.2))
        s.append(oval(300 + side * 32, 208, 10, 10, fill="#111111", sw=0))
    # Prominent carved hooked beak centered
    s.append(poly([(274, 236), (326, 236), (300, 298)], sw=3.8))
    s.append(line(300, 236, 300, 294, sw=2.4))
    return s


def draw_14_persian_simurgh():
    """Persian mythical Simurgh swooping diagonally with ornate ribbon cloud-tail inside a palace arch."""
    s = []
    page_frame(s, "arch")
    # Persian pointed palace arch & geometric border tiles along top corners
    s.append(poly([(46, 206), (176, 76), (300, 48), (424, 76), (554, 206)], fill="none", sw=3.2))
    for sx, sy in ((102, 108), (498, 108)):
        s.append(poly(star_pts(sx, sy, 32, 14, 8, 0), sw=2.6))
        s.append(oval(sx, sy, 10, 10, sw=2.2))
    # Ornate cascading ribbon-like scalloped Simurgh tail streamers filling lower-right
    for idx, offset in enumerate((-38, 0, 38)):
        cl = [
            (286, 444),
            (366 + offset * 0.4, 514),
            (464 + offset * 0.5, 574),
            (412 + offset * 0.6, 668),
            (516 + offset * 0.3, 718),
        ]
        s.append(ribbon(cl, [16, 13, 11, 9, 5], sw=3.0))
        s.append(oval(516 + offset * 0.3, 718, 18, 12, sw=2.8))
    # Sweeping diagonal back & front wings (soaring toward upper-left)
    s.append(smooth_poly([
        (234, 344), (314, 174), (476, 152), (514, 234), (416, 324), (296, 366)
    ], sw=3.8))
    for k in range(5):
        s.append(line(264 + k * 24, 336 - k * 14, 464 - k * 18, 186 + k * 34, sw=2.4))
    s.append(smooth_poly([
        (256, 384), (384, 314), (506, 356), (474, 444), (344, 444)
    ], sw=3.8))
    for k in range(4):
        s.append(line(286, 396 + k * 8, 464 - k * 14, 368 + k * 18, sw=2.4))
    # Graceful S-curved diagonal Simurgh torso & chest floral rosette
    s.append(rot_oval(236, 396, 86, 48, 32, sw=4.0))
    s.append(poly(star_pts(236, 396, 26, 12, 8, 0), sw=2.6))
    # Sinuous regal neck & crested head poised in upper-left
    s.append(ribbon([(182, 356), (138, 286), (168, 214), (132, 174)], [24, 18, 15, 13], sw=3.8))
    s.append(oval(128, 174, 34, 26, sw=4.0))
    s.append(poly([(96, 172), (58, 188), (102, 194)], sw=3.4))
    mythic_eye(s, 118, 170, rx=9, ry=6, dir_x=-1, sw=2.5)
    # Flowing Persian silk crest plumes streaming behind head
    s.append(ribbon([(146, 154), (214, 112), (284, 124)], [8, 6, 3], sw=2.8))
    s.append(ribbon([(152, 166), (226, 138), (294, 156)], [7, 5, 2.5], sw=2.6))
    # Decorative Persian garden clouds in lower-left corner
    cloud_scroll(s, 136, 594, scale=0.95, sw=3.0)
    lotus_blossom(s, 126, 704, scale=0.95, sw=3.0)
    return s


def draw_15_giant_roc_over_ship():
    """Colossal legendary Eagle-Roc swooping over a tiny three-masted wooden sailing galleon."""
    s = []
    page_frame(s, "double")
    # Stormy ocean waves across bottom quarter
    for wy in (636, 686, 730):
        for wx in range(68, 550, 74):
            s.append(arc(wx, wy, 38, 18, 180, 180, sw=3.0))
    # Detailed miniature 3-masted wooden sailing galleon tossed on the waves
    s.append(poly([(164, 594), (436, 594), (394, 654), (206, 654)], sw=3.6))
    s.append(rrect(168, 566, 66, 28, 4, sw=3.0))  # Stern castle
    s.append(line(184, 616, 416, 616, sw=2.4))
    for px in range(214, 396, 36):
        s.append(oval(px, 634, 7, 7, sw=2.2))
    # 3 masts + billowing square sails
    for mx, mh, sw_sail in ((224, 118, 48), (300, 146, 62), (374, 112, 46)):
        s.append(line(mx, 594, mx, 594 - mh, sw=3.2))
        s.append(smooth_poly([
            (mx - sw_sail * 0.5, 594 - mh + 18),
            (mx + sw_sail * 0.5, 594 - mh + 18),
            (mx + sw_sail * 0.65, 594 - mh * 0.45),
            (mx + sw_sail * 0.45, 594 - 24),
            (mx - sw_sail * 0.55, 594 - 24),
            (mx - sw_sail * 0.35, 594 - mh * 0.45),
        ], sw=2.8))
    # COLOSSAL EAGLE-ROC spanning full width across upper two-thirds of canvas!
    feathered_wing_fan(s, 246, 224, side=-1, span=234, lift=-80, primary=8, secondary=5, sw=3.2)
    feathered_wing_fan(s, 354, 224, side=1, span=234, lift=-80, primary=8, secondary=5, sw=3.2)
    # Massive raptor torso & broad fan tail behind
    s.append(poly([(256, 336), (344, 336), (376, 424), (224, 424)], sw=3.4))
    for tx in (254, 284, 316, 346):
        s.append(line(300, 336, tx, 424, sw=2.4))
    s.append(oval(300, 256, 68, 86, sw=4.2))
    scale_arcs_in_oval(s, 300, 268, 54, 66, rows=4, sw=2.5)
    # Fierce eagle head looking down at ship
    s.append(oval(300, 152, 42, 36, sw=4.0))
    s.append(poly([(332, 146), (382, 168), (346, 184), (326, 168)], sw=3.8))
    mythic_eye(s, 314, 148, rx=10, ry=6, dir_x=1, sw=2.6)
    # Two huge gripping golden eagle legs & giant curved talons reaching toward the ship masts!
    for side in (-1, 1):
        s.append(rot_oval(300 + side * 46, 344, 28, 42, side * -18, sw=3.6))
        s.append(line(300 + side * 52, 376, 300 + side * 66, 434, sw=5.0))
        for k in (-1, 0, 1):
            tx = 300 + side * 66 + k * 20
            s.append(poly([(tx - 7, 434), (tx + 7, 434), (tx + k * 4, 472)], sw=2.8))
    return s


def draw_16_crowned_alkonost():
    """Slavic folklore Alkonost celestial songbird with jeweled kokoshnik crown in a floral arch."""
    s = []
    page_frame(s, "clean")
    # Ornate arched cathedral window frame with hanging temple bells
    s.append(rrect(58, 66, 484, 668, 224, fill="none", sw=4.0))
    s.append(rrect(76, 84, 448, 632, 206, fill="none", sw=2.6))
    for bx in (128, 472):
        s.append(line(bx, 186, bx, 284, sw=2.6))
        s.append(poly([(bx - 18, 326), (bx - 12, 284), (bx + 12, 284), (bx + 18, 326)], sw=3.0))
        s.append(oval(bx, 332, 7, 7, sw=2.4))
    # Elaborate Slavic Kokoshnik Jeweled Halo Crown behind head
    s.append(arc(300, 266, 118, 108, 180, 180, sw=4.0))
    s.append(arc(300, 266, 94, 84, 180, 180, sw=3.0))
    for k in range(7):
        ang = math.radians(195 + k * 25)
        px = 300 + math.cos(ang) * 106
        py = 266 + math.sin(ang) * 96
        s.append(oval(px, py, 11, 11, sw=2.6))
    s.append(poly(star_pts(300, 146, 22, 9, 8, 0), sw=2.8))
    # Symmetrical graceful folded songbird wings embracing ornate shield chest
    for side in (-1, 1):
        s.append(smooth_poly([
            (300 + side * 46, 344), (300 + side * 176, 366),
            (300 + side * 194, 496), (300 + side * 124, 594),
            (300 + side * 48, 526)
        ], sw=3.8))
        for k in range(4):
            s.append(arc(300 + side * 116, 416 + k * 42, 56, 22, 0, 180, sw=2.6))
    # Stylized serene songbird-empress torso & ornate floral gown plumage
    s.append(smooth_poly([
        (246, 356), (354, 356), (376, 544), (300, 626), (224, 544)
    ], sw=4.0))
    # Hanging ornate pendant necklace & embroidery panels
    s.append(arc(300, 366, 46, 38, 10, 160, sw=2.8))
    faceted_gem(s, 300, 424, rx=16, ry=22, sw=2.8)
    s.append(poly([(300, 468), (336, 514), (300, 566), (264, 514)], sw=2.8))
    # Serene crowned head in center of kokoshnik
    s.append(oval(300, 266, 52, 58, sw=4.0))
    for side in (-1, 1):
        s.append(arc(300 + side * 20, 262, 14, 8, 180, 180, sw=2.8))
        s.append(oval(300 + side * 20, 264, 4, 4, fill="#111111", sw=0))
    s.append(arc(300, 294, 14, 8, 10, 160, sw=2.6))
    # Musical scroll & blooming roses at base of arch
    lotus_blossom(s, 206, 668, scale=0.82, sw=2.8)
    lotus_blossom(s, 394, 668, scale=0.82, sw=2.8)
    lotus_blossom(s, 300, 684, scale=1.0, sw=3.0)
    return s


def draw_17_egyptian_bennu_heron():
    """Sacred Egyptian Bennu Heron standing tall atop a hieroglyphic obelisk among papyrus & pyramids."""
    s = []
    page_frame(s, "corners")
    # Egyptian solar disk & winged sun rays in upper sky
    s.append(oval(300, 124, 38, 38, sw=3.6))
    for deg in range(0, 360, 30):
        rad = math.radians(deg)
        s.append(line(300 + math.cos(rad) * 44, 124 + math.sin(rad) * 44,
                      300 + math.cos(rad) * 68, 124 + math.sin(rad) * 68, sw=2.4))
    # Great Pyramids of Giza on distant horizon
    s.append(poly([(44, 584), (156, 434), (274, 584)], sw=3.4))
    s.append(line(156, 434, 194, 584, sw=2.4))
    s.append(poly([(334, 584), (446, 454), (556, 584)], sw=3.4))
    s.append(line(446, 454, 414, 584, sw=2.4))
    # Papyrus reed stalks flanking left & right
    for px in (82, 118, 482, 518):
        s.append(line(px, 738, px, 514, sw=3.2))
        s.append(poly([(px, 514), (px - 22, 474), (px + 22, 474)], sw=3.0))
        for k in (-12, 0, 12):
            s.append(line(px, 514, px + k, 474, sw=2.0))
    # Carved Egyptian Stone Pedestal / Obelisk Base in center
    s.append(rrect(214, 584, 172, 154, 6, sw=4.0))
    s.append(rrect(196, 566, 208, 24, 4, sw=3.8))
    # Ankh & Eye of Horus carved into pedestal!
    s.append(oval(300, 624, 16, 20, sw=3.0))
    s.append(line(300, 644, 300, 712, sw=3.4))
    s.append(line(272, 666, 328, 666, sw=3.4))
    for hx in (244, 356):
        s.append(poly([(hx, 626), (hx + 16, 664), (hx, 702), (hx - 16, 664)], sw=2.4))
    # Tall slender stilt legs of Bennu Heron standing regally on pedestal
    s.append(line(278, 436, 278, 566, sw=4.2))
    s.append(line(322, 436, 322, 566, sw=4.2))
    s.append(oval(278, 496, 7, 7, sw=2.6))
    s.append(oval(322, 496, 7, 7, sw=2.6))
    # Graceful teardrop Heron torso facing right with layered folded wing plumes
    s.append(rot_oval(292, 378, 92, 54, -28, sw=4.0))
    s.append(smooth_poly([
        (234, 356), (314, 336), (394, 396), (356, 444), (244, 412)
    ], sw=3.6))
    for k in range(5):
        s.append(line(264 + k * 20, 358 + k * 8, 344 + k * 8, 412 + k * 6, sw=2.4))
    # Long S-curved Heron neck + long pointed spear beak + twin trailing head plumes
    s.append(ribbon([(254, 336), (236, 266), (284, 212), (274, 186)], [18, 14, 13, 12], sw=3.8))
    s.append(oval(282, 184, 28, 22, sw=3.8))
    s.append(poly([(306, 178), (398, 192), (304, 198)], sw=3.4))  # Long heron beak
    mythic_eye(s, 288, 182, rx=8, ry=5.5, dir_x=1, sw=2.5)
    # Two long royal Egyptian Atef crest feathers streaming behind head
    s.append(ribbon([(264, 172), (194, 136), (132, 166)], [9, 7, 3], sw=2.8))
    s.append(ribbon([(262, 184), (186, 168), (118, 206)], [8, 6, 3], sw=2.8))
    # Nile lotus blossoms at base corners
    lotus_blossom(s, 152, 704, scale=0.72, sw=2.6)
    lotus_blossom(s, 448, 704, scale=0.72, sw=2.6)
    return s


def draw_18_feathered_quetzalcoatl():
    """Mesoamerican Feathered Serpent Quetzalcoatl coiling around a stepped Mayan pyramid."""
    s = []
    page_frame(s, "double")
    # Aztec Sun-Stone Geometric Ring behind top half
    s.append(oval(300, 274, 194, 194, sw=3.6))
    s.append(oval(300, 274, 156, 156, sw=2.8))
    for k in range(16):
        rad = math.radians(k * 22.5)
        s.append(line(300 + math.cos(rad) * 156, 274 + math.sin(rad) * 156,
                      300 + math.cos(rad) * 194, 274 + math.sin(rad) * 194, sw=2.5))
    # Stepped Mayan Temple Pyramid centered at bottom
    tiers = [(86, 668, 428, 66), (126, 608, 348, 60), (168, 554, 264, 54), (208, 504, 184, 50)]
    for tx, ty, tw, th in tiers:
        s.append(rrect(tx, ty, tw, th, 3, sw=3.6))
    # Central pyramid staircase + top temple sanctuary
    s.append(rrect(264, 504, 72, 230, 2, sw=3.4))
    for sy in range(524, 734, 18):
        s.append(line(264, sy, 336, sy, sw=2.2))
    s.append(rrect(236, 444, 128, 60, 4, sw=3.6))
    s.append(rrect(278, 464, 44, 40, 4, sw=3.0))
    # Coiling Plumed Serpent Body weaving in a huge figure-eight around temple & sun-stone
    s.append(ribbon(
        [(134, 574), (96, 434), (176, 336), (394, 344), (484, 456), (434, 574), (496, 636)],
        [24, 28, 30, 28, 26, 20, 12], sw=4.0
    ))
    # Geometric Aztec diamond frets along serpent body
    for fx, fy in ((118, 464), (144, 384), (244, 342), (354, 346), (446, 408), (464, 496)):
        s.append(poly([(fx, fy - 16), (fx + 16, fy), (fx, fy + 16), (fx - 16, fy)], sw=2.6))
    # Feather plume tuft at tail tip
    for ang in (15, 45, 75):
        rad = math.radians(ang)
        s.append(rot_oval(496 + math.cos(rad) * 28, 636 + math.sin(rad) * 28, 26, 10, ang, sw=2.8))
    # Lush Radial Quetzal Feather Collar Ruff around majestic fanged head at upper center
    for k in range(12):
        deg = k * 30
        rad = math.radians(deg)
        fx = 300 + math.cos(rad) * 98
        fy = 236 + math.sin(rad) * 98
        s.append(rot_oval(fx, fy, 42, 15, deg, sw=3.0))
    # Bold Mayan Sculpted Serpent Head centered inside feather collar
    s.append(rrect(234, 174, 132, 124, 26, sw=4.2))
    for side in (-1, 1):
        s.append(rrect(300 + (12 if side > 0 else -50), 204, 38, 24, 8, sw=3.0))
        s.append(oval(300 + side * 30, 216, 8, 8, fill="#111111", sw=0))
        # Curved ivory fangs
        s.append(poly([(300 + side * 34, 264), (300 + side * 46, 264), (300 + side * 38, 294)], sw=2.8))
    s.append(rrect(268, 244, 64, 24, 8, sw=3.0))
    return s


def draw_19_star_winged_crane():
    """Graceful celestial crane soaring diagonally across a huge crescent moon & starry pine sky."""
    s = []
    page_frame(s, "scroll")
    # Giant luminous Crescent Moon filling upper-left sky
    s.append(crescent_moon_poly(234, 274, 168, r_in=138, offset_x=68, offset_y=-24, sw=3.8))
    # Constellation stars connected by delicate astronomical lines
    stars = [(94, 134), (168, 96), (394, 108), (496, 156), (476, 294), (104, 464)]
    for i in range(len(stars) - 1):
        s.append(line(stars[i][0], stars[i][1], stars[i + 1][0], stars[i + 1][1], sw=2.0))
    for sx, sy in stars:
        s.append(poly(star_pts(sx, sy, 16, 6.5, 4, 0), sw=2.6))
    # Pagoda roof & twisted Japanese pine branch peeking from bottom-left
    s.append(poly([(44, 694), (134, 624), (244, 694)], sw=3.6))
    s.append(rrect(86, 694, 104, 44, 4, sw=3.4))
    s.append(ribbon([(556, 686), (434, 654), (336, 676)], [14, 10, 6], sw=3.4))
    for px, py in ((444, 634), (394, 656), (342, 668), (496, 656)):
        s.append(oval(px, py, 32, 18, sw=2.8))
    # Soaring Celestial Crane flying diagonally from lower-right to upper-left!
    # Back upper wing sweeping high toward top-right
    feathered_wing_fan(s, 304, 344, side=1, span=208, lift=-125, primary=7, secondary=4, sw=3.0)
    # Foreground lower wing sweeping dramatically down-left
    feathered_wing_fan(s, 274, 386, side=-1, span=194, lift=45, primary=6, secondary=4, sw=3.0)
    # Long trailing slender crane legs streaming diagonally to bottom-right
    s.append(line(326, 412, 486, 544, sw=4.0))
    s.append(line(314, 424, 464, 566, sw=4.0))
    # Sleek elongated crane body & outstretched neck aiming upper-left
    s.append(rot_oval(286, 376, 78, 34, 28, sw=4.0))
    s.append(ribbon([(226, 344), (168, 294), (126, 256)], [16, 12, 10], sw=3.8))
    s.append(oval(118, 248, 24, 18, sw=3.8))
    s.append(oval(122, 238, 10, 7, sw=2.4))  # Red-crown cap cell
    s.append(poly([(96, 244), (48, 232), (96, 256)], sw=3.2))  # Long needle beak
    mythic_eye(s, 114, 246, rx=6, ry=4.5, dir_x=-1, sw=2.4)
    # Decorative tail feather fan
    for ang in (24, 42, 60):
        rad = math.radians(ang)
        s.append(rot_oval(356 + math.cos(rad) * 34, 408 + math.sin(rad) * 34, 32, 10, ang, sw=2.8))
    return s


def draw_20_volcanic_magma_hawk():
    """Fierce armored Magma Hawk diving steeply over an erupting symmetrical volcano & lava rivers."""
    s = []
    page_frame(s, "clean")
    # Symmetrical Erupting Volcano Cone at bottom center with crater & flowing lava streams
    s.append(poly([(42, 744), (236, 514), (364, 514), (558, 744)], sw=4.2))
    s.append(oval(300, 514, 64, 18, sw=3.6))
    # Flowing lava rivers snaking down volcano flanks
    s.append(ribbon([(274, 526), (242, 608), (186, 674), (144, 744)], [12, 16, 18, 22], sw=3.0))
    s.append(ribbon([(324, 526), (356, 616), (416, 676), (464, 744)], [12, 15, 18, 22], sw=3.0))
    # Erupting ash plumes & volcanic sparks billowing left & right
    cloud_scroll(s, 134, 464, scale=0.82, sw=2.8)
    cloud_scroll(s, 468, 456, scale=0.82, sw=2.8)
    flame_plume(s, 300, 506, 300, 412, width=24, sw=3.0)
    # Fierce Armored Magma Hawk plunging steeply downward in a sharp V-dive!
    # Swept-back sharp arrow-shaped feathered wings high in upper corners
    for side in (-1, 1):
        s.append(poly([
            (300 + side * 26, 266), (300 + side * 144, 126),
            (300 + side * 238, 84), (300 + side * 184, 214),
            (300 + side * 116, 276), (300 + side * 34, 314)
        ], sw=4.0))
        # Individual armored flight feather blades
        for k in range(5):
            fx1 = 300 + side * (56 + k * 28)
            fy1 = 248 - k * 28
            fx2 = 300 + side * (126 + k * 24)
            fy2 = 256 - k * 34
            s.append(line(fx1, fy1, fx2, fy2, sw=2.6))
    # Fanned diamond tail feathers pointing straight up behind dive
    for k in range(-2, 3):
        tx = 300 + k * 22
        s.append(poly([(300, 236), (tx - 12, 126), (tx, 96), (tx + 12, 126)], sw=3.0))
    # Compact armored hawk body aiming downward
    s.append(smooth_poly([
        (254, 246), (346, 246), (364, 336), (300, 416), (236, 336)
    ], sw=4.2))
    # Segmented armored breast chevron plates
    for cy in (276, 308, 340):
        s.append(poly([(256, cy), (300, cy + 22), (344, cy), (300, cy + 8)], sw=2.6))
    # Fierce downward-plunging raptor head with hooked beak & flame eyebrow crests
    s.append(oval(300, 386, 40, 36, sw=4.0))
    s.append(poly([(284, 408), (316, 408), (300, 456)], sw=3.8))  # Sharp downward beak
    for side in (-1, 1):
        mythic_eye(s, 300 + side * 16, 384, rx=9, ry=5.5, dir_x=side, sw=2.6)
        # Fiery brow feathers sweeping upward
        s.append(poly([
            (300 + side * 12, 364), (300 + side * 56, 332), (300 + side * 36, 376)
        ], sw=2.8))
        # Outstretched razor talons flanking beak for dive strike
        s.append(poly([
            (300 + side * 44, 376), (300 + side * 78, 418),
            (300 + side * 62, 434), (300 + side * 34, 396)
        ], sw=3.2))
    return s


PART_1_ITEMS = [
    ("Armored Castle Dragon", "Dragons & Drakes", draw_01_armored_castle_dragon),
    ("Eastern Cloud Lung Dragon", "Dragons & Drakes", draw_02_eastern_cloud_lung),
    ("Twin-Headed Fire Wyvern", "Dragons & Drakes", draw_03_twin_headed_wyvern),
    ("Treasure-Hoard Sleeping Dragon", "Dragons & Drakes", draw_04_sleeping_treasure_dragon),
    ("Frost Crystal Wyrm", "Dragons & Drakes", draw_05_frost_crystal_wyrm),
    ("Five-Headed Swamp Hydra", "Dragons & Drakes", draw_06_five_headed_hydra),
    ("Sea-Wing Leviathan Drake", "Dragons & Drakes", draw_07_sea_wing_leviathan_drake),
    ("Moss & Blossom Forest Dragon", "Dragons & Drakes", draw_08_moss_forest_dragon),
    ("Canyon Horned Desert Dragon", "Dragons & Drakes", draw_09_canyon_desert_dragon),
    ("Baby Dragon Hatchling Egg", "Dragons & Drakes", draw_10_baby_dragon_hatchling),
    ("Rising Sun Phoenix", "Phoenixes & Solar Birds", draw_11_rising_sun_phoenix),
    ("Peacock-Plume Firebird", "Phoenixes & Solar Birds", draw_12_peacock_plume_firebird),
    ("Carved Northwest Thunderbird", "Phoenixes & Solar Birds", draw_13_carved_thunderbird),
    ("Persian Royal Simurgh", "Phoenixes & Solar Birds", draw_14_persian_simurgh),
    ("Giant Roc Over Galleon", "Phoenixes & Solar Birds", draw_15_giant_roc_over_ship),
    ("Crowned Alkonost Songbird", "Phoenixes & Solar Birds", draw_16_crowned_alkonost),
    ("Egyptian Bennu Dawn Heron", "Phoenixes & Solar Birds", draw_17_egyptian_bennu_heron),
    ("Feathered Quetzalcoatl Serpent", "Phoenixes & Solar Birds", draw_18_feathered_quetzalcoatl),
    ("Star-Winged Celestial Crane", "Phoenixes & Solar Birds", draw_19_star_winged_crane),
    ("Volcanic Magma Dive Hawk", "Phoenixes & Solar Birds", draw_20_volcanic_magma_hawk),
]
