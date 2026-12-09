#!/usr/bin/env python3
"""
Hard Bundle 16: Intricate Mandalas 2 — Master Collection
PART 2B (Drawings 76–100 of 100):
  - 76–80: Ocean Shells & Wave Wheels (Next 5)
  - 81–90: Architectural Domes & Folk Art Tiles
  - 91–100: Kaleidoscope Crystal Crowns

Every drawing has a unique macro-silhouette, crisp enclosed flood-fillable regions,
and strictly stays inside the inner frame margins (x=44..556, y=44..756).
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
    arc,
    catmull_open,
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
from bundle16_part1a import lotus_petal_curved, mandala_frame, petal_poly, pointed_arch_pts, pt


# =============================================================================
# 76–80: OCEAN SHELLS & WAVE WHEELS (PART 2B)
# =============================================================================

def draw_76_giant_scallop_pearl_fan():
    """76. Giant Scallop Pearl Fan — deeply ribbed Botticelli scallop shell cradling a radiant pearl."""
    s = []
    mandala_frame(s, 1)
    cx, hinge_y = 300, 616

    # Winged Scallop Hinge Ears & Carved Ocean Wave Base Beneath Shell (y=584..718)!
    s.append(poly([(164, 624), (196, 566), (404, 566), (436, 624), (396, 668), (204, 668)], fill="white", sw=4.0))
    for wy in (684, 714):
        s.extend(open_curve([(68, wy), (176, wy - 16), (300, wy + 14), (424, wy - 16), (532, wy)], sw=3.0, steps=5))

    # MONUMENTAL 9-RIBBED FLUTED GIANT SCALLOP SHELL FANNING WIDE UPWARD (y=114..616)!
    # 9 individual bold arched fluted ribs fanning across -160..-20 degrees!
    for k in range(9):
        ang = -160 + k * 17.5
        r_len = 468 if k == 4 else (452 if k in (3, 5) else (418 if k in (2, 6) else (364 if k in (1, 7) else 296)))
        # Keep strictly inside y>=92, x=60..540
        r_len = min(r_len, 462 if k == 4 else 432)
        p_l = pt(cx, hinge_y, r_len * 0.88, ang - 8.2)
        p_tip = pt(cx, hinge_y, r_len, ang)
        p_r = pt(cx, hinge_y, r_len * 0.88, ang + 8.2)
        p_base_r = pt(cx, hinge_y, 44, ang + 8)
        p_base_l = pt(cx, hinge_y, 44, ang - 8)
        # Clamp x/y safely inside frame
        pts_rib = [(max(56, min(544, x)), max(74, min(726, y))) for (x, y) in (p_base_l, p_l, p_tip, p_r, p_base_r)]
        s.append(poly(pts_rib, fill="white", sw=3.6))
        # Inner fluted highlight groove down each rib
        tip_in = pt(cx, hinge_y, r_len * 0.82, ang)
        base_in = pt(cx, hinge_y, 76, ang)
        s.append(line(base_in[0], base_in[1], max(64, min(536, tip_in[0])), max(92, min(710, tip_in[1])), sw=2.0))

    # Radiant Giant Ocean Pearl Orb & Shimmering Halo Resting in Scallop Basin (300, 412)!
    s.append(oval(cx, 416, 86, 86, fill="white", sw=4.2))
    s.append(oval(cx, 416, 62, 62, fill="white", sw=2.6))
    s.append(oval(cx - 22, 394, 16, 16, fill="white", sw=2.2))  # Pearl luster specular dot
    # Hinge jewel node
    s.append(oval(cx, hinge_y, 44, 34, fill="white", sw=3.8))
    return s


def draw_77_sand_dollar_five_star():
    """77. Sand Dollar Five-Petal Star — circular sea-dollar skeleton with 5 pierced keyhole slots."""
    s = []
    mandala_frame(s, 2)
    cx, cy = 300, 400

    # Slightly Pentagonal Scalloped Natural Sand-Dollar Disc Silhouette (r=236)!
    s.append(oval(cx, cy, 236, 236, fill="white", sw=4.4))
    s.append(oval(cx, cy, 214, 214, fill="white", sw=2.6))

    # FIVE SIGNATURE PIERCED LUNULE KEYHOLE SLOTS Along Outer Perimeter!
    for k in range(5):
        ang = k * 72 - 54
        lx, ly = pt(cx, cy, 174, ang)
        s.append(rot_oval(lx, ly, 36, 13, ang, fill="white", sw=3.2))

    # FIVE LARGE NATURAL PETALOID DOVE-PETALS RADIATING FROM CENTER!
    for k in range(5):
        ang = k * 72 - 90
        s.append(lotus_petal_curved(cx, cy, 28, 178, ang, 19, fill="white", sw=3.6))
        # Fine respiratory pore bands lining inside of each sand-dollar petal!
        for r_p in (66, 94, 122, 148):
            s.append(line(*pt(cx, cy, r_p, ang - 8), *pt(cx, cy, r_p, ang + 8), sw=2.2))

    # Paired Diverging Ambulacral Bead Tracks Between Every Pair of Petals!
    for k in range(5):
        ang = k * 72 - 54
        for r_b, sz in ((68, 9), (102, 11), (132, 9)):
            for off in (-11, 11):
                bx, by = pt(cx, cy, r_b, ang + off)
                s.append(oval(bx, by, sz, sz, fill="white", sw=2.2))

    # Central Five-Point Star Mouth Core
    s.append(poly(star_pts(cx, cy, 38, 18, 5, -90), fill="white", sw=3.2))
    s.append(oval(cx, cy, 14, 14, fill="white", sw=2.4))

    # Top & Bottom Tide-Pool Sea-Urchin Accent Beads
    for ty in (104, 696):
        s.append(oval(cx, ty, 24, 24, fill="white", sw=3.0))
        for side in (-1, 1):
            s.append(oval(cx + side * 66, ty, 16, 16, fill="white", sw=2.4))
            s.append(oval(cx + side * 124, ty, 12, 12, fill="white", sw=2.2))
    return s


def draw_78_octopus_tentacle_wheel():
    """78. Octopus Tentacle Spiral Wheel — 8 symmetrical curling suction-cup arms around octopus crown."""
    s = []
    mandala_frame(s, 0)
    cx, cy = 300, 400

    # EIGHT SYMMETRICAL CURLING OCTOPUS TENTACLES SWIRLING OUTWARD LIKE A PINWHEEL!
    for k in range(8):
        ang = k * 45
        ctrl = [
            pt(cx, cy, 62, ang),
            pt(cx, cy, 134, ang + 8),
            pt(cx, cy, 198, ang + 22),
            pt(cx, cy, 224, ang + 40),
            pt(cx, cy, 194, ang + 52),
        ]
        s.append(ribbon(ctrl, [22, 18, 14, 10, 5], fill="white", sw=3.6))
        # Row of round suction-cup discs lining the inner curl of each tentacle!
        for r_s, off_a, sr in ((108, 14, 10), (146, 22, 9), (182, 32, 8), (206, 42, 7)):
            sx, sy = pt(cx, cy, r_s, ang + off_a)
            s.append(oval(sx, sy, sr, sr, fill="white", sw=2.2))

    # Central Ornate Bulbous Crowned Octopus Mantle Head Viewed Top-Down!
    s.append(oval(cx, cy, 88, 88, fill="white", sw=4.2))
    s.append(oval(cx, cy, 64, 64, fill="white", sw=2.8))
    # 8 radial octopus crown markings
    for k in range(8):
        s.append(petal_poly(cx, cy, 22, 62, k * 45 + 22.5, 14, bulge=0.55, fill="white", sw=2.4))
    s.append(oval(cx, cy, 24, 24, fill="white", sw=2.8))

    # Floating Ocean Bubbles in the 4 Corners
    for bx, by, br in ((96, 114, 20), (504, 114, 20), (96, 686, 20), (504, 686, 20)):
        s.append(oval(bx, by, br, br, fill="white", sw=2.8))
        s.append(oval(bx + (28 if bx < 300 else -28), by + (28 if by < 400 else -28), 11, 11, fill="white", sw=2.2))
    return s


def draw_79_jellyfish_bell_lace():
    """79. Jellyfish Bell Lace Pendant — floating pelagic jellyfish dome & 7 scalloped ribbon tentacles."""
    s = []
    mandala_frame(s, 3)
    cx = 300

    # Seven Long Undulating Scalloped Pelagic Ribbon Tentacles Draping Vertically Downward (y=326..726)!
    tentacles = [
        (124, 646, -24, 14),
        (182, 694, 22, 16),
        (242, 718, -20, 18),
        (300, 726, 24, 20),
        (358, 718, -20, 18),
        (418, 694, 22, 16),
        (476, 646, -24, 14),
    ]
    for tx, y_end, wave_amp, w_top in tentacles:
        ctrl = [
            (tx, 336),
            (tx + wave_amp, 434),
            (tx - wave_amp, 544),
            (tx + wave_amp * 0.6, y_end - 44),
            (tx, y_end),
        ]
        s.append(ribbon(ctrl, [w_top, w_top * 0.85, w_top * 0.72, w_top * 0.5, 4], fill="white", sw=3.0))
        # Center spine vein inside central 3 lacy oral arms
        if abs(tx - 300) <= 65:
            s.extend(open_curve(ctrl, sw=1.8, steps=4))

    # MONUMENTAL DOMED JELLYFISH BELL FILLED WITH SACRED MANDALA LACE (y=76..352)!
    bell_top = [pt(cx, 314, 226, ang) for ang in range(180, 361, 10)]
    bell_base = []
    for k in range(9):
        bx = 526 - k * (452.0 / 8.0)
        bell_base.append((bx, 336 if k % 2 == 0 else 314))
    s.append(poly(bell_top + bell_base, fill="white", sw=4.4))

    # Intricate Scalloped Lace Arcs & Hanging Drop Jewels Inside the Jellyfish Umbrella Bell!
    for r_arc in (184, 134, 84):
        pts_a = [pt(cx, 314, r_arc, ang) for ang in range(192, 349, 12)]
        s.extend(open_curve(pts_a, sw=2.8, steps=3))
    for ang in range(202, 340, 22):
        s.append(line(*pt(cx, 314, 84, ang), *pt(cx, 314, 224, ang), sw=2.4))
        jx, jy = pt(cx, 314, 158, ang + 11)
        if 86 <= jx <= 514 and 98 <= jy <= 300:
            s.append(oval(jx, jy, 14, 14, fill="white", sw=2.2))

    # Four Central Horseshoe Jellyfish Gonad Rosettes Inside Bell Core!
    for gx, gy in ((246, 266), (354, 266), (300, 232)):
        s.append(oval(gx, gy, 24, 24, fill="white", sw=2.8))
        s.append(oval(gx, gy, 10, 10, fill="white", sw=2.0))
    return s


def draw_80_anchor_mariner_wheel():
    """80. Anchor & Rope Mariner Wheel — ship's helm wheel crossed with fluked admiralty anchor."""
    s = []
    mandala_frame(s, 1)
    cx, cy = 300, 386

    # Classic 8-Spoke Wooden Ship's Helm Wheel With Turned Belaying-Pin Handles!
    for k in range(8):
        ang = k * 45
        # Turned handle protruding outside wheel rim (r=182..236)
        s.append(ribbon([pt(cx, cy, 48, ang), pt(cx, cy, 236, ang)], [12, 8], fill="white", sw=3.2))
        hx, hy = pt(cx, cy, 226, ang)
        s.append(oval(hx, hy, 14, 14, fill="white", sw=2.8))
    # Heavy Double Wooden Ship's Wheel Rim (Braided Rope Texture!)
    s.append(oval(cx, cy, 184, 184, fill="white", sw=4.2))
    s.append(oval(cx, cy, 148, 148, fill="white", sw=3.4))
    for k in range(24):
        s.append(line(*pt(cx, cy, 148, k * 15), *pt(cx, cy, 184, k * 15 + 6), sw=2.2))
    # Re-draw inner spokes clearly inside wheel rim
    for k in range(8):
        ang = k * 45
        s.append(ribbon([pt(cx, cy, 46, ang), pt(cx, cy, 148, ang)], [11, 9], fill="white", sw=2.8))

    # MONUMENTAL ADMIRALTY FLUKED IRON ANCHOR OVERLAID VERTICALLY ACROSS HELM WHEEL (y=86..724)!
    # Top anchor shackle ring (cy=124)
    s.append(oval(cx, 122, 42, 42, fill="white", sw=4.0))
    s.append(oval(cx, 122, 20, 20, fill="white", sw=3.0))
    # Horizontal wooden anchor stock crossbar (y=194..228)
    s.append(rrect(164, 194, 272, 34, 10, fill="white", sw=3.8))
    s.append(oval(164, 211, 18, 18, fill="white", sw=3.0))
    s.append(oval(436, 211, 18, 18, fill="white", sw=3.0))
    # Heavy vertical anchor shank shaft
    s.append(rrect(282, 162, 36, 496, 8, fill="white", sw=4.2))
    # Sweeping curved fluked anchor crown & twin barbed spearhead flukes at bottom!
    fluke_out = [pt(cx, 496, 198, ang) for ang in range(24, 157, 12)]
    fluke_in = [pt(cx, 488, 152, ang) for ang in range(154, 25, -12)]
    s.append(poly(fluke_out + fluke_in, fill="white", sw=4.2))
    for side in (-1, 1):
        fx, fy = pt(cx, 496, 178, 90 - side * 66)
        s.append(poly([(fx, fy - 42), (fx + side * 36, fy + 16), (fx - side * 18, fy + 24)], fill="white", sw=3.6))
    # Central Brass Helm Boss Hub
    s.append(oval(cx, cy, 52, 52, fill="white", sw=4.0))
    s.append(poly(star_pts(cx, cy, 38, 18, 8, 0), fill="white", sw=2.6))
    return s


# =============================================================================
# 81–90: ARCHITECTURAL DOMES & FOLK ART TILES
# =============================================================================

def draw_81_byzantine_hagia_sophia_dome():
    """81. Byzantine Hagia Sophia Dome — monumental stepped basilica dome & arched colonnade facade."""
    s = []
    mandala_frame(s, 0)
    cx = 300

    # Grand Stepped Marble Basilica Plinth & Ground Terrace (y=684..728)
    s.append(rrect(62, 682, 476, 44, 6, fill="white", sw=4.0))

    # MAIN MONUMENTAL RIBBED BYZANTINE CENTRAL DOME & CRESCENT-STAR FINIAL (y=76..314)!
    s.append(line(cx, 66, cx, 136, sw=3.6))
    s.append(oval(cx, 88, 16, 16, fill="white", sw=2.8))
    dome_pts = [pt(cx, 314, 182, ang) for ang in range(180, 361, 10)]
    s.append(poly(dome_pts, fill="white", sw=4.4))
    # 9 Curved Dome Meridian Ribs & 11 Clerestory Drum Windows Around Dome Base!
    for rx in (44, 92, 138):
        s.append(arc(cx, 314, rx, 182, 180, 180, sw=2.6))
    s.append(rrect(108, 314, 384, 58, 4, fill="white", sw=3.8))
    for wx in range(126, 480, 42):
        s.append(rrect(wx, 326, 24, 34, 10, fill="white", sw=2.4))

    # Twin Cascading Byzantine Half-Domes (Exedrae) Flanking Central Great Arch!
    for side in (-1, 1):
        hx = cx + side * 168
        h_pts = [pt(hx, 496, 78, ang) for ang in range(180, 361, 15)]
        s.append(poly(h_pts, fill="white", sw=3.8))
        s.append(rrect(hx - 76, 496, 152, 186, 4, fill="white", sw=3.8))
        for ax in (hx - 36, hx + 36):
            s.append(poly(pointed_arch_pts(ax, 682, 26, 584, 534), fill="white", sw=2.8))

    # Great Central Byzantine Tympanum Arch & Imperial Triple Portal Doors (x=186..414, y=372..682)!
    s.append(rrect(176, 372, 248, 310, 4, fill="white", sw=4.0))
    # Giant semicircular tympanum mosaic window with 5 arched lights
    s.append(poly([pt(cx, 514, 110, ang) for ang in range(180, 361, 12)], fill="white", sw=3.6))
    for wx in (224, 262, 300, 338, 376):
        s.append(rrect(wx - 11, 456, 22, 48, 10, fill="white", sw=2.4))
    # Imperial Golden Entrance Doorway + Flanking Marble Columns
    s.append(poly(pointed_arch_pts(cx, 682, 54, 594, 538), fill="white", sw=3.6))
    s.append(line(cx, 544, cx, 682, sw=2.6))
    return s


def draw_82_art_deco_chrysler_sunburst():
    """82. Art Deco Chrysler Sunburst — 1920s terraced skyscraper chevron arches & geometric fan beams."""
    s = []
    mandala_frame(s, 1)
    cx = 300

    # Dramatic Radiating 1920s Art Deco Skyscraper Spotlight Beams Filling Upper Sky (y=68..412)!
    for k in range(11):
        ang = -170 + k * 16
        p_out = pt(cx, 444, 344, ang)
        s.append(line(cx, 444, max(52, min(548, p_out[0])), max(66, min(726, p_out[1])), sw=2.6))

    # ICONIC 5-TIER STEPPED ART DECO CHRYSLER BUILDING CROWN ARCHES RISING FROM BOTTOM TO SPIRE!
    tiers = [
        (694, 232, 236, 7),
        (614, 198, 208, 7),
        (534, 164, 180, 5),
        (454, 130, 152, 5),
        (374, 96, 124, 3),
    ]
    # Towering needle spire reaching y=68!
    s.append(poly([(cx, 66), (cx + 24, 268), (cx - 24, 268)], fill="white", sw=4.0))
    s.append(line(cx, 66, cx, 268, sw=2.4))

    for ty, rx, ry, n_wins in tiers:
        # Outer semicircular Art Deco metallic arch shell
        pts_arch = [(cx - rx, 724)] + [pt(cx, ty, rx, ang) for ang in range(180, 361, 10)] + [(cx + rx, 724)]
        # Keep top arch height cleanly bounded by ty - rx >= 180
        s.append(poly(pts_arch, fill="white", sw=4.0))
        # Iconic radiating triangular Chrysler sunburst dormer windows along each steel arch!
        for j in range(n_wins):
            frac = (j + 0.5) / float(n_wins)
            ang = 196 + frac * 148
            p1 = pt(cx, ty, rx * 0.66, ang - 7)
            p2 = pt(cx, ty, rx * 0.90, ang)
            p3 = pt(cx, ty, rx * 0.66, ang + 7)
            s.append(poly([p1, p2, p3], fill="white", sw=2.6))

    # Art Deco Stepped Ziggurat Skyscraper Entrance Lobby at Base (y=614..726)!
    s.append(rrect(152, 624, 296, 102, 4, fill="white", sw=4.0))
    s.append(rrect(206, 646, 188, 80, 4, fill="white", sw=3.2))
    s.append(rrect(256, 668, 88, 58, 4, fill="white", sw=3.0))
    s.append(line(cx, 668, cx, 726, sw=2.4))
    return s


def draw_83_aztec_sun_stone_calendar():
    """83. Aztec Sun-Stone Calendar — circular Mesoamerican stepped-fret calendar & Ollin movement blocks."""
    s = []
    mandala_frame(s, 0)
    cx, cy = 300, 400

    # Concentric Carved Basalt Calendar Rings (Outer Day-Glyph Ring + Ray Ring + Inner Core)!
    s.append(oval(cx, cy, 240, 240, fill="white", sw=4.4))
    s.append(oval(cx, cy, 206, 206, fill="white", sw=3.4))
    s.append(oval(cx, cy, 166, 166, fill="white", sw=3.4))

    # 20 Traditional Mesoamerican Calendar Day-Sign Blocks Around Outer Ring!
    for k in range(20):
        ang = k * 18
        s.append(line(*pt(cx, cy, 206, ang), *pt(cx, cy, 240, ang), sw=2.6))
        mx, my = pt(cx, cy, 223, ang + 9)
        s.append(rrect(mx - 7, my - 7, 14, 14, 2, fill="white", sw=2.0))

    # 8 Prominent Stepped Aztec Pyramid Sun-Ray Pointer Triangles Crossing Middle Ring!
    for k in range(8):
        ang = k * 45
        r_tip = 236 if k % 2 == 0 else 202
        p1 = pt(cx, cy, 152, ang - 13)
        p2 = pt(cx, cy, r_tip, ang)
        p3 = pt(cx, cy, 152, ang + 13)
        s.append(poly([p1, p2, p3], fill="white", sw=3.2))
        s.append(oval(*pt(cx, cy, 178, ang), 8, 8, fill="white", sw=2.2))

    # FOUR ICONIC DIAGONAL RECTANGULAR "OLLIN" (4-MOVEMENT) CALENDAR BLOCKS AROUND CENTER!
    for k in range(4):
        ang = k * 90 + 45
        ox, oy = pt(cx, cy, 112, ang)
        s.append(poly(reg_poly(ox, oy, 42, 4, ang), fill="white", sw=3.4))
        s.append(poly(reg_poly(ox, oy, 22, 4, ang), fill="white", sw=2.4))

    # Central Carved Solar Deity Tonatiuh Medallion Disc
    s.append(oval(cx, cy, 74, 74, fill="white", sw=4.0))
    s.append(rrect(cx - 28, cy - 22, 56, 44, 8, fill="white", sw=3.0))
    s.append(oval(cx - 14, cy - 6, 8, 8, fill="white", sw=2.2))
    s.append(oval(cx + 14, cy - 6, 8, 8, fill="white", sw=2.2))
    s.append(poly([(cx - 12, cy + 12), (cx + 12, cy + 12), (cx, cy + 36)], fill="white", sw=2.6))  # Flint tongue!

    # Top & Bottom Stepped Mesoamerican Greca Fret Bars
    for gy in (104, 696):
        s.append(rrect(126, gy - 22, 348, 44, 4, fill="white", sw=3.4))
        for gx in range(158, 456, 56):
            s.append(rrect(gx, gy - 12, 34, 24, 2, fill="white", sw=2.2))
    return s


def draw_84_dutch_delft_porcelain_plate():
    """84. Dutch Delft Porcelain Plate — 12-lobe scalloped charger plate with windmill & tulips."""
    s = []
    mandala_frame(s, 2)
    cx, cy = 300, 400

    # Iconic 12-Lobe Scalloped Dutch Delftware Porcelain Charger Rim (r=238)!
    for k in range(12):
        lx, ly = pt(cx, cy, 198, k * 30)
        s.append(oval(lx, ly, 44, 44, fill="white", sw=3.8))
    s.append(oval(cx, cy, 214, 214, fill="white", sw=3.6))
    s.append(oval(cx, cy, 162, 162, fill="white", sw=3.4))

    # Twelve Alternating Tulip & Scroll Cartouches Around Wide Porcelain Rim!
    for k in range(12):
        ang = k * 30
        s.append(line(*pt(cx, cy, 162, ang + 15), *pt(cx, cy, 214, ang + 15), sw=2.2))
        if k % 2 == 0:
            s.append(lotus_petal_curved(cx, cy, 168, 210, ang, 10, fill="white", sw=2.4))
        else:
            mx, my = pt(cx, cy, 188, ang)
            s.append(oval(mx, my, 14, 14, fill="white", sw=2.2))

    # CLASSIC CENTRAL DUTCH WINDMILL & TULIP CANAL SCENE INSIDE PORCELAIN PLATE!
    # Canal water waves at bottom of circular scene (y=486..534)
    s.append(line(164, 488, 436, 488, sw=3.0))
    s.extend(open_curve([(186, 514), (242, 504), (300, 520), (358, 504), (414, 514)], sw=2.4, steps=4))
    # Tapered octagonal Dutch smock windmill tower + arched doorway!
    s.append(poly([(256, 488), (272, 344), (328, 344), (344, 488)], fill="white", sw=3.6))
    s.append(oval(cx, 344, 34, 28, fill="white", sw=3.4))  # Domed windmill cap
    s.append(rrect(286, 436, 28, 52, 12, fill="white", sw=2.6))
    # Four Classic Lattice Wooden Windmill Sails Set at 45-Degree X!
    for k in range(4):
        ang = k * 90 + 45
        p_end = pt(cx, 356, 114, ang)
        s.append(line(cx, 356, p_end[0], p_end[1], sw=3.4))
        # Lattice sail frame rectangle projecting to one side of each spar
        p_s1 = pt(cx, 356, 36, ang)
        p_s2 = pt(cx, 356, 110, ang)
        p_s3 = pt(p_s2[0], p_s2[1], 24, ang + 90)
        p_s4 = pt(p_s1[0], p_s1[1], 24, ang + 90)
        s.append(poly([p_s1, p_s2, p_s3, p_s4], fill="white", sw=2.4))
    s.append(oval(cx, 356, 14, 14, fill="white", sw=2.8))
    # Flanking Dutch tulips on left & right banks of canal
    for tx in (206, 394):
        s.append(line(tx, 488, tx, 446, sw=2.6))
        s.append(lotus_petal_curved(tx, 452, 4, 38, -90, 26, fill="white", sw=2.6))
    return s


def draw_85_russian_matryoshka_lace():
    """85. Russian Matryoshka Lace Silhouette — iconic nesting doll subdivided into Khokhloma floral bands."""
    s = []
    mandala_frame(s, 3)
    cx = 300

    # MONUMENTAL ICONIC RUSSIAN MATRYOSHKA NESTING DOLL HOURGLASS SILHOUETTE (y=76..724)!
    left_doll = catmull_open([
        (300, 76), (192, 96), (144, 186), (168, 286),
        (106, 396), (92, 544), (144, 678), (218, 722),
    ], 5)
    right_doll = catmull_open([
        (382, 722), (456, 678), (508, 544), (494, 396),
        (432, 286), (456, 186), (408, 96), (300, 76),
    ], 5)
    s.append(poly(left_doll + right_doll, fill="white", sw=4.6))

    # Babushka Headscarf Framing Sweet Stylized Folk-Art Doll Face (cy=212)!
    s.append(oval(cx, 206, 98, 92, fill="white", sw=3.8))
    # Parted folk-art bangs curving neatly across upper forehead well above eyes!
    s.extend(open_curve([(216, 174), (258, 172), (300, 140)], sw=3.0, steps=4))
    s.extend(open_curve([(384, 174), (342, 172), (300, 140)], sw=3.0, steps=4))
    for side in (-1, 1):
        s.append(oval(cx + side * 36, 212, 14, 16, fill="white", sw=2.8))
        s.append(oval(cx + side * 36, 212, 6, 7, fill="#111111", sw=0))
        s.append(oval(cx + side * 56, 240, 16, 11, fill="white", sw=2.2))  # Rosy cheek circle
    s.append(arc(cx, 244, 22, 16, 15, 150, sw=2.8))

    # Tied Headscarf Collar Knot Beneath Chin (y=302..346)!
    s.append(poly([(164, 314), (242, 344), (300, 312), (358, 344), (436, 314), (396, 386), (204, 386)], fill="white", sw=3.6))
    s.append(oval(cx, 336, 22, 18, fill="white", sw=3.0))

    # Ornate Scalloped Folk-Art Apron Filled With Khokhloma Rose Mandala & Berry Garlands!
    s.append(oval(cx, 534, 156, 162, fill="white", sw=3.8))
    s.append(oval(cx, 534, 132, 138, fill="white", sw=2.6))
    # Central 8-petal Russian rose blossom inside apron
    for k in range(8):
        s.append(lotus_petal_curved(cx, 534, 28, 108, k * 45, 18, fill="white", sw=3.0))
    s.append(oval(cx, 534, 32, 32, fill="white", sw=3.0))
    # Scalloped hem band across very bottom of nesting doll
    for hx in (176, 238, 300, 362, 424):
        s.append(oval(hx, 696, 22, 18, fill="white", sw=2.6))
    return s


def draw_86_japanese_kumiko_screen():
    """86. Japanese Kumiko Lattice Screen — tall shoji timber grid with Asanoha hemp-leaf panels."""
    s = []
    mandala_frame(s, 0)

    # Outer Cedar Shoji Timber Screen Frame (x=66..534, y=68..732)!
    s.append(rrect(66, 68, 468, 664, 6, fill="white", sw=4.4))
    s.append(rrect(88, 90, 424, 620, 4, fill="white", sw=3.2))

    # Horizontal Cedar Mullion Rails Dividing Screen Into 3 Traditional Kumiko Woodcraft Bands!
    s.append(rrect(88, 256, 424, 24, 2, fill="white", sw=3.4))
    s.append(rrect(88, 520, 424, 24, 2, fill="white", sw=3.4))

    # TOP & BOTTOM BANDS: Authentic Japanese ASANOHA (Hemp-Leaf) 6-Fold Star-Hexagon Lattice!
    for cy_band in (173, 627):
        for hx in (164, 300, 436):
            verts = reg_poly(hx, cy_band, 64, 6, 30)
            s.append(poly(verts, fill="white", sw=3.0))
            for v in verts:
                s.append(line(hx, cy_band, v[0], v[1], sw=2.4))
            # Inner hemp-leaf star ribs connecting mid-chords
            for k in range(6):
                p_mid = pt(hx, cy_band, 36, k * 60)
                s.append(line(hx, cy_band, p_mid[0], p_mid[1], sw=2.0))
                s.append(line(p_mid[0], p_mid[1], verts[k][0], verts[k][1], sw=2.0))
                s.append(line(p_mid[0], p_mid[1], verts[(k - 1) % 6][0], verts[(k - 1) % 6][1], sw=2.0))

    # MIDDLE GRAND BAND: Giant Circular Shoji Moon-Window Overlaid on Shoji Diamond Lattice!
    # Vertical shoji lattice bars behind circular window
    for lx in (148, 224, 376, 452):
        s.append(line(lx, 280, lx, 520, sw=2.6))
    s.append(line(88, 400, 512, 400, sw=2.6))
    # Central circular Kumiko Sakura blossom lattice inlay (r=112)
    s.append(oval(300, 400, 114, 114, fill="white", sw=4.0))
    for k in range(6):
        s.append(lotus_petal_curved(300, 400, 26, 106, k * 60, 22, fill="white", sw=2.8))
    s.append(oval(300, 400, 30, 30, fill="white", sw=3.0))
    return s


def draw_87_mexican_talavera_sun_tile():
    """87. Mexican Talavera Sun Tile — exuberant folk-art ceramic sun face in corner-scalloped Puebla tile."""
    s = []
    mandala_frame(s, 1)
    cx, cy = 300, 400

    # Authentic Puebla Talavera Corner-Notched Glazed Ceramic Wall Tile Frame!
    s.append(rrect(68, 128, 464, 544, 18, fill="white", sw=4.2))
    # Four bold corner quarter-flower ceramic fans inside tile corners!
    for qx, qy, base_ang in ((82, 142, 45), (518, 142, 135), (518, 658, 225), (82, 658, 315)):
        for off in (-32, 0, 32):
            s.append(lotus_petal_curved(qx, qy, 10, 116 if off == 0 else 92, base_ang + off, 14, fill="white", sw=2.8))

    # EXUBERANT 12-RAY ALTERNATING FLAME & SPEAR FOLK-ART TALAVERA SUNBURST!
    for k in range(12):
        ang = k * 30
        if k % 2 == 0:
            s.append(petal_poly(cx, cy, 98, 226, ang, 13, bulge=0.42, fill="white", sw=3.4))
        else:
            ctrl = [pt(cx, cy, 102, ang), pt(cx, cy, 148, ang - 8), pt(cx, cy, 188, ang + 8), pt(cx, cy, 212, ang)]
            s.append(ribbon(ctrl, [16, 13, 9, 3], fill="white", sw=3.0))

    # Smiling Folk-Art Talavera Sun Face Medallion Centered Inside Rays (r=108)!
    s.append(oval(cx, cy, 108, 108, fill="white", sw=4.2))
    s.append(oval(cx, cy, 92, 92, fill="white", sw=2.4))
    # Stylized arched folk brows, almond sun eyes, sculpted nose & serene smile!
    for side in (-1, 1):
        ex = cx + side * 38
        s.append(arc(ex, cy - 26, 26, 16, 195, 150, sw=3.0))
        s.append(oval(ex, cy - 12, 18, 11, fill="white", sw=2.8))
        s.append(oval(ex, cy - 12, 7, 7, fill="#111111", sw=0))
        # Folk-art sunburst cheek spirals
        s.append(oval(cx + side * 52, cy + 20, 16, 12, fill="white", sw=2.4))
    s.append(poly([(cx, cy - 16), (cx + 12, cy + 20), (cx - 12, cy + 20)], fill="white", sw=2.6))
    s.append(arc(cx, cy + 32, 32, 22, 15, 150, sw=3.2))
    return s


def draw_88_greek_meander_amphora():
    """88. Greek Meander Amphora Vase — classical two-handled Grecian vessel with meander bands."""
    s = []
    mandala_frame(s, 3)
    cx = 300

    # Twin Tall Sweeping S-Curved Classical Grecian Amphora Handles (Left & Right)!
    for side in (-1, 1):
        h_ctrl = [(cx + side * 72, 168), (cx + side * 198, 186), (cx + side * 218, 304), (cx + side * 144, 386)]
        s.append(ribbon(h_ctrl, [16, 18, 16, 14], fill="white", sw=4.0))

    # MONUMENTAL CLASSICAL GRECIAN AMPHORA VASE SILHOUETTE (y=96..718)!
    # Flared lip rim & stepped pedestal foot
    s.append(rrect(176, 94, 248, 32, 10, fill="white", sw=4.2))
    s.append(rrect(164, 686, 272, 36, 8, fill="white", sw=4.2))
    s.append(poly([(224, 686), (254, 616), (346, 616), (376, 686)], fill="white", sw=4.0))
    # Sweeping amphora neck + broad shoulder + graceful tapered belly!
    left_v = catmull_open([(214, 126), (224, 244), (124, 344), (132, 488), (244, 624)], 5)
    right_v = catmull_open([(356, 624), (468, 488), (476, 344), (376, 244), (386, 126)], 5)
    s.append(poly(left_v + right_v, fill="white", sw=4.4))

    # HORIZONTAL DECORATIVE GRECIAN POTTERY BANDS ACROSS THE AMPHORA BELLY!
    # 1. Neck Laurel Leaf Band (y=156..234)
    s.append(line(218, 236, 382, 236, sw=3.2))
    for lx in (252, 300, 348):
        s.append(lotus_petal_curved(lx, 232, 4, 72, -90, 18, fill="white", sw=2.6))

    # 2. Classic Geometric Greek-Key / Stepped Meander Band Across Wide Shoulder (y=324..384)!
    s.append(line(136, 324, 464, 324, sw=3.4))
    s.append(line(126, 384, 474, 384, sw=3.4))
    for mx in range(152, 456, 52):
        s.append(rrect(mx, 336, 36, 36, 2, fill="white", sw=2.6))
        s.append(rrect(mx + 10, 346, 16, 16, 2, fill="white", sw=2.0))

    # 3. Main Belly Medallion: Classical Grecian Palmette & Lyre Crest (y=384..556)!
    s.append(line(166, 556, 434, 556, sw=3.4))
    s.append(oval(cx, 470, 74, 74, fill="white", sw=3.6))
    for k in range(8):
        s.append(petal_poly(cx, 470, 20, 68, k * 45, 16, bulge=0.58, fill="white", sw=2.4))
    s.append(oval(cx, 470, 22, 22, fill="white", sw=2.6))
    for sx in (186, 414):
        s.append(poly([(sx, 436), (sx + 24, 470), (sx, 504), (sx - 24, 470)], fill="white", sw=2.6))

    # 4. Lower Radiant Acanthus Ray Band Wrapping Base of Amphora (y=556..624)
    for rx in (212, 256, 300, 344, 388):
        s.append(poly([(rx - 18, 622), (rx, 560), (rx + 18, 622)], fill="white", sw=2.4))
    return s


def draw_89_scandinavian_dala_folk_heart():
    """89. Scandinavian Dala Folk Heart — Nordic rosemaling symmetrical floral heart & curling scrolls."""
    s = []
    mandala_frame(s, 2)
    cx = 300

    # Twin Sweeping Nordic Rosemaling Acanthus C-Scrolls Cradling the Folk Heart From Below!
    for side in (-1, 1):
        s_ctrl = [
            (cx + side * 24, 656), (cx + side * 146, 696), (cx + side * 224, 608),
            (cx + side * 204, 496), (cx + side * 138, 524), (cx + side * 156, 586),
        ]
        s.append(ribbon(s_ctrl, [18, 22, 20, 16, 12, 8], fill="white", sw=3.6))
        # Upper flanking folk tulip blooms arching over heart shoulders!
        t_ctrl = [(cx + side * 168, 234), (cx + side * 218, 146), (cx + side * 156, 94)]
        s.append(ribbon(t_ctrl, [12, 10, 6], fill="white", sw=3.0))
        s.append(lotus_petal_curved(cx + side * 152, 104, 2, 58, -90 - side * 22, 24, fill="white", sw=2.8))

    # Classic Nordic Scalloped Folk-Art Hanging Heart Silhouette (y=154..614)!
    lh = catmull_open([(300, 244), (242, 152), (126, 164), (86, 274), (132, 434), (224, 544), (300, 616)], 5)
    rh = catmull_open([(300, 616), (376, 544), (468, 434), (514, 274), (474, 164), (358, 152), (300, 244)], 5)
    s.append(poly(lh + rh[1:], fill="white", sw=4.4))

    # Rich Scandinavian Rosemaling Symmetrical Folk Bouquet Inside Heart!
    s.append(oval(cx, 356, 86, 86, fill="white", sw=3.6))
    for k in range(8):
        s.append(lotus_petal_curved(cx, 356, 22, 82, k * 45, 18, fill="white", sw=2.6))
    s.append(oval(cx, 356, 26, 26, fill="white", sw=2.8))
    # Symmetrical Nordic folk teardrops in heart upper lobes & lower tip
    for side in (-1, 1):
        s.append(lotus_petal_curved(cx + side * 116, 268, 4, 72, -90 + side * 38, 24, fill="white", sw=2.8))
        s.append(oval(cx + side * 124, 344, 22, 22, fill="white", sw=2.6))
    s.append(lotus_petal_curved(cx, 456, 8, 118, 90, 22, fill="white", sw=3.0))

    # Nordic Folk Ribbon Loop & Hanging Star at Very Top (y=76..182)
    s.append(oval(cx, 118, 34, 34, fill="white", sw=3.4))
    s.append(poly(star_pts(cx, 118, 24, 10, 6, 0), fill="white", sw=2.4))
    return s


def draw_90_egyptian_lotus_pylon_gate():
    """90. Egyptian Lotus Pylon Gate — monumental battered temple gateway, winged sun lintel & obelisks."""
    s = []
    mandala_frame(s, 0)
    cx = 300

    # Wide Stepped Karnak Temple Stone Base Platform (y=676..726)
    s.append(rrect(60, 678, 480, 46, 4, fill="white", sw=4.0))

    # TWIN MONUMENTAL BATTERED EGYPTIAN PYLON TOWERS (Left & Right, y=214..678)!
    s.append(poly([(68, 678), (94, 224), (218, 224), (236, 678)], fill="white", sw=4.2))
    s.append(poly([(364, 678), (382, 224), (506, 224), (532, 678)], fill="white", sw=4.2))
    # Flared cavetto cornice caps crowning both temple pylons!
    s.append(poly([(78, 224), (66, 186), (232, 186), (222, 224)], fill="white", sw=3.8))
    s.append(poly([(378, 224), (368, 186), (534, 186), (522, 224)], fill="white", sw=3.8))

    # TWIN TALL CARVED EGYPTIAN OBELISKS RISING SKYWARD IN FRONT OF PYLONS (y=74..678)!
    for ox in (152, 448):
        s.append(poly([(ox - 24, 678), (ox - 16, 134), (ox, 74), (ox + 16, 134), (ox + 24, 678)], fill="white", sw=3.8))
        s.append(line(ox - 16, 134, ox + 16, 134, sw=2.8))
        # Stacked sacred hieroglyphic cartouche ovals down each obelisk shaft!
        for hy in (244, 344, 444, 544):
            s.append(rrect(ox - 11, hy - 28, 22, 56, 10, fill="white", sw=2.4))

    # CENTRAL GRAND WINGED SUN-DISC LINTEL & SACRED ANKH SANCTUARY DOORWAY (x=218..382)!
    s.append(rrect(212, 276, 176, 56, 4, fill="white", sw=3.8))
    # Winged Sun-Disc Emblem Spanning Lintel!
    s.append(poly([(222, 294), (300, 286), (378, 294), (362, 324), (300, 314), (238, 324)], fill="white", sw=2.8))
    s.append(oval(cx, 304, 22, 22, fill="white", sw=3.0))
    # Central Temple Sanctuary Portal Framing Sacred Papyrus-Lotus & Ankh Key!
    s.append(rrect(236, 332, 128, 346, 4, fill="white", sw=3.8))
    # Large Sacred Egyptian Ankh Symbol Framed Centered in Portal!
    s.append(oval(cx, 434, 36, 46, fill="white", sw=3.8))
    s.append(oval(cx, 434, 18, 26, fill="white", sw=2.8))
    s.append(rrect(254, 486, 92, 24, 6, fill="white", sw=3.4))
    s.append(rrect(286, 476, 28, 176, 6, fill="white", sw=3.6))
    return s


# =============================================================================
# 91–100: KALEIDOSCOPE CRYSTAL CROWNS
# =============================================================================

def draw_91_faceted_brilliant_diamond():
    """91. Faceted Brilliant-Cut Diamond — monumental top-down & profile gem-cutter's prism facets."""
    s = []
    mandala_frame(s, 3)
    cx = 300

    # Radiant Light-Refraction Star Sparkles Floating Around Giant Cut Gem!
    for sx, sy, sr in ((108, 126, 28), (492, 126, 28), (104, 626, 22), (496, 626, 22), (300, 96, 34)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.36, 4, 0), fill="white", sw=2.6))

    # MONUMENTAL ARCHITECTURAL BRILLIANT-CUT DIAMOND GEMSTONE (y=186..718, x=64..536)!
    # Outer gem silhouette: Flat Table Crown (y=186) -> Wide Girdle (y=344) -> Pointed Culet Tip (y=718)!
    s.append(poly([(154, 186), (446, 186), (536, 344), (300, 718), (64, 344)], fill="white", sw=4.6))

    # Girdle Horizon Line & Crown Table Facet Geometry!
    s.append(line(64, 344, 536, 344, sw=3.8))
    # Crown bezel & star facets (y=186..344)
    c_top = [154, 232, 300, 368, 446]
    c_mid = [118, 214, 300, 386, 482]
    s.append(poly([(154, 186), (214, 266), (300, 186), (386, 266), (446, 186)], fill="none", sw=3.0))
    s.append(poly([(64, 344), (214, 266), (300, 344), (386, 266), (536, 344)], fill="none", sw=3.0))
    for tx, mx in ((154, 154), (214, 214), (300, 300), (386, 386), (446, 446)):
        s.append(line(tx, 186 if tx in (154, 300, 446) else 266, mx, 344, sw=2.6))

    # Pavilion Deep Refraction Facets Converging Dramatically Down to Culet Point (300, 718)!
    for gx in (134, 214, 300, 386, 466):
        s.append(line(gx, 344, cx, 718, sw=3.2))
    # Mid-pavilion zigzag diamond chevron reflection lines!
    s.append(poly([(146, 474), (214, 526), (300, 466), (386, 526), (454, 474)], fill="none", sw=2.8))
    s.append(poly([(204, 566), (300, 626), (396, 566)], fill="none", sw=2.6))
    return s


def draw_92_six_point_glacial_snowflake():
    """92. Six-Point Glacial Snowflake — monumental 6-arm dendritic ice crystal with fern side branches."""
    s = []
    mandala_frame(s, 0)
    cx, cy = 300, 400

    # Six Monumental Dendritic Crystalline Ice-Arms Radiating Out to r=240!
    for k in range(6):
        ang = k * 60 - 90
        # Main tapered crystalline spear spine
        s.append(ribbon([pt(cx, cy, 46, ang), pt(cx, cy, 238, ang)], [12, 6], fill="white", sw=3.4))
        # Diamond crystal tip finial
        tx, ty = pt(cx, cy, 214, ang)
        s.append(poly([pt(cx, cy, 242, ang), pt(tx, ty, 24, ang + 90), pt(cx, cy, 186, ang), pt(tx, ty, 24, ang - 90)], fill="white", sw=3.0))
        # Two tiers of symmetric V-chevron dendritic ice crystal side-branches!
        for r_br, br_len, w_br in ((114, 72, 9), (166, 52, 7)):
            bx, by = pt(cx, cy, r_br, ang)
            for side in (-1, 1):
                b_ang = ang + side * 56
                tip_b = pt(bx, by, br_len, b_ang)
                s.append(ribbon([(bx, by), tip_b], [w_br, 4], fill="white", sw=2.8))
                s.append(poly(reg_poly(tip_b[0], tip_b[1], 10, 6, b_ang), fill="white", sw=2.2))

    # Central Faceted Hexagonal Glacial Ice Plate Core
    s.append(poly(reg_poly(cx, cy, 86, 6, -90), fill="white", sw=4.0))
    s.append(poly(reg_poly(cx, cy, 62, 6, 0), fill="white", sw=3.0))
    s.append(poly(star_pts(cx, cy, 52, 24, 6, -90), fill="white", sw=2.6))
    s.append(oval(cx, cy, 18, 18, fill="white", sw=2.4))

    # Four Corner Mini Frost Stars Filling Vertical Margins
    for sx, sy in ((114, 114), (486, 114), (114, 686), (486, 686)):
        s.append(poly(star_pts(sx, sy, 32, 12, 6, 0), fill="white", sw=2.6))
    return s


def draw_93_baroque_royal_crown():
    """93. Baroque Royal Crown Jewel — imperial sovereign velvet-ribbed crown topped with orb & cross."""
    s = []
    mandala_frame(s, 1)
    cx = 300

    # Sovereign Monde Orb & Jeweled Cross Finial Crowning Top Apex (y=72..224)!
    s.append(poly([
        (288, 72), (312, 72), (312, 102), (344, 102), (344, 126), (312, 126),
        (312, 166), (288, 166), (288, 126), (256, 126), (256, 102), (288, 102),
    ], fill="white", sw=3.6))
    s.append(oval(cx, 198, 44, 44, fill="white", sw=4.0))
    s.append(line(cx - 44, 198, cx + 44, 198, sw=3.0))
    s.append(line(cx, 154, cx, 242, sw=3.0))

    # MONUMENTAL IMPERIAL VELVET-CUSHIONED CROWN DOME & FIVE PEARL-STUDDED ARCHES (y=224..544)!
    # Outer lush twin-lobed velvet royal cap silhouette
    left_cap = catmull_open([(112, 514), (74, 386), (116, 266), (214, 228), (300, 268)], 5)
    right_cap = catmull_open([(300, 268), (386, 228), (484, 266), (526, 386), (488, 514)], 5)
    s.append(poly(left_cap + right_cap[1:], fill="white", sw=4.4))

    # Pearl-Studded Sweeping Gold Crown Ribs Sweeping From Base Circlet Up to Sovereign Orb!
    for side in (-1, 1):
        arch_c = [(cx + side * 144, 514), (cx + side * 168, 356), (cx + side * 94, 248), (cx, 238)]
        s.append(ribbon(arch_c, [14, 16, 14, 10], fill="white", sw=3.4))
        for px, py in ((cx + side * 146, 446), (cx + side * 154, 376), (cx + side * 124, 304), (cx + side * 66, 254)):
            s.append(oval(px, py, 10, 10, fill="white", sw=2.2))
    # Central vertical pearl rib
    s.append(rrect(286, 242, 28, 272, 8, fill="white", sw=3.4))
    for py in (296, 366, 436):
        s.append(oval(cx, py, 12, 12, fill="white", sw=2.4))

    # Tall Fleur-de-Lis Cresting Along Crown Rim + Heavy Bejeweled Gold Circlet Band (y=486..654)!
    for fx in (148, 224, 300, 376, 452):
        s.append(lotus_petal_curved(fx, 518, 6, 76 if fx == 300 else 62, -90, 18, fill="white", sw=3.2))
    # Wide Jeweled Circlet Band & Plush Ermine Fur Base Trim (y=514..688)!
    s.append(rrect(98, 514, 404, 108, 12, fill="white", sw=4.4))
    for jx, is_dia in ((148, False), (224, True), (300, False), (376, True), (452, False)):
        if is_dia:
            s.append(poly([(jx, 534), (jx + 28, 568), (jx, 602), (jx - 28, 568)], fill="white", sw=3.0))
        else:
            s.append(oval(jx, 568, 30, 34, fill="white", sw=3.2))
            s.append(oval(jx, 568, 15, 18, fill="white", sw=2.2))
    # Ermine cushion base
    s.append(rrect(86, 622, 428, 66, 26, fill="white", sw=4.2))
    for ex in range(132, 480, 56):
        s.append(poly([(ex, 636), (ex + 10, 672), (ex - 10, 672)], fill="white", sw=2.4))
    return s


def draw_94_stepped_isometric_illusion():
    """94. Stepped Isometric Cube Illusion — M.C. Escher tumbling-block optical mosaic in grand hexagon."""
    s = []
    mandala_frame(s, 0)
    cx, cy = 300, 400

    # Giant Framing Hexagon Containing 19 Crisp 3D Isometric Tumbling Cubes!
    s.append(poly(reg_poly(cx, cy, 244, 6, 30), fill="white", sw=4.4))

    # Draw Crisp Isometric Cube Grid (Hexagonal Axial Coordinates q, r in radius 2!)
    cube_r = 48
    dx = cube_r * math.sqrt(3)
    dy = cube_r * 1.5
    for q in range(-2, 3):
        for r in range(-2, 3):
            if abs(q + r) <= 2:
                ux = cx + dx * (q + r * 0.5)
                uy = cy + dy * r
                # Draw the 3 visible diamond faces (Top, Left, Right) of each 3D isometric cube!
                v = reg_poly(ux, uy, cube_r, 6, 30)
                # Top rhombus face: center, v[3], v[4], v[5] (pointing up at -90 deg -> v[4])
                # Note reg_poly(30): k=0->30(BR), k=1->90(B), k=2->150(BL), k=3->210(TL), k=4->270(T), k=5->330(TR)
                s.append(poly([(ux, uy), v[3], v[4], v[5]], fill="white", sw=3.0))  # Top face
                s.append(poly([(ux, uy), v[1], v[2], v[3]], fill="white", sw=3.0))  # Left face
                s.append(poly([(ux, uy), v[5], v[0], v[1]], fill="white", sw=3.0))  # Right face
                # Inner concentric geometric hatch on center cube & outer ring for optical pop!
                if (q == 0 and r == 0) or (abs(q) + abs(r) == 2):
                    vi = reg_poly(ux, uy, cube_r * 0.52, 6, 30)
                    s.append(poly([(ux, uy), vi[3], vi[4], vi[5]], fill="white", sw=2.0))
                    s.append(poly([(ux, uy), vi[1], vi[2], vi[3]], fill="white", sw=2.0))
                    s.append(poly([(ux, uy), vi[5], vi[0], vi[1]], fill="white", sw=2.0))

    # Top & Bottom Isometric Optical Banner Cubes Filling Vertical Canvas!
    for by in (104, 696):
        for bx in (186, 300, 414):
            vb = reg_poly(bx, by, 34, 6, 30)
            s.append(poly([(bx, by), vb[3], vb[4], vb[5]], fill="white", sw=2.6))
            s.append(poly([(bx, by), vb[1], vb[2], vb[3]], fill="white", sw=2.6))
            s.append(poly([(bx, by), vb[5], vb[0], vb[1]], fill="white", sw=2.6))
    return s


def draw_95_origami_crane_crest():
    """95. Origami Crane Geometric Crest — crisp faceted low-poly paper crane in sunburst diamond."""
    s = []
    mandala_frame(s, 2)
    cx, cy = 300, 408

    # Crisp Faceted Geometric Rising-Sun Halo Behind the Origami Crane!
    s.append(oval(cx, 356, 178, 178, fill="white", sw=3.8))
    for k in range(16):
        s.append(line(cx, 356, *pt(cx, 356, 178, k * 22.5), sw=2.0))

    # MONUMENTAL FACETED PAPER ORIGAMI CRANE SPREADING CRISP FOLDED WINGS ACROSS CANVAS!
    # Left & Right Sculpted Folded Origami Wings (Triangular Crisp Crease Planes!)
    # Left Wing (stretches dramatically up-left to (64, 152)!)
    s.append(poly([(256, 424), (64, 152), (176, 344), (114, 466), (264, 496)], fill="white", sw=4.2))
    s.append(line(256, 424, 64, 152, sw=3.0))
    s.append(line(256, 424, 114, 466, sw=2.8))
    s.append(line(176, 344, 264, 496, sw=2.8))

    # Right Wing (stretches dramatically up-right to (536, 152)!)
    s.append(poly([(344, 424), (536, 152), (424, 344), (486, 466), (336, 496)], fill="white", sw=4.2))
    s.append(line(344, 424, 536, 152, sw=3.0))
    s.append(line(344, 424, 486, 466, sw=2.8))
    s.append(line(424, 344, 336, 496, sw=2.8))

    # Tall Folded Paper Crane Neck & Sharp Bent Origami Head Reaching Upper Center (y=96)!
    s.append(poly([(264, 444), (278, 144), (322, 144), (336, 444)], fill="white", sw=4.0))
    s.append(line(cx, 144, cx, 444, sw=2.6))
    # Sharp folded beak pointing left
    s.append(poly([(278, 144), (218, 198), (296, 186), (322, 144), (300, 96)], fill="white", sw=3.8))
    s.append(line(278, 144, 300, 96, sw=2.4))

    # Central Folded Pyramid Crane Back + Long Faceted Origami Tail Reaching Bottom (y=724)!
    s.append(poly([(236, 466), (300, 344), (364, 466), (300, 566)], fill="white", sw=4.2))
    s.append(line(236, 466, 364, 466, sw=2.6))
    s.append(line(cx, 344, cx, 566, sw=2.6))
    # Sharp pointed origami tail triangle
    s.append(poly([(264, 526), (336, 526), (300, 722)], fill="white", sw=4.2))
    s.append(line(cx, 526, cx, 722, sw=2.8))
    return s


def draw_96_tiffany_art_glass_lamp():
    """96. Art-Glass Tiffany Lamp Dome — leaded stained-glass dragonfly lampshade on bronze tree base."""
    s = []
    mandala_frame(s, 1)
    cx = 300

    # Sculpted Art Nouveau Fluted Bronze Tree-Root Lamp Pedestal Base (y=456..726)!
    s.append(poly([(154, 724), (206, 654), (266, 624), (274, 456), (326, 456), (334, 624), (394, 654), (446, 724)], fill="white", sw=4.2))
    s.append(rrect(138, 702, 324, 26, 8, fill="white", sw=3.8))
    for rx in (288, 300, 312):
        s.append(line(rx, 456, rx, 624, sw=2.2))
    # Twin brass pull-chains dangling gracefully beneath the lampshade!
    for sx, py in ((224, 544), (376, 568)):
        s.append(line(sx, 456, sx, py, sw=2.6))
        s.append(oval(sx, py + 12, 11, 14, fill="white", sw=2.6))

    # Top Pierced Bronze Finial Cap Crowning Lampshade (y=86..158)!
    s.append(poly([(256, 158), (288, 122), (300, 82), (312, 122), (344, 158)], fill="white", sw=3.8))

    # MONUMENTAL DOMED LEADED ART-GLASS TIFFANY LAMPSHADE (y=146..458, x=64..536)!
    shade_pts = [pt(cx, 456, 236, ang) for ang in range(180, 361, 10)]
    # Gently scalloped stained-glass lower apron rim
    apron = []
    for k in range(11):
        ax = 536 - k * (472.0 / 10.0)
        apron.append((ax, 466 if k % 2 == 0 else 446))
    s.append(poly(shade_pts + apron, fill="white", sw=4.4))

    # Curved Leaded Stained-Glass Horizontal & Meridian Tiffany Mosaic Grid!
    for ry_arc in (188, 134, 76):
        pts_a = [pt(cx, 456, ry_arc, ang) for ang in range(186, 355, 12)]
        s.extend(open_curve(pts_a, sw=3.0, steps=3))
    for ang in range(195, 346, 15):
        s.append(line(*pt(cx, 456, 76, ang), *pt(cx, 456, 234, ang), sw=2.6))

    # FIVE JEWELED STAINED-GLASS CABOCHON MEDALLIONS & DRAGONFLY BAND ALONG SHADE APRON!
    for k in range(5):
        ang = 204 + k * 33
        jx, jy = pt(cx, 456, 162, ang)
        s.append(oval(jx, jy, 24, 24, fill="white", sw=3.0))
        s.append(oval(jx, jy, 11, 11, fill="white", sw=2.2))
    return s


def draw_97_venetian_carnival_mask():
    """97. Grand Carnival Venetian Mask — masquerade eye-mask crowned with sweeping filigree plumes."""
    s = []
    mandala_frame(s, 3)
    cx = 300

    # FIVE TOWERING SWEPT FEATHER & JESTER SCROLL PLUMES CROWNING THE VENETIAN MASK (y=76..356)!
    for off, r_len, spread in ((-54, 248, 16), (-26, 278, 16), (0, 304, 17), (26, 278, 16), (54, 248, 16)):
        s.append(lotus_petal_curved(cx, 376, 36, r_len, -90 + off, spread, fill="white", sw=3.4))
        # Inner feather quill vein & pearl tip
        tip = pt(cx, 376, r_len * 0.78, -90 + off)
        s.append(line(cx, 356, tip[0], tip[1], sw=2.2))
        s.append(oval(*pt(cx, 376, r_len * 0.86, -90 + off), 11, 11, fill="white", sw=2.2))

    # ORNATE SYMMETRICAL BAROQUE VENETIAN MASQUERADE EYE-MASK (y=344..566, x=64..536)!
    left_mask = catmull_open([
        (300, 372), (224, 336), (118, 356), (64, 412), (98, 514), (196, 556), (300, 524),
    ], 5)
    right_mask = catmull_open([
        (300, 524), (404, 556), (502, 514), (536, 412), (482, 356), (376, 336), (300, 372),
    ], 5)
    s.append(poly(left_mask + right_mask[1:], fill="white", sw=4.6))

    # Twin Dramatic Cat-Eye Masquerade Eye Cutouts with Double Filigree Rims!
    for side in (-1, 1):
        ex = cx + side * 106
        eye_pts = [
            (ex - side * 56, 444), (ex, 404), (ex + side * 62, 424), (ex, 474),
        ]
        s.append(poly(catmull_open(eye_pts + [eye_pts[0]], 4), fill="white", sw=3.6))
        # Swirling Venetian gilt scrollwork on cheeks & temples
        s.append(oval(cx + side * 168, 466, 26, 26, fill="white", sw=2.8))
        s.append(oval(cx + side * 168, 466, 12, 12, fill="white", sw=2.2))
        s.append(oval(cx + side * 112, 508, 34, 16, fill="white", sw=2.6))

    # Sculpted Forehead Diamond Jewel + Ornate Lower Lace Jabot Collar Dropping to y=724!
    s.append(poly([(cx, 352), (cx + 28, 404), (cx, 456), (cx - 28, 404)], fill="white", sw=3.4))
    s.append(oval(cx, 404, 12, 16, fill="white", sw=2.4))
    # Delicate hanging lace collar scrolls below masquerade mask
    for k in range(5):
        ang = 48 + k * 21
        s.append(lotus_petal_curved(cx, 524, 12, 192 if k == 2 else (154 if k in (1, 3) else 118), ang, 12, fill="white", sw=3.0))
    return s


def draw_98_imperial_faberge_egg():
    """98. Imperial Faberge Jeweled Egg — tall ornate Easter egg on royal stand wrapped in guilloche bands."""
    s = []
    mandala_frame(s, 2)
    cx = 300

    # Carved Golden Imperial Tripod Egg Pedestal Stand (y=604..726)!
    s.append(poly([(164, 722), (218, 636), (382, 636), (436, 722)], fill="white", sw=4.0))
    s.append(rrect(144, 700, 312, 26, 8, fill="white", sw=3.8))
    s.append(rrect(218, 608, 164, 34, 10, fill="white", sw=3.6))
    # Top miniature imperial crown finial perched atop egg apex (y=68..122)!
    s.append(poly([(264, 124), (254, 84), (282, 104), (300, 68), (318, 104), (346, 84), (336, 124)], fill="white", sw=3.4))

    # MONUMENTAL UPRIGHT IMPERIAL FABERGE EGG SILHOUETTE (y=118..618, x=114..486)!
    left_egg = catmull_open([(300, 118), (206, 148), (134, 274), (114, 424), (168, 566), (300, 616)], 5)
    right_egg = catmull_open([(300, 616), (432, 566), (486, 424), (466, 274), (394, 148), (300, 118)], 5)
    s.append(poly(left_egg + right_egg[1:], fill="white", sw=4.6))

    # Rich Horizontal Jeweled Faberge Equatorial Band & Diamond Guilloche Lattice!
    s.append(line(120, 348, 480, 348, sw=3.6))
    s.append(line(118, 428, 482, 428, sw=3.6))
    # Row of 5 imperial oval cameo cabochon jewels along central belt
    for jx in (156, 228, 300, 372, 444):
        s.append(oval(jx, 388, 28, 32, fill="white", sw=3.0))
        s.append(oval(jx, 388, 14, 18, fill="white", sw=2.2))

    # Upper & Lower Scalloped Garland Swags & Hanging Ruby Teardrops Wrapping the Egg!
    for uy in (244, 514):
        w_half = 128 if uy == 244 else 142
        s.append(line(cx - w_half, uy, cx + w_half, uy, sw=3.0))
    # Upper crown petals descending from apex
    for ux in (218, 300, 382):
        s.append(lotus_petal_curved(ux, 244, 4, 96 if ux == 300 else 78, -90, 22, fill="white", sw=2.8))
    # Diamond lattice diamonds between upper line & belt
    for dx in (186, 262, 338, 414):
        s.append(poly([(dx, 256), (dx + 32, 296), (dx, 336), (dx - 32, 296)], fill="white", sw=2.6))
    # Lower inverted lotus petals cradling egg base
    for lx in (196, 265, 335, 404):
        s.append(lotus_petal_curved(lx, 434, 4, 76, 90, 20, fill="white", sw=2.6))
    for bx in (232, 300, 368):
        s.append(oval(bx, 558, 22, 26, fill="white", sw=2.6))
    return s


def draw_99_prismatic_crystal_obelisk():
    """99. Prismatic Hourglass Crystal Obelisk — double-terminated quartz crystal & orbiting prism shards."""
    s = []
    mandala_frame(s, 0)
    cx, cy = 300, 400

    # Radiant Geometric Prism Halo & Orbiting Floating Crystal Shards Surrounding Main Obelisk!
    s.append(oval(cx, cy, 212, 212, fill="none", sw=2.6))
    for k in range(12):
        ang = k * 30
        s.append(line(*pt(cx, cy, 134, ang), *pt(cx, cy, 236, ang), sw=2.2))

    # FOUR SATELLITE FLOATING FACETED QUARTZ SHARDS Angling Outward From Main Crystal!
    for side in (-1, 1):
        for sy, tilt in ((286, -24), (514, 24)):
            sx = cx + side * 164
            pts_sh = [
                (sx, sy - 76), (sx + 34, sy - 24), (sx + 34, sy + 24),
                (sx, sy + 76), (sx - 34, sy + 24), (sx - 34, sy - 24),
            ]
            s.append(poly(pts_sh, fill="white", sw=3.4))
            s.append(line(sx, sy - 76, sx, sy + 76, sw=2.2))
            s.append(line(sx - 34, sy - 24, sx + 34, sy - 24, sw=2.0))
            s.append(line(sx - 34, sy + 24, sx + 34, sy + 24, sw=2.0))

    # MONUMENTAL TALL DOUBLE-TERMINATED FACETED QUARTZ CRYSTAL OBELISK (y=68..732)!
    s.append(poly([
        (300, 68), (398, 212), (398, 588), (300, 732), (202, 588), (202, 212),
    ], fill="white", sw=4.6))
    # Internal vertical hexagonal quartz crystal prism facet planes!
    s.append(poly([(300, 68), (344, 212), (344, 588), (300, 732), (256, 588), (256, 212)], fill="white", sw=3.4))
    s.append(line(202, 212, 398, 212, sw=3.0))
    s.append(line(202, 588, 398, 588, sw=3.0))
    s.append(line(cx, 68, cx, 732, sw=2.4))
    # Central Sacred Diamond Light-Prism Heart Glowing Inside the Obelisk!
    s.append(poly([(cx, 314), (358, cy), (cx, 486), (242, cy)], fill="white", sw=3.6))
    s.append(poly(star_pts(cx, cy, 42, 18, 8, 0), fill="white", sw=2.6))
    return s


def draw_100_masterpiece_sovereign_kaleidoscope():
    """100. Masterpiece Sovereign Kaleidoscope 100 — grand finale 16-fold royal mandala with 4 corner crowns."""
    s = []
    mandala_frame(s, 1)
    cx, cy = 300, 400

    # Four Ornate Sovereign Corner Crown Medallions Anchoring the Masterpiece Frame!
    for qx, qy in ((108, 126), (492, 126), (108, 674), (492, 674)):
        s.append(oval(qx, qy, 44, 44, fill="white", sw=3.2))
        s.append(poly(star_pts(qx, qy, 36, 16, 8, 22.5), fill="white", sw=2.4))
        s.append(oval(qx, qy, 14, 14, fill="white", sw=2.2))

    # Top & Bottom Imperial Crown Finial Crests Connecting Frame to Grand Mandala!
    for sign in (-1, 1):
        s.append(poly([
            (236, cy + sign * 246), (264, cy + sign * 308), (300, cy + sign * 282),
            (336, cy + sign * 308), (364, cy + sign * 246),
        ], fill="white", sw=3.6))
        s.append(oval(cx, cy + sign * 322, 14, 14, fill="white", sw=2.6))

    # TIER 1 (Outermost 16-Point Royal Scalloped Halo, r=240)!
    for k in range(16):
        s.append(lotus_petal_curved(cx, cy, 184, 240, k * 22.5, 9.5, fill="white", sw=3.0))
    s.append(oval(cx, cy, 202, 202, fill="white", sw=4.0))

    # TIER 2 (16 Interlocking Diamond Kaleidoscope Mirrors, r=146..196)!
    for k in range(16):
        ang = k * 22.5 + 11.25
        s.append(petal_poly(cx, cy, 134, 198, ang, 10, bulge=0.52, fill="white", sw=2.6))
        jx, jy = pt(cx, cy, 168, ang - 11.25)
        s.append(oval(jx, jy, 10, 10, fill="white", sw=2.2))

    # TIER 3 (8 Grand Royal Cathedral-Lotus Arches, r=76..144)!
    s.append(oval(cx, cy, 142, 142, fill="white", sw=3.6))
    for k in range(8):
        ang = k * 45
        s.append(lotus_petal_curved(cx, cy, 56, 138, ang, 19, fill="white", sw=3.0))
        s.append(petal_poly(cx, cy, 74, 134, ang + 22.5, 11, bulge=0.55, fill="white", sw=2.4))

    # TIER 4 (Innermost 16-Point Sovereign Diamond Star Core, r=72)!
    s.append(oval(cx, cy, 76, 76, fill="white", sw=3.8))
    s.append(poly(star_pts(cx, cy, 68, 34, 16, 0), fill="white", sw=2.6))
    s.append(oval(cx, cy, 32, 32, fill="white", sw=3.0))
    s.append(poly(reg_poly(cx, cy, 18, 4, 0), fill="white", sw=2.4))
    return s


PART_2B_ITEMS = [
    ("Giant Scallop Pearl Fan", "Ocean Shells & Wave Wheels", draw_76_giant_scallop_pearl_fan),
    ("Sand Dollar Five-Petal Star", "Ocean Shells & Wave Wheels", draw_77_sand_dollar_five_star),
    ("Octopus Tentacle Spiral Wheel", "Ocean Shells & Wave Wheels", draw_78_octopus_tentacle_wheel),
    ("Jellyfish Bell Lace Pendant", "Ocean Shells & Wave Wheels", draw_79_jellyfish_bell_lace),
    ("Anchor & Rope Mariner Wheel", "Ocean Shells & Wave Wheels", draw_80_anchor_mariner_wheel),
    ("Byzantine Hagia Sophia Dome", "Architectural Domes & Folk Art", draw_81_byzantine_hagia_sophia_dome),
    ("Art Deco Chrysler Sunburst", "Architectural Domes & Folk Art", draw_82_art_deco_chrysler_sunburst),
    ("Aztec Sun-Stone Calendar", "Architectural Domes & Folk Art", draw_83_aztec_sun_stone_calendar),
    ("Dutch Delft Porcelain Plate", "Architectural Domes & Folk Art", draw_84_dutch_delft_porcelain_plate),
    ("Russian Matryoshka Lace Silhouette", "Architectural Domes & Folk Art", draw_85_russian_matryoshka_lace),
    ("Japanese Kumiko Lattice Screen", "Architectural Domes & Folk Art", draw_86_japanese_kumiko_screen),
    ("Mexican Talavera Sun Tile", "Architectural Domes & Folk Art", draw_87_mexican_talavera_sun_tile),
    ("Greek Meander Amphora Vase", "Architectural Domes & Folk Art", draw_88_greek_meander_amphora),
    ("Scandinavian Dala Folk Heart", "Architectural Domes & Folk Art", draw_89_scandinavian_dala_folk_heart),
    ("Egyptian Lotus Pylon Gate", "Architectural Domes & Folk Art", draw_90_egyptian_lotus_pylon_gate),
    ("Faceted Brilliant-Cut Diamond", "Kaleidoscope Crystal Crowns", draw_91_faceted_brilliant_diamond),
    ("Six-Point Glacial Snowflake", "Kaleidoscope Crystal Crowns", draw_92_six_point_glacial_snowflake),
    ("Baroque Royal Crown Jewel", "Kaleidoscope Crystal Crowns", draw_93_baroque_royal_crown),
    ("Stepped Isometric Cube Illusion", "Kaleidoscope Crystal Crowns", draw_94_stepped_isometric_illusion),
    ("Origami Crane Geometric Crest", "Kaleidoscope Crystal Crowns", draw_95_origami_crane_crest),
    ("Art-Glass Tiffany Lamp Dome", "Kaleidoscope Crystal Crowns", draw_96_tiffany_art_glass_lamp),
    ("Grand Carnival Venetian Mask", "Kaleidoscope Crystal Crowns", draw_97_venetian_carnival_mask),
    ("Imperial Faberge Jeweled Egg", "Kaleidoscope Crystal Crowns", draw_98_imperial_faberge_egg),
    ("Prismatic Hourglass Crystal Obelisk", "Kaleidoscope Crystal Crowns", draw_99_prismatic_crystal_obelisk),
    ("Masterpiece Sovereign Kaleidoscope 100", "Kaleidoscope Crystal Crowns", draw_100_masterpiece_sovereign_kaleidoscope),
]
