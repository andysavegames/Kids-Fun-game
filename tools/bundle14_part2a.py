#!/usr/bin/env python3
"""
Medium Bundle 14: Botanical Gardens & Floral Art — Part 2A (Drawings 51-75)
Categories:
  51-60: Lush Leaves & Ferns
  61-70: Fruit Orchard Branches
  71-75: Zen Bonsai Trees (first 5)

Every drawing is hand-crafted with a distinct silhouette, composition,
and clean flood-fill regions strictly inside x=36..564, y=36..764.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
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
from bundle14_part1a import _bow, _clamp_pt, _leaf, arc, cloud_scroll, page_frame
from bundle14_part1b import _sakura_blossom


def _fern_frond(s, bx, by, tx, ty, curve_dx=0, pairs=8, max_leaflet=48, sw=2.4):
    """Feathered woodland fern frond with paired tapering pinnae leaflets."""
    mx = (bx + tx) * 0.5 + curve_dx
    my = (by + ty) * 0.5
    s.extend(open_curve([(bx, by), (mx, my), (tx, ty)], sw=sw + 0.6))
    for k in range(1, pairs + 1):
        t = k / float(pairs + 1)
        # Quadratic Bezier point & tangent
        omt = 1.0 - t
        px = omt * omt * bx + 2 * omt * t * mx + t * t * tx
        py = omt * omt * by + 2 * omt * t * my + t * t * ty
        dx = 2 * omt * (mx - bx) + 2 * t * (tx - mx)
        dy = 2 * omt * (my - by) + 2 * t * (ty - my)
        ang = math.degrees(math.atan2(dy, dx))
        scale = math.sin(t * math.pi) ** 0.72
        lw = max(14, max_leaflet * scale)
        lh = max(6, lw * 0.30)
        for side in (-1, 1):
            la = ang + side * 62
            rad = math.radians(la)
            lx = px + math.cos(rad) * (lw * 0.54)
            ly = py + math.sin(rad) * (lw * 0.54)
            lx, ly = _clamp_pt(lx, ly)
            s.append(rot_oval(lx, ly, lw * 0.52, lh * 0.52, la, fill="white", sw=sw))


def _maple_leaf(s, cx, cy, r=74, tilt=0.0, sw=3.0):
    """Iconic 5-lobe palmately toothed maple leaf with radiating veins."""
    rad0 = math.radians(tilt)
    ca, sa = math.cos(rad0), math.sin(rad0)

    def p(dx, dy):
        return _clamp_pt(cx + dx * ca - dy * sa, cy + dx * sa + dy * ca)

    raw = [
        (0, 0.36), (-0.18, 0.44), (-0.54, 0.42), (-0.42, 0.22),
        (-0.88, 0.04), (-0.64, -0.14), (-0.72, -0.44), (-0.36, -0.34),
        (-0.34, -0.68), (-0.14, -0.58), (0, -1.00), (0.14, -0.58),
        (0.34, -0.68), (0.36, -0.34), (0.72, -0.44), (0.64, -0.14),
        (0.88, 0.04), (0.42, 0.22), (0.54, 0.42), (0.18, 0.44),
    ]
    pts = [p(x * r, y * r) for x, y in raw]
    s.append(poly(pts, fill="white", sw=sw))
    # Five palmate main veins
    for vx, vy in ((0, -0.84), (-0.56, -0.34), (0.56, -0.34), (-0.72, 0.04), (0.72, 0.04)):
        s.append(line(*p(0, 0.30 * r), *p(vx * r, vy * r), sw=1.8))


def _bonsai_cloud_pad(s, cx, cy, rx, ry, sw=3.2):
    """Layered Japanese cloud-pruned bonsai foliage pad."""
    s.append(cloud_scroll(cx, cy, rx * 2.0, ry * 2.0, sw=sw))
    s.append(arc(cx - rx * 0.26, cy + ry * 0.12, rx * 0.42, ry * 0.34, 190, 340, sw=2.0))
    s.append(arc(cx + rx * 0.26, cy + ry * 0.12, rx * 0.42, ry * 0.34, 200, 350, sw=2.0))


# ===========================================================================
# CATEGORY 6: LUSH LEAVES & FERNS (51 - 60)
# ===========================================================================

def draw_51_monstera_tropical_leaf_study():
    """Monumental close-up Swiss-cheese Monstera deliciosa leaf with split lobes & oval fenestrations."""
    s = page_frame("double")
    # Curved robust petiole stem rising from lower left
    s.append(ribbon([(254, 738), (274, 626), (296, 514)], [18, 15, 12], fill="white", sw=3.8))
    # Giant sculpted heart-shaped Monstera leaf with deep scalloped finger slits
    pts = [
        (300, 526), (242, 548), (168, 526), (124, 466), (206, 444), (110, 424),
        (92, 344), (196, 336), (104, 304), (126, 224), (218, 240), (154, 184),
        (216, 118), (274, 178), (300, 98), (326, 178), (384, 118), (446, 184),
        (382, 240), (474, 224), (496, 304), (404, 336), (508, 344), (490, 424),
        (394, 444), (476, 466), (432, 526), (358, 548)
    ]
    s.append(poly(pts, fill="white", sw=4.0))
    # Bold central midrib & branching lateral veins
    s.append(line(300, 524, 300, 126, sw=3.6))
    for vy, dx, dy in ((472, 134, 12), (382, 168, -14), (280, 148, -32), (192, 92, -46)):
        s.append(line(300, vy, 300 - dx, vy + dy, sw=2.4))
        s.append(line(300, vy, 300 + dx, vy + dy, sw=2.4))
    # Iconic oval fenestration Swiss-cheese windows inside leaf blades
    for fx, fy, rx, ry, ang in (
        (246, 396, 18, 10, -14), (354, 396, 18, 10, 14),
        (244, 306, 16, 9, -22), (356, 306, 16, 9, 22),
        (254, 224, 13, 8, -32), (346, 224, 13, 8, 32),
    ):
        s.append(rot_oval(fx, fy, rx, ry, ang, fill="white", sw=2.6))
    # Small baby curled leaf sprouting beside base
    s.append(ribbon([(264, 650), (186, 616), (138, 566)], [10, 8, 6], fill="white", sw=3.0))
    _leaf(s, 124, 548, 54, 24, -142, sw=2.8)
    return s


def draw_52_symmetrical_woodland_ferns():
    """Paired arching woodland sword-fern fronds framing a tall coiled fiddlehead shoot in center."""
    s = page_frame("corners")
    # Mossy forest floor mound & river stones
    s.extend(open_curve([(58, 696), (200, 654), (400, 654), (542, 696)], sw=3.6))
    for sx, sy, rw in ((144, 712, 42), (300, 718, 54), (456, 712, 42)):
        s.append(oval(sx, sy, rw, 16, fill="white", sw=2.6))
    # Outer tall symmetrical arching woodland fern fronds
    _fern_frond(s, 276, 668, 92, 152, curve_dx=-108, pairs=10, max_leaflet=48, sw=2.4)
    _fern_frond(s, 324, 668, 508, 152, curve_dx=108, pairs=10, max_leaflet=48, sw=2.4)
    # Inner medium fern fronds sweeping outward
    _fern_frond(s, 286, 668, 164, 260, curve_dx=-64, pairs=8, max_leaflet=38, sw=2.2)
    _fern_frond(s, 314, 668, 436, 260, curve_dx=64, pairs=8, max_leaflet=38, sw=2.2)
    # Center Hero Coiled Fiddlehead Shoot rising tall
    s.append(ribbon([(300, 668), (298, 456), (300, 286)], [14, 11, 8], fill="white", sw=3.6))
    # Spiral fiddlehead curl at top
    s.append(oval(324, 244, 52, 52, fill="white", sw=3.6))
    s.append(arc(322, 244, 34, 34, -20, 290, sw=3.0))
    s.append(arc(320, 244, 18, 18, 20, 300, sw=2.6))
    s.append(oval(318, 244, 7, 7, fill="white", sw=2.2))
    # Little paired lower leaflets along fiddlehead stalk
    for ly in (566, 514, 462, 410):
        _leaf(s, 274, ly, 24, 9, -152, sw=2.0, vein=False)
        _leaf(s, 326, ly, 24, 9, -28, sw=2.0, vein=False)
    return s


def draw_53_potted_boston_fern_cascade():
    """Ornate Victorian scalloped pedestal urn overflowing with cascading Boston fern fronds."""
    s = page_frame("double")
    # Classic Victorian pedestal urn base
    s.append(rrect(176, 696, 248, 34, 8, fill="white", sw=3.8))
    s.append(poly([(236, 594), (364, 594), (344, 696), (256, 696)], fill="white", sw=3.6))
    # Fluted chalice urn bowl
    s.append(poly([
        (146, 444), (454, 444), (424, 540), (356, 594), (244, 594), (176, 540)
    ], fill="white", sw=4.0))
    s.append(rrect(134, 418, 332, 30, 12, fill="white", sw=3.8))
    for fx in (206, 252, 300, 348, 394):
        s.append(line(fx, 452, 300 + (fx - 300) * 0.62, 588, sw=2.2))
    # Upright fountain of Boston fern fronds bursting upward
    _fern_frond(s, 300, 418, 300, 108, curve_dx=12, pairs=8, max_leaflet=42, sw=2.3)
    _fern_frond(s, 274, 418, 152, 156, curve_dx=-42, pairs=8, max_leaflet=40, sw=2.3)
    _fern_frond(s, 326, 418, 448, 156, curve_dx=42, pairs=8, max_leaflet=40, sw=2.3)
    # Cascading weeping fronds draping over left & right urn lips
    _fern_frond(s, 206, 424, 78, 566, curve_dx=-76, pairs=7, max_leaflet=34, sw=2.2)
    _fern_frond(s, 394, 424, 522, 566, curve_dx=76, pairs=7, max_leaflet=34, sw=2.2)
    _fern_frond(s, 174, 418, 86, 312, curve_dx=-48, pairs=6, max_leaflet=34, sw=2.2)
    _fern_frond(s, 426, 418, 514, 312, curve_dx=48, pairs=6, max_leaflet=34, sw=2.2)
    return s


def draw_54_ginkgo_fan_leaf_branch():
    """Graceful arching Japanese ginkgo branch with iconic bilobed fan-shaped leaves & drifting pair."""
    s = page_frame("scroll")

    def _ginkgo_fan(cx, cy, r=62, angle_deg=-90, sw=3.0):
        rad = math.radians(angle_deg)
        pts = [(cx, cy)]
        for k in range(13):
            t = k / 12.0
            a = rad - 0.92 + t * 1.84
            # Characteristic central bilobed cleft notch!
            notch = 0.72 if abs(t - 0.5) < 0.09 else (0.94 + 0.08 * math.sin(t * math.pi * 4))
            pts.append(_clamp_pt(cx + math.cos(a) * r * notch, cy + math.sin(a) * r * notch))
        s.append(poly(pts, fill="white", sw=sw))
        # Fine radiating fan veins
        for k in range(1, 6):
            a = rad - 0.72 + (k / 6.0) * 1.44
            ex, ey = _clamp_pt(cx + math.cos(a) * r * 0.76, cy + math.sin(a) * r * 0.76)
            s.append(line(cx, cy, ex, ey, sw=1.5))

    # Arching gnarled branch entering from left and sweeping gracefully up-right
    s.append(ribbon([(66, 526), (194, 444), (336, 366), (484, 240)], [18, 14, 11, 7], fill="white", sw=3.8))
    s.append(ribbon([(264, 404), (382, 466), (488, 520)], [11, 8, 5], fill="white", sw=3.2))
    # Slender petioles & Fan-Shaped Ginkgo Leaves
    fans = [
        (164, 466, 134, 344, 78, -110),
        (244, 412, 224, 260, 84, -96),
        (336, 366, 344, 214, 86, -82),
        (434, 286, 466, 174, 76, -64),
        (468, 250, 502, 316, 68, 12),
        (374, 460, 424, 578, 76, 64),
        (214, 440, 176, 574, 74, 116),
    ]
    for sx, sy, lx, ly, lr, ang in fans:
        s.append(line(sx, sy, lx, ly, sw=2.6))
        _ginkgo_fan(lx, ly, r=lr, angle_deg=ang, sw=3.0)
    # Two drifting autumn ginkgo leaves gently floating down near bottom
    _ginkgo_fan(144, 678, r=52, angle_deg=-52, sw=2.6)
    _ginkgo_fan(314, 686, r=56, angle_deg=-124, sw=2.6)
    return s


def draw_55_calathea_striped_leaf_trio():
    """Three bold paddle-shaped peacock Calathea leaves with zebra-stripe feather markings in a modern planter."""
    s = page_frame("double")
    # Modern cylindrical mid-century pot on wooden tripod legs
    s.append(line(204, 650, 178, 734, sw=6.0))
    s.append(line(396, 650, 422, 734, sw=6.0))
    s.append(line(300, 666, 300, 734, sw=5.5))
    s.append(rrect(182, 496, 236, 172, 22, fill="white", sw=4.0))
    s.append(line(186, 546, 414, 546, sw=2.8))
    s.append(line(186, 616, 414, 616, sw=2.8))

    def _calathea_leaf(bx, by, tx, ty, rx, ry, ang):
        s.append(ribbon([(bx, by), ((bx + tx) * 0.5, (by + ty) * 0.5), (tx, ty)], [8, 7, 6], fill="white", sw=3.0))
        rad = math.radians(ang)
        ca, sa = math.cos(rad), math.sin(rad)
        s.append(rot_oval(tx, ty, rx, ry, ang, fill="white", sw=3.6))
        # Midrib & alternating peacock feather stripe bands
        x1, y1 = _clamp_pt(tx - rx * 0.88 * ca, ty - rx * 0.88 * sa)
        x2, y2 = _clamp_pt(tx + rx * 0.88 * ca, ty + rx * 0.88 * sa)
        s.append(line(x1, y1, x2, y2, sw=2.4))
        for k in (-0.56, -0.28, 0.0, 0.28, 0.56):
            cx = tx + rx * k * ca
            cy = ty + rx * k * sa
            w_scale = math.sqrt(max(0.1, 1.0 - k * k)) * ry * 0.72
            for side in (-1, 1):
                sx = cx - side * w_scale * sa + rx * 0.14 * ca
                sy = cy + side * w_scale * ca + rx * 0.14 * sa
                s.append(rot_oval((cx + sx) * 0.5, (cy + sy) * 0.5, w_scale * 0.48, 8, ang + side * 66, fill="white", sw=2.0))

    # 5 Bold Peacock Calathea Paddle Leaves fanned out
    _calathea_leaf(256, 496, 152, 366, 92, 46, -138)
    _calathea_leaf(344, 496, 448, 366, 92, 46, -42)
    _calathea_leaf(278, 496, 224, 240, 104, 52, -110)
    _calathea_leaf(322, 496, 376, 240, 104, 52, -70)
    _calathea_leaf(300, 496, 300, 198, 114, 56, -90)
    return s


def draw_56_eucalyptus_hanging_bundle():
    """Upside-down dried silver-dollar eucalyptus botanical bundle tied with twine & hanging from a nail."""
    s = page_frame("double")
    # Brass wall peg & twine loop at top
    s.append(oval(300, 96, 18, 18, fill="white", sw=3.6))
    s.append(line(300, 114, 276, 214, sw=3.0))
    s.append(line(300, 114, 324, 214, sw=3.0))
    # Bundled wooden stems pointing upward above the tie
    for sx in (266, 282, 300, 318, 334):
        s.append(rrect(sx - 4, 152, 8, 86, 4, fill="white", sw=2.4))
    # Twine wrap & trailing bow at top waist
    s.append(rrect(254, 214, 92, 24, 8, fill="white", sw=3.4))
    _bow(s, 300, 232, w=124, h=38, sw=3.2)

    # 5 Cascading Silver-Dollar Eucalyptus Branches draping downward
    branches = [
        [(266, 238), (192, 396), (132, 578)],
        [(282, 238), (226, 444), (196, 668)],
        [(300, 238), (300, 488), (300, 724)],
        [(318, 238), (374, 444), (404, 668)],
        [(334, 238), (408, 396), (468, 578)],
    ]
    for bpts in branches:
        s.extend(open_curve(bpts, sw=3.0))
        bx, by = bpts[0]
        mx, my = bpts[1]
        tx, ty = bpts[2]
        for k in range(1, 7):
            t = k / 7.0
            omt = 1.0 - t
            px = omt * omt * bx + 2 * omt * t * mx + t * t * tx
            py = omt * omt * by + 2 * omt * t * my + t * t * ty
            r = 26 - k * 2.0
            s.append(oval(max(58, px - r * 0.92), min(736, py), r, r * 0.88, fill="white", sw=2.5))
            s.append(oval(min(542, px + r * 0.92), min(736, py + 6), r, r * 0.88, fill="white", sw=2.5))
    return s


def draw_57_maple_leaf_canopy_study():
    """Botanical plate of 3 bold sugar maple leaves at staggered angles with twin helicopter samara seed pods."""
    s = page_frame("corners")
    # Graceful twig connecting the upper maple leaves
    s.append(ribbon([(124, 594), (242, 466), (376, 344), (476, 214)], [14, 11, 8, 5], fill="white", sw=3.4))
    # Three grand sculpted Sugar Maple Leaves
    s.append(line(242, 466, 204, 260, sw=3.2))
    _maple_leaf(s, 198, 250, r=112, tilt=-22, sw=3.4)
    s.append(line(376, 344, 412, 232, sw=3.0))
    _maple_leaf(s, 418, 224, r=98, tilt=24, sw=3.2)
    s.append(line(324, 396, 386, 514, sw=3.2))
    _maple_leaf(s, 396, 526, r=106, tilt=146, sw=3.4)
    # Pair of winged Maple Helicopter Samara Seed Pods dangling bottom-left
    for sx, sy, tilt in ((174, 626, -12), (244, 656, 18)):
        s.append(oval(sx, sy, 12, 16, fill="white", sw=2.6))
        s.append(rot_oval(sx - 34, sy + 18, 36, 13, tilt - 24, fill="white", sw=2.6))
        s.append(rot_oval(sx + 34, sy + 18, 36, 13, tilt + 24, fill="white", sw=2.6))
    return s


def draw_58_ivy_climbing_stone_wall():
    """Weathered garden stone archway & brick wall draped with trailing lobed English ivy vines."""
    s = page_frame("double")
    # Rustic garden brick wall background with arched stone portal
    for wy in (168, 240, 312, 384, 456, 528, 600, 672):
        s.append(line(56, wy, 544, wy, sw=2.2))
        off = 44 if (wy // 72) % 2 == 0 else 0
        for wx in range(112 + off, 520, 88):
            s.append(line(wx, wy, wx, min(736, wy + 72), sw=2.0))
    # Central arched recessed stone window/doorway
    s.append(poly([(164, 736), (164, 386), (186, 294), (242, 232), (300, 212), (358, 232), (414, 294), (436, 386), (436, 736)], fill="white", sw=4.2))
    s.append(poly([(196, 736), (196, 396), (214, 318), (256, 266), (300, 248), (344, 266), (386, 318), (404, 396), (404, 736)], fill="white", sw=3.2))
    # Recessed wooden door planks & iron ring handle inside arch
    for dx in (248, 300, 352):
        s.append(line(dx, 260, dx, 736, sw=2.2))
    s.append(oval(364, 526, 18, 18, fill="white", sw=3.0))

    def _ivy_leaf(cx, cy, r=36, tilt=0):
        rad = math.radians(tilt)
        ca, sa = math.cos(rad), math.sin(rad)

        def p(x, y):
            return _clamp_pt(cx + x * ca - y * sa, cy + x * sa + y * ca)

        pts = [
            p(0, r * 0.45), p(-r * 0.65, r * 0.35), p(-r * 0.85, -r * 0.15),
            p(-r * 0.38, -r * 0.25), p(0, -r), p(r * 0.38, -r * 0.25),
            p(r * 0.85, -r * 0.15), p(r * 0.65, r * 0.35)
        ]
        s.append(poly(pts, fill="white", sw=2.6))
        s.append(line(*p(0, r * 0.35), *p(0, -r * 0.82), sw=1.6))

    # Cascading English Ivy Vines sweeping across top of wall & down both arch columns
    s.extend(open_curve([(68, 134), (214, 186), (386, 174), (532, 134)], sw=3.6))
    s.extend(open_curve([(132, 158), (112, 344), (144, 526), (118, 696)], sw=3.4))
    s.extend(open_curve([(468, 158), (488, 344), (456, 526), (482, 696)], sw=3.4))
    for ix, iy, ir, ang in (
        (134, 146, 40, -145), (224, 178, 42, -170), (300, 174, 44, 180), (376, 178, 42, 170), (466, 146, 40, 145),
        (114, 266, 38, 120), (144, 376, 36, 140), (118, 496, 38, 115), (146, 616, 38, 135),
        (486, 266, 38, -120), (456, 376, 36, -140), (482, 496, 38, -115), (454, 616, 38, -135),
    ):
        _ivy_leaf(ix, iy, ir, ang)
    return s


def draw_59_banana_leaf_jungle_fan():
    """Dramatic pleated tropical banana leaves fanning from a tall woven seagrass belly basket."""
    s = page_frame("double")
    s.append(line(56, 706, 544, 706, sw=3.4))
    # Woven seagrass belly basket with twin side handles
    s.append(arc(166, 526, 32, 32, 90, 270, sw=3.8))
    s.append(arc(434, 526, 32, 32, -90, 90, sw=3.8))
    s.append(poly([
        (178, 496), (422, 496), (454, 594), (404, 706), (196, 706), (146, 594)
    ], fill="white", sw=4.0))
    # Woven basket horizontal bands & diagonal herringbone weave
    for by in (546, 596, 650):
        s.append(line(166, by, 434, by, sw=2.6))
    for bx in range(194, 414, 38):
        s.append(line(bx, 546, bx + 20, 596, sw=2.0))
        s.append(line(bx + 20, 596, bx, 650, sw=2.0))

    def _banana_blade(bx, by, tx, ty, w=58, tilt=0):
        s.append(ribbon([(bx, by), ((bx + tx) * 0.5, (by + ty) * 0.5), (tx, ty)], [11, 9, 7], fill="white", sw=3.2))
        rad = math.radians(tilt)
        ca, sa = math.cos(rad), math.sin(rad)
        length = math.hypot(tx - bx, ty - by) * 0.72
        cx = bx + (tx - bx) * 0.68
        cy = by + (ty - by) * 0.68
        s.append(rot_oval(cx, cy, length * 0.58, w, tilt, fill="white", sw=3.4))
        # Midrib & pleated parallel tropical rib lines
        x1, y1 = _clamp_pt(cx - length * 0.54 * ca, cy - length * 0.54 * sa)
        x2, y2 = _clamp_pt(cx + length * 0.54 * ca, cy + length * 0.54 * sa)
        s.append(line(x1, y1, x2, y2, sw=2.6))
        for k in (-0.36, -0.18, 0.0, 0.18, 0.36):
            rx = cx + length * k * ca
            ry = cy + length * k * sa
            h = w * math.sqrt(max(0.15, 1.0 - (k * 1.8) ** 2)) * 0.88
            s.append(line(rx, ry, *_clamp_pt(rx - h * sa, ry + h * ca), sw=1.8))
            s.append(line(rx, ry, *_clamp_pt(rx + h * sa, ry - h * ca), sw=1.8))

    # 5 Sweeping Pleated Banana Leaf Blades
    _banana_blade(268, 496, 118, 326, w=48, tilt=-134)
    _banana_blade(332, 496, 482, 326, w=48, tilt=-46)
    _banana_blade(284, 496, 206, 178, w=52, tilt=-106)
    _banana_blade(316, 496, 394, 178, w=52, tilt=-74)
    _banana_blade(300, 496, 300, 144, w=56, tilt=-90)
    return s


def draw_60_fiddlehead_fern_spiral():
    """Sculptural botanical close-up of 3 uncurling coiled fiddlehead fern spirals rising from mossy stones."""
    s = page_frame("scroll")
    # Mossy river stones at bottom
    s.append(oval(156, 676, 86, 42, fill="white", sw=3.4))
    s.append(oval(444, 676, 86, 42, fill="white", sw=3.4))
    s.append(oval(300, 696, 118, 46, fill="white", sw=3.6))

    def _fiddle_coil(bx, by, top_x, top_y, r=74, dir_x=1):
        # Smooth sweeping stem
        s.append(ribbon([(bx, by), ((bx + top_x) * 0.5 - dir_x * 24, (by + top_y) * 0.5), (top_x, top_y)], [18, 14, 10], fill="white", sw=3.8))
        # Multi-turn Nautilus-like coiled fiddlehead head
        cx = top_x + dir_x * (r * 0.42)
        cy = top_y + r * 0.16
        s.append(oval(cx, cy, r, r, fill="white", sw=3.8))
        s.append(oval(cx + dir_x * r * 0.08, cy + r * 0.06, r * 0.72, r * 0.72, fill="white", sw=3.2))
        s.append(oval(cx + dir_x * r * 0.12, cy + r * 0.10, r * 0.44, r * 0.44, fill="white", sw=2.8))
        s.append(oval(cx + dir_x * r * 0.14, cy + r * 0.12, r * 0.18, r * 0.18, fill="white", sw=2.4))
        # Decorative curled pinnae scallops around outer spiral rim
        for i in range(9):
            a = math.radians(-160 + i * 32)
            px = cx + math.cos(a) * (r + 10)
            py = cy + math.sin(a) * (r + 10)
            s.append(oval(*_clamp_pt(px, py), 12, 12, fill="white", sw=2.2))

    # Three staggered sculptural Fiddlehead Coils
    _fiddle_coil(218, 668, 152, 344, r=68, dir_x=-1)
    _fiddle_coil(382, 668, 448, 376, r=62, dir_x=1)
    _fiddle_coil(300, 668, 284, 206, r=86, dir_x=1)
    # Floating woodland spores / dew sparkles
    for sx, sy, sr in ((124, 168, 14), (476, 186, 12), (218, 126, 10)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 4), fill="white", sw=2.0))
    return s


# ===========================================================================
# CATEGORY 7: FRUIT ORCHARD BRANCHES (61 - 70)
# ===========================================================================

def draw_61_sun_ripened_citrus_lemon_bough():
    """Curved Mediterranean lemon branch with glossy leaves, white blossoms, plump lemons & sliced half."""
    s = page_frame("double")
    # Curved orchard lemon branch sweeping left to right
    s.append(ribbon([(66, 286), (214, 240), (382, 276), (528, 214)], [20, 16, 13, 8], fill="white", sw=3.8))
    # Glossy oval citrus leaves
    for lx, ly, ang in ((144, 186, -132), (294, 174, -84), (456, 162, -48), (186, 344, 146), (446, 336, 34)):
        _leaf(s, lx, ly, 62, 28, ang, sw=3.0)
    # Hanging plump lemons with characteristic pointed tips
    for lx, ly, tilt in ((174, 424, -14), (356, 404, 16)):
        s.append(line(lx, ly - 134, lx, ly - 64, sw=3.2))
        s.append(rot_oval(lx, ly, 58, 76, tilt, fill="white", sw=3.8))
        s.append(oval(lx + (16 if tilt > 0 else -16), ly + 74, 16, 12, fill="white", sw=3.2))
        s.append(oval(lx - (12 if tilt > 0 else -12), ly - 72, 14, 10, fill="white", sw=2.8))
    # White 5-petal citrus blossoms tucked along bough
    _sakura_blossom(s, 274, 304, r=42, sw=2.6)
    _sakura_blossom(s, 476, 266, r=36, sw=2.6)
    # Fresh Sliced Lemon Half showing 8 juicy segments at bottom center
    cx, cy, r = 300, 616, 86
    s.append(oval(cx, cy, r, r, fill="white", sw=4.0))
    s.append(oval(cx, cy, r * 0.84, r * 0.84, fill="white", sw=2.8))
    for i in range(8):
        a1 = math.radians(i * 45 + 6)
        a2 = math.radians((i + 1) * 45 - 6)
        am = math.radians((i + 0.5) * 45)
        s.append(poly([
            (cx + math.cos(am) * 14, cy + math.sin(am) * 14),
            (cx + math.cos(a1) * r * 0.74, cy + math.sin(a1) * r * 0.74),
            (cx + math.cos(am) * r * 0.78, cy + math.sin(am) * r * 0.78),
            (cx + math.cos(a2) * r * 0.74, cy + math.sin(a2) * r * 0.74),
        ], fill="white", sw=2.2))
    s.append(oval(cx, cy, 12, 12, fill="white", sw=2.4))
    return s


def draw_62_orchard_apple_harvest_limb():
    """Sturdy gnarled orchard limb heavy with 3 plump apples above a woven autumn harvest basket."""
    s = page_frame("double")
    # Overhead orchard bough
    s.append(ribbon([(58, 224), (218, 198), (386, 232), (538, 186)], [22, 18, 14, 10], fill="white", sw=4.0))
    for lx, ly, ang in ((144, 146, -135), (294, 144, -85), (456, 144, -45), (224, 276, 142), (396, 294, 38)):
        _leaf(s, lx, ly, 52, 24, ang, sw=2.8)

    def _apple(cx, cy, r=52):
        # Classic twin-lobe orchard apple silhouette
        s.append(oval(cx - r * 0.24, cy, r * 0.78, r * 0.94, fill="white", sw=3.4))
        s.append(oval(cx + r * 0.24, cy, r * 0.78, r * 0.94, fill="white", sw=3.4))
        s.append(oval(cx, cy + r * 0.08, r * 0.88, r * 0.84, fill="white", sw=0))
        s.append(arc(cx, cy - r * 0.78, r * 0.36, r * 0.22, 15, 165, sw=2.6))
        s.append(line(cx, cy - r * 0.84, cx + 6, cy - r * 1.24, sw=3.2))

    # 3 Plump Apples hanging from bough
    _apple(164, 344, 56)
    _apple(314, 336, 60)
    _apple(456, 356, 54)
    # Woven orchard harvest basket sitting on grass at bottom filled with picked apples
    s.append(line(52, 712, 548, 712, sw=3.4))
    _apple(232, 536, 44)
    _apple(304, 526, 46)
    _apple(374, 536, 44)
    s.append(poly([(164, 558), (436, 558), (402, 712), (198, 712)], fill="white", sw=4.0))
    s.append(rrect(152, 538, 296, 26, 10, fill="white", sw=3.8))
    for wy in (600, 646, 686):
        s.append(line(178, wy, 422, wy, sw=2.4))
    for wx in (224, 274, 326, 376):
        s.append(line(wx, 566, wx, 708, sw=2.2))
    return s


def draw_63_sweet_cherry_cluster_branch():
    """Graceful curving cherry branch with twin hanging cherry pairs, serrated leaves & perched ladybug."""
    s = page_frame("double")
    # Diagonal woody cherry twig
    s.append(ribbon([(66, 250), (224, 214), (396, 240), (534, 178)], [18, 14, 11, 7], fill="white", sw=3.8))
    # Serrated cherry leaves
    for lx, ly, ang in ((152, 168, -138), (286, 146, -92), (434, 144, -48), (118, 336, 154), (484, 294, 26)):
        _leaf(s, lx, ly, 68, 28, ang, sw=3.0)

    def _cherry_pair(tx, ty, c1x, c1y, c2x, c2y, r=56):
        s.extend(open_curve([(tx, ty), ((tx + c1x) * 0.5 - 12, (ty + c1y) * 0.5), (c1x, c1y - r * 0.85)], sw=3.2))
        s.extend(open_curve([(tx, ty), ((tx + c2x) * 0.5 + 12, (ty + c2y) * 0.5), (c2x, c2y - r * 0.85)], sw=3.2))
        for cx, cy in ((c1x, c1y), (c2x, c2y)):
            s.append(oval(cx, cy, r, r * 0.94, fill="white", sw=3.8))
            # Glossy highlight crescent on cherry
            s.append(rot_oval(cx - r * 0.34, cy - r * 0.24, r * 0.22, r * 0.12, -36, fill="white", sw=2.2))

    # Left & Right Hanging Twin Cherry Clusters
    _cherry_pair(186, 224, 146, 526, 254, 578, r=58)
    _cherry_pair(394, 232, 356, 488, 464, 536, r=56)
    # Cute Spotted Ladybug crawling on the upper-left leaf
    bx, by = 154, 166
    s.append(oval(bx, by, 24, 20, fill="white", sw=3.0))
    s.append(oval(bx + 22, by - 4, 11, 12, fill="white", sw=2.8))
    s.append(line(bx - 22, by, bx + 14, by, sw=2.2))
    for dx, dy in ((-8, -8), (4, -8), (-8, 8), (4, 8)):
        s.append(oval(bx + dx, by + dy, 4, 4, fill="black", sw=1.2))
    # Dainty cherry blossoms tucked in upper center
    _sakura_blossom(s, 300, 276, r=42, sw=2.6)
    return s


def draw_64_mediterranean_olive_branch():
    """Peaceful arching Mediterranean olive wreath bough with lance leaves & clusters of plump oval olives."""
    s = page_frame("scroll")
    # Double ornamental peace-dove sun crest in background
    s.append(oval(300, 396, 204, 204, fill="white", sw=2.6))
    s.append(oval(300, 396, 184, 184, fill="white", sw=1.8))
    # Sweeping diagonal olive branch across the medallion
    s.append(ribbon([(86, 626), (194, 526), (312, 412), (424, 294), (514, 174)], [16, 13, 10, 8, 5], fill="white", sw=3.6))
    s.append(ribbon([(244, 476), (168, 376), (126, 250)], [10, 8, 5], fill="white", sw=3.0))
    s.append(ribbon([(356, 366), (446, 424), (504, 514)], [10, 8, 5], fill="white", sw=3.0))
    # Slender lance-shaped olive leaves paired along branches
    for lx, ly, ang in (
        (134, 548, -142), (218, 574, 54), (112, 336, -158), (214, 312, -48),
        (286, 336, -112), (376, 256, -118), (466, 240, -14), (476, 146, -68),
        (412, 466, 98), (496, 444, 12), (484, 566, 68), (154, 206, -98),
    ):
        _leaf(s, lx, ly, 54, 15, ang, sw=2.6)
    # Plump Hanging Oval Olives with short stems
    olives = [
        (194, 444, -22), (224, 488, 18), (336, 444, -14),
        (376, 486, 26), (396, 316, -24), (434, 344, 16), (274, 266, 20),
    ]
    for ox, oy, tilt in olives:
        s.append(rot_oval(ox, oy, 22, 32, tilt, fill="white", sw=3.2))
        s.append(rot_oval(ox - 6, oy - 8, 6, 11, tilt, fill="white", sw=1.8))
    return s


def draw_65_vineyard_grapevine_arbor():
    """Curling vineyard grapevine trellis with broad lobed leaves & two lush bunches of plump grapes."""
    s = page_frame("double")
    # Overhead rustic wooden vineyard trellis beam
    s.append(rrect(58, 126, 484, 36, 8, fill="white", sw=3.8))
    for rx in (124, 244, 356, 476):
        s.append(rrect(rx - 10, 96, 20, 96, 5, fill="white", sw=3.0))
    # Thick twisting woody grapevine trunk wrapping along beam
    s.append(ribbon([(66, 186), (200, 154), (356, 198), (534, 162)], [14, 12, 11, 9], fill="white", sw=3.4))
    # Broad toothed grape leaves
    _maple_leaf(s, 146, 266, r=78, tilt=-24, sw=3.0)
    _maple_leaf(s, 454, 266, r=78, tilt=24, sw=3.0)
    _maple_leaf(s, 300, 240, r=86, tilt=0, sw=3.2)

    def _grape_bunch(cx, top_y, rows):
        s.append(line(cx, top_y - 44, cx, top_y, sw=3.4))
        for ri, (cnt, r) in enumerate(rows):
            y = top_y + ri * (r * 1.55)
            for i in range(cnt):
                x = cx + (i - (cnt - 1) / 2.0) * (r * 1.85)
                s.append(oval(x, y, r, r, fill="white", sw=2.8))
                s.append(oval(x - r * 0.28, y - r * 0.28, r * 0.22, r * 0.16, fill="white", sw=1.4))

    # Grand Center-Left Grape Bunch & Secondary Right Bunch
    _grape_bunch(224, 366, [(4, 26), (5, 25), (4, 25), (3, 24), (2, 23), (1, 22)])
    _grape_bunch(404, 412, [(3, 25), (4, 24), (3, 24), (2, 23), (1, 22)])
    # Spiraling curling grapevine tendrils
    for tx, ty in ((104, 434), (496, 444), (312, 546)):
        s.append(arc(tx, ty, 30, 30, 0, 290, sw=2.4))
        s.append(arc(tx + 4, ty + 4, 15, 15, 20, 280, sw=2.0))
    return s


def draw_66_summer_peach_orchard_bough():
    """Curved summer orchard bough cradling 3 plump cleft peaches, lance leaves & a buzzing honeybee."""
    s = page_frame("double")
    # Sweeping curved summer peach limb
    s.append(ribbon([(64, 344), (206, 266), (376, 286), (534, 224)], [22, 18, 14, 9], fill="white", sw=4.0))
    # Pointed slender peach leaves fanning behind
    for lx, ly, ang in ((144, 214, -135), (274, 192, -88), (434, 182, -52), (112, 424, 156), (488, 344, 28), (312, 366, 92)):
        _leaf(s, lx, ly, 74, 22, ang, sw=2.8)

    def _peach(cx, cy, r=66):
        # Sculpted heart-tip summer peach with cleft groove
        s.append(poly([
            (cx, cy - r * 0.88),
            (cx + r * 0.54, cy - r * 0.96),
            (cx + r * 1.02, cy - r * 0.24),
            (cx + r * 0.82, cy + r * 0.64),
            (cx, cy + r * 1.04),
            (cx - r * 0.82, cy + r * 0.64),
            (cx - r * 1.02, cy - r * 0.24),
            (cx - r * 0.54, cy - r * 0.96),
        ], fill="white", sw=3.8))
        # Characteristic vertical peach cleft curve
        s.extend(open_curve([(cx + 4, cy - r * 0.82), (cx + r * 0.28, cy), (cx, cy + r * 0.98)], sw=2.4))

    # Three Plump Summer Peaches nestled along the bough
    _peach(198, 434, 72)
    _peach(366, 412, 68)
    _peach(286, 594, 74)
    # Plump buzzing honeybee visiting bottom-right
    bx, by = 468, 566
    s.append(rot_oval(bx - 12, by - 24, 22, 12, -36, fill="white", sw=2.4))
    s.append(rot_oval(bx + 12, by - 24, 22, 12, 36, fill="white", sw=2.4))
    s.append(oval(bx, by, 28, 20, fill="white", sw=3.0))
    s.append(line(bx - 8, by - 19, bx - 8, by + 19, sw=2.6))
    s.append(line(bx + 6, by - 19, bx + 6, by + 19, sw=2.6))
    s.append(oval(bx - 18, by - 4, 4, 4, fill="black", sw=1.5))
    return s


def draw_67_golden_pear_botanical_study():
    """Botanical orchard plate with hanging Bartlett pears, pear blossoms & a halved pear slice showing seeds."""
    s = page_frame("double")
    # Arching pear bough across top
    s.append(ribbon([(66, 214), (224, 178), (382, 206), (534, 168)], [18, 15, 12, 8], fill="white", sw=3.8))
    for lx, ly, ang in ((132, 144, -142), (300, 134, -84), (468, 132, -38), (224, 250, 142), (434, 256, 36)):
        _leaf(s, lx, ly, 56, 26, ang, sw=2.8)

    def _pear(cx, cy, sc=1.0, tilt=0):
        rad = math.radians(tilt)
        ca, sa = math.cos(rad), math.sin(rad)

        def p(dx, dy):
            return _clamp_pt(cx + (dx * ca - dy * sa) * sc, cy + (dx * sa + dy * ca) * sc)

        pts = [
            p(0, -96), p(28, -74), p(36, -24), p(68, 36), p(56, 86),
            p(0, 104), p(-56, 86), p(-68, 36), p(-36, -24), p(-28, -74)
        ]
        s.append(smooth_poly(pts, fill="white", sw=3.8))
        s.append(line(*p(0, -94), *p(6, -134), sw=3.2))

    # Two hanging whole Bartlett pears
    _pear(174, 404, sc=0.98, tilt=-10)
    _pear(424, 386, sc=0.92, tilt=12)
    # White pear blossom between them
    _sakura_blossom(s, 300, 276, r=44, sw=2.6)
    # Cutaway Halved Pear resting at bottom center showing core & twin teardrop seeds
    _pear(300, 594, sc=0.96, tilt=0)
    s.append(oval(300, 622, 24, 34, fill="white", sw=2.4))
    s.append(rot_oval(290, 622, 7, 13, -14, fill="white", sw=2.2))
    s.append(rot_oval(310, 622, 7, 13, 14, fill="white", sw=2.2))
    return s


def draw_68_pomegranate_crown_branch():
    """Ornate orchard branch bearing two crowned pomegranates (one split open revealing jewel seed chambers)."""
    s = page_frame("corners")
    # Curved Mediterranean pomegranate bough
    s.append(ribbon([(66, 250), (224, 214), (376, 244), (532, 186)], [18, 15, 12, 8], fill="white", sw=3.8))
    for lx, ly, ang in ((144, 168, -138), (286, 158, -88), (446, 148, -46), (112, 326, 158), (488, 294, 26)):
        _leaf(s, lx, ly, 58, 20, ang, sw=2.8)

    # 1. Left Whole Crowned Pomegranate hanging from branch
    px, py, pr = 194, 412, 86
    s.append(line(px, 224, px, py - pr, sw=3.4))
    s.append(oval(px, py, pr, pr * 0.96, fill="white", sw=4.0))
    # Characteristic 5-point royal calyx crown at bottom of pomegranate
    s.append(poly([
        (px - 28, py + pr - 8), (px - 34, py + pr + 26), (px - 14, py + pr + 10),
        (px, py + pr + 30), (px + 14, py + pr + 10), (px + 34, py + pr + 26), (px + 28, py + pr - 8)
    ], fill="white", sw=3.4))
    s.append(arc(px, py, pr * 0.72, pr * 0.72, 135, 225, sw=2.2))

    # 2. Right-Lower Cut-Open Pomegranate displaying segmented jewel aril chambers
    cx, cy, cr = 396, 526, 102
    s.append(oval(cx, cy, cr, cr * 0.96, fill="white", sw=4.0))
    s.append(oval(cx, cy, cr * 0.84, cr * 0.80, fill="white", sw=2.8))
    s.append(poly([
        (cx - 26, cy - cr + 6), (cx - 32, cy - cr - 28), (cx - 12, cy - cr - 10),
        (cx, cy - cr - 32), (cx + 12, cy - cr - 10), (cx + 32, cy - cr - 28), (cx + 26, cy - cr + 6)
    ], fill="white", sw=3.4))
    # Five radiating seed chambers filled with jewel seeds
    for i in range(5):
        a = math.radians(i * 72 - 90)
        s.append(line(cx, cy, cx + math.cos(a) * cr * 0.80, cy + math.sin(a) * cr * 0.76, sw=2.6))
        am = math.radians(i * 72 - 54)
        for dist, sr in ((cr * 0.34, 11), (cr * 0.58, 12)):
            s.append(oval(cx + math.cos(am) * dist, cy + math.sin(am) * dist, sr, sr * 0.88, fill="white", sw=2.0))
        s.append(oval(cx + math.cos(am - 0.22) * cr * 0.56, cy + math.sin(am - 0.22) * cr * 0.56, 10, 9, fill="white", sw=2.0))
        s.append(oval(cx + math.cos(am + 0.22) * cr * 0.56, cy + math.sin(am + 0.22) * cr * 0.56, 10, 9, fill="white", sw=2.0))
    return s


def draw_69_wild_blackberry_bramble():
    """Curving thorny woodland bramble arching with clustered blackberries, blossoms & trifoliate leaves."""
    s = page_frame("double")
    # Arching thorny bramble cane across canvas
    s.append(ribbon([(72, 650), (154, 466), (294, 344), (446, 376), (528, 526)], [16, 13, 11, 9, 6], fill="white", sw=3.6))
    # Little thorns along bramble cane
    for tx, ty, dx in ((116, 558, -22), (224, 396, -18), (382, 356, 18), (496, 444, 22)):
        s.append(poly([(tx, ty - 8), (tx + dx, ty), (tx, ty + 8)], fill="white", sw=2.4))
    # Trifoliate bramble leaves
    for lx, ly, ang in ((144, 356, -138), (224, 240, -108), (376, 250, -64), (476, 312, -28), (194, 578, 146), (424, 578, 34)):
        _leaf(s, lx, ly, 58, 28, ang, sw=2.8)

    def _blackberry(cx, top_y, sc=1.0):
        # Crown calyx sepals
        for dx in (-22, 0, 22):
            s.append(poly([(cx, top_y), (cx + dx * sc, top_y - 22 * sc), (cx + dx * 0.4 * sc, top_y + 4)], fill="white", sw=2.4))
        # Plump cluster of drupelets
        rows = [(3, 18), (4, 18), (4, 17), (3, 16), (2, 15)]
        for ri, (cnt, r) in enumerate(rows):
            y = top_y + (ri + 0.6) * (r * 1.45 * sc)
            for i in range(cnt):
                x = cx + (i - (cnt - 1) / 2.0) * (r * 1.55 * sc)
                s.append(oval(x, y, r * sc, r * sc, fill="white", sw=2.6))

    # 3 Lush Blackberry Clusters hanging from bramble
    _blackberry(154, 486, 0.96)
    _blackberry(304, 424, 1.12)
    _blackberry(456, 476, 0.92)
    # 5-petal wild bramble flowers crowning top
    _sakura_blossom(s, 300, 198, r=48, sw=2.8)
    _sakura_blossom(s, 446, 214, r=38, sw=2.6)
    return s


def draw_70_fig_tree_mediterranean_branch():
    """Broad scalloped fig leaves framing teardrop Mediterranean orchard figs (one halved showing seed interior)."""
    s = page_frame("double")
    # Stout curved Mediterranean fig branch
    s.append(ribbon([(66, 260), (218, 224), (382, 250), (534, 198)], [20, 16, 13, 8], fill="white", sw=3.8))

    def _fig_leaf(cx, cy, r=86, tilt=0):
        # Iconic 5-fingered scalloped broad fig leaf
        rad = math.radians(tilt)
        ca, sa = math.cos(rad), math.sin(rad)

        def p(dx, dy):
            return _clamp_pt(cx + dx * ca - dy * sa, cy + dx * sa + dy * ca)

        lobes = [(-135, 0.72), (-90, 0.88), (-45, 0.72), (-165, 0.56), (-15, 0.56)]
        s.append(oval(cx, cy, r * 0.48, r * 0.44, fill="white", sw=3.0))
        for deg, sc in lobes:
            ra = math.radians(deg + tilt)
            s.append(rot_oval(*_clamp_pt(cx + math.cos(ra) * r * 0.56 * sc, cy + math.sin(ra) * r * 0.56 * sc),
                              r * 0.44 * sc, r * 0.24 * sc, deg + tilt, fill="white", sw=3.0))
            s.append(line(cx, cy, *_clamp_pt(cx + math.cos(ra) * r * 0.82 * sc, cy + math.sin(ra) * r * 0.82 * sc), sw=1.8))

    _fig_leaf(164, 178, r=88, tilt=-18)
    _fig_leaf(434, 178, r=88, tilt=18)
    _fig_leaf(300, 168, r=92, tilt=0)

    def _teardrop_fig(cx, cy, sc=1.0, tilt=0):
        rad = math.radians(tilt)
        ca, sa = math.cos(rad), math.sin(rad)

        def p(dx, dy):
            return _clamp_pt(cx + (dx * ca - dy * sa) * sc, cy + (dx * sa + dy * ca) * sc)

        pts = [
            p(0, -104), p(20, -68), p(52, -16), p(72, 36), p(54, 86),
            p(0, 102), p(-54, 86), p(-72, 36), p(-52, -16), p(-20, -68)
        ]
        s.append(smooth_poly(pts, fill="white", sw=3.8))
        s.append(line(*p(0, -102), *p(0, -124), sw=3.2))

    # Two Hanging Whole Figs & One Halved Fig revealing sweet seed interior
    _teardrop_fig(174, 412, sc=0.98, tilt=-12)
    _teardrop_fig(434, 396, sc=0.92, tilt=14)
    _teardrop_fig(300, 588, sc=1.02, tilt=0)
    # Interior teardrop flesh & radiating seed cavity of halved fig
    s.append(oval(300, 616, 48, 56, fill="white", sw=2.6))
    for i in range(10):
        a = math.radians(i * 36)
        s.append(oval(300 + math.cos(a) * 26, 616 + math.sin(a) * 32, 6, 6, fill="white", sw=1.8))
    s.append(oval(300, 616, 10, 12, fill="white", sw=2.0))
    return s


# ===========================================================================
# CATEGORY 8: ZEN BONSAI TREES (71 - 75, Part 2A)
# ===========================================================================

def draw_71_windswept_pine_bonsai():
    """Classic asymmetric Japanese black pine bonsai leaning gracefully right in a rectangular tray."""
    s = page_frame("scroll")
    # Carved zen wooden display table
    s.append(rrect(76, 668, 448, 28, 6, fill="white", sw=3.8))
    s.append(rrect(106, 696, 36, 40, 5, fill="white", sw=3.4))
    s.append(rrect(458, 696, 36, 40, 5, fill="white", sw=3.4))
    # Rectangular glazed ceramic bonsai tray with corner feet
    s.append(poly([(114, 546), (486, 546), (464, 668), (136, 668)], fill="white", sw=4.0))
    s.append(rrect(104, 526, 392, 24, 6, fill="white", sw=3.8))
    s.append(rrect(144, 578, 312, 58, 6, fill="white", sw=2.2))
    # Mossy soil mound & exposed surface roots (nebari)
    s.extend(open_curve([(132, 526), (242, 488), (376, 496), (468, 526)], sw=3.2))
    # Gnarled S-curved windswept pine trunk leaning dynamically right
    s.append(ribbon([
        (224, 514), (206, 424), (264, 344), (356, 286), (424, 214)
    ], [34, 24, 18, 13, 8], fill="white", sw=4.0))
    # Reaching lateral pine boughs
    s.append(ribbon([(226, 396), (154, 366), (118, 344)], [14, 10, 6], fill="white", sw=3.2))
    s.append(ribbon([(284, 326), (224, 260), (178, 214)], [13, 9, 6], fill="white", sw=3.2))
    s.append(ribbon([(344, 294), (424, 326), (484, 344)], [13, 9, 6], fill="white", sw=3.2))
    # Layered Sculpted Pine Cloud Foliage Pads
    _bonsai_cloud_pad(s, 134, 326, 76, 44, sw=3.2)
    _bonsai_cloud_pad(s, 198, 206, 86, 48, sw=3.2)
    _bonsai_cloud_pad(s, 456, 336, 84, 46, sw=3.2)
    _bonsai_cloud_pad(s, 398, 186, 108, 58, sw=3.4)
    _bonsai_cloud_pad(s, 300, 146, 82, 44, sw=3.2)
    return s


def draw_72_blooming_sakura_bonsai():
    """Twisted cherry blossom bonsai crowned with 5-petal sakura clouds & drifting petals in an oval bowl."""
    s = page_frame("scroll")
    # Serene rising sun disk behind canopy
    s.append(oval(300, 266, 144, 144, fill="white", sw=2.4))
    # Rounded oval ceramic bonsai pot with curved feet
    s.append(rrect(186, 676, 44, 34, 8, fill="white", sw=3.4))
    s.append(rrect(370, 676, 44, 34, 8, fill="white", sw=3.4))
    s.append(poly([(112, 546), (488, 546), (446, 676), (154, 676)], fill="white", sw=4.0))
    s.append(rrect(100, 526, 400, 24, 10, fill="white", sw=3.8))
    # Twisted sculptural cherry trunk & spreading branches
    s.append(ribbon([(300, 526), (274, 434), (318, 344), (294, 244)], [30, 22, 16, 10], fill="white", sw=3.8))
    s.append(ribbon([(284, 404), (194, 356), (132, 304)], [14, 10, 6], fill="white", sw=3.2))
    s.append(ribbon([(312, 356), (404, 316), (472, 266)], [14, 10, 6], fill="white", sw=3.2))
    # Puffy flowering clouds studded with crisp 5-petal Sakura blooms
    _bonsai_cloud_pad(s, 148, 286, 84, 52, sw=3.0)
    _bonsai_cloud_pad(s, 452, 266, 84, 52, sw=3.0)
    _bonsai_cloud_pad(s, 300, 198, 126, 68, sw=3.2)
    for bx, by, r in ((128, 286, 30), (186, 260, 28), (254, 194, 34), (336, 186, 34), (414, 248, 30), (474, 276, 28), (296, 240, 30)):
        _sakura_blossom(s, bx, by, r=r, sw=2.2)
    # Drifting sakura petals falling gently past the pot
    for px, py, ang in ((108, 424, -28), (488, 412, 34), (204, 466, 18), (412, 466, -24), (244, 514, 10), (366, 512, -16)):
        s.append(rot_oval(px, py, 14, 8, ang, fill="white", sw=2.0))
    return s


def draw_73_cascade_cliff_bonsai():
    """Dramatic waterfall-style kengai bonsai cascading down past a tall hexagonal pedestal pot."""
    s = page_frame("double")
    # Tall sleek hexagonal cascade bonsai pot perched on upper-left ledge
    s.append(rrect(74, 444, 232, 28, 6, fill="white", sw=3.6))
    s.append(poly([(106, 260), (274, 260), (250, 444), (130, 444)], fill="white", sw=4.0))
    s.append(rrect(94, 240, 192, 24, 8, fill="white", sw=3.8))
    s.append(line(156, 264, 166, 442, sw=2.2))
    s.append(line(224, 264, 214, 442, sw=2.2))
    # Dramatic Kengai Cascade Trunk arching up out of pot then plunging down right!
    s.append(ribbon([
        (190, 240), (218, 152), (312, 168), (366, 286), (394, 444), (446, 578), (412, 676)
    ], [28, 22, 18, 15, 12, 9, 6], fill="white", sw=4.0))
    # Secondary cascading ledges
    s.append(ribbon([(366, 304), (456, 276)], [11, 7], fill="white", sw=3.0))
    s.append(ribbon([(388, 444), (312, 466)], [11, 7], fill="white", sw=3.0))
    # Tiered Cascading Foliage Clouds tumbling from top crown to bottom tip
    _bonsai_cloud_pad(s, 238, 144, 92, 50, sw=3.2)
    _bonsai_cloud_pad(s, 452, 266, 78, 46, sw=3.2)
    _bonsai_cloud_pad(s, 336, 456, 86, 48, sw=3.2)
    _bonsai_cloud_pad(s, 456, 546, 78, 46, sw=3.2)
    _bonsai_cloud_pad(s, 404, 676, 86, 48, sw=3.2)
    # Zen pebbles along bottom floor
    for rx, ry, rw in ((132, 706, 42), (232, 718, 48)):
        s.append(oval(rx, ry, rw, 16, fill="white", sw=2.6))
    return s


def draw_74_twin_trunk_maple_bonsai():
    """Elegant dual-trunk Japanese maple bonsai (Sokan) with star maple canopies in a raked zen tray."""
    s = page_frame("double")
    # Wide shallow zen porcelain tray with raked sand ripples
    s.append(poly([(76, 578), (524, 578), (492, 686), (108, 686)], fill="white", sw=4.0))
    s.append(rrect(64, 558, 472, 24, 10, fill="white", sw=3.8))
    s.append(rrect(134, 686, 46, 26, 6, fill="white", sw=3.4))
    s.append(rrect(420, 686, 46, 26, 6, fill="white", sw=3.4))
    # Mossy base & twin father-and-son trunks (tall main trunk + graceful companion trunk)
    s.extend(open_curve([(112, 558), (242, 514), (376, 520), (488, 558)], sw=3.2))
    # Tall left trunk
    s.append(ribbon([(256, 540), (224, 412), (244, 286), (224, 178)], [28, 20, 14, 8], fill="white", sw=3.8))
    s.append(ribbon([(236, 356), (154, 316)], [12, 7], fill="white", sw=3.0))
    # Graceful shorter right companion trunk
    s.append(ribbon([(318, 540), (376, 444), (424, 344)], [20, 14, 9], fill="white", sw=3.6))
    # Layered Maple Leaf Cloud Canopies accented with crisp mini maple leaves
    _bonsai_cloud_pad(s, 144, 304, 78, 46, sw=3.0)
    _bonsai_cloud_pad(s, 232, 168, 112, 60, sw=3.2)
    _bonsai_cloud_pad(s, 336, 260, 82, 46, sw=3.0)
    _bonsai_cloud_pad(s, 434, 336, 92, 52, sw=3.2)
    for mx, my, mr, ang in ((144, 304, 36, -18), (228, 168, 42, 6), (336, 260, 34, 18), (434, 336, 38, 14)):
        _maple_leaf(s, mx, my, r=mr, tilt=ang, sw=2.2)
    return s


def draw_75_lantern_garden_bonsai():
    """Ancient gnarled juniper bonsai perched beside a miniature stone Japanese toro lantern & zen stones."""
    s = page_frame("scroll")
    # Wide rectangular zen dish garden tray
    s.append(poly([(68, 578), (532, 578), (504, 696), (96, 696)], fill="white", sw=4.0))
    s.append(rrect(58, 558, 484, 24, 8, fill="white", sw=3.8))
    # Raked zen gravel lines across front of dish
    for gy in (598, 626, 654):
        s.append(line(108, gy, 492, gy, sw=2.0))
    # Miniature Stone Japanese Toro Lantern standing on right side of bonsai garden
    lx = 434
    s.append(rrect(lx - 34, 526, 68, 32, 6, fill="white", sw=3.2))
    s.append(rrect(lx - 18, 444, 36, 82, 5, fill="white", sw=3.2))
    s.append(rrect(lx - 32, 386, 64, 58, 6, fill="white", sw=3.4))
    s.append(oval(lx, 414, 14, 18, fill="white", sw=2.6))
    s.append(poly([(lx - 52, 388), (lx, 340), (lx + 52, 388)], fill="white", sw=3.6))
    s.append(oval(lx, 328, 12, 12, fill="white", sw=2.8))
    # Ancient Gnarled Juniper Bonsai arching protectively over the lantern from left
    s.append(ribbon([(186, 558), (154, 444), (194, 316), (294, 232), (386, 206)], [34, 26, 19, 13, 8], fill="white", sw=4.0))
    s.append(ribbon([(174, 386), (118, 326)], [14, 8], fill="white", sw=3.2))
    _bonsai_cloud_pad(s, 134, 294, 78, 48, sw=3.2)
    _bonsai_cloud_pad(s, 244, 206, 98, 56, sw=3.4)
    _bonsai_cloud_pad(s, 396, 198, 96, 52, sw=3.2)
    # Two sculpted zen garden boulders at base
    s.append(oval(274, 536, 48, 26, fill="white", sw=3.0))
    s.append(oval(336, 544, 32, 18, fill="white", sw=2.8))
    return s


PART_2A_ITEMS = [
    ("Monstera Tropical Leaf Study", "Lush Leaves & Ferns", draw_51_monstera_tropical_leaf_study),
    ("Symmetrical Woodland Ferns", "Lush Leaves & Ferns", draw_52_symmetrical_woodland_ferns),
    ("Potted Boston Fern Cascade", "Lush Leaves & Ferns", draw_53_potted_boston_fern_cascade),
    ("Ginkgo Fan Leaf Branch", "Lush Leaves & Ferns", draw_54_ginkgo_fan_leaf_branch),
    ("Calathea Striped Leaf Trio", "Lush Leaves & Ferns", draw_55_calathea_striped_leaf_trio),
    ("Eucalyptus Hanging Bundle", "Lush Leaves & Ferns", draw_56_eucalyptus_hanging_bundle),
    ("Maple Leaf Canopy Study", "Lush Leaves & Ferns", draw_57_maple_leaf_canopy_study),
    ("Ivy Climbing Stone Wall", "Lush Leaves & Ferns", draw_58_ivy_climbing_stone_wall),
    ("Banana Leaf Jungle Fan", "Lush Leaves & Ferns", draw_59_banana_leaf_jungle_fan),
    ("Fiddlehead Fern Spiral", "Lush Leaves & Ferns", draw_60_fiddlehead_fern_spiral),
    ("Sun-Ripened Citrus Lemon Bough", "Fruit Orchard Branches", draw_61_sun_ripened_citrus_lemon_bough),
    ("Orchard Apple Harvest Limb", "Fruit Orchard Branches", draw_62_orchard_apple_harvest_limb),
    ("Sweet Cherry Cluster Branch", "Fruit Orchard Branches", draw_63_sweet_cherry_cluster_branch),
    ("Mediterranean Olive Branch", "Fruit Orchard Branches", draw_64_mediterranean_olive_branch),
    ("Vineyard Grapevine Arbor", "Fruit Orchard Branches", draw_65_vineyard_grapevine_arbor),
    ("Summer Peach Orchard Bough", "Fruit Orchard Branches", draw_66_summer_peach_orchard_bough),
    ("Golden Pear Botanical Study", "Fruit Orchard Branches", draw_67_golden_pear_botanical_study),
    ("Pomegranate Crown Branch", "Fruit Orchard Branches", draw_68_pomegranate_crown_branch),
    ("Wild Blackberry Bramble", "Fruit Orchard Branches", draw_69_wild_blackberry_bramble),
    ("Fig Tree Mediterranean Branch", "Fruit Orchard Branches", draw_70_fig_tree_mediterranean_branch),
    ("Windswept Pine Bonsai", "Zen Bonsai Trees", draw_71_windswept_pine_bonsai),
    ("Blooming Sakura Bonsai", "Zen Bonsai Trees", draw_72_blooming_sakura_bonsai),
    ("Cascade Cliff Bonsai", "Zen Bonsai Trees", draw_73_cascade_cliff_bonsai),
    ("Twin-Trunk Maple Bonsai", "Zen Bonsai Trees", draw_74_twin_trunk_maple_bonsai),
    ("Lantern Garden Bonsai", "Zen Bonsai Trees", draw_75_lantern_garden_bonsai),
]
