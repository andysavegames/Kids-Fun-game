#!/usr/bin/env python3
"""
Medium Bundle 13: World Landmarks & Architecture — Part 1A (Drawings 1-25)

25 genuinely unique, richly detailed Medium-level architectural landmark coloring pages
with bold closed fillable panels, recognizable silhouettes, and zero duplicates:
  1. European Icons (1-10)
  2. Asian Wonders (11-20)
  3. Ancient Civilizations (21-25)

Every non-frame shape stays cleanly inside x=44..556, y=44..756.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
    arc as _raw_arc,
    crescent_moon_poly,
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


def rect(x, y, w, h, fill="white", sw=3.0):
    x1, y1 = _clamp(x, y)
    x2, y2 = _clamp(x + w, y + h)
    return poly([(x1, y1), (x2, y1), (x2, y2), (x1, y2)], fill=fill, sw=sw)


def page_frame(style="double"):
    s = []
    _raw_page_frame(
        s,
        style if style in ("clean", "double", "arch", "corners", "medallion", "scroll") else "double",
    )
    return s


def arc(cx, cy, rx, ry, start_deg, end_deg, sw=3.0):
    return _raw_arc(cx, cy, rx, ry, start_deg, end_deg - start_deg, sw=sw)


def cloud_puff(s, cx, cy, w, h, sw=2.6):
    pts = [
        (-0.50, 0.28), (-0.48, -0.06), (-0.28, -0.34), (-0.06, -0.24),
        (0.08, -0.46), (0.30, -0.32), (0.48, -0.08), (0.50, 0.28),
        (0.32, 0.42), (-0.32, 0.42),
    ]
    s.append(smooth_poly([_clamp(cx + px * w, cy + py * h) for px, py in pts], fill="white", sw=sw))


# ---------------------------------------------------------------------------
# Architectural Helpers (strictly inside x=44..556, y=44..756)
# ---------------------------------------------------------------------------

def _clamp(x, y):
    return (round(max(44.0, min(556.0, float(x))), 1), round(max(44.0, min(756.0, float(y))), 1))


def _arch_poly(cx, base_y, w, rect_h, arch_r=None, steps=10):
    """Closed Roman/rounded archway polygon standing upright on base_y."""
    hw = w / 2.0
    r = arch_r if arch_r is not None else hw
    top_y = base_y - rect_h
    pts = [(cx - hw, base_y), (cx - hw, top_y)]
    for k in range(steps + 1):
        ang = math.pi + k * (math.pi / steps)
        pts.append((cx + math.cos(ang) * hw, top_y + math.sin(ang) * r))
    pts.append((cx + hw, base_y))
    return [_clamp(x, y) for x, y in pts]


def _pointed_arch_poly(cx, base_y, w, rect_h, apex_h):
    """Closed Gothic/Islamic pointed arch polygon."""
    hw = w / 2.0
    spring_y = base_y - rect_h
    return [_clamp(x, y) for x, y in [
        (cx - hw, base_y),
        (cx - hw, spring_y),
        (cx - hw * 0.72, spring_y - apex_h * 0.56),
        (cx, spring_y - apex_h),
        (cx + hw * 0.72, spring_y - apex_h * 0.56),
        (cx + hw, spring_y),
        (cx + hw, base_y),
    ]]


def _onion_dome(cx, base_y, rx, h):
    """Graceful Mughlai / onion dome silhouette standing on base_y."""
    return [_clamp(x, y) for x, y in [
        (cx - rx * 0.68, base_y),
        (cx - rx * 1.02, base_y - h * 0.34),
        (cx - rx * 0.86, base_y - h * 0.68),
        (cx - rx * 0.32, base_y - h * 0.88),
        (cx, base_y - h),
        (cx + rx * 0.32, base_y - h * 0.88),
        (cx + rx * 0.86, base_y - h * 0.68),
        (cx + rx * 1.02, base_y - h * 0.34),
        (cx + rx * 0.68, base_y),
    ]]


def _cypress(s, cx, base_y, h=92, rx=16, sw=2.6):
    """Slender Mediterranean cypress tree."""
    s.append(rect(cx - 4, base_y - 22, 8, 22, fill="white", sw=sw * 0.85))
    s.append(oval(cx, base_y - 18 - h * 0.5, rx, h * 0.52, fill="white", sw=sw))


def _pine_tree(s, cx, base_y, h=86, w=48, sw=2.6):
    """Layered alpine evergreen tree."""
    s.append(rect(cx - 5, base_y - 18, 10, 18, fill="white", sw=sw * 0.85))
    for i in range(3):
        yb = base_y - 14 - i * (h * 0.24)
        yt = yb - h * 0.38
        tw = w * (1.0 - i * 0.20)
        s.append(poly([(cx - tw / 2, yb), (cx, yt), (cx + tw / 2, yb)], fill="white", sw=sw))


def _palm_tree(s, bx, by, tx, ty, sw=2.6):
    """Graceful curved desert/coastal palm tree."""
    mx = (bx + tx) * 0.5 + (14 if tx >= bx else -14)
    my = (by + ty) * 0.5
    s.append(ribbon([(bx, by), (mx, my), (tx, ty)], [12, 9, 6], fill="white", sw=sw))
    for ang_deg in (-160, -125, -55, -20, 15, 165):
        r = math.radians(ang_deg)
        ex, ey = tx + math.cos(r) * 44, ty + math.sin(r) * 32
        s.append(poly([
            _clamp(tx, ty),
            _clamp((tx + ex) * 0.5, (ty + ey) * 0.5 - 12),
            _clamp(ex, ey),
            _clamp((tx + ex) * 0.5, (ty + ey) * 0.5 + 4),
        ], fill="white", sw=2.0))


def _sun_with_rays(s, cx, cy, r=36, rays=10, sw=2.6):
    s.append(oval(cx, cy, r, r, fill="white", sw=sw))
    for k in range(rays):
        ang = k * (2 * math.pi / rays)
        s.append(line(cx + math.cos(ang) * (r + 7), cy + math.sin(ang) * (r + 7),
                      cx + math.cos(ang) * (r + 18), cy + math.sin(ang) * (r + 18), sw=2.0))


def _sailboat(s, cx, water_y, scale=1.0, sw=2.4):
    w = 46 * scale
    h = 16 * scale
    s.append(poly([
        _clamp(cx - w, water_y - h),
        _clamp(cx + w, water_y - h),
        _clamp(cx + w * 0.7, water_y),
        _clamp(cx - w * 0.7, water_y),
    ], fill="white", sw=sw))
    s.append(line(cx, water_y - h, cx, water_y - h - 54 * scale, sw=sw))
    s.append(poly([
        _clamp(cx + 2, water_y - h - 52 * scale),
        _clamp(cx + 38 * scale, water_y - h - 6 * scale),
        _clamp(cx + 2, water_y - h - 6 * scale),
    ], fill="white", sw=sw * 0.9))
    s.append(poly([
        _clamp(cx - 2, water_y - h - 44 * scale),
        _clamp(cx - 26 * scale, water_y - h - 6 * scale),
        _clamp(cx - 2, water_y - h - 6 * scale),
    ], fill="white", sw=sw * 0.9))


def _flag(s, x, y_top, dir_x=1, w=28, h=14, sw=2.2):
    s.append(line(x, y_top, x, y_top + h + 16, sw=sw))
    s.append(poly([
        _clamp(x, y_top),
        _clamp(x + dir_x * w, y_top + h * 0.45),
        _clamp(x, y_top + h),
    ], fill="white", sw=sw))


# ===========================================================================
# THEME 1: EUROPEAN ICONS (1 - 10)
# ===========================================================================

def draw_01_eiffel_tower_of_paris():
    """Iconic Eiffel Tower soaring over Champ de Mars lawns with sweeping lattice legs, 3 decks & Parisian lamps."""
    s = page_frame("double")
    cloud_puff(s, 146, 142, 114, 42, sw=2.4)
    cloud_puff(s, 466, 174, 108, 38, sw=2.4)
    # Parisian Champ de Mars foreground terrace & curved shrubs
    s.append(poly([(50, 654), (550, 654), (550, 744), (50, 744)], fill="white", sw=3.6))
    for sx in (112, 488):
        cloud_puff(s, sx, 646, 94, 48, sw=2.8)
    # Sweeping silhouette of the Eiffel Tower outer legs & tapering spire!
    outer = [
        (294, 86), (306, 86), (314, 168), (324, 244), (344, 384),
        (396, 514), (454, 654), (382, 654), (342, 558), (300, 538),
        (258, 558), (218, 654), (146, 654), (204, 514), (256, 384),
        (276, 244), (286, 168),
    ]
    s.append(poly(outer, fill="white", sw=4.0))
    # Broadcast spire antenna needle at summit
    s.append(line(300, 86, 300, 54, sw=3.2))
    # Inner open iron lattice cutouts between legs & decks!
    s.append(poly([(256, 484), (344, 484), (324, 396), (276, 396)], fill="white", sw=3.0))
    s.append(poly([(284, 344), (316, 344), (308, 224), (292, 224)], fill="white", sw=2.8))
    # Grand signature circular lower arch beneath 1st deck!
    s.append(arc(300, 654, 86, 96, 180, 360, sw=3.4))
    # Bold X-bracing iron lattice lines on legs & shaft
    for y1, y2, w1, w2 in ((524, 644, 96, 146), (402, 478, 54, 82), (254, 340, 26, 46)):
        s.append(line(300 - w1, y1, 300 - w2, y2, sw=2.0))
        s.append(line(300 + w1, y1, 300 + w2, y2, sw=2.0))
    # Three iconic Eiffel observation decks!
    s.append(rrect(182, 484, 236, 30, 6, fill="white", sw=3.6))
    s.append(rrect(226, 358, 148, 26, 5, fill="white", sw=3.4))
    s.append(rrect(268, 168, 64, 20, 4, fill="white", sw=3.2))
    # Decorative balustrade vertical panes along 1st & 2nd decks
    for dx in range(198, 408, 26):
        s.append(line(dx, 488, dx, 510, sw=2.0))
    for dx in range(240, 366, 24):
        s.append(line(dx, 362, dx, 380, sw=2.0))
    # Vintage Parisian globe lampposts flanking the plaza!
    for lx in (96, 504):
        s.append(line(lx, 718, lx, 606, sw=3.2))
        s.append(oval(lx, 594, 14, 14, fill="white", sw=2.6))
    return s


def draw_02_leaning_tower_of_pisa():
    """Unmistakable tilted marble bell tower of Pisa with 6 stacked colonnade gallery tiers & hilltop dome."""
    s = page_frame("arch")
    _sun_with_rays(s, 134, 152, r=34, rays=8)
    cloud_puff(s, 444, 156, 114, 42, sw=2.4)
    # Piazza dei Miracoli grassy plaza & cypress trees
    s.append(poly([(50, 644), (550, 644), (550, 744), (50, 744)], fill="white", sw=3.6))
    _cypress(s, 118, 654, h=118, rx=20)
    _cypress(s, 484, 654, h=104, rx=18)

    # Helper to transform tilted tower local coords (u across, v up from base) by 8.5 deg lean RIGHT!
    ang = math.radians(8.5)
    ca, sa = math.cos(ang), math.sin(ang)
    bx, by = 278.0, 654.0

    def T(u, v):
        # u: right+, v: up+
        x = bx + u * ca + v * sa
        y = by - v * ca + u * sa
        return _clamp(x, y)

    # Main 6 cylindrical marble tiers leaning dramatically to the right!
    tier_h = 66
    for tier in range(7):
        v0 = tier * tier_h
        v1 = v0 + tier_h
        hw = 74 if tier < 6 else 52
        pts = [T(-hw, v0), T(hw, v0), T(hw, v1), T(-hw, v1)]
        s.append(poly(pts, fill="white", sw=3.6))
        # Prominent marble gallery cornice ledge
        s.append(poly([T(-hw - 8, v1 - 6), T(hw + 8, v1 - 6), T(hw + 8, v1 + 5), T(-hw - 8, v1 + 5)], fill="white", sw=2.8))
        # Row of arched Italian Romanesque colonnade windows on every tier!
        n_arches = 5 if tier < 6 else 3
        span = (hw * 2 - 20) / n_arches
        for k in range(n_arches):
            au = -hw + 10 + (k + 0.5) * span
            ahw = span * 0.34
            apts = [
                T(au - ahw, v0 + 6), T(au - ahw, v0 + 34),
                T(au, v0 + 48), T(au + ahw, v0 + 34), T(au + ahw, v0 + 6),
            ]
            s.append(poly(apts, fill="white", sw=2.0))
    # Belfry cross & flagpole on summit
    fx, fy = T(0, 7 * tier_h + 6)
    _flag(s, fx, fy - 34, dir_x=1, w=28, h=14)
    return s


def draw_03_roman_colosseum_arena():
    """Grand curved Roman Colosseum amphitheater with 3 stacked tiers of arches & iconic stepped broken high wall."""
    s = page_frame("double")
    _sun_with_rays(s, 456, 146, r=36, rays=8)
    cloud_puff(s, 174, 152, 126, 44, sw=2.4)
    # Roman cobbled piazza foreground
    s.append(poly([(50, 624), (550, 624), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Iconic broken outer high wall on LEFT side (4th story attic rising higher!)
    high_wall = [(76, 304), (316, 304), (356, 386), (484, 386), (524, 444), (524, 624), (76, 624)]
    s.append(poly(high_wall, fill="white", sw=4.0))
    # Horizontal entablature cornices dividing the 4 Roman stories
    s.append(line(76, 386, 356, 386, sw=3.4))
    s.append(line(76, 468, 524, 468, sw=3.4))
    s.append(line(76, 548, 524, 548, sw=3.4))
    # Attic square clerestory windows on top 4th story (left high side)
    for wx in range(106, 300, 44):
        s.append(rect(wx, 328, 22, 34, fill="white", sw=2.4))
    # Three tiers of iconic Roman semicircular arches!
    # 3rd story arches (y=386..468)
    for ax in range(114, 480, 52):
        s.append(poly(_arch_poly(ax, 466, 34, 42, arch_r=17), fill="white", sw=2.6))
    # 2nd story arches (y=468..548)
    for ax in range(114, 506, 52):
        s.append(poly(_arch_poly(ax, 546, 34, 42, arch_r=17), fill="white", sw=2.6))
    # 1st story ground entrance arches (y=548..624)
    for ax in range(114, 506, 52):
        s.append(poly(_arch_poly(ax, 622, 36, 40, arch_r=18), fill="white", sw=2.8))
    # Mediterranean umbrella pine & cypress flanking the piazza
    _cypress(s, 96, 704, h=96, rx=16)
    _cypress(s, 504, 704, h=96, rx=16)
    # Perspective cobbled avenue lines leading up to Colosseum
    s.append(line(244, 624, 174, 744, sw=2.4))
    s.append(line(356, 624, 426, 744, sw=2.4))
    return s


def draw_04_big_ben_clock_tower():
    """London's Big Ben (Elizabeth Tower) soaring Gothic clock tower with giant circular dial & Thames bridge."""
    s = page_frame("double")
    cloud_puff(s, 148, 152, 118, 42, sw=2.4)
    cloud_puff(s, 456, 186, 112, 40, sw=2.4)
    # Westminster Palace lower Gothic wing & River Thames arches
    s.append(poly([(50, 586), (550, 586), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(rect(64, 486, 156, 122, fill="white", sw=3.4))
    s.append(rect(380, 486, 156, 122, fill="white", sw=3.4))
    for wx in (88, 134, 180, 404, 450, 496):
        s.append(poly(_pointed_arch_poly(wx, 578, 26, 46, 22), fill="white", sw=2.2))
    # River Thames wavy foreground & Westminster bridge arches
    s.append(poly([(50, 626), (550, 626), (550, 744), (50, 744)], fill="white", sw=3.4))
    for bx in (124, 244, 356, 476):
        s.append(poly(_arch_poly(bx, 686, 78, 16, arch_r=30), fill="white", sw=3.0))
    # Towering square stone Elizabeth Tower shaft!
    s.append(rect(224, 344, 152, 282, fill="white", sw=4.0))
    # Vertical Gothic stone tracery ribs down the tower shaft
    for tx in (254, 284, 316, 346):
        s.append(line(tx, 356, tx, 616, sw=2.2))
    # Iconic cantilevered square belfry clock chamber!
    s.append(rect(206, 212, 188, 134, fill="white", sw=4.0))
    # Stepped four-sided Gothic pyramid spire & lantern crown!
    s.append(poly([(214, 212), (254, 136), (346, 136), (386, 212)], fill="white", sw=3.8))
    s.append(rect(266, 108, 68, 30, fill="white", sw=3.2))
    s.append(poly([(266, 108), (300, 52), (334, 108)], fill="white", sw=3.6))
    # Four corner Gothic pinnacles around clock chamber!
    for px in (212, 388):
        s.append(poly([(px - 10, 212), (px, 162), (px + 10, 212)], fill="white", sw=2.8))
    # GIANT ICONIC BIG BEN CIRCULAR CLOCK FACE (hands pointing to 3:00!)
    cx, cy = 300, 278
    s.append(oval(cx, cy, 56, 56, fill="white", sw=3.8))
    s.append(oval(cx, cy, 44, 44, fill="white", sw=2.4))
    for h in range(12):
        ang = math.radians(h * 30 - 90)
        s.append(line(cx + math.cos(ang) * 34, cy + math.sin(ang) * 34,
                      cx + math.cos(ang) * 43, cy + math.sin(ang) * 43, sw=2.2))
    # Bold clock hands (minute hand at 12, hour hand at 3)
    s.append(line(cx, cy, cx, cy - 32, sw=4.0))
    s.append(line(cx, cy, cx + 26, cy, sw=4.4))
    s.append(oval(cx, cy, 6, 6, fill="white", sw=2.6))
    return s


def draw_05_brandenburg_triumph_gate():
    """Berlin's majestic Brandenburg Gate with 6 tall fluted Doric columns, winged quadriga chariot & plaza."""
    s = page_frame("double")
    cloud_puff(s, 146, 146, 118, 42, sw=2.4)
    cloud_puff(s, 456, 146, 118, 42, sw=2.4)
    # Pariser Platz stone steps & paved boulevard
    s.append(poly([(50, 616), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(rect(66, 588, 468, 28, fill="white", sw=3.4))
    # Six towering classical Doric columns framing 5 grand gateways!
    col_xs = [96, 178, 260, 340, 422, 504]
    for cx in col_xs:
        s.append(rect(cx - 18, 366, 36, 222, fill="white", sw=3.6))
        # Doric capital cushion & plinth base
        s.append(rect(cx - 24, 354, 48, 14, fill="white", sw=3.0))
        s.append(rect(cx - 22, 576, 44, 12, fill="white", sw=2.8))
        # Vertical column fluting lines
        s.append(line(cx - 6, 372, cx - 6, 572, sw=1.8))
        s.append(line(cx + 6, 372, cx + 6, 572, sw=1.8))
    # Classical entablature frieze & triglyph panels above columns!
    s.append(rect(66, 294, 468, 60, fill="white", sw=4.0))
    s.append(line(66, 316, 534, 316, sw=2.4))
    s.append(line(66, 338, 534, 338, sw=2.4))
    for tx in range(88, 520, 42):
        s.append(rect(tx, 318, 16, 18, fill="white", sw=2.0))
    # Stepped central attic pedestal supporting the iconic Quadriga bronze chariot!
    s.append(rect(164, 244, 272, 50, fill="white", sw=3.8))
    # Stylized triumphant Quadriga (4 rearing horses + victory chariot + winged goddess silhouette!)
    s.append(rrect(254, 176, 92, 68, 12, fill="white", sw=3.4))
    # Four bold symmetrical horse crests flanking chariot
    for side in (-1, 1):
        for off in (56, 96):
            hx = 300 + side * off
            s.append(poly([
                (hx - 14, 244), (hx - 16, 188), (hx + side * 12, 166),
                (hx + side * 20, 182), (hx + 14, 244),
            ], fill="white", sw=3.0))
    # Victory staff & wreath crowning the center!
    s.append(line(300, 176, 300, 108, sw=3.4))
    s.append(oval(300, 118, 20, 20, fill="white", sw=3.0))
    # Plaza perspective flagstones
    for px in (156, 244, 356, 444):
        s.append(line(px, 616, 300 + (px - 300) * 1.4, 744, sw=2.2))
    return s


def draw_06_santorini_blue_dome_chapel():
    """Aegean Greek Santorini whitewashed cliffside domes, triple-arch bell gable, curving steps & sailboat."""
    s = page_frame("arch")
    _sun_with_rays(s, 144, 146, r=36, rays=10)
    # Sparkling Aegean Sea horizon on right with sailboat!
    s.append(poly([(50, 566), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.4))
    _sailboat(s, 456, 614, scale=0.88)
    s.extend(open_curve([(356, 654), (426, 642), (496, 656), (538, 646)], sw=2.4))
    s.extend(open_curve([(336, 696), (416, 684), (496, 698), (538, 688)], sw=2.4))
    # Cascading Cycladic whitewashed hillside terraces on left & center!
    s.append(poly([(50, 486), (344, 486), (376, 744), (50, 744)], fill="white", sw=3.8))
    # Curving Santorini whitewashed cobblestone stairs climbing down foreground
    for k in range(6):
        sy = 576 + k * 26
        s.append(rect(66 + k * 16, sy, 144, 24, fill="white", sw=2.8))
    # Iconic whitewashed Santorini chapel cube & GRAND AEGEAN BLUE DOME!
    s.append(rect(124, 336, 198, 166, fill="white", sw=4.0))
    # Prominent curved dome + cross finial!
    s.append(poly(_arch_poly(224, 336, 168, 6, arch_r=92, steps=16), fill="white", sw=4.0))
    s.append(rect(136, 326, 176, 16, fill="white", sw=3.2))
    s.append(line(224, 244, 224, 206, sw=3.4))
    s.append(line(212, 220, 236, 220, sw=3.4))
    # Smaller companion cliffside dome on right!
    s.append(rect(322, 412, 118, 122, fill="white", sw=3.6))
    s.append(poly(_arch_poly(382, 412, 98, 4, arch_r=54, steps=12), fill="white", sw=3.6))
    s.append(line(382, 358, 382, 332, sw=2.8))
    s.append(line(374, 342, 390, 342, sw=2.8))
    # Iconic 3-arch Cycladic whitewashed bell wall perched left-front with hanging bronze bells!
    s.append(rect(66, 294, 118, 112, fill="white", sw=3.6))
    for bx in (92, 125, 158):
        s.append(poly(_arch_poly(bx, 384, 24, 36, arch_r=12), fill="white", sw=2.4))
        s.append(oval(bx, 364, 7, 9, fill="white", sw=2.2))
    # Arched Greek chapel doorway & round porthole window
    s.append(poly(_arch_poly(244, 502, 54, 56, arch_r=27), fill="white", sw=3.2))
    s.append(oval(382, 466, 18, 18, fill="white", sw=2.6))
    return s


def draw_07_neuschwanstein_fairy_castle():
    """Bavarian Neuschwanstein fairytale castle soaring on a rocky crag with needle spires & Alpine snow peaks."""
    s = page_frame("double")
    # Jagged Bavarian Alpine snow peaks behind castle!
    s.append(poly([(50, 486), (144, 236), (254, 444), (376, 196), (484, 396), (550, 316), (550, 744), (50, 744)], fill="white", sw=3.2))
    # Craggy forested hilltop pedestal beneath the fairytale castle!
    s.append(poly([(50, 566), (168, 526), (434, 526), (550, 586), (550, 744), (50, 744)], fill="white", sw=3.8))
    for px, py in ((96, 666), (154, 686), (446, 686), (504, 666)):
        _pine_tree(s, px, py, h=86, w=48)
    # Main grand Bavarian Palas hall & soaring stepped gables
    s.append(rect(164, 344, 244, 184, fill="white", sw=4.0))
    s.append(poly([(154, 344), (286, 256), (418, 344)], fill="white", sw=3.8))
    # Rows of graceful Romanesque palace windows
    for ry in (376, 444):
        for wx in (194, 236, 278, 320, 362):
            s.append(poly(_arch_poly(wx, ry + 34, 22, 22, arch_r=11), fill="white", sw=2.2))
    # Tall dramatic left cylindrical watchtower + soaring witch-hat spire!
    s.append(rect(108, 266, 56, 262, fill="white", sw=3.8))
    s.append(poly([(98, 266), (136, 126), (174, 266)], fill="white", sw=3.8))
    _flag(s, 136, 92, dir_x=1)
    # Towering tallest fairytale spire rising behind right palace wing!
    s.append(rect(394, 218, 62, 310, fill="white", sw=3.8))
    s.append(poly([(384, 218), (425, 76), (466, 218)], fill="white", sw=4.0))
    _flag(s, 425, 52, dir_x=-1, w=22, h=12)
    # Front stone gatehouse arch & tiny fairy dormer turret!
    s.append(rect(244, 436, 108, 92, fill="white", sw=3.6))
    s.append(poly([(244, 436), (298, 386), (352, 436)], fill="white", sw=3.4))
    s.append(poly(_arch_poly(298, 528, 44, 38, arch_r=22), fill="white", sw=3.2))
    return s


def draw_08_barcelona_sagrada_familia():
    """Gaudi's Sagrada Familia basilica with 4 iconic tapered honeycombed spires, pinnacles & grand rose window."""
    s = page_frame("double")
    _sun_with_rays(s, 466, 126, r=30, rays=8)
    s.append(poly([(50, 646), (550, 646), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Four iconic tall parabolic tapered Barcelona cathedral towers!
    spires = [
        (146, 156, 36, 18),
        (244, 86, 44, 20),
        (356, 86, 44, 20),
        (454, 156, 36, 18),
    ]
    for cx, ty, bw, tw in spires:
        s.append(poly([
            (cx - bw, 646), (cx - tw * 1.35, 366), (cx - tw, ty + 48),
            (cx, ty), (cx + tw, ty + 48), (cx + tw * 1.35, 366), (cx + bw, 646),
        ], fill="white", sw=3.8))
        # Iconic mosaic starburst pinnacle finial on top of each Gaudi spire!
        s.append(poly(star_pts(cx, ty - 6, 16, 7, 6), fill="white", sw=2.4))
        # Vertical louver slit bands up the tapered towers
        for ly in range(int(ty + 66), 444, 34):
            s.append(rect(cx - 7, ly, 14, 18, fill="white", sw=2.0))
    # Central ornate triangular sculpted Nativity facade connecting the 4 spires!
    s.append(poly([(132, 646), (132, 466), (300, 316), (468, 466), (468, 646)], fill="white", sw=4.0))
    # Giant radiant Gothic rose window at facade center!
    rx, ry = 300, 444
    s.append(oval(rx, ry, 52, 52, fill="white", sw=3.6))
    s.append(oval(rx, ry, 18, 18, fill="white", sw=2.6))
    for k in range(12):
        ang = k * (2 * math.pi / 12)
        s.append(line(rx + math.cos(ang) * 18, ry + math.sin(ang) * 18,
                      rx + math.cos(ang) * 52, ry + math.sin(ang) * 52, sw=2.0))
    # Three steep pointed Gothic portals across the ground base!
    for px, pw, ph, ah in ((202, 58, 68, 46), (300, 76, 84, 58), (398, 58, 68, 46)):
        s.append(poly(_pointed_arch_poly(px, 646, pw, ph, ah), fill="white", sw=3.4))
    return s


def draw_09_stonehenge_sunrise_stones():
    """Ancient Salisbury Plain Stonehenge megalithic trilithon circle silhouetted before a giant rising solstice sun."""
    s = page_frame("medallion")
    # Giant radiant summer-solstice sun rising squarely behind the center trilithon!
    sx, sy = 300, 366
    s.append(oval(sx, sy, 118, 118, fill="white", sw=3.4))
    for k in range(16):
        ang = math.radians(180 + k * 12)
        s.append(line(sx + math.cos(ang) * 128, sy + math.sin(ang) * 128,
                      sx + math.cos(ang) * 168, sy + math.sin(ang) * 168, sw=2.4))
    # Rolling green Salisbury Plain hills
    s.append(poly([(50, 566), (196, 544), (404, 544), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Background smaller standing sarsen stones
    for bx, bw, bh in ((108, 36, 118), (456, 36, 118)):
        s.append(poly([(bx, 586), (bx + 4, 586 - bh), (bx + bw - 4, 586 - bh), (bx + bw, 586)], fill="white", sw=3.2))
    # Iconic central giant trilithon (two massive upright sarsens + horizontal capstone lintel!)
    s.append(poly([(204, 608), (212, 356), (262, 356), (268, 608)], fill="white", sw=4.0))
    s.append(poly([(332, 608), (338, 356), (388, 356), (396, 608)], fill="white", sw=4.0))
    s.append(poly([(188, 358), (196, 304), (404, 304), (412, 358)], fill="white", sw=4.2))
    # Left & right flanking outer trilithon arches!
    # Left pair + lintel
    s.append(poly([(96, 624), (104, 424), (146, 424), (152, 624)], fill="white", sw=3.8))
    s.append(poly([(176, 624), (182, 424), (222, 424), (228, 624)], fill="white", sw=3.8))
    s.append(poly([(86, 426), (92, 384), (234, 384), (240, 426)], fill="white", sw=3.8))
    # Right pair + lintel
    s.append(poly([(372, 624), (378, 424), (418, 424), (424, 624)], fill="white", sw=3.8))
    s.append(poly([(448, 624), (454, 424), (496, 424), (504, 624)], fill="white", sw=3.8))
    s.append(poly([(360, 426), (366, 384), (508, 384), (514, 426)], fill="white", sw=3.8))
    # Fallen mossy heel stone resting on foreground meadow!
    s.append(poly([(226, 686), (246, 654), (364, 658), (378, 694)], fill="white", sw=3.4))
    return s


def draw_10_dutch_canal_windmill():
    """Classic Dutch brick Kinderdijk windmill with 4 giant lattice-grid sails, tulip garden & canal reflection."""
    s = page_frame("double")
    cloud_puff(s, 142, 134, 118, 42, sw=2.4)
    cloud_puff(s, 458, 148, 112, 40, sw=2.4)
    # Canal embankment & tulip field foreground!
    s.append(poly([(50, 576), (550, 576), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(poly([(50, 666), (550, 666), (550, 744), (50, 744)], fill="white", sw=3.2))
    s.extend(open_curve([(96, 706), (216, 694), (384, 712), (504, 698)], sw=2.4))
    # Tapered octagonal Dutch windmill tower & domed thatched cap!
    s.append(poly([(218, 594), (246, 316), (354, 316), (382, 594)], fill="white", sw=4.0))
    # Domed windmill bonnet cap
    s.append(poly(_arch_poly(300, 316, 118, 6, arch_r=64, steps=12), fill="white", sw=4.0))
    # Wooden walkway gallery deck encircling mid-tower
    s.append(rect(198, 444, 204, 22, fill="white", sw=3.4))
    for gx in range(212, 396, 22):
        s.append(line(gx, 446, gx, 464, sw=2.0))
    # Charming arched mill doorway & shuttered window
    s.append(poly(_arch_poly(300, 594, 48, 44, arch_r=24), fill="white", sw=3.2))
    s.append(rect(282, 366, 36, 42, fill="white", sw=2.8))
    # FOUR HUGE DIAGONAL LATTICE-GRID DUTCH WINDMILL SAILS (X-configuration!)
    hx, hy = 300, 294
    for deg in (42, 132, 222, 312):
        r = math.radians(deg)
        ca, sa = math.cos(r), math.sin(r)
        # Main long wooden spar beam
        ex, ey = hx + ca * 212, hy + sa * 212
        s.append(line(hx, hy, ex, ey, sw=4.2))
        # Perpendicular lattice sail frame trailing behind spar!
        px, py = -sa * 38, ca * 38
        s1x, s1y = hx + ca * 44, hy + sa * 44
        s.append(poly([
            _clamp(s1x, s1y), _clamp(ex, ey),
            _clamp(ex + px, ey + py), _clamp(s1x + px, s1y + py),
        ], fill="white", sw=3.0))
        # Crisp wooden lattice rungs across every sail!
        for k in range(1, 5):
            t = 44 + k * 34
            rx, ry = hx + ca * t, hy + sa * t
            s.append(line(rx, ry, rx + px, ry + py, sw=1.8))
    s.append(oval(hx, hy, 18, 18, fill="white", sw=3.6))
    # Cheerful blooming Dutch tulips lining left & right canal banks!
    for tx in (86, 126, 166, 434, 474, 514):
        s.append(line(tx, 654, tx, 614, sw=2.6))
        s.append(poly([(tx - 12, 616), (tx - 10, 594), (tx, 606), (tx + 10, 594), (tx + 12, 616)], fill="white", sw=2.4))
    return s


# ===========================================================================
# THEME 2: ASIAN WONDERS (11 - 20)
# ===========================================================================

def draw_11_taj_mahal_reflection_palace():
    """India's sublime Taj Mahal white marble mausoleum with onion dome, 4 slender minarets & reflecting pool."""
    s = page_frame("arch")
    s.append(crescent_moon_poly(444, 152, 34, sw=2.8))
    for sx, sy in ((144, 146), (224, 114), (376, 114)):
        s.append(poly(star_pts(sx, sy, 12, 5, 4), fill="white", sw=2.0))
    # Marble plinth terrace & perspective Mughal Charbagh reflecting pool!
    s.append(poly([(50, 576), (550, 576), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(rect(66, 544, 468, 34, fill="white", sw=3.6))
    # Perspective reflecting pool running down center foreground!
    s.append(poly([(252, 578), (348, 578), (404, 744), (196, 744)], fill="white", sw=3.4))
    for ry in (614, 656, 702):
        s.append(line(248, ry, 352, ry, sw=2.0))
    # Four slender symmetrical tapering Taj Mahal minarets with balcony rings!
    for mx, mh, mw in ((94, 244, 14), (146, 206, 12), (454, 206, 12), (506, 244, 14)):
        top_y = 544 - mh
        s.append(poly([(mx - mw, 544), (mx - mw * 0.7, top_y), (mx + mw * 0.7, top_y), (mx + mw, 544)], fill="white", sw=3.2))
        for by in (top_y + 52, top_y + 114):
            s.append(rect(mx - mw - 4, by, (mw + 4) * 2, 10, fill="white", sw=2.2))
        s.append(poly(_onion_dome(mx, top_y, mw * 1.15, 28), fill="white", sw=2.6))
        s.append(line(mx, top_y - 28, mx, top_y - 42, sw=2.2))
    # Main grand marble Taj Mahal mausoleum pavilion!
    s.append(rect(168, 356, 264, 188, fill="white", sw=4.0))
    s.append(rect(244, 332, 112, 212, fill="white", sw=3.8))
    # GRAND CENTRAL ONION DOME + twin flanking chhatri pavilion domes!
    s.append(rect(244, 316, 112, 24, fill="white", sw=3.4))
    s.append(poly(_onion_dome(300, 316, 72, 124), fill="white", sw=4.2))
    s.append(line(300, 192, 300, 152, sw=3.2))
    for cx in (206, 394):
        s.append(rect(cx - 22, 326, 44, 30, fill="white", sw=2.8))
        s.append(poly(_onion_dome(cx, 326, 28, 48), fill="white", sw=3.2))
        s.append(line(cx, 278, cx, 260, sw=2.2))
    # Central soaring pointed iwan entrance arch & double side niches!
    s.append(poly(_pointed_arch_poly(300, 544, 72, 86, 56), fill="white", sw=3.6))
    for nx in (204, 396):
        s.append(poly(_pointed_arch_poly(nx, 444, 38, 34, 22), fill="white", sw=2.6))
        s.append(poly(_pointed_arch_poly(nx, 536, 38, 34, 22), fill="white", sw=2.6))
    # Symmetrical cypress garden rows along pool
    for cx in (116, 166, 434, 484):
        _cypress(s, cx, 696, h=76, rx=13)
    return s


def draw_12_great_wall_ridge_watchtower():
    """Snaking crenelated Great Wall of China winding dramatically over steep misty mountain peaks to a watchtower."""
    s = page_frame("double")
    _sun_with_rays(s, 456, 144, r=36, rays=8)
    cloud_puff(s, 156, 148, 122, 42, sw=2.4)
    # Steep jagged misty mountain ridges cascading from left to right!
    s.append(poly([(50, 444), (168, 256), (296, 376), (434, 218), (550, 366), (550, 744), (50, 744)], fill="white", sw=3.2))
    s.append(poly([(50, 576), (216, 412), (384, 514), (550, 434), (550, 744), (50, 744)], fill="white", sw=3.2))
    # DRAMATIC S-CURVING GREAT WALL ribbon climbing from bottom-left up to summit watchtower & off right!
    wall_front = [
        (50, 686), (168, 566), (266, 496), (344, 412), (476, 376), (550, 396),
        (550, 456), (466, 444), (356, 486), (294, 586), (176, 744), (50, 744),
    ]
    s.append(poly(wall_front, fill="white", sw=4.0))
    # Stone stair treads climbing along the foreground rampart walkway!
    for k in range(7):
        t = k / 6.0
        x1 = 76 + t * 184
        y1 = 706 - t * 188
        s.append(line(x1, y1, x1 + 48, y1 + 16, sw=2.4))
    # Crenelated stone battlements along the snaking parapet ridge!
    for bx, by in ((108, 616), (154, 568), (202, 524), (248, 488), (416, 376), (466, 362), (512, 372)):
        s.append(rect(bx, by, 24, 18, fill="white", sw=2.6))
    # Monumental square Great Wall mountain Beacon Watchtower at center-upper ridge!
    s.append(poly([(256, 436), (272, 276), (398, 276), (414, 436)], fill="white", sw=4.0))
    # Crenelated parapet crown on top of watchtower!
    for cx in (266, 304, 342, 378):
        s.append(rect(cx, 254, 26, 22, fill="white", sw=3.0))
    # Arched watchtower lookouts!
    for ax in (304, 366):
        s.append(poly(_arch_poly(ax, 386, 32, 38, arch_r=16), fill="white", sw=2.8))
    # Mountain pines dotting the slopes
    for px, py in ((96, 514), (446, 614), (496, 666)):
        _pine_tree(s, px, py, h=76, w=44)
    return s


def draw_13_mount_fuji_and_torii_gate():
    """Majestic snow-capped Mount Fuji rising behind a floating curved Japanese Shinto Torii gate in tranquil lake."""
    s = page_frame("double")
    # Giant serene Japanese rising sun hovering behind Mount Fuji!
    s.append(oval(446, 152, 46, 46, fill="white", sw=3.2))
    cloud_puff(s, 148, 152, 124, 40, sw=2.4)
    # Iconic graceful sweeping Mount Fuji volcanic cone!
    fuji = [(50, 504), (176, 376), (256, 218), (344, 218), (424, 376), (550, 504), (550, 744), (50, 744)]
    s.append(poly(fuji, fill="white", sw=4.0))
    # Classic jagged scalloped snowcap crowning Mount Fuji's summit!
    snow = [(256, 218), (344, 218), (382, 294), (346, 276), (318, 308), (288, 278), (254, 306), (218, 294)]
    s.append(poly(snow, fill="white", sw=3.2))
    # Tranquil Lake Ashi / Hakone water foreground!
    s.append(poly([(50, 504), (550, 504), (550, 744), (50, 744)], fill="white", sw=3.6))
    for wy in (664, 706):
        s.extend(open_curve([(86, wy), (224, wy - 12), (376, wy + 12), (514, wy - 8)], sw=2.4))
    # ICONIC FLOATING CURVED JAPANESE TORII GATE standing proudly in the lake foreground!
    # Twin sturdy pillars rising from water bases
    s.append(rect(182, 412, 34, 224, fill="white", sw=4.0))
    s.append(rect(384, 412, 34, 224, fill="white", sw=4.0))
    s.append(rect(172, 608, 54, 28, fill="white", sw=3.4))
    s.append(rect(374, 608, 54, 28, fill="white", sw=3.4))
    # Lower tie beam (nuki) extending cleanly past pillars!
    s.append(rect(128, 456, 344, 26, fill="white", sw=3.8))
    # Central wooden name plaque (gakuzuka) between beams!
    s.append(rect(278, 412, 44, 52, fill="white", sw=3.4))
    # Upper sweeping upturned curved lintel roof (kasagi)!
    kasagi = [
        (104, 386), (176, 404), (300, 408), (424, 404), (496, 386),
        (482, 424), (300, 434), (118, 424),
    ]
    s.append(poly(kasagi, fill="white", sw=4.2))
    # Graceful cherry blossom branch overhanging top-left corner!
    s.extend(open_curve([(50, 266), (118, 296), (176, 276)], sw=3.2))
    for fx, fy in ((98, 282), (144, 298), (174, 272)):
        s.append(poly(star_pts(fx, fy, 14, 7, 5), fill="white", sw=2.2))
    return s


def draw_14_kyoto_five_story_pagoda():
    """Graceful five-story Kyoto wooden pagoda with upturned eaves, tall bronze finial spire & stone lantern."""
    s = page_frame("scroll")
    s.append(oval(446, 152, 42, 42, fill="white", sw=3.0))
    cloud_puff(s, 146, 166, 114, 38, sw=2.4)
    # Mossy Kyoto temple stone terrace
    s.append(poly([(50, 654), (550, 654), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Tall ornate bronze Sorin spire crowning top of pagoda!
    s.append(line(300, 164, 300, 64, sw=4.0))
    for ry in range(86, 156, 14):
        s.append(line(286, ry, 314, ry, sw=2.4))
    s.append(oval(300, 64, 9, 12, fill="white", sw=2.6))
    # FIVE STACKED GRACEFUL UPTURNED PAGODA TIERS (widening gently toward the base!)
    base_y = 654
    for tier in range(5):
        y_bot = base_y - tier * 88
        y_top = y_bot - 52
        wall_hw = 104 - tier * 13
        roof_hw = 176 - tier * 21
        # Wooden story wall & central lattice window
        s.append(rect(300 - wall_hw, y_top, wall_hw * 2, 52, fill="white", sw=3.6))
        s.append(rect(282, y_top + 12, 36, 38, fill="white", sw=2.6))
        # Sweeping upturned Japanese pagoda eaves!
        roof = [
            (300 - roof_hw, y_top - 10),
            (300 - roof_hw * 0.72, y_top + 10),
            (300 + roof_hw * 0.72, y_top + 10),
            (300 + roof_hw, y_top - 10),
            (300 + wall_hw + 6, y_top - 36),
            (300 - wall_hw - 6, y_top - 36),
        ]
        s.append(poly(roof, fill="white", sw=3.8))
    # Traditional Japanese Toro stone garden lantern on left & maple pine on right!
    s.append(rect(96, 616, 26, 46, fill="white", sw=3.0))
    s.append(rect(88, 578, 42, 38, fill="white", sw=3.0))
    s.append(poly([(76, 578), (109, 548), (142, 578)], fill="white", sw=3.2))
    _pine_tree(s, 486, 666, h=114, w=62)
    return s


def draw_15_angkor_wat_lotus_towers():
    """Cambodia's Angkor Wat Khmer sandstone temple with 5 iconic tiered lotus-bud prang towers & lily moat."""
    s = page_frame("double")
    _sun_with_rays(s, 300, 144, r=42, rays=10)
    # Iconic Cambodian lotus moat foreground!
    s.append(poly([(50, 614), (550, 614), (550, 744), (50, 744)], fill="white", sw=3.6))
    for lx in (134, 300, 466):
        s.append(oval(lx, 686, 34, 14, fill="white", sw=2.4))
        s.append(poly([(lx - 14, 678), (lx, 656), (lx + 14, 678)], fill="white", sw=2.2))
    # Long symmetrical colonnaded sandstone gallery terrace!
    s.append(rect(66, 514, 468, 100, fill="white", sw=4.0))
    s.append(rect(134, 444, 332, 72, fill="white", sw=3.8))
    # Colonnade pillared openings along lower gallery
    for gx in range(88, 516, 36):
        s.append(rect(gx, 544, 18, 54, fill="white", sw=2.4))
    # FIVE ICONIC KHMER TIERED LOTUS-BUD (PRANG) TOWERS (tallest central tower + 2 inner + 2 outer!)
    prangs = [
        (114, 514, 34, 144),
        (206, 444, 40, 178),
        (300, 444, 52, 232),
        (394, 444, 40, 178),
        (486, 514, 34, 144),
    ]
    for cx, by, bw, h in prangs:
        # 5 stacked narrowing lotus-petal sandstone tiers forming classic corncob silhouette!
        for k in range(5):
            y0 = by - k * (h / 5.2)
            y1 = by - (k + 1) * (h / 5.2)
            w0 = bw * (1.0 - k * 0.16)
            w1 = bw * (1.0 - (k + 0.7) * 0.16)
            s.append(poly([(cx - w0, y0), (cx - w1, y1), (cx + w1, y1), (cx + w0, y0)], fill="white", sw=3.2))
        s.append(poly([(cx - bw * 0.24, by - h * 0.94), (cx, by - h - 18), (cx + bw * 0.24, by - h * 0.94)], fill="white", sw=3.0))
    # Central monumental staircase descending to moat
    s.append(poly([(256, 614), (274, 514), (326, 514), (344, 614)], fill="white", sw=3.4))
    for sy in (534, 554, 574, 594):
        s.append(line(268, sy, 332, sy, sw=2.2))
    return s


def draw_16_golden_pavilion_shrine():
    """Kyoto's Kinkaku-ji Golden Pavilion perched over Mirror Pond with winged roof phoenix & leaning bonsai pine."""
    s = page_frame("double")
    cloud_puff(s, 146, 146, 118, 40, sw=2.4)
    cloud_puff(s, 456, 146, 118, 40, sw=2.4)
    # Mirror Pond reflective foreground with garden boulders!
    s.append(poly([(50, 566), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(poly([(66, 676), (118, 636), (186, 654), (206, 696), (66, 696)], fill="white", sw=3.2))
    for wy in (624, 666, 712):
        s.extend(open_curve([(226, wy), (344, wy - 10), (456, wy + 10), (526, wy - 6)], sw=2.4))
    # Stone island base supporting the 3-tier Golden Pavilion!
    s.append(poly([(136, 578), (156, 544), (444, 544), (464, 578)], fill="white", sw=3.8))
    # Three distinctive Kinkaku-ji architectural tiers!
    # 1st floor wide shinden veranda
    s.append(rect(164, 466, 272, 78, fill="white", sw=3.8))
    for sx in range(186, 426, 44):
        s.append(rect(sx, 482, 28, 46, fill="white", sw=2.4))
    s.append(poly([(114, 466), (168, 424), (432, 424), (486, 466)], fill="white", sw=4.0))
    # 2nd floor gilded samurai hall
    s.append(rect(196, 356, 208, 68, fill="white", sw=3.8))
    for sx in (224, 276, 328, 368):
        s.append(rect(sx, 372, 24, 38, fill="white", sw=2.4))
    s.append(poly([(148, 356), (204, 314), (396, 314), (452, 356)], fill="white", sw=4.0))
    # 3rd floor Zen arched window sanctuary + sweeping pyramidal roof!
    s.append(rect(226, 256, 148, 58, fill="white", sw=3.8))
    s.append(poly(_arch_poly(300, 308, 46, 22, arch_r=22), fill="white", sw=2.8))
    s.append(poly([(184, 256), (264, 192), (300, 174), (336, 192), (416, 256)], fill="white", sw=4.0))
    # ICONIC GOLDEN PHOENIX STATUE perched triumphantly at roof apex!
    s.append(oval(300, 152, 14, 16, fill="white", sw=3.0))
    s.append(poly([(288, 150), (254, 124), (274, 162)], fill="white", sw=2.8))
    s.append(poly([(312, 150), (346, 124), (326, 162)], fill="white", sw=2.8))
    return s


def draw_17_jaipur_hawa_mahal_palace():
    """Jaipur's iconic Hawa Mahal (Palace of Winds) five-story pyramidal honeycomb facade of arched jharokha windows!"""
    s = page_frame("double")
    _sun_with_rays(s, 134, 136, r=32, rays=8)
    _sun_with_rays(s, 466, 136, r=32, rays=8)
    s.append(poly([(50, 646), (550, 646), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Iconic 5-story stepped pyramidal Rajput sandstone facade!
    tiers = [
        (78, 544, 444, 102, 7),
        (106, 444, 388, 100, 6),
        (144, 344, 312, 100, 5),
        (188, 254, 224, 90, 3),
        (236, 174, 128, 80, 1),
    ]
    for x, y, w, h, n_bays in tiers:
        s.append(rect(x, y, w, h, fill="white", sw=3.8))
        # Ornate stepped Rajput cornice eaves
        s.append(rect(x - 8, y - 8, w + 16, 14, fill="white", sw=3.0))
        # Semi-octagonal projecting arched Jharokha bay windows with domed bangladar roofs!
        step = w / n_bays
        for k in range(n_bays):
            bx = x + (k + 0.5) * step
            bw = min(46, step * 0.72)
            s.append(poly(_arch_poly(bx, y + h - 8, bw, h * 0.42, arch_r=bw * 0.52), fill="white", sw=2.6))
            s.append(poly(_arch_poly(bx, y + 4, bw * 0.85, 4, arch_r=18), fill="white", sw=2.4))
    # Crowning central Rajput chhatri dome pavilion atop 5th story!
    s.append(poly(_onion_dome(300, 166, 46, 68), fill="white", sw=3.8))
    s.append(line(300, 98, 300, 72, sw=3.0))
    return s


def draw_18_petronas_twin_skybridge():
    """Kuala Lumpur's gleaming Petronas Twin Towers linked dramatically mid-air by a double-decker diagonal skybridge!"""
    s = page_frame("double")
    cloud_puff(s, 300, 144, 124, 42, sw=2.4)
    # KLCC lush park foreground & reflecting fountain
    s.append(poly([(50, 634), (550, 634), (550, 744), (50, 744)], fill="white", sw=3.6))
    for tx in (86, 514):
        cloud_puff(s, tx, 624, 72, 46, sw=2.8)
    # TWIN STEPPED TAPERING SKYSCRAPERS standing symmetrically left & right!
    for cx in (188, 412):
        # 5 stepped setback stainless-steel tiers per tower!
        s.append(rect(cx - 56, 424, 112, 224, fill="white", sw=3.8))
        s.append(rect(cx - 46, 306, 92, 120, fill="white", sw=3.8))
        s.append(rect(cx - 36, 218, 72, 90, fill="white", sw=3.6))
        s.append(rect(cx - 24, 158, 48, 62, fill="white", sw=3.4))
        # Tapered conical pinnacle & needle spire!
        s.append(poly([(cx - 18, 158), (cx, 66), (cx + 18, 158)], fill="white", sw=3.6))
        # Horizontal stainless-steel window ribbon bands!
        for wy in range(446, 626, 26):
            s.append(line(cx - 52, wy, cx + 52, wy, sw=2.0))
        for wy in range(326, 412, 24):
            s.append(line(cx - 42, wy, cx + 42, wy, sw=2.0))
        for wy in range(236, 298, 22):
            s.append(line(cx - 32, wy, cx + 32, wy, sw=2.0))
    # ICONIC DOUBLE-DECKER MID-AIR SKYBRIDGE & V-SHAPED SUPPORT LEGS!
    s.append(rect(240, 396, 120, 28, fill="white", sw=4.0))
    s.append(line(240, 410, 360, 410, sw=2.4))
    # Iconic inverted-V diagonal bridge support struts!
    s.append(line(244, 514, 300, 424, sw=4.0))
    s.append(line(356, 514, 300, 424, sw=4.0))
    s.append(oval(300, 686, 86, 22, fill="white", sw=2.8))
    return s


def draw_19_temple_of_heaven_rotunda():
    """Beijing's iconic circular three-tiered conical Temple of Heaven resting atop triple white marble terraces."""
    s = page_frame("medallion")
    cloud_puff(s, 148, 174, 108, 36, sw=2.4)
    cloud_puff(s, 452, 174, 108, 36, sw=2.4)
    # Triple stacked circular white marble altar terraces with balustrades!
    for idx, (hw, y) in enumerate(((218, 636), (192, 594), (166, 554))):
        s.append(rect(300 - hw, y, hw * 2, 42, fill="white", sw=3.6))
        for bx in range(300 - hw + 22, 300 + hw - 12, 28):
            s.append(line(bx, y + 6, bx, y + 36, sw=1.8))
    # Central Imperial marble staircase climbing all 3 terraces!
    s.append(poly([(268, 678), (278, 554), (322, 554), (332, 678)], fill="white", sw=3.6))
    for sy in range(572, 670, 18):
        s.append(line(274, sy, 326, sy, sw=2.0))
    # Red pillared circular Hall of Prayer for Good Harvests!
    s.append(rect(182, 444, 236, 110, fill="white", sw=4.0))
    for cx in (206, 244, 300, 356, 394):
        s.append(rect(cx - 8, 456, 16, 98, fill="white", sw=2.6))
    # THREE ICONIC CONICAL SWEEPING GLAZED-TILE UMBRELLA ROOFS!
    # Lower roof
    s.append(poly([(124, 444), (186, 386), (414, 386), (476, 444)], fill="white", sw=4.0))
    s.append(rect(202, 344, 196, 42, fill="white", sw=3.6))
    # Middle roof
    s.append(poly([(154, 344), (212, 286), (388, 286), (446, 344)], fill="white", sw=4.0))
    s.append(rect(224, 252, 152, 34, fill="white", sw=3.4))
    # Top conical umbrella roof & gilded pearl finial!
    s.append(poly([(184, 252), (300, 134), (416, 252)], fill="white", sw=4.2))
    s.append(oval(300, 124, 14, 18, fill="white", sw=3.2))
    return s


def draw_20_gateway_of_india_harbor():
    """Mumbai's grand basalt Gateway of India triumphal harbor arch with 4 domed corner turrets & Arabian Sea boats."""
    s = page_frame("double")
    _sun_with_rays(s, 456, 146, r=36, rays=10)
    cloud_puff(s, 152, 152, 118, 40, sw=2.4)
    # Arabian Sea harbor foreground & grand waterfront quay!
    s.append(poly([(50, 608), (550, 608), (550, 744), (50, 744)], fill="white", sw=3.6))
    s.append(rect(66, 578, 468, 30, fill="white", sw=3.4))
    # Iconic bobbing Mumbai harbor sailboat!
    _sailboat(s, 146, 696, scale=0.85)
    _sailboat(s, 456, 706, scale=0.72)
    # Monumental basalt triumphal arch facade!
    s.append(rect(112, 266, 376, 312, fill="white", sw=4.2))
    # Stepped parapet crest & 4 iconic domed Indo-Saracenic corner turrets!
    s.append(rect(186, 218, 228, 50, fill="white", sw=3.8))
    for tx in (112, 212, 388, 488):
        s.append(rect(tx - 16, 212, 32, 56, fill="white", sw=3.4))
        s.append(poly(_onion_dome(tx, 212, 22, 42), fill="white", sw=3.4))
        s.append(line(tx, 170, tx, 152, sw=2.4))
    # Towering central pointed triumphal arch opening framing the sea horizon!
    s.append(poly(_pointed_arch_poly(300, 578, 134, 166, 92), fill="white", sw=4.0))
    # Flanking smaller pointed arcade niches & jali lattice windows!
    for sx in (164, 436):
        s.append(poly(_pointed_arch_poly(sx, 578, 48, 86, 38), fill="white", sw=3.0))
        s.append(poly(_pointed_arch_poly(sx, 412, 44, 52, 28), fill="white", sw=2.8))
    # Carved stone medallion rosettes above central arch
    for rx in (224, 376):
        s.append(oval(rx, 316, 16, 16, fill="white", sw=2.4))
    return s


# ===========================================================================
# THEME 3: ANCIENT CIVILIZATIONS (21 - 25, Part 1A)
# ===========================================================================

def draw_21_great_pyramids_and_sphinx_of_giza():
    """The Great Pyramids of Giza rising across Sahara dunes behind the majestic crouching Great Sphinx!"""
    s = page_frame("double")
    _sun_with_rays(s, 144, 146, r=38, rays=10)
    # Three staggered iconic Egyptian pyramids on the desert horizon!
    s.append(poly([(66, 486), (176, 294), (286, 486)], fill="white", sw=3.6))
    s.append(line(176, 294, 216, 486, sw=2.4))
    s.append(poly([(204, 486), (366, 174), (528, 486)], fill="white", sw=4.0))
    s.append(line(366, 174, 434, 486, sw=2.6))
    # Horizontal limestone course lines on Great Pyramid!
    for py in (256, 316, 376, 436):
        frac = (py - 174) / (486 - 174)
        s.append(line(366 - frac * 162, py, 366 + frac * 162, py, sw=1.8))
    # Desert sand dunes foreground!
    s.append(poly([(50, 486), (224, 466), (412, 496), (550, 476), (550, 744), (50, 744)], fill="white", sw=3.6))
    # ICONIC CROUCHING GREAT SPHINX OF GIZA in bold foreground!
    # Crouching limestone lion body & outstretched monumental paws
    s.append(poly([(108, 676), (124, 544), (276, 536), (344, 624), (476, 636), (476, 676)], fill="white", sw=4.2))
    # Second paw & tail curling along haunch
    s.append(rrect(334, 646, 152, 32, 12, fill="white", sw=3.8))
    s.extend(open_curve([(124, 654), (96, 624), (112, 586)], sw=3.0))
    # Regal Nemes striped Pharaoh headdress & calm Sphinx face!
    hx, hy = 316, 486
    headdress = [
        (hx - 64, hy + 68), (hx - 54, hy - 34), (hx, hy - 64),
        (hx + 54, hy - 34), (hx + 64, hy + 68), (hx + 34, hy + 76),
        (hx - 34, hy + 76),
    ]
    s.append(poly(headdress, fill="white", sw=4.0))
    # Iconic horizontal Nemes headdress stripes!
    for sy in (hy - 18, hy + 6, hy + 30, hy + 52):
        s.append(line(hx - 52, sy, hx - 28, sy, sw=2.2))
        s.append(line(hx + 28, sy, hx + 52, sy, sw=2.2))
    # Calm carved stone Pharaoh face & royal cobra uraeus on forehead!
    s.append(oval(hx, hy + 8, 30, 38, fill="white", sw=3.6))
    s.append(oval(hx, hy - 42, 8, 12, fill="white", sw=2.4))
    s.append(oval(hx - 12, hy + 2, 5, 4, fill="white", sw=2.2))
    s.append(oval(hx + 12, hy + 2, 5, 4, fill="white", sw=2.2))
    s.append(line(hx - 10, hy + 26, hx + 10, hy + 26, sw=2.4))
    return s


def draw_22_chichen_itza_step_pyramid():
    """Mayan El Castillo nine-tier stepped pyramid of Chichen Itza with dramatic central grand staircase & palms."""
    s = page_frame("double")
    _sun_with_rays(s, 456, 146, r=36, rays=10)
    cloud_puff(s, 146, 148, 118, 40, sw=2.4)
    # Yucatan plaza grass foreground
    s.append(poly([(50, 624), (550, 624), (550, 744), (50, 744)], fill="white", sw=3.6))
    # SEVEN CRISP STEPPED MAYAN LIMESTONE PYRAMID TIERS rising symmetrically!
    for k in range(7):
        y_bot = 624 - k * 52
        y_top = y_bot - 52
        hw = 216 - k * 23
        s.append(poly([
            (300 - hw, y_bot), (300 - hw + 8, y_top),
            (300 + hw - 8, y_top), (300 + hw, y_bot),
        ], fill="white", sw=3.6))
    # Flat-topped Mayan summit temple sanctuary (Temple of Kukulkan!)
    s.append(rect(236, 186, 128, 74, fill="white", sw=4.0))
    s.append(rect(226, 174, 148, 16, fill="white", sw=3.6))
    s.append(rect(276, 212, 48, 48, fill="white", sw=3.2))
    # ICONIC STEEP MONUMENTAL CENTRAL STAIRWAY cutting straight up all 7 terraces!
    s.append(poly([(236, 624), (272, 260), (328, 260), (364, 624)], fill="white", sw=4.0))
    # Flanking serpent stone balustrades + crisp stair treads!
    s.append(line(252, 624, 282, 260, sw=3.2))
    s.append(line(348, 624, 318, 260, sw=3.2))
    for sy in range(286, 616, 26):
        frac = (sy - 260) / (624 - 260)
        hw = 18 + frac * 30
        s.append(line(300 - hw, sy, 300 + hw, sy, sw=2.0))
    # Twin carved feathered-serpent heads at foot of stairs!
    for sx in (238, 362):
        s.append(rrect(sx - 18, 594, 36, 36, 8, fill="white", sw=3.2))
    # Yucatan jungle palms framing left & right edges
    _palm_tree(s, 86, 676, 76, 514)
    _palm_tree(s, 514, 676, 524, 514)
    return s


def draw_23_machu_picchu_mountain_citadel():
    """Incan Machu Picchu stone citadel & green hillside terraces perched below soaring Huayna Picchu peak in clouds!"""
    s = page_frame("double")
    # ICONIC SPIRE-LIKE HUAYNA PICCHU PEAK rising dramatically behind center-left!
    s.append(poly([(134, 424), (244, 134), (316, 118), (376, 244), (456, 424)], fill="white", sw=4.0))
    s.append(poly([(50, 444), (124, 286), (216, 444)], fill="white", sw=3.2))
    s.append(poly([(384, 444), (476, 266), (550, 396), (550, 466), (384, 466)], fill="white", sw=3.2))
    # Drifting Andean cloud bands hugging the mountain saddle!
    cloud_puff(s, 144, 244, 108, 36, sw=2.4)
    cloud_puff(s, 446, 212, 118, 38, sw=2.4)
    # Cascading stepped Incan agricultural stone terraces across the lower mountainside!
    for k in range(5):
        y = 514 + k * 46
        s.append(poly([
            (50, y), (224, y - 16), (396, y + 12), (550, y - 10),
            (550, 744), (50, 744),
        ], fill="white", sw=3.4))
    # Iconic cluster of Incan stone gabled temples & watchman's hut across the saddle ridge!
    huts = [
        (112, 466, 88, 66),
        (224, 434, 112, 78),
        (366, 444, 98, 72),
    ]
    for hx, hy, hw, hh in huts:
        s.append(rect(hx, hy, hw, hh, fill="white", sw=3.6))
        # Steep Incan triangular gable end & trapezoidal doorway!
        s.append(poly([(hx - 8, hy), (hx + hw / 2, hy - 44), (hx + hw + 8, hy)], fill="white", sw=3.6))
        s.append(poly([
            (hx + hw * 0.34, hy + hh), (hx + hw * 0.38, hy + hh - 36),
            (hx + hw * 0.62, hy + hh - 36), (hx + hw * 0.66, hy + hh),
        ], fill="white", sw=2.8))
    # Cute llama silhouette standing proudly on the foreground terrace!
    s.append(oval(156, 666, 26, 15, fill="white", sw=2.8))
    s.append(rect(168, 616, 14, 44, fill="white", sw=2.6))
    s.append(oval(182, 612, 14, 9, fill="white", sw=2.6))
    for lx in (138, 148, 166, 174):
        s.append(line(lx, 678, lx, 706, sw=2.6))
    return s


def draw_24_petra_rose_rock_treasury():
    """Jordan's Petra Al-Khazneh (Rose Rock Treasury) classical colonnade & central urn carved right inside canyon cliffs!"""
    s = page_frame("arch")
    # Towering sheer rose-sandstone Siq canyon walls framing left & right edges!
    s.append(poly([(50, 76), (132, 76), (118, 256), (134, 476), (108, 744), (50, 744)], fill="white", sw=4.0))
    s.append(poly([(468, 76), (550, 76), (550, 744), (492, 744), (466, 476), (482, 256)], fill="white", sw=4.0))
    # Sandy canyon floor
    s.append(poly([(108, 654), (492, 654), (492, 744), (108, 744)], fill="white", sw=3.6))
    # Carved rock recessed facade wall!
    s.append(rect(128, 186, 344, 468, fill="white", sw=3.8))
    # UPPER STORY: Iconic broken classical pediment flanking the central circular Tholos urn!
    s.append(poly([(136, 244), (218, 206), (218, 256), (136, 256)], fill="white", sw=3.6))
    s.append(poly([(464, 244), (382, 206), (382, 256), (464, 256)], fill="white", sw=3.6))
    for ux in (164, 204, 396, 436):
        s.append(rect(ux - 10, 256, 20, 124, fill="white", sw=3.0))
    # Central iconic Tholos rotunda & conical roof + Treasury Urn!
    s.append(rect(262, 256, 76, 124, fill="white", sw=3.6))
    s.append(poly([(252, 256), (300, 198), (348, 256)], fill="white", sw=3.8))
    s.append(oval(300, 182, 16, 20, fill="white", sw=3.2))
    # Grand horizontal entablature frieze & central triangular pediment!
    s.append(rect(128, 380, 344, 36, fill="white", sw=4.0))
    s.append(poly([(204, 416), (300, 356), (396, 416)], fill="white", sw=3.8))
    # LOWER STORY: Six tall Nabataean Corinthian columns & dark rectangular treasury portal!
    for cx in (154, 208, 258, 342, 392, 446):
        s.append(rect(cx - 12, 416, 24, 238, fill="white", sw=3.4))
    s.append(rect(276, 514, 48, 140, fill="white", sw=3.8))
    return s


def draw_25_athens_parthenon_acropolis():
    """Classical Athens Parthenon marble temple crowning the rocky Acropolis hill with 8 fluted Doric columns."""
    s = page_frame("double")
    _sun_with_rays(s, 456, 138, r=36, rays=10)
    cloud_puff(s, 148, 146, 118, 40, sw=2.4)
    # Massive rocky Acropolis limestone cliff plateau!
    s.append(poly([(50, 566), (112, 514), (488, 514), (550, 566), (550, 744), (50, 744)], fill="white", sw=4.0))
    # Craggy cliff lines & Mediterranean olive/cypress trees at base
    s.append(line(124, 536, 148, 666, sw=2.4))
    s.append(line(476, 536, 452, 666, sw=2.4))
    _cypress(s, 96, 712, h=96, rx=16)
    _cypress(s, 504, 712, h=96, rx=16)
    # Three-stepped Greek marble stylobate platform!
    s.append(rect(86, 496, 428, 20, fill="white", sw=3.4))
    s.append(rect(100, 478, 400, 20, fill="white", sw=3.4))
    s.append(rect(114, 460, 372, 20, fill="white", sw=3.4))
    # Eight iconic fluted Doric marble columns across the octastyle facade!
    for k in range(8):
        cx = 138 + k * 46.2
        s.append(rect(cx - 13, 304, 26, 156, fill="white", sw=3.4))
        s.append(rect(cx - 17, 294, 34, 12, fill="white", sw=2.8))
        s.append(line(cx, 310, cx, 454, sw=1.8))
    # Classical Doric architrave, triglyph frieze & iconic triangular marble pediment!
    s.append(rect(108, 254, 384, 42, fill="white", sw=4.0))
    s.append(line(108, 274, 492, 274, sw=2.2))
    for tx in range(132, 476, 46):
        s.append(rect(tx - 8, 258, 16, 14, fill="white", sw=2.0))
    # Sculpted triangular Acropolis pediment roof!
    s.append(poly([(94, 254), (300, 166), (506, 254)], fill="white", sw=4.2))
    s.append(poly([(144, 244), (300, 184), (456, 244)], fill="white", sw=2.8))
    # Decorative classical sun-emblem in center of tympanum
    s.append(oval(300, 222, 16, 16, fill="white", sw=2.4))
    return s


PART_1A_ITEMS = [
    ("Eiffel Tower of Paris", "European Icons", draw_01_eiffel_tower_of_paris),
    ("Leaning Tower of Pisa", "European Icons", draw_02_leaning_tower_of_pisa),
    ("Roman Colosseum Arena", "European Icons", draw_03_roman_colosseum_arena),
    ("Big Ben Clock Tower", "European Icons", draw_04_big_ben_clock_tower),
    ("Brandenburg Triumph Gate", "European Icons", draw_05_brandenburg_triumph_gate),
    ("Santorini Blue Dome Chapel", "European Icons", draw_06_santorini_blue_dome_chapel),
    ("Neuschwanstein Fairy Castle", "European Icons", draw_07_neuschwanstein_fairy_castle),
    ("Sagrada Familia Spires", "European Icons", draw_08_barcelona_sagrada_familia),
    ("Stonehenge Sunrise Stones", "European Icons", draw_09_stonehenge_sunrise_stones),
    ("Dutch Canal Windmill", "European Icons", draw_10_dutch_canal_windmill),
    ("Taj Mahal Reflection Palace", "Asian Wonders", draw_11_taj_mahal_reflection_palace),
    ("Great Wall Ridge Watchtower", "Asian Wonders", draw_12_great_wall_ridge_watchtower),
    ("Mount Fuji & Lake Torii Gate", "Asian Wonders", draw_13_mount_fuji_and_torii_gate),
    ("Kyoto Five-Story Pagoda", "Asian Wonders", draw_14_kyoto_five_story_pagoda),
    ("Angkor Wat Lotus Towers", "Asian Wonders", draw_15_angkor_wat_lotus_towers),
    ("Kinkaku-ji Golden Pavilion", "Asian Wonders", draw_16_golden_pavilion_shrine),
    ("Jaipur Hawa Mahal Palace", "Asian Wonders", draw_17_jaipur_hawa_mahal_palace),
    ("Petronas Twin Skybridge", "Asian Wonders", draw_18_petronas_twin_skybridge),
    ("Beijing Temple of Heaven", "Asian Wonders", draw_19_temple_of_heaven_rotunda),
    ("Mumbai Gateway of India", "Asian Wonders", draw_20_gateway_of_india_harbor),
    ("Great Pyramids & Sphinx of Giza", "Ancient Civilizations", draw_21_great_pyramids_and_sphinx_of_giza),
    ("Chichen Itza El Castillo", "Ancient Civilizations", draw_22_chichen_itza_step_pyramid),
    ("Machu Picchu Cloud Citadel", "Ancient Civilizations", draw_23_machu_picchu_mountain_citadel),
    ("Petra Rose Rock Treasury", "Ancient Civilizations", draw_24_petra_rose_rock_treasury),
    ("Athens Parthenon Acropolis", "Ancient Civilizations", draw_25_athens_parthenon_acropolis),
]

assert len(PART_1A_ITEMS) == 25
