#!/usr/bin/env python3
"""
Medium Bundle 14: Botanical Gardens & Floral Art — Part 2B (Drawings 76-100)
Categories:
  76-80: Zen Bonsai Trees (second 5)
  81-90: Woodland Mushrooms
  91-100: Floral Wreaths

Every drawing is hand-crafted with a distinct silhouette, composition,
and clean flood-fill regions strictly inside x=36..564, y=36..764.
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
    smooth_poly,
    star_pts,
)
from bundle14_part1a import (
    _bow,
    _butterfly,
    _clamp_pt,
    _daisy_bloom,
    _leaf,
    _peony_bloom,
    _rose_bloom,
    _sunflower_head,
    arc,
    cloud_scroll,
    page_frame,
)
from bundle14_part1b import _echeveria_rosette, _sakura_blossom
from bundle14_part2a import _bonsai_cloud_pad, _fern_frond, _maple_leaf


def _acorn(s, cx, cy, r=24, tilt=0.0, sw=2.6):
    """Plump woodland oak acorn with cross-hatched cap and tip nib."""
    rad = math.radians(tilt)
    ca, sa = math.cos(rad), math.sin(rad)

    def pt(dx, dy):
        return _clamp_pt(cx + dx * ca - dy * sa, cy + dx * sa + dy * ca)

    # Nut body
    s.append(rot_oval(*pt(0, r * 0.25), r * 0.68, r * 0.82, tilt, fill="white", sw=sw))
    # Pointed bottom nib
    s.append(poly([pt(-r * 0.14, r * 1.00), pt(0, r * 1.24), pt(r * 0.14, r * 1.00)], fill="white", sw=sw - 0.3))
    # Scalloped textured cap
    s.append(rot_oval(*pt(0, -r * 0.36), r * 0.84, r * 0.44, tilt, fill="white", sw=sw + 0.2))
    # Cap cross-hatch lines
    for dx in (-0.42, 0.0, 0.42):
        s.append(line(*pt(dx * r, -r * 0.72), *pt((dx + 0.18) * r, -r * 0.04), sw=1.5))
        s.append(line(*pt(dx * r, -r * 0.04), *pt((dx + 0.18) * r, -r * 0.72), sw=1.5))
    # Short woody stem on top
    s.append(line(*pt(0, -r * 0.78), *pt(r * 0.14, -r * 1.18), sw=sw))


def _hibiscus_bloom(s, cx, cy, r=52, sw=2.8):
    """Lush 5-petal tropical island hibiscus with long protruding stamen column."""
    for i in range(5):
        ang = math.radians(i * 72 - 90)
        px = cx + math.cos(ang) * r * 0.56
        py = cy + math.sin(ang) * r * 0.56
        s.append(rot_oval(px, py, r * 0.52, r * 0.42, i * 72 - 90, fill="white", sw=sw))
        # Petal central vein
        s.append(line(cx, cy, cx + math.cos(ang) * r * 0.78, cy + math.sin(ang) * r * 0.78, sw=1.6))
    s.append(oval(cx, cy, r * 0.22, r * 0.22, fill="white", sw=sw - 0.2))
    # Sweeping tropical stamen pistil column
    s.append(ribbon([(cx, cy), (cx + r * 0.30, cy - r * 0.34), (cx + r * 0.62, cy - r * 0.56)], [5, 4, 3], fill="white", sw=2.2))
    for da in (-22, 0, 22):
        a = math.radians(-42 + da)
        s.append(oval(cx + r * 0.62 + math.cos(a) * 10, cy - r * 0.56 + math.sin(a) * 10, 4.5, 4.5, fill="white", sw=1.8))


def _toadstool(s, cx, cap_y, cap_rx, cap_ry, stem_h, stem_w=28, lean=0, spots=5, sw=3.4):
    """Classic woodland toadstool with domed cap, gills collar, ringed stalk & spots."""
    bx = cx + lean
    by = cap_y + stem_h
    # Stem tapering slightly toward cap
    stem_pts = [
        _clamp_pt(cx - stem_w * 0.42, cap_y + cap_ry * 0.28),
        _clamp_pt(cx + stem_w * 0.42, cap_y + cap_ry * 0.28),
        _clamp_pt(bx + stem_w * 0.64, by),
        _clamp_pt(bx - stem_w * 0.64, by),
    ]
    s.append(poly(stem_pts, fill="white", sw=sw))
    # Ruffled veil skirt ring midway down stem
    mx = cx + lean * 0.42
    my = cap_y + stem_h * 0.42
    s.append(poly([
        _clamp_pt(mx - stem_w * 0.68, my + 8),
        _clamp_pt(mx - stem_w * 0.46, my - 10),
        _clamp_pt(mx + stem_w * 0.46, my - 10),
        _clamp_pt(mx + stem_w * 0.68, my + 8),
        _clamp_pt(mx, my + 16),
    ], fill="white", sw=2.4))
    # Underside gill rim oval
    s.append(oval(cx, cap_y + cap_ry * 0.30, cap_rx * 0.92, cap_ry * 0.32, fill="white", sw=sw - 0.4))
    for gx in range(-4, 5):
        s.append(line(cx + gx * (cap_rx * 0.16), cap_y + cap_ry * 0.14, cx + gx * (cap_rx * 0.19), cap_y + cap_ry * 0.44, sw=1.5))
    # Domed mushroom cap polygon
    cap_pts = []
    for k in range(17):
        ang = math.pi + k * (math.pi / 16.0)
        px = cx + math.cos(ang) * cap_rx
        py = cap_y + cap_ry * 0.28 + math.sin(ang) * cap_ry
        cap_pts.append(_clamp_pt(px, py))
    s.append(poly(cap_pts, fill="white", sw=sw + 0.3))
    # Polka-dot warts on cap
    spot_specs = [
        (0.0, -0.46, 0.15, 0.13),
        (-0.48, -0.18, 0.13, 0.11),
        (0.48, -0.18, 0.13, 0.11),
        (-0.24, -0.34, 0.10, 0.09),
        (0.26, -0.34, 0.10, 0.09),
        (-0.68, 0.04, 0.09, 0.08),
        (0.68, 0.04, 0.09, 0.08),
    ][:spots]
    for sx, sy, srx, sry in spot_specs:
        s.append(oval(cx + sx * cap_rx, cap_y + cap_ry * 0.28 + sy * cap_ry, cap_rx * srx, cap_ry * sry, fill="white", sw=2.2))


# ===========================================================================
# CATEGORY 8: ZEN BONSAI TREES (76 - 80, Part 2B)
# ===========================================================================

def draw_76_root_over_rock_bonsai():
    """Sekijoju root-over-rock bonsai clinging dramatically over a faceted mountain crag."""
    s = page_frame("double")
    # Shallow oval ceramic suiban tray with feet
    s.append(poly([(78, 636), (522, 636), (488, 704), (112, 704)], fill="white", sw=4.0))
    s.append(rrect(68, 616, 464, 24, 10, fill="white", sw=3.8))
    s.append(rrect(134, 704, 52, 22, 6, fill="white", sw=3.4))
    s.append(rrect(414, 704, 52, 22, 6, fill="white", sw=3.4))
    # Still water ripple rings inside suiban tray
    s.append(line(110, 628, 196, 628, sw=2.0))
    s.append(line(404, 628, 490, 628, sw=2.0))
    # Craggy faceted centerpiece mountain boulder rising from tray
    rock = [
        (178, 616), (156, 540), (192, 466), (252, 412), (314, 396),
        (386, 424), (434, 488), (446, 558), (416, 616),
    ]
    s.append(poly(rock, fill="white", sw=4.0))
    # Angular mineral facet ridge lines across the crag
    s.append(line(252, 412, 276, 512, sw=2.2))
    s.append(line(276, 512, 210, 614, sw=2.2))
    s.append(line(276, 512, 368, 546, sw=2.2))
    s.append(line(368, 546, 386, 424, sw=2.2))
    # Exposed sinewy bonsai roots clasping down over the rock face into tray
    s.append(ribbon([(282, 414), (242, 478), (218, 552), (202, 616)], [14, 11, 9, 8], fill="white", sw=3.2))
    s.append(ribbon([(308, 408), (312, 492), (332, 560), (350, 616)], [16, 12, 10, 8], fill="white", sw=3.2))
    s.append(ribbon([(332, 416), (378, 474), (404, 548), (402, 616)], [12, 10, 8, 7], fill="white", sw=3.0))
    # Sweeping bonsai trunk rising from rock summit
    s.append(ribbon([(304, 412), (264, 344), (296, 264), (368, 212)], [30, 22, 16, 10], fill="white", sw=4.0))
    s.append(ribbon([(274, 314), (176, 272)], [14, 8], fill="white", sw=3.2))
    s.append(ribbon([(306, 256), (222, 186)], [14, 8], fill="white", sw=3.2))
    # Four sculptural bonsai cloud pads balancing the crown
    _bonsai_cloud_pad(s, 162, 254, 86, 48, sw=3.2)
    _bonsai_cloud_pad(s, 232, 162, 104, 54, sw=3.4)
    _bonsai_cloud_pad(s, 396, 184, 98, 50, sw=3.4)
    _bonsai_cloud_pad(s, 452, 276, 72, 40, sw=3.0)
    # Flanking tiny pebble stones on tray
    s.append(oval(134, 604, 24, 14, fill="white", sw=2.6))
    s.append(oval(468, 604, 22, 13, fill="white", sw=2.6))
    return s


def draw_77_weeping_willow_bonsai():
    """Graceful weeping willow bonsai with drooping ribbon-like leaf curtains over a lotus basin."""
    s = page_frame("arch")
    # Rounded wide glazed koi-pond ceramic bowl
    s.append(poly([(96, 566), (504, 566), (464, 678), (136, 678)], fill="white", sw=4.0))
    s.append(rrect(82, 544, 436, 26, 12, fill="white", sw=3.8))
    # Decorative wave band etched across ceramic bowl
    for wx in range(138, 464, 46):
        s.append(arc(wx, 622, 22, 14, 180, 360, sw=2.2))
    # Pedestal wooden stand under bowl
    s.append(rrect(118, 678, 364, 22, 6, fill="white", sw=3.4))
    s.append(rrect(144, 700, 36, 28, 6, fill="white", sw=3.2))
    s.append(rrect(420, 700, 36, 28, 6, fill="white", sw=3.2))
    # Moss mound on left side of basin & tiny lotus pad floating on right water
    s.append(oval(214, 536, 98, 28, fill="white", sw=3.0))
    s.append(oval(396, 542, 46, 12, fill="white", sw=2.4))
    # Arching gnarled willow trunk leaning rightward over the basin
    s.append(ribbon([(204, 536), (174, 412), (218, 284), (312, 206), (394, 198)], [34, 26, 20, 14, 9], fill="white", sw=4.0))
    s.append(ribbon([(226, 272), (144, 224)], [16, 9], fill="white", sw=3.2))
    # Crown foliage dome atop willow
    _bonsai_cloud_pad(s, 300, 178, 174, 66, sw=3.4)
    # Long graceful vertical weeping curtains of willow leaves cascading down
    strand_specs = [
        (146, 214, 436, -12),
        (192, 224, 472, -6),
        (246, 230, 488, 0),
        (304, 232, 502, 4),
        (360, 228, 496, 8),
        (414, 222, 474, 12),
        (460, 214, 444, 14),
    ]
    for sx, top_y, bot_y, drift in strand_specs:
        s.extend(open_curve([(sx, top_y), (sx + drift * 0.5, (top_y + bot_y) * 0.5), (sx + drift, bot_y)], sw=2.2))
        for k in range(5):
            t = (k + 0.6) / 5.4
            ly = top_y + t * (bot_y - top_y)
            lx = sx + drift * t
            side = -1 if k % 2 == 0 else 1
            _leaf(s, lx + side * 12, ly, 17, 6.5, 90 + side * 24, sw=2.0, vein=False)
    return s


def draw_78_bonsai_forest_grove():
    """Yose-ue multi-tree miniature bonsai pine forest arranged in depth across a flat slate slab."""
    s = page_frame("clean")
    # Wide flat Japanese Kurama slate stone slab with natural uneven edges
    slab = [
        (56, 616), (108, 594), (300, 588), (492, 594), (544, 616),
        (526, 658), (432, 674), (300, 678), (168, 674), (74, 658),
    ]
    s.append(poly(slab, fill="white", sw=4.0))
    # Rolling moss hills across the slate slab
    s.append(smooth_poly([(94, 598), (186, 558), (288, 578), (412, 552), (506, 598)], fill="white", sw=3.2))
    # Subtle rising sun medallion disc behind the miniature forest
    s.append(oval(300, 294, 168, 168, fill="white", sw=2.4))
    # Five bonsai trunks of staggered heights & widths (classic odd-number yose-ue composition)
    trees = [
        # (base_x, base_y, top_x, top_y, base_w, pad_rx, pad_ry, side_pad)
        (134, 576, 114, 344, 18, 66, 36, (166, 408, 48, 28)),
        (216, 570, 202, 232, 24, 86, 46, (152, 316, 56, 32)),
        (308, 574, 318, 166, 30, 108, 54, (242, 266, 66, 36)),
        (398, 566, 412, 256, 22, 82, 44, (458, 336, 54, 30)),
        (472, 580, 486, 368, 16, 60, 34, None),
    ]
    for bx, by, tx, ty, bw, prx, pry, sp in trees:
        mx = (bx + tx) * 0.5 + (10 if bx < 300 else -10)
        my = (by + ty) * 0.5
        s.append(ribbon([(bx, by), (mx, my), (tx, ty)], [bw, bw * 0.65, bw * 0.34], fill="white", sw=3.4))
        if sp:
            s.append(line(mx, my, sp[0], sp[1], sw=3.0))
            _bonsai_cloud_pad(s, sp[0], sp[1], sp[2], sp[3], sw=2.8)
        _bonsai_cloud_pad(s, tx, ty, prx, pry, sw=3.2)
    # Three stepping stones along mossy forest floor
    for sx, sy, rx, ry in ((262, 602, 26, 10), (324, 616, 30, 11), (382, 604, 22, 9)):
        s.append(oval(sx, sy, rx, ry, fill="white", sw=2.4))
    return s


def draw_79_fruiting_citrus_bonsai():
    """Plump fruiting calamondin citrus bonsai tree laden with mini oranges in a footed hexagonal pot."""
    s = page_frame("corners")
    # Ornate hexagonal footed ceramic bonsai pot
    s.append(poly([(136, 536), (464, 536), (434, 684), (166, 684)], fill="white", sw=4.0))
    s.append(rrect(122, 514, 356, 26, 8, fill="white", sw=3.8))
    # Faceted vertical panel lines on hexagonal pot
    s.append(line(226, 540, 238, 684, sw=2.4))
    s.append(line(374, 540, 362, 684, sw=2.4))
    # Center decorative diamond medallion on front pot panel
    s.append(poly([(300, 566), (336, 610), (300, 654), (264, 610)], fill="white", sw=2.6))
    # Carved pot feet
    s.append(rrect(176, 684, 48, 28, 8, fill="white", sw=3.4))
    s.append(rrect(376, 684, 48, 28, 8, fill="white", sw=3.4))
    # Sturdy S-curved citrus bonsai trunk & fork branches
    s.append(ribbon([(300, 514), (274, 434), (316, 360), (294, 294)], [38, 28, 22, 16], fill="white", sw=4.0))
    s.append(ribbon([(286, 404), (192, 354)], [16, 10], fill="white", sw=3.4))
    s.append(ribbon([(312, 376), (412, 342)], [16, 10], fill="white", sw=3.4))
    # Lush rounded citrus canopy cloud backdrop
    s.append(cloud_scroll(300, 266, 384, 256, sw=3.8))
    # Glossy oval citrus leaves tucked across the crown
    leaf_spots = [
        (162, 274, -38), (206, 186, -54), (284, 154, -18), (366, 168, 28),
        (434, 226, 44), (446, 314, 18), (154, 340, -16), (258, 286, -24),
        (354, 298, 26), (304, 224, 12),
    ]
    for lx, ly, ang in leaf_spots:
        _leaf(s, lx, ly, 34, 15, ang, sw=2.4)
    # Eight plump round calamondin oranges hanging throughout the crown
    oranges = [
        (188, 246, 26), (254, 198, 28), (336, 186, 27), (412, 248, 26),
        (386, 326, 28), (300, 276, 29), (214, 328, 27), (452, 292, 22),
    ]
    for ox, oy, r in oranges:
        s.append(oval(ox, oy, r, r, fill="white", sw=3.2))
        s.append(arc(ox - r * 0.25, oy - r * 0.25, r * 0.36, r * 0.36, 195, 275, sw=1.8))
        # Tiny green calyx star at top of orange
        s.append(oval(ox, oy - r + 5, 5, 4, fill="white", sw=1.8))
    # One fallen mini orange resting on soil rim
    s.append(oval(392, 502, 20, 19, fill="white", sw=2.8))
    return s


def draw_80_moonlight_pagoda_bonsai():
    """Serene night-garden bonsai paired with a 3-tier miniature pagoda beneath a crescent moon."""
    s = page_frame("medallion")
    # Glowing crescent moon and sparkling stars tucked cleanly inside upper medallion sky
    s.append(crescent_moon_poly(196, 152, 38, sw=3.0))
    for sx, sy, sr in ((286, 118, 15), (144, 268, 13), (424, 148, 15), (362, 118, 11)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 4), fill="white", sw=2.2))
    # Low curved porcelain garden tray
    s.append(poly([(86, 594), (514, 594), (478, 678), (122, 678)], fill="white", sw=4.0))
    s.append(rrect(74, 574, 452, 22, 8, fill="white", sw=3.6))
    # Miniature Three-Tier Japanese Pagoda on left side of tray
    px = 186
    s.append(rrect(px - 42, 542, 84, 32, 4, fill="white", sw=3.2))
    tiers = [
        (542, 494, 72, 98),
        (480, 438, 56, 82),
        (424, 386, 42, 68),
    ]
    for bot_y, top_y, wall_w, roof_w in tiers:
        s.append(rrect(px - wall_w / 2, top_y, wall_w, bot_y - top_y, 3, fill="white", sw=3.0))
        s.append(rrect(px - 10, top_y + 10, 20, bot_y - top_y - 14, 4, fill="white", sw=2.2))
        # Swept upturned pagoda eaves
        roof = [
            (px - roof_w / 2 - 12, top_y - 4),
            (px - wall_w / 2 + 4, top_y - 20),
            (px + wall_w / 2 - 4, top_y - 20),
            (px + roof_w / 2 + 12, top_y - 4),
            (px + roof_w / 2 - 6, top_y + 6),
            (px - roof_w / 2 + 6, top_y + 6),
        ]
        s.append(poly(roof, fill="white", sw=3.2))
    # Finial spire atop pagoda
    s.append(poly([(px - 7, 366), (px, 318), (px + 7, 366)], fill="white", sw=2.8))
    # Sweeping ancient pine bonsai rising on right and arching leftward above pagoda
    s.append(ribbon([(416, 574), (446, 444), (398, 326), (312, 248), (222, 232)], [34, 26, 20, 14, 9], fill="white", sw=4.0))
    s.append(ribbon([(428, 396), (484, 344)], [14, 8], fill="white", sw=3.2))
    _bonsai_cloud_pad(s, 224, 224, 98, 50, sw=3.4)
    _bonsai_cloud_pad(s, 362, 212, 108, 56, sw=3.4)
    _bonsai_cloud_pad(s, 474, 328, 68, 40, sw=3.0)
    # Stone bridge arch connecting pagoda & bonsai mound
    s.append(arc(300, 574, 58, 32, 180, 360, sw=3.4))
    s.append(arc(300, 574, 44, 22, 180, 360, sw=2.4))
    return s


# ===========================================================================
# CATEGORY 9: WOODLAND MUSHROOMS (81 - 90)
# ===========================================================================

def draw_81_spotted_fairy_toadstool_trio():
    """Clustered trio of spotted fly-agaric toadstools rising from mossy woodland ferns."""
    s = page_frame("double")
    # Rolling mossy forest floor hill
    s.append(poly([(50, 652), (120, 622), (186, 608), (250, 616), (300, 622), (366, 612), (434, 604), (496, 622), (550, 652), (550, 744), (50, 744)], fill="white", sw=3.8))
    # Flanking woodland ferns arching behind mushrooms
    _fern_frond(s, 118, 636, 74, 348, curve_dx=-28, pairs=6, max_leaflet=34, sw=2.2)
    _fern_frond(s, 482, 636, 526, 356, curve_dx=28, pairs=6, max_leaflet=34, sw=2.2)
    # Left medium toadstool
    _toadstool(s, 168, 434, 86, 72, 206, stem_w=34, lean=16, spots=5, sw=3.4)
    # Right smaller toadstool leaning outward
    _toadstool(s, 436, 474, 74, 64, 168, stem_w=30, lean=-14, spots=5, sw=3.4)
    # Hero center tall fly-agaric toadstool
    _toadstool(s, 300, 266, 134, 108, 378, stem_w=48, lean=0, spots=7, sw=3.8)
    # Charming woodland grass tufts & tiny pebbles across moss
    for gx, gy in ((116, 668), (236, 676), (366, 682), (484, 668)):
        s.append(line(gx, gy, gx - 12, gy - 26, sw=2.2))
        s.append(line(gx, gy, gx, gy - 32, sw=2.2))
        s.append(line(gx, gy, gx + 12, gy - 24, sw=2.2))
    # Tiny butterfly hovering near top right cap
    _butterfly(s, 466, 198, scale=0.82, tilt=18, sw=2.4)
    return s


def draw_82_chanterelle_mossy_log():
    """Fallen moss-draped forest log sprouting a golden bouquet of trumpet-shaped chanterelle mushrooms."""
    s = page_frame("scroll")
    # Diagonal fallen hollow woodland tree log across lower half
    log_pts = [
        (68, 568), (496, 468), (522, 548), (506, 616), (96, 712), (62, 648),
    ]
    s.append(poly(log_pts, fill="white", sw=4.0))
    # Concentric wood-grain cross-section rings on left cut end of log
    s.append(rot_oval(92, 640, 38, 72, -12, fill="white", sw=3.6))
    s.append(rot_oval(92, 640, 24, 48, -12, fill="white", sw=2.2))
    s.append(rot_oval(92, 640, 11, 24, -12, fill="white", sw=2.0))
    # Bark grain lines running lengthwise along log
    for dy in (-32, 0, 34):
        s.extend(open_curve([(146, 618 + dy), (318, 578 + dy), (484, 536 + dy)], sw=2.2))
    # Soft moss cushion draped over top of log
    s.append(cloud_scroll(298, 514, 316, 72, sw=3.0))
    # Five flared wavy trumpet-shaped chanterelle mushrooms with decurrent gill ridges
    chant_specs = [
        (174, 524, 148, 356, 68, 34),
        (246, 510, 224, 244, 88, 42),
        (316, 502, 322, 206, 98, 46),
        (388, 496, 408, 276, 82, 38),
        (452, 488, 476, 378, 62, 30),
    ]
    for bx, by, cx, cy, rx, ry in chant_specs:
        # Flared funnel stem expanding continuously into fluted cap
        stem = [
            _clamp_pt(bx - 14, by),
            _clamp_pt((bx + cx) * 0.5 - rx * 0.34, (by + cy) * 0.52),
            _clamp_pt(cx - rx, cy),
            _clamp_pt(cx + rx, cy),
            _clamp_pt((bx + cx) * 0.5 + rx * 0.34, (by + cy) * 0.52),
            _clamp_pt(bx + 14, by),
        ]
        s.append(poly(stem, fill="white", sw=3.4))
        # Decurrent fluted gill lines flowing down the funnel
        for frac in (-0.56, -0.28, 0.0, 0.28, 0.56):
            s.append(line(cx + frac * rx * 0.85, cy + 6, bx + frac * 11, by - 8, sw=1.7))
        # Wavy ruffled top funnel rim
        s.append(oval(cx, cy, rx, ry, fill="white", sw=3.4))
        s.append(oval(cx, cy, rx * 0.62, ry * 0.56, fill="white", sw=2.2))
    # Scattered autumn oak leaves & clover at log base
    _leaf(s, 312, 704, 46, 22, 14, sw=2.6)
    _leaf(s, 424, 684, 42, 20, -22, sw=2.6)
    return s


def draw_83_woodland_morel_cluster():
    """Honeycomb-pitted conical woodland morel mushrooms nestled among oak leaves and acorns."""
    s = page_frame("corners")
    # Forest floor bed
    s.append(poly([(54, 676), (132, 658), (206, 646), (300, 648), (398, 650), (476, 662), (546, 678), (546, 744), (54, 744)], fill="white", sw=3.6))

    def morel(cx, base_y, cap_h, cap_w, stem_h, tilt=0.0):
        rad = math.radians(tilt)
        ca, sa = math.cos(rad), math.sin(rad)

        def pt(dx, dy):
            return _clamp_pt(cx + dx * ca - dy * sa, base_y + dx * sa + dy * ca)

        # Wrinkled cream stalk
        s.append(poly([
            pt(-cap_w * 0.26, -stem_h), pt(cap_w * 0.26, -stem_h),
            pt(cap_w * 0.36, 0), pt(-cap_w * 0.36, 0),
        ], fill="white", sw=3.4))
        s.append(line(*pt(-cap_w * 0.08, -stem_h + 8), *pt(-cap_w * 0.12, -10), sw=1.8))
        s.append(line(*pt(cap_w * 0.10, -stem_h + 10), *pt(cap_w * 0.14, -12), sw=1.8))
        # Conical egg-shaped morel cap
        cap_cy = -stem_h - cap_h * 0.46
        cap_pts = []
        for k in range(20):
            t = k * (2 * math.pi / 20)
            lx = math.cos(t) * cap_w * 0.52 * (1.0 + 0.24 * math.sin(t))
            ly = cap_cy + math.sin(t) * cap_h * 0.52
            cap_pts.append(pt(lx, ly))
        s.append(poly(cap_pts, fill="white", sw=3.8))
        # Iconic honeycomb pitted cells across the cap
        rows = [
            (-0.34, 2, 0.16), (-0.16, 3, 0.22), (0.04, 4, 0.24),
            (0.24, 4, 0.22), (0.40, 3, 0.18),
        ]
        for ry_f, cnt, span in rows:
            py_loc = cap_cy + ry_f * cap_h
            for i in range(cnt):
                frac = 0.0 if cnt == 1 else (i / float(cnt - 1) - 0.5) * 2.0
                px_loc = frac * cap_w * span
                cell_r = max(10, cap_w * 0.115)
                s.append(poly(reg_poly(*pt(px_loc, py_loc), cell_r, 6, 30 + tilt), fill="white", sw=2.1))

    # Three staggered honeycomb morels (left, right, giant center)
    morel(158, 656, 204, 114, 118, tilt=-8)
    morel(442, 656, 188, 108, 106, tilt=9)
    morel(300, 668, 294, 166, 166, tilt=0)
    # Plump acorns and curling woodland leaves around the stems
    _acorn(s, 116, 694, r=28, tilt=-32, sw=2.8)
    _acorn(s, 482, 694, r=28, tilt=28, sw=2.8)
    _leaf(s, 218, 706, 48, 22, -14, sw=2.6)
    _leaf(s, 386, 708, 48, 22, 16, sw=2.6)
    return s


def draw_84_tree_trunk_shelf_fungi():
    """Gnarled ancient forest tree trunk encrusted with cascading concentric bracket shelf fungi."""
    s = page_frame("double")
    # Towering gnarled woodland tree trunk hugging left side of canvas
    trunk = [
        (56, 62), (242, 62), (222, 226), (236, 412), (258, 594),
        (338, 738), (56, 738),
    ]
    s.append(poly(trunk, fill="white", sw=4.2))
    # Deep vertical bark furrows and knothole
    s.extend(open_curve([(106, 86), (118, 286), (102, 512), (124, 718)], sw=2.4))
    s.extend(open_curve([(166, 94), (154, 266), (176, 466), (192, 698)], sw=2.4))
    s.append(oval(134, 344, 24, 38, fill="white", sw=2.6))
    s.append(oval(134, 344, 11, 20, fill="white", sw=2.0))
    # Eight overlapping scalloped turkey-tail / bracket shelf fungi jutting rightward
    shelves = [
        (216, 152, 178, 54),
        (206, 216, 232, 66),
        (224, 288, 198, 56),
        (198, 356, 268, 74),
        (226, 434, 224, 62),
        (212, 502, 276, 76),
        (244, 582, 206, 58),
        (274, 646, 156, 46),
    ]
    for sx, sy, w, h in shelves:
        # Scalloped wavy outer bracket shelf contour
        pts = [(sx, sy - h * 0.42)]
        steps = 12
        for k in range(steps + 1):
            ang = -math.pi * 0.46 + k * (math.pi * 0.92 / steps)
            wobble = 1.0 + 0.08 * math.sin(k * 2.4)
            px = sx + math.cos(ang) * w * wobble
            py = sy + math.sin(ang) * h * wobble
            pts.append(_clamp_pt(px, py))
        pts.append((sx, sy + h * 0.48))
        s.append(poly(pts, fill="white", sw=3.4))
        # Iconic turkey-tail concentric growth rings across each shelf
        for frac in (0.76, 0.52, 0.28):
            s.append(arc(sx, sy, w * frac, h * frac * 0.84, -76, 76, sw=1.9))
    # Trailing ivy vine cascading along right edge of trunk
    s.extend(open_curve([(494, 72), (514, 196), (484, 336), (512, 488)], sw=2.2))
    for vx, vy, ang in ((496, 128, -32), (508, 222, 28), (488, 316, -26), (504, 424, 34)):
        _leaf(s, vx, vy, 28, 16, ang, sw=2.2)
    return s


def draw_85_glowing_moonlit_shrooms():
    """Tall slender fairy-ring bonnet mushrooms glowing beneath a starry crescent moon and fireflies."""
    s = page_frame("medallion")
    # Night sky crescent moon & twinkling starlight
    s.append(crescent_moon_poly(436, 168, 56, sw=3.2))
    for sx, sy, sr in ((134, 156, 18), (222, 118, 14), (316, 148, 12), (486, 266, 14), (112, 282, 12)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 4), fill="white", sw=2.2))
    # Soft rolling woodland moss bank at bottom
    s.append(poly([(50, 668), (124, 642), (192, 626), (252, 636), (300, 642), (362, 632), (424, 624), (492, 642), (550, 668), (550, 744), (50, 744)], fill="white", sw=3.8))
    # Seven slender graceful bell-capped bioluminescent bonnet mushrooms radiating upward
    bonnets = [
        (246, 644, 124, 424, 52, 48, -24),
        (266, 644, 186, 306, 66, 62, -16),
        (292, 642, 286, 214, 82, 74, -4),
        (312, 644, 386, 286, 68, 62, 14),
        (332, 648, 464, 408, 56, 52, 24),
        (222, 654, 114, 542, 42, 38, -28),
        (366, 654, 486, 534, 42, 38, 26),
    ]
    for bx, by, cx, cy, rx, ry, tilt in bonnets:
        mx = (bx + cx) * 0.5 + (cx - bx) * 0.14
        my = (by + cy) * 0.5
        s.append(ribbon([(bx, by), (mx, my), (cx, cy + ry * 0.25)], [14, 10, 7], fill="white", sw=3.0))
        # Glowing halo ring behind delicate bell cap
        s.append(oval(cx, cy, rx * 1.18, ry * 1.04, fill="white", sw=1.6))
        # Bell-shaped fluted bonnet cap
        rad = math.radians(tilt)
        ca, sa = math.cos(rad), math.sin(rad)

        def pt(dx, dy):
            return _clamp_pt(cx + dx * ca - dy * sa, cy + dx * sa + dy * ca)

        cap_pts = [
            pt(-rx, ry * 0.36), pt(-rx * 0.86, -ry * 0.16), pt(-rx * 0.44, -ry * 0.72),
            pt(0, -ry * 0.96), pt(rx * 0.44, -ry * 0.72), pt(rx * 0.86, -ry * 0.16),
            pt(rx, ry * 0.36), pt(rx * 0.46, ry * 0.18), pt(0, ry * 0.32), pt(-rx * 0.46, ry * 0.18),
        ]
        s.append(poly(cap_pts, fill="white", sw=3.4))
        # Delicate vertical pleat lines on bell cap
        for fx in (-0.42, 0.0, 0.42):
            s.append(line(*pt(fx * rx * 0.4, -ry * 0.72), *pt(fx * rx * 0.82, ry * 0.24), sw=1.7))
    # Floating firefly orbs with tiny halos dancing around the shrooms
    for fx, fy in ((198, 224), (366, 198), (446, 336), (154, 344), (318, 356)):
        s.append(oval(fx, fy, 12, 12, fill="white", sw=1.6))
        s.append(oval(fx, fy, 5, 5, fill="white", sw=2.2))
    return s


def draw_86_mushroom_cottage_doorway():
    """Storybook giant toadstool fairy cottage with arched wooden door, mullioned window, chimney & garden path."""
    s = page_frame("arch")
    # Winding cobblestone garden path & lawn
    s.append(poly([(50, 636), (124, 622), (186, 616), (300, 614), (414, 616), (484, 624), (550, 636), (550, 744), (50, 744)], fill="white", sw=3.8))
    s.append(poly([(256, 646), (344, 646), (394, 746), (206, 746)], fill="white", sw=3.2))
    for py, pw in ((672, 46), (702, 58), (732, 70)):
        s.append(oval(300, py, pw, 12, fill="white", sw=2.2))
    # Stone chimney curving up from right side of giant roof cap with smoke puffs
    s.append(poly([(414, 248), (456, 248), (464, 152), (408, 152)], fill="white", sw=3.4))
    s.append(rrect(400, 140, 72, 16, 4, fill="white", sw=3.2))
    s.append(oval(446, 114, 20, 14, fill="white", sw=2.2))
    s.append(oval(476, 86, 26, 18, fill="white", sw=2.2))
    # Stout bulbous cottage stalk walls
    wall_pts = [
        (182, 398), (418, 398), (438, 536), (454, 646),
        (146, 646), (162, 536),
    ]
    s.append(poly(wall_pts, fill="white", sw=4.0))
    # Arched timber storybook doorway with plank lines & round doorknob
    door = [
        (254, 646), (254, 514), (266, 482), (300, 466), (334, 482), (346, 514), (346, 646),
    ]
    s.append(poly(door, fill="white", sw=3.6))
    s.append(line(284, 474, 284, 646, sw=2.0))
    s.append(line(316, 474, 316, 646, sw=2.0))
    s.append(oval(330, 566, 7, 7, fill="white", sw=2.4))
    # Two round mullioned fairy windows flanking doorway with flower boxes
    for wx in (204, 396):
        s.append(oval(wx, 504, 30, 30, fill="white", sw=3.2))
        s.append(line(wx - 30, 504, wx + 30, 504, sw=2.2))
        s.append(line(wx, 474, wx, 534, sw=2.2))
        s.append(rrect(wx - 32, 538, 64, 18, 5, fill="white", sw=2.6))
    # Giant overhanging spotted mushroom cap roof
    s.append(oval(300, 402, 212, 46, fill="white", sw=3.6))
    roof_pts = []
    for k in range(19):
        ang = math.pi + k * (math.pi / 18.0)
        px = 300 + math.cos(ang) * 234
        py = 398 + math.sin(ang) * 212
        roof_pts.append(_clamp_pt(px, py))
    s.append(poly(roof_pts, fill="white", sw=4.2))
    # Polka dots across giant toadstool roof
    for dx, dy, rx, ry in (
        (300, 246, 36, 28), (192, 314, 30, 24), (408, 314, 30, 24),
        (244, 366, 24, 18), (356, 366, 24, 18), (132, 372, 20, 16), (468, 372, 20, 16),
    ):
        s.append(oval(dx, dy, rx, ry, fill="white", sw=2.6))
    # Mini picket fence & flowers flanking doorway
    for fx in (84, 114, 486, 516):
        s.append(poly([(fx - 10, 646), (fx - 10, 586), (fx, 572), (fx + 10, 586), (fx + 10, 646)], fill="white", sw=2.6))
    _daisy_bloom(s, 128, 686, r=24, petals=8, sw=2.2)
    _daisy_bloom(s, 472, 686, r=24, petals=8, sw=2.2)
    return s


def draw_87_oyster_mushroom_cascade():
    """Ruffled fan-shaped oyster mushroom shelves cascading down a woodland stump with a friendly garden snail."""
    s = page_frame("clean")
    # Weathered woodland tree stump occupying center-left
    stump = [
        (114, 218), (336, 218), (348, 412), (378, 574), (434, 678),
        (68, 678), (104, 562), (118, 396),
    ]
    s.append(poly(stump, fill="white", sw=4.0))
    # Oval cut stump top with concentric age rings
    s.append(oval(225, 218, 111, 32, fill="white", sw=3.6))
    s.append(oval(225, 218, 76, 20, fill="white", sw=2.2))
    s.append(oval(225, 218, 38, 10, fill="white", sw=2.0))
    # Cascading ruffled fan-shaped oyster mushroom petals fanning outward from top-left to lower-right
    oysters = [
        (246, 286, 134, 64, -18),
        (296, 336, 152, 72, -8),
        (214, 376, 126, 58, -162),
        (338, 404, 156, 74, 6),
        (264, 456, 138, 64, -12),
        (366, 488, 148, 68, 16),
        (304, 548, 134, 62, 10),
    ]
    for cx, cy, rx, ry, ang in oysters:
        rad = math.radians(ang)
        ca, sa = math.cos(rad), math.sin(rad)

        def pt(dx, dy):
            return _clamp_pt(cx + dx * ca - dy * sa, cy + dx * sa + dy * ca)

        # Wavy ruffled oyster fan shell
        pts = [pt(-rx * 0.52, 0)]
        for k in range(11):
            a = -math.pi * 0.55 + k * (math.pi * 1.10 / 10.0)
            wob = 1.0 + 0.08 * math.sin(k * 3.0)
            pts.append(pt(math.cos(a) * rx * 0.86 * wob, math.sin(a) * ry * 0.86 * wob))
        s.append(poly(pts, fill="white", sw=3.4))
        # Radiating gill folds from attachment stem
        for ga in (-36, -18, 0, 18, 36):
            r2 = math.radians(ga)
            s.append(line(*pt(-rx * 0.42, 0), *pt(math.cos(r2) * rx * 0.72, math.sin(r2) * ry * 0.72), sw=1.7))
    # Adorable woodland spiral-shelled snail perched on top of stump
    s.append(smooth_poly([(136, 206), (222, 206), (254, 186), (244, 168), (212, 184), (144, 192)], fill="white", sw=3.0))
    s.append(oval(184, 168, 36, 34, fill="white", sw=3.2))
    s.append(arc(184, 168, 22, 22, 0, 290, sw=2.4))
    s.append(oval(184, 168, 9, 9, fill="white", sw=2.0))
    # Snail eye antennae
    s.append(line(242, 174, 256, 148, sw=2.4))
    s.append(line(232, 174, 240, 146, sw=2.4))
    s.append(oval(256, 144, 5, 5, fill="white", sw=2.0))
    s.append(oval(240, 142, 5, 5, fill="white", sw=2.0))
    # Ground fern tufts along stump roots
    _fern_frond(s, 114, 678, 66, 526, curve_dx=-18, pairs=4, max_leaflet=26, sw=2.2)
    _fern_frond(s, 412, 678, 514, 576, curve_dx=18, pairs=4, max_leaflet=26, sw=2.2)
    return s


def draw_88_forest_floor_boletus_pair():
    """Two stout plump porcini boletus mushrooms with chubby bulbous stems, pine cones & woodland clover."""
    s = page_frame("double")
    # Rolling woodland pine-needle floor
    s.append(poly([(50, 656), (132, 636), (212, 624), (300, 625), (388, 626), (472, 638), (550, 656), (550, 744), (50, 744)], fill="white", sw=3.8))

    def porcini(cx, base_y, cap_rx, cap_ry, stem_h, stem_rx):
        cap_y = base_y - stem_h
        # Thick chubby bulbous porcini stem
        stem_pts = [
            _clamp_pt(cx - stem_rx * 0.62, cap_y + 12),
            _clamp_pt(cx + stem_rx * 0.62, cap_y + 12),
            _clamp_pt(cx + stem_rx, base_y - stem_h * 0.32),
            _clamp_pt(cx + stem_rx * 0.88, base_y),
            _clamp_pt(cx - stem_rx * 0.88, base_y),
            _clamp_pt(cx - stem_rx, base_y - stem_h * 0.32),
        ]
        s.append(smooth_poly(stem_pts, fill="white", sw=3.8))
        # Fine reticulated net shading lines on upper stem
        for sy in (cap_y + 38, cap_y + 66):
            s.append(arc(cx, sy, stem_rx * 0.58, 12, 15, 165, sw=1.8))
        # Spongy pore cushion rim under cap
        s.append(oval(cx, cap_y + 14, cap_rx * 0.90, cap_ry * 0.34, fill="white", sw=3.4))
        # Thick pillowy bun-shaped porcini cap
        cap_pts = []
        for k in range(19):
            ang = math.pi + k * (math.pi / 18.0)
            px = cx + math.cos(ang) * cap_rx
            py = cap_y + 14 + math.sin(ang) * cap_ry
            cap_pts.append(_clamp_pt(px, py))
        s.append(poly(cap_pts, fill="white", sw=4.0))
        # Soft glossy highlight arc across cap dome
        s.append(arc(cx - cap_rx * 0.24, cap_y - cap_ry * 0.24, cap_rx * 0.36, cap_ry * 0.26, 195, 285, sw=2.2))

    # Hero large porcini on left & cozy baby porcini tucked on right
    porcini(236, 646, 154, 126, 304, 88)
    porcini(426, 658, 96, 82, 192, 56)
    # Detailed pine cone resting in lower left foreground
    pcx, pcy = 122, 686
    s.append(rot_oval(pcx, pcy, 44, 30, -18, fill="white", sw=3.2))
    for dx in (-22, -6, 10, 24):
        s.append(arc(pcx + dx, pcy, 12, 22, -70, 70, sw=2.0))
    # Three-leaf woodland clover sprigs & pine needle fans
    for clx, cly in ((296, 694), (496, 692)):
        for ang in (-90, -210, 30):
            r = math.radians(ang)
            s.append(oval(clx + math.cos(r) * 16, cly + math.sin(r) * 16, 14, 14, fill="white", sw=2.2))
        s.append(line(clx, cly + 4, clx, cly + 32, sw=2.2))
    # Pine needle burst framing upper right sky
    for a in range(140, 225, 16):
        r = math.radians(a)
        s.append(line(528, 142, 528 + math.cos(r) * 96, 142 + math.sin(r) * 96, sw=2.2))
    return s


def draw_89_parasol_mushroom_umbrella():
    """Tall fringed parasol mushroom sheltering a cheerful little frog beneath falling spring raindrops."""
    s = page_frame("scroll")
    # Falling spring raindrops slanting across upper sky
    for rx, ry in ((116, 118), (192, 92), (308, 86), (424, 106), (496, 148), (94, 214), (506, 246), (112, 368), (492, 384)):
        drop = [
            (rx, ry - 18), (rx + 10, ry + 4), (rx, ry + 16), (rx - 10, ry + 4),
        ]
        s.append(poly(drop, fill="white", sw=2.2))
    # Shallow woodland puddle & mossy shore
    s.append(poly([(50, 668), (130, 648), (204, 636), (300, 636), (396, 636), (474, 650), (550, 668), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(oval(446, 704, 72, 18, fill="white", sw=2.2))
    # Tall slender parasol mushroom stalk rising gracefully through center
    s.append(ribbon([(282, 646), (274, 486), (296, 312)], [28, 20, 16], fill="white", sw=3.6))
    # Sliding lacy veil collar on stalk
    s.append(oval(286, 424, 26, 10, fill="white", sw=2.6))
    # Wide flat-domed parasol umbrella cap with scalloped fringed border
    s.append(oval(300, 316, 198, 44, fill="white", sw=3.4))
    cap_pts = []
    for k in range(21):
        ang = math.pi + k * (math.pi / 20.0)
        bump = 1.0 + (0.06 if k in (9, 10, 11) else 0.0)
        px = 300 + math.cos(ang) * 212
        py = 312 + math.sin(ang) * 124 * bump
        cap_pts.append(_clamp_pt(px, py))
    s.append(poly(cap_pts, fill="white", sw=4.0))
    # Shaggy overlapping teardrop scales across parasol cap
    s.append(oval(300, 214, 38, 22, fill="white", sw=2.6))
    for sx, sy in ((224, 248), (300, 258), (376, 248), (156, 286), (254, 294), (346, 294), (444, 286)):
        s.append(oval(sx, sy, 22, 11, fill="white", sw=2.2))
    # Cheerful little woodland frog sitting dry on a smooth rock under the parasol (right of stem)
    s.append(oval(386, 642, 62, 24, fill="white", sw=3.2))
    # Frog body & folded legs
    s.append(oval(384, 586, 48, 42, fill="white", sw=3.4))
    s.append(oval(346, 608, 24, 18, fill="white", sw=2.8))
    s.append(oval(422, 608, 24, 18, fill="white", sw=2.8))
    s.append(oval(384, 594, 28, 24, fill="white", sw=2.0))
    # Frog head with big smiling eyes
    s.append(oval(384, 536, 42, 30, fill="white", sw=3.4))
    s.append(oval(362, 506, 16, 16, fill="white", sw=2.8))
    s.append(oval(406, 506, 16, 16, fill="white", sw=2.8))
    s.append(oval(362, 506, 6, 6, fill="white", sw=2.2))
    s.append(oval(406, 506, 6, 6, fill="white", sw=2.2))
    s.append(arc(384, 536, 22, 14, 15, 165, sw=2.4))
    # Small meadow daisies sheltering on left side
    _daisy_bloom(s, 176, 588, r=28, petals=8, sw=2.4)
    s.append(line(176, 616, 182, 654, sw=2.4))
    return s


def draw_90_autumn_acorn_and_toadstool_ring():
    """Overhead circular fairy ring of woodland toadstools, maple leaves, ferns & acorns around a mossy glade."""
    s = page_frame("double")
    cx, cy = 300, 400
    # Concentric mossy fairy-ring lawn boundaries
    s.append(oval(cx, cy, 226, 246, fill="white", sw=2.6))
    s.append(oval(cx, cy, 134, 148, fill="white", sw=2.4))
    # Central sparkling woodland flower emblem inside fairy ring
    _daisy_bloom(s, cx, cy, r=58, petals=12, sw=2.8)
    # Eight alternating overhead toadstool caps & autumn oak leaves arranged around the fairy ring
    for i in range(8):
        ang_deg = i * 45
        rad = math.radians(ang_deg)
        mx = cx + math.cos(rad) * 182
        my = cy + math.sin(rad) * 198
        if i % 2 == 0:
            # Top-down spotted mushroom cap
            s.append(oval(mx, my, 46, 46, fill="white", sw=3.4))
            s.append(oval(mx, my, 12, 12, fill="white", sw=2.2))
            for k in range(5):
                a2 = math.radians(k * 72 + ang_deg)
                s.append(oval(mx + math.cos(a2) * 24, my + math.sin(a2) * 24, 8, 8, fill="white", sw=2.0))
        else:
            # Crisp maple leaf alternating with cap
            _maple_leaf(s, mx, my, r=48, tilt=ang_deg + 90, sw=2.8)
    # Eight plump acorns tucked around the outer corners of the fairy ring
    for i in range(8):
        ang_deg = i * 45 + 22.5
        rad = math.radians(ang_deg)
        ax = cx + math.cos(rad) * 184
        ay = cy + math.sin(rad) * 198
        _acorn(s, ax, ay, r=20, tilt=ang_deg + 90, sw=2.4)
    # Four decorative corner fern sprigs framing the rectangular page
    _fern_frond(s, 72, 146, 152, 74, curve_dx=-10, pairs=4, max_leaflet=24, sw=2.0)
    _fern_frond(s, 528, 146, 448, 74, curve_dx=10, pairs=4, max_leaflet=24, sw=2.0)
    _fern_frond(s, 72, 654, 152, 726, curve_dx=-10, pairs=4, max_leaflet=24, sw=2.0)
    _fern_frond(s, 528, 654, 448, 726, curve_dx=10, pairs=4, max_leaflet=24, sw=2.0)
    return s


# ===========================================================================
# CATEGORY 10: FLORAL WREATHS (91 - 100)
# ===========================================================================

def draw_91_spring_rose_and_ribbon_wreath():
    """Classic circular English garden rose wreath interwoven with leafy boughs and a flowing silk bow."""
    s = page_frame("double")
    cx, cy, R = 300, 368, 174
    # Double circular vine hoop rings
    s.append(oval(cx, cy, R + 16, R + 16, fill="white", sw=3.2))
    s.append(oval(cx, cy, R - 16, R - 16, fill="white", sw=3.2))
    # Lush garden leaves fanning along the entire circular hoop
    for i in range(16):
        ang = i * 22.5
        rad = math.radians(ang)
        lx = cx + math.cos(rad) * R
        ly = cy + math.sin(rad) * R
        _leaf(s, lx, ly, 36, 17, ang + 76, sw=2.4)
        _leaf(s, lx, ly, 32, 15, ang + 112, sw=2.2)
    # Six full English garden roses spaced harmoniously around the wreath
    for i in range(6):
        ang = i * 60 - 90
        rad = math.radians(ang)
        rx = cx + math.cos(rad) * R
        ry = cy + math.sin(rad) * R
        _rose_bloom(s, rx, ry, r=48 if i % 2 == 0 else 40, sw=3.0)
    # Delicate tiny rosebuds & pearl berries bridging the gaps
    for i in range(6):
        ang = i * 60 - 60
        rad = math.radians(ang)
        bx = cx + math.cos(rad) * (R + 4)
        by = cy + math.sin(rad) * (R + 4)
        s.append(oval(bx, by, 13, 13, fill="white", sw=2.4))
    # Flowing silk bow and long trailing ribbons anchored at bottom of wreath
    s.append(ribbon([(288, 558), (242, 646), (222, 728)], [24, 22, 18], fill="white", sw=3.2))
    s.append(ribbon([(312, 558), (358, 646), (378, 728)], [24, 22, 18], fill="white", sw=3.2))
    _bow(s, 300, 548, w=142, h=62, sw=3.4)
    return s


def draw_92_crescent_moon_floral_wreath():
    """Celestial crescent-moon botanical wreath adorned with peonies, daisies & hanging star charms."""
    s = page_frame("medallion")
    # Sweeping sculpted crescent moon silhouette occupying left & bottom sweep
    s.append(crescent_moon_poly(300, 392, 222, sw=4.0))
    # Hanging delicate celestial chains anchored directly to the upper inner crescent edge
    for sx, top_y, bot_y, sr in ((334, 198, 304, 22), (388, 212, 378, 28), (358, 200, 444, 18)):
        s.append(line(sx, top_y, sx, bot_y - sr, sw=2.2))
        s.append(poly(star_pts(sx, bot_y, sr, sr * 0.42, 5), fill="white", sw=2.8))
    # Lush botanical foliage hugging the outer crescent arc (angles 105° to 260°)
    for ang in range(110, 265, 22):
        rad = math.radians(ang)
        lx = 300 + math.cos(rad) * 194
        ly = 392 + math.sin(rad) * 194
        _leaf(s, lx, ly, 42, 19, ang + 70, sw=2.4)
    # Three lush peonies cascading down the crescent spine
    _peony_bloom(s, 174, 262, r=46, sw=2.8)
    _peony_bloom(s, 134, 392, r=56, sw=3.0)
    _peony_bloom(s, 178, 524, r=46, sw=2.8)
    # Crisp celestial daisies accenting the crescent tips
    _daisy_bloom(s, 266, 198, r=32, petals=10, sw=2.4)
    _daisy_bloom(s, 274, 588, r=34, petals=10, sw=2.4)
    _daisy_bloom(s, 128, 314, r=24, petals=8, sw=2.2)
    _daisy_bloom(s, 132, 474, r=24, petals=8, sw=2.2)
    return s


def draw_93_sunflower_harvest_door_wreath():
    """Rustic woven grapevine front-door wreath bursting with radiant sunflowers, golden wheat & bow."""
    s = page_frame("corners")
    cx, cy, R = 300, 412, 176
    # Rustic intertwined grapevine ring (overlapping offset circles for hand-woven look)
    s.append(oval(cx, cy, R + 24, R + 24, fill="white", sw=3.4))
    s.append(oval(cx + 4, cy - 3, R + 12, R + 12, fill="white", sw=2.4))
    s.append(oval(cx - 4, cy + 3, R - 12, R - 12, fill="white", sw=2.4))
    s.append(oval(cx, cy, R - 24, R - 24, fill="white", sw=3.4))
    # Golden wheat ears fanning symmetrically from the sides of the wreath
    for side in (-1, 1):
        for k in range(5):
            ang = math.radians((-32 + k * 18) if side == 1 else (212 - k * 18))
            wx = cx + math.cos(ang) * (R + 28)
            wy = cy + math.sin(ang) * (R + 28)
            s.append(rot_oval(wx, wy, 20, 8, math.degrees(ang), fill="white", sw=2.2))
    # Broad sunflower leaves tucked around the grapevine circle
    for ang in (35, 85, 145, 215, 270, 325):
        rad = math.radians(ang)
        _leaf(s, cx + math.cos(rad) * (R + 8), cy + math.sin(rad) * (R + 8), 44, 24, ang + 78, sw=2.6)
    # Five big radiant harvest sunflowers around the bottom & sides
    sf_specs = [
        (300, 588, 66),
        (146, 502, 58),
        (454, 502, 58),
        (134, 344, 50),
        (466, 344, 50),
    ]
    for fx, fy, fr in sf_specs:
        _sunflower_head(s, fx, fy, r=fr, petals=12, sw=2.6)
    # Oversized gingham-ribbon harvest bow crowning the top of the door wreath
    s.append(ribbon([(290, 224), (242, 164), (214, 128)], [20, 18, 16], fill="white", sw=3.0))
    s.append(ribbon([(310, 224), (358, 164), (386, 128)], [20, 18, 16], fill="white", sw=3.0))
    _bow(s, 300, 228, w=156, h=68, sw=3.6)
    # Hanging loop hook at very top
    s.append(oval(300, 124, 18, 34, fill="white", sw=3.0))
    return s


def draw_94_eucalyptus_and_berry_ring():
    """Minimalist modern double-hoop wreath accented asymmetrically with silver-dollar eucalyptus & berry clusters."""
    s = page_frame("clean")
    cx, cy, R = 300, 396, 196
    # Modern slender gold-wire double geometric hoop
    s.append(oval(cx, cy, R, R, fill="white", sw=3.8))
    s.append(oval(cx, cy, R - 16, R - 16, fill="white", sw=2.8))
    # Hanging top wall cord and tiny brass nail
    s.append(line(300, 106, 300, 198, sw=2.6))
    s.append(oval(300, 102, 10, 10, fill="white", sw=3.0))
    # Lush silver-dollar round eucalyptus leaves sweeping along left & bottom-right arc (70° to 240°)
    for idx, ang in enumerate(range(72, 248, 14)):
        rad = math.radians(ang)
        ex = cx + math.cos(rad) * (R - 8)
        ey = cy + math.sin(rad) * (R - 8)
        off = 24 if idx % 2 == 0 else -22
        ox = ex + math.cos(rad) * off
        oy = ey + math.sin(rad) * off
        r_leaf = 26 if idx % 3 != 0 else 21
        s.append(rot_oval(ox, oy, r_leaf, r_leaf * 0.88, ang, fill="white", sw=2.8))
        s.append(line(ex, ey, ox, oy, sw=2.0))
    # Three abundant woodland berry clusters nestled at focal curve points
    for b_ang in (112, 160, 212):
        rad = math.radians(b_ang)
        bx = cx + math.cos(rad) * (R - 8)
        by = cy + math.sin(rad) * (R - 8)
        for dx, dy in ((-16, -12), (0, -18), (16, -10), (-12, 10), (10, 12), (0, 0)):
            s.append(oval(bx + dx, by + dy, 10, 10, fill="white", sw=2.4))
    # Delicate secondary eucalyptus sprig accent on upper right rim
    for ang in (-42, -26, -10):
        rad = math.radians(ang)
        ex = cx + math.cos(rad) * (R + 12)
        ey = cy + math.sin(rad) * (R + 12)
        s.append(oval(ex, ey, 22, 20, fill="white", sw=2.6))
    # Minimalist linen bow tied at bottom-left focal point
    _bow(s, 174, 542, w=118, h=52, sw=3.2)
    return s


def draw_95_heart_shaped_blossom_wreath():
    """Sculpted heart-shaped botanical wreath overflowing with sakura blossoms, trailing vines & fluttering butterflies."""
    s = page_frame("scroll")

    def heart_pt(t, scale=12.4, cy_off=396):
        hx = 16.0 * (math.sin(t) ** 3)
        hy = -(13.0 * math.cos(t) - 5.0 * math.cos(2 * t) - 2.0 * math.cos(3 * t) - math.cos(4 * t))
        return _clamp_pt(300 + hx * scale, cy_off + hy * scale)

    # Outer and inner woven heart vine contours
    outer_pts = [heart_pt(k * 2 * math.pi / 48.0, scale=13.2) for k in range(48)]
    inner_pts = [heart_pt(k * 2 * math.pi / 48.0, scale=10.6) for k in range(48)]
    s.append(poly(outer_pts, fill="white", sw=3.6))
    s.append(poly(inner_pts, fill="white", sw=3.2))
    # Delicate spring leaves alternating along the heart vine
    for k in range(18):
        t = k * (2 * math.pi / 18.0)
        p1 = heart_pt(t, scale=12.0)
        p2 = heart_pt(t + 0.12, scale=12.0)
        ang = math.degrees(math.atan2(p2[1] - p1[1], p2[0] - p1[0]))
        _leaf(s, p1[0], p1[1], 30, 14, ang + (26 if k % 2 == 0 else -26), sw=2.2)
    # Ten blooming cherry sakura flowers following the heart curve
    for k in range(10):
        t = k * (2 * math.pi / 10.0)
        px, py = heart_pt(t, scale=12.0)
        _sakura_blossom(s, px, py, r=36 if k % 2 == 0 else 28, sw=2.6)
    # Pair of symmetrical fluttering butterflies dancing inside & beside the heart
    _butterfly(s, 300, 386, scale=1.18, tilt=-8, sw=2.8)
    _butterfly(s, 118, 616, scale=0.78, tilt=-24, sw=2.4)
    _butterfly(s, 482, 616, scale=0.78, tilt=24, sw=2.4)
    return s


def draw_96_lavender_and_herb_kitchen_wreath():
    """Braided oval country-kitchen herb wreath of fragrant lavender spikes, rosemary sprigs & chamomile daisies."""
    s = page_frame("double")
    cx, cy, rx, ry = 300, 404, 174, 224
    # Braided twine oval hoop base
    s.append(oval(cx, cy, rx + 14, ry + 14, fill="white", sw=3.2))
    s.append(oval(cx, cy, rx - 14, ry - 14, fill="white", sw=3.2))
    # Twelve fragrant spiky lavender flower stalks radiating tangentially around the oval
    for i in range(12):
        ang_deg = i * 30
        rad = math.radians(ang_deg)
        bx = cx + math.cos(rad) * rx
        by = cy + math.sin(rad) * ry
        # Tangent direction clockwise
        tx_dir = -math.sin(rad)
        ty_dir = math.cos(rad)
        tan_ang = math.degrees(math.atan2(ty_dir, tx_dir))
        s.append(line(bx, by, bx + tx_dir * 72, by + ty_dir * 72, sw=2.4))
        # Clustered lavender floret buds along each spike
        for k in range(1, 5):
            fx = bx + tx_dir * (k * 16)
            fy = by + ty_dir * (k * 16)
            for side in (-1, 1):
                nx = -ty_dir * side * 9
                ny = tx_dir * side * 9
                s.append(rot_oval(fx + nx, fy + ny, 10, 6, tan_ang + side * 26, fill="white", sw=2.0))
            s.append(rot_oval(fx, fy, 9, 5.5, tan_ang, fill="white", sw=2.0))
    # Needle-like rosemary sprigs tucked inside the oval ring
    for i in range(8):
        ang_deg = i * 45 + 15
        rad = math.radians(ang_deg)
        bx = cx + math.cos(rad) * (rx - 18)
        by = cy + math.sin(rad) * (ry - 18)
        _leaf(s, bx, by, 28, 8, ang_deg + 90, sw=2.0, vein=False)
    # Six cheerful chamomile daisies accenting the herb wreath
    for ang_deg in (0, 60, 120, 180, 240, 300):
        rad = math.radians(ang_deg)
        _daisy_bloom(s, cx + math.cos(rad) * rx, cy + math.sin(rad) * ry, r=32, petals=10, sw=2.4)
    # Small rustic kitchen chalkboard plaque hanging inside center of oval
    s.append(line(246, 206, 246, 356, sw=2.0))
    s.append(line(354, 206, 354, 356, sw=2.0))
    s.append(rrect(214, 352, 172, 104, 14, fill="white", sw=3.4))
    s.append(rrect(226, 364, 148, 80, 10, fill="white", sw=2.0))
    # Tiny herb sprig emblem inside plaque
    s.append(line(300, 428, 300, 380, sw=2.4))
    _leaf(s, 282, 404, 18, 8, -145, sw=2.0, vein=False)
    _leaf(s, 318, 404, 18, 8, -35, sw=2.0, vein=False)
    return s


def draw_97_tropical_hibiscus_lei_wreath():
    """Vibrant Hawaiian island lei wreath of lush 5-petal hibiscus blooms, plumeria flowers & palm fronds."""
    s = page_frame("clean")
    cx, cy, R = 300, 400, 172
    # Tropical palm & monstera frond halo radiating outward from wreath ring
    for i in range(12):
        ang_deg = i * 30 + 15
        rad = math.radians(ang_deg)
        lx = cx + math.cos(rad) * (R + 28)
        ly = cy + math.sin(rad) * (R + 28)
        _leaf(s, lx, ly, 58, 24, ang_deg, sw=2.6)
    # Inner woven tropical vine ring
    s.append(oval(cx, cy, R, R, fill="white", sw=3.2))
    s.append(oval(cx, cy, R - 24, R - 24, fill="white", sw=2.6))
    # Five large hero island hibiscus blooms spaced evenly in a pentagon
    for i in range(5):
        ang_deg = i * 72 - 90
        rad = math.radians(ang_deg)
        hx = cx + math.cos(rad) * R
        hy = cy + math.sin(rad) * R
        _hibiscus_bloom(s, hx, hy, r=56, sw=2.8)
    # Five sweet pinwheel plumeria frangipani blossoms tucked between the hibiscus
    for i in range(5):
        ang_deg = i * 72 - 54
        rad = math.radians(ang_deg)
        px = cx + math.cos(rad) * (R - 6)
        py = cy + math.sin(rad) * (R - 6)
        for p in range(5):
            a2 = math.radians(p * 72 + ang_deg)
            s.append(rot_oval(px + math.cos(a2) * 20, py + math.sin(a2) * 20, 22, 13, p * 72 + ang_deg + 16, fill="white", sw=2.4))
        s.append(oval(px, py, 8, 8, fill="white", sw=2.2))
    # Subtle island wave ripple motif floating inside the center hollow
    for wy in (378, 406, 434):
        s.extend(open_curve([(238, wy), (268, wy - 12), (300, wy), (332, wy + 12), (362, wy)], sw=2.2))
    return s


def draw_98_autumn_maple_and_acorn_wreath():
    """Rich harvest wreath woven from crisp maple leaves, plump oak acorns, pine cones & woodland berries."""
    s = page_frame("corners")
    cx, cy, R = 300, 402, 174
    # Double twig wreath ring
    s.append(oval(cx, cy, R + 16, R + 16, fill="white", sw=3.4))
    s.append(oval(cx, cy, R - 16, R - 16, fill="white", sw=3.4))
    # Eight crisp 5-lobe maple leaves radiating cleanly around the wreath
    for i in range(8):
        ang_deg = i * 45
        rad = math.radians(ang_deg)
        mx = cx + math.cos(rad) * R
        my = cy + math.sin(rad) * R
        _maple_leaf(s, mx, my, r=64 if i % 2 == 0 else 54, tilt=ang_deg + 90, sw=2.8)
    # Four plump oak acorns tucked at the diagonal quadrants
    for ang_deg in (45, 135, 225, 315):
        rad = math.radians(ang_deg)
        _acorn(s, cx + math.cos(rad) * (R - 14), cy + math.sin(rad) * (R - 14), r=24, tilt=ang_deg + 120, sw=2.6)
    # Four woodland berry trios tucked at cardinal inner rims
    for ang_deg in (0, 90, 180, 270):
        rad = math.radians(ang_deg)
        bx = cx + math.cos(rad) * (R - 34)
        by = cy + math.sin(rad) * (R - 34)
        for dx, dy in ((-10, -8), (10, -8), (0, 10)):
            s.append(oval(bx + dx, by + dy, 10, 10, fill="white", sw=2.4))
    # Crisp plaid-style harvest bow at bottom center
    _bow(s, 300, 588, w=138, h=58, sw=3.4)
    return s


def draw_99_hexagon_geometric_floral_hoop():
    """Modern hexagonal botanical wall hoop styled asymmetrically with succulent rosettes, ferns & crystals."""
    s = page_frame("clean")
    cx, cy, R = 300, 404, 206
    # Outer & inner concentric hexagonal brass wall hoops
    s.append(poly(reg_poly(cx, cy, R, 6, -90), fill="white", sw=4.0))
    s.append(poly(reg_poly(cx, cy, R - 18, 6, -90), fill="white", sw=2.8))
    # Hanging wall cord & wooden peg at top apex
    s.append(line(300, 114, 300, 198, sw=2.6))
    s.append(oval(300, 106, 12, 12, fill="white", sw=3.0))
    # Asymmetric fern fronds sweeping along lower-left and upper-right hexagon sides
    _fern_frond(s, 232, 566, 98, 356, curve_dx=-28, pairs=6, max_leaflet=34, sw=2.2)
    _fern_frond(s, 286, 586, 466, 502, curve_dx=22, pairs=5, max_leaflet=30, sw=2.2)
    _fern_frond(s, 444, 286, 336, 188, curve_dx=16, pairs=4, max_leaflet=26, sw=2.0)
    # Hero succulent echeveria cluster anchoring bottom-left corner of the hexagon
    _echeveria_rosette(s, 206, 528, r=76, layers=3, sw=2.8)
    _echeveria_rosette(s, 314, 578, r=52, layers=3, sw=2.6)
    _echeveria_rosette(s, 134, 442, r=46, layers=2, sw=2.6)
    # Matching mini succulent cluster on upper-right edge for modern balance
    _echeveria_rosette(s, 456, 308, r=52, layers=3, sw=2.6)
    # Faceted quartz crystal prism suspended from top interior vertex
    s.append(line(300, 216, 300, 286, sw=2.2))
    crystal = [
        (300, 286), (324, 318), (324, 404), (300, 442), (276, 404), (276, 318),
    ]
    s.append(poly(crystal, fill="white", sw=3.2))
    s.append(line(300, 286, 300, 442, sw=2.0))
    s.append(line(276, 318, 324, 318, sw=2.0))
    s.append(line(276, 404, 324, 404, sw=2.0))
    return s


def draw_100_grand_botanical_crest_wreath():
    """Grand finale heraldic botanical crest wreath with roses, laurel boughs, royal ribbon banner & blooming crown."""
    s = page_frame("double")
    cx, cy = 300, 396
    # Symmetrical curving royal laurel branches cradling a grand oval heraldic shield
    for side in (-1, 1):
        s.extend(open_curve([
            (cx + side * 34, 622),
            (cx + side * 176, 544),
            (cx + side * 218, 386),
            (cx + side * 168, 224),
            (cx + side * 66, 152),
        ], sw=3.6))
        # Paired crisp laurel leaves climbing each side
        pts = [
            (116, 580, 140), (168, 526, 118), (204, 456, 98),
            (214, 378, 82), (196, 300, 62), (160, 232, 42), (108, 178, 22),
        ]
        for dx, py, ang in pts:
            lx = cx + side * dx
            base_ang = (-ang if side == 1 else 180 + ang)
            _leaf(s, lx + side * 18, py - 6, 34, 15, base_ang + side * 22, sw=2.4)
            _leaf(s, lx - side * 16, py + 6, 30, 14, base_ang - side * 24, sw=2.4)
    # Ornate central heraldic oval crest medallion
    s.append(oval(cx, cy, 134, 174, fill="white", sw=4.0))
    s.append(oval(cx, cy, 112, 150, fill="white", sw=2.6))
    # Grand botanical centerpiece bouquet inside the crest medallion
    s.append(line(300, 514, 300, 316, sw=3.2))
    s.append(line(300, 444, 246, 376, sw=2.6))
    s.append(line(300, 444, 354, 376, sw=2.6))
    _leaf(s, 246, 464, 36, 16, -142, sw=2.4)
    _leaf(s, 354, 464, 36, 16, -38, sw=2.4)
    _rose_bloom(s, 300, 336, r=48, sw=3.0)
    _peony_bloom(s, 246, 404, r=36, sw=2.6)
    _peony_bloom(s, 354, 404, r=36, sw=2.6)
    # Floral botanical tiara crown perched atop the crest
    crown = [
        (224, 186), (206, 112), (254, 144), (300, 88), (346, 144), (394, 112), (376, 186),
    ]
    s.append(poly(crown, fill="white", sw=3.6))
    s.append(rrect(218, 182, 164, 22, 6, fill="white", sw=3.4))
    for jx, jy in ((206, 106), (300, 82), (394, 106)):
        s.append(oval(jx, jy, 10, 10, fill="white", sw=2.6))
    # Sweeping ceremonial scroll ribbon banner across the bottom
    s.append(poly([(104, 654), (168, 636), (168, 694), (104, 712), (126, 682)], fill="white", sw=3.2))
    s.append(poly([(496, 654), (432, 636), (432, 694), (496, 712), (474, 682)], fill="white", sw=3.2))
    s.append(rrect(156, 622, 288, 64, 16, fill="white", sw=3.8))
    # Decorative rose & daisy trio adorning banner center
    _rose_bloom(s, 300, 654, r=26, sw=2.4)
    _daisy_bloom(s, 222, 654, r=20, petals=8, sw=2.2)
    _daisy_bloom(s, 378, 654, r=20, petals=8, sw=2.2)
    return s


PART_2B_ITEMS = [
    ("Root-Over-Rock Bonsai", "Zen Bonsai Trees", draw_76_root_over_rock_bonsai),
    ("Weeping Willow Bonsai", "Zen Bonsai Trees", draw_77_weeping_willow_bonsai),
    ("Bonsai Forest Grove", "Zen Bonsai Trees", draw_78_bonsai_forest_grove),
    ("Fruiting Citrus Bonsai", "Zen Bonsai Trees", draw_79_fruiting_citrus_bonsai),
    ("Moonlight Pagoda Bonsai", "Zen Bonsai Trees", draw_80_moonlight_pagoda_bonsai),
    ("Spotted Fairy Toadstool Trio", "Woodland Mushrooms", draw_81_spotted_fairy_toadstool_trio),
    ("Chanterelle Mossy Log", "Woodland Mushrooms", draw_82_chanterelle_mossy_log),
    ("Woodland Morel Cluster", "Woodland Mushrooms", draw_83_woodland_morel_cluster),
    ("Tree Trunk Shelf Fungi", "Woodland Mushrooms", draw_84_tree_trunk_shelf_fungi),
    ("Glowing Moonlit Shrooms", "Woodland Mushrooms", draw_85_glowing_moonlit_shrooms),
    ("Mushroom Cottage Doorway", "Woodland Mushrooms", draw_86_mushroom_cottage_doorway),
    ("Oyster Mushroom Cascade", "Woodland Mushrooms", draw_87_oyster_mushroom_cascade),
    ("Forest Floor Boletus Pair", "Woodland Mushrooms", draw_88_forest_floor_boletus_pair),
    ("Parasol Mushroom Umbrella", "Woodland Mushrooms", draw_89_parasol_mushroom_umbrella),
    ("Autumn Acorn & Toadstool Ring", "Woodland Mushrooms", draw_90_autumn_acorn_and_toadstool_ring),
    ("Spring Rose & Ribbon Wreath", "Floral Wreaths", draw_91_spring_rose_and_ribbon_wreath),
    ("Crescent Moon Floral Wreath", "Floral Wreaths", draw_92_crescent_moon_floral_wreath),
    ("Sunflower Harvest Door Wreath", "Floral Wreaths", draw_93_sunflower_harvest_door_wreath),
    ("Eucalyptus & Berry Ring", "Floral Wreaths", draw_94_eucalyptus_and_berry_ring),
    ("Heart-Shaped Blossom Wreath", "Floral Wreaths", draw_95_heart_shaped_blossom_wreath),
    ("Lavender & Herb Kitchen Wreath", "Floral Wreaths", draw_96_lavender_and_herb_kitchen_wreath),
    ("Tropical Hibiscus Lei Wreath", "Floral Wreaths", draw_97_tropical_hibiscus_lei_wreath),
    ("Autumn Maple & Acorn Wreath", "Floral Wreaths", draw_98_autumn_maple_and_acorn_wreath),
    ("Hexagon Geometric Floral Hoop", "Floral Wreaths", draw_99_hexagon_geometric_floral_hoop),
    ("Grand Botanical Crest Wreath", "Floral Wreaths", draw_100_grand_botanical_crest_wreath),
]
