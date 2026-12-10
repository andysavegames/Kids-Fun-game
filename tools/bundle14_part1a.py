#!/usr/bin/env python3
"""
Medium Bundle 14: Botanical Gardens & Floral Art — Part 1A (Drawings 1-25)
Categories:
  1-10:  Roses & Peonies
  11-20: Sunflowers & Meadows
  21-25: Tropical & Exotic (first 5)

Every drawing is hand-crafted with a distinct botanical composition, vessel/scene,
crisp outlines, and clean flood-fill regions inside x=36..564, y=36..764.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
    arc as _raw_arc,
    line,
    open_curve,
    oval,
    page_frame as _raw_page_frame,
    poly,
    reg_poly,
    ribbon,
    rot_oval,
    rrect,
    smooth_poly,
    star_pts,
)


def page_frame(style="clean"):
    s = []
    _raw_page_frame(s, style if style in ("clean", "double", "arch", "corners", "medallion", "scroll") else "double")
    return s


def arc(cx, cy, rx, ry, start_deg, end_deg, sw=3.0):
    return _raw_arc(cx, cy, rx, ry, start_deg, end_deg - start_deg, sw=sw)


def cloud_scroll(cx, cy, w, h, sw=2.8):
    """Fluffy rounded botanical cloud or garden bush puff centered at (cx, cy)."""
    pts = []
    bumps = [
        (-0.50, 0.25), (-0.48, -0.08), (-0.30, -0.36), (-0.08, -0.26),
        (0.06, -0.48), (0.28, -0.34), (0.46, -0.10), (0.50, 0.24),
        (0.32, 0.42), (-0.32, 0.42),
    ]
    for bx, by in bumps:
        pts.append(_clamp_pt(cx + bx * w, cy + by * h))
    return smooth_poly(pts, fill="white", sw=sw)


def _clamp_pt(x, y):
    return (max(44, min(556, x)), max(44, min(756, y)))


def _leaf(s, cx, cy, rx, ry, angle_deg, sw=2.6, vein=True):
    """Pointed botanical leaf with optional center midrib vein."""
    rad = math.radians(angle_deg)
    ca, sa = math.cos(rad), math.sin(rad)
    pts = []
    for k in range(12):
        t = k * (2 * math.pi / 12)
        lx = math.cos(t) * rx
        ly = math.sin(t) * ry * (1.0 - 0.25 * abs(math.cos(t)))
        px = cx + lx * ca - ly * sa
        py = cy + lx * sa + ly * ca
        pts.append(_clamp_pt(px, py))
    s.append(poly(pts, fill="white", sw=sw))
    if vein:
        x1, y1 = _clamp_pt(cx - rx * 0.78 * ca, cy - rx * 0.78 * sa)
        x2, y2 = _clamp_pt(cx + rx * 0.78 * ca, cy + rx * 0.78 * sa)
        s.append(line(x1, y1, x2, y2, sw=1.8))


def _rose_bloom(s, cx, cy, r=42, sw=3.0):
    """Layered garden rose with outer scalloped petals & inner spiral cups."""
    # Outer 5 petals
    for i in range(5):
        ang = math.radians(i * 72 - 18)
        px = cx + math.cos(ang) * r * 0.56
        py = cy + math.sin(ang) * r * 0.56
        s.append(rot_oval(px, py, r * 0.54, r * 0.42, i * 72 + 72, fill="white", sw=sw))
    # Mid 5 petals rotated
    for i in range(5):
        ang = math.radians(i * 72 + 18)
        px = cx + math.cos(ang) * r * 0.34
        py = cy + math.sin(ang) * r * 0.34
        s.append(rot_oval(px, py, r * 0.38, r * 0.28, i * 72 + 108, fill="white", sw=sw - 0.4))
    # Inner cup & spiral swirl
    s.append(oval(cx, cy, r * 0.30, r * 0.28, fill="white", sw=sw - 0.5))
    s.append(arc(cx, cy, r * 0.18, r * 0.18, 20, 290, sw=2.2))
    s.append(oval(cx, cy, r * 0.09, r * 0.09, fill="white", sw=2.0))


def _peony_bloom(s, cx, cy, r=52, sw=2.8):
    """Ruffled lush peony with concentric scalloped petals & stamen center."""
    for i in range(8):
        ang = math.radians(i * 45)
        px = cx + math.cos(ang) * r * 0.58
        py = cy + math.sin(ang) * r * 0.58
        s.append(rot_oval(px, py, r * 0.46, r * 0.34, i * 45 + 90, fill="white", sw=sw))
    for i in range(6):
        ang = math.radians(i * 60 + 25)
        px = cx + math.cos(ang) * r * 0.34
        py = cy + math.sin(ang) * r * 0.34
        s.append(rot_oval(px, py, r * 0.34, r * 0.24, i * 60 + 115, fill="white", sw=sw - 0.4))
    s.append(oval(cx, cy, r * 0.24, r * 0.24, fill="white", sw=sw - 0.4))
    for i in range(6):
        ang = math.radians(i * 60)
        s.append(oval(cx + math.cos(ang) * r * 0.12, cy + math.sin(ang) * r * 0.12, 3.5, 3.5, fill="white", sw=1.8))


def _sunflower_head(s, cx, cy, r=68, petals=14, sw=2.8):
    """Radiant sunflower with layered pointed petals & cross-hatched seed disk."""
    for layer, offset_deg in ((0, 0), (1, 180.0 / petals)):
        pr = r * (0.68 if layer == 0 else 0.58)
        pw = r * (0.40 if layer == 0 else 0.34)
        ph = r * (0.17 if layer == 0 else 0.15)
        for i in range(petals):
            ang = i * (360.0 / petals) + offset_deg
            rad = math.radians(ang)
            px = cx + math.cos(rad) * pr
            py = cy + math.sin(rad) * pr
            s.append(rot_oval(px, py, pw, ph, ang, fill="white", sw=sw - (0.3 if layer else 0)))
    disk_r = r * 0.44
    s.append(oval(cx, cy, disk_r, disk_r, fill="white", sw=sw + 0.4))
    s.append(oval(cx, cy, disk_r * 0.78, disk_r * 0.78, fill="white", sw=2.0))
    step = max(12, int(disk_r * 0.42))
    for dx in range(-int(disk_r * 0.55), int(disk_r * 0.56), step):
        h = math.sqrt(max(0.0, (disk_r * 0.74) ** 2 - dx * dx))
        if h > 6:
            s.append(line(cx + dx, cy - h, cx + dx, cy + h, sw=1.5))
            s.append(line(cx - h, cy + dx, cx + h, cy + dx, sw=1.5))


def _daisy_bloom(s, cx, cy, r=32, petals=10, sw=2.4):
    """Crisp meadow daisy with slender radiating petals."""
    for i in range(petals):
        ang = i * (360.0 / petals)
        rad = math.radians(ang)
        px = cx + math.cos(rad) * r * 0.62
        py = cy + math.sin(rad) * r * 0.62
        s.append(rot_oval(px, py, r * 0.44, r * 0.18, ang, fill="white", sw=sw))
    s.append(oval(cx, cy, r * 0.30, r * 0.30, fill="white", sw=sw + 0.3))


def _butterfly(s, cx, cy, scale=1.0, tilt=-15, sw=2.4):
    """Graceful botanical garden butterfly."""
    rad = math.radians(tilt)
    ca, sa = math.cos(rad), math.sin(rad)

    def rot(dx, dy):
        return _clamp_pt(cx + (dx * ca - dy * sa) * scale, cy + (dx * sa + dy * ca) * scale)

    # Upper wings
    ux1, uy1 = rot(-24, -14)
    ux2, uy2 = rot(24, -14)
    s.append(rot_oval(ux1, uy1, 24 * scale, 16 * scale, tilt - 22, fill="white", sw=sw))
    s.append(rot_oval(ux2, uy2, 24 * scale, 16 * scale, tilt + 22, fill="white", sw=sw))
    # Lower wings
    lx1, ly1 = rot(-16, 14)
    lx2, ly2 = rot(16, 14)
    s.append(rot_oval(lx1, ly1, 15 * scale, 13 * scale, tilt + 18, fill="white", sw=sw))
    s.append(rot_oval(lx2, ly2, 15 * scale, 13 * scale, tilt - 18, fill="white", sw=sw))
    # Wing spots
    sx1, sy1 = rot(-25, -14)
    sx2, sy2 = rot(25, -14)
    s.append(oval(sx1, sy1, 7 * scale, 5 * scale, fill="white", sw=1.8))
    s.append(oval(sx2, sy2, 7 * scale, 5 * scale, fill="white", sw=1.8))
    # Body & antennae
    s.append(rot_oval(cx, cy, 5 * scale, 22 * scale, tilt, fill="white", sw=sw))
    a1x, a1y = rot(-4, -22)
    a2x, a2y = rot(-12, -36)
    a3x, a3y = rot(4, -22)
    a4x, a4y = rot(12, -36)
    s.append(line(a1x, a1y, a2x, a2y, sw=1.8))
    s.append(line(a3x, a3y, a4x, a4y, sw=1.8))


def _bow(s, cx, cy, w=88, h=38, sw=3.0):
    """Silk ribbon bow with trailing tails."""
    # Tails
    s.append(poly([(cx - 10, cy + 8), (cx - w * 0.48, cy + h * 1.9), (cx - w * 0.24, cy + h * 1.55), (cx - w * 0.14, cy + h * 2.0), (cx + 2, cy + 12)], fill="white", sw=sw))
    s.append(poly([(cx + 10, cy + 8), (cx + w * 0.48, cy + h * 1.9), (cx + w * 0.24, cy + h * 1.55), (cx + w * 0.14, cy + h * 2.0), (cx - 2, cy + 12)], fill="white", sw=sw))
    # Loops
    s.append(rot_oval(cx - w * 0.34, cy, w * 0.36, h * 0.50, -14, fill="white", sw=sw))
    s.append(rot_oval(cx + w * 0.34, cy, w * 0.36, h * 0.50, 14, fill="white", sw=sw))
    s.append(rot_oval(cx - w * 0.32, cy, w * 0.18, h * 0.22, -14, fill="white", sw=2.0))
    s.append(rot_oval(cx + w * 0.32, cy, w * 0.18, h * 0.22, 14, fill="white", sw=2.0))
    s.append(oval(cx, cy, 14, 14, fill="white", sw=sw))


# ===========================================================================
# CATEGORY 1: ROSES & PEONIES (1 - 10)
# ===========================================================================

def draw_01_classic_garden_rose_bouquet():
    """Hand-wrapped conical kraft paper bouquet brimming with 5 garden roses & bow."""
    s = page_frame("floral")
    # Wrapping paper back flared collar
    s.append(poly([(144, 340), (222, 272), (378, 272), (456, 340), (350, 560), (250, 560)], fill="white", sw=3.6))
    # Leaves radiating behind bouquet
    for lx, ly, ang in ((148, 286, -142), (186, 210, -118), (300, 166, -90), (414, 210, -62), (452, 286, -38), (168, 376, -162), (432, 376, -18)):
        _leaf(s, lx, ly, 44, 20, ang, sw=2.8)
    # 5 Lush Roses arranged in dome
    _rose_bloom(s, 212, 284, r=48, sw=3.0)
    _rose_bloom(s, 388, 284, r=48, sw=3.0)
    _rose_bloom(s, 300, 224, r=52, sw=3.2)
    _rose_bloom(s, 248, 356, r=44, sw=3.0)
    _rose_bloom(s, 352, 356, r=44, sw=3.0)
    # Front folded bouquet cone
    s.append(poly([(164, 388), (300, 444), (436, 388), (336, 678), (264, 678)], fill="white", sw=3.8))
    s.append(poly([(164, 388), (254, 466), (264, 678)], fill="white", sw=2.8))
    s.append(poly([(436, 388), (346, 466), (336, 678)], fill="white", sw=2.8))
    # Stems emerging at bottom
    for sx in (276, 292, 308, 324):
        s.append(rrect(sx - 4, 674, 8, 54, 3, fill="white", sw=2.4))
    # Ribbon band & bow around cone waist
    s.append(rrect(254, 546, 92, 22, 8, fill="white", sw=3.2))
    _bow(s, 300, 560, w=116, h=42, sw=3.2)
    # Small baby's breath dots
    for bx, by in ((164, 240), (242, 184), (358, 184), (436, 240)):
        s.append(oval(bx, by, 8, 8, fill="white", sw=2.0))
    return s


def draw_02_victorian_rose_trellis_arch():
    """Arched wrought-iron garden trellis gate over a cobblestone path framed by climbing roses."""
    s = page_frame("floral")
    # Rolling lawn horizon
    s.append(line(48, 636, 552, 636, sw=3.2))
    # Stone garden path receding under arch
    s.append(poly([(204, 742), (252, 636), (348, 636), (396, 742)], fill="white", sw=3.0))
    for py, pw in ((658, 58), (686, 74), (718, 90)):
        s.append(oval(300, py, pw * 0.42, 10, fill="white", sw=2.2))
        s.append(oval(300 - pw * 0.62, py + 4, pw * 0.22, 8, fill="white", sw=2.0))
        s.append(oval(300 + pw * 0.62, py + 4, pw * 0.22, 8, fill="white", sw=2.0))
    # Outer & inner trellis arch columns
    s.append(rrect(98, 320, 48, 320, 6, fill="white", sw=3.4))
    s.append(rrect(454, 320, 48, 320, 6, fill="white", sw=3.4))
    # Lattice diamonds inside both pillars
    for px in (98, 454):
        for y in range(344, 620, 40):
            s.append(line(px, y, px + 48, y + 36, sw=2.0))
            s.append(line(px + 48, y, px, y + 36, sw=2.0))
    # Semicircular trellis arch top
    s.append(arc(300, 320, 202, 198, 180, 360, sw=4.0))
    s.append(arc(300, 320, 154, 150, 180, 360, sw=3.6))
    for deg in range(195, 355, 22):
        rad = math.radians(deg)
        s.append(line(300 + math.cos(rad) * 154, 320 + math.sin(rad) * 150,
                      300 + math.cos(rad) * 202, 320 + math.sin(rad) * 198, sw=2.2))
    # Wrought-iron low gate doors (slightly ajar)
    s.append(rrect(152, 470, 118, 166, 8, fill="white", sw=3.2))
    s.append(rrect(330, 470, 118, 166, 8, fill="white", sw=3.2))
    for gx in (176, 202, 228, 250, 350, 376, 402, 426):
        s.append(line(gx, 474, gx, 634, sw=2.2))
    s.append(line(152, 548, 270, 548, sw=2.6))
    s.append(line(330, 548, 448, 548, sw=2.6))
    # Climbing roses & leaves crowning the arch
    for lx, ly, ang in ((116, 440, -145), (124, 240, -135), (218, 156, -110), (382, 156, -70), (476, 240, -45), (484, 440, -35)):
        _leaf(s, lx, ly, 36, 16, ang, sw=2.4)
    for rx, ry, rad in ((122, 360, 34), (144, 246, 36), (222, 166, 38), (300, 138, 42), (378, 166, 38), (456, 246, 36), (478, 360, 34)):
        _rose_bloom(s, rx, ry, r=rad, sw=2.6)
    # Distant garden bushes behind gate
    s.append(cloud_scroll(210, 622, 92, 44, sw=2.6))
    s.append(cloud_scroll(390, 622, 92, 44, sw=2.6))
    return s


def draw_03_hero_dewdrop_rose_stem():
    """Dramatic close-up diagonal single long-stem rose with thorns, serrated leaves & dewdrops."""
    s = page_frame("floral")
    # Curved robust stem from bottom-left to upper-right
    s.append(ribbon([(174, 718), (224, 586), (274, 466), (316, 356)], [10, 9, 8, 7], fill="white", sw=3.6))
    # Thorns along stem
    s.append(poly([(204, 626), (176, 616), (212, 600)], fill="white", sw=2.8))
    s.append(poly([(256, 524), (288, 514), (264, 496)], fill="white", sw=2.8))
    s.append(poly([(284, 428), (254, 418), (294, 404)], fill="white", sw=2.8))
    # Branching compound leaves (left cluster + right cluster)
    s.append(line(240, 548, 146, 486, sw=3.0))
    _leaf(s, 118, 468, 58, 28, -146, sw=3.0)
    _leaf(s, 174, 444, 46, 22, -102, sw=2.8)
    _leaf(s, 172, 536, 46, 22, 166, sw=2.8)

    s.append(line(278, 464, 406, 444, sw=3.0))
    _leaf(s, 456, 434, 64, 30, -10, sw=3.0)
    _leaf(s, 376, 396, 46, 22, -52, sw=2.8)
    _leaf(s, 386, 498, 48, 22, 34, sw=2.8)
    # Calyx sepals cradling the giant hero rose
    s.append(poly([(276, 354), (316, 366), (356, 354), (336, 326), (296, 326)], fill="white", sw=3.0))
    _leaf(s, 256, 344, 38, 13, 164, sw=2.6, vein=False)
    _leaf(s, 376, 344, 38, 13, 16, sw=2.6, vein=False)
    # Giant Hero Rose Head
    _rose_bloom(s, 324, 240, r=108, sw=3.6)
    # Small side rosebud leaning left
    s.append(ribbon([(264, 482), (188, 382), (168, 304)], [6, 5, 4], fill="white", sw=2.8))
    s.append(rot_oval(162, 270, 26, 38, -18, fill="white", sw=3.0))
    s.append(rot_oval(156, 276, 16, 28, -28, fill="white", sw=2.4))
    s.append(rot_oval(172, 276, 16, 28, -4, fill="white", sw=2.4))
    # Sparkling dewdrops on petals & leaves
    for dx, dy, dr in ((378, 198, 9), (266, 252, 8), (470, 428, 10), (112, 462, 9), (426, 514, 7)):
        s.append(oval(dx, dy, dr, dr * 1.25, fill="white", sw=2.2))
        s.append(oval(dx - dr * 0.25, dy - dr * 0.25, dr * 0.25, dr * 0.25, fill="white", sw=1.4))
    return s


def draw_04_layered_peony_vase():
    """Fluted Greek ceramic amphora vase overflowing with giant ruffled peonies."""
    s = page_frame("floral")
    # Tabletop surface
    s.append(line(56, 686, 544, 686, sw=3.4))
    # Amphora twin curved handles
    s.append(arc(198, 520, 48, 66, 95, 265, sw=3.8))
    s.append(arc(198, 520, 32, 48, 100, 260, sw=3.0))
    s.append(arc(402, 520, 48, 66, -85, 85, sw=3.8))
    s.append(arc(402, 520, 32, 48, -80, 80, sw=3.0))
    # Ceramic amphora body
    s.append(poly([
        (224, 412), (376, 412), (356, 456), (402, 524), (384, 620),
        (344, 682), (372, 706), (228, 706), (256, 682), (216, 620),
        (198, 524), (244, 456)
    ], fill="white", sw=3.8))
    # Decorative vase bands & vertical flutes
    s.append(rrect(214, 398, 172, 20, 8, fill="white", sw=3.4))
    s.append(line(208, 496, 392, 496, sw=2.6))
    s.append(line(202, 520, 398, 520, sw=2.6))
    for vx in range(230, 375, 28):
        s.append(oval(vx, 508, 7, 7, fill="white", sw=2.0))
    for fx in (244, 272, 300, 328, 356):
        s.append(line(fx, 526, 300 + (fx - 300) * 0.72, 672, sw=2.0))
    # Foliage behind peonies
    for lx, ly, ang in ((132, 336, -155), (168, 232, -130), (244, 152, -108), (356, 152, -72), (432, 232, -50), (468, 336, -25)):
        _leaf(s, lx, ly, 48, 22, ang, sw=2.8)
    # Peony Stems & 4 Hero Peonies
    _peony_bloom(s, 214, 306, r=66, sw=3.0)
    _peony_bloom(s, 386, 306, r=66, sw=3.0)
    _peony_bloom(s, 300, 222, r=72, sw=3.2)
    _peony_bloom(s, 300, 354, r=56, sw=3.0)
    # Side peony buds
    s.append(line(180, 396, 120, 266, sw=2.8))
    s.append(oval(116, 250, 20, 24, fill="white", sw=2.8))
    s.append(line(420, 396, 480, 266, sw=2.8))
    s.append(oval(484, 250, 20, 24, fill="white", sw=2.8))
    return s


def draw_05_twin_climbing_roses_arch():
    """Cottage white picket fence & twin wooden lattice pillars draped with rose garlands."""
    s = page_frame("floral")
    # Lawn ground
    s.append(line(48, 694, 552, 694, sw=3.4))
    # Low picket fence across bottom behind pillars
    s.append(rrect(58, 566, 484, 16, 4, fill="white", sw=2.6))
    s.append(rrect(58, 642, 484, 16, 4, fill="white", sw=2.6))
    for px in range(72, 520, 36):
        s.append(poly([(px, 694), (px, 536), (px + 13, 512), (px + 26, 536), (px + 26, 694)], fill="white", sw=2.6))
    # Twin tall wooden garden obelisk pillars (left & right)
    for ox in (148, 452):
        s.append(poly([(ox - 46, 694), (ox - 28, 220), (ox + 28, 220), (ox + 46, 694)], fill="white", sw=3.6))
        s.append(oval(ox, 194, 20, 24, fill="white", sw=3.4))
        s.append(rrect(ox - 34, 214, 68, 14, 5, fill="white", sw=3.0))
        for y in range(260, 670, 52):
            frac = (y - 220) / 474.0
            hw = 28 + frac * 18
            s.append(line(ox - hw, y, ox + hw, y, sw=2.2))
            s.append(line(ox - hw, y, ox + hw, y + 48, sw=1.8))
    # Draped floral swag garland connecting the twin pillars
    s.extend(open_curve([(164, 276), (232, 356), (300, 386), (368, 356), (436, 276)], sw=4.0))
    for gx, gy, ang in ((206, 332, 36), (254, 372, 18), (346, 372, -18), (394, 332, -36)):
        _leaf(s, gx, gy + 16, 30, 14, ang, sw=2.4)
    # Climbing roses on pillars & garland
    for rx, ry, rad in (
        (148, 286, 34), (126, 396, 32), (168, 496, 34), (138, 608, 32),
        (232, 346, 34), (300, 378, 40), (368, 346, 34),
        (452, 286, 34), (474, 396, 32), (432, 496, 34), (462, 608, 32),
    ):
        _rose_bloom(s, rx, ry, r=rad, sw=2.5)
    # Sky clouds & radiant sun above center
    s.append(oval(300, 152, 34, 34, fill="white", sw=3.0))
    for i in range(10):
        a = math.radians(i * 36)
        s.append(line(300 + math.cos(a) * 44, 152 + math.sin(a) * 44, 300 + math.cos(a) * 62, 152 + math.sin(a) * 62, sw=2.2))
    return s


def draw_06_wild_briar_rose_study():
    """Botanical field specimen plate: open 5-petal wild dog-rose, rosehips & magnifying loupe."""
    s = page_frame("floral")
    # Specimen label banner at bottom
    s.append(rrect(94, 650, 412, 74, 14, fill="white", sw=3.4))
    s.append(rrect(106, 662, 388, 50, 8, fill="white", sw=2.0))
    s.append(line(146, 682, 454, 682, sw=2.2))
    s.append(line(194, 698, 406, 698, sw=1.8))
    # Arching briar branch across middle
    s.append(ribbon([(92, 540), (220, 434), (356, 378), (496, 260)], [9, 8, 7, 5], fill="white", sw=3.4))
    # Secondary twig drooping down-right for rosehips
    s.append(ribbon([(336, 390), (414, 466), (464, 546)], [6, 5, 4], fill="white", sw=2.8))
    # Serrated leaflets along branch
    for lx, ly, ang in ((144, 468, -118), (186, 524, 134), (274, 360, -108), (318, 464, 72), (434, 232, -74), (492, 318, 22)):
        _leaf(s, lx, ly, 44, 20, ang, sw=2.6)
    # Hero Open 5-Petal Wild Briar Rose (upper-left center)
    cx, cy, r = 248, 256, 86
    for i in range(5):
        ang = math.radians(i * 72 - 90)
        px = cx + math.cos(ang) * r * 0.62
        py = cy + math.sin(ang) * r * 0.62
        s.append(rot_oval(px, py, r * 0.46, r * 0.52, i * 72, fill="white", sw=3.4))
        # Petal notch line
        nx = cx + math.cos(ang) * r * 0.88
        ny = cy + math.sin(ang) * r * 0.88
        s.append(line(cx + math.cos(ang) * r * 0.34, cy + math.sin(ang) * r * 0.34, nx, ny, sw=1.8))
    s.append(oval(cx, cy, 28, 28, fill="white", sw=3.2))
    for i in range(10):
        a = math.radians(i * 36)
        s.append(line(cx + math.cos(a) * 14, cy + math.sin(a) * 14, cx + math.cos(a) * 34, cy + math.sin(a) * 34, sw=1.8))
        s.append(oval(cx + math.cos(a) * 38, cy + math.sin(a) * 38, 4.5, 4.5, fill="white", sw=1.6))
    # Second open briar rose (upper right)
    cx2, cy2, r2 = 434, 214, 52
    for i in range(5):
        ang = math.radians(i * 72 - 54)
        s.append(rot_oval(cx2 + math.cos(ang) * r2 * 0.6, cy2 + math.sin(ang) * r2 * 0.6, r2 * 0.44, r2 * 0.48, i * 72 + 36, fill="white", sw=2.8))
    s.append(oval(cx2, cy2, 16, 16, fill="white", sw=2.6))
    # Plump wild rosehips (lower right cluster)
    for hx, hy, tilt in ((428, 502, 24), (476, 542, -16), (404, 566, 38)):
        s.append(rot_oval(hx, hy, 18, 28, tilt, fill="white", sw=3.0))
        s.append(line(hx, hy + 26, hx - 6, hy + 36, sw=2.0))
        s.append(line(hx, hy + 26, hx + 6, hy + 36, sw=2.0))
    # Botanical specimen magnifying glass on bottom-left
    s.append(oval(156, 564, 44, 44, fill="white", sw=3.4))
    s.append(oval(156, 564, 34, 34, fill="white", sw=2.2))
    s.append(poly([(124, 594), (92, 626), (104, 638), (136, 606)], fill="white", sw=3.2))
    return s


def draw_07_peony_and_butterfly_jar():
    """Wide round apothecary glass jar with water line, lush peonies & fluttering monarch butterfly."""
    s = page_frame("floral")
    # Wooden shelf
    s.append(rrect(68, 684, 464, 28, 8, fill="white", sw=3.4))
    # Wide round glass apothecary jar
    s.append(oval(300, 566, 144, 120, fill="white", sw=3.8))
    s.append(rrect(224, 412, 152, 44, 12, fill="white", sw=3.6))
    s.append(rrect(210, 398, 180, 20, 10, fill="white", sw=3.6))
    # Water surface wave inside jar
    s.extend(open_curve([(164, 546), (220, 534), (300, 550), (380, 534), (436, 546)], sw=2.8))
    # Stems visible underwater
    for sx1, sx2 in ((262, 224), (288, 274), (314, 326), (340, 374)):
        s.append(line(sx1, 456, sx2, 654, sw=2.8))
    # Submerged glass pebbles at bottom of jar
    for px, py, pr in ((232, 654, 16), (272, 662, 18), (316, 664, 17), (358, 656, 16)):
        s.append(oval(px, py, pr, pr * 0.65, fill="white", sw=2.2))
    # Foliage fanning out of jar mouth
    for lx, ly, ang in ((144, 356, -158), (178, 266, -132), (422, 266, -48), (456, 356, -22), (300, 198, -90)):
        _leaf(s, lx, ly, 48, 20, ang, sw=2.8)
    # Three abundant peonies
    _peony_bloom(s, 224, 336, r=60, sw=3.0)
    _peony_bloom(s, 376, 336, r=60, sw=3.0)
    _peony_bloom(s, 300, 268, r=64, sw=3.2)
    # Floating monarch butterfly above right with dotted flight trail
    s.extend(open_curve([(296, 174), (344, 134), (402, 144)], sw=2.0))
    _butterfly(s, 434, 152, scale=1.18, tilt=18, sw=2.8)
    _butterfly(s, 148, 178, scale=0.82, tilt=-22, sw=2.4)
    return s


def draw_08_rose_garden_pergola():
    """Sunlit timber garden pergola over a cozy park bench surrounded by blooming rose bushes."""
    s = page_frame("floral")
    # Lawn & stepping stones
    s.append(line(48, 666, 552, 666, sw=3.2))
    for sx, sy, sw_r in ((220, 712, 34), (302, 700, 38), (384, 714, 32)):
        s.append(oval(sx, sy, sw_r, 14, fill="white", sw=2.4))
    # Pergola timber pillars
    s.append(rrect(94, 216, 36, 450, 5, fill="white", sw=3.6))
    s.append(rrect(470, 216, 36, 450, 5, fill="white", sw=3.6))
    # Pergola overhead beams & cross-rafters
    s.append(rrect(62, 168, 476, 26, 6, fill="white", sw=3.8))
    s.append(rrect(80, 194, 440, 22, 5, fill="white", sw=3.4))
    for rx in range(106, 500, 56):
        s.append(poly([(rx, 168), (rx + 18, 126), (rx + 36, 126), (rx + 24, 168)], fill="white", sw=2.8))
    # Cozy wooden garden bench centered under pergola
    s.append(rrect(180, 496, 240, 22, 6, fill="white", sw=3.2))
    s.append(rrect(180, 526, 240, 22, 6, fill="white", sw=3.2))
    s.append(rrect(168, 568, 264, 24, 6, fill="white", sw=3.4))
    for lx in (186, 398):
        s.append(rrect(lx, 490, 16, 176, 4, fill="white", sw=3.0))
    # Curved armrests
    s.append(rrect(164, 542, 22, 32, 6, fill="white", sw=2.8))
    s.append(rrect(414, 542, 22, 32, 6, fill="white", sw=2.8))
    # Lush rose bushes hugging both sides of the pergola
    s.append(cloud_scroll(124, 588, 120, 88, sw=3.0))
    s.append(cloud_scroll(476, 588, 120, 88, sw=3.0))
    # Overhead cascading rose canopy & bush roses
    for rx, ry, rad in (
        (134, 206, 34), (222, 204, 32), (300, 198, 36), (378, 204, 32), (466, 206, 34),
        (108, 564, 30), (146, 616, 28), (492, 564, 30), (454, 616, 28),
    ):
        _rose_bloom(s, rx, ry, r=rad, sw=2.4)
    # Hanging garden lantern centered under pergola beam
    s.append(line(300, 216, 300, 274, sw=2.8))
    s.append(poly([(276, 274), (324, 274), (314, 336), (286, 336)], fill="white", sw=3.0))
    s.append(oval(300, 306, 10, 14, fill="white", sw=2.2))
    return s


def draw_09_sunlit_rose_blossoms():
    """Vintage botanical oval cameo medallion bursting with roses & radiant sunbeams."""
    s = page_frame("floral")
    # Radiant sunburst rays behind the oval cameo
    for i in range(16):
        ang = math.radians(i * 22.5)
        x1, y1 = 300 + math.cos(ang) * 168, 400 + math.sin(ang) * 204
        x2, y2 = _clamp_pt(300 + math.cos(ang) * 246, 400 + math.sin(ang) * 308)
        s.append(line(x1, y1, x2, y2, sw=2.6))
    # Double ornamental oval cameo frame
    s.append(oval(300, 400, 186, 232, fill="white", sw=4.0))
    s.append(oval(300, 400, 166, 210, fill="white", sw=2.8))
    # Botanical leaves framing inside cameo
    for i in range(8):
        ang = math.radians(i * 45 + 22.5)
        lx = 300 + math.cos(ang) * 124
        ly = 400 + math.sin(ang) * 150
        _leaf(s, lx, ly, 42, 18, i * 45 + 22.5, sw=2.6)
    # Central hero rose & 4 cardinal roses inside cameo
    _rose_bloom(s, 300, 400, r=68, sw=3.4)
    _rose_bloom(s, 300, 256, r=46, sw=2.8)
    _rose_bloom(s, 300, 544, r=46, sw=2.8)
    _rose_bloom(s, 198, 400, r=44, sw=2.8)
    _rose_bloom(s, 402, 400, r=44, sw=2.8)
    # Decorative corner stars
    for cx, cy in ((104, 118), (496, 118), (104, 682), (496, 682)):
        s.append(poly(star_pts(cx, cy, 24, 10, 8), fill="white", sw=2.4))
    return s


def draw_10_ribbon_tied_rose_posy():
    """Top-down bridal nosegay rose posy with scalloped lace doily collar & sweeping silk ribbons."""
    s = page_frame("floral")
    # Flowing silk ribbon streamers cascading down from posy
    s.append(ribbon([(252, 530), (190, 620), (154, 714)], [24, 22, 20], fill="white", sw=3.2))
    s.append(ribbon([(348, 530), (410, 620), (446, 714)], [24, 22, 20], fill="white", sw=3.2))
    s.append(ribbon([(300, 548), (288, 646), (312, 728)], [18, 18, 18], fill="white", sw=3.0))
    # Scalloped lace paper doily collar (16 scallops)
    cx, cy = 300, 344
    for i in range(16):
        ang = math.radians(i * 22.5)
        sx = cx + math.cos(ang) * 194
        sy = cy + math.sin(ang) * 194
        s.append(oval(sx, sy, 32, 32, fill="white", sw=2.8))
    s.append(oval(cx, cy, 186, 186, fill="white", sw=3.6))
    s.append(oval(cx, cy, 166, 166, fill="white", sw=2.2))
    # Ring of 12 leaves tucked around posy rim
    for i in range(12):
        ang = i * 30
        rad = math.radians(ang)
        _leaf(s, cx + math.cos(rad) * 134, cy + math.sin(rad) * 134, 42, 18, ang, sw=2.6)
    # Ring of 6 medium roses surrounding 1 large center rose
    for i in range(6):
        ang = math.radians(i * 60 - 30)
        _rose_bloom(s, cx + math.cos(ang) * 94, cy + math.sin(ang) * 94, r=44, sw=2.8)
    _rose_bloom(s, cx, cy, r=54, sw=3.2)
    # Bow pinned at bottom of doily
    _bow(s, 300, 544, w=124, h=38, sw=3.2)
    return s


# ===========================================================================
# CATEGORY 2: SUNFLOWERS & MEADOWS (11 - 20)
# ===========================================================================

def draw_11_giant_sunlit_sunflower_trio():
    """Three towering sunflowers at staggered heights beside a rustic wooden rail fence."""
    s = page_frame("floral")
    # Rolling hills & sun in sky
    s.extend(open_curve([(48, 632), (200, 594), (400, 616), (552, 588)], sw=3.0))
    s.append(oval(476, 128, 38, 38, fill="white", sw=3.2))
    for i in range(8):
        a = math.radians(i * 45)
        s.append(line(476 + math.cos(a) * 46, 128 + math.sin(a) * 46, 476 + math.cos(a) * 64, 128 + math.sin(a) * 64, sw=2.4))
    # Rustic split-rail fence across lower third
    s.append(rrect(58, 562, 484, 22, 5, fill="white", sw=3.0))
    s.append(rrect(58, 628, 484, 22, 5, fill="white", sw=3.0))
    for fx in (88, 228, 372, 500):
        s.append(rrect(fx, 518, 26, 210, 5, fill="white", sw=3.2))
    # Three tall curved sunflower stems
    s.append(ribbon([(174, 732), (164, 540), (156, 360)], [12, 10, 9], fill="white", sw=3.4))
    s.append(ribbon([(304, 732), (306, 480), (300, 236)], [14, 12, 10], fill="white", sw=3.6))
    s.append(ribbon([(436, 732), (438, 560), (430, 404)], [12, 10, 9], fill="white", sw=3.4))
    # Big heart-shaped sunflower leaves
    for lx, ly, ang in ((108, 476, -155), (218, 520, -24), (242, 412, -148), (366, 392, -32), (378, 546, -152), (486, 514, -22)):
        _leaf(s, lx, ly, 52, 28, ang, sw=2.8)
    # Three Radiant Sunflowers
    _sunflower_head(s, 300, 224, r=92, petals=16, sw=3.0)
    _sunflower_head(s, 154, 344, r=70, petals=14, sw=2.8)
    _sunflower_head(s, 434, 392, r=66, petals=14, sw=2.8)
    return s


def draw_12_wildflower_mason_jar():
    """Threaded glass mason jar tied with twine filled with daisies, lavender spikes & poppies."""
    s = page_frame("floral")
    # Tabletop
    s.append(line(56, 692, 544, 692, sw=3.4))
    # Classic Mason Jar body
    s.append(rrect(176, 444, 248, 248, 36, fill="white", sw=4.0))
    # Threaded glass jar neck rings
    for ny in (392, 408, 424):
        s.append(rrect(210, ny, 180, 14, 6, fill="white", sw=3.0))
    # Twine wrap & small bow around jar neck
    s.append(rrect(206, 432, 188, 16, 6, fill="white", sw=3.0))
    _bow(s, 300, 450, w=86, h=28, sw=2.8)
    # Waterline & visible stems inside jar
    s.append(line(184, 540, 416, 540, sw=2.4))
    for sx1, sx2 in ((236, 214), (270, 260), (300, 304), (332, 344), (366, 384)):
        s.append(line(sx1, 456, sx2, 670, sw=2.4))
    # Embossed oval label on jar front
    s.append(oval(300, 588, 68, 42, fill="white", sw=2.6))
    s.append(oval(300, 588, 56, 32, fill="white", sw=1.8))
    # Lavender flower spikes rising left & right
    for bx, by, tx, ty in ((244, 392, 134, 152), (356, 392, 466, 152)):
        s.append(line(bx, by, tx, ty, sw=2.8))
        for k in range(6):
            t = 0.25 + k * 0.14
            px = bx + (tx - bx) * t
            py = by + (ty - by) * t
            s.append(oval(px - 10, py, 9, 13, fill="white", sw=2.2))
            s.append(oval(px + 10, py, 9, 13, fill="white", sw=2.2))
    # Meadow leaves
    for lx, ly, ang in ((150, 358, -150), (450, 358, -30), (214, 240, -118), (386, 240, -62)):
        _leaf(s, lx, ly, 42, 16, ang, sw=2.4)
    # Daisies & Poppy flowers bursting from jar
    _daisy_bloom(s, 300, 218, r=54, petals=12, sw=2.8)
    _daisy_bloom(s, 200, 310, r=44, petals=10, sw=2.6)
    _daisy_bloom(s, 400, 310, r=44, petals=10, sw=2.6)
    # Cup-shaped poppies nestled in front
    for px, py in ((256, 346), (344, 346)):
        for i in range(4):
            ang = math.radians(i * 90 + 45)
            s.append(oval(px + math.cos(ang) * 20, py + math.sin(ang) * 20, 24, 22, fill="white", sw=2.6))
        s.append(oval(px, py, 14, 14, fill="white", sw=2.6))
    return s


def draw_13_daisy_meadow_cluster():
    """Lush rolling hillside meadow bursting with giant & miniature daisies, clovers & drifting clouds."""
    s = page_frame("floral")
    # Fluffy clouds across upper sky
    s.append(cloud_scroll(154, 128, 124, 52, sw=2.8))
    s.append(cloud_scroll(436, 152, 132, 54, sw=2.8))
    # Layered rolling hills
    s.extend(open_curve([(48, 396), (186, 336), (366, 376), (552, 326)], sw=3.2))
    s.extend(open_curve([(48, 524), (240, 476), (430, 514), (552, 480)], sw=3.2))
    # Tall grass blades across foreground
    for gx, gh in ((86, 126), (124, 156), (206, 142), (280, 164), (356, 136), (446, 158), (504, 124)):
        s.append(poly([(gx - 8, 742), (gx, 742 - gh), (gx + 10, 742)], fill="white", sw=2.4))
    # Curved daisy stems rising from foreground
    stems = [
        (140, 742, 128, 434), (242, 742, 232, 318), (308, 742, 324, 466),
        (414, 742, 424, 344), (484, 742, 486, 496), (186, 742, 190, 578), (384, 742, 374, 594)
    ]
    for x1, y1, x2, y2 in stems:
        s.append(ribbon([(x1, y1), ((x1 + x2) * 0.5 - 10, (y1 + y2) * 0.5), (x2, y2)], [7, 6, 5], fill="white", sw=2.8))
    # Clovers on grass
    for cx, cy in ((124, 672), (304, 676), (464, 678)):
        for i in range(4):
            a = math.radians(i * 90 + 45)
            s.append(oval(cx + math.cos(a) * 14, cy + math.sin(a) * 14, 14, 14, fill="white", sw=2.2))
    # 7 Varied-Size Daisies
    _daisy_bloom(s, 232, 306, r=70, petals=12, sw=3.0)
    _daisy_bloom(s, 424, 332, r=66, petals=12, sw=3.0)
    _daisy_bloom(s, 128, 424, r=54, petals=10, sw=2.8)
    _daisy_bloom(s, 324, 456, r=58, petals=12, sw=2.8)
    _daisy_bloom(s, 486, 486, r=46, petals=10, sw=2.6)
    _daisy_bloom(s, 190, 568, r=42, petals=10, sw=2.6)
    _daisy_bloom(s, 374, 584, r=44, petals=10, sw=2.6)
    # Fluttering garden butterfly in sky
    _butterfly(s, 312, 174, scale=1.0, tilt=-12, sw=2.6)
    return s


def draw_14_poppy_watering_can_burst():
    """Vintage metal garden watering can overflowing with ruffled cup-shaped poppies."""
    s = page_frame("floral")
    s.append(line(52, 686, 548, 686, sw=3.4))
    # Curved rear handle of watering can
    s.append(arc(170, 536, 62, 82, 90, 270, sw=4.0))
    s.append(arc(170, 536, 42, 60, 95, 265, sw=3.2))
    # Long pouring spout & perforated rose head on right
    s.append(poly([(354, 586), (492, 434), (506, 448), (366, 636)], fill="white", sw=3.6))
    s.append(rot_oval(504, 434, 18, 36, -42, fill="white", sw=3.4))
    # Main cylindrical watering can body
    s.append(poly([(180, 448), (360, 448), (382, 686), (158, 686)], fill="white", sw=4.0))
    # Decorative ribbed bands & side medallion
    s.append(line(174, 488, 366, 488, sw=2.6))
    s.append(line(164, 646, 376, 646, sw=2.6))
    s.append(oval(270, 568, 44, 44, fill="white", sw=2.8))
    s.append(oval(270, 568, 30, 30, fill="white", sw=2.0))
    # Top carrying arch handle
    s.append(arc(270, 448, 92, 74, 180, 360, sw=3.6))
    # Poppy stems & feathery leaves bursting out of top opening
    for lx, ly, ang in ((132, 344, -146), (192, 232, -118), (348, 232, -62), (406, 344, -34)):
        _leaf(s, lx, ly, 46, 18, ang, sw=2.6)
    for sx1, sx2, sy2 in ((220, 152, 290), (254, 240, 200), (288, 336, 214), (324, 404, 308)):
        s.append(line(sx1, 446, sx2, sy2, sw=3.0))
    # Four Ruffled Cup Poppies
    for px, py, pr in ((242, 198, 62), (344, 224, 58), (154, 294, 52), (392, 316, 48), (274, 326, 54)):
        for i in range(4):
            a = math.radians(i * 90 + 45)
            s.append(oval(px + math.cos(a) * pr * 0.44, py + math.sin(a) * pr * 0.44, pr * 0.56, pr * 0.48, fill="white", sw=3.0))
        s.append(oval(px, py, pr * 0.30, pr * 0.30, fill="white", sw=3.0))
        for k in range(8):
            a = math.radians(k * 45)
            s.append(line(px, py, px + math.cos(a) * pr * 0.28, py + math.sin(a) * pr * 0.28, sw=1.6))
    return s


def draw_15_marigold_festival_blooms():
    """Ornate terracotta festive urn overflowing with ruffled marigold blooms & hanging garland."""
    s = page_frame("floral")
    # Carved pedestal base & urn
    s.append(rrect(164, 676, 272, 46, 12, fill="white", sw=3.8))
    s.append(poly([
        (178, 434), (422, 434), (404, 514), (356, 616), (376, 676),
        (224, 676), (244, 616), (196, 514)
    ], fill="white", sw=4.0))
    s.append(rrect(160, 412, 280, 26, 10, fill="white", sw=3.6))
    # Decorative zigzag motif across urn belly
    pts = []
    for i in range(9):
        pts.append((196 + i * 26, 518 if i % 2 == 0 else 556))
    s.extend(open_curve(pts, sw=2.8))
    s.append(line(196, 502, 404, 502, sw=2.4))
    s.append(line(214, 574, 386, 574, sw=2.4))

    def _marigold(cx, cy, r=42):
        # Scalloped dense ruffled marigold pom-pom
        for i in range(12):
            a = math.radians(i * 30)
            s.append(oval(cx + math.cos(a) * r * 0.62, cy + math.sin(a) * r * 0.62, r * 0.34, r * 0.34, fill="white", sw=2.4))
        for i in range(8):
            a = math.radians(i * 45 + 22)
            s.append(oval(cx + math.cos(a) * r * 0.34, cy + math.sin(a) * r * 0.34, r * 0.28, r * 0.28, fill="white", sw=2.2))
        s.append(oval(cx, cy, r * 0.22, r * 0.22, fill="white", sw=2.2))

    # Leaves radiating behind marigolds
    for lx, ly, ang in ((128, 336, -155), (174, 214, -125), (300, 146, -90), (426, 214, -55), (472, 336, -25)):
        _leaf(s, lx, ly, 48, 20, ang, sw=2.6)
    # Mound of festive marigolds
    _marigold(300, 216, 56)
    _marigold(206, 294, 52)
    _marigold(394, 294, 52)
    _marigold(258, 368, 48)
    _marigold(342, 368, 48)
    # Hanging festive garland loops draping off urn lip
    for gx, gy in ((144, 484), (138, 548), (456, 484), (462, 548)):
        _marigold(gx, gy, 28)
    # Tassels below garlands
    for tx in (138, 462):
        s.append(poly([(tx, 582), (tx - 16, 636), (tx + 16, 636)], fill="white", sw=2.8))
    return s


def draw_16_chamomile_tea_jar():
    """Cozy herbal tea garden scene: ceramic teapot & teacup nestled with tall chamomile stems."""
    s = page_frame("floral")
    # Tablecloth & scalloped edge
    s.append(line(48, 650, 552, 650, sw=3.4))
    for sx in range(84, 524, 54):
        s.append(arc(sx, 650, 27, 22, 0, 180, sw=2.8))
    # Tall arching chamomile stems rising behind teapot
    for bx, by, tx, ty in ((168, 520, 126, 212), (242, 460, 218, 160), (324, 460, 356, 174), (402, 510, 468, 224), (452, 540, 496, 344)):
        s.append(ribbon([(bx, by), ((bx + tx) * 0.5 - 12, (by + ty) * 0.5), (tx, ty)], [5, 4, 3], fill="white", sw=2.6))
    for lx, ly, ang in ((148, 360, -145), (218, 296, -120), (356, 300, -58), (446, 364, -30)):
        _leaf(s, lx, ly, 36, 13, ang, sw=2.2)
    # Chamomile daisy blooms
    for cx, cy, r in ((126, 204, 42), (218, 152, 48), (356, 166, 46), (468, 218, 42), (496, 336, 36), (288, 256, 40)):
        _daisy_bloom(s, cx, cy, r=r, petals=10, sw=2.4)
    # Cozy round ceramic teapot on left
    s.append(arc(118, 552, 42, 50, 90, 270, sw=3.8))
    s.append(arc(118, 552, 26, 34, 95, 265, sw=2.8))
    s.append(poly([(316, 566), (376, 506), (390, 520), (332, 598)], fill="white", sw=3.4))
    s.append(oval(224, 564, 108, 92, fill="white", sw=4.0))
    s.append(oval(224, 468, 58, 24, fill="white", sw=3.4))
    s.append(oval(224, 444, 16, 16, fill="white", sw=3.2))
    # Decorative daisy medallion on teapot belly
    _daisy_bloom(s, 224, 566, r=36, petals=8, sw=2.2)
    # Teacup & saucer on right
    s.append(arc(492, 596, 24, 24, -85, 85, sw=3.4))
    s.append(poly([(392, 558), (496, 558), (480, 636), (408, 636)], fill="white", sw=3.6))
    s.append(oval(444, 646, 68, 16, fill="white", sw=3.4))
    # Rising gentle steam curls above cup
    s.extend(open_curve([(428, 536), (418, 506), (434, 478)], sw=2.2))
    s.extend(open_curve([(458, 536), (468, 506), (452, 478)], sw=2.2))
    return s


def draw_17_golden_meadow_sunburst():
    """Dramatic close-up portrait of one giant sunflower filling the canvas with visiting bumblebee."""
    s = page_frame("floral")
    # Thick sturdy diagonal stem & grand notched leaves at bottom
    s.append(ribbon([(254, 742), (274, 624), (294, 506)], [22, 20, 18], fill="white", sw=4.0))
    _leaf(s, 146, 616, 98, 52, -162, sw=3.4)
    _leaf(s, 446, 624, 98, 52, -18, sw=3.4)
    # Monumental Sunflower Head
    _sunflower_head(s, 300, 324, r=204, petals=18, sw=3.4)
    # Plump striped Bumblebee buzzing near upper-right petals
    bx, by = 486, 146
    s.append(rot_oval(bx - 12, by - 26, 22, 13, -38, fill="white", sw=2.4))
    s.append(rot_oval(bx + 12, by - 26, 22, 13, 38, fill="white", sw=2.4))
    s.append(oval(bx, by, 30, 22, fill="white", sw=3.0))
    s.append(line(bx - 8, by - 21, bx - 8, by + 21, sw=2.6))
    s.append(line(bx + 6, by - 21, bx + 6, by + 21, sw=2.6))
    s.append(oval(bx - 22, by - 4, 4, 4, fill="black", sw=1.5))
    return s


def draw_18_garden_watering_can_posy():
    """Woven straw sunhat resting on meadow grass overflowing with wildflowers & satin ribbon."""
    s = page_frame("floral")
    # Meadow grass tufts
    s.append(line(48, 650, 552, 650, sw=3.2))
    # Wide tilted straw sunhat brim
    s.append(rot_oval(300, 512, 226, 118, -8, fill="white", sw=4.0))
    s.append(rot_oval(300, 512, 198, 96, -8, fill="white", sw=2.2))
    # Hat crown dome
    s.append(rot_oval(292, 444, 118, 86, -8, fill="white", sw=3.8))
    # Woven straw lines across crown
    for dy in (-32, -8, 16):
        s.extend(open_curve([(196, 444 + dy), (292, 466 + dy), (388, 434 + dy)], sw=2.0))
    # Satin hatband & flowing ribbon tail hanging off brim
    s.append(rrect(182, 474, 218, 24, 10, fill="white", sw=3.2))
    _bow(s, 192, 502, w=104, h=38, sw=3.0)
    # Wildflower posy tucked abundantly across crown & right side
    for lx, ly, ang in ((144, 344, -142), (242, 236, -104), (368, 224, -66), (452, 326, -34)):
        _leaf(s, lx, ly, 48, 20, ang, sw=2.6)
    _sunflower_head(s, 366, 336, r=66, petals=14, sw=2.8)
    _daisy_bloom(s, 236, 316, r=48, petals=10, sw=2.6)
    _daisy_bloom(s, 304, 228, r=44, petals=10, sw=2.6)
    _rose_bloom(s, 442, 412, r=38, sw=2.6)
    _rose_bloom(s, 174, 386, r=36, sw=2.6)
    # Small clover flowers along grass
    for gx in (110, 260, 440, 508):
        _daisy_bloom(s, gx, 686, r=20, petals=6, sw=2.0)
    return s


def draw_19_buttercup_meadow_patch():
    """Rustic wooden garden wheelbarrow overflowing with buttercups, clovers & dragonfly."""
    s = page_frame("floral")
    # Meadow horizon
    s.append(line(48, 682, 552, 682, sw=3.4))
    # Wheelbarrow front spoked wheel
    wx, wy = 468, 622
    s.append(oval(wx, wy, 58, 58, fill="white", sw=3.8))
    s.append(oval(wx, wy, 44, 44, fill="white", sw=2.6))
    for i in range(8):
        a = math.radians(i * 45)
        s.append(line(wx, wy, wx + math.cos(a) * 44, wy + math.sin(a) * 44, sw=2.2))
    s.append(oval(wx, wy, 14, 14, fill="white", sw=2.8))
    # Long wooden handles & support leg
    s.append(poly([(76, 520), (468, 616), (464, 636), (72, 540)], fill="white", sw=3.4))
    s.append(poly([(188, 594), (168, 682), (192, 682), (212, 598)], fill="white", sw=3.4))
    # Wooden wheelbarrow tray with plank lines
    s.append(poly([(148, 434), (446, 454), (404, 596), (178, 584)], fill="white", sw=4.0))
    s.append(line(158, 486, 432, 504, sw=2.4))
    s.append(line(168, 536, 418, 552, sw=2.4))
    # Mound of meadow soil & foliage
    s.append(cloud_scroll(296, 430, 240, 62, sw=3.0))
    for lx, ly, ang in ((144, 344, -148), (220, 250, -118), (376, 254, -62), (452, 358, -32)):
        _leaf(s, lx, ly, 46, 20, ang, sw=2.6)
    # 5-petal Glossy Buttercup Flowers
    def _buttercup(cx, cy, r=42):
        for i in range(5):
            a = math.radians(i * 72 - 90)
            s.append(oval(cx + math.cos(a) * r * 0.56, cy + math.sin(a) * r * 0.56, r * 0.44, r * 0.44, fill="white", sw=2.8))
        s.append(oval(cx, cy, r * 0.28, r * 0.28, fill="white", sw=2.6))
        for k in range(6):
            a = math.radians(k * 60)
            s.append(oval(cx + math.cos(a) * r * 0.14, cy + math.sin(a) * r * 0.14, 3.5, 3.5, fill="white", sw=1.6))

    _buttercup(296, 266, 54)
    _buttercup(204, 336, 46)
    _buttercup(388, 342, 46)
    _buttercup(294, 386, 42)
    _buttercup(154, 404, 34)
    _buttercup(432, 416, 34)
    # Graceful Dragonfly hovering in upper sky
    dx, dy = 296, 134
    s.append(rot_oval(dx - 38, dy - 10, 38, 11, -14, fill="white", sw=2.4))
    s.append(rot_oval(dx + 38, dy - 10, 38, 11, 14, fill="white", sw=2.4))
    s.append(rot_oval(dx - 34, dy + 8, 32, 9, 12, fill="white", sw=2.4))
    s.append(rot_oval(dx + 34, dy + 8, 32, 9, -12, fill="white", sw=2.4))
    s.append(oval(dx, dy - 12, 10, 10, fill="white", sw=2.6))
    s.append(rrect(dx - 5, dy - 2, 10, 56, 5, fill="white", sw=2.6))
    return s


def draw_20_cosmos_breeze_bouquet():
    """Tall slender ceramic pitcher on striped table cloth with wind-swayed cosmos blooms."""
    s = page_frame("floral")
    # Striped tabletop
    s.append(rrect(56, 668, 488, 66, 10, fill="white", sw=3.4))
    for sx in range(96, 520, 44):
        s.append(line(sx, 668, sx, 734, sw=2.2))
    # Slender curved pitcher with pouring lip & tall ear handle
    s.append(arc(374, 514, 54, 78, -88, 88, sw=3.8))
    s.append(arc(374, 514, 36, 58, -82, 82, sw=3.0))
    s.append(poly([
        (216, 412), (244, 392), (356, 412), (344, 466), (378, 558),
        (352, 668), (248, 668), (222, 558), (256, 466)
    ], fill="white", sw=4.0))
    # Decorative vertical stripes on pitcher
    for px in (274, 300, 326):
        s.append(line(px, 470, px, 662, sw=2.0))
    # Sweeping breeze-curved cosmos stems leaning gently right
    curves = [
        [(264, 404), (206, 294), (168, 224)],
        [(286, 404), (274, 260), (294, 166)],
        [(312, 404), (358, 292), (424, 212)],
        [(334, 404), (412, 344), (476, 322)],
        [(252, 404), (176, 356), (126, 342)],
    ]
    for pts in curves:
        s.extend(open_curve(pts, sw=3.2))
    # Feathery slender cosmos leaves
    for lx, ly, ang in ((194, 336, -155), (248, 286, -110), (356, 306, -54), (418, 362, -24)):
        _leaf(s, lx, ly, 36, 11, ang, sw=2.2)

    # 8-petal notched Cosmos blooms
    def _cosmos(cx, cy, r=46):
        for i in range(8):
            ang = i * 45
            rad = math.radians(ang)
            px = cx + math.cos(rad) * r * 0.62
            py = cy + math.sin(rad) * r * 0.62
            s.append(rot_oval(px, py, r * 0.44, r * 0.26, ang, fill="white", sw=2.6))
        s.append(oval(cx, cy, r * 0.26, r * 0.26, fill="white", sw=2.8))

    _cosmos(294, 158, 56)
    _cosmos(166, 218, 48)
    _cosmos(424, 206, 52)
    _cosmos(476, 318, 42)
    _cosmos(126, 338, 40)
    # Gentle breeze swirl lines in upper left
    s.extend(open_curve([(76, 134), (138, 120), (196, 136)], sw=2.2))
    s.extend(open_curve([(96, 162), (146, 152), (186, 162)], sw=2.0))
    return s


# ===========================================================================
# CATEGORY 3: TROPICAL & EXOTIC (21 - 25, Part 1A)
# ===========================================================================

def draw_21_island_hibiscus_blossom():
    """Monumental single close-up 5-petal tropical hibiscus with dramatic stamen column & leaves."""
    s = page_frame("floral")
    # Lush notched tropical leaves radiating from behind blossom
    for lx, ly, ang in ((132, 568, 146), (468, 568, 34), (126, 232, -140), (474, 232, -40), (300, 650, 90)):
        _leaf(s, lx, ly, 84, 38, ang, sw=3.2)
    # Giant 5-petal Tropical Hibiscus centered
    cx, cy = 300, 386
    for i in range(5):
        ang = math.radians(i * 72 - 90)
        px = cx + math.cos(ang) * 114
        py = cy + math.sin(ang) * 114
        s.append(rot_oval(px, py, 94, 78, i * 72 - 90, fill="white", sw=3.8))
        # Delicate radiating throat veins on each petal
        for dv in (-16, 0, 16):
            va = math.radians(i * 72 - 90 + dv)
            s.append(line(cx + math.cos(va) * 32, cy + math.sin(va) * 32,
                          cx + math.cos(va) * 144, cy + math.sin(va) * 144, sw=1.8))
    # Deep ruffled throat center
    s.append(oval(cx, cy, 34, 34, fill="white", sw=3.2))
    # Dramatic protruding curved Hibiscus stamen column with pollen tufts
    s.append(ribbon([(cx, cy), (cx + 28, cy - 86), (cx + 58, cy - 168)], [10, 8, 6], fill="white", sw=3.2))
    for k in range(5):
        a = math.radians(-135 + k * 28)
        tx = cx + 58 + math.cos(a) * 26
        ty = cy - 168 + math.sin(a) * 26
        s.append(line(cx + 58, cy - 168, tx, ty, sw=2.2))
        s.append(oval(tx, ty, 8, 8, fill="white", sw=2.2))
    for p_off in (0.45, 0.65, 0.82):
        sx = cx + 58 * p_off
        sy = cy - 168 * p_off
        s.append(oval(sx - 12, sy - 2, 6, 6, fill="white", sw=1.8))
        s.append(oval(sx + 12, sy + 2, 6, 6, fill="white", sw=1.8))
    # Small curling tropical bud on bottom-left
    s.append(line(240, 520, 180, 660, sw=3.0))
    s.append(rot_oval(172, 678, 22, 34, 24, fill="white", sw=3.0))
    return s


def draw_22_arching_phalaenopsis_orchid():
    """Elegant S-curved moth orchid stem cascading out of a sleek ribbed planter with 4 winged blooms."""
    s = page_frame("floral")
    # Pedestal table
    s.append(line(62, 696, 538, 696, sw=3.4))
    # Sleek tapered ribbed ceramic planter
    s.append(poly([(164, 526), (436, 526), (398, 696), (202, 696)], fill="white", sw=4.0))
    s.append(rrect(154, 506, 292, 24, 10, fill="white", sw=3.6))
    for rx in range(214, 396, 34):
        s.append(line(rx, 534, 300 + (rx - 300) * 0.78, 690, sw=2.2))
    # Broad glossy basal orchid leaves arching from soil
    _leaf(s, 174, 474, 96, 34, -158, sw=3.2)
    _leaf(s, 426, 474, 96, 34, -22, sw=3.2)
    _leaf(s, 232, 466, 74, 26, -124, sw=2.8)
    # Bamboo support stake & graceful S-arching orchid stem
    s.append(rrect(276, 178, 12, 330, 5, fill="white", sw=2.8))
    s.extend(open_curve([(282, 506), (260, 326), (294, 182), (384, 152), (456, 224), (474, 340)], sw=4.2))
    # Small clips tying stem to stake
    s.append(rrect(268, 360, 28, 10, 4, fill="white", sw=2.2))
    s.append(rrect(268, 254, 28, 10, 4, fill="white", sw=2.2))

    def _orchid_bloom(cx, cy, r=52):
        # Back 3 pointed sepals
        for deg in (-90, 35, 145):
            rad = math.radians(deg)
            s.append(rot_oval(cx + math.cos(rad) * r * 0.56, cy + math.sin(rad) * r * 0.56, r * 0.48, r * 0.26, deg, fill="white", sw=2.8))
        # Front 2 broad moth wings
        s.append(rot_oval(cx - r * 0.54, cy - r * 0.08, r * 0.52, r * 0.42, -16, fill="white", sw=3.0))
        s.append(rot_oval(cx + r * 0.54, cy - r * 0.08, r * 0.52, r * 0.42, 16, fill="white", sw=3.0))
        # Ornate labellum (lip) center
        s.append(poly([(cx, cy - 10), (cx + 16, cy + 12), (cx, cy + 28), (cx - 16, cy + 12)], fill="white", sw=2.8))
        s.append(oval(cx, cy, 10, 10, fill="white", sw=2.2))

    # 4 Cascading Moth Orchid Blooms + 2 terminal buds
    _orchid_bloom(242, 236, 56)
    _orchid_bloom(358, 170, 54)
    _orchid_bloom(446, 250, 50)
    _orchid_bloom(454, 356, 44)
    s.append(oval(476, 408, 14, 18, fill="white", sw=2.6))
    s.append(oval(460, 440, 11, 14, fill="white", sw=2.4))
    return s


def draw_23_sacred_lotus_pond():
    """Tranquil circular lotus pond with rippled rings, floating lily pads & grand layered lotus crown."""
    s = page_frame("floral")
    # Pond water ripples across bottom half
    for ry, rw in ((566, 232), (620, 206), (674, 154)):
        s.append(arc(300, ry, rw, 34, 8, 172, sw=2.4))
    # Floating notched lily pads left & right
    s.append(oval(146, 536, 86, 40, fill="white", sw=3.4))
    s.append(poly([(146, 536), (222, 514), (232, 538)], fill="white", sw=2.6))
    s.append(oval(454, 536, 86, 40, fill="white", sw=3.4))
    s.append(poly([(454, 536), (378, 514), (368, 538)], fill="white", sw=2.6))
    # Curved lotus stems rising from water
    s.append(ribbon([(292, 586), (296, 480), (300, 396)], [10, 9, 8], fill="white", sw=3.2))
    s.append(ribbon([(186, 536), (166, 444), (154, 366)], [7, 6, 5], fill="white", sw=2.8))
    s.append(ribbon([(414, 536), (434, 444), (446, 366)], [7, 6, 5], fill="white", sw=2.8))
    # Side pointed lotus buds
    for bx, by, tilt in ((150, 326, -14), (450, 326, 14)):
        s.append(rot_oval(bx, by, 26, 46, tilt, fill="white", sw=3.2))
        s.append(rot_oval(bx - 12, by + 6, 16, 36, tilt - 16, fill="white", sw=2.6))
        s.append(rot_oval(bx + 12, by + 6, 16, 36, tilt + 16, fill="white", sw=2.6))
    # Grand Sacred Lotus Crown centered
    cx, cy = 300, 356
    # Outer wide spreading petals
    for deg, rx, ry in ((-74, 42, 92), (-46, 44, 102), (-20, 44, 108), (0, 46, 114), (20, 44, 108), (46, 44, 102), (74, 42, 92)):
        rad = math.radians(deg - 90)
        s.append(rot_oval(cx + math.cos(rad) * 76, cy + math.sin(rad) * 76, ry * 0.56, rx * 0.54, deg - 90, fill="white", sw=3.2))
    # Front upright cradling petals
    for deg in (-32, 0, 32):
        rad = math.radians(deg - 90)
        s.append(rot_oval(cx + math.cos(rad) * 44, cy + math.sin(rad) * 44 + 14, 56, 30, deg - 90, fill="white", sw=3.4))
    # Golden lotus seed pod center
    s.append(oval(cx, cy + 4, 34, 20, fill="white", sw=3.0))
    for dx in (-16, 0, 16):
        s.append(oval(cx + dx, cy + 2, 4.5, 4.5, fill="white", sw=1.8))
    # Halo sun/moon ring behind lotus crown
    s.append(arc(300, 260, 174, 174, 195, 345, sw=2.8))
    # Graceful curved koi fish swimming in foreground pond
    s.append(rot_oval(292, 654, 58, 22, 6, fill="white", sw=3.0))
    s.append(poly([(236, 648), (194, 624), (204, 654), (196, 682)], fill="white", sw=2.8))
    s.append(oval(332, 652, 4.5, 4.5, fill="black", sw=1.5))
    return s


def draw_24_tropical_hibiscus_canopy():
    """Bamboo garden arch & monstera palm fronds framing cascading island hibiscus flowers."""
    s = page_frame("floral")
    # Bamboo vertical posts with segmented joints
    for bx in (86, 478):
        s.append(rrect(bx, 180, 36, 540, 8, fill="white", sw=3.6))
        for jy in range(260, 680, 76):
            s.append(rrect(bx - 4, jy, 44, 10, 4, fill="white", sw=2.6))
    # Crossed bamboo top beam
    s.append(rrect(58, 166, 484, 32, 10, fill="white", sw=3.8))
    for jx in (176, 300, 424):
        s.append(rrect(jx - 5, 162, 10, 40, 4, fill="white", sw=2.6))
    # Tropical palm & monstera fronds draping down from top beam
    for lx, ly, ang in ((154, 266, 138), (226, 232, 112), (374, 232, 68), (446, 266, 42), (168, 434, 156), (432, 434, 24)):
        _leaf(s, lx, ly, 76, 32, ang, sw=3.0)

    def _mini_hibiscus(cx, cy, r=48):
        for i in range(5):
            ang = math.radians(i * 72 - 90)
            s.append(rot_oval(cx + math.cos(ang) * r * 0.56, cy + math.sin(ang) * r * 0.56, r * 0.48, r * 0.40, i * 72 - 90, fill="white", sw=2.8))
        s.append(oval(cx, cy, r * 0.22, r * 0.22, fill="white", sw=2.6))
        s.append(line(cx, cy, cx + r * 0.46, cy - r * 0.56, sw=2.6))
        s.append(oval(cx + r * 0.48, cy - r * 0.60, 6, 6, fill="white", sw=2.0))

    # Cascading canopy hibiscus blooms
    _mini_hibiscus(148, 224, 52)
    _mini_hibiscus(300, 214, 58)
    _mini_hibiscus(452, 224, 52)
    _mini_hibiscus(178, 356, 46)
    _mini_hibiscus(422, 356, 46)
    # Distant ocean waves & island beach visible through bamboo archway
    s.append(line(126, 594, 474, 594, sw=2.8))
    s.append(arc(300, 594, 96, 78, 180, 360, sw=2.8))
    for wy in (636, 676, 712):
        s.extend(open_curve([(136, wy), (218, wy - 14), (300, wy), (382, wy - 14), (464, wy)], sw=2.4))
    return s


def draw_25_potted_butterfly_orchid():
    """Hexagonal Asian porcelain pot on carved wooden stand with twin upright orchid spikes & butterfly."""
    s = page_frame("floral")
    # Carved wooden bonsai display stand
    s.append(rrect(146, 666, 308, 24, 6, fill="white", sw=3.6))
    s.append(rrect(172, 690, 36, 44, 6, fill="white", sw=3.4))
    s.append(rrect(392, 690, 36, 44, 6, fill="white", sw=3.4))
    s.append(line(208, 706, 392, 706, sw=2.8))
    # Hexagonal faceted Asian porcelain planter
    s.append(poly([(164, 488), (436, 488), (412, 666), (188, 666)], fill="white", sw=4.0))
    s.append(rrect(152, 466, 296, 26, 8, fill="white", sw=3.6))
    # Facet panel dividers & decorative lotus medallion
    s.append(line(238, 492, 248, 664, sw=2.6))
    s.append(line(362, 492, 352, 664, sw=2.6))
    s.append(oval(300, 578, 38, 46, fill="white", sw=2.6))
    s.append(oval(300, 578, 22, 28, fill="white", sw=2.0))
    # Broad arcing leaves
    _leaf(s, 166, 434, 86, 28, -154, sw=3.0)
    _leaf(s, 434, 434, 86, 28, -26, sw=3.0)
    # Twin symmetrical upright arching orchid stems
    s.extend(open_curve([(278, 466), (242, 326), (186, 212), (132, 166)], sw=3.8))
    s.extend(open_curve([(322, 466), (358, 326), (414, 212), (468, 166)], sw=3.8))

    def _twin_orchid(cx, cy, r=46):
        for deg in (-90, 35, 145):
            rad = math.radians(deg)
            s.append(rot_oval(cx + math.cos(rad) * r * 0.54, cy + math.sin(rad) * r * 0.54, r * 0.46, r * 0.24, deg, fill="white", sw=2.6))
        s.append(rot_oval(cx - r * 0.52, cy - r * 0.06, r * 0.50, r * 0.38, -14, fill="white", sw=2.8))
        s.append(rot_oval(cx + r * 0.52, cy - r * 0.06, r * 0.50, r * 0.38, 14, fill="white", sw=2.8))
        s.append(oval(cx, cy + 6, 12, 16, fill="white", sw=2.6))

    # Blooms along left & right sprays
    _twin_orchid(168, 186, 46)
    _twin_orchid(222, 294, 48)
    _twin_orchid(258, 392, 42)
    _twin_orchid(432, 186, 46)
    _twin_orchid(378, 294, 48)
    _twin_orchid(342, 392, 42)
    # Hero Swallowtail Butterfly fluttering right between the twin sprays
    _butterfly(s, 300, 186, scale=1.35, tilt=0, sw=3.0)
    return s


PART_1A_ITEMS = [
    ("Classic Garden Rose Bouquet", "Roses & Peonies", draw_01_classic_garden_rose_bouquet),
    ("Victorian Rose Trellis Arch", "Roses & Peonies", draw_02_victorian_rose_trellis_arch),
    ("Hero Dewdrop Rose Stem", "Roses & Peonies", draw_03_hero_dewdrop_rose_stem),
    ("Layered Peony Vase", "Roses & Peonies", draw_04_layered_peony_vase),
    ("Twin Climbing Roses Arch", "Roses & Peonies", draw_05_twin_climbing_roses_arch),
    ("Wild Briar Rose Study", "Roses & Peonies", draw_06_wild_briar_rose_study),
    ("Peony & Butterfly Jar", "Roses & Peonies", draw_07_peony_and_butterfly_jar),
    ("Rose Garden Pergola", "Roses & Peonies", draw_08_rose_garden_pergola),
    ("Sunlit Rose Blossoms", "Roses & Peonies", draw_09_sunlit_rose_blossoms),
    ("Ribbon-Tied Rose Posy", "Roses & Peonies", draw_10_ribbon_tied_rose_posy),
    ("Giant Sunlit Sunflower Trio", "Sunflowers & Meadows", draw_11_giant_sunlit_sunflower_trio),
    ("Wildflower Mason Jar", "Sunflowers & Meadows", draw_12_wildflower_mason_jar),
    ("Daisy Meadow Cluster", "Sunflowers & Meadows", draw_13_daisy_meadow_cluster),
    ("Poppy Watering Can Burst", "Sunflowers & Meadows", draw_14_poppy_watering_can_burst),
    ("Marigold Festival Blooms", "Sunflowers & Meadows", draw_15_marigold_festival_blooms),
    ("Chamomile Tea Jar", "Sunflowers & Meadows", draw_16_chamomile_tea_jar),
    ("Golden Meadow Sunburst", "Sunflowers & Meadows", draw_17_golden_meadow_sunburst),
    ("Garden Watering Can Posy", "Sunflowers & Meadows", draw_18_garden_watering_can_posy),
    ("Buttercup Meadow Patch", "Sunflowers & Meadows", draw_19_buttercup_meadow_patch),
    ("Cosmos Breeze Bouquet", "Sunflowers & Meadows", draw_20_cosmos_breeze_bouquet),
    ("Island Hibiscus Blossom", "Tropical & Exotic", draw_21_island_hibiscus_blossom),
    ("Arching Phalaenopsis Orchid", "Tropical & Exotic", draw_22_arching_phalaenopsis_orchid),
    ("Sacred Lotus Pond", "Tropical & Exotic", draw_23_sacred_lotus_pond),
    ("Tropical Hibiscus Canopy", "Tropical & Exotic", draw_24_tropical_hibiscus_canopy),
    ("Potted Butterfly Orchid", "Tropical & Exotic", draw_25_potted_butterfly_orchid),
]
