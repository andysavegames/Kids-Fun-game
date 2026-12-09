#!/usr/bin/env python3
"""
Hard Bundle 16: Intricate Mandalas 2 — Master Collection
PART 1A (Drawings 1–25 of 100):
  - 1–10: Cathedral Rose Windows & Gothic Medallions
  - 11–20: Sacred Lotuses & Temple Yantras
  - 21–25: Celestial Astrolabes & Cosmic Clocks (First 5)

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
    smooth_poly,
    star_pts,
)


def mandala_frame(s, style=0):
    """Distinct decorative framing tailored to sacred-geometry coloring pages."""
    s.append(rrect(22, 22, 556, 756, 18, fill="white", sw=4.0))
    if style == 0:
        s.append(rrect(36, 36, 528, 728, 12, fill="none", sw=2.2))
    elif style == 1:
        s.append(rrect(36, 36, 528, 728, 10, fill="none", sw=2.2))
        for cx, cy in ((58, 58), (542, 58), (58, 742), (542, 742)):
            s.append(poly(reg_poly(cx, cy, 15, 4, 0), fill="white", sw=2.2))
            s.append(oval(cx, cy, 5, 5, fill="white", sw=1.8))
    elif style == 2:
        s.append(rrect(36, 36, 528, 728, 16, fill="none", sw=2.2))
        for cx, cy in ((60, 60), (540, 60), (60, 740), (540, 740)):
            s.append(oval(cx, cy, 14, 14, fill="white", sw=2.2))
            s.append(oval(cx, cy, 6, 6, fill="white", sw=1.8))
    elif style == 3:
        s.append(line(210, 44, 390, 44, sw=2.4))
        s.append(line(210, 756, 390, 756, sw=2.4))
        s.append(oval(300, 44, 8, 8, fill="white", sw=2.2))
        s.append(oval(300, 756, 8, 8, fill="white", sw=2.2))


def pt(cx, cy, r, deg):
    rad = math.radians(deg)
    return (cx + r * math.cos(rad), cy + r * math.sin(rad))


def petal_poly(cx, cy, r_in, r_out, deg, half_spread_deg, bulge=0.55, fill="white", sw=2.8):
    """Crisp pointed or almond gothic/lotus petal strictly anchored at r_in..r_out."""
    p0 = pt(cx, cy, r_in, deg)
    p1 = pt(cx, cy, r_in + (r_out - r_in) * bulge, deg - half_spread_deg)
    p2 = pt(cx, cy, r_out, deg)
    p3 = pt(cx, cy, r_in + (r_out - r_in) * bulge, deg + half_spread_deg)
    return poly([p0, p1, p2, p3], fill=fill, sw=sw)


def lotus_petal_curved(cx, cy, r_in, r_out, deg, half_spread_deg, fill="white", sw=2.8):
    """Curved lotus petal built via catmull_open sides so tip stays crisp and never overshoots."""
    r_mid1 = r_in + (r_out - r_in) * 0.35
    r_mid2 = r_in + (r_out - r_in) * 0.72
    left_ctrl = [
        pt(cx, cy, r_in, deg - half_spread_deg * 0.35),
        pt(cx, cy, r_mid1, deg - half_spread_deg),
        pt(cx, cy, r_mid2, deg - half_spread_deg * 0.72),
        pt(cx, cy, r_out, deg),
    ]
    right_ctrl = [
        pt(cx, cy, r_out, deg),
        pt(cx, cy, r_mid2, deg + half_spread_deg * 0.72),
        pt(cx, cy, r_mid1, deg + half_spread_deg),
        pt(cx, cy, r_in, deg + half_spread_deg * 0.35),
    ]
    pts = catmull_open(left_ctrl, 4) + catmull_open(right_ctrl, 4)[1:]
    return poly(pts, fill=fill, sw=sw)


def pointed_arch_pts(cx, y_base, half_w, y_spring, y_apex):
    """Crisp gothic pointed arch polygon strictly inside [cx-half_w, cx+half_w]."""
    left_ctrl = [
        (cx - half_w, y_spring),
        (cx - half_w * 0.88, y_spring - (y_spring - y_apex) * 0.48),
        (cx - half_w * 0.42, y_spring - (y_spring - y_apex) * 0.84),
        (cx, y_apex),
    ]
    right_ctrl = [
        (cx, y_apex),
        (cx + half_w * 0.42, y_spring - (y_spring - y_apex) * 0.84),
        (cx + half_w * 0.88, y_spring - (y_spring - y_apex) * 0.48),
        (cx + half_w, y_spring),
    ]
    pts = [(cx - half_w, y_base)] + catmull_open(left_ctrl, 5) + catmull_open(right_ctrl, 5)[1:] + [(cx + half_w, y_base)]
    return pts


def trefoil_at(s, cx, cy, r, sw=2.4):
    """Small crisp 3-lobe gothic trefoil ornament."""
    for k in range(3):
        px, py = pt(cx, cy, r * 0.48, k * 120 - 90)
        s.append(oval(px, py, r * 0.56, r * 0.56, fill="white", sw=sw))
    s.append(oval(cx, cy, r * 0.36, r * 0.36, fill="white", sw=sw * 0.85))


# =============================================================================
# 1–10: CATHEDRAL ROSE WINDOWS & GOTHIC MEDALLIONS
# =============================================================================

def draw_01_notre_dame_grand_rose():
    """1. Notre Dame Grand Rose Window — 12-spoke cathedral stained-glass wheel in masonry square."""
    s = []
    mandala_frame(s, 1)
    cx, cy = 300, 400

    # Square Cathedral Stone Masonry Surround + 4 Spandrel Trefoil Medallions!
    s.append(rrect(58, 158, 484, 484, 8, fill="white", sw=3.8))
    for sx, sy in ((108, 208), (492, 208), (108, 592), (492, 592)):
        s.append(oval(sx, sy, 36, 36, fill="white", sw=3.0))
        trefoil_at(s, sx, sy, 22, sw=2.2)

    # Outer Carved Stone Rose Rim + 24 Scalloped Cusp Circles
    s.append(oval(cx, cy, 232, 232, fill="white", sw=4.2))
    s.append(oval(cx, cy, 212, 212, fill="white", sw=3.0))
    for k in range(24):
        px, py = pt(cx, cy, 190, k * 15)
        s.append(oval(px, py, 19, 19, fill="white", sw=2.4))

    # Twelve Gothic Lancet Spokes with Inner Quatrefoil Medallions
    s.append(oval(cx, cy, 166, 166, fill="white", sw=3.4))
    for k in range(12):
        ang = k * 30
        s.append(petal_poly(cx, cy, 52, 162, ang, 11.5, bulge=0.66, fill="white", sw=2.8))
        qx, qy = pt(cx, cy, 118, ang)
        s.append(oval(qx, qy, 13, 13, fill="white", sw=2.2))
        s.append(line(*pt(cx, cy, 52, ang + 15), *pt(cx, cy, 166, ang + 15), sw=2.4))

    # Central Twelve-Petal Rose Boss
    s.append(oval(cx, cy, 62, 62, fill="white", sw=3.4))
    s.append(poly(star_pts(cx, cy, 52, 26, 12, 0), fill="white", sw=2.6))
    s.append(oval(cx, cy, 22, 22, fill="white", sw=2.6))
    return s


def draw_02_twin_spire_gothic_altar():
    """2. Twin-Spire Gothic Altar Arch — tall pointed cathedral window with rose & 3 lancets."""
    s = []
    mandala_frame(s, 3)

    # Tall Outer Pointed Gothic Stone Frame Arch (y=68..732)
    s.append(poly(pointed_arch_pts(300, 732, 232, 310, 68), fill="white", sw=4.2))
    s.append(poly(pointed_arch_pts(300, 714, 208, 314, 96), fill="white", sw=3.0))

    # Upper Cathedral Rose Medallion Nested Under Pointed Apex (cy=268)
    rcx, rcy = 300, 268
    s.append(oval(rcx, rcy, 108, 108, fill="white", sw=3.6))
    for k in range(8):
        s.append(petal_poly(rcx, rcy, 34, 102, k * 45, 16, bulge=0.62, fill="white", sw=2.6))
    s.append(oval(rcx, rcy, 38, 38, fill="white", sw=3.0))
    s.append(poly(star_pts(rcx, rcy, 30, 14, 8, 22.5), fill="white", sw=2.2))

    # Two Corner Quatrefoil Lights Flanking the Rose Apex
    for sx in (152, 448):
        s.append(oval(sx, 348, 30, 30, fill="white", sw=2.8))
        s.append(poly(reg_poly(sx, 348, 20, 4, 0), fill="white", sw=2.2))

    # Horizontal Stone Transom Bar Separating Upper Rose & Lower Triple Lancets
    s.append(rrect(94, 396, 412, 24, 4, fill="white", sw=3.4))

    # Three Tall Gothic Pointed Lancet Stained-Glass Windows Below!
    for lx, hw in ((166, 56), (300, 62), (434, 56)):
        s.append(poly(pointed_arch_pts(lx, 704, hw, 488, 434), fill="white", sw=3.4))
        # Diamond leaded stained-glass lattice inside each lancet!
        for dy in (514, 578, 642):
            s.append(poly([(lx, dy - 28), (lx + hw * 0.72, dy), (lx, dy + 28), (lx - hw * 0.72, dy)], fill="white", sw=2.4))
        s.append(oval(lx, 474, 16, 16, fill="white", sw=2.2))
    return s


def draw_03_quatrefoil_cloister_glass():
    """3. Quatrefoil Cloister Stained Glass — giant 4-lobe gothic cross medallion with diamond mullions."""
    s = []
    mandala_frame(s, 0)
    cx, cy = 300, 400

    # Giant Tilted Background Diamond Frame Behind Quatrefoil!
    s.append(poly([(cx, 78), (534, cy), (cx, 722), (66, cy)], fill="white", sw=3.8))
    s.append(poly([(cx, 108), (506, cy), (cx, 692), (94, cy)], fill="white", sw=2.6))

    # Four Huge Overlapping Cardinal Circular Lobes Forming Monumental Gothic Quatrefoil!
    lobe_centers = [(cx, cy - 134), (cx + 134, cy), (cx, cy + 134), (cx - 134, cy)]
    for lx, ly in lobe_centers:
        s.append(oval(lx, ly, 114, 114, fill="white", sw=4.0))
        s.append(oval(lx, ly, 92, 92, fill="white", sw=2.6))
        # 6-petal rosette inside each cardinal lobe!
        for k in range(6):
            s.append(petal_poly(lx, ly, 24, 86, k * 60, 20, bulge=0.6, fill="white", sw=2.4))
        s.append(oval(lx, ly, 26, 26, fill="white", sw=2.4))

    # Four Diagonal Corner Foil Jewels Nestled Between Lobes
    for ang in (45, 135, 225, 315):
        px, py = pt(cx, cy, 168, ang)
        s.append(poly(reg_poly(px, py, 34, 4, ang), fill="white", sw=2.8))
        s.append(oval(px, py, 14, 14, fill="white", sw=2.2))

    # Central Crossing Boss Medallion
    s.append(oval(cx, cy, 98, 98, fill="white", sw=4.0))
    s.append(poly(star_pts(cx, cy, 86, 44, 8, 0), fill="white", sw=2.8))
    s.append(oval(cx, cy, 42, 42, fill="white", sw=2.8))
    s.append(poly(reg_poly(cx, cy, 24, 4, 45), fill="white", sw=2.4))
    return s


def draw_04_octagonal_vault_boss():
    """4. Octagonal Vault Boss Rosette — 8-sided cathedral ceiling groin-rib star vault."""
    s = []
    mandala_frame(s, 2)
    cx, cy = 300, 400

    # Tall Octagonal Cathedral Ceiling Frame with Chamfered Outer Ribbing
    s.append(poly(reg_poly(cx, cy, 242, 8, 22.5), fill="white", sw=4.2))
    s.append(poly(reg_poly(cx, cy, 218, 8, 22.5), fill="white", sw=2.8))

    # Intersecting Vault Lierne Ribs Connecting Opposite & Skip-2 Vertices (Star Vault!)
    verts = reg_poly(cx, cy, 218, 8, 22.5)
    for i in range(8):
        x1, y1 = verts[i]
        x2, y2 = verts[(i + 3) % 8]
        s.append(line(x1, y1, x2, y2, sw=3.0))
        # Radial vault groin ribs to center
        s.append(line(cx, cy, x1, y1, sw=3.2))

    # Eight Vault Pocket Medallions Between Groin Ribs
    for k in range(8):
        mx, my = pt(cx, cy, 162, k * 45)
        s.append(petal_poly(cx, cy, 98, 206, k * 45, 14, bulge=0.55, fill="white", sw=2.8))
        s.append(oval(mx, my, 16, 16, fill="white", sw=2.2))

    # Sculpted Central Carved Stone Ceiling Boss
    s.append(poly(reg_poly(cx, cy, 102, 8, 0), fill="white", sw=3.6))
    s.append(poly(star_pts(cx, cy, 90, 48, 8, 22.5), fill="white", sw=2.8))
    s.append(oval(cx, cy, 44, 44, fill="white", sw=3.0))
    s.append(oval(cx, cy, 20, 20, fill="white", sw=2.4))

    # Upper & Lower Gothic Ceiling Keystone Cartouches Filling Portrait Canvas!
    for ky in (104, 696):
        s.append(poly([(164, ky), (300, ky - 34), (436, ky), (300, ky + 34)], fill="white", sw=3.2))
        s.append(oval(300, ky, 18, 18, fill="white", sw=2.4))
    return s


def draw_05_venetian_ogee_palace_window():
    """5. Venetian Ogee Palace Window — Doge's Palace S-curved arch tracery & carved balcony."""
    s = []
    mandala_frame(s, 1)

    # Ornate Carved Venetian Balcony Balustrade at Bottom (y=610..722)!
    s.append(rrect(68, 608, 464, 24, 4, fill="white", sw=3.6))
    s.append(rrect(68, 698, 464, 24, 4, fill="white", sw=3.6))
    for bx in range(96, 520, 44):
        s.append(poly([(bx - 12, 632), (bx + 12, 632), (bx + 8, 665), (bx + 14, 698), (bx - 14, 698), (bx - 8, 665)], fill="white", sw=2.6))

    # Sweeping Venetian Ogee Arch Crest (S-Curve Flame Tip at Top y=74!)
    left_ogee = catmull_open([(82, 608), (82, 340), (118, 228), (236, 178), (300, 76)], 6)
    right_ogee = catmull_open([(300, 76), (364, 178), (482, 228), (518, 340), (518, 608)], 6)
    s.append(poly(left_ogee + right_ogee[1:], fill="white", sw=4.2))

    # Inner Twin Interlacing Gothic Venetian Arches + 3 Pierced Quatrefoil Roundels Above!
    for rx, ry, rr in ((300, 212, 48), (192, 294, 42), (408, 294, 42)):
        s.append(oval(rx, ry, rr, rr, fill="white", sw=3.2))
        for k in range(4):
            px, py = pt(rx, ry, rr * 0.44, k * 90)
            s.append(oval(px, py, rr * 0.42, rr * 0.42, fill="white", sw=2.2))
        s.append(oval(rx, ry, rr * 0.25, rr * 0.25, fill="white", sw=2.0))

    # Three Slender Marble Venetian Arcade Columns + Pointed Sub-Arches Below!
    for ax in (164, 300, 436):
        s.append(poly(pointed_arch_pts(ax, 608, 56, 442, 366), fill="white", sw=3.2))
        # Decorative hanging diamond Venetian glass panes inside each arch
        s.append(poly([(ax, 412), (ax + 34, 488), (ax, 566), (ax - 34, 488)], fill="white", sw=2.4))
        s.append(oval(ax, 488, 16, 16, fill="white", sw=2.2))
    return s


def draw_06_chartres_labyrinth_wheel():
    """6. Chartres Labyrinth Path Wheel — medieval stone floor maze with cardinal turn-gates."""
    s = []
    mandala_frame(s, 3)
    cx, cy = 300, 400

    # Outer Scalloped Lunette Cog Ring Around Labyrinth!
    s.append(oval(cx, cy, 240, 240, fill="white", sw=4.0))
    for k in range(20):
        px, py = pt(cx, cy, 232, k * 18)
        s.append(oval(px, py, 14, 14, fill="white", sw=2.4))

    # Seven Concentric Labyrinth Stone Rings with Staggered Path Baffles & Cardinal Cross-Axes!
    radii = [212, 184, 156, 128, 100, 72]
    for r in radii:
        s.append(oval(cx, cy, r, r, fill="white", sw=3.2))

    # Cardinal Labyrinth Turn-Walls & Quadrant Dividers Creating Flood-Fillable Maze Segments
    for k in range(4):
        ang = k * 90
        # Alternating radial wall bars between concentric rings
        for idx in range(len(radii) - 1):
            if (idx + k) % 2 == 0:
                s.append(line(*pt(cx, cy, radii[idx], ang), *pt(cx, cy, radii[idx + 1], ang), sw=3.2))
        # Diagonal secondary labyrinth baffles
        for idx in range(len(radii) - 1):
            if (idx + k) % 2 == 1:
                s.append(line(*pt(cx, cy, radii[idx], ang + 45), *pt(cx, cy, radii[idx + 1], ang + 45), sw=2.8))

    # Central 6-Petal Chartres Rose Sanctuary Heart
    s.append(oval(cx, cy, 72, 72, fill="white", sw=3.6))
    for k in range(6):
        px, py = pt(cx, cy, 34, k * 60)
        s.append(oval(px, py, 24, 24, fill="white", sw=2.6))
    s.append(oval(cx, cy, 22, 22, fill="white", sw=2.6))

    # Bottom Medieval Entrance Portal Path Leading Straight Into Labyrinth!
    s.append(rrect(268, 636, 64, 96, 6, fill="white", sw=3.6))
    s.append(line(300, 636, 300, 732, sw=2.6))
    s.append(poly([(232, 82), (300, 56), (368, 82), (300, 126)], fill="white", sw=3.2))
    return s


def draw_07_triple_lancet_triptych():
    """7. Triple-Lancet Sanctuary Triptych — 3 tall arched cathedral windows under a crowned arch."""
    s = []
    mandala_frame(s, 0)

    # Wide Sculpted Cathedral Altar Base Pedestal (y=674..734)
    s.append(rrect(58, 672, 484, 58, 6, fill="white", sw=3.8))
    for bx in range(86, 520, 68):
        s.append(rrect(bx, 686, 46, 30, 4, fill="white", sw=2.4))

    # Center Tall Majestic Cathedral Arch Panel (x=214..386, y=72..672)
    s.append(poly(pointed_arch_pts(300, 672, 86, 206, 74), fill="white", sw=4.2))
    s.append(oval(300, 212, 54, 54, fill="white", sw=3.2))
    s.append(poly(star_pts(300, 212, 44, 20, 8, 0), fill="white", sw=2.4))
    # Stacked vertical stained-glass medallions down center lancet
    for cy_m in (344, 464, 584):
        s.append(poly([(300, cy_m - 48), (358, cy_m), (300, cy_m + 48), (242, cy_m)], fill="white", sw=3.0))
        s.append(oval(300, cy_m, 22, 22, fill="white", sw=2.4))

    # Twin Flanking Side Lancet Windows (Left x=132, Right x=468, y=156..672)
    for sx in (132, 468):
        s.append(poly(pointed_arch_pts(sx, 672, 68, 274, 158), fill="white", sw=3.8))
        trefoil_at(s, sx, 266, 30, sw=2.4)
        for cy_s in (368, 474, 580):
            s.append(oval(sx, cy_s, 36, 42, fill="white", sw=2.8))
            s.append(poly(reg_poly(sx, cy_s, 22, 4, 0), fill="white", sw=2.2))

    # Twin Upper Pinnacles Crowned with Cross Finials Above Flanking Lancets!
    for sx in (132, 468):
        s.append(poly([(sx - 26, 152), (sx, 78), (sx + 26, 152)], fill="white", sw=3.0))
        s.append(oval(sx, 126, 10, 10, fill="white", sw=2.2))
    return s


def draw_08_hexagonal_lantern_dome():
    """8. Hexagonal Lantern Dome Rose — 6-sided cathedral skylight dome with flying buttress fins."""
    s = []
    mandala_frame(s, 1)
    cx, cy = 300, 400

    # Six External Flying-Buttress Fin Arms Radiating Out From Hexagonal Dome!
    for k in range(6):
        ang = k * 60 + 30
        p1 = pt(cx, cy, 184, ang - 10)
        p2 = pt(cx, cy, 246, ang - 5)
        p3 = pt(cx, cy, 246, ang + 5)
        p4 = pt(cx, cy, 184, ang + 10)
        s.append(poly([p1, p2, p3, p4], fill="white", sw=3.2))
        s.append(oval(*pt(cx, cy, 218, ang), 10, 10, fill="white", sw=2.2))

    # Main Hexagonal Lantern Cornice & Inner Tiered Hexagons
    s.append(poly(reg_poly(cx, cy, 198, 6, 30), fill="white", sw=4.2))
    s.append(poly(reg_poly(cx, cy, 172, 6, 30), fill="white", sw=2.8))

    # Six Ribbed Skylight Dome Sectors with Stained-Glass Chevron Bars
    for k in range(6):
        ang = k * 60 + 30
        s.append(line(cx, cy, *pt(cx, cy, 198, ang), sw=3.2))
        s.append(petal_poly(cx, cy, 56, 164, ang + 30, 18, bulge=0.58, fill="white", sw=2.8))
        # Inner diamond window inside each sector
        mx, my = pt(cx, cy, 118, ang + 30)
        s.append(poly(reg_poly(mx, my, 20, 4, ang + 30), fill="white", sw=2.2))

    # Central Six-Pointed Lantern Star Cupola
    s.append(poly(reg_poly(cx, cy, 68, 6, 0), fill="white", sw=3.6))
    s.append(poly(star_pts(cx, cy, 58, 28, 6, 30), fill="white", sw=2.6))
    s.append(oval(cx, cy, 22, 22, fill="white", sw=2.6))
    return s


def draw_09_diamond_clerestory_prism():
    """9. Diamond Clerestory Prism Window — tall vertical lozenge stained-glass window & rose."""
    s = []
    mandala_frame(s, 2)
    cx, cy = 300, 400

    # Monumental Vertical Gothic Lozenge Diamond Frame Filling Entire Portrait Height!
    s.append(poly([(cx, 66), (538, cy), (cx, 734), (62, cy)], fill="white", sw=4.4))
    s.append(poly([(cx, 102), (506, cy), (cx, 698), (94, cy)], fill="white", sw=3.0))

    # Diagonal Stained-Glass Lead Grid Dividing Outer Diamond into Crisp Rhombuses!
    for frac in (-0.5, 0.0, 0.5):
        # Parallel to top-right / bottom-left edges
        p1 = (cx - 206 * (1 - abs(frac)) + frac * 100, cy - 298 * (1 - abs(frac)) - frac * 145)
        pass
    # Clean symmetrical inner lozenge rings + axial cross mullions
    s.append(line(cx, 102, cx, 698, sw=3.0))
    s.append(line(94, cy, 506, cy, sw=3.0))
    s.append(poly([(cx, 174), (446, cy), (cx, 626), (154, cy)], fill="white", sw=3.4))

    # Four Tall Pointed Glass Medallions in North, South, East, West Diamond Tips!
    for px, py, rx, ry in ((cx, 146, 22, 34), (cx, 654, 22, 34), (132, cy, 28, 20), (468, cy, 28, 20)):
        s.append(oval(px, py, rx, ry, fill="white", sw=2.8))
    # Four Diagonal Stained-Glass Diamond Rosettes in the 4 Slanted Quadrants
    for qx, qy in ((204, 266), (396, 266), (204, 534), (396, 534)):
        s.append(poly([(qx, qy - 44), (qx + 34, qy), (qx, qy + 44), (qx - 34, qy)], fill="white", sw=2.8))
        s.append(oval(qx, qy, 14, 14, fill="white", sw=2.2))

    # Central Radiant Rose Circle Anchoring the Prism Window
    s.append(oval(cx, cy, 118, 118, fill="white", sw=4.0))
    for k in range(10):
        s.append(petal_poly(cx, cy, 36, 112, k * 36, 13, bulge=0.6, fill="white", sw=2.6))
    s.append(oval(cx, cy, 38, 38, fill="white", sw=3.0))
    s.append(poly(reg_poly(cx, cy, 22, 4, 0), fill="white", sw=2.4))
    return s


def draw_10_basilica_wheel_of_fortune():
    """10. Crowned Basilica Wheel of Fortune — elevated stained-glass rose atop twin gothic columns."""
    s = []
    mandala_frame(s, 3)

    # Twin Ornate Fluted Gothic Columns & Triple Arcade Base Supporting Elevated Wheel!
    s.append(rrect(62, 686, 476, 44, 6, fill="white", sw=3.8))
    for px in (118, 482):
        s.append(rrect(px - 28, 446, 56, 240, 6, fill="white", sw=3.6))
        s.append(rrect(px - 38, 430, 76, 22, 5, fill="white", sw=3.2))  # Column capital
        s.append(line(px - 10, 452, px - 10, 686, sw=2.0))
        s.append(line(px + 10, 452, px + 10, 686, sw=2.0))
    # Lower Triple Pointed Arcade Spanning Between Columns
    for ax in (206, 300, 394):
        s.append(poly(pointed_arch_pts(ax, 686, 46, 574, 514), fill="white", sw=3.2))
        s.append(oval(ax, 596, 18, 26, fill="white", sw=2.4))

    # Elevated Grand Wheel of Fortune Rose Window (cx=300, cy=294)!
    cx, cy = 300, 294
    s.append(oval(cx, cy, 186, 186, fill="white", sw=4.2))
    s.append(oval(cx, cy, 162, 162, fill="white", sw=3.0))
    # 8 Turnstile Spokes with Crowned Medallion Nodes on Outer Rim
    for k in range(8):
        ang = k * 45
        s.append(ribbon([pt(cx, cy, 44, ang), pt(cx, cy, 162, ang)], [10, 14], fill="white", sw=2.8))
        nx, ny = pt(cx, cy, 174, ang + 22.5)
        s.append(oval(nx, ny, 16, 16, fill="white", sw=2.4))
    # Central Imperial Sun Hub + Gothic Crown Finial Perched on Top of Wheel (y=68..112)!
    s.append(oval(cx, cy, 56, 56, fill="white", sw=3.4))
    s.append(poly(star_pts(cx, cy, 46, 22, 8, 22.5), fill="white", sw=2.4))
    s.append(poly([(252, 114), (274, 72), (300, 96), (326, 72), (348, 114)], fill="white", sw=3.2))
    return s


# =============================================================================
# 11–20: SACRED LOTUSES & TEMPLE YANTRAS
# =============================================================================

def draw_11_sri_yantra_lotus():
    """11. Sri Yantra Sacred Triangle Lotus — interlocking upward & downward triangles in lotus square."""
    s = []
    mandala_frame(s, 1)
    cx, cy = 300, 400

    # Outer Sacred Bhupura Square Border with 4 Stepped Cardinal Sanctuary Portals!
    s.append(rrect(72, 172, 456, 456, 4, fill="white", sw=4.0))
    for px, py, pw, ph in (
        (238, 134, 124, 42), (238, 624, 124, 42),
        (46, 338, 30, 124), (524, 338, 30, 124),
    ):
        s.append(rrect(px, py, pw, ph, 3, fill="white", sw=3.4))

    # Outer 16-Petal Lotus Ring + Inner 8-Petal Lotus Ring
    s.append(oval(cx, cy, 212, 212, fill="white", sw=3.4))
    for k in range(16):
        s.append(lotus_petal_curved(cx, cy, 162, 210, k * 22.5, 9.5, fill="white", sw=2.4))
    s.append(oval(cx, cy, 164, 164, fill="white", sw=3.2))
    for k in range(8):
        s.append(lotus_petal_curved(cx, cy, 124, 162, k * 45 + 22.5, 18, fill="white", sw=2.6))

    # Sacred Interlocking Sri Yantra Upward & Downward Triangles Inside Central Circle!
    s.append(oval(cx, cy, 126, 126, fill="white", sw=3.4))
    # 4 Upward Triangles + 4 Downward Triangles (transparent interior fill="none" for classic interlocking triangles!)
    for r_tri, rot in ((118, -90), (96, -90), (72, -90), (118, 90), (96, 90), (72, 90)):
        s.append(poly(reg_poly(cx, cy, r_tri, 3, rot), fill="none", sw=2.8))
    # Central Bindu Jewel Point
    s.append(oval(cx, cy, 16, 16, fill="white", sw=2.8))
    return s


def draw_12_tibetan_sand_palace():
    """12. Tibetan Sand Palace Mandala — square sacred courtyard with 4 ornate T-shaped gates."""
    s = []
    mandala_frame(s, 0)
    cx, cy = 300, 400

    # Four Monumental Ornate T-Shaped Cardinal Monastery Gates Projecting Outward!
    # Top & Bottom Gates
    for sign in (-1, 1):
        s.append(poly([
            (256, cy + sign * 190), (344, cy + sign * 190),
            (344, cy + sign * 244), (404, cy + sign * 244),
            (404, cy + sign * 282), (356, cy + sign * 308),
            (244, cy + sign * 308), (196, cy + sign * 282),
            (196, cy + sign * 244), (256, cy + sign * 244),
        ], fill="white", sw=3.6))
        s.append(oval(300, cy + sign * 276, 18, 18, fill="white", sw=2.4))
    # Left & Right Gates
    for sign in (-1, 1):
        s.append(poly([
            (cx + sign * 190, 356), (cx + sign * 190, 444),
            (cx + sign * 224, 444), (cx + sign * 224, 496),
            (cx + sign * 252, 476), (cx + sign * 252, 324),
            (cx + sign * 224, 304), (cx + sign * 224, 356),
        ], fill="white", sw=3.6))

    # Concentric Square Palace Rampart Walls & Four Quadrant Courtyards
    s.append(rrect(110, 210, 380, 380, 4, fill="white", sw=4.2))
    s.append(rrect(134, 234, 332, 332, 4, fill="white", sw=3.0))
    # Diagonal Palace Courtyard Dividers
    s.append(line(134, 234, 466, 566, sw=2.6))
    s.append(line(466, 234, 134, 566, sw=2.6))
    # Corner Courtyard Offering Vases
    for vx, vy in ((174, 274), (426, 274), (174, 526), (426, 526)):
        s.append(oval(vx, vy, 22, 22, fill="white", sw=2.6))
        s.append(oval(vx, vy, 10, 10, fill="white", sw=2.0))

    # Central Circular Lotus Throne Sanctum
    s.append(oval(cx, cy, 126, 126, fill="white", sw=3.8))
    for k in range(8):
        s.append(lotus_petal_curved(cx, cy, 42, 120, k * 45, 19, fill="white", sw=2.8))
    s.append(oval(cx, cy, 44, 44, fill="white", sw=3.0))
    s.append(poly(reg_poly(cx, cy, 24, 4, 45), fill="white", sw=2.4))
    return s


def draw_13_twin_blooming_lotus_chalice():
    """13. Twin Blooming Lotus Chalice — mirrored upper & lower sacred lotus goblets on vertical axis."""
    s = []
    mandala_frame(s, 2)
    cx = 300

    # Ornate Tall Oval Medallion Backing Frame Connecting Both Lotuses
    s.append(oval(cx, 400, 228, 326, fill="white", sw=3.8))
    s.append(oval(cx, 400, 206, 304, fill="white", sw=2.4))

    # Central Jeweled Hourglass Waist Node Joining Upper & Lower Lotuses (y=400)
    s.append(poly([(186, 400), (300, 344), (414, 400), (300, 456)], fill="white", sw=3.6))
    s.append(oval(cx, 400, 42, 42, fill="white", sw=3.2))
    s.append(poly(star_pts(cx, 400, 32, 15, 8, 0), fill="white", sw=2.2))

    # UPPER Blooming Lotus Crown (Opening Upward from y=346 -> y=108!)
    for ang, r_out, spread in ((-90, 232, 16), (-124, 212, 16), (-56, 212, 16), (-154, 174, 15), (-26, 174, 15)):
        s.append(lotus_petal_curved(cx, 348, 22, r_out, ang, spread, fill="white", sw=3.2))
    # Inner foreground lotus crown petals (upper)
    for ang, r_out in ((-108, 164), (-72, 164), (-90, 186)):
        s.append(lotus_petal_curved(cx, 348, 18, r_out, ang, 14, fill="white", sw=2.8))

    # LOWER Mirrored Blooming Lotus Chalice (Opening Downward from y=452 -> y=692!)
    for ang, r_out, spread in ((90, 232, 16), (124, 212, 16), (56, 212, 16), (154, 174, 15), (26, 174, 15)):
        s.append(lotus_petal_curved(cx, 452, 22, r_out, ang, spread, fill="white", sw=3.2))
    for ang, r_out in ((108, 164), (72, 164), (90, 186)):
        s.append(lotus_petal_curved(cx, 452, 18, r_out, ang, 14, fill="white", sw=2.8))

    # Side Hanging Dewdrop Beads at Mid-Height
    for sx in (118, 482):
        s.append(oval(sx, 400, 22, 34, fill="white", sw=2.8))
        s.append(oval(sx, 400, 10, 16, fill="white", sw=2.0))
    return s


def draw_14_crescent_cradled_moon_lotus():
    """14. Crescent-Cradled Moon Lotus — giant sweeping bottom crescent holding rising 9-petal lotus."""
    s = []
    mandala_frame(s, 3)
    cx = 300

    # Radiant Starfield Halo Arch High Above the Blooming Lotus (y=102..240)!
    for k in range(7):
        ang = -165 + k * 25
        sx, sy = pt(cx, 360, 228, ang)
        if 56 <= sx <= 544 and 64 <= sy <= 720:
            s.append(poly(star_pts(sx, sy, 20 if k == 3 else 14, 8 if k == 3 else 6, 8 if k == 3 else 4, 0), fill="white", sw=2.4))

    # Sweeping Lower Crescent Moon Cradle Boat (horizontal crescent curving upward!)
    outer_arc = [pt(cx, 424, 236, ang) for ang in range(18, 163, 12)]
    inner_arc = [pt(cx, 366, 198, ang) for ang in range(158, 21, -12)]
    s.append(poly(outer_arc + inner_arc, fill="white", sw=4.2))
    # Decorative moon craters / filigree medallions along crescent body
    for ang in (48, 70, 90, 110, 132):
        mx, my = pt(cx, 404, 214, ang)
        s.append(oval(mx, my, 15 if ang == 90 else 11, 15 if ang == 90 else 11, fill="white", sw=2.4))

    # Rising Grand 9-Petal Nocturnal Sacred Lotus Cradled Inside Crescent!
    lcy = 486
    for ang, r_out in ((-162, 186), (-18, 186), (-142, 224), (-38, 224), (-118, 256), (-62, 256), (-90, 286)):
        s.append(lotus_petal_curved(cx, lcy, 24, r_out, ang, 13.5, fill="white", sw=3.2))
    # Inner lotus jewel heart resting at moon-basin base
    s.append(oval(cx, lcy - 44, 52, 52, fill="white", sw=3.4))
    s.append(poly(star_pts(cx, lcy - 44, 42, 18, 8, 0), fill="white", sw=2.4))
    s.append(oval(cx, lcy - 44, 16, 16, fill="white", sw=2.2))

    # Hanging Tassel Pendant Dropping Beneath Moon Crescent
    s.append(line(cx, 660, cx, 718, sw=3.0))
    s.append(poly([(cx, 676), (cx + 18, 704), (cx, 732), (cx - 18, 704)], fill="white", sw=2.8))
    return s


def draw_15_pagoda_tier_lotus_tower():
    """15. Pagoda-Tier Temple Lotus Tower — 3-tier stacked vertical lotus stupa spire medallion."""
    s = []
    mandala_frame(s, 1)
    cx = 300

    # Base Carved Stone Lotus Pedestal (y=634..718)
    s.append(rrect(94, 656, 412, 58, 8, fill="white", sw=3.8))
    for bx in range(126, 480, 58):
        s.append(petal_poly(bx + 20, 714, 4, 46, -90, 24, bulge=0.55, fill="white", sw=2.4))

    # TIER 1 (Bottom Broad Lotus Basin, y=496..656)
    s.append(poly([(106, 656), (72, 534), (528, 534), (494, 656)], fill="white", sw=3.8))
    for px in range(118, 496, 62):
        s.append(lotus_petal_curved(px + 20, 650, 8, 126, -90, 18, fill="white", sw=2.8))

    # TIER 2 (Middle Sacred Sanctum Lotus Crown, y=324..534)
    s.append(rrect(134, 466, 332, 68, 8, fill="white", sw=3.6))
    for wx in (176, 258, 342, 424):
        s.append(oval(wx, 500, 20, 22, fill="white", sw=2.4))
    s.append(poly([(144, 466), (112, 356), (488, 356), (456, 466)], fill="white", sw=3.6))
    for px in range(156, 456, 66):
        s.append(lotus_petal_curved(px + 18, 460, 8, 114, -90, 18, fill="white", sw=2.8))

    # TIER 3 (Upper Stupa Bell Dome & Towering Jewel Finial Spire, y=72..356!)
    s.append(oval(cx, 286, 118, 92, fill="white", sw=4.0))
    for k in range(5):
        ang = -150 + k * 30
        s.append(lotus_petal_curved(cx, 344, 18, 124, ang, 13, fill="white", sw=2.6))
    # Stepped Spire Umbrella Discs Reaching Apex!
    for idx, (sy, sw_w) in enumerate(((186, 92), (156, 70), (128, 48), (102, 28))):
        s.append(rrect(cx - sw_w, sy, sw_w * 2, 22, 8, fill="white", sw=3.0))
    s.append(poly([(cx, 62), (cx + 16, 102), (cx - 16, 102)], fill="white", sw=3.0))
    return s


def draw_16_diamond_lotus_banner():
    """16. Diamond Lotus Banner Medallion — tall vertical temple tapestry banner with corner lotus buds."""
    s = []
    mandala_frame(s, 0)
    cx, cy = 300, 400

    # Ornate Carved Wooden Temple Banner Crossbar at Top & Tassel Bar at Bottom!
    s.append(rrect(76, 86, 448, 26, 10, fill="white", sw=3.6))
    s.append(rrect(126, 686, 348, 24, 10, fill="white", sw=3.6))
    for tx in (156, 228, 300, 372, 444):
        s.append(poly([(tx, 710), (tx + 14, 738), (tx - 14, 738)], fill="white", sw=2.6))

    # Hanging Silk Tapestry Panel (x=114..486, y=112..686)
    s.append(rrect(114, 112, 372, 574, 6, fill="white", sw=4.0))
    s.append(rrect(134, 132, 332, 534, 6, fill="white", sw=2.4))

    # Four Corner Blooming Lotus Buds Pointing Inward from Tapestry Corners!
    for bx, by, base_ang in ((144, 144, 45), (456, 144, 135), (456, 656, 225), (144, 656, 315)):
        for off in (-24, 0, 24):
            s.append(lotus_petal_curved(bx, by, 8, 92 if off == 0 else 72, base_ang + off, 12, fill="white", sw=2.6))

    # Tall Central Sacred Lotus Diamond Crest Inside Tapestry
    s.append(poly([(cx, 186), (436, cy), (cx, 614), (164, cy)], fill="white", sw=3.8))
    s.append(oval(cx, cy, 106, 106, fill="white", sw=3.6))
    for k in range(12):
        s.append(petal_poly(cx, cy, 32, 98, k * 30, 12, bulge=0.6, fill="white", sw=2.4))
    s.append(oval(cx, cy, 34, 34, fill="white", sw=2.8))
    return s


def draw_17_sunburst_dharma_wheel():
    """17. Sunburst Dharma Wheel Lotus — 8-spoked temple wheel with flame finials & scalloped heart."""
    s = []
    mandala_frame(s, 2)
    cx, cy = 300, 400

    # Eight Ornate Temple Spear-Flame Finials Projecting Beyond Outer Wheel Rim!
    for k in range(8):
        ang = k * 45
        s.append(lotus_petal_curved(cx, cy, 182, 246, ang, 11, fill="white", sw=3.2))
        # Flanking twin spiral buds around each finial
        for off in (-16, 16):
            bx, by = pt(cx, cy, 206, ang + off)
            s.append(oval(bx, by, 14, 14, fill="white", sw=2.4))

    # Heavy Double Temple Rim Ring + 16 Rivet Beads
    s.append(oval(cx, cy, 192, 192, fill="white", sw=4.2))
    s.append(oval(cx, cy, 158, 158, fill="white", sw=3.4))
    for k in range(16):
        rx, ry = pt(cx, cy, 175, k * 22.5)
        s.append(oval(rx, ry, 10, 10, fill="white", sw=2.2))

    # Eight Sculpted Baluster Spokes Radiating From Lotus Hub
    for k in range(8):
        ang = k * 45
        p_in_l = pt(cx, cy, 52, ang - 7)
        p_mid_l = pt(cx, cy, 104, ang - 13)
        p_out_l = pt(cx, cy, 158, ang - 6)
        p_out_r = pt(cx, cy, 158, ang + 6)
        p_mid_r = pt(cx, cy, 104, ang + 13)
        p_in_r = pt(cx, cy, 52, ang + 7)
        s.append(poly([p_in_l, p_mid_l, p_out_l, p_out_r, p_mid_r, p_in_r], fill="white", sw=3.0))
        # Open-space jewel petal between spokes
        s.append(petal_poly(cx, cy, 74, 144, ang + 22.5, 10, bulge=0.5, fill="white", sw=2.4))

    # Swirling Yin-Yang / Triple-Swirl Temple Hub Medallion
    s.append(oval(cx, cy, 58, 58, fill="white", sw=3.6))
    for k in range(3):
        px, py = pt(cx, cy, 22, k * 120 - 90)
        s.append(oval(px, py, 20, 20, fill="white", sw=2.6))
    s.append(oval(cx, cy, 16, 16, fill="white", sw=2.4))
    return s


def draw_18_water_lily_pond_mandala():
    """18. Water-Lily Pond Ripple Mandala — 3 staggered lotus blooms & notched lily pads in pond rings."""
    s = []
    mandala_frame(s, 3)
    cx, cy = 300, 400

    # Concentric Circular Pond Water Ripples Filling Background Frame
    for r in (244, 210, 174, 136):
        s.append(oval(cx, cy, r, r, fill="none", sw=2.4))

    # Four Large Notched Floating Water-Lily Pads Arranged Around Pond Perimeter!
    pads = [(146, 226, 72, 35), (454, 236, 68, 145), (154, 574, 70, -40), (446, 566, 74, -145)]
    for px, py, pr, notch_ang in pads:
        pts = [(px, py)]
        for step in range(19):
            ang = notch_ang + 22 + step * (316.0 / 18.0)
            pts.append(pt(px, py, pr, ang))
        s.append(poly(pts, fill="white", sw=3.4))
        # Radiating lily-pad leaf veins
        for k in range(6):
            vang = notch_ang + 55 + k * 48
            s.append(line(px, py, *pt(px, py, pr * 0.85, vang), sw=2.0))

    # THREE Staggered Blooming Multi-Petal Water Lilies (Large Center + Upper + Lower Buds)!
    # Main Center Lotus Bloom (300, 400)
    for k in range(10):
        s.append(lotus_petal_curved(cx, cy, 24, 128, k * 36, 15, fill="white", sw=3.2))
    for k in range(10):
        s.append(lotus_petal_curved(cx, cy, 18, 86, k * 36 + 18, 14, fill="white", sw=2.6))
    s.append(oval(cx, cy, 32, 32, fill="white", sw=3.0))

    # Top & Bottom Companion Water-Lily Blossoms (300, 154) & (300, 646)
    for by in (148, 652):
        for k in range(8):
            s.append(lotus_petal_curved(cx, by, 14, 68, k * 45, 17, fill="white", sw=2.8))
        s.append(oval(cx, by, 20, 20, fill="white", sw=2.4))
    return s


def draw_19_hexagram_temple_altar():
    """19. Hexagram Temple Altar Star — bold 6-pointed sacred star with hanging temple corner bells."""
    s = []
    mandala_frame(s, 1)
    cx, cy = 300, 400

    # Four Hanging Temple Bronze Bells in the 4 Corners of the Frame!
    for bx, by in ((108, 128), (492, 128), (108, 672), (492, 672)):
        s.append(poly([(bx - 28, by + 24), (bx - 18, by - 24), (bx + 18, by - 24), (bx + 28, by + 24)], fill="white", sw=3.0))
        s.append(oval(bx, by - 28, 12, 12, fill="white", sw=2.4))
        s.append(oval(bx, by + 30, 10, 10, fill="white", sw=2.4))

    # Outer Scalloped 12-Arch Temple Lotus Halo
    for k in range(12):
        s.append(lotus_petal_curved(cx, cy, 162, 236, k * 30, 13, fill="white", sw=3.0))
    s.append(oval(cx, cy, 198, 198, fill="white", sw=3.8))

    # Monumental Interlaced Six-Pointed Double-Band Sacred Hexagram Star!
    for rot in (-90, 90):
        s.append(poly(reg_poly(cx, cy, 190, 3, rot), fill="none", sw=4.4))
        s.append(poly(reg_poly(cx, cy, 156, 3, rot), fill="none", sw=3.0))

    # Six Jewel Rosettes Inside the 6 Star Tips
    for k in range(6):
        tx, ty = pt(cx, cy, 132, k * 60 - 90)
        s.append(oval(tx, ty, 20, 20, fill="white", sw=2.6))

    # Central Hexagonal Sanctum Lotus Flower
    s.append(poly(reg_poly(cx, cy, 78, 6, 0), fill="white", sw=3.6))
    for k in range(6):
        s.append(petal_poly(cx, cy, 20, 72, k * 60, 22, bulge=0.55, fill="white", sw=2.6))
    s.append(oval(cx, cy, 24, 24, fill="white", sw=2.6))
    return s


def draw_20_sanctuary_bell_crown():
    """20. Ten-Petal Sanctuary Bell Crown — monumental ornate temple bell filled with lotus filigree."""
    s = []
    mandala_frame(s, 0)
    cx = 300

    # Ornate Carved Temple Bell Suspension Beam & Twin Dragon-Scroll Brackets at Top (y=72..148)!
    s.append(rrect(68, 76, 464, 32, 8, fill="white", sw=3.8))
    s.append(oval(cx, 136, 36, 36, fill="white", sw=3.6))
    s.append(oval(cx, 136, 16, 16, fill="white", sw=2.6))

    # Monumental Classic Temple Bronze Bell Silhouette (y=164..664, flared mouth x=82..518)!
    left_bell = catmull_open([(224, 174), (168, 226), (144, 412), (118, 566), (82, 654)], 6)
    right_bell = catmull_open([(518, 654), (482, 566), (456, 412), (432, 226), (376, 174)], 6)
    s.append(poly(left_bell + right_bell, fill="white", sw=4.4))

    # Horizontal Raised Relief Bands Dividing Bell Into Distinct Mandala Coloring Zones!
    s.append(line(152, 266, 448, 266, sw=3.4))
    s.append(line(134, 514, 466, 514, sw=3.4))
    s.append(line(106, 588, 494, 588, sw=3.4))

    # Upper Shoulder Band: Row of Sacred Lotus Petals
    for lx in range(186, 424, 46):
        s.append(petal_poly(lx, 266, 4, 72, -90, 22, bulge=0.55, fill="white", sw=2.4))

    # Center Main Belly of Bell: Grand Ten-Petal Mandala Medallion!
    s.append(oval(cx, 390, 108, 108, fill="white", sw=3.6))
    for k in range(10):
        s.append(lotus_petal_curved(cx, 390, 32, 102, k * 36, 15, fill="white", sw=2.6))
    s.append(oval(cx, 390, 34, 34, fill="white", sw=2.8))

    # Lower Rim Band: Row of Scalloped Temple Jewels + Hanging Bell Clapper Striker!
    for rx in range(138, 470, 54):
        s.append(oval(rx, 552, 18, 18, fill="white", sw=2.6))
    s.append(poly([(106, 654), (164, 608), (226, 654), (300, 608), (374, 654), (436, 608), (494, 654)], fill="none", sw=2.8))
    # Heavy Sculpted Bell Clapper Hanging Below Mouth (y=654..728)
    s.append(rrect(288, 654, 24, 44, 4, fill="white", sw=3.2))
    s.append(oval(cx, 706, 26, 26, fill="white", sw=3.6))
    return s


# =============================================================================
# 21–25: CELESTIAL ASTROLABES & COSMIC CLOCKS (PART 1A)
# =============================================================================

def draw_21_brass_armillary_sphere():
    """21. Brass Armillary Sphere Globe — 3D tilted ecliptic rings mounted on carved astronomical stand."""
    s = []
    mandala_frame(s, 3)
    cx, cy = 300, 328

    # Carved Brass Astronomical Tripod Pedestal Stand Supporting Globe (y=548..728)!
    s.append(rrect(276, 536, 48, 84, 6, fill="white", sw=3.6))
    s.append(poly([(146, 722), (206, 616), (394, 616), (454, 722)], fill="white", sw=4.0))
    s.append(rrect(126, 704, 348, 26, 8, fill="white", sw=3.8))
    s.append(oval(cx, 666, 24, 24, fill="white", sw=2.6))

    # North Polar Finial Pointer Mounted on Upper-Right Rim of Armillary Sphere!
    s.append(poly([pt(cx, cy, 254, -62), pt(cx, cy, 218, -68), pt(cx, cy, 218, -56)], fill="white", sw=2.8))

    # Outer Meridian Ring + Tilted 3D Perspective Brass Ecliptic & Horizon Bands!
    s.append(oval(cx, cy, 218, 218, fill="white", sw=4.2))
    s.append(oval(cx, cy, 192, 192, fill="white", sw=3.2))
    # Graduated degree tick marks around outer brass meridian ring
    for k in range(24):
        s.append(line(*pt(cx, cy, 192, k * 15), *pt(cx, cy, 218, k * 15), sw=2.2))

    # Intersecting 3D Perspective Armillary Elliptical Rings (horizontal, tilted +28, tilted -28, vertical!)
    for rx, ry, rot in ((190, 56, 0), (190, 74, 28), (190, 74, -28), (72, 190, 0)):
        s.append(rot_oval(cx, cy, rx, ry, rot, fill="none", sw=3.4))
        s.append(rot_oval(cx, cy, rx - 14, max(16, ry - 12), rot, fill="none", sw=2.0))

    # Central Golden Sun Earth-Core Sphere + Orbiting Moon Nodes
    s.append(oval(cx, cy, 48, 48, fill="white", sw=3.6))
    s.append(poly(star_pts(cx, cy, 38, 18, 8, 0), fill="white", sw=2.4))
    for mx, my in ((184, 286), (416, 370)):
        s.append(oval(mx, my, 16, 16, fill="white", sw=2.6))
    return s


def draw_22_twin_hemisphere_star_map():
    """22. Twin-Hemisphere Star-Map Diptych — connected northern & southern celestial globes."""
    s = []
    mandala_frame(s, 1)
    cx = 300

    # Four Corner Wind-Cherub Compass Stars in Outer Frame Corners
    for sx, sy in ((102, 114), (498, 114), (102, 686), (498, 686)):
        s.append(poly(star_pts(sx, sy, 34, 14, 8, 0), fill="white", sw=2.6))
        s.append(oval(sx, sy, 10, 10, fill="white", sw=2.0))

    # Central Equatorial Linking Bridge Medallion Joining Top & Bottom Celestial Globes!
    s.append(rrect(126, 374, 348, 52, 12, fill="white", sw=3.6))
    s.append(oval(cx, 400, 38, 38, fill="white", sw=3.2))

    # UPPER HEMISPHERE: Northern Solar Sky Globe (cx=300, cy=224, r=164)!
    cy1 = 224
    s.append(oval(cx, cy1, 164, 164, fill="white", sw=4.2))
    s.append(oval(cx, cy1, 140, 140, fill="white", sw=2.8))
    for k in range(12):
        s.append(line(*pt(cx, cy1, 140, k * 30), *pt(cx, cy1, 164, k * 30), sw=2.2))
    # Latitude/Longitude Sky Grid + Radiant Sunburst Core
    for r_lat in (96, 54):
        s.append(oval(cx, cy1, r_lat, r_lat, fill="none", sw=2.2))
    for k in range(8):
        s.append(line(cx, cy1, *pt(cx, cy1, 140, k * 45), sw=2.2))
    s.append(poly(star_pts(cx, cy1, 64, 30, 12, 0), fill="white", sw=2.8))
    s.append(oval(cx, cy1, 24, 24, fill="white", sw=2.4))

    # LOWER HEMISPHERE: Southern Lunar Sky Globe (cx=300, cy=576, r=164)!
    cy2 = 576
    s.append(oval(cx, cy2, 164, 164, fill="white", sw=4.2))
    s.append(oval(cx, cy2, 140, 140, fill="white", sw=2.8))
    for k in range(12):
        s.append(line(*pt(cx, cy2, 140, k * 30), *pt(cx, cy2, 164, k * 30), sw=2.2))
    # Star-Polygon Constellation Web + Central Crescent Moon!
    s.append(poly(reg_poly(cx, cy2, 132, 6, 0), fill="none", sw=2.4))
    s.append(poly(reg_poly(cx, cy2, 132, 6, 30), fill="none", sw=2.4))
    s.append(crescent_moon_poly(cx - 6, cy2, 58, r_in=46, offset_x=24, offset_y=-6, sw=3.2))
    s.append(poly(star_pts(cx + 38, cy2 - 8, 22, 9, 5, -18), fill="white", sw=2.4))
    return s


def draw_23_clockwork_zodiac_astrolabe():
    """23. Clockwork Zodiac Gear Astrolabe — meshing astronomical brass gears & sighting alidade."""
    s = []
    mandala_frame(s, 0)
    cx, cy = 300, 400

    # Four Meshing Satellite Clockwork Spur Gears Placed Asymmetrically Around Main Astrolabe!
    for gx, gy, gr, teeth in ((124, 174, 58, 10), (476, 184, 52, 8), (118, 626, 54, 8), (476, 616, 62, 10)):
        pts = []
        for k in range(teeth * 2):
            r_use = gr + (12 if k % 2 == 0 else -2)
            pts.append(pt(gx, gy, r_use, k * (180.0 / teeth)))
        s.append(poly(pts, fill="white", sw=3.0))
        s.append(oval(gx, gy, gr * 0.56, gr * 0.56, fill="white", sw=2.4))
        s.append(oval(gx, gy, gr * 0.24, gr * 0.24, fill="white", sw=2.2))

    # Main Toothed Astronomical Brass Astrolabe Dial (r=214)!
    gear_pts = []
    for k in range(48):
        r_use = 224 if k % 2 == 0 else 206
        gear_pts.append(pt(cx, cy, r_use, k * 7.5))
    s.append(poly(gear_pts, fill="white", sw=3.8))
    s.append(oval(cx, cy, 182, 182, fill="white", sw=3.2))
    s.append(oval(cx, cy, 134, 134, fill="white", sw=2.8))

    # Twelve Clockwork Zodiac House Sectors Around Dial Ring
    for k in range(12):
        ang = k * 30
        s.append(line(*pt(cx, cy, 134, ang), *pt(cx, cy, 182, ang), sw=2.4))
        mx, my = pt(cx, cy, 158, ang + 15)
        s.append(oval(mx, my, 12, 12, fill="white", sw=2.0))

    # Off-Center Eccentric Rete Star-Circle Inside Astrolabe (classic medieval astrolabe signature!)
    s.append(oval(cx, cy - 34, 86, 86, fill="none", sw=3.2))
    s.append(oval(cx, cy + 34, 86, 86, fill="none", sw=2.4))

    # Sweeping Diagonal Brass Sighting Rule (Alidade Pointer Bar) Across Entire Dial!
    p1 = pt(cx, cy, 198, -35)
    p2 = pt(cx, cy, 198, 145)
    s.append(ribbon([p1, (cx, cy), p2], [8, 18, 8], fill="white", sw=3.4))
    s.append(oval(cx, cy, 34, 34, fill="white", sw=3.4))
    s.append(oval(cx, cy, 14, 14, fill="white", sw=2.4))
    return s


def draw_24_solar_eclipse_corona():
    """24. Solar Eclipse Corona Burst — 16 alternating wavy & dagger solar rays around eclipsed sun."""
    s = []
    mandala_frame(s, 2)
    cx, cy = 300, 400

    # Sixteen Dramatic Alternating Straight Dagger Rays & Sweeping Flame Rays!
    for k in range(16):
        ang = k * 22.5
        if k % 2 == 0:
            # Long straight crystalline dagger ray reaching r=244!
            p0 = pt(cx, cy, 108, ang - 7)
            p1 = pt(cx, cy, 244, ang)
            p2 = pt(cx, cy, 108, ang + 7)
            s.append(poly([p0, p1, p2], fill="white", sw=3.2))
            s.append(line(*pt(cx, cy, 114, ang), *pt(cx, cy, 232, ang), sw=2.0))
        else:
            # S-curved wavy solar flame ray!
            ctrl = [
                pt(cx, cy, 112, ang),
                pt(cx, cy, 156, ang - 5),
                pt(cx, cy, 196, ang + 5),
                pt(cx, cy, 224, ang),
            ]
            s.append(ribbon(ctrl, [13, 10, 7, 2], fill="white", sw=2.8))

    # Orbiting Planetary Ring Passing Behind Eclipse Corona + 4 Orbital Moons
    s.append(oval(cx, cy, 152, 152, fill="none", sw=2.8))
    for ang in (45, 135, 225, 315):
        px, py = pt(cx, cy, 152, ang)
        s.append(oval(px, py, 16, 16, fill="white", sw=2.6))

    # Dramatic Central Eclipsed Sun & Sculpted Crescent Moon Disc!
    s.append(oval(cx, cy, 114, 114, fill="white", sw=4.2))
    s.append(oval(cx, cy, 94, 94, fill="white", sw=3.0))
    # Crescent Moon Overlapping Sun Core (creating iconic celestial eclipse face!)
    s.append(crescent_moon_poly(cx - 10, cy, 82, r_in=68, offset_x=34, offset_y=0, sw=3.4))
    s.append(poly(star_pts(cx + 42, cy, 24, 10, 8, 0), fill="white", sw=2.4))

    # Top & Bottom Cosmic Eclipse Arcs Filling Vertical Frame Space
    for sign in (-1, 1):
        s.append(arc(cx, cy + sign * 286, 146, 46, 0 if sign > 0 else 180, 180, sw=3.0))
        s.append(poly(star_pts(cx, cy + sign * 308, 22, 9, 4, 0), fill="white", sw=2.4))
    return s


def draw_25_celestial_hourglass_mandala():
    """25. Celestial Hourglass Time Mandala — ornate waisted cosmic hourglass with sun above & moon below."""
    s = []
    mandala_frame(s, 1)
    cx = 300

    # Carved Ornate Astronomical Hourglass Top & Bottom Pedestal Caps (y=72..126, y=674..728)!
    s.append(rrect(94, 74, 412, 34, 10, fill="white", sw=4.0))
    s.append(rrect(126, 108, 348, 22, 6, fill="white", sw=3.2))
    s.append(rrect(126, 670, 348, 22, 6, fill="white", sw=3.2))
    s.append(rrect(94, 692, 412, 34, 10, fill="white", sw=4.0))

    # Twin Tall Fluted Brass Side Pillars Framing the Hourglass!
    for px in (118, 482):
        s.append(rrect(px - 14, 108, 28, 584, 6, fill="white", sw=3.4))
        for py in (224, 400, 576):
            s.append(oval(px, py, 20, 14, fill="white", sw=2.6))

    # Sculpted Waisted Glass Hourglass Bulbs (Upper Bulb y=130..400, Lower Bulb y=400..670)!
    left_glass = catmull_open([(164, 130), (156, 234), (218, 348), (274, 400), (218, 452), (156, 566), (164, 670)], 5)
    right_glass = catmull_open([(436, 670), (444, 566), (382, 452), (326, 400), (382, 348), (444, 234), (436, 130)], 5)
    s.append(poly(left_glass + right_glass, fill="white", sw=4.2))

    # UPPER GLASS CHAMBER: Radiant Day-Sun Mandala Pouring Star-Sand Downward!
    s.append(oval(cx, 232, 82, 82, fill="white", sw=3.2))
    s.append(poly(star_pts(cx, 232, 74, 38, 12, 0), fill="white", sw=2.6))
    s.append(oval(cx, 232, 30, 30, fill="white", sw=2.4))
    # Falling stardust stream through waist
    s.append(line(cx, 314, cx, 504, sw=2.6))
    for sy in (348, 400, 452):
        s.append(oval(cx, sy, 8, 8, fill="white", sw=2.2))

    # LOWER GLASS CHAMBER: Sand Dune Mound Cradling Crescent Moon & Night Stars!
    s.append(poly([(168, 668), (214, 574), (300, 514), (386, 574), (432, 668)], fill="white", sw=3.4))
    s.append(crescent_moon_poly(cx - 8, 608, 46, r_in=36, offset_x=20, offset_y=-6, sw=2.8))
    for sx, sy in ((224, 518), (376, 518), (344, 606)):
        s.append(poly(star_pts(sx, sy, 16, 7, 4, 0), fill="white", sw=2.2))
    return s


PART_1A_ITEMS = [
    ("Notre Dame Grand Rose Window", "Cathedral Rose Windows", draw_01_notre_dame_grand_rose),
    ("Twin-Spire Gothic Altar Arch", "Cathedral Rose Windows", draw_02_twin_spire_gothic_altar),
    ("Quatrefoil Cloister Stained Glass", "Cathedral Rose Windows", draw_03_quatrefoil_cloister_glass),
    ("Octagonal Vault Boss Rosette", "Cathedral Rose Windows", draw_04_octagonal_vault_boss),
    ("Venetian Ogee Palace Window", "Cathedral Rose Windows", draw_05_venetian_ogee_palace_window),
    ("Chartres Labyrinth Path Wheel", "Cathedral Rose Windows", draw_06_chartres_labyrinth_wheel),
    ("Triple-Lancet Sanctuary Triptych", "Cathedral Rose Windows", draw_07_triple_lancet_triptych),
    ("Hexagonal Lantern Dome Rose", "Cathedral Rose Windows", draw_08_hexagonal_lantern_dome),
    ("Diamond Clerestory Prism Window", "Cathedral Rose Windows", draw_09_diamond_clerestory_prism),
    ("Crowned Basilica Wheel of Fortune", "Cathedral Rose Windows", draw_10_basilica_wheel_of_fortune),
    ("Sri Yantra Sacred Triangle Lotus", "Sacred Lotuses & Yantras", draw_11_sri_yantra_lotus),
    ("Tibetan Sand Palace Mandala", "Sacred Lotuses & Yantras", draw_12_tibetan_sand_palace),
    ("Twin Blooming Lotus Chalice", "Sacred Lotuses & Yantras", draw_13_twin_blooming_lotus_chalice),
    ("Crescent-Cradled Moon Lotus", "Sacred Lotuses & Yantras", draw_14_crescent_cradled_moon_lotus),
    ("Pagoda-Tier Temple Lotus Tower", "Sacred Lotuses & Yantras", draw_15_pagoda_tier_lotus_tower),
    ("Diamond Lotus Banner Medallion", "Sacred Lotuses & Yantras", draw_16_diamond_lotus_banner),
    ("Sunburst Dharma Wheel Lotus", "Sacred Lotuses & Yantras", draw_17_sunburst_dharma_wheel),
    ("Water-Lily Pond Ripple Mandala", "Sacred Lotuses & Yantras", draw_18_water_lily_pond_mandala),
    ("Hexagram Temple Altar Star", "Sacred Lotuses & Yantras", draw_19_hexagram_temple_altar),
    ("Ten-Petal Sanctuary Bell Crown", "Sacred Lotuses & Yantras", draw_20_sanctuary_bell_crown),
    ("Brass Armillary Sphere Globe", "Celestial Astrolabes & Clocks", draw_21_brass_armillary_sphere),
    ("Twin-Hemisphere Star-Map Diptych", "Celestial Astrolabes & Clocks", draw_22_twin_hemisphere_star_map),
    ("Clockwork Zodiac Gear Astrolabe", "Celestial Astrolabes & Clocks", draw_23_clockwork_zodiac_astrolabe),
    ("Solar Eclipse Corona Burst", "Celestial Astrolabes & Clocks", draw_24_solar_eclipse_corona),
    ("Celestial Hourglass Time Mandala", "Celestial Astrolabes & Clocks", draw_25_celestial_hourglass_mandala),
]
