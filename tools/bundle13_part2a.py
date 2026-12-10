#!/usr/bin/env python3
"""
Medium Bundle 13: World Landmarks & Architecture — Part 2A (Drawings 51-75)

25 genuinely unique, richly detailed Medium-level architectural landmark coloring pages
with bold closed fillable panels, recognizable silhouettes, and zero duplicates:
  6. Bridges & Towers (51-60)
  7. Domes & Cathedrals (61-70)
  8. Cozy World Houses (71-75)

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
# THEME 6: BRIDGES & TOWERS (51 - 60)
# ===========================================================================

def draw_51_london_tower_bascule_bridge():
    """London's iconic Tower Bridge with twin Victorian Gothic towers, high twin skywalks & RAISED open bascule leaves!"""
    s = page_frame("double")
    cloud_puff(s, 300, 128, 124, 38, sw=2.4)
    # River Thames foreground with tall sailboat cruising right between the raised bridge leaves!
    s.append(poly([(50, 616), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.6))
    _sailboat(s, 300, 704, scale=1.08)
    for wy in (656, 722):
        s.extend(open_curve([(76, wy), (156, wy - 10), (226, wy + 8)], sw=2.2))
        s.extend(open_curve([(374, wy), (444, wy - 10), (524, wy + 8)], sw=2.2))
    # Outer suspension chains sweeping down from twin Gothic towers to Thames riverbanks!
    s.extend(open_curve([(50, 486), (96, 404), (152, 276)], sw=3.8))
    s.extend(open_curve([(448, 276), (504, 404), (550, 486)], sw=3.8))
    for sx in (76, 108, 134):
        s.append(line(sx, 456 - (sx - 76) * 2.1, sx, 514, sw=2.0))
    for sx in (466, 492, 524):
        s.append(line(sx, 456 - (524 - sx) * 2.1, sx, 514, sw=2.0))
    # Outer fixed bridge approach roadways
    s.append(rect(50, 514, 118, 24, fill="white", sw=3.6))
    s.append(rect(432, 514, 118, 24, fill="white", sw=3.6))
    # ICONIC HIGH-LEVEL HORIZONTAL PEDESTRIAN SKYWALK SPANNING BETWEEN BOTH TOWERS!
    s.append(rect(206, 286, 188, 34, fill="white", sw=3.8))
    for kx in range(224, 386, 26):
        s.append(line(kx, 288, kx + 14, 318, sw=2.0))
        s.append(line(kx + 14, 288, kx, 318, sw=2.0))
    # RAISED OPEN V-SHAPED BASCULE DRAWBRIDGE LEAVES letting the tall ship pass!
    s.append(poly([(204, 514), (274, 424), (288, 438), (204, 538)], fill="white", sw=3.8))
    s.append(poly([(396, 514), (326, 424), (312, 438), (396, 538)], fill="white", sw=3.8))
    # TWIN VICTORIAN GOTHIC STONE TOWERS with peaked roofs & corner witch-hat turrets!
    for tx in (180, 420):
        s.append(rect(tx - 44, 566, 88, 56, fill="white", sw=3.6))
        s.append(rect(tx - 34, 256, 68, 312, fill="white", sw=4.0))
        s.append(poly([(tx - 36, 256), (tx, 168), (tx + 36, 256)], fill="white", sw=4.0))
        # Twin miniature corner spirelets per tower
        for cx in (tx - 32, tx + 32):
            s.append(poly([(cx - 10, 256), (cx, 206), (cx + 10, 256)], fill="white", sw=2.8))
        # Gothic arched carriageway portal & paired lancet windows!
        s.append(poly(_pointed_arch_poly(tx, 538, 34, 42, 22), fill="white", sw=3.0))
        s.append(poly(_pointed_arch_poly(tx, 412, 26, 36, 18), fill="white", sw=2.6))
        s.append(poly(_pointed_arch_poly(tx, 344, 26, 36, 18), fill="white", sw=2.6))
    return s


def draw_52_venetian_rialto_stone_bridge():
    """Venice's iconic Rialto single-span stone arch bridge crowned by a pitched marble colonnade over a gondola!"""
    s = page_frame("double")
    _sun_with_rays(s, 456, 138, r=34, rays=8)
    cloud_puff(s, 148, 146, 114, 38, sw=2.4)
    # Flanking Venetian Renaissance canal palazzos on left & right banks!
    s.append(rect(50, 266, 98, 298, fill="white", sw=3.6))
    s.append(rect(452, 266, 98, 298, fill="white", sw=3.6))
    for px in (72, 112, 474, 514):
        for py in (316, 404, 492):
            s.append(poly(_arch_poly(px, py + 44, 24, 26, arch_r=12), fill="white", sw=2.2))
    # Grand Canal water foreground!
    s.append(poly([(50, 564), (550, 564), (550, 744), (50, 744)], fill="white", sw=3.6))
    # ICONIC VENETIAN RIALTO BRIDGE: Wide graceful stone arch + pitched dual-ramp marble arcade!
    bridge_body = [(118, 564), (118, 434), (300, 356), (482, 434), (482, 564)]
    s.append(poly(bridge_body, fill="white", sw=4.0))
    # Wide sweeping stone bridge archway opening over the Grand Canal!
    s.append(poly(_arch_poly(300, 564, 286, 18, arch_r=118, steps=18), fill="white", sw=4.2))
    # Iconic central Venetian pitched portico roof & twin stepped shopping arcades on top!
    s.append(poly([(128, 434), (300, 344), (472, 434), (472, 384), (300, 294), (128, 384)], fill="white", sw=3.8))
    # Central grand triangular Renaissance pediment crowning apex of Rialto Bridge!
    s.append(rect(256, 294, 88, 76, fill="white", sw=3.8))
    s.append(poly([(244, 294), (300, 244), (356, 294)], fill="white", sw=4.0))
    s.append(poly(_arch_poly(300, 368, 44, 34, arch_r=22), fill="white", sw=3.0))
    # Sloped arched marble arcade windows stepping down left & right sides!
    for k in range(3):
        lx = 152 + k * 34
        ly = 424 - k * 14
        s.append(poly(_arch_poly(lx, ly, 22, 20, arch_r=11), fill="white", sw=2.2))
        rx = 448 - k * 34
        s.append(poly(_arch_poly(rx, ly, 22, 20, arch_r=11), fill="white", sw=2.2))
    # Iconic graceful curved Venetian Gondola gliding beneath the Rialto arch!
    gondola = [(196, 666), (224, 696), (376, 696), (412, 654), (388, 678), (226, 678)]
    s.append(poly(gondola, fill="white", sw=3.6))
    s.append(rrect(274, 654, 48, 24, 6, fill="white", sw=2.8))
    s.append(line(366, 654, 412, 718, sw=2.6))
    # Striped mooring poles (pali da casada) flanking canal sides
    for mx in (96, 504):
        s.append(rect(mx - 8, 536, 16, 148, fill="white", sw=3.0))
        s.append(oval(mx, 532, 10, 10, fill="white", sw=2.6))
    return s


def draw_53_japanese_garden_drum_bridge():
    """High-arched Japanese Taiko-bashi semicircular wooden drum bridge reflecting a full circle in a koi lotus pond!"""
    s = page_frame("medallion")
    # Graceful overhanging weeping willow branches draping softly from top corners!
    for wx in (118, 152, 448, 482):
        s.extend(open_curve([(wx, 118), (wx + (12 if wx < 300 else -12), 236), (wx, 344)], sw=2.4))
    # Tranquil circular koi pond & mossy shorelines!
    s.append(poly([(50, 504), (550, 504), (550, 744), (50, 744)], fill="white", sw=3.6))
    # ICONIC FULL-CIRCLE REFLECTION UNDER THE HIGH SEMICIRCULAR DRUM BRIDGE!
    s.append(oval(300, 504, 152, 142, fill="white", sw=3.4))
    s.append(oval(300, 504, 114, 108, fill="white", sw=3.2))
    # Solid arched red-lacquer timber drum bridge rising smoothly over pond!
    outer_pts = []
    inner_pts = []
    for k in range(17):
        ang = math.pi + k * (math.pi / 16)
        outer_pts.append(_clamp(300 + math.cos(ang) * 184, 504 + math.sin(ang) * 184))
        inner_pts.append(_clamp(300 + math.cos(ang) * 124, 504 + math.sin(ang) * 124))
    s.append(poly(outer_pts + list(reversed(inner_pts)), fill="white", sw=4.2))
    # Iconic ornamental Giboshi finial posts lining the arched wooden bridge railing!
    for k in range(0, 17, 2):
        ang = math.pi + k * (math.pi / 16)
        px1, py1 = 300 + math.cos(ang) * 154, 504 + math.sin(ang) * 154
        px2, py2 = 300 + math.cos(ang) * 198, 504 + math.sin(ang) * 198
        s.append(line(px1, py1, px2, py2, sw=3.2))
        s.append(oval(px2, py2, 7, 7, fill="white", sw=2.2))
    # Pond water horizontal surface line + lotus pads & blooming water lilies!
    s.append(line(50, 504, 550, 504, sw=3.4))
    for lx, ly in ((124, 624), (476, 624), (300, 676)):
        s.append(oval(lx, ly, 36, 14, fill="white", sw=2.6))
        s.append(poly([(lx - 14, ly - 8), (lx, ly - 28), (lx + 14, ly - 8)], fill="white", sw=2.4))
    return s


def draw_54_highland_stone_viaduct():
    """Glenfinnan-style tall multi-arch Scottish Highland stone railway viaduct with a puffing steam locomotive crossing!"""
    s = page_frame("double")
    # Rolling Scottish Highland glens behind viaduct!
    s.append(poly([(50, 396), (176, 276), (344, 366), (476, 244), (550, 344), (550, 744), (50, 744)], fill="white", sw=3.2))
    # Winding Highland glen stream & valley floor below!
    s.append(poly([(50, 616), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(poly([(256, 616), (344, 616), (412, 744), (188, 744)], fill="white", sw=3.0))
    # TALL MONUMENTAL 5-ARCH HIGHLAND STONE VIADUCT spanning edge-to-edge!
    s.append(rect(50, 356, 500, 266, fill="white", sw=4.0))
    s.append(rect(50, 344, 500, 18, fill="white", sw=3.6))
    for k in range(5):
        ax = 100 + k * 100
        s.append(poly(_arch_poly(ax, 622, 66, 192, arch_r=33), fill="white", sw=3.6))
    # CHARMING CLASSIC STEAM LOCOMOTIVE & PASSENGER COACHES CHUGGING RIGHT ACROSS TOP OF VIADUCT!
    # Vintage steam engine on right-center heading right!
    s.append(rect(334, 286, 108, 58, fill="white", sw=3.8))
    s.append(rect(318, 266, 48, 78, fill="white", sw=3.8))
    s.append(rect(330, 278, 24, 24, fill="white", sw=2.4))
    # Smokestack chimney, steam dome & cowcatcher!
    s.append(rect(412, 248, 20, 38, fill="white", sw=3.4))
    s.append(oval(388, 286, 14, 14, fill="white", sw=2.8))
    s.append(poly([(442, 316), (464, 344), (442, 344)], fill="white", sw=3.2))
    # Two vintage passenger carriages trailing behind on left!
    for cx in (86, 204):
        s.append(rrect(cx, 276, 102, 68, 6, fill="white", sw=3.6))
        for wx in (cx + 14, cx + 44, cx + 74):
            s.append(rect(wx, 290, 18, 22, fill="white", sw=2.2))
    # Dramatic billowing white steam puffs trailing back across the Highland sky!
    cloud_puff(s, 396, 198, 76, 42, sw=2.8)
    cloud_puff(s, 312, 166, 98, 48, sw=2.8)
    cloud_puff(s, 196, 148, 124, 52, sw=2.6)
    # Highland evergreens framing bottom corners
    _pine_tree(s, 96, 706, h=96, w=54)
    _pine_tree(s, 504, 706, h=96, w=54)
    return s


def draw_55_striped_coastal_lighthouse():
    """Cape Hatteras diagonal barber-pole striped brick lighthouse beside a cozy keeper's cottage & ocean waves!"""
    s = page_frame("double")
    _sun_with_rays(s, 456, 144, r=36, rays=10)
    # Soaring coastal seagulls
    for gx, gy in ((134, 174), (192, 142), (434, 244)):
        s.extend(open_curve([(gx - 22, gy + 6), (gx - 8, gy - 8), (gx, gy + 4)], sw=2.6))
        s.extend(open_curve([(gx, gy + 4), (gx + 8, gy - 8), (gx + 22, gy + 6)], sw=2.6))
    # Rocky headland cliff & ocean waves below!
    s.append(poly([(50, 608), (550, 608), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(poly([(50, 624), (186, 566), (434, 578), (550, 644), (550, 744), (50, 744)], fill="white", sw=3.8))
    for wy in (694, 724):
        s.extend(open_curve([(76, wy), (224, wy - 10), (376, wy + 10), (524, wy - 6)], sw=2.4))
    # Cozy red-roofed Lighthouse Keeper's Cottage nestled on RIGHT of tower!
    s.append(rect(334, 496, 146, 92, fill="white", sw=3.8))
    s.append(poly([(322, 496), (407, 434), (492, 496)], fill="white", sw=3.8))
    s.append(rect(446, 434, 22, 46, fill="white", sw=3.0))
    s.append(rect(356, 524, 34, 34, fill="white", sw=2.6))
    s.append(rect(418, 524, 36, 64, fill="white", sw=2.8))
    # ICONIC TALL DIAGONAL BARBER-POLE STRIPED LIGHTHOUSE TOWER on LEFT-CENTER!
    s.append(poly([(164, 588), (198, 224), (274, 224), (308, 588)], fill="white", sw=4.2))
    # Bold iconic Cape Hatteras diagonal candy-stripes wrapping the shaft!
    s.append(line(196, 266, 278, 236, sw=3.2))
    s.append(line(188, 344, 286, 306, sw=3.2))
    s.append(line(180, 424, 294, 384, sw=3.2))
    s.append(line(172, 504, 302, 464, sw=3.2))
    # Lighthouse circular walkway gallery, glass Fresnel lantern & pointed cupola!
    s.append(rect(182, 206, 108, 20, fill="white", sw=3.6))
    s.append(rect(198, 146, 76, 60, fill="white", sw=3.8))
    for lx in (216, 236, 256):
        s.append(line(lx, 148, lx, 204, sw=2.2))
    s.append(poly([(192, 146), (236, 96), (280, 146)], fill="white", sw=3.8))
    s.append(oval(236, 90, 9, 9, fill="white", sw=2.8))
    # Arched lighthouse entrance door at base!
    s.append(poly(_arch_poly(236, 588, 42, 44, arch_r=21), fill="white", sw=3.2))
    return s


def draw_56_venetian_bell_campanile():
    """Venice's soaring fluted red-brick St. Mark's Campanile bell tower with arched marble belfry & Piazza loggia!"""
    s = page_frame("double")
    cloud_puff(s, 134, 144, 108, 36, sw=2.4)
    cloud_puff(s, 466, 166, 108, 36, sw=2.4)
    # Piazza San Marco checkered stone plaza & Venetian arcade wings!
    s.append(poly([(50, 624), (550, 624), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(rect(50, 486, 168, 138, fill="white", sw=3.4))
    s.append(rect(382, 486, 168, 138, fill="white", sw=3.4))
    for ax in (88, 134, 180, 420, 466, 512):
        s.append(poly(_arch_poly(ax, 624, 34, 62, arch_r=17), fill="white", sw=2.6))
    # SOARING FLUTED SQUARE BRICK CAMPANILE SHAFT!
    s.append(rect(226, 294, 148, 330, fill="white", sw=4.2))
    # Vertical signature Venetian brick pilaster flutes running full height!
    for fx in (254, 284, 316, 346):
        s.append(line(fx, 304, fx, 614, sw=2.4))
    # Ornate Sansovino marble base loggia porch with 3 classical arches!
    s.append(rect(206, 536, 188, 88, fill="white", sw=3.8))
    for ax in (244, 300, 356):
        s.append(poly(_arch_poly(ax, 624, 36, 44, arch_r=18), fill="white", sw=2.8))
    # ICONIC WHITE MARBLE OPEN 3-ARCH BELFRY LOGGIA WITH HANGING BRONZE BELL!
    s.append(rect(214, 206, 172, 90, fill="white", sw=4.0))
    for ax in (250, 300, 350):
        s.append(poly(_arch_poly(ax, 294, 36, 46, arch_r=18), fill="white", sw=2.8))
    # Visible swinging bronze bell inside central belfry arch!
    s.append(poly([(288, 276), (294, 246), (306, 246), (312, 276)], fill="white", sw=2.6))
    # Sculpted attic parapet & tall steep pyramid spire topped with Golden Archangel weathervane!
    s.append(rect(218, 168, 164, 40, fill="white", sw=3.6))
    s.append(oval(300, 188, 16, 14, fill="white", sw=2.4))
    s.append(poly([(224, 168), (300, 62), (376, 168)], fill="white", sw=4.2))
    # Perspective Piazza flagstones
    for px in (176, 256, 344, 424):
        s.append(line(px, 624, 300 + (px - 300) * 1.45, 744, sw=2.2))
    return s


def draw_57_canyon_suspension_crossing():
    """Dramatic Royal Gorge-style high canyon suspension footbridge stretched between sheer vertical red-rock walls!"""
    s = page_frame("double")
    _sun_with_rays(s, 300, 138, r=36, rays=10)
    # Winding sparkling canyon river far down in the gorge floor!
    s.append(poly([(50, 624), (550, 624), (550, 744), (50, 744)], fill="white", sw=3.4))
    s.append(poly([(236, 624), (364, 624), (434, 744), (166, 744)], fill="white", sw=3.2))
    for ry in (658, 696, 728):
        s.append(line(244, ry, 356, ry, sw=2.2))
    # SHEER TOWERING LEFT & RIGHT VERTICAL STEPPED RED-ROCK CANYON CLIFFS!
    s.append(poly([(50, 186), (138, 186), (156, 336), (144, 496), (186, 654), (166, 744), (50, 744)], fill="white", sw=4.2))
    s.append(poly([(550, 186), (462, 186), (444, 336), (456, 496), (414, 654), (434, 744), (550, 744)], fill="white", sw=4.2))
    # Horizontal sedimentary canyon rock strata bands!
    for sy in (266, 376, 486, 586):
        s.append(line(54, sy, 140, sy, sw=2.2))
        s.append(line(460, sy, 546, sy, sw=2.2))
    # Twin tall steel A-frame suspension bridge pylons anchored right on the cliff rims!
    for px in (128, 472):
        s.append(poly([(px - 22, 316), (px - 8, 166), (px + 8, 166), (px + 22, 316)], fill="white", sw=3.8))
        s.append(line(px - 16, 224, px + 16, 224, sw=2.8))
        s.append(line(px - 18, 274, px + 18, 274, sw=2.8))
    # Dramatic sweeping steel suspension cable dipping gracefully across the deep gorge!
    s.extend(open_curve([(128, 174), (300, 336), (472, 174)], sw=4.4))
    # Vertical steel hanger ropes connecting cable down to suspended bridge deck!
    for sx in range(164, 444, 28):
        u = (sx - 300) / 172.0
        cy = 336 - (u * u) * 162
        s.append(line(sx, cy, sx, 356, sw=2.2))
    # Suspended steel-truss pedestrian deck crossing high over the chasm!
    s.append(rect(108, 356, 384, 30, fill="white", sw=4.0))
    for tx in range(124, 476, 32):
        s.append(line(tx, 358, tx + 16, 384, sw=2.0))
        s.append(line(tx + 16, 358, tx, 384, sw=2.0))
    return s


def draw_58_tokyo_skytree_lattice_spire():
    """Sleek tapering Tokyo Skytree neo-futuristic lattice broadcast spire with twin circular observation decks!"""
    s = page_frame("double")
    cloud_puff(s, 142, 156, 112, 38, sw=2.4)
    cloud_puff(s, 458, 174, 112, 38, sw=2.4)
    # Sumida River & low Tokyo skyline flanking the towering spire!
    s.append(poly([(50, 646), (550, 646), (550, 744), (50, 744)], fill="white", sw=3.6))
    for bx, bw, bh in ((66, 68, 118), (144, 56, 86), (400, 56, 94), (466, 68, 128)):
        s.append(rect(bx, 646 - bh, bw, bh, fill="white", sw=3.2))
    # ICONIC TAPERING TRIPOD-TO-CYLINDER TOKYO SKYTREE STEEL LATTICE TOWER!
    s.append(poly([(212, 646), (266, 344), (278, 198), (322, 198), (334, 344), (388, 646)], fill="white", sw=4.2))
    # Bold diagonal steel diagrid truss pattern climbing the entire tower shaft!
    for y0, y1 in ((566, 644), (486, 566), (406, 486), (344, 406)):
        f0 = (y0 - 198) / (646 - 198)
        f1 = (y1 - 198) / (646 - 198)
        hw0 = 22 + f0 * 66
        hw1 = 22 + f1 * 66
        s.append(line(300 - hw0, y0, 300 + hw1, y1, sw=2.4))
        s.append(line(300 + hw0, y0, 300 - hw1, y1, sw=2.4))
        s.append(line(300 - hw0, y0, 300 + hw0, y0, sw=2.2))
    # Lower giant circular Tembo Deck observation ring (350m)!
    s.append(rrect(226, 304, 148, 52, 14, fill="white", sw=4.0))
    for wx in range(244, 366, 22):
        s.append(line(wx, 312, wx, 348, sw=2.2))
    # Upper circular spiraling Tembo Galleria glass skywalk deck (450m)!
    s.append(rrect(254, 212, 92, 34, 10, fill="white", sw=3.8))
    s.append(line(260, 236, 340, 220, sw=2.4))
    # Ultra-tall central gain-tower broadcast antenna needle!
    s.append(rect(288, 118, 24, 94, fill="white", sw=3.4))
    s.append(line(300, 118, 300, 54, sw=3.8))
    # Sumida river reflections
    for wy in (686, 718):
        s.extend(open_curve([(86, wy), (224, wy - 10), (376, wy + 10), (514, wy - 6)], sw=2.2))
    return s


def draw_59_desert_oasis_watchtower():
    """North African Saharan mudbrick Ksar fortress & stepped desert watchtower framed by oasis date palms!"""
    s = page_frame("arch")
    s.append(crescent_moon_poly(148, 156, 34, sw=2.8))
    for sx, sy in ((224, 126), (386, 134), (456, 174)):
        s.append(poly(star_pts(sx, sy, 12, 5, 4), fill="white", sw=2.0))
    # Desert dunes & shimmering oasis pool foreground!
    s.append(poly([(50, 586), (224, 566), (424, 594), (550, 576), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(oval(300, 686, 112, 34, fill="white", sw=3.2))
    # Stepped Saharan Kasbah mud-brick flanking fortress walls with sawtooth crenellations!
    s.append(poly([(86, 594), (102, 434), (498, 434), (514, 594)], fill="white", sw=4.0))
    for bx in range(106, 488, 36):
        s.append(poly([(bx, 434), (bx + 14, 412), (bx + 28, 434)], fill="white", sw=2.8))
    # ICONIC BATTERED MUD-BRICK SAHARAN WATCHTOWER MINARET with projecting wooden Toron timber poles!
    s.append(poly([(226, 594), (246, 236), (354, 236), (374, 594)], fill="white", sw=4.2))
    # Projecting Saharan horizontal wooden Toron scaffold poles sticking out both sides!
    for py in (276, 324, 372, 420):
        s.append(line(214, py, 244, py, sw=3.4))
        s.append(line(356, py, 386, py, sw=3.4))
    # Stepped corner adobe pinnacles & rounded mudbrick dome crowning tower!
    for px in (244, 300, 356):
        s.append(poly([(px - 14, 236), (px, 198), (px + 14, 236)], fill="white", sw=3.2))
    # Keyhole horseshoe Saharan gateway & geometric diamond mudbrick vents!
    s.append(poly(_arch_poly(300, 594, 62, 62, arch_r=31), fill="white", sw=3.6))
    for dy in (296, 356):
        s.append(poly([(300, dy - 16), (318, dy), (300, dy + 16), (282, dy)], fill="white", sw=2.6))
    # Lush Saharan oasis date palms framing left & right!
    _palm_tree(s, 108, 696, 92, 536)
    _palm_tree(s, 492, 696, 508, 536)
    return s


def draw_60_harbor_cable_stayed_bridge():
    """Sleek modern A-frame diamond pylon cable-stayed harbor bridge with dramatic radiating fan stays & ship!"""
    s = page_frame("double")
    _sun_with_rays(s, 146, 144, r=36, rays=10)
    cloud_puff(s, 446, 152, 118, 40, sw=2.4)
    # Harbor water waves & cargo ship passing smoothly under the main span!
    s.append(poly([(50, 596), (550, 596), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Modern harbor cargo ship cruising across lower right!
    s.append(poly([(316, 676), (484, 676), (464, 706), (334, 706)], fill="white", sw=3.4))
    s.append(rect(344, 646, 44, 30, fill="white", sw=2.8))
    s.append(rect(392, 646, 44, 30, fill="white", sw=2.8))
    s.append(rect(442, 636, 26, 40, fill="white", sw=2.8))
    # DRAMATIC RADIATING FAN OF TAUT DIAGONAL STAY CABLES from the towering A-frame pylon!
    px = 236
    for k in range(6):
        ty = 136 + k * 24
        # Left back-span stays
        s.append(line(px, ty, 58 + k * 26, 486, sw=2.4))
        # Long dramatic right main-span stays!
        s.append(line(px, ty, 542 - k * 42, 486, sw=2.4))
    # Sleek elevated highway deck girder spanning edge to edge!
    s.append(rect(50, 486, 500, 28, fill="white", sw=4.0))
    # ICONIC SOARING DIAMOND A-FRAME CONCRETE CABLE-STAYED PYLON!
    s.append(poly([(164, 608), (222, 108), (250, 108), (308, 608), (274, 608), (236, 224), (198, 608)], fill="white", sw=4.2))
    # Concrete river pier foundation & upper horizontal cross-beam!
    s.append(rect(152, 596, 168, 36, fill="white", sw=3.8))
    s.append(rect(206, 326, 60, 22, fill="white", sw=3.2))
    return s


# ===========================================================================
# THEME 7: DOMES & CATHEDRALS (61 - 70)
# ===========================================================================

def draw_61_st_basil_colorful_domes():
    """Moscow's festive St. Basil's Cathedral with 5 patterned swirled & ribbed onion domes rising over Red Square!"""
    s = page_frame("double")
    cloud_puff(s, 134, 138, 108, 36, sw=2.4)
    cloud_puff(s, 466, 138, 108, 36, sw=2.4)
    # Red Square cobbled plaza foreground!
    s.append(poly([(50, 624), (550, 624), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Staggered brick Russian cathedral gallery & arched base wall!
    s.append(rect(76, 486, 448, 138, fill="white", sw=4.0))
    for ax in (134, 218, 300, 382, 466):
        s.append(poly(_arch_poly(ax, 624, 52, 62, arch_r=26), fill="white", sw=3.0))
    # Tall central octagonal Russian tented spire (Intercession Tower) in middle!
    s.append(rect(256, 276, 88, 210, fill="white", sw=3.8))
    s.append(poly([(252, 276), (300, 118), (348, 276)], fill="white", sw=4.0))
    s.append(poly(_onion_dome(300, 124, 24, 48), fill="white", sw=3.4))
    s.append(line(300, 76, 300, 52, sw=2.8))
    # FOUR ICONIC SWIRLED & STRIPED COLORFUL ONION DOME TOWERS flanking left & right!
    domes = [
        (118, 396, 44, 86, "vertical"),
        (206, 336, 48, 96, "swirl"),
        (394, 336, 48, 96, "diamond"),
        (482, 396, 44, 86, "vertical"),
    ]
    for cx, by, rx, h, pat in domes:
        # Cylindrical tower drum with kokoshnik arches!
        s.append(rect(cx - rx * 0.68, by, rx * 1.36, 486 - by, fill="white", sw=3.6))
        s.append(poly(_arch_poly(cx, by + 56, rx * 0.8, 26, arch_r=18), fill="white", sw=2.4))
        # Iconic bulbous St. Basil onion dome!
        s.append(poly(_onion_dome(cx, by, rx, h), fill="white", sw=4.0))
        s.append(line(cx, by - h, cx, by - h - 22, sw=2.8))
        # Festive geometric patterns inside each dome (incredible to color brightly!)
        if pat == "vertical":
            s.append(line(cx - rx * 0.35, by - 4, cx, by - h + 6, sw=2.0))
            s.append(line(cx + rx * 0.35, by - 4, cx, by - h + 6, sw=2.0))
            s.append(line(cx, by - 4, cx, by - h + 6, sw=2.0))
        elif pat == "swirl":
            s.extend(open_curve([(cx - rx * 0.65, by - 12), (cx, by - h * 0.45), (cx + rx * 0.35, by - h * 0.78)], sw=2.4))
            s.extend(open_curve([(cx - rx * 0.15, by - 6), (cx + rx * 0.45, by - h * 0.38), (cx, by - h * 0.85)], sw=2.4))
        else:
            s.append(line(cx - rx * 0.75, by - h * 0.42, cx + rx * 0.75, by - h * 0.42, sw=2.0))
            s.append(line(cx - rx * 0.55, by - h * 0.68, cx + rx * 0.55, by - h * 0.68, sw=2.0))
            s.append(line(cx, by - 4, cx, by - h + 6, sw=2.0))
    return s


def draw_62_grand_six_minaret_mosque():
    """Istanbul's Sultan Ahmed Blue Mosque with cascading Ottoman domes & 6 soaring needle-tipped pencil minarets!"""
    s = page_frame("double")
    s.append(crescent_moon_poly(456, 136, 32, sw=2.8))
    cloud_puff(s, 152, 146, 114, 38, sw=2.4)
    # Courtyard plaza & cypress trees
    s.append(poly([(50, 616), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.6))
    # SIX SOARING SLENDER OTTOMAN PENCIL MINARETS with carved balcony rings!
    minarets = [(78, 224), (138, 174), (192, 244), (408, 244), (462, 174), (522, 224)]
    for mx, ty in minarets:
        s.append(rect(mx - 10, ty + 48, 20, 616 - (ty + 48), fill="white", sw=3.0))
        # Iconic sharp Ottoman conical pencil roof & finial!
        s.append(poly([(mx - 12, ty + 48), (mx, ty), (mx + 12, ty + 48)], fill="white", sw=3.0))
        for by in (ty + 96, ty + 168):
            s.append(rect(mx - 15, by, 30, 12, fill="white", sw=2.2))
    # CASCADING STEPPED OTTOMAN DOMES & HALF-DOMES!
    # Main grand hemispherical dome at center!
    s.append(poly(_arch_poly(300, 386, 188, 10, arch_r=108, steps=16), fill="white", sw=4.2))
    s.append(line(300, 278, 300, 244, sw=3.0))
    # Flanking cascading half-domes!
    s.append(poly(_arch_poly(206, 444, 118, 8, arch_r=64, steps=12), fill="white", sw=3.8))
    s.append(poly(_arch_poly(394, 444, 118, 8, arch_r=64, steps=12), fill="white", sw=3.8))
    # Main mosque sanctuary stone facade & rows of arched Ottoman windows!
    s.append(rect(134, 444, 332, 172, fill="white", sw=4.0))
    s.append(rect(176, 386, 248, 60, fill="white", sw=3.6))
    for wx in range(198, 412, 34):
        s.append(poly(_arch_poly(wx, 442, 20, 22, arch_r=10), fill="white", sw=2.2))
    # Grand arched courtyard colonnade along base!
    for ax in (176, 236, 300, 364, 424):
        s.append(poly(_pointed_arch_poly(ax, 616, 44, 62, 32), fill="white", sw=3.0))
    # Foreground courtyard fountain & cypresses
    s.append(oval(300, 686, 68, 22, fill="white", sw=2.8))
    _cypress(s, 104, 706, h=76, rx=13)
    _cypress(s, 496, 706, h=76, rx=13)
    return s


def draw_63_gothic_rose_window_abbey():
    """Notre-Dame-style French Gothic Cathedral with twin square bell towers, giant rose window & 3 pointed portals!"""
    s = page_frame("double")
    cloud_puff(s, 300, 128, 108, 34, sw=2.4)
    s.append(poly([(50, 646), (550, 646), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Main central Gothic facade nave wall!
    s.append(rect(108, 306, 384, 340, fill="white", sw=4.2))
    # ICONIC TWIN FLAT-TOPPED FRENCH GOTHIC SQUARE BELL TOWERS!
    for tx in (108, 376):
        s.append(rect(tx, 118, 116, 192, fill="white", sw=4.0))
        # Twin tall pointed Gothic louver belfry arches per tower!
        s.append(poly(_pointed_arch_poly(tx + 34, 286, 34, 86, 34), fill="white", sw=2.8))
        s.append(poly(_pointed_arch_poly(tx + 82, 286, 34, 86, 34), fill="white", sw=2.8))
        # Ornate open quatrefoil balustrade cornice crowning both towers
        s.append(rect(tx - 6, 108, 128, 16, fill="white", sw=3.4))
    # Open Gothic gallery arcade spanning between the two towers!
    s.append(rect(224, 244, 152, 64, fill="white", sw=3.6))
    for ax in (244, 272, 300, 328, 356):
        s.append(poly(_pointed_arch_poly(ax, 306, 20, 34, 14), fill="white", sw=2.0))
    # GIANT RADIANT CENTRAL GOTHIC ROSE WINDOW!
    rx, ry = 300, 396
    s.append(oval(rx, ry, 64, 64, fill="white", sw=4.0))
    s.append(oval(rx, ry, 22, 22, fill="white", sw=2.8))
    for k in range(12):
        ang = k * (2 * math.pi / 12)
        s.append(line(rx + math.cos(ang) * 22, ry + math.sin(ang) * 22,
                      rx + math.cos(ang) * 64, ry + math.sin(ang) * 64, sw=2.2))
    # Flanking tall Gothic lancet windows beside rose window
    for wx in (166, 434):
        s.append(poly(_pointed_arch_poly(wx, 444, 48, 76, 34), fill="white", sw=3.0))
    # Horizontal sculpted Gallery of Kings niche band!
    s.append(rect(108, 474, 384, 36, fill="white", sw=3.4))
    for kx in range(126, 484, 26):
        s.append(line(kx, 476, kx, 508, sw=1.8))
    # THREE DEEP STEPPED POINTED GOTHIC CATHEDRAL PORTALS!
    for px, pw, ph, ah in ((176, 86, 78, 52), (300, 108, 86, 58), (424, 86, 78, 52)):
        s.append(poly(_pointed_arch_poly(px, 646, pw, ph, ah), fill="white", sw=3.8))
        s.append(poly(_pointed_arch_poly(px, 646, pw * 0.65, ph * 0.72, ah * 0.72), fill="white", sw=2.6))
    return s


def draw_64_delhi_white_lotus_temple():
    """New Delhi's breathtaking Bahai Lotus Temple of overlapping white marble lotus petals over reflecting pools!"""
    s = page_frame("double")
    _sun_with_rays(s, 300, 148, r=42, rays=12)
    # Lush garden lawn & sparkling triangular reflecting pools flanking grand walkway!
    s.append(poly([(50, 586), (550, 586), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(poly([(76, 616), (224, 616), (186, 712), (66, 712)], fill="white", sw=3.0))
    s.append(poly([(376, 616), (524, 616), (534, 712), (414, 712)], fill="white", sw=3.0))
    s.append(poly([(256, 586), (344, 586), (376, 744), (224, 744)], fill="white", sw=3.4))
    # Elevated stone plinth platform
    s.append(poly([(76, 586), (108, 536), (492, 536), (524, 586)], fill="white", sw=3.8))

    # Helper to draw a sculptural curving marble lotus-petal shell!
    def _petal(cx, base_y, w, h, tilt=0.0):
        tx = cx + tilt
        pts = [
            _clamp(cx - w * 0.55, base_y),
            _clamp(cx - w * 0.72 + tilt * 0.35, base_y - h * 0.48),
            _clamp(tx, base_y - h),
            _clamp(cx + w * 0.72 + tilt * 0.35, base_y - h * 0.48),
            _clamp(cx + w * 0.55, base_y),
        ]
        s.append(poly(pts, fill="white", sw=4.0))
        s.append(line(cx, base_y, tx, base_y - h, sw=2.2))

    # BACK INNER RING of tall soaring marble lotus petals!
    _petal(232, 536, 98, 286, tilt=-32)
    _petal(368, 536, 98, 286, tilt=32)
    _petal(300, 536, 118, 326, tilt=0)
    # MIDDLE RING of graceful blooming petals fanning wider!
    _petal(176, 536, 98, 218, tilt=-54)
    _petal(424, 536, 98, 218, tilt=54)
    _petal(254, 536, 104, 244, tilt=-18)
    _petal(346, 536, 104, 244, tilt=18)
    # FRONT LOWER ENTRANCE PETAL SHELLS opening outward toward the pools!
    _petal(126, 536, 78, 128, tilt=-46)
    _petal(474, 536, 78, 128, tilt=46)
    _petal(300, 536, 112, 148, tilt=0)
    # Pointed central entrance doorway tucked inside front lotus petal!
    s.append(poly(_pointed_arch_poly(300, 536, 48, 36, 36), fill="white", sw=3.2))
    return s


def draw_65_peaceful_mountain_stupa():
    """Kathmandu Swayambhunath-style whitewashed Himalayan Stupa with painted wisdom eyes, golden spire & prayer flags!"""
    s = page_frame("double")
    # Majestic Himalayan mountain silhouette behind stupa!
    s.append(poly([(50, 524), (156, 344), (276, 466), (434, 316), (550, 466), (550, 744), (50, 744)], fill="white", sw=3.0))
    # Sweeping strings of colorful Himalayan prayer flags fluttering down from the spire!
    s.extend(open_curve([(284, 156), (176, 256), (66, 356)], sw=2.6))
    s.extend(open_curve([(316, 156), (424, 256), (534, 356)], sw=2.6))
    for k in range(5):
        t = (k + 1) / 6.0
        lx = 284 - t * 218
        ly = 156 + t * 200 + math.sin(t * math.pi) * 26
        s.append(rect(lx - 10, ly, 20, 22, fill="white", sw=2.0))
        rx = 316 + t * 218
        s.append(rect(rx - 10, ly, 20, 22, fill="white", sw=2.0))
    # Stepped circular mandala stone pedestal base!
    s.append(poly([(50, 636), (550, 636), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(rect(86, 594, 428, 42, fill="white", sw=3.8))
    s.append(rect(118, 554, 364, 42, fill="white", sw=3.8))
    # ICONIC HUGE WHITEWASHED HEMISPHERICAL STUPA DOME!
    s.append(poly(_arch_poly(300, 554, 326, 14, arch_r=182, steps=18), fill="white", sw=4.2))
    # Decorative garland scallops draped around top shoulder of dome
    for gx in range(186, 424, 38):
        s.append(arc(gx, 412, 18, 14, 0, 180, sw=2.4))
    # ICONIC GOLDEN SQUARE HARMIKA CUBE PAINTED WITH ALL-SEEING WISDOM EYES!
    s.append(rect(236, 286, 128, 86, fill="white", sw=4.0))
    # Left & right peaceful serene Buddha wisdom eyes + third eye bindi + curly nose symbol!
    for ex in (272, 328):
        s.append(oval(ex, 322, 20, 10, fill="white", sw=2.6))
        s.append(oval(ex, 322, 6, 6, fill="white", sw=2.4))
        s.append(arc(ex, 314, 22, 12, 200, 340, sw=2.4))
    s.append(oval(300, 304, 6, 6, fill="white", sw=2.2))
    s.extend(open_curve([(300, 332), (308, 346), (294, 356), (304, 364)], sw=2.6))
    # 13-STEPPED TAPERING GOLDEN CONICAL SPIRE & PARASOL CANOPY!
    s.append(poly([(244, 286), (288, 126), (312, 126), (356, 286)], fill="white", sw=4.0))
    for sy in range(152, 280, 22):
        frac = (sy - 126) / (286 - 126)
        hw = 12 + frac * 44
        s.append(line(300 - hw, sy, 300 + hw, sy, sw=2.4))
    s.append(oval(300, 112, 34, 12, fill="white", sw=3.2))
    s.append(line(300, 100, 300, 68, sw=3.0))
    return s


def draw_66_hillside_stained_glass_chapel():
    """Charming Bavarian Alpine hillside timber-and-stone chapel with onion bell turret & wildflower meadow!"""
    s = page_frame("arch")
    cloud_puff(s, 152, 168, 104, 36, sw=2.4)
    _sun_with_rays(s, 444, 166, r=32, rays=8)
    # Steep Alpine meadow hill & winding stone footpath!
    s.append(poly([(50, 544), (244, 496), (424, 514), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.8))
    s.extend(open_curve([(284, 536), (236, 624), (356, 694), (276, 744)], sw=3.2))
    # Cozy stone-and-timber Alpine chapel nave & steeply pitched shingle roof!
    s.append(rect(168, 376, 264, 162, fill="white", sw=4.0))
    s.append(poly([(144, 376), (300, 256), (456, 376)], fill="white", sw=4.2))
    # Charming square Alpine bell turret & scalloped onion-bulb cupola rising from roof ridge!
    s.append(rect(268, 198, 64, 88, fill="white", sw=3.8))
    s.append(poly(_arch_poly(300, 266, 28, 30, arch_r=14), fill="white", sw=2.6))
    s.append(poly(_onion_dome(300, 198, 38, 68), fill="white", sw=3.8))
    s.append(line(300, 130, 300, 98, sw=3.0))
    s.append(line(290, 110, 310, 110, sw=2.8))
    # Large radiant stained-glass lancet windows flanking arched wooden chapel doorway!
    s.append(poly(_pointed_arch_poly(300, 538, 64, 56, 36), fill="white", sw=3.6))
    for wx in (216, 384):
        s.append(poly(_pointed_arch_poly(wx, 504, 44, 52, 28), fill="white", sw=3.0))
        s.append(line(wx, 424, wx, 504, sw=2.0))
        s.append(line(wx - 20, 466, wx + 20, 466, sw=2.0))
    # Mountain evergreens & meadow wildflowers framing the hillside
    _pine_tree(s, 108, 566, h=118, w=62)
    _pine_tree(s, 492, 578, h=112, w=58)
    for fx, fy in ((124, 654), (176, 686), (446, 666), (488, 636)):
        s.append(poly(star_pts(fx, fy, 12, 6, 5), fill="white", sw=2.0))
    return s


def draw_67_himalayan_cliff_monastery():
    """Bhutan's legendary Tiger's Nest (Paro Taktsang) monastery clinging dramatically to a sheer cliff beside a waterfall!"""
    s = page_frame("double")
    cloud_puff(s, 138, 138, 108, 36, sw=2.4)
    # MASSIVE SHEER VERTICAL HIMALAYAN GRANITE CLIFF FACE rising up the right 2/3 of canvas!
    cliff = [(144, 744), (186, 536), (172, 344), (218, 124), (550, 96), (550, 744)]
    s.append(poly(cliff, fill="white", sw=4.2))
    # Cascading sparkling Himalayan waterfall plunging down LEFT cliff chasm!
    s.append(poly([(66, 266), (134, 266), (144, 744), (54, 744)], fill="white", sw=3.6))
    for wx in (86, 106, 122):
        s.append(line(wx, 284, wx, 728, sw=2.4))
    cloud_puff(s, 104, 718, 96, 44, sw=2.6)
    # Stone arched bridge spanning across the waterfall chasm to the cliff stairs!
    s.append(poly([(64, 514), (206, 496), (206, 544), (64, 558)], fill="white", sw=3.8))
    s.append(poly(_arch_poly(134, 552, 86, 12, arch_r=34), fill="white", sw=3.0))
    # CLUSTER OF WHITEWASHED BHUTANESE MONASTERY TEMPLES CLINGING ON CLIFF LEDGES!
    temples = [
        (236, 256, 128, 118),
        (376, 206, 122, 136),
        (296, 396, 146, 108),
    ]
    for tx, ty, tw, th in temples:
        s.append(rect(tx, ty, tw, th, fill="white", sw=3.8))
        # Iconic upturned gilded Bhutanese sloped roof & gold finial!
        s.append(poly([(tx - 16, ty + 4), (tx + 12, ty - 34), (tx + tw - 12, ty - 34), (tx + tw + 16, ty + 4)], fill="white", sw=3.8))
        s.append(oval(tx + tw / 2, ty - 42, 8, 12, fill="white", sw=2.6))
        # Red-banded horizontal cornice & rows of carved Bhutanese windows!
        s.append(line(tx, ty + 24, tx + tw, ty + 24, sw=2.6))
        for wx in (tx + 22, tx + tw / 2 - 10, tx + tw - 42):
            s.append(rect(wx, ty + 42, 20, 30, fill="white", sw=2.2))
    # Steep cliffside staircase climbing from bridge up into monastery!
    s.append(poly([(196, 514), (296, 476), (316, 504), (212, 544)], fill="white", sw=3.4))
    # Himalayan cliff pines anchored on rocky shelves
    _pine_tree(s, 466, 636, h=96, w=54)
    _pine_tree(s, 366, 686, h=86, w=48)
    return s


def draw_68_golden_pool_sanctuary():
    """Amritsar's Harmandir Sahib Golden Temple shimmering in the middle of its sacred reflecting pool & marble causeway!"""
    s = page_frame("arch")
    _sun_with_rays(s, 300, 152, r=38, rays=10)
    # Sacred Amrit Sarovar reflecting pool spanning lower foreground!
    s.append(poly([(50, 544), (550, 544), (550, 744), (50, 744)], fill="white", sw=3.6))
    for wy in (608, 666, 712):
        s.extend(open_curve([(76, wy), (156, wy - 10), (222, wy + 8)], sw=2.2))
        s.extend(open_curve([(378, wy), (444, wy - 10), (524, wy + 8)], sw=2.2))
    # Perspective marble Guru's Bridge causeway lined with golden lanterns leading straight to the sanctuary!
    s.append(poly([(244, 544), (356, 544), (404, 744), (196, 744)], fill="white", sw=3.8))
    for lx, ly in ((242, 594), (358, 594), (222, 666), (378, 666)):
        s.append(line(lx, ly, lx, ly - 38, sw=2.8))
        s.append(oval(lx, ly - 44, 9, 11, fill="white", sw=2.4))
    # Marble island base in center of sacred pool!
    s.append(rect(108, 518, 384, 30, fill="white", sw=3.8))
    # Two-story gilded square Golden Sanctuary pavilion!
    s.append(rect(144, 356, 312, 162, fill="white", sw=4.2))
    s.append(line(144, 434, 456, 434, sw=3.2))
    # Scalloped gilded parapet & 4 corner Sikh chhatri domed kiosks!
    for cx in (154, 218, 382, 446):
        s.append(rect(cx - 18, 326, 36, 32, fill="white", sw=2.8))
        s.append(poly(_onion_dome(cx, 326, 22, 38), fill="white", sw=3.0))
    # ICONIC CENTRAL INVERTED-LOTUS GOLDEN DOME & GILDED KALASH SPIRE!
    s.append(rect(236, 318, 128, 38, fill="white", sw=3.6))
    s.append(poly(_onion_dome(300, 318, 72, 114), fill="white", sw=4.2))
    # Vertical golden fluted ribs across the central dome!
    for dx in (-32, 0, 32):
        s.append(line(300 + dx, 314, 300, 208, sw=2.0))
    s.append(line(300, 204, 300, 174, sw=3.2))
    # Ornate arched central sanctuary doorway & flanking jharokha arches!
    for ax in (196, 300, 404):
        s.append(poly(_pointed_arch_poly(ax, 518, 54, 44, 28), fill="white", sw=3.0))
        s.append(poly(_pointed_arch_poly(ax, 428, 46, 34, 22), fill="white", sw=2.6))
    return s


def draw_69_octagonal_golden_dome():
    """Jerusalem's iconic faceted octagonal Dome of the Rock with tiled Persian arches & gleaming golden dome!"""
    s = page_frame("double")
    _sun_with_rays(s, 456, 138, r=34, rays=8)
    cloud_puff(s, 148, 146, 114, 38, sw=2.4)
    # Stone courtyard plaza & classical arched stairway arcade in foreground!
    s.append(poly([(50, 624), (550, 624), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(rect(76, 594, 448, 30, fill="white", sw=3.6))
    # ICONIC 3-FACET PERSPECTIVE OCTAGONAL SHRINE WALLS (wide central face + 2 angled side faces!)
    # Left angled octagon face
    s.append(poly([(86, 594), (86, 424), (176, 404), (176, 594)], fill="white", sw=4.0))
    # Right angled octagon face
    s.append(poly([(424, 594), (424, 404), (514, 424), (514, 594)], fill="white", sw=4.0))
    # Wide central front octagon face!
    s.append(rect(176, 404, 248, 190, fill="white", sw=4.2))
    # Decorative mosaic frieze band across upper octagon walls
    s.append(line(176, 444, 424, 444, sw=2.8))
    s.append(line(86, 458, 176, 444, sw=2.4))
    s.append(line(424, 444, 514, 458, sw=2.4))
    # Seven iconic blind & open arched marble-and-tile niches across facade!
    for ax in (132, 218, 260, 300, 340, 382, 468):
        s.append(poly(_arch_poly(ax, 576, 30, 82, arch_r=15), fill="white", sw=2.6))
    # Central projecting pillared entrance porch
    s.append(rect(266, 504, 68, 90, fill="white", sw=3.6))
    s.append(poly(_arch_poly(300, 594, 42, 44, arch_r=21), fill="white", sw=3.0))
    # Tall cylindrical tiled mosaic drum + GRAND HEMISPHERICAL GOLDEN DOME + CRESCENT FINIAL!
    s.append(rect(198, 316, 204, 90, fill="white", sw=4.0))
    for dx in range(218, 392, 28):
        s.append(poly(_arch_poly(dx, 392, 18, 32, arch_r=9), fill="white", sw=2.2))
    s.append(poly(_arch_poly(300, 316, 208, 14, arch_r=126, steps=18), fill="white", sw=4.4))
    s.append(line(300, 190, 300, 148, sw=3.4))
    s.append(oval(300, 138, 12, 12, fill="white", sw=2.8))
    # Flanking olive/cypress courtyard trees
    _cypress(s, 108, 706, h=78, rx=14)
    _cypress(s, 492, 706, h=78, rx=14)
    return s


def draw_70_nordic_timber_stave_church():
    """Norway's dramatic Borgund Viking Stave Church with stacked pitch-steep shingled roofs & dragon-head gables!"""
    s = page_frame("double")
    cloud_puff(s, 138, 146, 108, 36, sw=2.4)
    cloud_puff(s, 462, 146, 108, 36, sw=2.4)
    # Nordic fjord pines & mossy hillside meadow!
    s.append(poly([(50, 624), (550, 624), (550, 744), (50, 744)], fill="white", sw=3.6))
    _pine_tree(s, 96, 654, h=118, w=62)
    _pine_tree(s, 504, 654, h=118, w=62)
    # TIER 1: Wide ambulatory wooden cloister gallery base & pitched skirt roof!
    s.append(rect(124, 524, 352, 102, fill="white", sw=4.0))
    s.append(poly([(96, 524), (168, 444), (432, 444), (504, 524)], fill="white", sw=4.0))
    # TIER 2: Steep central stave hall & dramatic soaring Viking nave roof!
    s.append(rect(176, 376, 248, 72, fill="white", sw=3.8))
    s.append(poly([(144, 376), (300, 212), (456, 376)], fill="white", sw=4.2))
    # TIER 3: Stacked square bell turret & needle roof spirelet crowning the steep ridge!
    s.append(rect(264, 198, 72, 66, fill="white", sw=3.8))
    s.append(poly([(252, 198), (300, 96), (348, 198)], fill="white", sw=4.0))
    # ICONIC CARVED VIKING DRAGON-HEAD ROOF FINIALS curving dramatically off upper gables!
    for side in (-1, 1):
        # Upper dragon heads
        s.append(ribbon([(300 + side * 44, 244), (300 + side * 96, 212), (300 + side * 124, 174)], [14, 10, 7], fill="white", sw=3.0))
        # Lower dragon heads
        s.append(ribbon([(300 + side * 124, 376), (300 + side * 172, 344), (300 + side * 194, 312)], [14, 10, 7], fill="white", sw=3.0))
    # Distinctive wooden shingle wave rows across main steep roof!
    for sy in (276, 316, 352):
        frac = (sy - 212) / (376 - 212)
        hw = frac * 136
        s.append(line(300 - hw, sy, 300 + hw, sy, sw=2.0))
    # Carved circular Norse rose-portal doorway & arched gallery openings!
    s.append(poly(_arch_poly(300, 626, 58, 52, arch_r=29), fill="white", sw=3.6))
    for ax in (168, 224, 376, 432):
        s.append(poly(_arch_poly(ax, 616, 28, 36, arch_r=14), fill="white", sw=2.6))
    return s


# ===========================================================================
# THEME 8: COZY WORLD HOUSES (71 - 75, Part 2A)
# ===========================================================================

def draw_71_swiss_alpine_timber_chalet():
    """Cozy Swiss Alpine wooden chalet with deep overhanging gable roof, flower-box balcony & snowy Alps!"""
    s = page_frame("double")
    # Towering snow-capped Swiss Alps peaks behind chalet!
    s.append(poly([(50, 444), (156, 212), (268, 386), (412, 174), (550, 396), (550, 744), (50, 744)], fill="white", sw=3.2))
    # Alpine meadow foreground & stone garden path!
    s.append(poly([(50, 594), (550, 594), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(poly([(256, 616), (344, 616), (384, 744), (216, 744)], fill="white", sw=3.0))
    # Stone ground floor & warm horizontal-log upper timber story!
    s.append(rect(134, 366, 332, 250, fill="white", sw=4.2))
    # Wide iconic low-pitched overhanging Swiss Chalet roof with scalloped snow-trim eaves!
    s.append(poly([(76, 386), (300, 236), (524, 386), (504, 412), (300, 276), (96, 412)], fill="white", sw=4.2))
    # Chimney with cozy curling smoke!
    s.append(rect(396, 244, 34, 86, fill="white", sw=3.4))
    cloud_puff(s, 424, 198, 72, 34, sw=2.4)
    # ICONIC CARVED SWISS WOODEN BALCONY WITH BLOOMING GERANIUM FLOWER BOXES!
    s.append(rect(118, 456, 364, 48, fill="white", sw=3.8))
    for bx in range(138, 474, 24):
        s.append(line(bx, 460, bx, 502, sw=2.2))
    # Blooming flower puffs spilling over balcony railing!
    for fx in (168, 256, 344, 432):
        cloud_puff(s, fx, 454, 68, 28, sw=2.4)
    # Shuttered Alpine timber windows & arched cozy front doorway!
    for wx in (176, 376):
        s.append(rect(wx, 386, 48, 48, fill="white", sw=3.0))
        s.append(rect(wx - 18, 386, 18, 48, fill="white", sw=2.4))
        s.append(rect(wx + 48, 386, 18, 48, fill="white", sw=2.4))
    s.append(poly(_arch_poly(300, 616, 64, 58, arch_r=32), fill="white", sw=3.6))
    for wx in (172, 386):
        s.append(rect(wx, 528, 44, 44, fill="white", sw=2.8))
    # Alpine pines framing both sides of chalet!
    _pine_tree(s, 86, 646, h=118, w=58)
    _pine_tree(s, 514, 646, h=118, w=58)
    return s


def draw_72_greek_island_cliffside_villa():
    """Sun-drenched Mediterranean Amalfi/Greek terraced cliffside villa with arched loggia, lemon pots & sea boats!"""
    s = page_frame("arch")
    _sun_with_rays(s, 444, 162, r=34, rays=10)
    # Sparkling Mediterranean sea & sailboat in lower left!
    s.append(poly([(50, 544), (550, 544), (550, 744), (50, 744)], fill="white", sw=3.6))
    _sailboat(s, 134, 654, scale=0.88)
    # Terraced sunlit rocky cliff ascending on RIGHT!
    s.append(poly([(196, 744), (244, 536), (550, 536), (550, 744)], fill="white", sw=4.0))
    # Multi-level whitewashed Mediterranean cliffside villa cubes!
    s.append(rect(244, 376, 266, 162, fill="white", sw=4.0))
    s.append(rect(316, 266, 184, 112, fill="white", sw=3.8))
    # Terracotta tiled Mediterranean roof eaves!
    s.append(poly([(302, 266), (408, 212), (514, 266)], fill="white", sw=4.0))
    # Iconic triple arched coastal veranda loggia overlooking the sea!
    for ax in (296, 376, 456):
        s.append(poly(_arch_poly(ax, 528, 56, 66, arch_r=28), fill="white", sw=3.2))
    # Arched shuttered upper windows & potted lemon tree on terrace!
    for wx in (356, 444):
        s.append(poly(_arch_poly(wx, 356, 36, 34, arch_r=18), fill="white", sw=2.8))
    # Potted coastal lemon tree on lower terrace & winding stone cliff stairs!
    s.append(poly([(256, 536), (264, 504), (296, 504), (304, 536)], fill="white", sw=2.6))
    cloud_puff(s, 280, 474, 56, 48, sw=2.6)
    for k in range(5):
        s.append(rect(264 + k * 28, 566 + k * 34, 108, 28, fill="white", sw=3.0))
    return s


def draw_73_traditional_japanese_minka():
    """Shirakawa-go steep A-frame thatched Japanese Gassho-zukuri farmhouse beside bamboo & stepping stones!"""
    s = page_frame("double")
    s.append(oval(446, 148, 42, 42, fill="white", sw=3.2))
    cloud_puff(s, 148, 152, 114, 38, sw=2.4)
    # Mountain foothills behind village
    s.append(poly([(50, 466), (176, 356), (376, 424), (550, 344), (550, 744), (50, 744)], fill="white", sw=3.0))
    # Peaceful village yard & stepping-stone footpath!
    s.append(poly([(50, 608), (550, 608), (550, 744), (50, 744)], fill="white", sw=3.6))
    for sx, sy in ((284, 636), (318, 666), (276, 698), (312, 724)):
        s.append(oval(sx, sy, 26, 12, fill="white", sw=2.6))
    # Wooden ground-floor Shoji screen house base!
    s.append(rect(134, 466, 332, 144, fill="white", sw=4.0))
    # Iconic sliding Japanese Shoji lattice doors!
    for dx in range(156, 444, 48):
        s.append(rect(dx, 496, 42, 114, fill="white", sw=2.8))
        s.append(line(dx + 21, 498, dx + 21, 608, sw=1.8))
        for hy in (526, 556, 584):
            s.append(line(dx + 2, hy, dx + 40, hy, sw=1.8))
    # ICONIC GIGANTIC STEEP THATCHED "PRAYING HANDS" (GASSHO) TRIANGULAR ROOF!
    s.append(poly([(86, 486), (266, 174), (334, 174), (514, 486)], fill="white", sw=4.4))
    # Recessed wooden triangular gable attic window wall inside the thick thatch!
    s.append(poly([(164, 466), (300, 236), (436, 466)], fill="white", sw=3.8))
    # Attic wooden lattice windows & timber cross-beams!
    s.append(line(204, 396, 396, 396, sw=3.2))
    s.append(line(244, 326, 356, 326, sw=3.0))
    for wx in (236, 286, 336):
        s.append(rect(wx, 408, 30, 44, fill="white", sw=2.6))
    s.append(rect(282, 338, 36, 44, fill="white", sw=2.6))
    # Traditional Japanese stone garden lantern & pine tree!
    _pine_tree(s, 96, 636, h=112, w=58)
    _pine_tree(s, 504, 636, h=112, w=58)
    return s


def draw_74_english_storybook_cottage():
    """Storybook English countryside cottage with puffy curved thatched roof, stone chimney, picket fence & rose arch!"""
    s = page_frame("double")
    _sun_with_rays(s, 138, 142, r=34, rays=8)
    cloud_puff(s, 446, 148, 114, 38, sw=2.4)
    # Lush cottage garden lawn & winding flagstone walk!
    s.append(poly([(50, 586), (550, 586), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(poly([(256, 598), (344, 598), (376, 744), (224, 744)], fill="white", sw=3.2))
    # Tall brick chimney with cozy smoke puffs rising right through the thatch!
    s.append(rect(396, 206, 46, 146, fill="white", sw=3.8))
    cloud_puff(s, 434, 166, 68, 32, sw=2.4)
    # Half-timbered cream cottage walls!
    s.append(rect(126, 404, 348, 194, fill="white", sw=4.2))
    # Exposed Tudor timber framing beams!
    for vx in (186, 246, 354, 414):
        s.append(line(vx, 408, vx, 596, sw=2.6))
    # ICONIC THICK CURVED SCALLOPED ENGLISH THATCHED ROOF with eyebrow dormer windows!
    thatch = [
        (86, 424), (134, 286), (224, 244), (376, 244), (466, 286), (514, 424),
        (456, 434), (412, 404), (356, 434), (300, 396), (244, 434), (188, 404), (144, 434),
    ]
    s.append(poly(thatch, fill="white", sw=4.2))
    # Cute arched thatched dormer window tucked under roof curve!
    s.append(poly(_arch_poly(300, 386, 62, 34, arch_r=31), fill="white", sw=3.2))
    s.append(line(300, 324, 300, 386, sw=2.0))
    s.append(line(270, 358, 330, 358, sw=2.0))
    # Arched storybook oak front door & diamond-pane cottage windows!
    s.append(poly(_arch_poly(300, 598, 66, 62, arch_r=33), fill="white", sw=3.8))
    for wx in (152, 398):
        s.append(rect(wx, 466, 52, 56, fill="white", sw=3.0))
        s.append(line(wx + 26, 466, wx + 26, 522, sw=2.0))
        s.append(line(wx, 494, wx + 52, 494, sw=2.0))
    # White garden picket fence flanking cottage garden!
    for fx in (76, 108, 140, 172, 428, 460, 492, 524):
        s.append(poly([(fx - 10, 686), (fx - 10, 616), (fx, 602), (fx + 10, 616), (fx + 10, 686)], fill="white", sw=2.6))
    return s


def draw_75_moroccan_courtyard_riad():
    """Ornate Moroccan Courtyard Riad with tiled central plunge pool, carved horseshoe balconies & hanging brass lantern!"""
    s = page_frame("arch")
    # Open sunlit sky courtyard frame with tiled gallery balconies wrapping all sides!
    s.append(rect(66, 198, 468, 396, fill="white", sw=4.0))
    # Courtyard marble floor & iconic central turquoise plunge pool!
    s.append(poly([(50, 586), (550, 586), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(poly([(168, 626), (432, 626), (468, 724), (132, 724)], fill="white", sw=3.8))
    for ry in (656, 692):
        s.append(line(204, ry, 396, ry, sw=2.2))
    # Upper floor carved Moroccan gallery with 3 horseshoe balcony arches!
    s.append(line(66, 386, 534, 386, sw=3.6))
    for ax in (152, 300, 448):
        s.append(poly(_arch_poly(ax, 386, 98, 76, arch_r=52, steps=14), fill="white", sw=3.4))
        # Carved wooden Mashrabiya lattice balustrade!
        s.append(rect(ax - 48, 344, 96, 42, fill="white", sw=2.8))
        for lx in range(ax - 32, ax + 40, 22):
            s.append(line(lx, 346, lx, 384, sw=1.8))
    # Ground floor grand central Moroccan keyhole salon portal & flanking arched alcoves!
    s.append(poly(_pointed_arch_poly(300, 586, 128, 96, 66), fill="white", sw=4.0))
    for ax in (144, 456):
        s.append(poly(_pointed_arch_poly(ax, 586, 76, 86, 44), fill="white", sw=3.4))
    # Iconic ornate pierced Moroccan brass lantern suspended gracefully in center of grand arch!
    s.append(line(300, 424, 300, 468, sw=2.8))
    s.append(poly([(300, 468), (324, 496), (316, 534), (300, 552), (284, 534), (276, 496)], fill="white", sw=3.2))
    # Lush potted courtyard orange trees flanking plunge pool!
    for ox in (98, 502):
        s.append(poly([(ox - 18, 696), (ox - 24, 654), (ox + 24, 654), (ox + 18, 696)], fill="white", sw=2.8))
        cloud_puff(s, ox, 616, 66, 68, sw=2.8)
    return s


PART_2A_ITEMS = [
    ("London Tower Bascule Bridge", "Bridges & Towers", draw_51_london_tower_bascule_bridge),
    ("Venetian Rialto Stone Bridge", "Bridges & Towers", draw_52_venetian_rialto_stone_bridge),
    ("Japanese Garden Drum Bridge", "Bridges & Towers", draw_53_japanese_garden_drum_bridge),
    ("Highland Steam Viaduct", "Bridges & Towers", draw_54_highland_stone_viaduct),
    ("Cape Hatteras Spiral Lighthouse", "Bridges & Towers", draw_55_striped_coastal_lighthouse),
    ("Venetian St. Mark's Campanile", "Bridges & Towers", draw_56_venetian_bell_campanile),
    ("Royal Gorge Canyon Crossing", "Bridges & Towers", draw_57_canyon_suspension_crossing),
    ("Tokyo Skytree Lattice Spire", "Bridges & Towers", draw_58_tokyo_skytree_lattice_spire),
    ("Desert Oasis Mudbrick Watchtower", "Bridges & Towers", draw_59_desert_oasis_watchtower),
    ("Harbor Cable-Stayed Bridge", "Bridges & Towers", draw_60_harbor_cable_stayed_bridge),
    ("St. Basil Colorful Onion Domes", "Domes & Cathedrals", draw_61_st_basil_colorful_domes),
    ("Istanbul Blue Mosque Minarets", "Domes & Cathedrals", draw_62_grand_six_minaret_mosque),
    ("Notre-Dame Gothic Twin Towers", "Domes & Cathedrals", draw_63_gothic_rose_window_abbey),
    ("Delhi White Lotus Temple", "Domes & Cathedrals", draw_64_delhi_white_lotus_temple),
    ("Kathmandu Swayambhu Stupa", "Domes & Cathedrals", draw_65_peaceful_mountain_stupa),
    ("Alpine Hillside Timber Chapel", "Domes & Cathedrals", draw_66_hillside_stained_glass_chapel),
    ("Bhutan Tiger's Nest Monastery", "Domes & Cathedrals", draw_67_himalayan_cliff_monastery),
    ("Amritsar Golden Pool Sanctuary", "Domes & Cathedrals", draw_68_golden_pool_sanctuary),
    ("Octagonal Dome of the Rock", "Domes & Cathedrals", draw_69_octagonal_golden_dome),
    ("Norwegian Viking Stave Church", "Domes & Cathedrals", draw_70_nordic_timber_stave_church),
    ("Swiss Alpine Timber Chalet", "Cozy World Houses", draw_71_swiss_alpine_timber_chalet),
    ("Mediterranean Cliffside Villa", "Cozy World Houses", draw_72_greek_island_cliffside_villa),
    ("Traditional Japanese Minka", "Cozy World Houses", draw_73_traditional_japanese_minka),
    ("English Thatched Rose Cottage", "Cozy World Houses", draw_74_english_storybook_cottage),
    ("Moroccan Courtyard Riad", "Cozy World Houses", draw_75_moroccan_courtyard_riad),
]

assert len(PART_2A_ITEMS) == 25
