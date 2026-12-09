#!/usr/bin/env python3
"""
Hard Bundle 16: Intricate Mandalas 2 — Master Collection
PART 1B (Drawings 26–50 of 100):
  - 26–30: Celestial Astrolabes & Cosmic Clocks (Next 5)
  - 31–40: Celtic Knots & Interlace Shields
  - 41–50: Moroccan Zellige & Royal Paisley Mehndi

Every single mandala has a distinct macro-silhouette, symmetry architecture,
and clean enclosed flood-fillable compartments strictly inside x=44..556, y=44..756.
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
from bundle16_part1a import lotus_petal_curved, mandala_frame, petal_poly, pointed_arch_pts, pt, trefoil_at


# =============================================================================
# 26–30: CELESTIAL ASTROLABES & COSMIC CLOCKS (PART 1B)
# =============================================================================

def draw_26_navigator_sextant_compass():
    """26. Navigator Sextant Compass Rose — 16-point mariner's rose overlaid with brass sextant frame."""
    s = []
    mandala_frame(s, 0)
    cx, cy = 300, 386

    # Graduated Brass Mariner's Sextant Sector Frame Anchoring Lower Half!
    arc_outer = [pt(cx, 184, 472, ang) for ang in range(62, 119, 4)]
    arc_inner = [pt(cx, 184, 424, ang) for ang in range(118, 61, -4)]
    s.append(poly(arc_outer + arc_inner, fill="white", sw=3.6))
    for ang in range(64, 117, 6):
        s.append(line(*pt(cx, 184, 424, ang), *pt(cx, 184, 472, ang), sw=2.0))
    # Twin Sextant Strut Arms Joining Pivot (300, 184) Down to Scale Arc!
    s.append(ribbon([(cx, 184), pt(cx, 184, 426, 66)], [10, 10], fill="white", sw=3.0))
    s.append(ribbon([(cx, 184), pt(cx, 184, 426, 114)], [10, 10], fill="white", sw=3.0))

    # Crisp 16-Point Mariner's Compass Rose Centered Inside Sextant!
    s.append(oval(cx, cy, 176, 176, fill="white", sw=3.8))
    s.append(oval(cx, cy, 152, 152, fill="white", sw=2.6))
    # 8 Secondary Diagonal Compass Needles
    for k in range(8):
        ang = k * 45 + 22.5
        s.append(poly([pt(cx, cy, 32, ang - 12), pt(cx, cy, 146, ang), pt(cx, cy, 32, ang + 12)], fill="white", sw=2.4))
    # 8 Primary Beveled Compass Points (Cardinal N/E/S/W Extended Beyond Rim!)
    for k in range(8):
        ang = k * 45
        tip_r = 228 if k % 2 == 0 else 174
        p_l = pt(cx, cy, 36, ang - 18)
        p_tip = pt(cx, cy, tip_r, ang)
        p_r = pt(cx, cy, 36, ang + 18)
        s.append(poly([(cx, cy), p_l, p_tip], fill="white", sw=3.0))
        s.append(poly([(cx, cy), p_tip, p_r], fill="white", sw=3.0))

    # Central Brass Pivot Jewel
    s.append(oval(cx, cy, 42, 42, fill="white", sw=3.6))
    s.append(poly(star_pts(cx, cy, 30, 14, 4, 0), fill="white", sw=2.4))
    return s


def draw_27_spiral_galaxy_vortex():
    """27. Spiral Galaxy Pinwheel Vortex — 4 sweeping logarithmic star-spiral arms twisting outward."""
    s = []
    mandala_frame(s, 2)
    cx, cy = 300, 400

    # Deep-Space Corner Comet & Planet Orbits Framing Pinwheel
    for sx, sy, sr in ((108, 128, 22), (492, 128, 18), (108, 672, 18), (492, 672, 22)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 4, 0), fill="white", sw=2.4))

    # Outer Galactic Halo Ring + Four Sweeping Logarithmic Spiral Pinwheel Arms!
    s.append(oval(cx, cy, 240, 240, fill="none", sw=2.6))
    for k in range(4):
        base = k * 90
        ctrl = [
            pt(cx, cy, 42, base),
            pt(cx, cy, 98, base + 34),
            pt(cx, cy, 158, base + 74),
            pt(cx, cy, 208, base + 122),
            pt(cx, cy, 232, base + 168),
        ]
        s.append(ribbon(ctrl, [20, 24, 18, 11, 3], fill="white", sw=3.4))
        # Star-cluster beads & secondary nebula pods embedded along each spiral arm!
        for r_st, off_a, sr in ((96, 34, 13), (156, 74, 11), (206, 122, 9)):
            nx, ny = pt(cx, cy, r_st, base + off_a)
            s.append(oval(nx, ny, sr, sr, fill="white", sw=2.4))
        # Outer trailing satellite star trailing behind arm
        tx, ty = pt(cx, cy, 214, base + 56)
        s.append(poly(star_pts(tx, ty, 20, 8, 5, base), fill="white", sw=2.4))

    # Luminous Swirled Galactic Nucleus Core
    s.append(oval(cx, cy, 68, 68, fill="white", sw=3.8))
    s.append(poly(star_pts(cx, cy, 58, 26, 8, 22.5), fill="white", sw=2.8))
    s.append(oval(cx, cy, 26, 26, fill="white", sw=2.6))
    return s


def draw_28_triple_moon_vertical_pillar():
    """28. Triple-Moon Phases Vertical Pillar — waxing, full ornate moon & waning stacked vertically."""
    s = []
    mandala_frame(s, 1)
    cx = 300

    # Tall Ornamental Celestial Pillar Spine Linking All Three Lunar Phases (y=72..728)!
    s.append(rrect(268, 76, 64, 648, 10, fill="white", sw=3.6))
    for py in (114, 246, 554, 686):
        s.append(poly([(cx, py - 24), (cx + 42, py), (cx, py + 24), (cx - 42, py)], fill="white", sw=2.6))

    # TOP PHASE: Horizontal Upward Waxing Crescent Cradle (cy=154)!
    top_out = [pt(cx, 184, 132, ang) for ang in range(200, 341, 14)]
    top_in = [pt(cx, 216, 112, ang) for ang in range(334, 205, -14)]
    s.append(poly(top_out + top_in, fill="white", sw=3.8))
    s.append(poly(star_pts(cx, 126, 28, 12, 8, 0), fill="white", sw=2.6))

    # MIDDLE PHASE: Monumental Full Lunar Mandala Disc Flanked by Twin Side Crescents (cy=400)!
    # Left & Right Flanking Lunar Crescents Turning Outward
    for side in (-1, 1):
        mx = cx + side * 144
        if side < 0:
            s.append(crescent_moon_poly(mx, 400, 96, r_in=82, offset_x=38, offset_y=0, sw=3.8))
        else:
            # Mirrored right-facing crescent
            pts_o = [pt(mx, 400, 96, ang) for ang in range(-140, 141, 16)]
            pts_i = [pt(mx - 38, 400, 82, ang) for ang in range(120, -121, -16)]
            s.append(poly(pts_o + pts_i, fill="white", sw=3.8))
    # Central Ornate Full-Moon Mandala
    s.append(oval(cx, 400, 134, 134, fill="white", sw=4.2))
    s.append(oval(cx, 400, 108, 108, fill="white", sw=2.8))
    for k in range(12):
        s.append(petal_poly(cx, 400, 38, 106, k * 30, 12, bulge=0.58, fill="white", sw=2.6))
    s.append(oval(cx, 400, 42, 42, fill="white", sw=3.0))
    s.append(poly(star_pts(cx, 400, 32, 15, 8, 0), fill="white", sw=2.4))

    # BOTTOM PHASE: Horizontal Downward Waning Crescent Cradle (cy=646)!
    bot_out = [pt(cx, 616, 132, ang) for ang in range(20, 161, 14)]
    bot_in = [pt(cx, 584, 112, ang) for ang in range(154, 25, -14)]
    s.append(poly(bot_out + bot_in, fill="white", sw=3.8))
    s.append(poly(star_pts(cx, 674, 28, 12, 8, 0), fill="white", sw=2.6))
    return s


def draw_29_garden_sundial_gnomon():
    """29. Garden Sundial Gnomon Plate — octagonal bronze sundial plate with sculpted shadow gnomon."""
    s = []
    mandala_frame(s, 3)
    cx, cy = 300, 446

    # Tall Sculpted Triangular Shadow Gnomon Fin Rising Dramatically Upward From Dial Center!
    s.append(poly([(cx - 14, cy), (cx - 14, 96), (cx + 18, 96), (cx + 148, cy)], fill="white", sw=4.2))
    # Ornamental scroll cutouts inside the triangular bronze gnomon fin!
    s.append(oval(cx + 34, 286, 26, 26, fill="white", sw=2.8))
    s.append(oval(cx + 58, 366, 34, 34, fill="white", sw=2.8))
    s.append(poly([(cx + 12, 154), (cx + 38, 224), (cx + 12, 224)], fill="white", sw=2.4))

    # Wide Perspective-Tilted Octagonal Garden Sundial Plate Beneath Gnomon!
    outer_oct = [(cx + 236 * math.cos(math.radians(k * 45 + 22.5)), cy + 196 * math.sin(math.radians(k * 45 + 22.5))) for k in range(8)]
    inner_oct = [(cx + 198 * math.cos(math.radians(k * 45 + 22.5)), cy + 162 * math.sin(math.radians(k * 45 + 22.5))) for k in range(8)]
    s.append(poly(outer_oct, fill="white", sw=4.2))
    s.append(poly(inner_oct, fill="white", sw=3.0))

    # Twelve Radial Hour-Line Wedges & Roman-Style Hour Plaques Around Dial Ring!
    s.append(oval(cx, cy, 146, 118, fill="white", sw=3.2))
    for k in range(12):
        ang = k * 30
        x1 = cx + 146 * math.cos(math.radians(ang))
        y1 = cy + 118 * math.sin(math.radians(ang))
        x2 = cx + 194 * math.cos(math.radians(ang))
        y2 = cy + 158 * math.sin(math.radians(ang))
        s.append(line(x1, y1, x2, y2, sw=2.4))

    # Central Engraved Sun-Face Rosette on Sundial Plate + Gnomon Mounting Base!
    s.append(oval(cx, cy, 88, 70, fill="white", sw=3.2))
    s.append(poly(star_pts(cx, cy, 74, 38, 12, 0), fill="white", sw=2.4))
    # Re-draw gnomon base fin clearly anchored across top-center of dial
    s.append(poly([(cx - 12, cy + 16), (cx - 12, 102), (cx + 16, 102), (cx + 132, cy + 16)], fill="white", sw=4.0))
    s.append(oval(cx + 26, 276, 22, 22, fill="white", sw=2.6))
    s.append(oval(cx + 52, 356, 28, 28, fill="white", sw=2.6))

    # Carved Stone Plinth Under Sundial Plate (y=646..726)
    s.append(rrect(134, 656, 332, 64, 8, fill="white", sw=3.8))
    s.append(rrect(176, 674, 248, 28, 6, fill="white", sw=2.6))
    return s


def draw_30_constellation_octagon_dome():
    """30. Constellation Octagon Sky-Dome — 8-sector star-vault with linked nodes & ringed Saturn."""
    s = []
    mandala_frame(s, 0)
    cx, cy = 300, 400

    # Outer 16-Sided Observatory Dome Ring
    s.append(poly(reg_poly(cx, cy, 242, 16, 11.25), fill="white", sw=4.0))
    s.append(poly(reg_poly(cx, cy, 214, 8, 22.5), fill="white", sw=3.2))

    # Eight Constellation Wedges Containing Geometric Linked Star-Nodes!
    verts = reg_poly(cx, cy, 214, 8, 22.5)
    for k in range(8):
        s.append(line(cx, cy, verts[k][0], verts[k][1], sw=2.6))
        a1 = k * 45 + 8
        a2 = k * 45 + 22.5
        a3 = k * 45 + 37
        n1 = pt(cx, cy, 134, a1)
        n2 = pt(cx, cy, 176, a2)
        n3 = pt(cx, cy, 134, a3)
        s.append(line(n1[0], n1[1], n2[0], n2[1], sw=2.2))
        s.append(line(n2[0], n2[1], n3[0], n3[1], sw=2.2))
        for nx, ny, sr in ((n1[0], n1[1], 11), (n2[0], n2[1], 15), (n3[0], n3[1], 11)):
            s.append(poly(star_pts(nx, ny, sr, sr * 0.45, 4, 0), fill="white", sw=2.2))

    # Central Tilted Ringed Saturn Planet Anchoring the Constellation Sky-Dome!
    s.append(oval(cx, cy, 108, 108, fill="white", sw=3.6))
    s.append(rot_oval(cx, cy, 152, 42, -26, fill="none", sw=3.8))
    s.append(rot_oval(cx, cy, 134, 30, -26, fill="none", sw=2.4))
    s.append(oval(cx, cy, 62, 62, fill="white", sw=3.8))
    # Saturn equatorial cloud stripes
    for dy in (-22, 0, 22):
        w_line = math.sqrt(max(0, 60 * 60 - dy * dy)) - 4
        s.append(line(cx - w_line, cy + dy, cx + w_line, cy + dy, sw=2.4))

    # Top & Bottom Astronomical Horizon Banners
    for by in (104, 696):
        s.append(rrect(114, by - 24, 372, 48, 12, fill="white", sw=3.2))
        for bx in (164, 232, 300, 368, 436):
            s.append(oval(bx, by, 12, 12, fill="white", sw=2.2))
    return s


# =============================================================================
# 31–40: CELTIC KNOTS & INTERLACE SHIELDS
# =============================================================================

def draw_31_triskelion_spiral_vortex():
    """31. Triskelion Three-Spiral Vortex — bold 3-armed rotational Celtic triskelion in triple-lobe ring."""
    s = []
    mandala_frame(s, 1)
    cx, cy = 300, 400

    # Outer Triple-Lobe Trefoil Stone Shield Silhouette Framing Triskelion!
    for k in range(3):
        lx, ly = pt(cx, cy, 108, k * 120 - 90)
        s.append(oval(lx, ly, 146, 146, fill="white", sw=4.2))
    s.append(oval(cx, cy, 212, 212, fill="white", sw=3.8))
    s.append(oval(cx, cy, 186, 186, fill="white", sw=2.8))

    # Braided Outer Ring Beads (18 Interlace Segments)
    for k in range(18):
        s.append(line(*pt(cx, cy, 186, k * 20), *pt(cx, cy, 212, k * 20 + 8), sw=2.4))

    # THREE BOLD ROTATIONAL CELTIC TRISKELION SPIRAL ARMS!
    for k in range(3):
        base = k * 120 - 90
        # Sweeping arm curving out from hub and curling tightly into a spiral medallion
        ctrl = [
            pt(cx, cy, 26, base),
            pt(cx, cy, 92, base + 12),
            pt(cx, cy, 142, base + 42),
            pt(cx, cy, 134, base + 84),
            pt(cx, cy, 94, base + 94),
        ]
        s.append(ribbon(ctrl, [18, 22, 18, 14, 10], fill="white", sw=3.6))
        # Coiled spiral center disc inside each triskelion curl!
        sx, sy = pt(cx, cy, 104, base + 56)
        s.append(oval(sx, sy, 48, 48, fill="white", sw=3.4))
        s.append(oval(sx, sy, 32, 32, fill="white", sw=2.6))
        s.append(oval(sx, sy, 16, 16, fill="white", sw=2.4))

    # Central Three-Sided Curved Celtic Hub
    s.append(poly(reg_poly(cx, cy, 42, 3, -90), fill="white", sw=3.4))
    s.append(oval(cx, cy, 18, 18, fill="white", sw=2.6))
    return s


def draw_32_triquetra_trinity_knot():
    """32. Triquetra Sacred Trinity Knot — large interlocking 3-pointed woven triangle & ring emblem."""
    s = []
    mandala_frame(s, 2)
    cx, cy = 300, 412

    # Tall Pointed Triangular Celtic Shield Backing Frame!
    s.append(poly(reg_poly(cx, cy + 28, 272, 3, -90), fill="white", sw=4.2))
    s.append(poly(reg_poly(cx, cy + 28, 238, 3, -90), fill="white", sw=2.8))

    # Interlaced Sacred Trinity Ring Passing Under & Over the 3 Triquetra Arcs!
    s.append(oval(cx, cy, 146, 146, fill="none", sw=4.0))
    s.append(oval(cx, cy, 118, 118, fill="none", sw=3.4))

    # THREE MONUMENTAL INTERLOCKING POINTED TRIQUETRA RIBBON ARCS!
    for k in range(3):
        a1 = k * 120 - 90
        a2 = (k + 1) * 120 - 90
        mid_a = a1 + 60
        ctrl = [
            pt(cx, cy, 206, a1),
            pt(cx, cy, 126, a1 + 26),
            pt(cx, cy, 96, mid_a),
            pt(cx, cy, 126, a2 - 26),
            pt(cx, cy, 206, a2),
        ]
        s.append(ribbon(ctrl, [12, 22, 24, 22, 12], fill="white", sw=3.8))
        # Decorative inner centerline braid seam along each triquetra ribbon
        s.extend(open_curve(ctrl, sw=2.0, steps=5))

    # Three Ornate Corner Leaf Medallions Inside the Triquetra Points
    for k in range(3):
        px, py = pt(cx, cy, 142, k * 120 - 90)
        s.append(oval(px, py, 24, 24, fill="white", sw=2.8))
        s.append(oval(px, py, 10, 10, fill="white", sw=2.2))

    # Central Woven Trinity Rose Core
    s.append(oval(cx, cy, 46, 46, fill="white", sw=3.4))
    s.append(poly(reg_poly(cx, cy, 32, 3, 90), fill="white", sw=2.6))
    return s


def draw_33_celtic_high_cross_wheel():
    """33. Celtic High-Cross Ringed Wheel — sculpted Irish standing cross with carved circular halo."""
    s = []
    mandala_frame(s, 0)
    cx = 300

    # Stepped Pyramid Stone Pedestal Base Supporting the Irish High Cross (y=624..728)!
    s.append(poly([(136, 728), (168, 636), (432, 636), (464, 728)], fill="white", sw=4.0))
    s.append(rrect(192, 656, 216, 52, 6, fill="white", sw=2.8))
    s.append(line(192, 682, 408, 682, sw=2.2))

    # Classic Carved Circular Celtic Nimbus Halo Ring Behind the Cross-Arms (cy=268)!
    s.append(oval(cx, 268, 152, 152, fill="white", sw=4.2))
    s.append(oval(cx, 268, 112, 112, fill="white", sw=3.6))
    for k in range(16):
        s.append(line(*pt(cx, 268, 112, k * 22.5), *pt(cx, 268, 152, k * 22.5), sw=2.2))

    # Tall Monumental Celtic Cross Shaft & Flared Crossbar Arms (y=72..636, x=86..514)!
    s.append(poly([
        (254, 74), (346, 74), (336, 224),
        (514, 214), (514, 322), (336, 312),
        (356, 636), (244, 636), (264, 312),
        (86, 322), (86, 214), (264, 224),
    ], fill="white", sw=4.4))

    # Carved Interlace Stone Panels Along Cross Shaft & Arms!
    # Vertical shaft stacked diamond panels
    for py in (366, 444, 522, 592):
        s.append(poly([(cx, py - 28), (cx + 34, py), (cx, py + 28), (cx - 34, py)], fill="white", sw=2.8))
        s.append(oval(cx, py, 12, 12, fill="white", sw=2.2))
    # Top arm & side arm carved knot panels
    s.append(rrect(272, 98, 56, 86, 6, fill="white", sw=2.8))
    s.append(oval(cx, 141, 20, 26, fill="white", sw=2.2))
    for ax in (146, 454):
        s.append(rrect(ax - 44, 236, 88, 64, 6, fill="white", sw=2.8))
        s.append(poly([(ax, 244), (ax + 32, 268), (ax, 292), (ax - 32, 268)], fill="white", sw=2.2))

    # Sculpted Central Five-Boss Crossing Medallion (cy=268)
    s.append(oval(cx, 268, 56, 56, fill="white", sw=3.8))
    for k in range(4):
        bx, by = pt(cx, 268, 28, k * 90 + 45)
        s.append(oval(bx, by, 14, 14, fill="white", sw=2.4))
    s.append(oval(cx, 268, 18, 18, fill="white", sw=2.6))
    return s


def draw_34_viking_vegvisir_compass():
    """34. Viking Vegvisir Rune Compass — 8 radiating Nordic stave spokes with forked rune heads."""
    s = []
    mandala_frame(s, 3)
    cx, cy = 300, 400

    # Heavy Riveted Norse Round Wooden Shield Outer Rim & Rune Ring!
    s.append(oval(cx, cy, 242, 242, fill="white", sw=4.4))
    s.append(oval(cx, cy, 206, 206, fill="white", sw=3.4))
    # 24 Runic Elder-Futhark Divider Sectors Around Outer Shield Rim
    for k in range(24):
        ang = k * 15
        s.append(line(*pt(cx, cy, 206, ang), *pt(cx, cy, 242, ang), sw=2.4))
        if k % 2 == 0:
            rx, ry = pt(cx, cy, 224, ang + 7.5)
            s.append(oval(rx, ry, 7, 7, fill="white", sw=2.0))

    # EIGHT DISTINCT RADIATING NORDIC VEGVISIR STAVE SPOKES WITH FORKED RUNE HEADS!
    for k in range(8):
        ang = k * 45
        # Bold tapered stave shaft from center boss out to r=196
        s.append(ribbon([pt(cx, cy, 38, ang), pt(cx, cy, 194, ang)], [9, 7], fill="white", sw=3.2))
        # Distinct crossbars & trident/forked stave tips at outer half of each spoke!
        if k % 2 == 0:
            # Cardinal 3-prong trident rune head + double crossbars
            for off in (-24, 24):
                p_base = pt(cx, cy, 142, ang)
                p_tip = pt(cx, cy, 188, ang + off * 0.55)
                s.append(ribbon([p_base, p_tip], [7, 4], fill="white", sw=2.8))
            for r_bar in (96, 122):
                s.append(line(*pt(cx, cy, r_bar, ang - 12), *pt(cx, cy, r_bar, ang + 12), sw=3.4))
        else:
            # Diagonal stepped axe-chevron rune prongs + shield diamond
            for r_bar, spread in ((116, 16), (154, 14)):
                p1 = pt(cx, cy, r_bar, ang - spread)
                p2 = pt(cx, cy, r_bar + 22, ang)
                p3 = pt(cx, cy, r_bar, ang + spread)
                s.append(poly([p1, p2, p3, pt(cx, cy, r_bar + 8, ang)], fill="white", sw=2.6))

    # Central Hammered Iron Shield Boss (Umbo) with 8 Rivets
    s.append(oval(cx, cy, 56, 56, fill="white", sw=4.0))
    s.append(oval(cx, cy, 32, 32, fill="white", sw=3.0))
    for k in range(8):
        s.append(oval(*pt(cx, cy, 44, k * 45), 5, 5, fill="white", sw=2.0))
    return s


def draw_35_four_corner_carpet_knot():
    """35. Four-Corner Carpet Page Knot — illuminated manuscript rectangular braid with 4 corner discs."""
    s = []
    mandala_frame(s, 0)
    cx, cy = 300, 400

    # Full-Page Illuminated Manuscript Rectangular Frame (x=66..534, y=68..732)!
    s.append(rrect(66, 68, 468, 664, 12, fill="white", sw=4.2))
    s.append(rrect(98, 100, 404, 600, 10, fill="white", sw=3.2))

    # Diagonal Step-Key Border Panels Along All 4 Edges
    for py in range(156, 650, 62):
        s.append(rrect(72, py, 20, 44, 4, fill="white", sw=2.2))
        s.append(rrect(508, py, 20, 44, 4, fill="white", sw=2.2))
    for px in range(148, 460, 62):
        s.append(rrect(px, 74, 44, 20, 4, fill="white", sw=2.2))
        s.append(rrect(px, 706, 44, 20, 4, fill="white", sw=2.2))

    # Central Cross-Panel Dividing Carpet Page Into 4 Rich Illuminated Knot Quadrants!
    s.append(rrect(264, 100, 72, 600, 4, fill="white", sw=3.4))
    s.append(rrect(98, 364, 404, 72, 4, fill="white", sw=3.4))
    # Braided X-links along vertical & horizontal cross bands
    for ky in (152, 224, 296, 504, 576, 648):
        s.append(poly([(cx, ky - 24), (cx + 26, ky), (cx, ky + 24), (cx - 26, ky)], fill="white", sw=2.4))
    for kx in (146, 210, 390, 454):
        s.append(poly([(kx, cy - 26), (kx + 24, cy), (kx, cy + 26), (kx - 24, cy)], fill="white", sw=2.4))

    # FOUR LARGE CIRCULAR CORNER KNOTWORK MEDALLIONS Filling Each Quadrant!
    for qx, qy in ((182, 232), (418, 232), (182, 568), (418, 568)):
        s.append(oval(qx, qy, 68, 68, fill="white", sw=3.6))
        s.append(poly(reg_poly(qx, qy, 56, 4, 0), fill="none", sw=2.8))
        s.append(poly(reg_poly(qx, qy, 56, 4, 45), fill="none", sw=2.8))
        s.append(oval(qx, qy, 26, 26, fill="white", sw=2.6))

    # Grand Central Crossing Boss Rosette
    s.append(oval(cx, cy, 78, 78, fill="white", sw=4.0))
    s.append(poly(star_pts(cx, cy, 66, 34, 8, 0), fill="white", sw=2.8))
    s.append(oval(cx, cy, 28, 28, fill="white", sw=2.6))
    return s


def draw_36_diamond_celtic_warrior_shield():
    """36. Diamond Celtic Warrior Shield — tall kite shield with central umbo boss & crossed spears."""
    s = []
    mandala_frame(s, 1)
    cx, cy = 300, 396

    # Twin Crossed Celtic Leaf-Bladed Ceremonial Spears Behind the Shield!
    for sign in (-1, 1):
        s.append(line(cx - sign * 196, 696, cx + sign * 196, 104, sw=4.4))
        # Leaf-shaped spearhead at top tip
        tx, ty = cx + sign * 204, 92
        s.append(poly([(tx, ty), (tx - sign * 38, ty + 20), (tx - sign * 26, ty + 46), (tx - sign * 6, ty + 34)], fill="white", sw=3.2))

    # Monumental Tall Kite / Heater Celtic Warrior Shield Silhouette (y=96..718, x=96..504)!
    left_edge = catmull_open([(300, 96), (168, 122), (102, 212), (118, 434), (186, 608), (300, 718)], 5)
    right_edge = catmull_open([(300, 718), (414, 608), (482, 434), (498, 212), (432, 122), (300, 96)], 5)
    s.append(poly(left_edge + right_edge[1:], fill="white", sw=4.4))

    # Inner Recessed Shield Rim Border Following Kite Silhouette
    left_in = catmull_open([(300, 132), (188, 154), (136, 232), (150, 424), (208, 578), (300, 674)], 5)
    right_in = catmull_open([(300, 674), (392, 578), (450, 424), (464, 232), (412, 154), (300, 132)], 5)
    s.append(poly(left_in + right_in[1:], fill="white", sw=3.0))

    # Bold Heraldic Quartered Cross Bands + Corner Knot Spirals Inside Shield!
    s.append(line(300, 132, 300, 674, sw=3.6))
    s.append(line(142, 344, 458, 344, sw=3.6))
    for qx, qy in ((222, 246), (378, 246), (226, 454), (374, 454)):
        s.append(oval(qx, qy, 42, 42, fill="white", sw=3.0))
        s.append(poly(reg_poly(qx, qy, 28, 3, -90 if qy < 344 else 90), fill="white", sw=2.4))

    # Prominent Central Domed Riveted Shield Boss (Umbo) at (300, 344)!
    s.append(oval(cx, 344, 72, 72, fill="white", sw=4.0))
    s.append(poly(star_pts(cx, 344, 60, 32, 8, 22.5), fill="white", sw=2.8))
    s.append(oval(cx, 344, 30, 30, fill="white", sw=3.0))
    return s


def draw_37_hexagonal_honeycomb_interlace():
    """37. Hexagonal Honeycomb Interlace — 7-cell geometric beehive knotwork with nested star-links."""
    s = []
    mandala_frame(s, 2)
    cx, cy = 300, 400

    # Seven Interlocking Large Geometric Honeycomb Cells (1 Center + 6 Surrounding Ring Cells)!
    cell_r = 96
    centers = [(cx, cy)] + [pt(cx, cy, 152, k * 60 + 30) for k in range(6)]

    # Outer Framing Six-Fold Stepped Silhouette Connecting All 6 Outer Cells
    for hx, hy in centers:
        s.append(poly(reg_poly(hx, hy, cell_r, 6, 0), fill="white", sw=4.0))
        s.append(poly(reg_poly(hx, hy, cell_r * 0.78, 6, 0), fill="white", sw=2.6))

    # Distinct Geometric Knot Star-Links Inside Each of the 7 Honeycomb Cells!
    for idx, (hx, hy) in enumerate(centers):
        if idx == 0:
            # Grand central 12-point honeycomb star medallion
            s.append(poly(star_pts(hx, hy, 68, 34, 12, 0), fill="white", sw=3.0))
            s.append(oval(hx, hy, 30, 30, fill="white", sw=2.8))
        else:
            # Interlaced hexagram & radial knot petals inside each outer cell!
            s.append(poly(reg_poly(hx, hy, 66, 3, -90), fill="none", sw=2.6))
            s.append(poly(reg_poly(hx, hy, 66, 3, 90), fill="none", sw=2.6))
            s.append(oval(hx, hy, 26, 26, fill="white", sw=2.6))
            s.append(oval(hx, hy, 11, 11, fill="white", sw=2.0))

    # Top & Bottom Stepped Hexagon End-Caps Filling Portrait Frame
    for ey in (96, 704):
        s.append(poly(reg_poly(cx, ey, 38, 6, 0), fill="white", sw=3.2))
        s.append(oval(cx, ey, 16, 16, fill="white", sw=2.4))
    return s


def draw_38_claddagh_heart_knot():
    """38. Claddagh Heart Knot Medallion — ornate crowned Celtic heart filled with ribbon loops."""
    s = []
    mandala_frame(s, 3)
    cx = 300

    # Majestic Royal Celtic Crown Floating Above the Heart (y=74..206)!
    s.append(poly([
        (178, 206), (146, 116), (224, 156), (300, 76),
        (376, 156), (454, 116), (422, 206),
    ], fill="white", sw=4.0))
    s.append(rrect(176, 198, 248, 34, 8, fill="white", sw=3.6))
    for bx in (212, 256, 300, 344, 388):
        s.append(oval(bx, 215, 11, 11, fill="white", sw=2.4))
    for jx, jy in ((146, 108), (300, 68), (454, 108)):
        s.append(oval(jx, jy, 14, 14, fill="white", sw=2.8))

    # Monumental Symmetrical Sculpted Celtic Heart Silhouette (y=248..704, x=72..528)!
    left_heart = catmull_open([(300, 326), (242, 244), (126, 244), (74, 348), (112, 496), (204, 616), (300, 706)], 5)
    right_heart = catmull_open([(300, 706), (396, 616), (488, 496), (526, 348), (474, 244), (358, 244), (300, 326)], 5)
    s.append(poly(left_heart + right_heart[1:], fill="white", sw=4.4))

    # Inner Nested Heart Border
    left_in = catmull_open([(300, 362), (252, 286), (154, 286), (114, 368), (146, 486), (222, 586), (300, 662)], 5)
    right_in = catmull_open([(300, 662), (378, 586), (454, 486), (486, 368), (446, 286), (348, 286), (300, 362)], 5)
    s.append(poly(left_in + right_in[1:], fill="white", sw=2.8))

    # Interwoven Celtic Ribbons & Twin Upper-Lobe Spiral Rosettes Inside Heart!
    for lx in (204, 396):
        s.append(oval(lx, 368, 58, 58, fill="white", sw=3.4))
        for k in range(6):
            s.append(petal_poly(lx, 368, 16, 52, k * 60, 22, bulge=0.55, fill="white", sw=2.2))
        s.append(oval(lx, 368, 18, 18, fill="white", sw=2.4))
    # Lower Interlocking Diamond Knot Filling Bottom Point of Heart!
    s.append(poly([(cx, 424), (396, 514), (cx, 626), (204, 514)], fill="white", sw=3.6))
    s.append(oval(cx, 518, 48, 48, fill="white", sw=3.2))
    s.append(poly(star_pts(cx, 518, 36, 16, 8, 0), fill="white", sw=2.4))
    return s


def draw_39_pentagonal_star_knot():
    """39. Pentagonal Five-Fold Star Knot — interwoven 5-pointed Celtic pentagram inside pentagon shield."""
    s = []
    mandala_frame(s, 1)
    cx, cy = 300, 408

    # Bold Outer Five-Sided Pentagon Shield Frame + Five Corner Knot Medallions!
    s.append(poly(reg_poly(cx, cy, 242, 5, -90), fill="white", sw=4.2))
    s.append(poly(reg_poly(cx, cy, 212, 5, -90), fill="white", sw=2.8))

    # Five Interlocking Ribbons Forming a Thick Woven Celtic Pentagram Star!
    verts = reg_poly(cx, cy, 206, 5, -90)
    for i in range(5):
        p1 = verts[i]
        p2 = verts[(i + 2) % 5]
        mid = ((p1[0] + p2[0]) * 0.5, (p1[1] + p2[1]) * 0.5)
        s.append(ribbon([p1, mid, p2], [11, 16, 11], fill="white", sw=3.4))
        s.append(line(p1[0], p1[1], p2[0], p2[1], sw=1.8))

    # Five Outer Shield Leaf Medallions Along Each Flat Pentagon Edge
    for k in range(5):
        mx, my = pt(cx, cy, 146, k * 72 - 54)
        s.append(oval(mx, my, 28, 28, fill="white", sw=2.8))
        s.append(oval(mx, my, 12, 12, fill="white", sw=2.2))

    # Five Vertex Jewel Nodes + Central Pentagonal Knot Flower
    for vx, vy in verts:
        s.append(oval(vx, vy, 18, 18, fill="white", sw=2.8))
    s.append(poly(reg_poly(cx, cy, 68, 5, 90), fill="white", sw=3.6))
    for k in range(5):
        s.append(petal_poly(cx, cy, 18, 62, k * 72 + 90, 26, bulge=0.58, fill="white", sw=2.4))
    s.append(oval(cx, cy, 22, 22, fill="white", sw=2.6))
    return s


def draw_40_infinity_figure_eight_knot():
    """40. Infinity Figure-Eight Knotwork — tall vertical double-loop lemniscate ribbon uniting two knots."""
    s = []
    mandala_frame(s, 0)
    cx = 300

    # Sweeping Monumental Vertical Figure-Eight (Lemniscate) Woven Celtic Ribbon (y=86..714)!
    # Left-to-Right S-Ribbon & Right-to-Left Mirrored S-Ribbon Crossing at (300, 400)!
    ctrl_a = [
        (300, 86), (138, 128), (114, 246), (206, 344), (300, 400),
        (394, 456), (486, 554), (462, 672), (300, 714),
    ]
    ctrl_b = [
        (300, 86), (462, 128), (486, 246), (394, 344), (300, 400),
        (206, 456), (114, 554), (138, 672), (300, 714),
    ]
    s.append(ribbon(ctrl_a, [24, 28, 28, 26, 26, 26, 28, 28, 24], fill="white", sw=4.2))
    s.extend(open_curve(ctrl_a, sw=2.2, steps=6))
    s.append(ribbon(ctrl_b, [24, 28, 28, 26, 26, 26, 28, 28, 24], fill="white", sw=4.2))
    s.extend(open_curve(ctrl_b, sw=2.2, steps=6))

    # TWO LARGE CIRCULAR CELTIC KNOT ROSETTES NESTLED INSIDE UPPER & LOWER LOOPS!
    for lcy, n_petals in ((236, 8), (564, 6)):
        s.append(oval(cx, lcy, 108, 108, fill="white", sw=3.8))
        for k in range(n_petals):
            s.append(petal_poly(cx, lcy, 28, 102, k * (360.0 / n_petals), 180.0 / n_petals * 0.72, bulge=0.58, fill="white", sw=2.6))
        s.append(oval(cx, lcy, 34, 34, fill="white", sw=3.0))
        s.append(oval(cx, lcy, 14, 14, fill="white", sw=2.2))

    # Central Crossing Knot Clasp & Twin Side Leaf Scrolls at Waist (y=400)!
    s.append(poly([(cx, 356), (346, 400), (cx, 444), (254, 400)], fill="white", sw=3.6))
    s.append(oval(cx, 400, 22, 22, fill="white", sw=2.8))
    for sx in (118, 482):
        s.append(poly([(sx, 366), (sx + 34, 400), (sx, 434), (sx - 34, 400)], fill="white", sw=3.0))
    return s


# =============================================================================
# 41–50: MOROCCAN ZELLIGE & ROYAL PAISLEY MEHNDI
# =============================================================================

def draw_41_rub_el_hizb_zellige():
    """41. Rub el Hizb Eight-Point Zellige — overlapping Moroccan squares & glazed corner kite tiles."""
    s = []
    mandala_frame(s, 1)
    cx, cy = 300, 400

    # Four Corner Moroccan Glazed Kite Tiles Filling Square Courtyard Edges!
    for qx, qy in ((118, 152), (482, 152), (118, 648), (482, 648)):
        s.append(poly([(qx, qy - 54), (qx + 48, qy), (qx, qy + 54), (qx - 48, qy)], fill="white", sw=3.2))
        s.append(poly([(qx, qy - 28), (qx + 24, qy), (qx, qy + 28), (qx - 24, qy)], fill="white", sw=2.4))

    # Iconic RUB EL HIZB: Two Monumental Interlaced Double-Border Squares Rotated 45 Degrees!
    s.append(poly(reg_poly(cx, cy, 240, 4, 45), fill="white", sw=4.2))
    s.append(poly(reg_poly(cx, cy, 240, 4, 0), fill="white", sw=4.2))
    # Re-trace inner double-band edges cleanly for authentic Moroccan tile ribbons!
    s.append(poly(reg_poly(cx, cy, 212, 4, 45), fill="none", sw=3.0))
    s.append(poly(reg_poly(cx, cy, 212, 4, 0), fill="none", sw=3.0))

    # Eight Outer Star-Point Arrowhead Zellige Jewels
    for k in range(8):
        px, py = pt(cx, cy, 178, k * 45)
        s.append(poly(reg_poly(px, py, 24, 4, k * 45), fill="white", sw=2.6))

    # Inner Octagonal Courtyard Star & 8 Radiating Moroccan Petal Tiles
    s.append(poly(reg_poly(cx, cy, 136, 8, 22.5), fill="white", sw=3.6))
    for k in range(8):
        s.append(petal_poly(cx, cy, 42, 128, k * 45, 16, bulge=0.52, fill="white", sw=2.8))
    s.append(poly(star_pts(cx, cy, 56, 28, 8, 22.5), fill="white", sw=3.0))
    s.append(oval(cx, cy, 22, 22, fill="white", sw=2.6))
    return s


def draw_42_alhambra_horseshoe_portal():
    """42. Alhambra Horseshoe Arch Portal — Moorish scalloped keyhole doorway with hanging courtyard star."""
    s = []
    mandala_frame(s, 0)
    cx = 300

    # Rectangular Alfiz Carved Plaster Wall Frame Surrounding the Moorish Portal (x=66..534, y=72..728)!
    s.append(rrect(66, 72, 468, 656, 6, fill="white", sw=4.2))
    # Top Horizontal Alhambra Geometric Frieze Band (y=72..148)
    s.append(rrect(66, 72, 468, 76, 4, fill="white", sw=3.4))
    for fx in range(108, 504, 64):
        s.append(poly(reg_poly(fx, 110, 24, 8, 22.5), fill="white", sw=2.4))
        s.append(oval(fx, 110, 10, 10, fill="white", sw=2.0))

    # Classic MOORISH HORSESHOE KEYHOLE ARCH Opening (wraps > 220 degrees inward at spring-line!)
    # Outer scalloped arch beads following horseshoe curve
    for k in range(15):
        ang = 155 + k * (230.0 / 14.0)
        bx, by = pt(cx, 336, 174, ang)
        s.append(oval(bx, by, 22, 22, fill="white", sw=2.8))
    # Main Horseshoe Arch Interior Void + Twin Slender Marble Doorway Columns!
    arch_pts = [(164, 728), (164, 444)]
    for k in range(21):
        ang = 148 + k * (244.0 / 20.0)
        arch_pts.append(pt(cx, 336, 152, ang))
    arch_pts.append((436, 444))
    arch_pts.append((436, 728))
    s.append(poly(arch_pts, fill="white", sw=4.2))
    # Twin carved doorway columns supporting horseshoe shoulders
    for px in (138, 462):
        s.append(rrect(px - 22, 444, 44, 284, 4, fill="white", sw=3.6))
        s.append(rrect(px - 30, 424, 60, 24, 4, fill="white", sw=3.2))

    # Hanging Moroccan Courtyard Star Medallion Suspended Inside the Horseshoe Arch!
    s.append(line(cx, 184, cx, 304, sw=3.0))
    s.append(poly(star_pts(cx, 376, 86, 44, 8, 0), fill="white", sw=3.4))
    s.append(oval(cx, 376, 38, 38, fill="white", sw=2.8))
    # Stepping Courtyard Fountain Basin at Doorway Threshold (y=568..708)
    s.append(poly([(196, 686), (224, 604), (376, 604), (404, 686)], fill="white", sw=3.4))
    s.append(rrect(214, 574, 172, 30, 6, fill="white", sw=3.0))
    s.append(oval(cx, 544, 24, 30, fill="white", sw=2.8))
    return s


def draw_43_twelve_point_girih_mosaic():
    """43. Twelve-Point Girih Tile Mosaic — 12-petal Islamic geometric star & bowtie tessellation."""
    s = []
    mandala_frame(s, 2)
    cx, cy = 300, 400

    # Outer Dodecagonal Framing Border (12-Sided Girih Tile Frame!)
    s.append(poly(reg_poly(cx, cy, 244, 12, 15), fill="white", sw=4.2))

    # Twelve Outer Girih Pentagon/Shield Tiles Arranged Around Perimeter!
    for k in range(12):
        ang = k * 30
        p0 = pt(cx, cy, 152, ang)
        p1 = pt(cx, cy, 188, ang - 13)
        p2 = pt(cx, cy, 234, ang - 8)
        p3 = pt(cx, cy, 234, ang + 8)
        p4 = pt(cx, cy, 188, ang + 13)
        s.append(poly([p0, p1, p2, p3, p4], fill="white", sw=2.8))

    # Twelve Signature Islamic Girih "Bowtie / Elongated Kite" Radiating Tiles!
    for k in range(12):
        ang = k * 30 + 15
        p0 = pt(cx, cy, 78, ang)
        p1 = pt(cx, cy, 126, ang - 11)
        p2 = pt(cx, cy, 194, ang)
        p3 = pt(cx, cy, 126, ang + 11)
        s.append(poly([p0, p1, p2, p3], fill="white", sw=3.0))
        # Inner jewel lozenge inside each girih kite
        p0i = pt(cx, cy, 102, ang)
        p1i = pt(cx, cy, 132, ang - 5.5)
        p2i = pt(cx, cy, 166, ang)
        p3i = pt(cx, cy, 132, ang + 5.5)
        s.append(poly([p0i, p1i, p2i, p3i], fill="white", sw=2.2))

    # Central Twelve-Pointed Islamic Girih Rosette Star!
    s.append(poly(star_pts(cx, cy, 94, 52, 12, 0), fill="white", sw=3.6))
    s.append(poly(reg_poly(cx, cy, 52, 12, 15), fill="white", sw=2.8))
    s.append(poly(star_pts(cx, cy, 42, 20, 6, 0), fill="white", sw=2.6))
    s.append(oval(cx, cy, 16, 16, fill="white", sw=2.4))

    # Upper & Lower Geometric Tile Runner Strips Filling Tall Canvas!
    for ry in (98, 702):
        for rx in range(114, 496, 62):
            s.append(poly([(rx, ry - 26), (rx + 28, ry), (rx, ry + 26), (rx - 28, ry)], fill="white", sw=2.8))
    return s


def draw_44_grand_royal_teardrop_paisley():
    """44. Grand Royal Teardrop Paisley — single monumental curved paisley filled with mehndi bands."""
    s = []
    mandala_frame(s, 3)

    # Floating Mehndi Filigree Droplets & Scallop Petals Orbiting the Monumental Paisley!
    for dx, dy, rot in ((86, 118, -35), (474, 148, 35), (96, 636, -135), (492, 608, 125)):
        s.append(lotus_petal_curved(dx, dy, 0, 52, rot, 22, fill="white", sw=2.6))
        s.append(oval(dx, dy, 11, 11, fill="white", sw=2.2))

    # SINGLE MONUMENTAL CURVED TEARDROP PAISLEY (Boteh) Filling Entire Page (y=86..704)!
    # Outer bulbous right-curving teardrop curling gracefully into an upper-left hooked tip!
    outer_paisley = catmull_open([
        (246, 108), (154, 146), (168, 224), (242, 226), (252, 184),
        (334, 168), (446, 256), (488, 412), (456, 568),
        (356, 686), (224, 694), (118, 608), (94, 466),
        (134, 336), (178, 266), (126, 208), (138, 128), (246, 108),
    ], 5)
    s.append(poly(outer_paisley, fill="white", sw=4.6))

    # Inner Concentric Paisley Band Outline Following Main Bulbous Belly!
    inner_paisley = catmull_open([
        (284, 212), (392, 274), (448, 412), (420, 548),
        (338, 646), (226, 650), (148, 578), (132, 462),
        (178, 344), (284, 212),
    ], 5)
    s.append(poly(inner_paisley, fill="white", sw=3.2))

    # Rich Mehndi Decorative Zones Inside the Paisley Belly!
    # 1. Grand 10-Petal Floral Mehndi Wheel in Lower Bulbous Belly (286, 496)!
    s.append(oval(286, 496, 100, 100, fill="white", sw=3.6))
    for k in range(10):
        s.append(lotus_petal_curved(286, 496, 26, 94, k * 36, 15, fill="white", sw=2.6))
    s.append(oval(286, 496, 30, 30, fill="white", sw=2.8))

    # 2. Curved Swirl Neck Bands & Scalloped Henna Beads Rising Into Hooked Tip!
    for ny, nw in ((354, 92), (308, 70), (264, 46)):
        s.append(oval(288, ny, nw, 20, fill="white", sw=2.8))
    # Decorative henna dots cleanly nestled inside inner paisley belly ring
    for ang in range(-10, 195, 22):
        px, py = pt(286, 496, 120, ang)
        s.append(oval(px, py, 9, 9, fill="white", sw=2.2))
    return s


def draw_45_kissing_twin_paisley_heart():
    """45. Kissing Twin-Paisley Heart — two mirrored leaning paisleys forming a royal bridal crest."""
    s = []
    mandala_frame(s, 1)
    cx = 300

    # Royal Crown Blossom Hovering Between the Two Kissing Paisley Tips (y=88..214)!
    for off, r_len in ((-36, 78), (0, 108), (36, 78)):
        s.append(lotus_petal_curved(cx, 206, 12, r_len, -90 + off, 16, fill="white", sw=3.0))
    s.append(oval(cx, 204, 26, 26, fill="white", sw=3.0))

    # TWO LARGE MIRRORED CURVING PAISLEYS LEANING TOGETHER TO FORM A MAJESTIC HEART CREST!
    for side in (-1, 1):
        # Outer teardrop paisley leaning inward toward (300, 240) at top and meeting at (300, 678) at bottom!
        ctrl = [
            (cx + side * 26, 244),
            (cx + side * 124, 218),
            (cx + side * 218, 304),
            (cx + side * 224, 446),
            (cx + side * 152, 594),
            (cx + side * 14, 686),
            (cx + side * 24, 524),
            (cx + side * 66, 376),
            (cx + side * 26, 244),
        ]
        s.append(poly(catmull_open(ctrl, 5), fill="white", sw=4.2))
        # Inner floral mehndi mandala rosette inside each paisley belly!
        px, py = cx + side * 126, 404
        s.append(oval(px, py, 68, 68, fill="white", sw=3.2))
        for k in range(8):
            s.append(petal_poly(px, py, 18, 62, k * 45, 18, bulge=0.58, fill="white", sw=2.4))
        s.append(oval(px, py, 22, 22, fill="white", sw=2.6))
        # Lower curving tail filigree beads inside each paisley tail
        for ty, tr in ((524, 28), (586, 20), (636, 14)):
            s.append(oval(cx + side * (78 if ty == 524 else (54 if ty == 586 else 32)), ty, tr, tr, fill="white", sw=2.6))

    # Hanging Bridal Mehndi Diamond Pendant Below Meeting Point (y=684..736)
    s.append(poly([(cx, 664), (cx + 28, 702), (cx, 738), (cx - 28, 702)], fill="white", sw=3.2))
    s.append(oval(cx, 702, 10, 10, fill="white", sw=2.2))
    return s


def draw_46_persian_muqarnas_dome():
    """46. Persian Muqarnas Hexagon Dome — honeycomb stalactite vaulted Persian dome star."""
    s = []
    mandala_frame(s, 0)
    cx, cy = 300, 400

    # Concentric 6-Tier Persian Muqarnas Stalactite Vaulted Chevron Rings!
    # Outer circular dome cornice framing hexagonal stalactite tiers
    s.append(oval(cx, cy, 242, 242, fill="white", sw=4.2))

    # Tier 1 (Outer 18 Muqarnas Niche Chevrons)
    for k in range(18):
        ang = k * 20
        p0 = pt(cx, cy, 178, ang - 10)
        p1 = pt(cx, cy, 236, ang)
        p2 = pt(cx, cy, 178, ang + 10)
        p3 = pt(cx, cy, 202, ang)
        s.append(poly([p0, p1, p2, p3], fill="white", sw=2.6))

    # Tier 2 (12 Pointed Stalactite Alcove Cells)
    for k in range(12):
        ang = k * 30 + 15
        s.append(petal_poly(cx, cy, 118, 192, ang, 14, bulge=0.45, fill="white", sw=2.8))

    # Tier 3 (6 Broad Persian Honeycomb Vault Fans)
    for k in range(6):
        ang = k * 60
        p0 = pt(cx, cy, 56, ang)
        p1 = pt(cx, cy, 114, ang - 26)
        p2 = pt(cx, cy, 152, ang)
        p3 = pt(cx, cy, 114, ang + 26)
        s.append(poly([p0, p1, p2, p3], fill="white", sw=3.2))
        # Inner stalactite ridge line
        s.append(line(p0[0], p0[1], p2[0], p2[1], sw=2.2))

    # Central Vault Apex Shamseh Star Sunburst
    s.append(poly(star_pts(cx, cy, 74, 38, 12, 15), fill="white", sw=3.2))
    s.append(oval(cx, cy, 32, 32, fill="white", sw=3.0))
    s.append(poly(reg_poly(cx, cy, 18, 6, 0), fill="white", sw=2.4))

    # Upper & Lower Persian Calligraphy Cartouche Panels
    for cy_c in (98, 702):
        s.append(poly([(146, cy_c), (186, cy_c - 28), (414, cy_c - 28), (454, cy_c), (414, cy_c + 28), (186, cy_c + 28)], fill="white", sw=3.2))
        s.append(oval(cx, cy_c, 16, 16, fill="white", sw=2.4))
    return s


def draw_47_jaipur_jharokha_window():
    """47. Jaipur Jharokha Palace Window — scalloped Rajasthani domed balcony arch & jali lattice."""
    s = []
    mandala_frame(s, 1)
    cx = 300

    # Ornate Rajasthani Curved Bangaldar Roof Canopy & Three Lotus Dome Finials (y=72..218)!
    s.append(poly([(106, 214), (168, 134), (432, 134), (494, 214)], fill="white", sw=4.0))
    for dx, dr in ((194, 34), (300, 46), (406, 34)):
        s.append(oval(dx, 134, dr, dr * 0.85, fill="white", sw=3.4))
        s.append(poly([(dx, 134 - dr - 24), (dx + 10, 134 - dr + 4), (dx - 10, 134 - dr + 4)], fill="white", sw=2.6))

    # Wide Carved Overhanging Eaves Bracket Cornice (y=204..242)
    s.append(rrect(74, 206, 452, 34, 8, fill="white", sw=3.8))

    # Main Palace Jharokha Balcony Columns & Scalloped Cusped Arch Frame (y=240..576)!
    s.append(rrect(98, 240, 404, 336, 4, fill="white", sw=3.8))
    # Twin Carved Rajasthani Columns
    for px in (122, 478):
        s.append(rrect(px - 20, 240, 40, 336, 4, fill="white", sw=3.4))
        for ry in (306, 408, 510):
            s.append(oval(px, ry, 14, 18, fill="white", sw=2.4))

    # Scalloped 7-Cusp Rajasthani Palace Arch Opening + Hanging Floral Toran Garlands!
    for k in range(7):
        ang = 192 + k * (156.0 / 6.0)
        sx, sy = pt(cx, 396, 134, ang)
        s.append(oval(sx, sy, 26, 26, fill="white", sw=2.8))
    # Inner Palace Window Chamber with Pierced Diamond Jali Screen Pattern!
    s.append(rrect(158, 366, 284, 210, 8, fill="white", sw=3.4))
    for jx in (206, 300, 394):
        for jy in (418, 514):
            s.append(poly([(jx, jy - 36), (jx + 36, jy), (jx, jy + 36), (jx - 36, jy)], fill="white", sw=2.6))
            s.append(oval(jx, jy, 12, 12, fill="white", sw=2.0))

    # Corbeled Carved Lotus Balcony Sill Pedestal Below Window (y=576..724)!
    s.append(rrect(76, 576, 448, 44, 6, fill="white", sw=3.8))
    s.append(poly([(106, 620), (146, 718), (454, 718), (494, 620)], fill="white", sw=3.8))
    for bx in (176, 258, 342, 424):
        s.append(lotus_petal_curved(bx, 622, 4, 84, 90, 20, fill="white", sw=2.6))
    return s


def draw_48_moroccan_pierced_lantern():
    """48. Moroccan Brass Pierced Lantern — tall hanging Marrakesh palace lantern & pierced star cutouts."""
    s = []
    mandala_frame(s, 3)
    cx = 300

    # Hanging Brass Chain & Ceiling Ring at Top (y=58..134)
    s.append(oval(cx, 84, 22, 22, fill="white", sw=3.4))
    s.append(rrect(cx - 8, 104, 16, 38, 6, fill="white", sw=3.0))

    # Pierced Onion-Dome Brass Lantern Cupola Crown (y=138..286)!
    left_dome = catmull_open([(cx, 136), (254, 168), (192, 218), (138, 286)], 5)
    right_dome = catmull_open([(462, 286), (408, 218), (346, 168), (cx, 136)], 5)
    s.append(poly(left_dome + right_dome, fill="white", sw=4.2))
    # Decorative pierced teardrops around lantern dome
    for dx in (218, 300, 382):
        s.append(oval(dx, 242, 18, 28, fill="white", sw=2.6))

    # Three-Facet Tall Hexagonal Lantern Body (Center Panel + Two Angled Side Panels, y=286..576)!
    s.append(rrect(126, 284, 348, 28, 8, fill="white", sw=3.8))
    s.append(rrect(126, 566, 348, 28, 8, fill="white", sw=3.8))
    # Center wide glass panel (x=208..392)
    s.append(rrect(208, 312, 184, 254, 4, fill="white", sw=4.0))
    # Left & Right angled glass panels (x=136..208 & x=392..464)
    s.append(rrect(136, 312, 72, 254, 4, fill="white", sw=3.6))
    s.append(rrect(392, 312, 72, 254, 4, fill="white", sw=3.6))

    # Ornate Pierced Moroccan Star & Arch Lattice Inside All Three Lantern Glass Panels!
    s.append(poly(pointed_arch_pts(cx, 554, 74, 404, 330), fill="white", sw=3.2))
    s.append(poly(star_pts(cx, 444, 58, 28, 8, 0), fill="white", sw=2.8))
    s.append(oval(cx, 444, 22, 22, fill="white", sw=2.4))
    for sx in (172, 428):
        for sy in (364, 440, 516):
            s.append(poly([(sx, sy - 28), (sx + 22, sy), (sx, sy + 28), (sx - 22, sy)], fill="white", sw=2.4))
            s.append(oval(sx, sy, 8, 8, fill="white", sw=2.0))

    # Tapered Pierced Brass Lantern Bottom Cone & Silk Hanging Tassel (y=594..736)!
    s.append(poly([(152, 594), (448, 594), (336, 682), (264, 682)], fill="white", sw=3.8))
    s.append(oval(cx, 636, 28, 22, fill="white", sw=2.6))
    s.append(poly([(cx, 682), (cx + 22, 734), (cx - 22, 734)], fill="white", sw=3.2))
    return s


def draw_49_diagonal_zellige_carpet():
    """49. Diagonal Zellige Diamond Carpet — interlocking star-and-cross Moroccan glazed tile grid."""
    s = []
    mandala_frame(s, 0)

    # Full-Page Moroccan Glazed Tile Carpet Border (x=66..534, y=72..728)!
    s.append(rrect(66, 72, 468, 656, 8, fill="white", sw=4.2))
    s.append(rrect(88, 94, 424, 612, 6, fill="white", sw=2.8))

    # Authentic Moroccan Star-and-Cross Tessellation Grid (3x4 Grid of 8-Point Stars + Crosses)!
    # Grid nodes for 8-Pointed Zellige Stars
    for row in range(3):
        for col in range(2):
            sx = 194 + col * 212
            sy = 198 + row * 202
            s.append(poly(star_pts(sx, sy, 76, 44, 8, 22.5), fill="white", sw=3.2))
            s.append(poly(reg_poly(sx, sy, 42, 8, 22.5), fill="white", sw=2.4))
            s.append(oval(sx, sy, 18, 18, fill="white", sw=2.2))

    # Interlocking Moroccan Cross-Tiles Centered Between Every 4 Stars!
    for cy_c in (299, 501):
        cx_c = 300
        s.append(poly([
            (cx_c - 26, cy_c - 72), (cx_c + 26, cy_c - 72),
            (cx_c + 26, cy_c - 26), (cx_c + 72, cy_c - 26),
            (cx_c + 72, cy_c + 26), (cx_c + 26, cy_c + 26),
            (cx_c + 26, cy_c + 72), (cx_c - 26, cy_c + 72),
            (cx_c - 26, cy_c + 26), (cx_c - 72, cy_c + 26),
            (cx_c - 72, cy_c - 26), (cx_c - 26, cy_c - 26),
        ], fill="white", sw=3.2))
        s.append(poly([(cx_c, cy_c - 32), (cx_c + 32, cy_c), (cx_c, cy_c + 32), (cx_c - 32, cy_c)], fill="white", sw=2.4))

    # Side Half-Diamond Accent Tiles Completing the Authentic Zellige Wall Mosaic
    for sy in (299, 501):
        for sx in (118, 482):
            s.append(poly([(sx, sy - 42), (sx + 26, sy), (sx, sy + 42), (sx - 26, sy)], fill="white", sw=2.6))
    return s


def draw_50_mughal_peacock_arch_crest():
    """50. Mughal Peacock-Arch Floral Crest — cusped onion-dome arch enclosing symmetrical lotus urn."""
    s = []
    mandala_frame(s, 2)
    cx = 300

    # Tall Mughal Cusped Onion-Dome Taj Portal Arch Frame (y=68..728, x=72..528)!
    left_arch = catmull_open([(76, 726), (76, 326), (112, 224), (218, 158), (300, 72)], 6)
    right_arch = catmull_open([(300, 72), (382, 158), (488, 224), (524, 326), (524, 726)], 6)
    s.append(poly(left_arch + right_arch[1:], fill="white", sw=4.4))

    # Inner Scalloped Mughal Cusps Lining Upper Arch Curve
    for side in (-1, 1):
        for bx, by in ((cx + side * 64, 152), (cx + side * 126, 202), (cx + side * 174, 272)):
            s.append(oval(bx, by, 28, 28, fill="white", sw=2.8))

    # Sculpted Royal Mughal Floral Urn (Kalash Vase) Resting at Bottom Center (y=534..704)!
    s.append(poly([(226, 704), (246, 666), (354, 666), (374, 704)], fill="white", sw=3.6))
    s.append(oval(cx, 608, 76, 64, fill="white", sw=4.0))
    s.append(rrect(254, 526, 92, 34, 8, fill="white", sw=3.4))
    # Ornate lotus petals wrapping the urn belly
    for k in range(5):
        ang = 54 + k * 18
        s.append(petal_poly(cx, 558, 16, 98, ang, 10, bulge=0.55, fill="white", sw=2.4))

    # Symmetrical Tree-of-Life Blooming Mughal Floral Vine & Twin Paisley Plumes Rising From Urn!
    # Central tall vertical stem culminating in grand royal crown lotus at (300, 266)!
    s.append(ribbon([(cx, 526), (cx, 288)], [10, 6], fill="white", sw=3.2))
    for ang, r_len in ((-90, 118), (-124, 96), (-56, 96), (-154, 72), (-26, 72)):
        s.append(lotus_petal_curved(cx, 314, 16, r_len, ang, 15, fill="white", sw=2.8))
    s.append(oval(cx, 312, 28, 28, fill="white", sw=2.8))

    # Twin Mirrored Sweeping Floral Branches & Peacock-Eye Paisley Blooms (Left & Right)!
    for side in (-1, 1):
        ctrl = [(cx, 486), (cx + side * 88, 464), (cx + side * 144, 396), (cx + side * 116, 326)]
        s.append(ribbon(ctrl, [9, 8, 7, 4], fill="white", sw=2.8))
        # Large mirrored Mughal paisley bloom on each branch
        px, py = cx + side * 124, 374
        s.append(oval(px, py, 48, 56, fill="white", sw=3.4))
        s.append(oval(px, py, 28, 34, fill="white", sw=2.6))
        s.append(oval(px, py, 12, 14, fill="white", sw=2.2))
        # Lower flanking garden rosebud
        rx, ry = cx + side * 136, 514
        s.append(oval(rx, ry, 34, 34, fill="white", sw=3.0))
        s.append(poly(star_pts(rx, ry, 24, 12, 6, 0), fill="white", sw=2.2))
    return s


PART_1B_ITEMS = [
    ("Navigator Sextant Compass Rose", "Celestial Astrolabes & Clocks", draw_26_navigator_sextant_compass),
    ("Spiral Galaxy Pinwheel Vortex", "Celestial Astrolabes & Clocks", draw_27_spiral_galaxy_vortex),
    ("Triple-Moon Phases Vertical Pillar", "Celestial Astrolabes & Clocks", draw_28_triple_moon_vertical_pillar),
    ("Garden Sundial Gnomon Plate", "Celestial Astrolabes & Clocks", draw_29_garden_sundial_gnomon),
    ("Constellation Octagon Sky-Dome", "Celestial Astrolabes & Clocks", draw_30_constellation_octagon_dome),
    ("Triskelion Three-Spiral Vortex", "Celtic Knots & Interlace Shields", draw_31_triskelion_spiral_vortex),
    ("Triquetra Sacred Trinity Knot", "Celtic Knots & Interlace Shields", draw_32_triquetra_trinity_knot),
    ("Celtic High-Cross Ringed Wheel", "Celtic Knots & Interlace Shields", draw_33_celtic_high_cross_wheel),
    ("Viking Vegvisir Rune Compass", "Celtic Knots & Interlace Shields", draw_34_viking_vegvisir_compass),
    ("Four-Corner Carpet Page Knot", "Celtic Knots & Interlace Shields", draw_35_four_corner_carpet_knot),
    ("Diamond Celtic Warrior Shield", "Celtic Knots & Interlace Shields", draw_36_diamond_celtic_warrior_shield),
    ("Hexagonal Honeycomb Interlace", "Celtic Knots & Interlace Shields", draw_37_hexagonal_honeycomb_interlace),
    ("Claddagh Heart Knot Medallion", "Celtic Knots & Interlace Shields", draw_38_claddagh_heart_knot),
    ("Pentagonal Five-Fold Star Knot", "Celtic Knots & Interlace Shields", draw_39_pentagonal_star_knot),
    ("Infinity Figure-Eight Knotwork", "Celtic Knots & Interlace Shields", draw_40_infinity_figure_eight_knot),
    ("Rub el Hizb Eight-Point Zellige", "Moroccan Zellige & Royal Paisley", draw_41_rub_el_hizb_zellige),
    ("Alhambra Horseshoe Arch Portal", "Moroccan Zellige & Royal Paisley", draw_42_alhambra_horseshoe_portal),
    ("Twelve-Point Girih Tile Mosaic", "Moroccan Zellige & Royal Paisley", draw_43_twelve_point_girih_mosaic),
    ("Grand Royal Teardrop Paisley", "Moroccan Zellige & Royal Paisley", draw_44_grand_royal_teardrop_paisley),
    ("Kissing Twin-Paisley Heart", "Moroccan Zellige & Royal Paisley", draw_45_kissing_twin_paisley_heart),
    ("Persian Muqarnas Hexagon Dome", "Moroccan Zellige & Royal Paisley", draw_46_persian_muqarnas_dome),
    ("Jaipur Jharokha Palace Window", "Moroccan Zellige & Royal Paisley", draw_47_jaipur_jharokha_window),
    ("Moroccan Brass Pierced Lantern", "Moroccan Zellige & Royal Paisley", draw_48_moroccan_pierced_lantern),
    ("Diagonal Zellige Diamond Carpet", "Moroccan Zellige & Royal Paisley", draw_49_diagonal_zellige_carpet),
    ("Mughal Peacock-Arch Floral Crest", "Moroccan Zellige & Royal Paisley", draw_50_mughal_peacock_arch_crest),
]
