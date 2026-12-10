#!/usr/bin/env python3
"""
Medium Bundle 13: World Landmarks & Architecture — Part 1B (Drawings 26-50)

25 genuinely unique, richly detailed Medium-level architectural landmark coloring pages
with bold closed fillable panels, recognizable silhouettes, and zero duplicates:
  3. Ancient Civilizations (26-30)
  4. Americas & Modern (31-40)
  5. Castles & Fortresses (41-50)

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
# THEME 3: ANCIENT CIVILIZATIONS (26 - 30, Part 1B)
# ===========================================================================

def draw_26_roman_segovia_aqueduct():
    """Monumental two-story Roman granite Segovia Aqueduct spanning high across a sunny Spanish valley!"""
    s = page_frame("double")
    _sun_with_rays(s, 456, 136, r=36, rays=10)
    cloud_puff(s, 148, 142, 118, 40, sw=2.4)
    # Sunny Castilian valley hills & cobbled plaza below arches
    s.append(poly([(50, 624), (550, 624), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Main massive two-tier granite stone wall of the Segovia Aqueduct!
    s.append(rect(50, 236, 500, 388, fill="white", sw=4.0))
    # Top water channel parapet cornice
    s.append(rect(50, 212, 500, 28, fill="white", sw=3.8))
    # Mid-level stone stringcourse dividing lower giant arcade from upper arcade!
    s.append(rect(50, 396, 500, 26, fill="white", sw=3.6))
    # UPPER TIER: 5 tall slender Roman semicircular arches!
    for k in range(5):
        ax = 100 + k * 100
        s.append(poly(_arch_poly(ax, 396, 62, 108, arch_r=31), fill="white", sw=3.2))
    # LOWER TIER: 5 towering monumental granite pier arches!
    for k in range(5):
        ax = 100 + k * 100
        s.append(poly(_arch_poly(ax, 624, 64, 152, arch_r=32), fill="white", sw=3.4))
    # Crisp ashlar stone masonry lines on piers
    for py in (456, 514, 574):
        for px in (54, 140, 240, 340, 440):
            s.append(line(px, py, px + 22, py, sw=2.0))
    # Cozy Spanish cypresses & arched town fountain below
    _cypress(s, 100, 706, h=78, rx=14)
    _cypress(s, 500, 706, h=78, rx=14)
    s.append(oval(300, 696, 58, 18, fill="white", sw=2.8))
    return s


def draw_27_great_ziggurat_of_ur():
    """Ancient Mesopotamian Great Ziggurat of Ur with battered mud-brick terraces & triple converging staircases!"""
    s = page_frame("double")
    _sun_with_rays(s, 138, 146, r=36, rays=10)
    s.append(crescent_moon_poly(456, 146, 30, sw=2.6))
    # Euphrates desert sand plain
    s.append(poly([(50, 586), (550, 586), (550, 744), (50, 744)], fill="white", sw=3.6))
    # THREE MASSIVE BATTERED MESOPOTAMIAN MUD-BRICK TERRACES!
    s.append(poly([(64, 586), (92, 412), (508, 412), (536, 586)], fill="white", sw=4.0))
    s.append(poly([(124, 412), (146, 294), (454, 294), (476, 412)], fill="white", sw=3.8))
    s.append(poly([(196, 294), (212, 212), (388, 212), (404, 294)], fill="white", sw=3.8))
    # Vertical Mesopotamian recessed brick buttress pilasters along terraces!
    for bx in (124, 168, 432, 476):
        s.append(line(bx, 418, bx, 582, sw=2.4))
    for bx in (176, 218, 382, 424):
        s.append(line(bx, 300, bx, 408, sw=2.2))
    # ICONIC TRIPLE CONVERGING GRAND STAIRCASES meeting at the central entrance gatehouse!
    # Left angled ramp staircase
    s.append(poly([(106, 586), (264, 412), (264, 456), (146, 586)], fill="white", sw=3.4))
    # Right angled ramp staircase
    s.append(poly([(494, 586), (336, 412), (336, 456), (454, 586)], fill="white", sw=3.4))
    # Monumental central perpendicular stairway jutting forward!
    s.append(poly([(256, 676), (274, 386), (326, 386), (344, 676)], fill="white", sw=4.0))
    for sy in range(412, 668, 24):
        s.append(line(268, sy, 332, sy, sw=2.0))
    # Central mud-brick gatehouse portal crowning the stair junction!
    s.append(rect(264, 326, 72, 66, fill="white", sw=3.6))
    s.append(poly(_arch_poly(300, 392, 36, 30, arch_r=18), fill="white", sw=2.8))
    # Date palm trees flanking desert foreground
    _palm_tree(s, 86, 696, 76, 554)
    _palm_tree(s, 514, 696, 524, 554)
    return s


def draw_28_luxor_obelisk_and_pylon_temple():
    """Grand Egyptian Luxor Temple battered gateway pylons flanked by twin soaring obelisks & lotus columns!"""
    s = page_frame("double")
    # Winged Egyptian sun disc shining proudly over temple gateway!
    s.append(oval(300, 146, 34, 34, fill="white", sw=3.2))
    s.append(poly([(264, 146), (134, 124), (164, 168), (264, 158)], fill="white", sw=2.8))
    s.append(poly([(336, 146), (466, 124), (436, 168), (336, 158)], fill="white", sw=2.8))
    # Nile sandstone temple avenue
    s.append(poly([(50, 616), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.6))
    # TWIN MASSIVE SLOPING EGYPTIAN PYLON GATEWAY TOWERS!
    s.append(poly([(66, 616), (94, 294), (244, 294), (256, 616)], fill="white", sw=4.0))
    s.append(poly([(344, 616), (356, 294), (506, 294), (534, 616)], fill="white", sw=4.0))
    # Flared cavetto cornice moldings crowning both pylons
    s.append(poly([(86, 294), (78, 268), (254, 268), (246, 294)], fill="white", sw=3.4))
    s.append(poly([(354, 294), (346, 268), (522, 268), (514, 294)], fill="white", sw=3.4))
    # Central monumental Pharaoh temple portal lintel!
    s.append(rect(244, 396, 112, 42, fill="white", sw=3.8))
    s.append(rect(256, 438, 88, 178, fill="white", sw=3.6))
    # TWIN SOARING GRANITE OBELISKS standing guard right in front of the pylons!
    for ox in (164, 436):
        s.append(rect(ox - 28, 586, 56, 54, fill="white", sw=3.6))
        s.append(poly([(ox - 20, 586), (ox - 12, 224), (ox + 12, 224), (ox + 20, 586)], fill="white", sw=3.8))
        # Pyramidion pointed obelisk cap!
        s.append(poly([(ox - 12, 224), (ox, 176), (ox + 12, 224)], fill="white", sw=3.6))
        # Stylized cartouche hieroglyph panels down obelisk face!
        for hy in (286, 356, 426, 496):
            s.append(rrect(ox - 8, hy, 16, 42, 6, fill="white", sw=2.0))
    # Ceremonial avenue flagstones leading into temple portal
    s.append(line(256, 616, 196, 744, sw=2.6))
    s.append(line(344, 616, 404, 744, sw=2.6))
    return s


def draw_29_mayan_caracol_star_observatory():
    """Ancient Mayan El Caracol circular domed astronomical observatory under crescent moon & jungle stars!"""
    s = page_frame("arch")
    # Starry night astronomical sky above observatory!
    s.append(crescent_moon_poly(434, 156, 36, sw=2.8))
    for sx, sy, sr in ((146, 152, 16), (224, 118, 12), (344, 112, 14), (476, 236, 12)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 5), fill="white", sw=2.0))
    # Jungle floor & stepped rectangular Mayan base platform!
    s.append(poly([(50, 624), (550, 624), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(poly([(76, 624), (96, 514), (504, 514), (524, 624)], fill="white", sw=4.0))
    s.append(poly([(136, 514), (154, 444), (446, 444), (464, 514)], fill="white", sw=3.8))
    # Central wide stone stairway climbing the double platform!
    s.append(poly([(236, 624), (254, 444), (346, 444), (364, 624)], fill="white", sw=3.8))
    for sy in range(466, 618, 22):
        s.append(line(250, sy, 350, sy, sw=2.0))
    # ICONIC CYLINDRICAL CARACOL OBSERVATORY TOWER & ROUNDED STONE DOME!
    s.append(rect(186, 306, 228, 138, fill="white", sw=4.0))
    # Bold Mesoamerican projecting frieze moldings wrapping tower drum
    s.append(rect(172, 294, 256, 22, fill="white", sw=3.6))
    s.append(rect(176, 356, 248, 16, fill="white", sw=3.0))
    # Domed upper astronomer turret with narrow solstice sight-slit windows!
    s.append(poly(_arch_poly(300, 294, 188, 24, arch_r=96, steps=16), fill="white", sw=4.2))
    for wx in (244, 300, 356):
        s.append(rect(wx - 10, 236, 20, 44, fill="white", sw=2.8))
    # Stepped Mayan corbel entrance doorway
    s.append(rect(278, 386, 44, 58, fill="white", sw=3.2))
    # Flanking Yucatan palms
    _palm_tree(s, 86, 686, 76, 554)
    _palm_tree(s, 514, 686, 524, 554)
    return s


def draw_30_easter_island_moai_statues():
    """Iconic Rapa Nui Easter Island colossal volcanic Moai statues with red-stone pukao topknots facing the sea!"""
    s = page_frame("double")
    _sun_with_rays(s, 456, 138, r=36, rays=10)
    cloud_puff(s, 152, 146, 118, 40, sw=2.4)
    # Sweeping green volcanic hillside of Rano Raraku & Pacific horizon!
    s.append(poly([(50, 504), (550, 504), (550, 744), (50, 744)], fill="white", sw=3.4))
    s.append(poly([(50, 566), (224, 514), (424, 556), (550, 536), (550, 744), (50, 744)], fill="white", sw=3.8))
    # Stone ceremonial Ahu platform supporting 3 towering staggered Moai monoliths!
    s.append(rect(66, 616, 468, 56, fill="white", sw=3.8))

    def _draw_moai(cx, base_y, scale=1.0, has_topknot=True):
        w = 64 * scale
        h = 264 * scale
        # Sculpted tapering trapezoidal Moai torso & chin
        head_y = base_y - h
        s.append(poly([
            _clamp(cx - w * 1.05, base_y),
            _clamp(cx - w * 0.92, base_y - h * 0.34),
            _clamp(cx - w * 0.78, head_y),
            _clamp(cx + w * 0.78, head_y),
            _clamp(cx + w * 0.92, base_y - h * 0.34),
            _clamp(cx + w * 1.05, base_y),
        ], fill="white", sw=3.8))
        # Iconic dramatic overhanging brow ridge & long angular carved nose!
        brow_y = head_y + h * 0.16
        s.append(poly([
            _clamp(cx - w * 0.68, brow_y),
            _clamp(cx + w * 0.68, brow_y),
            _clamp(cx + w * 0.54, brow_y + h * 0.08),
            _clamp(cx - w * 0.54, brow_y + h * 0.08),
        ], fill="white", sw=3.0))
        # Deep-set oval eye sockets & long sculptural Moai nose bridge!
        s.append(oval(cx - w * 0.34, brow_y + h * 0.14, 12 * scale, 9 * scale, fill="white", sw=2.6))
        s.append(oval(cx + w * 0.34, brow_y + h * 0.14, 12 * scale, 9 * scale, fill="white", sw=2.6))
        s.append(poly([
            _clamp(cx - w * 0.14, brow_y + h * 0.06),
            _clamp(cx + w * 0.14, brow_y + h * 0.06),
            _clamp(cx + w * 0.24, brow_y + h * 0.38),
            _clamp(cx - w * 0.24, brow_y + h * 0.38),
        ], fill="white", sw=3.2))
        # Stern thin pursed Moai lips & elongated rectangular ears!
        s.append(rrect(cx - w * 0.32, brow_y + h * 0.45, w * 0.64, 12 * scale, 4, fill="white", sw=2.6))
        s.append(rect(cx - w * 0.96, brow_y + h * 0.12, 14 * scale, 64 * scale, fill="white", sw=2.8))
        s.append(rect(cx + w * 0.96 - 14 * scale, brow_y + h * 0.12, 14 * scale, 64 * scale, fill="white", sw=2.8))
        # Iconic cylindrical volcanic red-scoria Pukao topknot hat!
        if has_topknot:
            s.append(rrect(cx - w * 0.58, head_y - 44 * scale, w * 1.16, 46 * scale, 10, fill="white", sw=3.4))

    _draw_moai(144, 624, scale=0.82, has_topknot=False)
    _draw_moai(456, 624, scale=0.82, has_topknot=True)
    _draw_moai(300, 636, scale=1.08, has_topknot=True)
    return s


# ===========================================================================
# THEME 4: AMERICAS & MODERN (31 - 40)
# ===========================================================================

def draw_31_statue_of_liberty_harbor():
    """New York's Statue of Liberty raising her glowing torch & 7-ray crown above her stone pedestal & harbor!"""
    s = page_frame("double")
    cloud_puff(s, 142, 152, 112, 38, sw=2.4)
    cloud_puff(s, 462, 166, 108, 38, sw=2.4)
    # New York Harbor waves & Liberty Island star-fort pedestal!
    s.append(poly([(50, 646), (550, 646), (550, 744), (50, 744)], fill="white", sw=3.6))
    for wy in (686, 718):
        s.extend(open_curve([(86, wy), (224, wy - 12), (376, wy + 12), (514, wy - 8)], sw=2.4))
    # Stepped granite Liberty pedestal with classical arched columns!
    s.append(poly([(164, 666), (186, 544), (414, 544), (436, 666)], fill="white", sw=4.0))
    s.append(rect(176, 524, 248, 22, fill="white", sw=3.6))
    for ax in (236, 300, 364):
        s.append(poly(_arch_poly(ax, 636, 34, 42, arch_r=17), fill="white", sw=2.6))
    # Draped neoclassical copper robes of Lady Liberty!
    s.append(poly([(224, 524), (244, 316), (356, 316), (376, 524)], fill="white", sw=4.0))
    # Diagonal neoclassical robe drape folds!
    s.append(line(244, 356, 366, 466, sw=2.6))
    s.append(line(236, 404, 356, 514, sw=2.6))
    s.append(line(284, 336, 256, 518, sw=2.4))
    # Left arm cradling the engraved tablet (JULY IV)!
    s.append(poly([(336, 356), (398, 346), (408, 434), (344, 444)], fill="white", sw=3.6))
    # RAISED RIGHT ARM HOLDING THE ICONIC FLAMING TORCH HIGH INTO THE SKY!
    s.append(ribbon([(246, 344), (218, 256), (204, 186)], [22, 18, 15], fill="white", sw=3.8))
    # Torch balcony & golden flame!
    s.append(rrect(176, 156, 56, 28, 6, fill="white", sw=3.4))
    s.append(poly([(188, 156), (182, 118), (204, 72), (226, 118), (220, 156)], fill="white", sw=3.6))
    # Iconic 7-spike radiant sunburst Liberty Crown & serene face!
    hx, hy = 304, 266
    for k in range(7):
        ang = math.radians(-168 + k * 26)
        x1, y1 = hx + math.cos(ang) * 34, hy - 10 + math.sin(ang) * 34
        x2, y2 = hx + math.cos(ang) * 84, hy - 10 + math.sin(ang) * 84
        pa = ang + math.pi / 2
        s.append(poly([
            _clamp(x1 - math.cos(pa) * 7, y1 - math.sin(pa) * 7),
            _clamp(x2, y2),
            _clamp(x1 + math.cos(pa) * 7, y1 + math.sin(pa) * 7),
        ], fill="white", sw=2.8))
    s.append(oval(hx, hy, 38, 44, fill="white", sw=4.0))
    s.append(oval(hx - 13, hy - 4, 5, 4, fill="white", sw=2.2))
    s.append(oval(hx + 13, hy - 4, 5, 4, fill="white", sw=2.2))
    s.append(arc(hx, hy + 14, 14, 8, 15, 165, sw=2.4))
    return s


def draw_32_golden_gate_suspension_bridge():
    """San Francisco's Golden Gate Bridge with twin Art Deco stepped towers, sweeping suspension cables & sailboat!"""
    s = page_frame("double")
    _sun_with_rays(s, 300, 152, r=44, rays=12)
    cloud_puff(s, 118, 144, 96, 36, sw=2.4)
    cloud_puff(s, 482, 144, 96, 36, sw=2.4)
    # Marin Headlands hills & Golden Gate Strait waves!
    s.append(poly([(50, 536), (168, 466), (264, 536)], fill="white", sw=3.2))
    s.append(poly([(336, 536), (432, 466), (550, 536)], fill="white", sw=3.2))
    s.append(poly([(50, 536), (550, 536), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Graceful sailboat cruising right beneath the central bridge span!
    _sailboat(s, 300, 686, scale=1.05)
    for wy in (624, 718):
        s.extend(open_curve([(86, wy), (224, wy - 10), (376, wy + 10), (514, wy - 6)], sw=2.2))
    # Sweeping main parabolic suspension cables from outer anchors over BOTH towers!
    s.extend(open_curve([(50, 446), (118, 376), (176, 174)], sw=4.2))
    s.extend(open_curve([(176, 174), (300, 446), (424, 174)], sw=4.4))
    s.extend(open_curve([(424, 174), (482, 376), (550, 446)], sw=4.2))
    # Vertical steel suspender cables dropping neatly from main cable to roadway!
    for sx in range(86, 520, 28):
        if 152 <= sx <= 200 or 400 <= sx <= 448:
            continue
        if sx < 176:
            t = (sx - 50) / 126.0
            cy = 446 - (t ** 1.35) * 272
        elif sx > 424:
            t = (550 - sx) / 126.0
            cy = 446 - (t ** 1.35) * 272
        else:
            u = (sx - 300) / 124.0
            cy = 446 - (u * u) * 272
        s.append(line(sx, cy, sx, 466, sw=2.0))
    # Long horizontal roadway deck truss spanning edge-to-edge!
    s.append(rect(50, 466, 500, 28, fill="white", sw=4.0))
    # TWIN ICONIC ART DECO STEPPED GOLDEN GATE TOWERS!
    for tx in (176, 424):
        # Twin vertical leg piers + concrete water foundations!
        s.append(rect(tx - 38, 536, 76, 42, fill="white", sw=3.6))
        s.append(rect(tx - 30, 174, 22, 366, fill="white", sw=3.8))
        s.append(rect(tx + 8, 174, 22, 366, fill="white", sw=3.8))
        # Four signature Art Deco horizontal cross-bracing struts!
        for by in (198, 266, 336, 404):
            s.append(rect(tx - 26, by, 52, 22, fill="white", sw=3.2))
    return s


def draw_33_empire_state_art_deco_tower():
    """New York's iconic stepped Art Deco Empire State Building soaring into clouds with vintage airship!"""
    s = page_frame("double")
    cloud_puff(s, 134, 186, 108, 38, sw=2.4)
    # Charming vintage dirigible airship cruising past the Empire State spire!
    s.append(oval(446, 152, 58, 24, fill="white", sw=3.0))
    s.append(poly([(498, 144), (526, 128), (522, 174), (498, 160)], fill="white", sw=2.6))
    s.append(rrect(424, 174, 38, 12, 4, fill="white", sw=2.4))
    # Midtown Manhattan low flanking skyline silhouettes
    s.append(rect(50, 536, 114, 208, fill="white", sw=3.4))
    s.append(rect(436, 514, 114, 230, fill="white", sw=3.4))
    for wx in (74, 112, 462, 502):
        for wy in range(564, 718, 34):
            s.append(rect(wx, wy, 20, 20, fill="white", sw=2.0))
    # ICONIC STEPPED ART DECO SETBACK SILHOUETTE OF THE EMPIRE STATE BUILDING!
    # 5-story grand Fifth Avenue base podium
    s.append(rect(164, 594, 272, 150, fill="white", sw=4.0))
    # Main broad limestone tower body
    s.append(rect(204, 344, 192, 250, fill="white", sw=4.0))
    # Recessed Art Deco shoulder wings flanking shaft!
    s.append(rect(176, 434, 28, 160, fill="white", sw=3.6))
    s.append(rect(396, 434, 28, 160, fill="white", sw=3.6))
    # Upper stepped 86th-floor observation deck & Art Deco crown!
    s.append(rect(236, 256, 128, 88, fill="white", sw=3.8))
    s.append(rect(262, 198, 76, 58, fill="white", sw=3.8))
    # Iconic silver mooring mast dome & towering needle broadcast antenna!
    s.append(poly([(276, 198), (288, 118), (312, 118), (324, 198)], fill="white", sw=3.6))
    s.append(line(300, 118, 300, 54, sw=3.8))
    # Vertical Art Deco stainless-steel window piers running cleanly up the shaft!
    for vx in (232, 266, 300, 334, 368):
        s.append(line(vx, 352, vx, 586, sw=2.4))
    for hy in range(384, 586, 34):
        s.append(line(208, hy, 392, hy, sw=1.8))
    # Grand arched Fifth Avenue Art Deco lobby entrance!
    s.append(poly(_arch_poly(300, 744, 78, 66, arch_r=39), fill="white", sw=3.6))
    return s


def draw_34_sydney_opera_house_sails():
    """Unmistakable interlocking cluster of soaring ribbed Sydney Opera House shell-sails over Sydney Harbour!"""
    s = page_frame("double")
    _sun_with_rays(s, 134, 146, r=36, rays=10)
    cloud_puff(s, 446, 152, 118, 40, sw=2.4)
    # Sparkling Sydney Harbour water & cruising harbor ferry!
    s.append(poly([(50, 578), (550, 578), (550, 744), (50, 744)], fill="white", sw=3.6))
    for wy in (624, 712):
        s.extend(open_curve([(86, wy), (224, wy - 12), (376, wy + 12), (514, wy - 8)], sw=2.4))
    # Charming Sydney Harbour ferry gliding past Bennelong Point!
    s.append(poly([(186, 676), (344, 676), (326, 704), (204, 704)], fill="white", sw=3.2))
    s.append(rrect(212, 646, 108, 30, 6, fill="white", sw=3.0))
    for fx in (228, 256, 284):
        s.append(rect(fx, 654, 18, 14, fill="white", sw=2.0))
    # Monumental horizontal Bennelong Point podium promenade!
    s.append(poly([(66, 578), (86, 514), (514, 514), (534, 578)], fill="white", sw=4.0))
    for px in range(118, 496, 48):
        s.append(line(px, 514, px, 578, sw=2.2))

    # Helper to draw a dramatic curved billowing Opera House concrete shell-sail!
    def _sail(bx, by, w, h, lean=1):
        # Sweeping triangular/billowing spherical-vault shell pointing right (lean=1) or left (lean=-1)
        pts = [
            _clamp(bx, by),
            _clamp(bx + lean * w * 0.28, by - h * 0.56),
            _clamp(bx + lean * w * 0.92, by - h),
            _clamp(bx + lean * w * 1.04, by - h * 0.42),
            _clamp(bx + lean * w * 0.78, by),
        ]
        s.append(poly(pts, fill="white", sw=4.0))
        # Iconic radiating ribbed tile fan lines inside every white shell!
        tip_x, tip_y = _clamp(bx + lean * w * 0.92, by - h)
        for f in (0.28, 0.55):
            s.append(line(bx + lean * w * f, by, tip_x, tip_y, sw=2.0))

    # Interlocking Opera House shell clusters (Concert Hall left + Joan Sutherland Theatre right!)
    _sail(84, 514, 134, 212, lean=1)
    _sail(144, 514, 178, 286, lean=1)
    _sail(266, 514, 124, 188, lean=-1)
    _sail(316, 514, 166, 248, lean=1)
    _sail(416, 514, 112, 166, lean=-1)
    return s


def draw_35_seattle_space_needle():
    """Futuristic Seattle Space Needle hourglass tripod legs & flying-saucer deck framed by snow-capped Mt. Rainier!"""
    s = page_frame("double")
    cloud_puff(s, 138, 146, 112, 38, sw=2.4)
    cloud_puff(s, 462, 174, 108, 36, sw=2.4)
    # Majestic snow-capped Mount Rainier rising softly behind Seattle skyline!
    s.append(poly([(50, 624), (204, 486), (344, 544), (456, 444), (550, 544), (550, 744), (50, 744)], fill="white", sw=3.2))
    s.append(poly([(50, 654), (550, 654), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Evergreen Pacific Northwest pines flanking Space Needle plaza
    _pine_tree(s, 104, 704, h=96, w=54)
    _pine_tree(s, 496, 704, h=96, w=54)
    # ICONIC SWEEPING HOURGLASS TRIPOD LEGS curving inward at waist & flaring out to observation saucer!
    s.append(ribbon([(204, 654), (272, 466), (244, 306)], [22, 16, 18], fill="white", sw=3.8))
    s.append(ribbon([(396, 654), (328, 466), (356, 306)], [22, 16, 18], fill="white", sw=3.8))
    # Central glass elevator core shaft rising straight up middle!
    s.append(rect(286, 306, 28, 348, fill="white", sw=3.6))
    for ey in range(344, 636, 42):
        s.append(line(288, ey, 312, ey, sw=2.2))
    # ICONIC FLYING-SAUCER OBSERVATION DECK & REVOLVING GLASS LOUNGE!
    s.append(oval(300, 294, 136, 32, fill="white", sw=4.0))
    s.append(rect(186, 246, 228, 46, fill="white", sw=3.8))
    # Panoramic angled Space Needle windows wrapping the saucer deck!
    for wx in range(202, 404, 28):
        s.append(line(wx, 250, wx, 288, sw=2.2))
    # Sweeping halo roof disc & soaring Space Needle spire!
    s.append(oval(300, 244, 154, 24, fill="white", sw=4.2))
    s.append(oval(300, 224, 96, 18, fill="white", sw=3.6))
    s.append(poly([(284, 212), (300, 66), (316, 212)], fill="white", sw=3.8))
    return s


def draw_36_rio_sugarloaf_cable_car():
    """Rio de Janeiro's rounded granite Sugarloaf Mountain peak & iconic glass cable car gliding over Guanabara Bay!"""
    s = page_frame("double")
    _sun_with_rays(s, 134, 146, r=36, rays=10)
    # Sparkling Guanabara Bay & Copacabana curved shoreline!
    s.append(poly([(50, 566), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.6))
    for wy in (624, 686):
        s.extend(open_curve([(86, wy), (224, wy - 12), (376, wy + 12), (514, wy - 8)], sw=2.4))
    _sailboat(s, 146, 676, scale=0.88)
    # ICONIC ROUNDED GRANITE SUGARLOAF MONOLITH rising steeply on RIGHT!
    sugarloaf = [
        (316, 566), (354, 344), (398, 206), (446, 166), (496, 212),
        (534, 356), (550, 566),
    ]
    s.append(poly(sugarloaf, fill="white", sw=4.2))
    # Companion lower Morro da Urca peak on LEFT!
    urca = [(50, 566), (50, 396), (118, 366), (186, 412), (236, 566)]
    s.append(poly(urca, fill="white", sw=3.8))
    # Diagonal steel cable car tramway lines stretching between Urca & Sugarloaf summit!
    s.append(line(118, 366, 446, 186, sw=3.4))
    s.append(line(118, 380, 446, 200, sw=2.2))
    # ICONIC GLASS RIO BONDINHO CABLE CAR suspended mid-air above the bay!
    s.append(line(276, 286, 276, 336, sw=3.6))
    s.append(rrect(218, 336, 118, 68, 16, fill="white", sw=4.0))
    # Large panoramic sightseeing windows across cable car cabin!
    for wx in (232, 266, 300):
        s.append(rrect(wx, 348, 26, 36, 5, fill="white", sw=2.4))
    # Tropical Rio beachfront palms on lower right sandy curve!
    _palm_tree(s, 486, 706, 456, 586)
    return s


def draw_37_toronto_cn_waterfront_needle():
    """Toronto's ultra-slender CN Tower with its famous circular SkyPod saucer deck overlooking Lake Ontario sailboats!"""
    s = page_frame("double")
    cloud_puff(s, 142, 156, 112, 38, sw=2.4)
    cloud_puff(s, 458, 186, 112, 38, sw=2.4)
    # Downtown Toronto waterfront skyline & Lake Ontario foreground!
    s.append(poly([(50, 616), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.6))
    _sailboat(s, 156, 706, scale=0.85)
    _sailboat(s, 446, 712, scale=0.78)
    # Flanking downtown Toronto glass towers & Rogers Centre dome!
    s.append(rect(66, 486, 76, 132, fill="white", sw=3.4))
    s.append(rect(458, 466, 76, 152, fill="white", sw=3.4))
    s.append(poly(_arch_poly(192, 616, 112, 24, arch_r=48, steps=12), fill="white", sw=3.4))
    # ICONIC ULTRA-SLENDER TAPERING Y-BUTTRESSED CN TOWER SHAFT!
    s.append(poly([(256, 616), (278, 316), (322, 316), (344, 616)], fill="white", sw=4.0))
    # Central vertical concrete rib ridge & glass elevator track!
    s.append(rect(290, 316, 20, 300, fill="white", sw=2.8))
    # ICONIC CIRCULAR MAIN OBSERVATION SKYPOD SAUCER (7-story donut!)
    s.append(oval(300, 294, 96, 36, fill="white", sw=4.2))
    s.append(rect(222, 272, 156, 44, fill="white", sw=3.6))
    for wx in range(236, 372, 22):
        s.append(line(wx, 278, wx, 310, sw=2.2))
    # Upper shaft + smaller white SkyPod ring + tall red-and-white broadcast spire!
    s.append(poly([(284, 256), (290, 176), (310, 176), (316, 256)], fill="white", sw=3.6))
    s.append(oval(300, 198, 34, 16, fill="white", sw=3.4))
    s.append(poly([(292, 176), (300, 56), (308, 176)], fill="white", sw=3.6))
    return s


def draw_38_classical_capitol_dome():
    """Grand symmetrical Classical Capitol Building crowned by a tiered ribbed marble rotunda dome & colonnades!"""
    s = page_frame("double")
    cloud_puff(s, 136, 146, 112, 38, sw=2.4)
    cloud_puff(s, 464, 146, 112, 38, sw=2.4)
    # Capitol Mall lawn & wide ceremonial marble steps!
    s.append(poly([(50, 624), (550, 624), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(rect(66, 496, 468, 128, fill="white", sw=4.0))
    # Symmetrical left & right classical colonnaded Senate & House wings!
    for wx in (86, 118, 150, 450, 482, 514):
        s.append(rect(wx - 8, 512, 16, 112, fill="white", sw=2.6))
    # GRAND TIERED NEOCLASSICAL CAPITOL ROTUNDA DRUM & RIBBED DOME (drawn behind portico pediment)!
    # Lower colonnaded drum (peristyle) seated solidly down into main roof
    s.append(rect(206, 356, 188, 126, fill="white", sw=3.8))
    for dx in range(224, 384, 24):
        s.append(line(dx, 364, dx, 474, sw=2.2))
    # Upper clerestory drum
    s.append(rect(226, 306, 148, 52, fill="white", sw=3.8))
    # Iconic soaring ribbed hemispherical Capitol Dome!
    s.append(poly(_arch_poly(300, 306, 152, 8, arch_r=118, steps=16), fill="white", sw=4.2))
    for rx in (256, 300, 344):
        s.append(line(rx, 304, 300, 194, sw=2.0))
    # Top Tholos lantern cupola & finial statue!
    s.append(rect(282, 154, 36, 44, fill="white", sw=3.4))
    s.append(poly([(276, 154), (300, 116), (324, 154)], fill="white", sw=3.4))
    s.append(line(300, 116, 300, 92, sw=3.0))
    # Central projecting grand marble portico with triangular pediment & 6 columns!
    s.append(rect(192, 476, 216, 148, fill="white", sw=4.0))
    s.append(poly([(182, 476), (300, 412), (418, 476)], fill="white", sw=4.0))
    for cx in (212, 246, 280, 320, 354, 388):
        s.append(rect(cx - 8, 482, 16, 142, fill="white", sw=2.8))
    # Ceremonial grand promenade steps in foreground
    s.append(poly([(218, 624), (382, 624), (424, 712), (176, 712)], fill="white", sw=3.4))
    for sy in (648, 672, 694):
        s.append(line(204, sy, 396, sy, sw=2.2))
    return s


def draw_39_burj_al_arab_sail_hotel():
    """Dubai's billowing curved dhow-sail beachfront skyscraper with exterior X-brace frame & sky helipad!"""
    s = page_frame("double")
    _sun_with_rays(s, 138, 146, r=36, rays=10)
    # Sparkling Arabian Gulf waves & artificial island causeway!
    s.append(poly([(50, 616), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.6))
    for wy in (664, 708):
        s.extend(open_curve([(86, wy), (224, wy - 12), (376, wy + 12), (514, wy - 8)], sw=2.4))
    s.append(poly([(136, 626), (176, 586), (446, 586), (484, 626)], fill="white", sw=3.8))
    # ICONIC BILLOWING CURVED DHOW-SAIL TOWER SILHOUETTE!
    sail_body = [
        (212, 586), (212, 126), (264, 152), (344, 212), (404, 316),
        (418, 434), (388, 586),
    ]
    s.append(poly(sail_body, fill="white", sw=4.2))
    # Towering vertical spine mast & soaring spire!
    s.append(rect(198, 126, 30, 460, fill="white", sw=4.0))
    s.append(line(213, 126, 213, 56, sw=4.0))
    # Signature exterior giant diagonal steel X-brace exoskeleton across the curved sail!
    s.append(line(228, 186, 394, 412, sw=3.6))
    s.append(line(228, 396, 376, 256, sw=3.6))
    s.append(line(228, 396, 386, 578, sw=3.6))
    s.append(line(228, 578, 404, 396, sw=3.6))
    # Horizontal curved glass floor ribs inside sail!
    for fy in (244, 316, 386, 456, 524):
        s.append(line(228, fy, 378, fy, sw=2.0))
    # FAMOUS CANTILEVERED CIRCULAR SKY HELIPAD jutting proudly off upper-left spine!
    s.append(poly([(134, 206), (206, 206), (206, 232), (168, 232)], fill="white", sw=3.6))
    s.append(oval(156, 204, 42, 12, fill="white", sw=3.4))
    # Cantilevered sky restaurant wing jutting off right top!
    s.append(rrect(324, 202, 122, 28, 8, fill="white", sw=3.6))
    # Beachfront palm trees on island terrace
    _palm_tree(s, 114, 624, 96, 514)
    return s


def draw_40_brooklyn_stone_suspension():
    """New York's iconic Brooklyn Bridge monumental twin-pointed Gothic stone arch tower & radiating web cables!"""
    s = page_frame("double")
    cloud_puff(s, 134, 146, 108, 36, sw=2.4)
    cloud_puff(s, 466, 146, 108, 36, sw=2.4)
    # East River water waves & tugboat passing below!
    s.append(poly([(50, 616), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.6))
    for wy in (664, 708):
        s.extend(open_curve([(86, wy), (224, wy - 12), (376, wy + 12), (514, wy - 8)], sw=2.4))
    # Iconic sweeping suspension cables & radiating diagonal web stays from tower top!
    s.extend(open_curve([(50, 412), (134, 324), (218, 174)], sw=4.2))
    s.extend(open_curve([(382, 174), (466, 324), (550, 412)], sw=4.2))
    # Famous Brooklyn Bridge spider-web fan of diagonal stay cables!
    for tx in (68, 108, 148, 186):
        s.append(line(218, 198, tx, 496, sw=2.2))
    for tx in (414, 452, 492, 532):
        s.append(line(382, 198, tx, 496, sw=2.2))
    # Horizontal timber-and-steel bridge roadway deck spanning edge to edge!
    s.append(rect(50, 496, 500, 32, fill="white", sw=4.0))
    # MONUMENTAL GRANITE BROOKLYN BRIDGE TOWER WITH TWIN POINTED GOTHIC ARCHES!
    s.append(rect(182, 174, 236, 444, fill="white", sw=4.2))
    s.append(rect(172, 152, 256, 26, fill="white", sw=3.8))
    # Twin iconic towering pointed Gothic archways right through the granite tower!
    s.append(poly(_pointed_arch_poly(246, 496, 76, 186, 86), fill="white", sw=4.0))
    s.append(poly(_pointed_arch_poly(354, 496, 76, 186, 86), fill="white", sw=4.0))
    # Lower granite foundation arches meeting the East River
    s.append(poly(_arch_poly(246, 616, 66, 46, arch_r=33), fill="white", sw=3.4))
    s.append(poly(_arch_poly(354, 616, 66, 46, arch_r=33), fill="white", sw=3.4))
    # Crisp granite stonework block lines on center pier
    for py in (224, 286, 356, 424):
        s.append(line(288, py, 312, py, sw=2.4))
    # Waving American flag perched atop the Brooklyn Bridge tower!
    _flag(s, 300, 96, dir_x=1, w=42, h=22)
    return s


# ===========================================================================
# THEME 5: CASTLES & FORTRESSES (41 - 50)
# ===========================================================================

def draw_41_medieval_drawbridge_castle():
    """Classic storybook stone medieval castle with twin pennanted turrets, crenellated keep & wooden drawbridge over moat!"""
    s = page_frame("double")
    cloud_puff(s, 148, 104, 108, 34, sw=2.4)
    cloud_puff(s, 452, 104, 108, 34, sw=2.4)
    # Castle moat water & grassy bank!
    s.append(poly([(50, 586), (550, 586), (550, 744), (50, 744)], fill="white", sw=3.6))
    for wy in (636, 686):
        s.extend(open_curve([(66, wy), (144, wy - 10), (214, wy + 8)], sw=2.2))
        s.extend(open_curve([(386, wy), (456, wy - 10), (534, wy + 8)], sw=2.2))
    # Tall central square medieval Keep rising behind curtain wall!
    s.append(rect(224, 212, 152, 234, fill="white", sw=4.0))
    for cx in (226, 266, 306, 346):
        s.append(rect(cx, 188, 26, 24, fill="white", sw=3.2))
    _flag(s, 300, 126, dir_x=1, w=38, h=18)
    s.append(poly(_arch_poly(300, 344, 34, 42, arch_r=17), fill="white", sw=2.8))
    # Curtain fortress stone wall with battlements!
    s.append(rect(134, 396, 332, 202, fill="white", sw=4.0))
    for bx in range(154, 446, 44):
        s.append(rect(bx, 372, 26, 24, fill="white", sw=3.0))
    # Twin stout flanking round corner watchtowers with pointed conical roofs & flags!
    for tx in (118, 482):
        s.append(rect(tx - 44, 316, 88, 282, fill="white", sw=4.0))
        s.append(poly([(tx - 54, 316), (tx, 198), (tx + 54, 316)], fill="white", sw=4.0))
        _flag(s, tx, 156, dir_x=1 if tx < 300 else -1, w=30, h=14)
        s.append(poly(_arch_poly(tx, 412, 24, 32, arch_r=12), fill="white", sw=2.6))
        s.append(poly(_arch_poly(tx, 514, 24, 32, arch_r=12), fill="white", sw=2.6))
    # Grand castle portcullis archway & LOWERED TIMBER DRAWBRIDGE WITH CHAINS!
    s.append(poly(_arch_poly(300, 598, 108, 76, arch_r=54), fill="white", sw=4.0))
    # Perspective lowered wooden drawbridge spanning across moat!
    s.append(poly([(246, 598), (354, 598), (388, 736), (212, 736)], fill="white", sw=4.0))
    for py in (624, 654, 684, 712):
        s.append(line(234, py, 366, py, sw=2.4))
    # Heavy iron drawbridge chains!
    s.append(line(246, 524, 218, 706, sw=3.0))
    s.append(line(354, 524, 382, 706, sw=3.0))
    return s


def draw_42_scottish_loch_stone_castle():
    """Eilean Donan-style Scottish Highland stone fortress linked by a multi-arch bridge across a misty loch!"""
    s = page_frame("double")
    cloud_puff(s, 148, 146, 118, 40, sw=2.4)
    # Rolling misty Scottish Highland mountains behind the loch!
    s.append(poly([(50, 444), (168, 296), (316, 396), (456, 266), (550, 386), (550, 744), (50, 744)], fill="white", sw=3.2))
    # Tranquil Scottish loch water foreground!
    s.append(poly([(50, 514), (550, 514), (550, 744), (50, 744)], fill="white", sw=3.6))
    for wy in (654, 706):
        s.extend(open_curve([(86, wy), (224, wy - 10), (376, wy + 10), (514, wy - 6)], sw=2.2))
    # Rocky Highland island base on RIGHT half holding the stone castle!
    s.append(poly([(256, 544), (284, 486), (534, 486), (550, 544)], fill="white", sw=3.8))
    # Stepped Scottish Highland keep with crow-stepped gables & stone chimney!
    s.append(rect(316, 276, 152, 212, fill="white", sw=4.0))
    s.append(poly([(308, 276), (392, 206), (476, 276)], fill="white", sw=4.0))
    s.append(rect(444, 186, 24, 58, fill="white", sw=3.2))
    s.append(rect(276, 356, 54, 132, fill="white", sw=3.6))
    for bx in (276, 304):
        s.append(rect(bx, 336, 18, 20, fill="white", sw=2.8))
    # Castle mullioned stone windows & entrance
    for wx in (352, 404, 444):
        s.append(rect(wx, 316, 22, 34, fill="white", sw=2.4))
    s.append(poly(_arch_poly(392, 488, 42, 46, arch_r=21), fill="white", sw=3.2))
    # ICONIC 3-ARCH SCOTTISH STONE CAUSEWAY BRIDGE stretching left-to-right across the loch to the castle!
    s.append(poly([(50, 536), (294, 504), (294, 594), (50, 594)], fill="white", sw=4.0))
    for ax in (96, 174, 252):
        s.append(poly(_arch_poly(ax, 594, 56, 18, arch_r=28), fill="white", sw=3.2))
    # Highland pines on left bank
    _pine_tree(s, 86, 526, h=86, w=48)
    return s


def draw_43_himeji_white_heron_castle():
    """Japan's dazzling Himeji White Heron Castle with soaring curved multi-gabled roofs atop curved samurai ramparts!"""
    s = page_frame("double")
    _sun_with_rays(s, 456, 138, r=34, rays=8)
    cloud_puff(s, 146, 146, 114, 38, sw=2.4)
    # Cherry blossom trees flanking the samurai moat!
    s.append(poly([(50, 636), (550, 636), (550, 744), (50, 744)], fill="white", sw=3.6))
    # ICONIC CURVED BATTERED STONE SAMURAI RAMPART WALL (ishigaki fan slope)!
    s.append(poly([(76, 636), (138, 486), (462, 486), (524, 636)], fill="white", sw=4.2))
    # Interlocking polygonal stone masonry lines across rampart!
    for sy in (524, 564, 604):
        s.append(line(118, sy, 482, sy, sw=2.0))
    # FIVE TIERS OF GRACEFUL SOARING WHITE-PLASTER SAMURAI CASTLE ROOFS & CHIDORI GABLES!
    tiers = [
        (486, 276, 62),
        (424, 232, 58),
        (366, 192, 54),
        (312, 152, 50),
        (262, 118, 46),
    ]
    for y_bot, w, h in tiers:
        y_top = y_bot - h
        s.append(rect(300 - w * 0.44, y_top, w * 0.88, h, fill="white", sw=3.6))
        # Sweeping upturned samurai tiled eaves!
        s.append(poly([
            (300 - w * 0.72, y_top + 6), (300 - w * 0.46, y_top - 22),
            (300 + w * 0.46, y_top - 22), (300 + w * 0.72, y_top + 6),
        ], fill="white", sw=3.8))
    # Iconic central triangular Chidori-hafu dormer gables breaking the roofline!
    s.append(poly([(236, 424), (300, 366), (364, 424)], fill="white", sw=3.4))
    s.append(poly([(256, 312), (300, 266), (344, 312)], fill="white", sw=3.4))
    # Twin golden Shachihoko tiger-fish roof finials crowning the summit ridge!
    s.append(poly([(244, 194), (300, 144), (356, 194)], fill="white", sw=4.0))
    s.append(oval(266, 134, 10, 18, fill="white", sw=2.8))
    s.append(oval(334, 134, 10, 18, fill="white", sw=2.8))
    # Blooming cherry trees on left & right foreground
    for cx in (104, 496):
        s.append(rect(cx - 8, 616, 16, 76, fill="white", sw=3.0))
        cloud_puff(s, cx, 594, 86, 56, sw=3.0)
    return s


def draw_44_moorish_alhambra_palace():
    """Granada's ornate Moorish Alhambra Courtyard of the Lions with scalloped horseshoe arches & carved fountain!"""
    s = page_frame("arch")
    # Lush sunlit courtyard marble floor & tranquil reflecting channel!
    s.append(poly([(50, 566), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Upper Nasrid wooden eaves & carved geometric frieze pavilion!
    s.append(poly([(58, 224), (104, 166), (496, 166), (542, 224)], fill="white", sw=4.0))
    s.append(rect(76, 224, 448, 86, fill="white", sw=3.8))
    # Geometric star-tile mosaic medallions across upper Alhambra frieze!
    for mx in (134, 218, 300, 382, 466):
        s.append(poly(star_pts(mx, 268, 24, 12, 8), fill="white", sw=2.2))
    # THREE GRACEFUL MOORISH HORSESHOE ARCHWAYS supported by slender marble twin columns!
    s.append(rect(76, 310, 448, 256, fill="white", sw=3.8))
    for ax in (152, 300, 448):
        # Classic Moorish pinched horseshoe arch opening!
        s.append(poly(_arch_poly(ax, 566, 98, 138, arch_r=64, steps=14), fill="white", sw=3.6))
        # Decorative inner scalloped foil ring!
        s.append(arc(ax, 428, 56, 56, 180, 360, sw=2.2))
    # Slender Nasrid paired marble columns between arches
    for cx in (96, 226, 374, 504):
        s.append(rect(cx - 10, 412, 20, 154, fill="white", sw=3.2))
        s.append(rect(cx - 16, 400, 32, 14, fill="white", sw=2.8))
    # ICONIC ALHAMBRA MARBLE COURTYARD FOUNTAIN in center foreground!
    s.append(poly([(218, 696), (236, 654), (364, 654), (382, 696)], fill="white", sw=3.8))
    s.append(rect(278, 608, 44, 48, fill="white", sw=3.4))
    s.append(poly([(236, 586), (364, 586), (344, 616), (256, 616)], fill="white", sw=3.8))
    # Sparkling arching water jets spraying from fountain!
    s.extend(open_curve([(300, 586), (274, 544), (248, 584)], sw=2.6))
    s.extend(open_curve([(300, 586), (326, 544), (352, 584)], sw=2.6))
    return s


def draw_45_island_abbey_fortress():
    """Normandy's Mont-Saint-Michel dramatic conical tidal island rising in stacked stone tiers to a Gothic needle spire!"""
    s = page_frame("double")
    cloud_puff(s, 138, 152, 112, 38, sw=2.4)
    cloud_puff(s, 462, 166, 108, 38, sw=2.4)
    # Tidal Normandy bay sands, causeway bridge & glistening ripples!
    s.append(poly([(50, 616), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.6))
    for wy in (654, 706):
        s.extend(open_curve([(76, wy), (156, wy - 10), (226, wy + 8)], sw=2.2))
        s.extend(open_curve([(374, wy), (444, wy - 10), (524, wy + 8)], sw=2.2))
    # Perspective causeway walkway approaching the tidal island!
    s.append(poly([(264, 616), (336, 616), (376, 744), (224, 744)], fill="white", sw=3.4))
    # TIER 1: Massive defensive circular tidal sea ramparts!
    s.append(poly([(76, 616), (96, 524), (504, 524), (524, 616)], fill="white", sw=4.0))
    for bx in range(112, 488, 54):
        s.append(rect(bx, 504, 28, 22, fill="white", sw=2.8))
    # TIER 2: Clustered medieval steep-roofed French hillside village houses!
    houses = [(118, 436, 56, 88), (186, 412, 62, 112), (352, 412, 62, 112), (426, 436, 56, 88)]
    for hx, hy, hw, hh in houses:
        s.append(rect(hx, hy, hw, hh, fill="white", sw=3.4))
        s.append(poly([(hx - 6, hy), (hx + hw / 2, hy - 42), (hx + hw + 6, hy)], fill="white", sw=3.4))
    # TIER 3: Soaring fortified Gothic Abbey church crowning the rocky island summit!
    s.append(rect(224, 294, 152, 230, fill="white", sw=4.0))
    for ax in (256, 300, 344):
        s.append(poly(_pointed_arch_poly(ax, 444, 28, 66, 28), fill="white", sw=2.6))
    # Iconic soaring Gothic abbey bell tower & ultra-tall needle spire!
    s.append(rect(264, 212, 72, 84, fill="white", sw=3.8))
    s.append(poly([(256, 212), (300, 56), (344, 212)], fill="white", sw=4.2))
    return s


def draw_46_starlight_cliffside_keep():
    """Dramatic Transylvanian cliffside Gothic castle keep perched under crescent moon, stars & circling bats!"""
    s = page_frame("arch")
    # Glowing midnight crescent moon & stars!
    s.append(crescent_moon_poly(434, 166, 38, sw=3.0))
    for sx, sy in ((146, 156), (224, 122), (344, 118)):
        s.append(poly(star_pts(sx, sy, 13, 5, 4), fill="white", sw=2.0))
    # Two stylized swooping silhouette bats in night sky!
    for bx, by in ((166, 224), (456, 256)):
        s.append(poly([
            (bx, by), (bx - 24, by - 14), (bx - 36, by + 6), (bx - 12, by + 4),
            (bx, by + 12), (bx + 12, by + 4), (bx + 36, by + 6), (bx + 24, by - 14),
        ], fill="white", sw=2.4))
    # Jagged steep rocky cliff crag rising steeply from bottom!
    s.append(poly([(50, 744), (118, 536), (196, 476), (404, 476), (482, 536), (550, 744)], fill="white", sw=4.0))
    # Winding cobblestone path zig-zagging up the cliff to castle gate!
    s.extend(open_curve([(224, 744), (356, 666), (236, 586), (300, 486)], sw=3.2))
    # Tall dramatic Gothic cliffside keep with steep witch-hat spires!
    s.append(rect(212, 266, 176, 212, fill="white", sw=4.0))
    s.append(poly([(204, 266), (300, 144), (396, 266)], fill="white", sw=4.0))
    # Left & right narrow jagged cliff-hanging watch turrets!
    for tx, ty in ((166, 316), (434, 316)):
        s.append(rect(tx - 26, ty, 52, 162, fill="white", sw=3.8))
        s.append(poly([(tx - 34, ty), (tx, ty - 118), (tx + 34, ty)], fill="white", sw=3.8))
    # Tall arched Gothic castle windows & iron-studded gate!
    for wx in (256, 344):
        s.append(poly(_pointed_arch_poly(wx, 376, 30, 42, 24), fill="white", sw=2.8))
    s.append(poly(_pointed_arch_poly(300, 478, 54, 48, 30), fill="white", sw=3.4))
    return s


def draw_47_coastal_lighthouse_fortress():
    """Star-bastioned stone coastal sea fortress with a round striped watch-lighthouse & crashing ocean waves!"""
    s = page_frame("double")
    cloud_puff(s, 146, 144, 114, 38, sw=2.4)
    _sun_with_rays(s, 456, 142, r=34, rays=8)
    # Tumbling ocean swells crashing below the stone sea fort!
    s.append(poly([(50, 586), (550, 586), (550, 744), (50, 744)], fill="white", sw=3.6))
    for wy in (636, 686, 722):
        s.extend(open_curve([(76, wy), (186, wy - 16), (300, wy + 12), (414, wy - 16), (524, wy + 8)], sw=2.6))
    # Massive battered coastal bastion stone sea-wall with angled star corners!
    s.append(poly([(66, 594), (96, 444), (504, 444), (534, 594)], fill="white", sw=4.2))
    # Projecting central angular star-fort bastion prow!
    s.append(poly([(218, 594), (244, 444), (356, 444), (382, 594)], fill="white", sw=4.0))
    # Coastal artillery cannon embrasures along ramparts!
    for cx in (146, 276, 324, 454):
        s.append(poly(_arch_poly(cx, 536, 32, 34, arch_r=16), fill="white", sw=2.8))
    # Corner stone sentry turret on left bastion!
    s.append(rect(96, 356, 52, 88, fill="white", sw=3.6))
    s.append(poly([(88, 356), (122, 304), (156, 356)], fill="white", sw=3.6))
    _flag(s, 122, 266, dir_x=1)
    # TALL ROUND TAPERING LIGHTHOUSE TOWER rising boldly from center of sea fort!
    s.append(poly([(256, 444), (274, 198), (326, 198), (344, 444)], fill="white", sw=4.0))
    # Classic bold horizontal lighthouse stripes!
    for sy in (266, 326, 386):
        s.append(line(264, sy, 336, sy, sw=3.0))
    # Glass lantern gallery, domed cupola & radiating beacon light beams!
    s.append(rect(264, 184, 72, 16, fill="white", sw=3.4))
    s.append(rect(274, 136, 52, 48, fill="white", sw=3.6))
    s.append(poly([(268, 136), (300, 96), (332, 136)], fill="white", sw=3.6))
    # Bright beacon rays cutting left & right!
    s.append(line(268, 152, 186, 118, sw=2.4))
    s.append(line(268, 168, 186, 196, sw=2.4))
    s.append(line(332, 152, 414, 118, sw=2.4))
    s.append(line(332, 168, 414, 196, sw=2.4))
    return s


def draw_48_royal_clockwork_gatehouse():
    """Prague-inspired Gothic Royal Clockwork Gatehouse with giant astronomical dial, steep hipped spire & bridge!"""
    s = page_frame("double")
    cloud_puff(s, 138, 152, 108, 36, sw=2.4)
    cloud_puff(s, 462, 152, 108, 36, sw=2.4)
    # Cobblestone medieval bridge deck foreground
    s.append(poly([(50, 624), (550, 624), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Flanking bridge balustrades & decorative lanterns
    s.append(rect(50, 578, 128, 46, fill="white", sw=3.4))
    s.append(rect(422, 578, 128, 46, fill="white", sw=3.4))
    # MONUMENTAL GOTHIC ROYAL GATEHOUSE TOWER!
    s.append(rect(176, 266, 248, 368, fill="white", sw=4.2))
    # Steep Gothic Bohemian hipped roof & four sharp corner witch-hat spirelets!
    s.append(poly([(164, 266), (256, 118), (344, 118), (436, 266)], fill="white", sw=4.0))
    s.append(line(256, 118, 256, 78, sw=3.0))
    s.append(line(344, 118, 344, 78, sw=3.0))
    for px in (176, 424):
        s.append(poly([(px - 18, 266), (px, 168), (px + 18, 266)], fill="white", sw=3.4))
    # GIANT INTRICATE ASTRONOMICAL CLOCKWORK DIAL centered proudly on upper gatehouse!
    cx, cy = 300, 386
    s.append(oval(cx, cy, 76, 76, fill="white", sw=4.0))
    s.append(oval(cx, cy, 56, 56, fill="white", sw=2.6))
    s.append(oval(cx, cy, 28, 28, fill="white", sw=2.6))
    # Radiating zodiac clock divisions & sun-hand pointer!
    for k in range(12):
        ang = k * (2 * math.pi / 12)
        s.append(line(cx + math.cos(ang) * 56, cy + math.sin(ang) * 56,
                      cx + math.cos(ang) * 76, cy + math.sin(ang) * 76, sw=2.0))
    s.append(line(cx, cy, cx + 44, cy - 26, sw=3.4))
    s.append(oval(cx + 44, cy - 26, 8, 8, fill="white", sw=2.4))
    # Pointed Gothic tunnel carriageway archway through the gatehouse base!
    s.append(poly(_pointed_arch_poly(300, 634, 112, 92, 58), fill="white", sw=4.0))
    # Perspective cobbled street through the archway
    s.append(line(244, 634, 186, 744, sw=2.6))
    s.append(line(356, 634, 414, 744, sw=2.6))
    return s


def draw_49_crystal_winter_citadel():
    """Faceted geometric Crystal Ice Winter Citadel with diamond spires, pointed crystal arches & falling snowflakes!"""
    s = page_frame("double")
    # Crisp geometric snowflakes drifting in winter sky!
    for sx, sy, sr in ((124, 152, 22), (476, 152, 22), (146, 266, 16), (454, 266, 16)):
        for k in range(3):
            ang = math.radians(k * 60)
            s.append(line(sx - math.cos(ang) * sr, sy - math.sin(ang) * sr,
                          sx + math.cos(ang) * sr, sy + math.sin(ang) * sr, sw=2.4))
    # Glacial ice shelf & frozen crystal stairs!
    s.append(poly([(50, 616), (196, 586), (404, 586), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.6))
    # FACETED PRISMATIC ICE-CRYSTAL SPIRES clustered symmetrically like quartz crystals!
    crystals = [
        (114, 608, 34, 212),
        (178, 608, 42, 316),
        (300, 608, 64, 514),
        (422, 608, 42, 316),
        (486, 608, 34, 212),
    ]
    for cx, by, hw, h in crystals:
        top_y = by - h
        shoulder_y = top_y + h * 0.28
        s.append(poly([
            (cx - hw, by), (cx - hw * 0.85, shoulder_y), (cx, top_y),
            (cx + hw * 0.85, shoulder_y), (cx + hw, by),
        ], fill="white", sw=3.8))
        # Crisp geometric quartz facet center crease!
        s.append(line(cx, top_y, cx, by, sw=2.2))
        s.append(line(cx - hw * 0.85, shoulder_y, cx, shoulder_y + 28, sw=2.0))
        s.append(line(cx + hw * 0.85, shoulder_y, cx, shoulder_y + 28, sw=2.0))
    # Central frosted ice palace hall & giant crystal star-window!
    s.append(rect(204, 412, 192, 196, fill="white", sw=4.0))
    s.append(poly(_pointed_arch_poly(300, 608, 86, 86, 56), fill="white", sw=3.8))
    s.append(poly(star_pts(300, 316, 44, 18, 6), fill="white", sw=3.0))
    # Frozen glacial staircase cascading forward!
    s.append(poly([(244, 608), (356, 608), (404, 724), (196, 724)], fill="white", sw=3.6))
    for sy in (636, 666, 696):
        s.append(line(226, sy, 374, sy, sw=2.2))
    return s


def draw_50_tuscan_hilltop_fortress():
    """Sun-drenched Italian Tuscan hilltop stone citadel with tall bell tower, terracotta roofs & rows of cypress trees!"""
    s = page_frame("double")
    _sun_with_rays(s, 456, 138, r=36, rays=10)
    cloud_puff(s, 148, 146, 118, 40, sw=2.4)
    # Rolling layered Tuscan vineyard hills sweeping gracefully across lower half!
    s.append(poly([(50, 496), (224, 444), (424, 466), (550, 504), (550, 744), (50, 744)], fill="white", sw=3.8))
    s.append(poly([(50, 608), (276, 544), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Winding white gravel Tuscan country road curving down the hillside!
    s.extend(open_curve([(284, 456), (176, 566), (344, 646), (256, 744)], sw=3.4))
    # Charming clustered medieval Tuscan stone hill-town fortress crowning the ridge!
    s.append(rect(144, 344, 312, 124, fill="white", sw=4.0))
    # Terracotta hipped Italian villa roofs flanking the central bell tower!
    s.append(poly([(132, 344), (186, 296), (254, 344)], fill="white", sw=3.6))
    s.append(poly([(346, 344), (414, 296), (468, 344)], fill="white", sw=3.6))
    # Tall slender square Italian Campanile / San Gimignano stone watchtower!
    s.append(rect(256, 174, 88, 294, fill="white", sw=4.2))
    s.append(poly([(246, 174), (300, 126), (354, 174)], fill="white", sw=4.0))
    # Double arched belfry windows at top of Tuscan tower!
    s.append(poly(_arch_poly(282, 244, 22, 26, arch_r=11), fill="white", sw=2.6))
    s.append(poly(_arch_poly(318, 244, 22, 26, arch_r=11), fill="white", sw=2.6))
    # Arched Tuscan town gate & warm shuttered windows!
    s.append(poly(_arch_poly(300, 468, 48, 44, arch_r=24), fill="white", sw=3.4))
    for wx in (176, 218, 382, 424):
        s.append(rect(wx, 376, 22, 32, fill="white", sw=2.4))
    # Iconic rows of slender Tuscan cypress trees lining the winding hillside road!
    for cx, cy, ch in ((96, 576, 98), (138, 616, 108), (446, 594, 104), (496, 646, 114), (176, 712, 86)):
        _cypress(s, cx, cy, h=ch, rx=16)
    return s


PART_1B_ITEMS = [
    ("Roman Segovia Aqueduct", "Ancient Civilizations", draw_26_roman_segovia_aqueduct),
    ("Great Ziggurat of Ur", "Ancient Civilizations", draw_27_great_ziggurat_of_ur),
    ("Luxor Obelisk & Pylon Temple", "Ancient Civilizations", draw_28_luxor_obelisk_and_pylon_temple),
    ("Mayan Caracol Star Observatory", "Ancient Civilizations", draw_29_mayan_caracol_star_observatory),
    ("Easter Island Moai Statues", "Ancient Civilizations", draw_30_easter_island_moai_statues),
    ("Statue of Liberty Torch", "Americas & Modern", draw_31_statue_of_liberty_harbor),
    ("Golden Gate Suspension Bridge", "Americas & Modern", draw_32_golden_gate_suspension_bridge),
    ("Empire State Art Deco Tower", "Americas & Modern", draw_33_empire_state_art_deco_tower),
    ("Sydney Opera House Sails", "Americas & Modern", draw_34_sydney_opera_house_sails),
    ("Seattle Space Needle", "Americas & Modern", draw_35_seattle_space_needle),
    ("Sugarloaf Mountain Cable Car", "Americas & Modern", draw_36_rio_sugarloaf_cable_car),
    ("Toronto CN Sky Needle", "Americas & Modern", draw_37_toronto_cn_waterfront_needle),
    ("Classical Capitol Rotunda Dome", "Americas & Modern", draw_38_classical_capitol_dome),
    ("Burj Al Arab Sail Hotel", "Americas & Modern", draw_39_burj_al_arab_sail_hotel),
    ("Brooklyn Gothic Bridge Arches", "Americas & Modern", draw_40_brooklyn_stone_suspension),
    ("Medieval Drawbridge Castle", "Castles & Fortresses", draw_41_medieval_drawbridge_castle),
    ("Scottish Loch Stone Castle", "Castles & Fortresses", draw_42_scottish_loch_stone_castle),
    ("Himeji White Heron Castle", "Castles & Fortresses", draw_43_himeji_white_heron_castle),
    ("Moorish Alhambra Courtyard", "Castles & Fortresses", draw_44_moorish_alhambra_palace),
    ("Mont-Saint-Michel Island Abbey", "Castles & Fortresses", draw_45_island_abbey_fortress),
    ("Dracula's Cliffside Spire Keep", "Castles & Fortresses", draw_46_starlight_cliffside_keep),
    ("Coastal Lighthouse Sea Fort", "Castles & Fortresses", draw_47_coastal_lighthouse_fortress),
    ("Royal Clockwork Gatehouse", "Castles & Fortresses", draw_48_royal_clockwork_gatehouse),
    ("Crystal Ice Winter Citadel", "Castles & Fortresses", draw_49_crystal_winter_citadel),
    ("Tuscan Hilltop Cypress Keep", "Castles & Fortresses", draw_50_tuscan_hilltop_fortress),
]

assert len(PART_1B_ITEMS) == 25
