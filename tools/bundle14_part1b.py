#!/usr/bin/env python3
"""
Medium Bundle 14: Botanical Gardens & Floral Art — Part 1B (Drawings 26-50)
Categories:
  26-30: Tropical & Exotic (second 5)
  31-40: Spring Bulbs & Blossoms
  41-50: Succulents & Terrariums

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
    star_pts,
)
from bundle14_part1a import _bow, _butterfly, _clamp_pt, _leaf, arc, cloud_scroll, page_frame


def _tulip_cup(s, cx, cy, w=54, h=72, tilt=0.0, sw=3.2):
    """Sculpted Dutch tulip cup bloom with 3 overlapping petals."""
    rad = math.radians(tilt)
    ca, sa = math.cos(rad), math.sin(rad)

    def pt(dx, dy):
        return _clamp_pt(cx + dx * ca - dy * sa, cy + dx * sa + dy * ca)

    # Back center petal
    s.append(rot_oval(*pt(0, -h * 0.08), w * 0.38, h * 0.56, tilt, fill="white", sw=sw))
    # Left & right front cradling petals
    s.append(rot_oval(*pt(-w * 0.28, 0), w * 0.34, h * 0.52, tilt - 14, fill="white", sw=sw))
    s.append(rot_oval(*pt(w * 0.28, 0), w * 0.34, h * 0.52, tilt + 14, fill="white", sw=sw))
    # Subtle center petal highlight rib
    s.append(line(*pt(0, -h * 0.45), *pt(0, h * 0.30), sw=1.8))


def _sakura_blossom(s, cx, cy, r=36, sw=2.6):
    """5-petal notched Japanese cherry blossom with delicate stamen rays."""
    for i in range(5):
        ang = math.radians(i * 72 - 90)
        px = cx + math.cos(ang) * r * 0.56
        py = cy + math.sin(ang) * r * 0.56
        s.append(rot_oval(px, py, r * 0.46, r * 0.38, i * 72 - 90, fill="white", sw=sw))
    s.append(oval(cx, cy, r * 0.22, r * 0.22, fill="white", sw=sw))
    for k in range(5):
        a = math.radians(k * 72 - 54)
        s.append(line(cx, cy, cx + math.cos(a) * r * 0.36, cy + math.sin(a) * r * 0.36, sw=1.5))


def _echeveria_rosette(s, cx, cy, r=74, layers=3, sw=2.8):
    """Geometric concentric echeveria succulent rosette."""
    counts = [10, 8, 6][:layers]
    for li, cnt in enumerate(counts):
        dist = r * (0.64 - li * 0.20)
        pw = r * (0.42 - li * 0.10)
        ph = r * (0.28 - li * 0.06)
        off = li * (180.0 / cnt)
        for i in range(cnt):
            ang = i * (360.0 / cnt) + off
            rad = math.radians(ang)
            s.append(rot_oval(cx + math.cos(rad) * dist, cy + math.sin(rad) * dist, pw, ph, ang, fill="white", sw=sw - li * 0.2))
    s.append(oval(cx, cy, r * 0.18, r * 0.18, fill="white", sw=2.4))


# ===========================================================================
# CATEGORY 3: TROPICAL & EXOTIC (26 - 30, Part 1B)
# ===========================================================================

def draw_26_water_lily_and_butterfly():
    """Top-down mosaic lily pond view with notched floating pads, star water lily & swallowtail."""
    s = page_frame("floral")
    # Rippling circular pond water lines
    s.append(oval(300, 412, 234, 294, fill="white", sw=2.2))
    s.append(oval(300, 412, 198, 250, fill="white", sw=1.8))
    # Four large top-down notched lily pads framing corners
    pads = [
        (164, 248, 86, 40), (436, 266, 78, 210),
        (172, 578, 92, -35), (434, 566, 84, 145)
    ]
    for px, py, pr, notch_deg in pads:
        s.append(oval(px, py, pr, pr, fill="white", sw=3.4))
        rad1 = math.radians(notch_deg - 16)
        rad2 = math.radians(notch_deg + 16)
        s.append(poly([(px, py), (px + math.cos(rad1) * (pr + 4), py + math.sin(rad1) * (pr + 4)),
                       (px + math.cos(rad2) * (pr + 4), py + math.sin(rad2) * (pr + 4))], fill="white", sw=2.6))
        for v in range(6):
            va = math.radians(notch_deg + 55 + v * 48)
            s.append(line(px, py, px + math.cos(va) * pr * 0.80, py + math.sin(va) * pr * 0.80, sw=1.6))
    # Central Multi-Tier Star Water Lily
    cx, cy = 300, 412
    for layer, cnt, dist, pw, ph, off in (
        (0, 12, 86, 54, 22, 0),
        (1, 10, 62, 42, 18, 18),
        (2, 8, 38, 28, 13, 22),
    ):
        for i in range(cnt):
            ang = i * (360.0 / cnt) + off
            rad = math.radians(ang)
            s.append(rot_oval(cx + math.cos(rad) * dist, cy + math.sin(rad) * dist, pw, ph, ang, fill="white", sw=2.8 - layer * 0.2))
    s.append(oval(cx, cy, 26, 26, fill="white", sw=2.8))
    for i in range(8):
        a = math.radians(i * 45)
        s.append(oval(cx + math.cos(a) * 14, cy + math.sin(a) * 14, 4, 4, fill="white", sw=1.6))
    # Swallowtail butterfly resting on upper-right pad
    _butterfly(s, 424, 214, scale=1.18, tilt=28, sw=2.8)
    # Floating water bubbles
    for bx, by, br in ((296, 132, 10), (324, 152, 7), (296, 684, 11), (266, 666, 7)):
        s.append(oval(bx, by, br, br, fill="white", sw=2.0))
    return s


def draw_27_jungle_crown_bloom():
    """Dramatic Bird-of-Paradise exotic crane blooms rising from pleated tropical banana leaves."""
    s = page_frame("floral")
    # Decorative earthen garden urn at bottom
    s.append(poly([(196, 616), (404, 616), (376, 730), (224, 730)], fill="white", sw=3.8))
    s.append(rrect(182, 594, 236, 26, 10, fill="white", sw=3.4))
    # Pleated wide tropical banana leaves fanning left and right
    for lx, ly, rx, ry, ang in ((144, 468, 114, 44, -126), (456, 468, 114, 44, -54), (168, 560, 96, 36, -158), (432, 560, 96, 36, -22)):
        _leaf(s, lx, ly, rx, ry, ang, sw=3.2)
    # Three tall Bird-of-Paradise reed stalks
    s.append(ribbon([(264, 594), (242, 434), (226, 312)], [10, 9, 8], fill="white", sw=3.4))
    s.append(ribbon([(300, 594), (304, 386), (300, 216)], [12, 10, 9], fill="white", sw=3.6))
    s.append(ribbon([(336, 594), (358, 448), (378, 336)], [10, 9, 8], fill="white", sw=3.4))

    def _bird_of_paradise(bx, by, flip=1, sc=1.0):
        # Boat-shaped beak spathe
        s.append(poly([
            (bx - 16 * flip * sc, by + 22 * sc),
            (bx + 112 * flip * sc, by - 16 * sc),
            (bx + 42 * flip * sc, by + 34 * sc),
            (bx - 12 * flip * sc, by + 40 * sc)
        ], fill="white", sw=3.4))
        # Flame-like vertical crown petals bursting upward from spathe
        for dx, dy, ang, pw, ph in (
            (18, -56, -78, 54, 15),
            (40, -64, -60, 56, 15),
            (62, -52, -40, 48, 14),
            (78, -28, -18, 42, 12),
        ):
            px = bx + dx * flip * sc
            py = by + dy * sc
            rot_a = ang if flip == 1 else (180 - ang)
            s.append(rot_oval(px, py, pw * sc, ph * sc, rot_a, fill="white", sw=2.8))

    _bird_of_paradise(296, 206, flip=1, sc=1.18)
    _bird_of_paradise(236, 304, flip=-1, sc=0.95)
    _bird_of_paradise(372, 326, flip=1, sc=0.92)
    return s


def draw_28_twin_orchid_spray():
    """Hanging slatted cedar orchid basket suspended by chains with aerial roots & cascading sprays."""
    s = page_frame("floral")
    # Ceiling hook & twin suspension chains
    s.append(oval(300, 74, 16, 16, fill="white", sw=3.4))
    s.append(line(300, 90, 174, 294, sw=3.0))
    s.append(line(300, 90, 426, 294, sw=3.0))
    for k in range(5):
        t = 0.22 + k * 0.16
        s.append(oval(300 + (174 - 300) * t, 90 + (294 - 90) * t, 7, 10, fill="white", sw=2.2))
        s.append(oval(300 + (426 - 300) * t, 90 + (294 - 90) * t, 7, 10, fill="white", sw=2.2))
    # Hanging cedar slatted wooden basket
    for sy in (294, 330, 366, 402):
        w = 276 - (sy - 294) * 0.42
        s.append(rrect(300 - w * 0.5, sy, w, 24, 6, fill="white", sw=3.4))
    # Vertical wooden corner posts on basket
    s.append(rrect(188, 290, 18, 140, 5, fill="white", sw=3.0))
    s.append(rrect(394, 290, 18, 140, 5, fill="white", sw=3.0))
    # Twining silvery aerial orchid roots hanging gracefully below basket
    for rx, r_mid, r_end in ((232, 204, 224), (272, 260, 286), (326, 344, 314), (366, 394, 372)):
        s.extend(open_curve([(rx, 426), (r_mid, 540), (r_end, 678)], sw=3.2))
    # Lush leaves emerging from top of basket
    for lx, ly, ang in ((204, 260, -148), (256, 232, -112), (344, 232, -68), (396, 260, -32)):
        _leaf(s, lx, ly, 66, 22, ang, sw=2.8)
    # Cascading twin orchid flower sprays draping left & right below basket
    s.extend(open_curve([(214, 294), (138, 366), (112, 512), (144, 646)], sw=3.8))
    s.extend(open_curve([(386, 294), (462, 366), (488, 512), (456, 646)], sw=3.8))

    def _spray_orchid(cx, cy, r=42):
        for i in range(5):
            ang = math.radians(i * 72 - 90)
            s.append(rot_oval(cx + math.cos(ang) * r * 0.52, cy + math.sin(ang) * r * 0.52, r * 0.46, r * 0.30, i * 72 - 90, fill="white", sw=2.6))
        s.append(oval(cx, cy, r * 0.24, r * 0.28, fill="white", sw=2.6))

    for ox, oy, r in (
        (134, 386, 44), (112, 488, 44), (128, 590, 40), (168, 676, 34),
        (466, 386, 44), (488, 488, 44), (472, 590, 40), (432, 676, 34),
    ):
        _spray_orchid(ox, oy, r)
    return s


def draw_29_serene_lotus_reflection():
    """Twilight arched wooden garden bridge & crescent moon over lotus pond reflection."""
    s = page_frame("floral")
    # Crescent moon & sparkling twilight stars in sky
    s.append(crescent_moon_poly(456, 136, 44, sw=3.2))
    for sx, sy, sr in ((132, 118, 16), (224, 152, 12), (344, 108, 14), (168, 206, 11)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 4), fill="white", sw=2.2))
    # Traditional arched garden footbridge across middle horizon
    s.append(arc(300, 466, 232, 124, 185, 355, sw=4.2))
    s.append(arc(300, 496, 232, 124, 185, 355, sw=3.6))
    s.append(arc(300, 412, 232, 124, 188, 352, sw=3.4))
    for bx in (118, 178, 238, 300, 362, 422, 482):
        # Vertical handrail posts
        y_top = 412 - math.sqrt(max(0.0, 1.0 - ((bx - 300) / 232.0) ** 2)) * 124
        s.append(line(bx, y_top, bx, y_top + 64, sw=2.8))
        s.append(oval(bx, y_top - 6, 8, 8, fill="white", sw=2.4))
    # Stone garden lantern perched on left bank
    s.append(rrect(94, 488, 46, 18, 4, fill="white", sw=2.8))
    s.append(rrect(104, 434, 26, 54, 4, fill="white", sw=2.8))
    s.append(rrect(96, 386, 42, 48, 4, fill="white", sw=3.0))
    s.append(oval(117, 410, 10, 14, fill="white", sw=2.2))
    s.append(poly([(78, 388), (117, 352), (156, 388)], fill="white", sw=3.2))
    # Mirror pond horizon & horizontal reflection ripples
    s.append(line(48, 512, 552, 512, sw=3.2))
    for wy, ww in ((548, 210), (594, 174), (710, 140)):
        s.append(line(300 - ww, wy, 300 + ww, wy, sw=2.0))
    # Twin blooming lotuses & pads in foreground water
    s.append(oval(196, 654, 88, 34, fill="white", sw=3.2))
    s.append(oval(404, 654, 88, 34, fill="white", sw=3.2))
    for lx, ly, sc in ((196, 610, 1.0), (404, 610, 1.0)):
        for deg in (-64, -34, 0, 34, 64):
            rad = math.radians(deg - 90)
            s.append(rot_oval(lx + math.cos(rad) * 44 * sc, ly + math.sin(rad) * 44 * sc, 36 * sc, 20 * sc, deg - 90, fill="white", sw=2.8))
        s.append(oval(lx, ly + 8, 20 * sc, 12 * sc, fill="white", sw=2.6))
    # Center floating paper lantern on water
    s.append(rrect(274, 578, 52, 54, 8, fill="white", sw=3.2))
    s.append(oval(300, 606, 12, 16, fill="white", sw=2.2))
    s.append(oval(300, 636, 44, 12, fill="white", sw=2.8))
    return s


def draw_30_exotic_paradise_flower():
    """Cluster of pinwheel Plumeria (Frangipani) blossoms & curling vines on tropical driftwood."""
    s = page_frame("floral")
    # Sculpted curved tropical driftwood log sweeping diagonally across lower center
    s.append(poly([
        (68, 632), (174, 546), (318, 488), (476, 424), (536, 456),
        (518, 514), (376, 566), (222, 626), (110, 696), (62, 672)
    ], fill="white", sw=4.0))
    # Driftwood grain lines & knot
    s.extend(open_curve([(110, 646), (254, 570), (488, 466)], sw=2.2))
    s.append(oval(236, 588, 22, 12, fill="white", sw=2.2))
    # Glossy long plumeria leaves fanning out behind
    for lx, ly, ang in ((132, 412, -138), (206, 260, -112), (382, 224, -62), (472, 316, -28), (456, 616, 28), (294, 666, 76)):
        _leaf(s, lx, ly, 78, 26, ang, sw=3.0)

    def _plumeria(cx, cy, r=64, twist=0):
        # Iconic 5-petal overlapping pinwheel frangipani bloom
        for i in range(5):
            ang = i * 72 + twist
            rad = math.radians(ang)
            px = cx + math.cos(rad) * r * 0.56
            py = cy + math.sin(rad) * r * 0.56
            s.append(rot_oval(px, py, r * 0.56, r * 0.34, ang + 14, fill="white", sw=3.2))
            # Center petal fold line
            s.append(line(cx + math.cos(rad) * r * 0.16, cy + math.sin(rad) * r * 0.16,
                          cx + math.cos(rad) * r * 0.72, cy + math.sin(rad) * r * 0.72, sw=1.8))
        s.append(oval(cx, cy, r * 0.18, r * 0.18, fill="white", sw=2.8))

    # Four lush Pinwheel Plumeria blooms
    _plumeria(236, 376, 76, twist=-15)
    _plumeria(386, 316, 72, twist=20)
    _plumeria(324, 480, 62, twist=5)
    _plumeria(158, 520, 52, twist=-35)
    # Curling tropical passionflower tendrils
    for tx, ty in ((164, 198), (454, 192), (376, 666)):
        s.append(arc(tx, ty, 32, 32, 0, 290, sw=2.4))
        s.append(arc(tx + 4, ty + 4, 16, 16, 20, 280, sw=2.0))
    return s


# ===========================================================================
# CATEGORY 4: SPRING BULBS & BLOSSOMS (31 - 40)
# ===========================================================================

def draw_31_dutch_tulip_vase_bouquet():
    """Classic bulbous Delft-style Dutch vase with banded medallions & 5 sculpted cup tulips."""
    s = page_frame("floral")
    s.append(line(56, 696, 544, 696, sw=3.4))
    # Classic bulbous Dutch ceramic vase
    s.append(poly([
        (228, 396), (372, 396), (350, 466), (414, 548), (398, 640),
        (356, 696), (244, 696), (202, 640), (186, 548), (250, 466)
    ], fill="white", sw=4.0))
    s.append(rrect(214, 380, 172, 22, 8, fill="white", sw=3.6))
    # Delft ornamental bands & central diamond windmill tile
    s.append(line(200, 514, 400, 514, sw=2.4))
    s.append(line(206, 640, 394, 640, sw=2.4))
    s.append(poly([(300, 526), (358, 578), (300, 630), (242, 578)], fill="white", sw=3.0))
    s.append(oval(300, 578, 22, 22, fill="white", sw=2.4))
    # Sweeping sword-like tulip ribbon leaves
    for lx, ly, ang in ((144, 336, -130), (456, 336, -50), (182, 412, -158), (418, 412, -22)):
        _leaf(s, lx, ly, 88, 22, ang, sw=3.0)
    # 5 Tulip stems
    for sx1, sx2, sy2 in ((250, 158, 260), (276, 232, 186), (300, 300, 152), (324, 368, 186), (350, 442, 260)):
        s.append(ribbon([(sx1, 380), ((sx1 + sx2) * 0.5, (380 + sy2) * 0.5), (sx2, sy2)], [8, 7, 6], fill="white", sw=3.0))
    # 5 Sculpted Dutch Tulips
    _tulip_cup(s, 300, 144, w=66, h=86, tilt=0, sw=3.4)
    _tulip_cup(s, 226, 184, w=60, h=78, tilt=-16, sw=3.2)
    _tulip_cup(s, 374, 184, w=60, h=78, tilt=16, sw=3.2)
    _tulip_cup(s, 152, 256, w=56, h=72, tilt=-30, sw=3.0)
    _tulip_cup(s, 448, 256, w=56, h=72, tilt=30, sw=3.0)
    return s


def draw_32_cherry_blossom_branch():
    """Asymmetrical diagonal gnarled Japanese sakura bough sweeping across canvas with drifting petals."""
    s = page_frame("floral")
    # Large serene sun/moon disk behind the sakura branch
    s.append(oval(324, 336, 154, 154, fill="white", sw=2.8))
    # Gnarled diagonal cherry tree bough from bottom-left to upper-right
    s.append(ribbon([(66, 650), (174, 546), (312, 434), (424, 326), (528, 214)], [22, 18, 14, 10, 6], fill="white", sw=3.8))
    # Secondary upper-left fork & lower-right twig
    s.append(ribbon([(254, 480), (192, 360), (124, 240)], [11, 8, 5], fill="white", sw=3.2))
    s.append(ribbon([(344, 404), (434, 456), (512, 512)], [10, 7, 4], fill="white", sw=3.0))
    # Delicate serrated cherry leaves
    for lx, ly, ang in ((144, 536, -152), (242, 546, 56), (112, 312, -162), (256, 336, -42), (446, 376, 18), (476, 558, 48)):
        _leaf(s, lx, ly, 42, 17, ang, sw=2.4)
    # Clusters of 5-petal Sakura Cherry Blossoms
    for bx, by, br in (
        (132, 232, 44), (194, 326, 48), (274, 412, 52), (356, 366, 54),
        (434, 294, 48), (504, 206, 42), (442, 466, 46), (506, 526, 38),
        (164, 588, 44), (312, 250, 42),
    ):
        _sakura_blossom(s, bx, by, r=br, sw=2.6)
    # Floating drifting cherry petals falling in breeze
    for px, py, ang in ((128, 412, -32), (256, 612, 24), (356, 578, -18), (414, 654, 42), (194, 686, -44), (312, 686, 15)):
        s.append(rot_oval(px, py, 16, 9, ang, fill="white", sw=2.2))
    return s


def draw_33_spring_tulip_garden():
    """Dutch windmill on a distant hill overlooking striped rows of blooming spring tulips."""
    s = page_frame("floral")
    # Rolling horizon & clouds
    s.append(cloud_scroll(134, 126, 108, 44, sw=2.6))
    s.append(cloud_scroll(464, 144, 114, 46, sw=2.6))
    s.extend(open_curve([(48, 376), (220, 326), (400, 356), (552, 316)], sw=3.2))
    # Classic Dutch Windmill centered on hill
    s.append(poly([(244, 344), (272, 164), (328, 164), (356, 344)], fill="white", sw=3.6))
    s.append(arc(300, 164, 30, 26, 180, 360, sw=3.4))
    s.append(rrect(286, 286, 28, 58, 12, fill="white", sw=2.8))
    s.append(oval(300, 232, 14, 14, fill="white", sw=2.6))
    # Four lattice windmill sails
    mx, my = 300, 174
    for deg in (42, 132, 222, 312):
        rad = math.radians(deg)
        x2 = mx + math.cos(rad) * 116
        y2 = my + math.sin(rad) * 116
        s.append(line(mx, my, x2, y2, sw=3.4))
        perp = rad + math.pi / 2
        px1, py1 = mx + math.cos(rad) * 30, my + math.sin(rad) * 30
        s.append(poly([
            (px1, py1), (x2, y2),
            (x2 + math.cos(perp) * 24, y2 + math.sin(perp) * 24),
            (px1 + math.cos(perp) * 20, py1 + math.sin(perp) * 20)
        ], fill="white", sw=2.4))
    s.append(oval(mx, my, 12, 12, fill="white", sw=3.0))
    # Cobblestone garden path curving down center of tulip fields
    s.append(poly([(232, 742), (278, 344), (322, 344), (368, 742)], fill="white", sw=3.0))
    for py, pw in ((412, 26), (484, 36), (566, 48), (658, 60)):
        s.append(line(300 - pw, py, 300 + pw, py, sw=2.2))
    # Tulip field rows left & right
    row_tulips = [
        (110, 444, 36), (186, 444, 36), (414, 444, 36), (490, 444, 36),
        (98, 558, 46), (190, 558, 46), (410, 558, 46), (502, 558, 46),
        (106, 676, 56), (200, 676, 56), (400, 676, 56), (494, 676, 56),
    ]
    for tx, ty, tw in row_tulips:
        s.append(line(tx, ty + tw * 0.5, tx, ty + tw * 1.15, sw=2.6))
        _leaf(s, tx - tw * 0.35, ty + tw * 0.85, tw * 0.45, tw * 0.16, -135, sw=2.0, vein=False)
        _leaf(s, tx + tw * 0.35, ty + tw * 0.85, tw * 0.45, tw * 0.16, -45, sw=2.0, vein=False)
        _tulip_cup(s, tx, ty, w=tw, h=tw * 1.25, tilt=0, sw=2.6)
    return s


def draw_34_wisteria_hanging_blossoms():
    """Cascading grape-like clusters of wisteria draping from an arched timber trellis over stepping stones."""
    s = page_frame("floral")
    # Overhead wooden arched garden trellis frame
    s.append(rrect(64, 96, 472, 24, 6, fill="white", sw=3.6))
    s.append(rrect(80, 120, 440, 20, 5, fill="white", sw=3.2))
    s.append(rrect(76, 140, 32, 588, 6, fill="white", sw=3.6))
    s.append(rrect(492, 140, 32, 588, 6, fill="white", sw=3.6))
    # Ground & zen stepping stones
    s.append(line(48, 706, 552, 706, sw=3.2))
    for sx, sy, rx, ry in ((204, 690, 44, 14), (312, 666, 38, 12), (398, 696, 46, 15), (274, 728, 54, 15)):
        s.append(oval(sx, sy, rx, ry, fill="white", sw=2.6))
    # Wisteria compound leaves lining top beam
    for lx in range(120, 490, 62):
        _leaf(s, lx, 158, 36, 14, -145 if lx < 300 else -35, sw=2.4)

    def _wisteria_cluster(cx, top_y, length, max_w):
        # Tapered cascading raceme of overlapping sweet-pea-like blooms
        s.append(line(cx, top_y - 16, cx, top_y + length, sw=2.4))
        steps = max(5, int(length / 34))
        for i in range(steps):
            frac = i / float(steps)
            y = top_y + i * (length / steps)
            w = max_w * (1.0 - frac * 0.65)
            r = max(12, w * 0.42)
            if i % 2 == 0:
                s.append(oval(cx - w * 0.34, y, r, r * 0.88, fill="white", sw=2.4))
                s.append(oval(cx + w * 0.34, y, r, r * 0.88, fill="white", sw=2.4))
            else:
                s.append(oval(cx, y, r * 1.08, r * 0.92, fill="white", sw=2.4))
                if w > 24:
                    s.append(oval(cx - w * 0.56, y - 4, r * 0.78, r * 0.72, fill="white", sw=2.2))
                    s.append(oval(cx + w * 0.56, y - 4, r * 0.78, r * 0.72, fill="white", sw=2.2))

    # 7 Cascading Wisteria Curtains of varied lengths creating an archway
    _wisteria_cluster(142, 168, 356, 44)
    _wisteria_cluster(202, 168, 256, 38)
    _wisteria_cluster(264, 168, 178, 34)
    _wisteria_cluster(336, 168, 198, 36)
    _wisteria_cluster(398, 168, 276, 40)
    _wisteria_cluster(458, 168, 366, 44)
    # Small stone birdbath in peaceful distance beneath the arch
    s.append(oval(300, 560, 62, 18, fill="white", sw=3.0))
    s.append(poly([(284, 578), (316, 578), (324, 650), (276, 650)], fill="white", sw=3.0))
    s.append(rrect(260, 648, 80, 14, 5, fill="white", sw=2.8))
    return s


def draw_35_royal_tulip_trio():
    """Botanical cutaway study of 3 grand tulips showing sweeping leaves, roots & plump underground bulbs."""
    s = page_frame("floral")
    # Cutaway garden soil horizon line
    s.extend(open_curve([(48, 526), (174, 514), (300, 528), (426, 514), (552, 526)], sw=3.6))
    # Three plump underground teardrop tulip bulbs with delicate root tendrils
    for bx, by, br in ((168, 606, 44), (300, 616, 52), (432, 606, 44)):
        # Root tendrils below bulb
        for dx in (-26, -12, 0, 12, 26):
            s.extend(open_curve([(bx + dx * 0.4, by + br * 0.9), (bx + dx * 0.9, by + br + 36), (bx + dx * 1.1, by + br + 74)], sw=2.0))
        # Bulb body
        s.append(poly([
            (bx, by - br * 1.35), (bx + br * 0.72, by - br * 0.3), (bx + br * 0.96, by + br * 0.45),
            (bx + br * 0.56, by + br * 0.95), (bx - br * 0.56, by + br * 0.95),
            (bx - br * 0.96, by + br * 0.45), (bx - br * 0.72, by - br * 0.3)
        ], fill="white", sw=3.4))
        # Bulb papery skin stripes
        s.extend(open_curve([(bx - br * 0.42, by - br * 0.5), (bx - br * 0.52, by + br * 0.4), (bx - br * 0.25, by + br * 0.85)], sw=1.8))
        s.extend(open_curve([(bx + br * 0.42, by - br * 0.5), (bx + br * 0.52, by + br * 0.4), (bx + br * 0.25, by + br * 0.85)], sw=1.8))
    # Tall stems rising from bulbs
    s.append(ribbon([(168, 540), (156, 396), (160, 266)], [10, 9, 8], fill="white", sw=3.2))
    s.append(ribbon([(300, 540), (300, 356), (300, 186)], [12, 10, 9], fill="white", sw=3.4))
    s.append(ribbon([(432, 540), (444, 396), (440, 266)], [10, 9, 8], fill="white", sw=3.2))
    # Sweeping upright ribbon leaves
    for lx, ly, ang in ((108, 412, -112), (222, 434, -68), (244, 366, -116), (356, 366, -64), (378, 434, -112), (492, 412, -68)):
        _leaf(s, lx, ly, 92, 22, ang, sw=2.8)
    # Three Royal Tulip Heads
    _tulip_cup(s, 300, 174, w=88, h=112, tilt=0, sw=3.6)
    _tulip_cup(s, 158, 254, w=74, h=96, tilt=-14, sw=3.4)
    _tulip_cup(s, 442, 254, w=74, h=96, tilt=14, sw=3.4)
    # Little soil pebbles
    for px, py in ((96, 588), (236, 574), (366, 586), (506, 594)):
        s.append(oval(px, py, 10, 7, fill="white", sw=2.0))
    return s


def draw_36_apple_blossom_twig():
    """Curved rustic orchard branch bursting with 5-petal apple blossoms & a perched songbird."""
    s = page_frame("floral")
    # Curved orchard limb entering from left edge and sweeping right
    s.append(ribbon([(56, 488), (194, 444), (356, 466), (518, 404)], [20, 16, 14, 9], fill="white", sw=3.8))
    # Upward blossoming twigs
    s.append(ribbon([(174, 448), (154, 312), (178, 206)], [9, 7, 5], fill="white", sw=3.0))
    s.append(ribbon([(388, 456), (434, 326), (476, 224)], [9, 7, 5], fill="white", sw=3.0))
    # Cute perched spring songbird sitting right on the middle bough
    bx, by = 294, 392
    # Tail feathers
    s.append(poly([(bx - 42, by + 16), (bx - 96, by + 38), (bx - 84, by + 56), (bx - 32, by + 34)], fill="white", sw=3.0))
    # Plump bird body
    s.append(rot_oval(bx, by, 54, 38, -12, fill="white", sw=3.6))
    # Folded wing with feather lines
    s.append(rot_oval(bx - 6, by + 4, 34, 20, -10, fill="white", sw=2.8))
    # Head, eye & singing beak
    s.append(oval(bx + 42, by - 26, 28, 26, fill="white", sw=3.4))
    s.append(oval(bx + 50, by - 30, 5, 5, fill="black", sw=1.5))
    s.append(poly([(bx + 68, by - 30), (bx + 92, by - 22), (bx + 68, by - 16)], fill="white", sw=2.8))
    # Little perched legs grasping the twig
    s.append(line(bx - 4, by + 36, bx - 8, by + 64, sw=2.8))
    s.append(line(bx + 14, by + 34, bx + 12, by + 64, sw=2.8))
    # Crisp serrated orchard leaves
    for lx, ly, ang in ((118, 366, -158), (222, 294, -36), (412, 260, -142), (496, 316, -24), (168, 526, 132), (446, 504, 34)):
        _leaf(s, lx, ly, 44, 20, ang, sw=2.6)
    # Lush 5-petal Apple Blossom Clusters
    for cx, cy, r in (
        (178, 198, 48), (124, 286, 44), (214, 256, 38),
        (472, 214, 48), (424, 306, 46), (506, 396, 42),
        (132, 486, 42), (392, 506, 44),
    ):
        _sakura_blossom(s, cx, cy, r=r, sw=2.6)
    # Musical song notes floating above bird's beak
    for nx, ny in ((376, 296), (402, 248)):
        s.append(oval(nx, ny, 9, 7, fill="white", sw=2.2))
        s.append(line(nx + 8, ny, nx + 8, ny - 26, sw=2.2))
        s.append(line(nx + 8, ny - 26, nx + 20, ny - 20, sw=2.2))
    # Gentle orchard fence below
    s.append(line(48, 686, 552, 686, sw=3.0))
    return s


def draw_37_tulips_in_striped_vase():
    """Tall chevron-striped cylinder vase sitting on a bright windowsill framed by curtains."""
    s = page_frame("floral")
    # Window frame & panes behind vase
    s.append(rrect(74, 86, 452, 546, 12, fill="white", sw=3.6))
    s.append(line(300, 86, 300, 632, sw=2.8))
    s.append(line(74, 358, 526, 358, sw=2.8))
    # Draping side window curtains (left & right)
    s.append(poly([(74, 86), (178, 86), (144, 336), (112, 434), (154, 632), (74, 632)], fill="white", sw=3.4))
    s.append(poly([(526, 86), (422, 86), (456, 336), (488, 434), (446, 632), (526, 632)], fill="white", sw=3.4))
    # Curtain tiebacks
    s.append(rrect(74, 422, 54, 18, 6, fill="white", sw=2.8))
    s.append(rrect(472, 422, 54, 18, 6, fill="white", sw=2.8))
    # Thick wooden windowsill
    s.append(rrect(54, 632, 492, 44, 8, fill="white", sw=3.8))
    # Tall straight-sided cylinder vase with bold chevron stripes
    s.append(rrect(224, 396, 152, 236, 14, fill="white", sw=4.0))
    for cy in (436, 488, 540, 592):
        s.extend(open_curve([(228, cy), (264, cy - 18), (300, cy), (336, cy - 18), (372, cy)], sw=2.6))
    # Leaves & 4 tall spring tulips emerging from cylinder vase
    for lx, ly, ang in ((186, 336, -132), (414, 336, -48), (218, 384, -154), (382, 384, -26)):
        _leaf(s, lx, ly, 76, 20, ang, sw=2.8)
    for sx1, sx2, sy2 in ((256, 214, 240), (284, 274, 174), (316, 336, 182), (344, 388, 250)):
        s.append(line(sx1, 396, sx2, sy2, sw=3.4))
    _tulip_cup(s, 272, 166, w=58, h=76, tilt=-8, sw=3.2)
    _tulip_cup(s, 338, 174, w=58, h=76, tilt=10, sw=3.2)
    _tulip_cup(s, 210, 236, w=52, h=68, tilt=-22, sw=3.0)
    _tulip_cup(s, 392, 244, w=52, h=68, tilt=22, sw=3.0)
    return s


def draw_38_magnolia_spring_branch():
    """Stately thick forked magnolia limb holding large sculpted goblet-shaped magnolia cups & velvety buds."""
    s = page_frame("floral")
    # Bold forked sculptural woody magnolia branch sweeping up-right from bottom-left
    s.append(ribbon([(72, 706), (186, 588), (312, 488), (434, 366), (512, 232)], [28, 22, 18, 13, 8], fill="white", sw=4.0))
    s.append(ribbon([(254, 536), (174, 412), (144, 260)], [16, 12, 8], fill="white", sw=3.4))
    s.append(ribbon([(344, 456), (434, 488), (504, 536)], [14, 10, 6], fill="white", sw=3.2))

    def _magnolia_goblet(cx, cy, r=68, tilt=0):
        rad = math.radians(tilt)
        ca, sa = math.cos(rad), math.sin(rad)

        def p(dx, dy):
            return _clamp_pt(cx + dx * ca - dy * sa, cy + dx * sa + dy * ca)

        # Back 3 broad creamy spoon-shaped magnolia tepals
        s.append(rot_oval(*p(0, -r * 0.24), r * 0.38, r * 0.72, tilt, fill="white", sw=3.4))
        s.append(rot_oval(*p(-r * 0.54, -r * 0.08), r * 0.36, r * 0.68, tilt - 34, fill="white", sw=3.4))
        s.append(rot_oval(*p(r * 0.54, -r * 0.08), r * 0.36, r * 0.68, tilt + 34, fill="white", sw=3.4))
        # Front 2 cradling spoon petals
        s.append(rot_oval(*p(-r * 0.28, r * 0.08), r * 0.34, r * 0.60, tilt - 16, fill="white", sw=3.4))
        s.append(rot_oval(*p(r * 0.28, r * 0.08), r * 0.34, r * 0.60, tilt + 16, fill="white", sw=3.4))
        # Center pistil cone peeking out
        s.append(rot_oval(*p(0, -r * 0.14), r * 0.14, r * 0.30, tilt, fill="white", sw=2.6))

    # 3 Hero Goblet Magnolia Blossoms
    _magnolia_goblet(156, 224, r=76, tilt=-14)
    _magnolia_goblet(356, 286, r=82, tilt=12)
    _magnolia_goblet(476, 480, r=62, tilt=36)
    # Two unopened velvety teardrop magnolia buds
    s.append(rot_oval(512, 204, 24, 48, 22, fill="white", sw=3.2))
    s.append(rot_oval(236, 412, 20, 42, -26, fill="white", sw=3.0))
    # Broad glossy magnolia leaves
    for lx, ly, ang in ((144, 650, 148), (274, 594, 46), (412, 608, 26)):
        _leaf(s, lx, ly, 68, 28, ang, sw=3.0)
    return s


def draw_39_garden_tulip_posy():
    """Woven wicker bicycle handlebar basket brimming with fresh spring tulips & ribbons."""
    s = page_frame("floral")
    # Bicycle curved handlebars & leather grips behind basket
    s.extend(open_curve([(86, 424), (168, 396), (300, 412), (432, 396), (514, 424)], sw=6.0))
    s.append(rrect(64, 412, 54, 24, 10, fill="white", sw=3.4))
    s.append(rrect(482, 412, 54, 24, 10, fill="white", sw=3.4))
    # Front bicycle fork & upper fender/wheel peeking below basket
    s.append(rrect(284, 604, 32, 128, 6, fill="white", sw=3.4))
    s.append(arc(300, 742, 118, 92, 185, 355, sw=4.0))
    s.append(arc(300, 742, 92, 68, 188, 352, sw=3.0))
    # Woven wicker front basket with criss-cross lattice & leather straps
    s.append(poly([(136, 386), (464, 386), (424, 616), (176, 616)], fill="white", sw=4.0))
    s.append(rrect(126, 366, 348, 28, 10, fill="white", sw=3.8))
    for wy in (436, 486, 536, 586):
        frac = (wy - 386) / 230.0
        s.append(line(136 + frac * 40, wy, 464 - frac * 40, wy, sw=2.4))
    for wx in (200, 250, 300, 350, 400):
        s.append(line(wx, 394, 300 + (wx - 300) * 0.78, 614, sw=2.2))
    # Buckle straps attaching basket to handlebars
    s.append(rrect(194, 360, 22, 62, 5, fill="white", sw=3.0))
    s.append(rrect(384, 360, 22, 62, 5, fill="white", sw=3.0))
    # Abundant tulips & ribbon leaves overflowing the bike basket
    for lx, ly, ang in ((132, 294, -148), (194, 206, -120), (406, 206, -60), (468, 294, -32)):
        _leaf(s, lx, ly, 68, 22, ang, sw=2.8)
    _tulip_cup(s, 300, 186, w=66, h=86, tilt=0, sw=3.2)
    _tulip_cup(s, 214, 232, w=62, h=80, tilt=-18, sw=3.2)
    _tulip_cup(s, 386, 232, w=62, h=80, tilt=18, sw=3.2)
    _tulip_cup(s, 152, 306, w=56, h=72, tilt=-32, sw=3.0)
    _tulip_cup(s, 448, 306, w=56, h=72, tilt=32, sw=3.0)
    _tulip_cup(s, 254, 306, w=58, h=74, tilt=-8, sw=3.0)
    _tulip_cup(s, 346, 306, w=58, h=74, tilt=8, sw=3.0)
    # Cheerful ribbon bow tied to center of wicker basket
    _bow(s, 300, 466, w=118, h=38, sw=3.2)
    return s


def draw_40_sakura_butterfly_branch():
    """Circular Japanese wooden moon-window (marumado) framing a cherry blossom branch & twin butterflies."""
    s = page_frame("floral")
    # Decorative circular moon-window double ring frame
    cx, cy = 300, 400
    s.append(oval(cx, cy, 222, 222, fill="white", sw=4.2))
    s.append(oval(cx, cy, 198, 198, fill="white", sw=3.2))
    # Traditional Japanese shoji wooden lattice grid inside upper-left & lower-right corners of moon window
    for lx in (174, 236, 364, 426):
        h = math.sqrt(max(0.0, 196.0 ** 2 - (lx - cx) ** 2))
        s.append(line(lx, cy - h, lx, cy + h, sw=1.8))
    for ly in (274, 336, 464, 526):
        w = math.sqrt(max(0.0, 196.0 ** 2 - (ly - cy) ** 2))
        s.append(line(cx - w, ly, cx + w, ly, sw=1.8))
    # Graceful cherry blossom branch arching in from right edge across the moon window
    s.append(ribbon([(524, 316), (412, 366), (294, 424), (168, 466)], [18, 14, 10, 6], fill="white", sw=3.6))
    s.append(ribbon([(356, 392), (312, 312), (244, 248)], [10, 7, 5], fill="white", sw=3.0))
    # Cherry blossoms along branch
    for bx, by, r in ((244, 248, 42), (324, 326, 44), (424, 356, 46), (294, 434, 48), (186, 466, 44), (366, 466, 38)):
        _sakura_blossom(s, bx, by, r=r, sw=2.6)
    # Twin elegant butterflies dancing inside and above moon window
    _butterfly(s, 204, 336, scale=1.08, tilt=-24, sw=2.8)
    _butterfly(s, 376, 526, scale=0.96, tilt=22, sw=2.6)
    # Hanging silk tassel ornament beneath the moon window
    s.append(oval(300, 636, 14, 14, fill="white", sw=3.0))
    s.append(poly([(300, 650), (280, 728), (320, 728)], fill="white", sw=3.2))
    return s


# ===========================================================================
# CATEGORY 5: SUCCULENTS & TERRARIUMS (41 - 50)
# ===========================================================================

def draw_41_echeveria_rosette_pot():
    """Sculpted terracotta pot overflowing with a grand layered geometric echeveria rosette & side pups."""
    s = page_frame("floral")
    s.append(line(56, 696, 544, 696, sw=3.4))
    # Classic wide-rimmed terracotta clay pot with saucer
    s.append(poly([(164, 668), (436, 668), (418, 696), (182, 696)], fill="white", sw=3.6))
    s.append(poly([(148, 466), (452, 466), (404, 668), (196, 668)], fill="white", sw=4.0))
    s.append(rrect(132, 424, 336, 46, 12, fill="white", sw=3.8))
    # Decorative geometric diamond band around pot middle
    s.append(line(164, 526, 436, 526, sw=2.4))
    s.append(line(178, 594, 422, 594, sw=2.4))
    for dx in range(204, 405, 48):
        s.append(poly([(dx, 534), (dx + 22, 560), (dx, 586), (dx - 22, 560)], fill="white", sw=2.2))
    # Gravel mulch pebbles peeking along pot rim
    for px in range(166, 444, 34):
        s.append(oval(px, 418, 16, 10, fill="white", sw=2.2))
    # Two baby succulent pups tucked left & right
    _echeveria_rosette(s, 174, 366, r=52, layers=2, sw=2.6)
    _echeveria_rosette(s, 426, 366, r=52, layers=2, sw=2.6)
    # Grand Hero Echeveria Rosette crowning the center
    _echeveria_rosette(s, 300, 294, r=128, layers=3, sw=3.2)
    return s


def draw_42_hanging_glass_terrarium():
    """Teardrop hanging glass terrarium suspended by braided macrame cord with layered sand & mini cacti."""
    s = page_frame("floral")
    # Wooden ceiling ring & braided macrame suspension rope
    s.append(oval(300, 82, 22, 22, fill="white", sw=3.6))
    s.append(oval(300, 82, 11, 11, fill="white", sw=2.4))
    s.append(rrect(292, 104, 16, 108, 6, fill="white", sw=3.2))
    for ny in (126, 152, 178):
        s.append(line(292, ny, 308, ny + 10, sw=2.0))
    # Teardrop Glass Globe Terrarium
    s.append(poly([
        (300, 206), (364, 286), (434, 396), (454, 496), (432, 594),
        (372, 654), (300, 676), (228, 654), (168, 594), (146, 496),
        (166, 396), (236, 286)
    ], fill="white", sw=4.2))
    # Large oval open mouth cutout on front of glass globe
    s.append(oval(300, 446, 108, 126, fill="white", sw=3.0))
    # Layered desert sand, charcoal & pebble strata at bottom of globe
    s.extend(open_curve([(164, 578), (244, 566), (356, 584), (436, 572)], sw=2.8))
    s.extend(open_curve([(186, 616), (294, 626), (414, 612)], sw=2.4))
    for px, py in ((236, 636), (284, 646), (332, 644), (376, 634)):
        s.append(oval(px, py, 14, 9, fill="white", sw=2.2))
    # Mini Succulent Garden inside the glass teardrop
    _echeveria_rosette(s, 300, 504, r=58, layers=3, sw=2.6)
    # Mini ribbed cactus on left & jade stem on right
    s.append(rrect(206, 444, 38, 118, 18, fill="white", sw=3.0))
    s.append(line(225, 452, 225, 558, sw=2.0))
    s.append(oval(225, 434, 12, 10, fill="white", sw=2.2))
    s.append(line(376, 562, 388, 444, sw=3.0))
    for lx, ly, ang in ((362, 488, -145), (404, 482, -35), (366, 448, -135), (402, 444, -45)):
        _leaf(s, lx, ly, 24, 14, ang, sw=2.2, vein=False)
    # Hanging macrame tassel beneath globe
    s.append(oval(300, 686, 12, 12, fill="white", sw=2.8))
    s.append(poly([(300, 698), (282, 744), (318, 744)], fill="white", sw=2.8))
    return s


def draw_43_windowsill_cactus_trio():
    """Sunny arched cottage window with sill holding 3 distinct cacti: saguaro, prickly pear & barrel."""
    s = page_frame("floral")
    # Arched sunny window frame
    s.append(arc(300, 294, 214, 198, 180, 360, sw=4.0))
    s.append(line(86, 294, 86, 646, sw=4.0))
    s.append(line(514, 294, 514, 646, sw=4.0))
    # Window muntins & smiling sun outside
    s.append(line(86, 294, 514, 294, sw=2.8))
    s.append(line(300, 96, 300, 646, sw=2.8))
    s.append(oval(402, 198, 36, 36, fill="white", sw=2.8))
    for i in range(8):
        a = math.radians(i * 45)
        s.append(line(402 + math.cos(a) * 44, 198 + math.sin(a) * 44, 402 + math.cos(a) * 58, 198 + math.sin(a) * 58, sw=2.0))
    # Thick wooden windowsill
    s.append(rrect(58, 644, 484, 38, 8, fill="white", sw=3.8))
    # 1. LEFT: Tall Ribbed Saguaro Cactus in striped pot
    s.append(poly([(106, 526), (218, 526), (202, 644), (122, 644)], fill="white", sw=3.4))
    s.append(rrect(98, 510, 128, 18, 6, fill="white", sw=3.2))
    # Saguaro trunk & raised arms
    s.append(rrect(144, 304, 36, 208, 18, fill="white", sw=3.4))
    s.append(rrect(112, 366, 34, 24, 10, fill="white", sw=3.0))
    s.append(rrect(112, 336, 22, 54, 10, fill="white", sw=3.0))
    s.append(rrect(178, 396, 32, 22, 10, fill="white", sw=3.0))
    s.append(rrect(188, 356, 22, 62, 10, fill="white", sw=3.0))
    s.append(line(162, 314, 162, 506, sw=2.0))
    # 2. CENTER: Round Ribbed Flowering Barrel Cactus in scalloped pot
    s.append(poly([(244, 536), (356, 536), (340, 644), (260, 644)], fill="white", sw=3.4))
    s.append(rrect(236, 520, 128, 18, 6, fill="white", sw=3.2))
    s.append(oval(300, 456, 58, 66, fill="white", sw=3.6))
    for rx in (18, 38):
        s.append(arc(300, 456, rx, 64, -90, 90, sw=2.0))
        s.append(arc(300, 456, rx, 64, 90, 270, sw=2.0))
    _sakura_blossom(s, 300, 378, r=28, sw=2.4)
    # 3. RIGHT: Paddle Prickly Pear Cactus in polka-dot pot
    s.append(poly([(382, 526), (494, 526), (478, 644), (398, 644)], fill="white", sw=3.4))
    s.append(rrect(374, 510, 128, 18, 6, fill="white", sw=3.2))
    s.append(oval(438, 456, 36, 54, fill="white", sw=3.4))
    s.append(rot_oval(404, 386, 26, 40, -28, fill="white", sw=3.2))
    s.append(rot_oval(468, 376, 28, 44, 24, fill="white", sw=3.2))
    s.append(oval(476, 326, 12, 12, fill="white", sw=2.4))
    return s


def draw_44_desert_agave_rosette():
    """Bold architectural sunburst of sweeping sword-like desert agave leaves with canyon mesas behind."""
    s = page_frame("floral")
    # Desert sunset sky & layered red-rock canyon mesas
    s.append(oval(300, 232, 82, 82, fill="white", sw=3.0))
    s.append(poly([(48, 466), (112, 344), (218, 344), (266, 466)], fill="white", sw=3.0))
    s.append(poly([(344, 466), (392, 326), (488, 326), (552, 466)], fill="white", sw=3.0))
    # Rocky desert soil mound at bottom
    s.extend(open_curve([(48, 646), (194, 608), (396, 616), (552, 650)], sw=3.6))
    for rx, ry, rw in ((132, 686, 36), (268, 696, 46), (424, 688, 42)):
        s.append(oval(rx, ry, rw, 16, fill="white", sw=2.6))
    # Architectural Fan of 11 Sweeping Sword Agave Leaves radiating from base (300, 626)
    bx, by = 300, 626
    blade_specs = [
        (-82, 232, 26), (-64, 276, 28), (-44, 326, 30), (-22, 366, 32), (0, 396, 34),
        (22, 366, 32), (44, 326, 30), (64, 276, 28), (82, 232, 26),
    ]
    for deg, length, hw in blade_specs:
        rad = math.radians(deg - 90)
        perp = rad + math.pi / 2
        tx, ty = _clamp_pt(bx + math.cos(rad) * length, by + math.sin(rad) * length)
        mx, my = bx + math.cos(rad) * (length * 0.45), by + math.sin(rad) * (length * 0.45)
        s.append(poly([
            (bx - math.cos(perp) * hw * 0.65, by - math.sin(perp) * hw * 0.65),
            _clamp_pt(mx - math.cos(perp) * hw, my - math.sin(perp) * hw),
            (tx, ty),
            _clamp_pt(mx + math.cos(perp) * hw, my + math.sin(perp) * hw),
            (bx + math.cos(perp) * hw * 0.65, by + math.sin(perp) * hw * 0.65),
        ], fill="white", sw=3.2))
        s.append(line(bx, by, tx, ty, sw=1.8))
    # Front compact basal agave leaves
    for deg in (-54, -18, 18, 54):
        rad = math.radians(deg - 90)
        _leaf(s, bx + math.cos(rad) * 74, by + math.sin(rad) * 74, 66, 20, deg - 90, sw=2.8)
    return s


def draw_45_cactus_globe_terrarium():
    """Faceted geometric glass dodecahedron terrarium sitting on a table with bunny-ear cactus & jade."""
    s = page_frame("floral")
    s.append(line(54, 676, 546, 676, sw=3.4))
    # Outer faceted geometric glass terrarium silhouette (flat bottom)
    outer = [(186, 676), (86, 488), (144, 244), (300, 134), (456, 244), (514, 488), (414, 676)]
    s.append(poly(outer, fill="white", sw=4.2))
    # Geometric glass facet seams
    inner = [(214, 594), (154, 434), (218, 256), (382, 256), (446, 434), (386, 594)]
    s.append(poly(inner, fill="white", sw=2.4))
    s.append(line(300, 134, 218, 256, sw=2.6))
    s.append(line(300, 134, 382, 256, sw=2.6))
    s.append(line(144, 244, 218, 256, sw=2.6))
    s.append(line(456, 244, 382, 256, sw=2.6))
    s.append(line(86, 488, 154, 434, sw=2.6))
    s.append(line(514, 488, 446, 434, sw=2.6))
    s.append(line(186, 676, 214, 594, sw=2.6))
    s.append(line(414, 676, 386, 594, sw=2.6))
    # Layered terrarium soil & river stones
    s.extend(open_curve([(146, 578), (300, 560), (454, 578)], sw=3.0))
    for rx, ry, rw in ((224, 636, 22), (284, 646, 26), (348, 638, 24), (392, 626, 18)):
        s.append(oval(rx, ry, rw, 12, fill="white", sw=2.2))
    # Bunny-ear cactus inside left
    s.append(oval(236, 496, 34, 64, fill="white", sw=3.2))
    s.append(rot_oval(206, 404, 20, 42, -24, fill="white", sw=3.0))
    s.append(rot_oval(266, 404, 20, 42, 24, fill="white", sw=3.0))
    # Mini Echeveria in center
    _echeveria_rosette(s, 314, 514, r=48, layers=2, sw=2.6)
    # Tall ribbed torch cactus on right with bloom
    s.append(rrect(368, 376, 46, 186, 22, fill="white", sw=3.2))
    s.append(line(391, 386, 391, 558, sw=2.0))
    _sakura_blossom(s, 391, 360, r=24, sw=2.4)
    return s


def draw_46_sunny_ceramic_cacti():
    """Stepped 3-tier wooden plant stand displaying 5 patterned ceramic pots with varied cacti & pearls."""
    s = page_frame("floral")
    # 3-Tier A-Frame Wooden Ladder Plant Stand
    s.append(line(136, 168, 76, 728, sw=5.2))
    s.append(line(464, 168, 524, 728, sw=5.2))
    # Three horizontal wooden shelves
    s.append(rrect(120, 268, 360, 22, 6, fill="white", sw=3.6))
    s.append(rrect(98, 466, 404, 22, 6, fill="white", sw=3.6))
    s.append(rrect(74, 668, 452, 24, 6, fill="white", sw=3.6))

    # TOP SHELF (2 pots: Trailing String-of-Pearls + Small Round Cactus)
    s.append(poly([(164, 198), (248, 198), (236, 268), (176, 268)], fill="white", sw=3.2))
    # Trailing string of pearls cascading over top shelf
    for sx, sy_end in ((174, 344), (194, 376), (218, 356)):
        s.append(line(sx, 198, sx, sy_end, sw=2.0))
        for py in range(214, sy_end, 20):
            s.append(oval(sx, py, 8, 8, fill="white", sw=2.0))
    s.append(poly([(334, 198), (434, 198), (420, 268), (348, 268)], fill="white", sw=3.2))
    _echeveria_rosette(s, 384, 168, r=46, layers=2, sw=2.6)

    # MIDDLE SHELF (2 pots: Star Cactus + Tall Columnar Cactus)
    s.append(poly([(144, 386), (254, 386), (240, 466), (158, 466)], fill="white", sw=3.4))
    s.append(oval(199, 340, 44, 48, fill="white", sw=3.2))
    s.append(poly(star_pts(199, 340, 24, 12, 5), fill="white", sw=2.2))

    s.append(poly([(338, 386), (452, 386), (438, 466), (352, 466)], fill="white", sw=3.4))
    s.append(rrect(372, 298, 46, 90, 20, fill="white", sw=3.2))
    s.append(line(395, 306, 395, 384, sw=2.0))
    s.append(oval(395, 290, 12, 10, fill="white", sw=2.2))

    # BOTTOM SHELF (1 Grand Wide Planter with Lush Succulent Trio)
    s.append(poly([(154, 566), (446, 566), (420, 668), (180, 668)], fill="white", sw=3.8))
    for vx in range(210, 400, 44):
        s.append(oval(vx, 616, 12, 12, fill="white", sw=2.2))
    s.append(rrect(210, 496, 38, 72, 16, fill="white", sw=3.0))
    _echeveria_rosette(s, 300, 536, r=52, layers=2, sw=2.6)
    s.append(oval(388, 526, 34, 42, fill="white", sw=3.0))
    return s


def draw_47_blooming_succulent_bowl():
    """Wide shallow bonsai-style ceramic dish brimming with rosettes, burro's tail & star blooms."""
    s = page_frame("floral")
    s.append(line(56, 676, 544, 676, sw=3.4))
    # Shallow wide ceramic lotus-shaped dish with small feet
    s.append(rrect(178, 650, 34, 26, 6, fill="white", sw=3.4))
    s.append(rrect(388, 650, 34, 26, 6, fill="white", sw=3.4))
    s.append(poly([
        (86, 466), (514, 466), (478, 588), (412, 652), (188, 652), (122, 588)
    ], fill="white", sw=4.2))
    s.append(rrect(74, 444, 452, 26, 12, fill="white", sw=3.8))
    # Scalloped ceramic relief pattern on bowl side
    for sx in range(148, 464, 50):
        s.append(arc(sx, 536, 25, 22, 0, 180, sw=2.4))
    # Trailing Burro's Tail plump braided stems draping over left & right rim
    for bx, by_end, dir_x in ((124, 616, -1), (476, 616, 1)):
        for k in range(6):
            px = bx + dir_x * (k * 4)
            py = 466 + k * 24
            s.append(rot_oval(px - 10, py, 14, 9, -28, fill="white", sw=2.4))
            s.append(rot_oval(px + 10, py, 14, 9, 28, fill="white", sw=2.4))
    # Mound of Lush Hens-and-Chicks Rosettes
    _echeveria_rosette(s, 300, 356, r=92, layers=3, sw=3.0)
    _echeveria_rosette(s, 182, 404, r=62, layers=2, sw=2.8)
    _echeveria_rosette(s, 418, 404, r=62, layers=2, sw=2.8)
    # Arching succulent flower stalks crowned with star-shaped blooms
    s.extend(open_curve([(242, 306), (178, 214), (144, 158)], sw=3.2))
    s.extend(open_curve([(358, 306), (422, 214), (456, 158)], sw=3.2))
    s.extend(open_curve([(300, 276), (300, 198), (300, 144)], sw=3.2))
    for sx, sy in ((144, 152), (300, 138), (456, 152)):
        s.append(poly(star_pts(sx, sy, 32, 14, 5), fill="white", sw=2.8))
        s.append(oval(sx, sy, 10, 10, fill="white", sw=2.2))
    return s


def draw_48_botanical_orb_garden():
    """Vintage glass apothecary cloche bell jar on a turned wooden pedestal enclosing miniature succulent hill."""
    s = page_frame("floral")
    # Turned wooden pedestal base
    s.append(rrect(118, 636, 364, 34, 12, fill="white", sw=4.0))
    s.append(rrect(144, 670, 312, 26, 8, fill="white", sw=3.6))
    s.append(rrect(112, 696, 376, 30, 10, fill="white", sw=3.8))
    # Glass Cloche Bell Jar Dome with top finial knob
    s.append(oval(300, 114, 24, 22, fill="white", sw=3.6))
    s.append(rrect(288, 132, 24, 18, 6, fill="white", sw=3.0))
    s.append(arc(300, 344, 174, 196, 180, 360, sw=4.2))
    s.append(line(126, 344, 126, 636, sw=4.2))
    s.append(line(474, 344, 474, 636, sw=4.2))
    # Subtle glass highlight arcs
    s.append(arc(300, 344, 150, 172, 200, 250, sw=2.0))
    # Mossy fairy hill mound inside bell jar
    s.extend(open_curve([(132, 578), (224, 540), (376, 540), (468, 578)], sw=3.2))
    # Miniature botanical garden inside cloche: tall aloe, rosette, mini toadstools & fern fronds
    for lx, ly, ang in ((204, 444, -124), (244, 404, -104), (356, 404, -76), (396, 444, -56)):
        _leaf(s, lx, ly, 74, 18, ang, sw=2.6)
    _echeveria_rosette(s, 300, 488, r=70, layers=3, sw=2.8)
    # Two tiny woodland mushrooms tucked beside succulents
    for mx, my in ((182, 536), (418, 536)):
        s.append(rrect(mx - 8, my, 16, 36, 5, fill="white", sw=2.6))
        s.append(arc(mx, my + 4, 26, 22, 180, 360, sw=2.8))
        s.append(line(mx - 26, my + 4, mx + 26, my + 4, sw=2.6))
    # Hanging miniature fairy lights / star sparkles near top of dome
    for sx, sy in ((224, 260), (300, 224), (376, 260)):
        s.append(poly(star_pts(sx, sy, 16, 7, 4), fill="white", sw=2.0))
    return s


def draw_49_potted_desert_friends():
    """Playful trio of folk-art patterned pots (zig-zag, polka-dot, stripes) with flowering crown cacti."""
    s = page_frame("floral")
    # Radiant desert sun with decorative rays in top sky
    s.append(oval(300, 152, 48, 48, fill="white", sw=3.4))
    for i in range(12):
        a = math.radians(i * 30)
        s.append(line(300 + math.cos(a) * 58, 152 + math.sin(a) * 58, 300 + math.cos(a) * 86, 152 + math.sin(a) * 86, sw=2.6))
    # Table ledge
    s.append(rrect(54, 686, 492, 34, 8, fill="white", sw=3.6))

    # 1. Left Pot (Zig-Zag folk pattern) + Tall Twin-Arm Saguaro with flower crown
    s.append(poly([(82, 526), (206, 526), (190, 686), (98, 686)], fill="white", sw=3.6))
    s.append(rrect(74, 506, 140, 22, 8, fill="white", sw=3.4))
    s.extend(open_curve([(96, 588), (118, 560), (144, 588), (170, 560), (192, 588)], sw=2.4))
    s.extend(open_curve([(98, 636), (120, 608), (144, 636), (168, 608), (190, 636)], sw=2.4))
    s.append(rrect(122, 336, 44, 172, 22, fill="white", sw=3.4))
    s.append(rrect(94, 386, 28, 22, 10, fill="white", sw=3.0))
    s.append(rrect(94, 354, 20, 52, 10, fill="white", sw=3.0))
    _sakura_blossom(s, 144, 326, r=26, sw=2.4)

    # 2. Center Tall Pot (Polka-Dot pattern) + Plump Ribbed Crown Cactus
    s.append(poly([(232, 488), (368, 488), (350, 686), (250, 686)], fill="white", sw=3.8))
    s.append(rrect(222, 466, 156, 24, 8, fill="white", sw=3.6))
    for px, py in ((268, 546), (332, 546), (300, 588), (268, 636), (332, 636)):
        s.append(oval(px, py, 14, 14, fill="white", sw=2.4))
    s.append(oval(300, 396, 64, 72, fill="white", sw=3.8))
    for rx in (22, 44):
        s.append(arc(300, 396, rx, 70, -90, 90, sw=2.0))
        s.append(arc(300, 396, rx, 70, 90, 270, sw=2.0))
    _sakura_blossom(s, 270, 326, r=24, sw=2.2)
    _sakura_blossom(s, 300, 314, r=28, sw=2.4)
    _sakura_blossom(s, 330, 326, r=24, sw=2.2)

    # 3. Right Pot (Vertical Stripes pattern) + Stacking Heart-Shaped Prickly Pear
    s.append(poly([(394, 526), (518, 526), (502, 686), (410, 686)], fill="white", sw=3.6))
    s.append(rrect(386, 506, 140, 22, 8, fill="white", sw=3.4))
    for sx in (424, 456, 488):
        s.append(line(sx, 532, sx, 682, sw=2.4))
    s.append(oval(456, 456, 38, 52, fill="white", sw=3.4))
    s.append(rot_oval(426, 376, 26, 42, -26, fill="white", sw=3.2))
    s.append(rot_oval(486, 376, 26, 42, 26, fill="white", sw=3.2))
    _sakura_blossom(s, 488, 326, r=24, sw=2.4)
    return s


def draw_50_geometric_rosette_plant():
    """Mandala-like overhead botanical close-up of a Fibonacci spiral aloe rosette in a circular medallion."""
    s = page_frame("floral")
    cx, cy = 300, 400
    # Outer ornate circular medallion border
    s.append(oval(cx, cy, 244, 244, fill="white", sw=4.0))
    s.append(oval(cx, cy, 226, 226, fill="white", sw=2.4))
    # 4 Fibonacci spiral rings of pointed succulent petals (16 -> 12 -> 8 -> 6)
    rings = [
        (16, 162, 68, 28, 0),
        (12, 118, 56, 25, 15),
        (8, 76, 44, 22, 22),
        (6, 40, 28, 16, 30),
    ]
    for cnt, dist, pw, ph, off in rings:
        for i in range(cnt):
            ang = i * (360.0 / cnt) + off
            rad = math.radians(ang)
            px = cx + math.cos(rad) * dist
            py = cy + math.sin(rad) * dist
            s.append(rot_oval(px, py, pw, ph, ang, fill="white", sw=2.8))
            # Crisp central keel ridge on each succulent leaf
            s.append(line(cx + math.cos(rad) * (dist - pw * 0.4), cy + math.sin(rad) * (dist - pw * 0.4),
                          cx + math.cos(rad) * (dist + pw * 0.72), cy + math.sin(rad) * (dist + pw * 0.72), sw=1.6))
    # Tight geometric heart bud in center
    s.append(oval(cx, cy, 18, 18, fill="white", sw=2.8))
    s.append(oval(cx, cy, 8, 8, fill="white", sw=2.0))
    # Decorative botanical corner flourishes outside medallion
    for fx, fy, ang in ((102, 116, -135), (498, 116, -45), (102, 684, 135), (498, 684, 45)):
        _leaf(s, fx, fy, 46, 18, ang, sw=2.6)
    return s


PART_1B_ITEMS = [
    ("Water Lily & Butterfly", "Tropical & Exotic", draw_26_water_lily_and_butterfly),
    ("Jungle Crown Bloom", "Tropical & Exotic", draw_27_jungle_crown_bloom),
    ("Twin Orchid Spray", "Tropical & Exotic", draw_28_twin_orchid_spray),
    ("Serene Lotus Reflection", "Tropical & Exotic", draw_29_serene_lotus_reflection),
    ("Exotic Paradise Flower", "Tropical & Exotic", draw_30_exotic_paradise_flower),
    ("Dutch Tulip Vase Bouquet", "Spring Bulbs & Blossoms", draw_31_dutch_tulip_vase_bouquet),
    ("Cherry Blossom Branch", "Spring Bulbs & Blossoms", draw_32_cherry_blossom_branch),
    ("Spring Tulip Garden", "Spring Bulbs & Blossoms", draw_33_spring_tulip_garden),
    ("Wisteria Hanging Blossoms", "Spring Bulbs & Blossoms", draw_34_wisteria_hanging_blossoms),
    ("Royal Tulip Trio", "Spring Bulbs & Blossoms", draw_35_royal_tulip_trio),
    ("Apple Blossom Twig", "Spring Bulbs & Blossoms", draw_36_apple_blossom_twig),
    ("Tulips in Striped Vase", "Spring Bulbs & Blossoms", draw_37_tulips_in_striped_vase),
    ("Magnolia Spring Branch", "Spring Bulbs & Blossoms", draw_38_magnolia_spring_branch),
    ("Garden Tulip Posy", "Spring Bulbs & Blossoms", draw_39_garden_tulip_posy),
    ("Sakura Butterfly Branch", "Spring Bulbs & Blossoms", draw_40_sakura_butterfly_branch),
    ("Echeveria Rosette Pot", "Succulents & Terrariums", draw_41_echeveria_rosette_pot),
    ("Hanging Glass Terrarium", "Succulents & Terrariums", draw_42_hanging_glass_terrarium),
    ("Windowsill Cactus Trio", "Succulents & Terrariums", draw_43_windowsill_cactus_trio),
    ("Desert Agave Rosette", "Succulents & Terrariums", draw_44_desert_agave_rosette),
    ("Cactus Globe Terrarium", "Succulents & Terrariums", draw_45_cactus_globe_terrarium),
    ("Sunny Ceramic Cacti", "Succulents & Terrariums", draw_46_sunny_ceramic_cacti),
    ("Blooming Succulent Bowl", "Succulents & Terrariums", draw_47_blooming_succulent_bowl),
    ("Botanical Orb Garden", "Succulents & Terrariums", draw_48_botanical_orb_garden),
    ("Potted Desert Friends", "Succulents & Terrariums", draw_49_potted_desert_friends),
    ("Geometric Rosette Plant", "Succulents & Terrariums", draw_50_geometric_rosette_plant),
]
