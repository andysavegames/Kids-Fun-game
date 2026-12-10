#!/usr/bin/env python3
"""
Medium Bundle 13: World Landmarks & Architecture — Part 2B (Drawings 76-100)

25 genuinely unique, richly detailed Medium-level architectural landmark coloring pages
with bold closed fillable panels, recognizable silhouettes, and zero duplicates:
  8. Cozy World Houses (76-80)
  9. Plazas & Gates (81-90)
 10. Engineering Marvels (91-100)

Every non-frame shape stays cleanly inside x=44..556, y=44..756.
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
    star_pts,
)
from bundle13_part1a import (
    _arch_poly,
    _clamp,
    _cypress,
    _flag,
    _onion_dome,
    _palm_tree,
    _pine_tree,
    _pointed_arch_poly,
    _sailboat,
    _sun_with_rays,
    arc,
    cloud_puff,
    page_frame,
    rect,
)


# ===========================================================================
# THEME 8: COZY WORLD HOUSES (76 - 80, Part 2B)
# ===========================================================================

def draw_76_arctic_snow_igloo_village():
    """Domed Arctic snow-block igloo with arched crawl tunnel, wooden dog sled & shimmering Northern Lights sky!"""
    s = page_frame("double")
    # Shimmering Aurora Borealis ribbons dancing across starry polar sky!
    s.append(crescent_moon_poly(456, 136, 32, sw=2.8))
    for sx, sy in ((118, 124), (244, 108), (356, 134)):
        s.append(poly(star_pts(sx, sy, 12, 5, 4), fill="white", sw=2.0))
    for ay in (206, 248):
        s.extend(open_curve([(64, ay), (186, ay - 36), (344, ay + 28), (536, ay - 26)], sw=3.2))
    # Rolling Arctic snowdrifts foreground!
    s.append(poly([(50, 566), (224, 536), (424, 556), (550, 536), (550, 744), (50, 744)], fill="white", sw=3.8))
    # Companion smaller igloo on distant right hill!
    s.append(poly(_arch_poly(456, 558, 134, 6, arch_r=68, steps=12), fill="white", sw=3.6))
    s.append(poly(_arch_poly(418, 558, 42, 16, arch_r=22), fill="white", sw=3.0))
    # ICONIC LARGE FOREGROUND SNOW-BLOCK IGLOO WITH CRISP ICE-BRICK COURSES!
    s.append(poly(_arch_poly(236, 616, 276, 12, arch_r=154, steps=18), fill="white", sw=4.4))
    # Horizontal & staggered vertical snow-block brick seams across dome!
    for y_row, hw in ((576, 136), (536, 126), (496, 106), (464, 74)):
        s.append(line(236 - hw, y_row, 236 + hw, y_row, sw=2.2))
    for vx in (156, 236, 316):
        s.append(line(vx, 576, vx, 616, sw=2.2))
    for vx in (196, 276):
        s.append(line(vx, 536, vx, 576, sw=2.2))
    for vx in (176, 236, 296):
        s.append(line(vx, 496, vx, 536, sw=2.2))
    # Projecting arched snow-block entrance tunnel jutting right-front!
    s.append(poly(_arch_poly(344, 624, 108, 28, arch_r=54, steps=12), fill="white", sw=4.2))
    s.append(poly(_arch_poly(356, 624, 68, 22, arch_r=34, steps=10), fill="white", sw=3.6))
    # Classic wooden Arctic sled parked outside igloo in foreground!
    s.append(line(108, 696, 276, 696, sw=3.6))
    s.extend(open_curve([(276, 696), (302, 686), (296, 666)], sw=3.2))
    s.append(rect(126, 668, 134, 16, fill="white", sw=3.0))
    for sx in (148, 204, 244):
        s.append(line(sx, 684, sx, 696, sw=2.8))
    return s


def draw_77_amsterdam_canal_townhouses():
    """Row of 4 skinny Amsterdam Dutch canal townhouses with iconic stepped, bell, neck & spout gables + bicycle!"""
    s = page_frame("double")
    cloud_puff(s, 152, 128, 114, 36, sw=2.4)
    cloud_puff(s, 448, 128, 114, 36, sw=2.4)
    # Brick quay embankment & Amsterdam canal water foreground!
    s.append(poly([(50, 624), (550, 624), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(rect(50, 586, 500, 38, fill="white", sw=3.6))
    for wy in (664, 708):
        s.extend(open_curve([(86, wy), (224, wy - 10), (376, wy + 10), (514, wy - 6)], sw=2.4))
    # FOUR ICONIC SKINNY AMSTERDAM GABLED CANAL HOUSES standing shoulder-to-shoulder!
    # House 1 (Left): Classic Stepped Dutch Trapgevel Gable!
    s.append(rect(66, 294, 116, 292, fill="white", sw=3.8))
    s.append(poly([(66, 294), (66, 266), (86, 266), (86, 238), (104, 238), (104, 212),
                   (144, 212), (144, 238), (162, 238), (162, 266), (182, 266), (182, 294)], fill="white", sw=3.8))
    # House 2: Ornate Curved Dutch Bell Gable (Klokgevel)!
    s.append(rect(182, 276, 118, 310, fill="white", sw=3.8))
    s.append(poly([(182, 276), (204, 244), (218, 198), (241, 182), (264, 198), (278, 244), (300, 276)], fill="white", sw=3.8))
    # House 3: Sharp Triangular Spout Gable (Tuitgevel) with hoisting pulley beam!
    s.append(rect(300, 306, 118, 280, fill="white", sw=3.8))
    s.append(poly([(300, 306), (344, 212), (374, 212), (418, 306)], fill="white", sw=3.8))
    s.append(line(359, 236, 359, 266, sw=3.0))
    # House 4 (Right): Classical Rectangular Neck Gable (Halsgevel) with side scrolls!
    s.append(rect(418, 286, 116, 300, fill="white", sw=3.8))
    s.append(rect(448, 206, 56, 80, fill="white", sw=3.8))
    s.append(poly([(442, 206), (476, 174), (510, 206)], fill="white", sw=3.6))
    # Tall multi-pane Amsterdam canal house windows & stoep doorways across all 4 houses!
    for hx in (66, 182, 300, 418):
        for wy in (328, 412):
            s.append(rect(hx + 18, wy, 32, 54, fill="white", sw=2.4))
            s.append(rect(hx + 66, wy, 32, 54, fill="white", sw=2.4))
        s.append(rect(hx + 22, 498, 34, 88, fill="white", sw=2.8))
        s.append(rect(hx + 68, 498, 32, 52, fill="white", sw=2.4))
    # Classic Dutch bicycle parked right along the brick canal railing!
    s.append(oval(254, 608, 20, 20, fill="white", sw=3.0))
    s.append(oval(334, 608, 20, 20, fill="white", sw=3.0))
    s.append(poly([(254, 608), (288, 574), (324, 574), (294, 608)], fill="white", sw=2.8))
    s.append(line(324, 574, 334, 608, sw=2.8))
    return s


def draw_78_southwest_adobe_pueblo():
    """New Mexico's multi-story terraced Taos Adobe Pueblo with rounded clay walls, viga log beams & wooden ladders!"""
    s = page_frame("double")
    _sun_with_rays(s, 456, 138, r=36, rays=10)
    # Desert Southwest red-rock mesas behind pueblo!
    s.append(poly([(50, 466), (112, 376), (256, 376), (304, 466)], fill="white", sw=3.0))
    s.append(poly([(50, 616), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.6))
    # THREE STACKED TERRACED SUN-BAKED ADOBE PUEBLO STORIES WITH SOFT ROUNDED CORNERS!
    s.append(rrect(76, 476, 448, 142, 16, fill="white", sw=4.2))
    s.append(rrect(128, 356, 344, 126, 16, fill="white", sw=4.0))
    s.append(rrect(212, 244, 176, 118, 14, fill="white", sw=4.0))
    # Signature rows of protruding round wooden Viga roof ceiling logs along every story!
    for vy, x1, x2 in ((494, 102, 504), (374, 152, 454), (262, 232, 372)):
        for vx in range(x1, x2, 34):
            s.append(oval(vx, vy, 7, 7, fill="white", sw=2.2))
    # Turquoise-framed recessed adobe doorways & deep square windows!
    for dx in (144, 412):
        s.append(rrect(dx, 526, 44, 90, 6, fill="white", sw=3.2))
    for wx in (244, 316):
        s.append(rrect(wx, 526, 42, 42, 5, fill="white", sw=2.8))
    for wx in (176, 386):
        s.append(rrect(wx, 404, 40, 44, 5, fill="white", sw=2.8))
    s.append(rrect(282, 286, 38, 46, 5, fill="white", sw=2.8))
    # ICONIC TALL LEANING WOODEN PUEBLO ROOFTOP LADDERS connecting every terrace level!
    def _ladder(x_bot, y_bot, x_top, y_top, rungs=6):
        s.append(line(x_bot - 12, y_bot, x_top - 12, y_top, sw=3.4))
        s.append(line(x_bot + 12, y_bot, x_top + 12, y_top, sw=3.4))
        for k in range(1, rungs):
            t = k / float(rungs)
            lx = x_bot + (x_top - x_bot) * t
            ly = y_bot + (y_top - y_bot) * t
            s.append(line(lx - 12, ly, lx + 12, ly, sw=2.4))

    _ladder(300, 624, 276, 454, rungs=7)
    _ladder(354, 482, 336, 336, rungs=6)
    # Traditional domed clay Horno outdoor bread oven & terracotta clay pots in foreground!
    s.append(poly(_arch_poly(128, 696, 76, 12, arch_r=48, steps=12), fill="white", sw=3.6))
    s.append(poly(_arch_poly(128, 696, 26, 14, arch_r=14), fill="white", sw=2.8))
    s.append(oval(466, 686, 26, 22, fill="white", sw=3.0))
    s.append(rrect(448, 654, 36, 14, 4, fill="white", sw=2.6))
    return s


def draw_79_countryside_stone_watermill():
    """Charming Provence French stone watermill cottage with giant spoked wooden waterwheel & arched creek footbridge!"""
    s = page_frame("double")
    cloud_puff(s, 142, 144, 114, 38, sw=2.4)
    _sun_with_rays(s, 456, 142, r=34, rays=8)
    # Bubbling millstream creek & mossy stone bank foreground!
    s.append(poly([(50, 586), (550, 586), (550, 744), (50, 744)], fill="white", sw=3.6))
    for wy in (646, 696):
        s.extend(open_curve([(76, wy), (196, wy - 12), (324, wy + 12), (524, wy - 8)], sw=2.4))
    # Sturdy Provencal stone mill cottage on RIGHT & steep tiled roof!
    s.append(rect(226, 336, 286, 252, fill="white", sw=4.2))
    s.append(poly([(204, 336), (369, 212), (534, 336)], fill="white", sw=4.2))
    s.append(rect(446, 206, 36, 86, fill="white", sw=3.6))
    # Shuttered French mill windows & rustic arched oak doorway!
    s.append(poly(_arch_poly(418, 588, 56, 56, arch_r=28), fill="white", sw=3.6))
    for wx in (266, 368):
        s.append(rect(wx, 376, 48, 52, fill="white", sw=3.0))
        s.append(line(wx + 24, 376, wx + 24, 428, sw=2.0))
        s.append(line(wx, 402, wx + 48, 402, sw=2.0))
    # Wooden millrace water chute pouring splash water onto wheel!
    s.append(poly([(66, 404), (176, 424), (176, 446), (66, 426)], fill="white", sw=3.6))
    # GIANT ICONIC SPOKED WOODEN WATERWHEEL turning dramatically along LEFT stone wall!
    wx, wy = 212, 514
    s.append(oval(wx, wy, 114, 114, fill="white", sw=4.4))
    s.append(oval(wx, wy, 84, 84, fill="white", sw=3.4))
    s.append(oval(wx, wy, 24, 24, fill="white", sw=3.4))
    # 12 wooden spokes & paddle buckets around the waterwheel rim!
    for k in range(12):
        ang = k * (2 * math.pi / 12)
        s.append(line(wx + math.cos(ang) * 24, wy + math.sin(ang) * 24,
                      wx + math.cos(ang) * 114, wy + math.sin(ang) * 114, sw=2.8))
    # Charming little stone arched footbridge on lower right over creek!
    s.append(poly([(336, 656), (376, 608), (496, 608), (536, 656)], fill="white", sw=3.6))
    s.append(poly(_arch_poly(436, 656, 114, 8, arch_r=36), fill="white", sw=3.0))
    return s


def draw_80_starlight_forest_cabin():
    """Cozy Nordic steep triangular glass-front A-frame forest cabin glowing under crescent moon, stars & tall pines!"""
    s = page_frame("double")
    s.append(crescent_moon_poly(446, 146, 36, sw=3.0))
    for sx, sy, sr in ((134, 134, 15), (218, 108, 12), (344, 118, 14), (488, 224, 12)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 5), fill="white", sw=2.0))
    # Forest floor snow/meadow & stepping stones!
    s.append(poly([(50, 616), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Tall flanking Nordic spruce pines!
    _pine_tree(s, 96, 636, h=198, w=86)
    _pine_tree(s, 504, 636, h=198, w=86)
    # Stone chimney & cozy curling woodsmoke rising up right slope of A-frame!
    s.append(rect(396, 276, 36, 128, fill="white", sw=3.6))
    cloud_puff(s, 424, 236, 64, 30, sw=2.4)
    # ICONIC STEEP TRIANGULAR NORDIC A-FRAME CABIN SHELL!
    s.append(poly([(104, 624), (300, 174), (496, 624)], fill="white", sw=4.6))
    s.append(poly([(134, 624), (300, 236), (466, 624)], fill="white", sw=3.8))
    # Floor-to-ceiling panoramic triangular Nordic glass window grid!
    s.append(line(300, 236, 300, 624, sw=3.4))
    s.append(line(206, 456, 394, 456, sw=3.4))
    s.append(line(248, 356, 352, 356, sw=2.8))
    for vx in (236, 364):
        s.append(line(vx, 456, vx, 624, sw=2.6))
    # Raised timber front deck with stairs & cozy campfire ring in foreground!
    s.append(rect(126, 616, 348, 26, fill="white", sw=3.8))
    s.append(poly([(256, 642), (344, 642), (364, 686), (236, 686)], fill="white", sw=3.4))
    # Cozy glowing stone campfire ring!
    s.append(oval(176, 706, 38, 16, fill="white", sw=3.0))
    s.append(poly([(162, 704), (176, 668), (190, 704)], fill="white", sw=2.8))
    return s


# ===========================================================================
# THEME 9: PLAZAS & GATES (81 - 90)
# ===========================================================================

def draw_81_paris_arc_de_triomphe():
    """Paris's monumental Arc de Triomphe with grand coffered vault, sculpted relief panels & Champs-Elysees plaza!"""
    s = page_frame("double")
    cloud_puff(s, 134, 136, 108, 36, sw=2.4)
    cloud_puff(s, 466, 136, 108, 36, sw=2.4)
    # Place Charles de Gaulle cobblestone roundabout & perspective avenues!
    s.append(poly([(50, 624), (550, 624), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(line(212, 624, 118, 744, sw=2.6))
    s.append(line(388, 624, 482, 744, sw=2.6))
    # MONUMENTAL RECTANGULAR NEOCLASSICAL ARC DE TRIOMPHE MASS!
    s.append(rect(96, 196, 408, 428, fill="white", sw=4.4))
    # Crown attic story with circular French shield medallions!
    s.append(rect(86, 184, 428, 22, fill="white", sw=3.8))
    s.append(rect(86, 256, 428, 24, fill="white", sw=3.8))
    for mx in (142, 204, 268, 332, 396, 458):
        s.append(oval(mx, 232, 16, 16, fill="white", sw=2.6))
    # Classical frieze entablature band above main arch!
    s.append(rect(96, 280, 408, 46, fill="white", sw=3.6))
    for fx in range(124, 488, 38):
        s.append(line(fx, 286, fx, 320, sw=2.0))
    # GRAND TOWERING CENTRAL TRIUMPHAL VAULT ARCHWAY!
    s.append(poly(_arch_poly(300, 624, 176, 174, arch_r=88, steps=18), fill="white", sw=4.4))
    # Inner recessed perspective arch vault rim!
    s.append(poly(_arch_poly(300, 624, 144, 164, arch_r=72, steps=16), fill="white", sw=2.8))
    # Eternal Flame pedestal centered under the arch!
    s.append(oval(300, 646, 36, 12, fill="white", sw=2.8))
    s.append(poly([(292, 642), (300, 616), (308, 642)], fill="white", sw=2.4))
    # Sculpted neoclassical relief medallions & La Marseillaise panels on both giant piers!
    for px in (154, 446):
        s.append(rect(px - 36, 366, 72, 76, fill="white", sw=3.0))
        s.append(oval(px, 404, 22, 22, fill="white", sw=2.4))
        s.append(rect(px - 36, 466, 72, 128, fill="white", sw=3.2))
        s.append(poly([(px - 22, 578), (px, 486), (px + 22, 578)], fill="white", sw=2.4))
    return s


def draw_82_chinese_moon_gate_garden():
    """Serene Suzhou Chinese Garden whitewashed wall pierced by a grand circular Moon Gate framing pond & pagoda!"""
    s = page_frame("double")
    # Classic sweeping upturned Chinese grey-tile garden wall coping roof along top!
    s.append(poly([(50, 174), (104, 134), (496, 134), (550, 174), (550, 198), (50, 198)], fill="white", sw=4.2))
    # Whitewashed Suzhou courtyard plaster wall filling canvas!
    s.append(rect(50, 198, 500, 546, fill="white", sw=4.0))
    # Traditional Chinese octagonal lattice window peek-holes flanking upper wall corners!
    for wx in (104, 496):
        s.append(poly(reg_poly(wx, 276, 32, 8, 22.5), fill="white", sw=3.0))
        s.append(line(wx - 24, 276, wx + 24, 276, sw=2.0))
        s.append(line(wx, 252, wx, 300, sw=2.0))
    # GRAND ICONIC PERFECT-CIRCLE CHINESE MOON GATE PORTAL!
    cx, cy = 300, 466
    s.append(oval(cx, cy, 192, 192, fill="white", sw=4.6))
    s.append(oval(cx, cy, 174, 174, fill="white", sw=3.2))
    # TRANQUIL SUZHOU GARDEN SCENE VISIBLE THROUGH THE CIRCULAR MOON GATE!
    # Distant misty hill & miniature garden pavilion silhouette!
    s.append(poly([(148, 514), (224, 444), (318, 476), (404, 434), (452, 514)], fill="white", sw=2.8))
    # Tiny distant Chinese tea-house pavilion perched on right hill inside circle!
    s.append(rect(344, 386, 54, 48, fill="white", sw=2.6))
    s.append(poly([(328, 386), (371, 352), (414, 386)], fill="white", sw=2.8))
    # Tranquil lotus pond & miniature curved zig-zag stone garden bridge inside lower circle!
    s.append(line(134, 514, 466, 514, sw=3.0))
    s.append(poly([(196, 576), (256, 514), (344, 514), (404, 576)], fill="white", sw=3.0))
    for bx in (256, 300, 344):
        s.append(line(bx, 514, bx, 544, sw=2.2))
    # Stepping stone threshold at bottom of Moon Gate!
    s.append(rect(186, 624, 228, 34, fill="white", sw=3.8))
    s.append(poly([(204, 658), (396, 658), (434, 736), (166, 736)], fill="white", sw=3.4))
    # Bamboo stalks framing bottom corners outside wall
    for bx in (86, 514):
        s.append(rect(bx - 7, 486, 14, 246, fill="white", sw=2.8))
        for ny in (536, 594, 654):
            s.append(line(bx - 10, ny, bx + 10, ny, sw=2.6))
    return s


def draw_83_grand_tiered_plaza_fountain():
    """Baroque Roman three-tier sculpted marble piazza fountain with wide scalloped basins & arching water jets!"""
    s = page_frame("arch")
    cloud_puff(s, 152, 168, 102, 34, sw=2.4)
    cloud_puff(s, 448, 168, 102, 34, sw=2.4)
    # Classical Roman piazza pavement & arched background loggia wall!
    s.append(poly([(50, 566), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(rect(66, 412, 468, 154, fill="white", sw=3.4))
    for ax in (118, 208, 392, 482):
        s.append(poly(_arch_poly(ax, 566, 56, 76, arch_r=28), fill="white", sw=2.6))
    # GRAND OCTAGONAL GROUND MARBLE FOUNTAIN POOL BASIN!
    s.append(poly([(86, 706), (118, 608), (482, 608), (514, 706)], fill="white", sw=4.2))
    s.append(oval(300, 616, 184, 32, fill="white", sw=3.8))
    # Sculpted marble center pedestal rising through 3 cascading scalloped bowls!
    s.append(rect(268, 496, 64, 120, fill="white", sw=3.8))
    # TIER 1: Wide lower scalloped shell fountain basin!
    s.append(poly([(154, 466), (446, 466), (404, 514), (196, 514)], fill="white", sw=4.2))
    # TIER 2: Middle sculpted marble pedestal & bowl!
    s.append(rect(278, 384, 44, 84, fill="white", sw=3.6))
    s.append(poly([(204, 356), (396, 356), (366, 394), (234, 394)], fill="white", sw=4.0))
    # TIER 3: Upper finial urn & crowning water plume!
    s.append(rect(286, 286, 28, 72, fill="white", sw=3.4))
    s.append(oval(300, 276, 36, 18, fill="white", sw=3.6))
    # SPARKLING ARCHING FOUNTAIN WATER JETS CASCADING DOWN ALL 3 TIERS!
    for side in (-1, 1):
        # Top plume sprays
        s.extend(open_curve([(300, 266), (300 + side * 44, 212), (300 + side * 78, 356)], sw=2.8))
        # Mid bowl overflow cascades
        s.extend(open_curve([(300 + side * 86, 366), (300 + side * 124, 396), (300 + side * 134, 466)], sw=2.8))
        # Lower bowl waterfall sheets into ground pool!
        s.extend(open_curve([(300 + side * 138, 476), (300 + side * 168, 524), (300 + side * 164, 612)], sw=3.0))
    return s


def draw_84_victorian_glass_conservatory():
    """Kew Gardens-style Victorian wrought-iron & glass Palm House conservatory with sweeping ribbed dome & palms!"""
    s = page_frame("double")
    _sun_with_rays(s, 456, 138, r=34, rays=8)
    cloud_puff(s, 146, 146, 114, 38, sw=2.4)
    # Botanical garden formal flowerbed terrace foreground!
    s.append(poly([(50, 616), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(poly([(244, 616), (356, 616), (396, 744), (204, 744)], fill="white", sw=3.2))
    # Flanking symmetrical curvilinear glass conservatory wings!
    s.append(poly(_arch_poly(146, 616, 168, 86, arch_r=78, steps=12), fill="white", sw=3.8))
    s.append(poly(_arch_poly(454, 616, 168, 86, arch_r=78, steps=12), fill="white", sw=3.8))
    for vx in (96, 134, 172, 428, 466, 504):
        s.append(line(vx, 486, vx, 616, sw=2.0))
    # GRAND CENTRAL CURVILINEAR IRON-AND-GLASS VICTORIANS PALM HOUSE VAULT!
    s.append(poly(_arch_poly(300, 616, 264, 168, arch_r=138, steps=18), fill="white", sw=4.4))
    # Upper crowning glass ventilation lantern dome!
    s.append(rect(244, 266, 112, 46, fill="white", sw=3.6))
    s.append(poly(_arch_poly(300, 266, 112, 6, arch_r=54, steps=12), fill="white", sw=3.8))
    s.append(line(300, 212, 300, 178, sw=3.0))
    # Crisp Victorian wrought-iron glass grid ribs curving across the conservatory!
    for rx in (224, 262, 300, 338, 376):
        s.append(line(rx, 336, rx, 616, sw=2.0))
    for ry in (396, 466, 536):
        s.append(line(172, ry, 428, ry, sw=2.0))
    # Ornate arched glass conservatory entrance porch & visible tropical palm fronds inside!
    s.append(poly(_arch_poly(300, 616, 98, 76, arch_r=49), fill="white", sw=4.0))
    # Formal trimmed garden hedge balls flanking pathway
    for bx in (118, 176, 424, 482):
        s.append(oval(bx, 668, 28, 28, fill="white", sw=2.8))
    return s


def draw_85_royal_park_bandstand_gazebo():
    """Victorian octagonal wrought-iron Royal Park Bandstand Gazebo with scalloped cupola, railings & garden blooms!"""
    s = page_frame("double")
    _sun_with_rays(s, 138, 142, r=34, rays=8)
    cloud_puff(s, 452, 148, 114, 38, sw=2.4)
    # Lush royal park lawn & curved gravel promenade!
    s.append(poly([(50, 616), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Raised octagonal stone bandstand stage deck & front curved steps!
    s.append(rect(108, 536, 384, 80, fill="white", sw=4.2))
    s.append(poly([(236, 556), (364, 556), (388, 636), (212, 636)], fill="white", sw=3.6))
    for sy in (578, 600, 620):
        s.append(line(226, sy, 374, sy, sw=2.2))
    # Ornamental wrought-iron bandstand railings flanking steps!
    for rx, rw in ((108, 128), (364, 128)):
        s.append(rect(rx, 476, rw, 60, fill="white", sw=3.4))
        for bx in range(rx + 18, rx + rw - 8, 22):
            s.append(line(bx, 478, bx, 534, sw=2.0))
    # Four slender Victorian cast-iron pavilion columns with arched fretwork spandrels!
    for cx in (128, 228, 372, 472):
        s.append(rect(cx - 10, 316, 20, 220, fill="white", sw=3.4))
    for ax in (178, 300, 422):
        s.append(arc(ax, 366, 48, 34, 180, 360, sw=2.8))
    # Music stand & grand tuba silhouette standing ready inside bandstand!
    s.append(line(300, 444, 300, 534, sw=3.0))
    s.append(rect(278, 424, 44, 26, fill="white", sw=2.6))
    # ICONIC SWEEPING OCTAGONAL SCALLOPED BANDSTAND ROOF & LANTERN CUPOLA!
    s.append(poly([(76, 326), (144, 244), (300, 174), (456, 244), (524, 326)], fill="white", sw=4.4))
    # Faceted roof rib ridges meeting at cupola!
    for rx in (164, 244, 356, 436):
        s.append(line(rx, 324, 300, 174, sw=2.4))
    # Decorative scalloped fringe trim under eaves!
    for sx in range(96, 516, 34):
        s.append(arc(sx, 326, 17, 14, 0, 180, sw=2.4))
    # Crowned weathervane spire!
    s.append(oval(300, 156, 18, 20, fill="white", sw=3.4))
    s.append(line(300, 136, 300, 96, sw=3.2))
    # Park trees framing corners
    for cx in (86, 514):
        s.append(rect(cx - 7, 566, 14, 96, fill="white", sw=2.8))
        cloud_puff(s, cx, 536, 72, 56, sw=2.8)
    return s


def draw_86_spanish_plaza_colonnade():
    """Seville's grand Plaza de Espana sweeping arched Renaissance brick colonnade, corner towers & tiled canal bridge!"""
    s = page_frame("double")
    _sun_with_rays(s, 300, 138, r=36, rays=10)
    # Semicircular Spanish canal water curving across lower plaza!
    s.append(poly([(50, 566), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Grand sweeping curved Renaissance gallery arcade!
    s.append(rect(76, 386, 448, 180, fill="white", sw=4.0))
    # Twin tall ornate Baroque Spanish corner towers framing left & right ends!
    for tx in (104, 496):
        s.append(rect(tx - 34, 206, 68, 360, fill="white", sw=4.0))
        s.append(rect(tx - 26, 156, 52, 52, fill="white", sw=3.6))
        s.append(poly([(tx - 24, 156), (tx, 96), (tx + 24, 156)], fill="white", sw=3.8))
        s.append(poly(_arch_poly(tx, 276, 28, 34, arch_r=14), fill="white", sw=2.4))
        s.append(poly(_arch_poly(tx, 366, 28, 34, arch_r=14), fill="white", sw=2.4))
    # Upper & lower rows of rhythmic Spanish Moorish-Renaissance arches!
    for ax in (184, 242, 300, 358, 416):
        s.append(poly(_arch_poly(ax, 466, 42, 42, arch_r=21), fill="white", sw=2.8))
        s.append(poly(_arch_poly(ax, 566, 44, 52, arch_r=22), fill="white", sw=3.0))
    # Iconic blue-and-yellow ceramic tiled arched canal footbridge spanning center foreground!
    s.append(poly([(176, 696), (224, 608), (376, 608), (424, 696)], fill="white", sw=4.0))
    s.append(poly(_arch_poly(300, 696, 146, 14, arch_r=52), fill="white", sw=3.6))
    # Decorative balustrade posts along the tiled bridge!
    for bx in (204, 252, 300, 348, 396):
        s.append(line(bx, 608, bx, 634, sw=2.4))
    # Rowboat floating beneath Spanish canal bridge!
    s.append(poly([(256, 706), (344, 706), (332, 728), (268, 728)], fill="white", sw=2.8))
    return s


def draw_87_venetian_grand_canal_arch():
    """Venice's famous enclosed white limestone Bridge of Sighs spanning high between twin ornate palaces over a canal!"""
    s = page_frame("double")
    cloud_puff(s, 300, 128, 108, 34, sw=2.4)
    # Narrow Venetian canal water glittering between sheer stone palace walls!
    s.append(poly([(164, 594), (436, 594), (436, 744), (164, 744)], fill="white", sw=3.6))
    # TWIN TALL VENETIAN BAROQUE PALACES (Doge's Palace LEFT & Old Prison RIGHT) rising edge-to-edge!
    s.append(rect(50, 96, 148, 648, fill="white", sw=4.2))
    s.append(rect(402, 96, 148, 648, fill="white", sw=4.2))
    # Tall arched Venetian palazzo windows climbing both sheer canyon walls!
    for wy in (166, 286, 476, 596):
        s.append(poly(_arch_poly(124, wy + 76, 54, 48, arch_r=27), fill="white", sw=3.0))
        s.append(poly(_arch_poly(476, wy + 76, 54, 48, arch_r=27), fill="white", sw=3.0))
    # ICONIC ENCLOSED BAROQUE WHITE-MARBLE BRIDGE OF SIGHS spanning high across the canal!
    s.append(poly([(188, 326), (300, 294), (412, 326), (412, 466), (300, 424), (188, 466)], fill="white", sw=4.4))
    # Sweeping Baroque underside stone arch vault!
    s.append(poly(_arch_poly(300, 466, 206, 6, arch_r=54, steps=14), fill="white", sw=3.6))
    # Famous twin barred stone lattice windows centered on the enclosed bridge!
    for wx in (264, 336):
        s.append(rect(wx - 22, 338, 44, 56, fill="white", sw=3.0))
        s.append(line(wx, 340, wx, 392, sw=2.0))
        s.append(line(wx - 20, 366, wx + 20, 366, sw=2.0))
    # Venetian Gondola gliding peacefully underneath the Bridge of Sighs!
    s.append(poly([(224, 676), (244, 706), (356, 706), (382, 666), (364, 688), (248, 688)], fill="white", sw=3.4))
    s.append(line(344, 664, 384, 722, sw=2.4))
    return s


def draw_88_market_square_clock_hall():
    """Half-timbered Bavarian European Market Square Guildhall with stepped gable, Glockenspiel clock & striped stalls!"""
    s = page_frame("double")
    cloud_puff(s, 134, 136, 108, 36, sw=2.4)
    cloud_puff(s, 466, 136, 108, 36, sw=2.4)
    # Cobblestone market square foreground!
    s.append(poly([(50, 624), (550, 624), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Grand European stepped-gable Town Hall facade!
    s.append(rect(134, 286, 332, 338, fill="white", sw=4.2))
    # Iconic Bavarian stepped merchant gable roof & clock bell turret!
    gable = [
        (134, 286), (134, 252), (176, 252), (176, 218), (218, 218), (218, 184),
        (264, 184), (264, 152), (336, 152), (336, 184), (382, 184), (382, 218),
        (424, 218), (424, 252), (466, 252), (466, 286),
    ]
    s.append(poly(gable, fill="white", sw=4.0))
    s.append(poly([(276, 152), (300, 86), (324, 152)], fill="white", sw=3.6))
    # Ornate round chiming Town Hall Glockenspiel clock face!
    cx, cy = 300, 266
    s.append(oval(cx, cy, 44, 44, fill="white", sw=3.8))
    s.append(line(cx, cy, cx, cy - 28, sw=3.4))
    s.append(line(cx, cy, cx + 22, cy - 10, sw=3.6))
    # Crisp Bavarian half-timbered cross-beam woodwork across middle story!
    s.append(line(134, 344, 466, 344, sw=3.2))
    s.append(line(134, 466, 466, 466, sw=3.2))
    for tx in (206, 300, 394):
        s.append(line(tx, 344, tx, 466, sw=3.0))
    for wx in (156, 232, 326, 402):
        s.append(rect(wx, 368, 42, 66, fill="white", sw=2.6))
    # Central arched Guildhall entrance portal!
    s.append(poly(_arch_poly(300, 624, 88, 76, arch_r=44), fill="white", sw=3.8))
    # TWO CHEERFUL STRIPED MARKET SQUARE AWNING STALLS flanking left & right foreground!
    for sx in (64, 386):
        s.append(rect(sx, 566, 150, 96, fill="white", sw=3.6))
        # Striped scalloped market awning canopy!
        s.append(poly([(sx - 10, 566), (sx + 10, 514), (sx + 140, 514), (sx + 160, 566)], fill="white", sw=3.8))
        for ax in range(sx + 20, sx + 144, 30):
            s.append(line(ax, 516, ax, 564, sw=2.4))
        # Fruit & bakery crates on counter!
        for bx in (sx + 28, sx + 75, sx + 122):
            s.append(oval(bx, 616, 18, 14, fill="white", sw=2.4))
    return s


def draw_89_zen_garden_torii_walkway():
    """Kyoto's hypnotic Fushimi Inari perspective tunnel of nested receding Torii gates winding uphill through pines!"""
    s = page_frame("double")
    # Mountain forest backdrop & mossy stone path climbing straight into vanishing point!
    s.append(poly([(50, 654), (550, 654), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(poly([(104, 744), (274, 486), (326, 486), (496, 744)], fill="white", sw=3.4))
    for sy in (536, 586, 646, 706):
        frac = (sy - 486) / (744 - 486)
        hw = 26 + frac * 168
        s.append(line(300 - hw, sy, 300 + hw, sy, sw=2.2))
    # FIVE NESTED RECEDING PERSPECTIVE TORII GATES (drawn back-to-front for crisp tunnel depth!)
    scales = [0.24, 0.36, 0.52, 0.72, 0.96]
    for sc in scales:
        by = 486 + sc * 204
        h = 376 * sc
        ty = by - h
        hw = 176 * sc
        pw = 26 * sc
        # Twin vertical Torii pillars!
        s.append(rect(300 - hw, ty, pw, h, fill="white", sw=max(2.2, 4.0 * sc)))
        s.append(rect(300 + hw - pw, ty, pw, h, fill="white", sw=max(2.2, 4.0 * sc)))
        # Lower tie-beam (nuki)
        s.append(rect(300 - hw * 1.18, ty + h * 0.16, hw * 2.36, 24 * sc, fill="white", sw=max(2.0, 3.6 * sc)))
        # Sweeping upturned upper Torii lintel (kasagi)!
        s.append(poly([
            _clamp(300 - hw * 1.32, ty - 16 * sc),
            _clamp(300, ty + 4 * sc),
            _clamp(300 + hw * 1.32, ty - 16 * sc),
            _clamp(300 + hw * 1.24, ty + 20 * sc),
            _clamp(300, ty + 28 * sc),
            _clamp(300 - hw * 1.24, ty + 20 * sc),
        ], fill="white", sw=max(2.2, 4.0 * sc)))
    # Traditional stone lanterns flanking the tunnel entrance!
    for lx in (86, 514):
        s.append(rect(lx - 12, 654, 24, 62, fill="white", sw=3.0))
        s.append(rect(lx - 18, 616, 36, 38, fill="white", sw=3.0))
        s.append(poly([(lx - 26, 616), (lx, 588), (lx + 26, 616)], fill="white", sw=3.2))
    return s


def draw_90_moonlit_courtyard_fountain():
    """Peaceful moonlit Mediterranean monastery cloister arcade surrounding a carved stone wishing-well fountain!"""
    s = page_frame("arch")
    s.append(crescent_moon_poly(300, 168, 38, sw=3.0))
    for sx, sy in ((168, 166), (432, 166), (224, 126), (376, 126)):
        s.append(poly(star_pts(sx, sy, 12, 5, 4), fill="white", sw=2.0))
    # Courtyard flagstone floor!
    s.append(poly([(50, 566), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Classical cloister arcade gallery spanning across mid-ground with tiled sloped roof!
    s.append(poly([(50, 316), (96, 256), (504, 256), (550, 316)], fill="white", sw=4.0))
    s.append(rect(50, 316, 500, 250, fill="white", sw=4.0))
    # Five graceful Romanesque cloister arches opening onto the night courtyard!
    for ax in (108, 204, 300, 396, 492):
        s.append(poly(_arch_poly(ax, 536, 72, 126, arch_r=36), fill="white", sw=3.4))
    # Low stone cloister parapet bench wall!
    s.append(rect(50, 514, 500, 52, fill="white", sw=3.6))
    # CHARMING CARVED STONE CLOISTER GARDEN WELL & WROUGHT-IRON SCROLL ARCH IN CENTER FOREGROUND!
    s.append(rect(224, 594, 152, 96, fill="white", sw=4.2))
    s.append(oval(300, 594, 86, 22, fill="white", sw=3.8))
    # Masonry stone blocks on well base
    for wy in (626, 658):
        s.append(line(226, wy, 374, wy, sw=2.2))
    # Twin wrought-iron scroll posts & hanging brass bucket over well!
    s.append(line(236, 588, 236, 456, sw=3.6))
    s.append(line(364, 588, 364, 456, sw=3.6))
    s.append(arc(300, 456, 64, 56, 180, 360, sw=3.8))
    s.append(line(300, 400, 300, 514, sw=2.6))
    s.append(poly([(278, 514), (322, 514), (314, 558), (286, 558)], fill="white", sw=3.2))
    # Cypress silhouettes rising behind the cloister wall!
    _cypress(s, 124, 266, h=96, rx=16)
    _cypress(s, 476, 266, h=96, rx=16)
    return s


# ===========================================================================
# THEME 10: ENGINEERING MARVELS (91 - 100)
# ===========================================================================

def draw_91_giant_riverfront_ferris_wheel():
    """London Eye-style giant cantilevered spoked riverfront observation Ferris wheel with 12 glass passenger pods!"""
    s = page_frame("double")
    cloud_puff(s, 118, 96, 98, 32, sw=2.4)
    cloud_puff(s, 482, 96, 98, 32, sw=2.4)
    # Riverfront embankment & Thames river boat foreground!
    s.append(poly([(50, 624), (550, 624), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(rect(50, 594, 500, 32, fill="white", sw=3.6))
    for wy in (676, 718):
        s.extend(open_curve([(86, wy), (224, wy - 10), (376, wy + 10), (514, wy - 6)], sw=2.4))
    # Massive twin angled A-frame steel support legs anchoring the giant wheel hub!
    s.append(ribbon([(176, 608), (294, 344)], [24, 18], fill="white", sw=4.0))
    s.append(ribbon([(424, 608), (306, 344)], [24, 18], fill="white", sw=4.0))
    # GIANT CONCENTRIC OBSERVATION WHEEL RIMS & RADIATING CABLE SPOKES!
    cx, cy = 300, 344
    s.append(oval(cx, cy, 206, 206, fill="white", sw=4.4))
    s.append(oval(cx, cy, 178, 178, fill="white", sw=3.2))
    for k in range(12):
        ang = k * (2 * math.pi / 12)
        s.append(line(cx, cy, cx + math.cos(ang) * 204, cy + math.sin(ang) * 204, sw=2.2))
    s.append(oval(cx, cy, 34, 34, fill="white", sw=4.0))
    # TWELVE ICONIC OVAL GLASS OBSERVATION CAPSULES orbiting the outer rim!
    for k in range(12):
        ang = k * (2 * math.pi / 12)
        px = cx + math.cos(ang) * 212
        py = cy + math.sin(ang) * 212
        s.append(oval(px, py, 24, 16, fill="white", sw=3.2))
        s.append(line(px - 18, py, px + 18, py, sw=1.8))
    return s


def draw_92_solar_geodesic_eco_dome():
    """Buckminster Fuller / Montreal Biosphere triangulated spherical Geodesic Eco-Dome filled with lush trees!"""
    s = page_frame("double")
    _sun_with_rays(s, 456, 138, r=36, rays=10)
    cloud_puff(s, 144, 146, 114, 38, sw=2.4)
    # Eco-park pond & concrete entrance plaza foreground!
    s.append(poly([(50, 608), (550, 608), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(poly([(244, 608), (356, 608), (396, 744), (204, 744)], fill="white", sw=3.2))
    # ICONIC GIANT SPHERICAL GEODESIC DOME SHELL!
    cx, cy, R = 300, 444, 212
    s.append(oval(cx, cy, R, R, fill="white", sw=4.4))
    # Crisp geodesic triangular structural lattice rings & struts!
    # Three horizontal latitude chords + radiating triangulation diagonals!
    ring_ys = [306, 396, 486, 566]
    ring_pts = []
    for ry in ring_ys:
        dy = ry - cy
        half_w = math.sqrt(max(100, R * R - dy * dy))
        s.append(line(cx - half_w, ry, cx + half_w, ry, sw=2.4))
        n = 4 if abs(dy) > 100 else 6
        pts = [(cx - half_w + (k / float(n)) * (2 * half_w), ry) for k in range(n + 1)]
        ring_pts.append(pts)
    # Connect crown apex to top ring
    for px, py in ring_pts[0]:
        s.append(line(cx, cy - R, px, py, sw=2.2))
    # Zig-zag geodesic triangles between adjacent latitude rings!
    for r_idx in range(len(ring_pts) - 1):
        upper = ring_pts[r_idx]
        lower = ring_pts[r_idx + 1]
        for i, (ux, uy) in enumerate(upper):
            j1 = min(len(lower) - 1, int(i * (len(lower) - 1) / max(1, len(upper) - 1)))
            j2 = min(len(lower) - 1, j1 + 1)
            s.append(line(ux, uy, lower[j1][0], lower[j1][1], sw=2.2))
            s.append(line(ux, uy, lower[j2][0], lower[j2][1], sw=2.2))
    # Elevated concrete entrance tunnel & glass portal at base of sphere!
    s.append(rect(224, 544, 152, 74, fill="white", sw=4.0))
    s.append(poly(_arch_poly(300, 618, 72, 36, arch_r=36), fill="white", sw=3.6))
    # Park evergreens flanking the eco-dome!
    _pine_tree(s, 86, 654, h=112, w=56)
    _pine_tree(s, 514, 654, h=112, w=56)
    return s


def draw_93_singapore_marina_skypark():
    """Singapore's unmistakable Marina Bay Sands 3 curved skyscrapers crowned by a giant boat-shaped SkyPark deck!"""
    s = page_frame("double")
    cloud_puff(s, 146, 118, 112, 36, sw=2.4)
    _sun_with_rays(s, 466, 108, r=30, rays=8)
    # Marina Bay waterfront & rippling skyline reflections!
    s.append(poly([(50, 616), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.6))
    for wy in (664, 708):
        s.extend(open_curve([(86, wy), (224, wy - 10), (376, wy + 10), (514, wy - 6)], sw=2.4))
    # THREE ICONIC SLOPED-LEG GLASS SKYSCRAPER TOWERS standing in a rhythmic trio!
    for tx in (152, 300, 448):
        # Twin angled legs converging smoothly upward like a deck of cards!
        s.append(poly([(tx - 48, 616), (tx - 32, 266), (tx + 32, 266), (tx + 48, 616)], fill="white", sw=4.0))
        # Central recessed vertical atrium glass seam!
        s.append(line(tx, 272, tx, 612, sw=2.6))
        # Crisp horizontal hotel floor bands!
        for fy in range(306, 600, 34):
            s.append(line(tx - 34, fy, tx + 34, fy, sw=2.0))
    # ICONIC GIGANTIC BOAT-SHAPED CANTILEVERED SKYPARK DECK resting across ALL THREE TOWERS!
    skypark = [
        (58, 224), (108, 266), (486, 266), (542, 236), (524, 212), (96, 212),
    ]
    s.append(poly(skypark, fill="white", sw=4.4))
    s.append(line(96, 238, 514, 238, sw=2.4))
    # Tiny tropical rooftop infinity-pool palm trees crowning the SkyPark deck!
    for px in (164, 264, 356, 444):
        s.append(line(px, 212, px, 182, sw=2.6))
        s.append(oval(px, 176, 16, 10, fill="white", sw=2.2))
    return s


def draw_94_hoover_dam_arch_wall():
    """Massive curved concrete Hoover Dam wedged between sheer Black Canyon cliffs with twin intake towers & spillway!"""
    s = page_frame("double")
    _sun_with_rays(s, 300, 128, r=34, rays=10)
    # Lake Mead reservoir water high behind the dam crest!
    s.append(poly([(134, 256), (466, 256), (466, 336), (134, 336)], fill="white", sw=3.2))
    # SHEER TOWERING LEFT & RIGHT BLACK CANYON ROCK WALLS pinching inward!
    s.append(poly([(50, 144), (144, 166), (176, 336), (224, 594), (196, 744), (50, 744)], fill="white", sw=4.2))
    s.append(poly([(550, 144), (456, 166), (424, 336), (376, 594), (404, 744), (550, 744)], fill="white", sw=4.2))
    # Twin iconic Art Deco cylindrical concrete Intake Towers rising out of Lake Mead!
    for ix in (212, 388):
        s.append(rect(ix - 18, 212, 36, 98, fill="white", sw=3.4))
        s.append(oval(ix, 212, 22, 10, fill="white", sw=3.0))
    # MASSIVE SWEEPING CURVED CONCRETE GRAVITY-ARCH DAM WALL!
    dam = [
        (134, 294), (224, 316), (376, 316), (466, 294),
        (396, 616), (300, 636), (204, 616),
    ]
    s.append(poly(dam, fill="white", sw=4.4))
    # Curved roadway parapet crowning the sweeping top rim of Hoover Dam!
    s.append(poly([(134, 294), (224, 316), (376, 316), (466, 294),
                   (466, 326), (376, 348), (224, 348), (134, 326)], fill="white", sw=3.8))
    # Vertical Art Deco concrete expansion-joint buttress ribs tapering down the giant dam face!
    for f in (-0.65, -0.32, 0.0, 0.32, 0.65):
        s.append(line(300 + f * 144, 346, 300 + f * 96, 622, sw=2.4))
    # Hydroelectric powerhouse building & foaming Colorado River rushing away below!
    s.append(rect(204, 594, 192, 54, fill="white", sw=3.8))
    for wx in range(224, 386, 28):
        s.append(rect(wx, 606, 16, 26, fill="white", sw=2.2))
    s.append(poly([(196, 648), (404, 648), (424, 744), (176, 744)], fill="white", sw=3.6))
    for wy in (682, 716):
        s.extend(open_curve([(206, wy), (268, wy - 10), (332, wy + 10), (394, wy - 6)], sw=2.6))
    return s


def draw_95_mountaintop_star_observatory():
    """Sleek hemispherical mountaintop astronomical observatory dome with giant telescope aiming at ringed Saturn!"""
    s = page_frame("double")
    # Starry deep-space sky with ringed Saturn & twinkling constellations!
    s.append(oval(134, 168, 28, 28, fill="white", sw=3.2))
    s.append(rot_oval(134, 168, 56, 12, -22, fill="white", sw=2.8))
    s.append(oval(134, 168, 26, 26, fill="white", sw=3.0))
    for sx, sy, sr in ((266, 118, 15), (446, 146, 18), (488, 256, 13), (96, 286, 12)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 5), fill="white", sw=2.2))
    # Rocky mountaintop summit ridge!
    s.append(poly([(50, 624), (176, 566), (424, 566), (550, 624), (550, 744), (50, 744)], fill="white", sw=4.0))
    # Cylindrical modern observatory base drum with entry stairway!
    s.append(rect(134, 434, 332, 162, fill="white", sw=4.2))
    s.append(rect(122, 412, 356, 26, fill="white", sw=3.8))
    s.append(rect(266, 514, 68, 82, fill="white", sw=3.4))
    for wx in (168, 218, 382, 432):
        s.append(rect(wx - 14, 466, 28, 36, fill="white", sw=2.6))
    # GIANT SLEEK HEMISPHERICAL OBSERVATORY DOME WITH WIDE OPEN SHUTTER SLIT!
    s.append(poly(_arch_poly(300, 412, 336, 12, arch_r=184, steps=18), fill="white", sw=4.4))
    # Dramatic open shutter arch slit curving up the left-center side of the dome!
    s.append(poly([(204, 412), (204, 256), (266, 232), (266, 412)], fill="white", sw=3.6))
    # GIANT REFRACTING ASTRONOMICAL TELESCOPE BARREL protruding boldly toward ringed Saturn!
    s.append(ribbon([(264, 336), (168, 236)], [28, 22], fill="white", sw=4.0))
    s.append(oval(166, 234, 22, 12, fill="white", sw=3.2))
    # Pine silhouettes along mountain slope
    _pine_tree(s, 96, 686, h=96, w=54)
    _pine_tree(s, 504, 686, h=96, w=54)
    return s


def draw_96_art_deco_metropolis_spire():
    """New York's gleaming Chrysler Building Art Deco terraced sunburst-arch steel crown & triangular windows!"""
    s = page_frame("double")
    s.append(crescent_moon_poly(138, 146, 34, sw=2.8))
    for sx, sy in ((456, 134), (496, 206), (112, 236)):
        s.append(poly(star_pts(sx, sy, 13, 5, 4), fill="white", sw=2.0))
    # Flanking Art Deco Manhattan skyscraper shoulders at bottom!
    s.append(rect(50, 566, 118, 178, fill="white", sw=3.4))
    s.append(rect(432, 544, 118, 200, fill="white", sw=3.4))
    # Tall vertical skyscraper main limestone shaft!
    s.append(rect(168, 434, 264, 310, fill="white", sw=4.2))
    for vx in (212, 256, 300, 344, 388):
        s.append(line(vx, 444, vx, 736, sw=2.4))
    for hy in range(474, 726, 36):
        s.append(line(174, hy, 426, hy, sw=2.0))
    # Famous stainless-steel Art Deco eagle gargoyles jutting from 61st floor corners!
    s.append(poly([(168, 444), (104, 424), (134, 466), (168, 466)], fill="white", sw=3.4))
    s.append(poly([(432, 444), (496, 424), (466, 466), (432, 466)], fill="white", sw=3.4))
    # ICONIC 5-TIERED SCALLOPED SUNBURST-ARCH CHRYSLER BUILDING CROWN!
    arches = [
        (434, 256, 98, 5),
        (366, 212, 86, 5),
        (304, 168, 72, 3),
        (248, 124, 58, 3),
        (198, 82, 46, 1),
    ]
    for by, w, r, n_win in arches:
        s.append(poly(_arch_poly(300, by, w, 4, arch_r=r, steps=16), fill="white", sw=4.0))
        # Iconic radiating triangular Art Deco sunburst windows along every steel arch!
        for k in range(n_win):
            ang = math.radians(210 + (k + 0.5) * (120.0 / n_win))
            wx = 300 + math.cos(ang) * (w * 0.36)
            wy = by + math.sin(ang) * (r * 0.68)
            s.append(poly([
                _clamp(wx - 9, wy + 12), _clamp(wx, wy - 10), _clamp(wx + 9, wy + 12),
            ], fill="white", sw=2.2))
    # Soaring gleaming stainless-steel vertex needle spire!
    s.append(poly([(284, 164), (300, 52), (316, 164)], fill="white", sw=4.0))
    return s


def draw_97_panama_canal_ship_locks():
    """Ingenious stepped Panama Canal concrete ship locks with giant mitered steel gates & cargo ship ascending!"""
    s = page_frame("double")
    _sun_with_rays(s, 456, 134, r=34, rays=8)
    cloud_puff(s, 148, 138, 114, 38, sw=2.4)
    # Lush tropical Panama jungle hills in background!
    s.append(poly([(50, 296), (176, 236), (344, 276), (550, 224), (550, 744), (50, 744)], fill="white", sw=3.2))
    # STEPPED PERSPECTIVE CONCRETE CANAL LOCK WALLS framing the central waterway!
    s.append(poly([(50, 316), (218, 316), (124, 744), (50, 744)], fill="white", sw=4.2))
    s.append(poly([(382, 316), (550, 316), (550, 744), (476, 744)], fill="white", sw=4.2))
    # Upper canal water level, middle lock chamber & lower canal water!
    s.append(poly([(218, 316), (382, 316), (476, 744), (124, 744)], fill="white", sw=3.6))
    # Iconic giant angled V-shaped mitered steel Panama Lock Gates (upper & lower gates)!
    s.append(poly([(188, 434), (300, 412), (412, 434), (418, 476), (300, 454), (182, 476)], fill="white", sw=4.0))
    s.append(line(300, 412, 300, 454, sw=3.2))
    s.append(poly([(152, 608), (300, 582), (448, 608), (456, 656), (300, 628), (144, 656)], fill="white", sw=4.0))
    s.append(line(300, 582, 300, 628, sw=3.2))
    # CARGO CONTAINER SHIP floating proudly inside the upper lock chamber!
    s.append(poly([(236, 412), (246, 366), (354, 366), (364, 412)], fill="white", sw=3.8))
    s.append(rect(256, 326, 88, 42, fill="white", sw=3.4))
    s.append(rect(274, 286, 52, 42, fill="white", sw=3.4))
    for wx in (284, 304):
        s.append(rect(wx, 296, 12, 14, fill="white", sw=2.0))
    # Iconic electric Panama "Mule" towing locomotives on rails along both concrete lock walls!
    for lx, ly in ((144, 514), (456, 514)):
        s.append(rrect(lx - 26, ly - 16, 52, 32, 6, fill="white", sw=3.2))
    # Tropical canal palms along upper jungle banks
    _palm_tree(s, 86, 444, 72, 324)
    _palm_tree(s, 514, 444, 528, 324)
    return s


def draw_98_coastal_wind_turbine_ridge():
    """Three graceful towering clean-energy 3-blade wind turbines spinning over sunlit coastal green headlands!"""
    s = page_frame("double")
    _sun_with_rays(s, 456, 144, r=36, rays=10)
    cloud_puff(s, 146, 148, 118, 40, sw=2.4)
    # Sparkling coastal sea horizon & rolling layered green headland hills!
    s.append(poly([(50, 536), (550, 536), (550, 744), (50, 744)], fill="white", sw=3.4))
    s.append(poly([(50, 586), (224, 514), (424, 578), (550, 544), (550, 744), (50, 744)], fill="white", sw=3.8))
    s.append(poly([(50, 656), (344, 586), (550, 646), (550, 744), (50, 744)], fill="white", sw=3.8))
    # Helper to draw a sleek aerodynamic 3-blade wind turbine!
    def _turbine(cx, base_y, tower_h, blade_len, rot_deg):
        top_y = base_y - tower_h
        s.append(poly([(cx - 12, base_y), (cx - 5, top_y), (cx + 5, top_y), (cx + 12, base_y)], fill="white", sw=3.4))
        # Three sweeping tapered aerodynamic turbine blades!
        for k in range(3):
            ang = math.radians(rot_deg + k * 120)
            ca, sa = math.cos(ang), math.sin(ang)
            pa = ang + math.pi / 2
            bx, by = cx + ca * blade_len, top_y + sa * blade_len
            mx, my = cx + ca * (blade_len * 0.35), top_y + sa * (blade_len * 0.35)
            s.append(poly([
                _clamp(cx, top_y),
                _clamp(mx + math.cos(pa) * 14, my + math.sin(pa) * 14),
                _clamp(bx, by),
                _clamp(mx - math.cos(pa) * 8, my - math.sin(pa) * 8),
            ], fill="white", sw=3.4))
        s.append(oval(cx, top_y, 14, 14, fill="white", sw=3.4))

    # Three staggered clean-energy turbines creating dramatic depth!
    _turbine(152, 566, 224, 108, -75)
    _turbine(454, 576, 212, 102, -45)
    _turbine(300, 626, 286, 138, -90)
    # Swirly wind breeze curls sweeping across the sky!
    s.extend(open_curve([(76, 376), (144, 366), (176, 386)], sw=2.4))
    s.extend(open_curve([(424, 344), (486, 336), (524, 356)], sw=2.4))
    return s


def draw_99_spaceport_rocket_launch_tower():
    """Monumental steel spaceport umbilical launch gantry tower & swing arms cradling a multi-stage rocket on pad!"""
    s = page_frame("double")
    cloud_puff(s, 128, 148, 102, 34, sw=2.4)
    cloud_puff(s, 472, 166, 102, 34, sw=2.4)
    # Concrete spaceport flame-trench launchpad pedestal!
    s.append(poly([(50, 654), (550, 654), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(poly([(96, 654), (134, 586), (466, 586), (504, 654)], fill="white", sw=4.0))
    s.append(poly(_arch_poly(344, 654, 118, 22, arch_r=42), fill="white", sw=3.4))
    # TALL LATTICED STEEL UMBILICAL LAUNCH GANTRY TOWER ON LEFT!
    s.append(rect(134, 128, 108, 458, fill="white", sw=4.2))
    # Bold X-braced steel lattice bays climbing the gantry tower!
    for y0 in range(134, 540, 72):
        y1 = y0 + 72
        s.append(line(136, y0, 240, y1, sw=2.4))
        s.append(line(240, y0, 136, y1, sw=2.4))
        s.append(line(136, y1, 240, y1, sw=2.6))
    # Lightning arrestor mast & crane atop launch tower!
    s.append(line(188, 128, 188, 68, sw=3.6))
    # Three articulated crew-access & fuel umbilical swing arms reaching across to the rocket!
    for ay in (218, 336, 456):
        s.append(rect(242, ay, 72, 20, fill="white", sw=3.4))
    # SOARING MULTI-STAGE SPACE ROCKET POISED VERTICALLY ON RIGHT LAUNCHPAD!
    rx = 356
    # Booster fins & exhaust engine nozzles!
    s.append(poly([(rx - 44, 586), (rx - 82, 586), (rx - 44, 496)], fill="white", sw=3.8))
    s.append(poly([(rx + 44, 586), (rx + 82, 586), (rx + 44, 496)], fill="white", sw=3.8))
    # Main cylindrical rocket fuselage + upper stage taper + pointed command capsule!
    s.append(rect(rx - 44, 244, 88, 342, fill="white", sw=4.2))
    s.append(poly([(rx - 44, 244), (rx - 28, 158), (rx + 28, 158), (rx + 44, 244)], fill="white", sw=4.0))
    s.append(poly([(rx - 28, 158), (rx, 74), (rx + 28, 158)], fill="white", sw=4.2))
    # Stage separator bands & circular astronaut porthole!
    for sy in (316, 436, 514):
        s.append(line(rx - 42, sy, rx + 42, sy, sw=3.0))
    s.append(oval(rx, 278, 18, 18, fill="white", sw=3.0))
    # Exhaust clouds puffing out launchpad trench!
    cloud_puff(s, 356, 686, 148, 48, sw=3.0)
    return s


def draw_100_high_speed_bullet_train_viaduct():
    """Aerodynamic high-speed Shinkansen bullet train gliding smoothly across a modern arched sky-viaduct & skyline!"""
    s = page_frame("double")
    _sun_with_rays(s, 456, 138, r=36, rays=10)
    cloud_puff(s, 146, 148, 114, 38, sw=2.4)
    # Modern metropolitan skyline & distant mountain horizon behind viaduct!
    s.append(poly([(50, 424), (168, 286), (316, 396), (466, 266), (550, 376), (550, 744), (50, 744)], fill="white", sw=3.0))
    for bx, bw, bh in ((66, 56, 128), (132, 68, 174), (414, 62, 162), (484, 52, 118)):
        s.append(rect(bx, 476 - bh, bw, bh, fill="white", sw=3.2))
    # Modern park boulevard & river below viaduct!
    s.append(poly([(50, 624), (550, 624), (550, 744), (50, 744)], fill="white", sw=3.6))
    # SLEEK MODERN CONCRETE ARCHED SKY-VIADUCT spanning horizontally across mid-lower canvas!
    s.append(rect(50, 466, 500, 162, fill="white", sw=4.2))
    s.append(rect(50, 452, 500, 20, fill="white", sw=3.8))
    for ax in (134, 300, 466):
        s.append(poly(_arch_poly(ax, 628, 126, 48, arch_r=63, steps=14), fill="white", sw=3.8))
    # ICONIC AERODYNAMIC HIGH-SPEED BULLET TRAIN STREAKING RIGHT ACROSS TOP OF VIADUCT!
    train = [
        (54, 452), (54, 376), (398, 376), (476, 398), (534, 434), (534, 452),
    ]
    s.append(poly(train, fill="white", sw=4.4))
    # Aerodynamic racing stripe sweeping smoothly into the nose cone!
    s.append(line(56, 428, 524, 428, sw=3.4))
    # Sleek wrap-around cockpit windshield & panoramic bullet-train passenger windows!
    s.append(poly([(398, 384), (446, 398), (456, 418), (398, 418)], fill="white", sw=3.0))
    for wx in (78, 134, 190, 246, 302, 356):
        s.append(rrect(wx, 388, 38, 28, 6, fill="white", sw=2.6))
    # Overhead high-speed catenary pantograph arm & power line!
    s.append(line(50, 326, 550, 326, sw=2.2))
    s.append(poly([(224, 376), (256, 344), (236, 326), (276, 326), (256, 344)], fill="white", sw=2.8))
    # Dynamic speed lines trailing behind bullet train + park pines below!
    _pine_tree(s, 134, 706, h=86, w=48)
    _pine_tree(s, 300, 706, h=86, w=48)
    _pine_tree(s, 466, 706, h=86, w=48)
    return s


PART_2B_ITEMS = [
    ("Arctic Snow Igloo Village", "Cozy World Houses", draw_76_arctic_snow_igloo_village),
    ("Amsterdam Canal Townhouses", "Cozy World Houses", draw_77_amsterdam_canal_townhouses),
    ("Southwest Taos Adobe Pueblo", "Cozy World Houses", draw_78_southwest_adobe_pueblo),
    ("Provence Stone Watermill", "Cozy World Houses", draw_79_countryside_stone_watermill),
    ("Nordic A-Frame Forest Cabin", "Cozy World Houses", draw_80_starlight_forest_cabin),
    ("Paris Arc de Triomphe Plaza", "Plazas & Gates", draw_81_paris_arc_de_triomphe),
    ("Chinese Moon Gate Garden", "Plazas & Gates", draw_82_chinese_moon_gate_garden),
    ("Grand Tiered Plaza Fountain", "Plazas & Gates", draw_83_grand_tiered_plaza_fountain),
    ("Victorian Glass Conservatory", "Plazas & Gates", draw_84_victorian_glass_conservatory),
    ("Royal Park Bandstand Gazebo", "Plazas & Gates", draw_85_royal_park_bandstand_gazebo),
    ("Spanish Plaza Colonnade", "Plazas & Gates", draw_86_spanish_plaza_colonnade),
    ("Venice Bridge of Sighs Canal", "Plazas & Gates", draw_87_venetian_grand_canal_arch),
    ("Market Square Clock Hall", "Plazas & Gates", draw_88_market_square_clock_hall),
    ("Kyoto Fushimi Torii Tunnel", "Plazas & Gates", draw_89_zen_garden_torii_walkway),
    ("Moonlit Courtyard Cloister", "Plazas & Gates", draw_90_moonlit_courtyard_fountain),
    ("Giant Riverfront Ferris Wheel", "Engineering Marvels", draw_91_giant_riverfront_ferris_wheel),
    ("Solar Geodesic Eco-Dome", "Engineering Marvels", draw_92_solar_geodesic_eco_dome),
    ("Singapore Marina SkyPark", "Engineering Marvels", draw_93_singapore_marina_skypark),
    ("Hoover Dam Curved Arch Wall", "Engineering Marvels", draw_94_hoover_dam_arch_wall),
    ("Mountaintop Star Observatory", "Engineering Marvels", draw_95_mountaintop_star_observatory),
    ("Chrysler Art Deco Spire", "Engineering Marvels", draw_96_art_deco_metropolis_spire),
    ("Panama Canal Stepped Locks", "Engineering Marvels", draw_97_panama_canal_ship_locks),
    ("Coastal Wind Turbine Ridge", "Engineering Marvels", draw_98_coastal_wind_turbine_ridge),
    ("Spaceport Rocket Launch Tower", "Engineering Marvels", draw_99_spaceport_rocket_launch_tower),
    ("High-Speed Bullet Train Viaduct", "Engineering Marvels", draw_100_high_speed_bullet_train_viaduct),
]

assert len(PART_2B_ITEMS) == 25
