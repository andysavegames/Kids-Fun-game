#!/usr/bin/env python3
"""
Medium Bundle 19: Classic Vehicles & Vintage Rides — Part 1A (Drawings 1-25)
Categories:
  1-10:  Vintage Roadsters
  11-20: Retro Campers & Vans
  21-25: Classic Beetles & City Cars (first 5)

Every drawing is hand-crafted with unique silhouette, angle, and clean flood-fill regions.
All non-frame shapes stay cleanly inside x=36..564, y=36..764.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
    arc,
    cloud_scroll,
    crescent_moon_poly,
    line,
    open_curve,
    oval,
    page_frame,
    poly,
    reg_poly,
    ribbon,
    rot_oval,
    rrect,
    smooth_poly,
    star_pts,
)


def _vintage_wheel(s, cx, cy, r=42, spokes=8, sw=3.6):
    """Classic whitewall wire-spoke wheel with hubcap."""
    s.append(oval(cx, cy, r, r, fill="white", sw=sw))
    s.append(oval(cx, cy, r * 0.72, r * 0.72, fill="white", sw=sw - 0.8))
    s.append(oval(cx, cy, r * 0.56, r * 0.56, fill="white", sw=2.2))
    for i in range(spokes):
        a = math.radians(i * (360.0 / spokes))
        s.append(line(cx + math.cos(a) * r * 0.24, cy + math.sin(a) * r * 0.24,
                      cx + math.cos(a) * r * 0.56, cy + math.sin(a) * r * 0.56, sw=1.8))
    s.append(oval(cx, cy, r * 0.24, r * 0.24, fill="white", sw=2.6))


def _daisy_flower(s, cx, cy, r=24, sw=2.4):
    """Cheerful 6-petal flower-power daisy."""
    for i in range(6):
        ang = math.radians(i * 60)
        s.append(oval(cx + math.cos(ang) * r * 0.62, cy + math.sin(ang) * r * 0.62, r * 0.36, r * 0.36, fill="white", sw=sw))
    s.append(oval(cx, cy, r * 0.34, r * 0.34, fill="white", sw=sw))


def _pine_tree(s, cx, base_y, w=68, h=140, sw=3.0):
    """Layered evergreen pine tree."""
    s.append(rrect(cx - w * 0.14, base_y - h * 0.22, w * 0.28, h * 0.22, 4, fill="white", sw=sw))
    for tier in range(3):
        ty = base_y - h * (0.20 + tier * 0.24)
        tw = w * (1.0 - tier * 0.22)
        th = h * 0.38
        s.append(poly([(cx - tw * 0.5, ty), (cx, ty - th), (cx + tw * 0.5, ty)], fill="white", sw=sw))


def _palm_tree(s, bx, by, tx, ty, sw=3.0):
    """Curved beach palm trunk & fanning fronds."""
    s.append(ribbon([(bx, by), ((bx + tx) * 0.5 - 14, (by + ty) * 0.5), (tx, ty)], [12, 9, 6], fill="white", sw=sw))
    for ang_deg in (-160, -125, -75, -35, 10, 145):
        rad = math.radians(ang_deg)
        fx = max(48, min(552, tx + math.cos(rad) * 58))
        fy = max(54, min(744, ty + math.sin(rad) * 44))
        s.append(rot_oval((tx + fx) * 0.5, (ty + fy) * 0.5, 32, 10, ang_deg, fill="white", sw=2.4))


def _road_strip(s, y=586, sw=3.4):
    """Crisp vintage asphalt road with dashed centerline."""
    s.append(line(48, y, 552, y, sw=sw))
    s.append(line(48, y + 62, 552, y + 62, sw=sw))
    for x in range(74, 514, 72):
        s.append(rrect(x, y + 26, 40, 10, 4, fill="white", sw=2.2))


# ===========================================================================
# CATEGORY 1: VINTAGE ROADSTERS (1 - 10)
# ===========================================================================

def draw_01_1932_grand_touring_roadster():
    s = []
    page_frame(s, "double")
    # Classic boulevard trees & sky clouds behind the 1932 roadster
    cloud_scroll(s, 156, 134, scale=0.92, sw=2.6)
    cloud_scroll(s, 434, 156, scale=0.84, sw=2.6)
    for tx in (118, 482):
        s.append(rrect(tx - 10, 356, 20, 146, 4, fill="white", sw=3.0))
        s.append(oval(tx, 324, 52, 48, fill="white", sw=3.2))
    _road_strip(s, y=566)
    # Spare tire mounted on rear tail
    s.append(oval(92, 492, 22, 46, fill="white", sw=3.4))
    # Main 1932 long-hood roadster chassis facing right!
    body = [
        (98, 496), (112, 434), (176, 424), (244, 444),
        (294, 412), (484, 416), (512, 456), (506, 516), (104, 516),
    ]
    s.append(poly(body, fill="white", sw=3.8))
    # Hood louvers & vertical radiator shell front
    for x in (344, 366, 388, 410, 432):
        s.append(line(x, 434, x, 486, sw=2.4))
    s.append(rrect(486, 418, 22, 86, 6, fill="white", sw=3.2))
    # Folded canvas convertible top behind seat + raked windshield + steering wheel!
    s.append(oval(152, 424, 34, 18, fill="white", sw=3.2))
    s.append(poly([(284, 414), (318, 344), (332, 348), (298, 416)], fill="white", sw=3.2))
    s.append(line(276, 424, 294, 392, sw=3.0))
    s.append(oval(276, 422, 16, 8, fill="white", sw=2.6))
    # Sweeping teardrop classic front & rear fenders + running board!
    s.append(smooth_poly([(106, 526), (138, 466), (218, 466), (264, 526), (344, 526), (396, 464), (486, 464), (528, 516), (504, 536), (118, 536)], fill="white", sw=3.6))
    # Bullet chrome headlamp & front bumper
    s.append(oval(504, 446, 20, 14, fill="white", sw=3.2))
    s.append(rrect(512, 512, 26, 16, 6, fill="white", sw=3.2))
    # Iconic big wire-spoke whitewall wheels!
    _vintage_wheel(s, 178, 526, r=48, spokes=8)
    _vintage_wheel(s, 444, 526, r=48, spokes=8)
    return s


def draw_02_chrome_grille_convertible():
    s = []
    page_frame(s, "arch")
    # Symmetrical BOLD FRONT-VIEW portrait of a 1930s Chrome Grille Convertible!
    # Art Deco fan sunburst behind car
    for i in range(11):
        a = math.radians(-165 + i * 15)
        s.append(line(300 + math.cos(a) * 144, 386 + math.sin(a) * 144,
                      300 + math.cos(a) * 234, 386 + math.sin(a) * 234, sw=2.2))
    # Road line
    s.append(line(52, 646, 548, 646, sw=3.6))
    # Left & right wide front tires visible under fenders
    s.append(rrect(94, 514, 72, 132, 18, fill="white", sw=3.8))
    s.append(rrect(434, 514, 72, 132, 18, fill="white", sw=3.8))
    # Split V-windshield & open convertible headrests
    s.append(poly([(166, 366), (194, 266), (406, 266), (434, 366)], fill="white", sw=3.8))
    s.append(poly([(184, 354), (206, 282), (294, 282), (294, 354)], fill="white", sw=2.8))
    s.append(poly([(306, 354), (306, 282), (394, 282), (416, 354)], fill="white", sw=2.8))
    # Sweeping bulbous front fenders left & right
    s.append(smooth_poly([(76, 536), (86, 412), (176, 386), (226, 486), (186, 556)], fill="white", sw=3.8))
    s.append(smooth_poly([(524, 536), (514, 412), (424, 386), (374, 486), (414, 556)], fill="white", sw=3.8))
    # Center sculpted hood & TALL VERTICAL CHROME WATERFALL RADIATOR GRILLE!
    s.append(smooth_poly([(218, 366), (382, 366), (366, 566), (234, 566)], fill="white", sw=4.0))
    s.append(rrect(246, 386, 108, 174, 26, fill="white", sw=3.6))
    for x in (266, 282, 300, 318, 334):
        s.append(line(x, 396, x, 552, sw=2.6))
    # Winged chrome hood ornament perched atop grille!
    s.append(poly([(264, 366), (300, 344), (336, 366), (300, 376)], fill="white", sw=3.0))
    # Big gleaming round chrome bullet headlights!
    for hx in (156, 444):
        s.append(oval(hx, 456, 44, 44, fill="white", sw=3.8))
        s.append(oval(hx, 456, 28, 28, fill="white", sw=2.8))
        s.append(oval(hx, 456, 11, 11, fill="white", sw=2.2))
    # Heavy curved chrome front bumper + vintage license plate!
    s.append(rrect(68, 556, 464, 32, 14, fill="white", sw=3.8))
    s.append(rrect(248, 594, 104, 42, 6, fill="white", sw=3.2))
    s.append(line(266, 615, 334, 615, sw=2.4))
    return s


def draw_03_countryside_sunday_roadster():
    s = []
    page_frame(s, "clean")
    # Rolling sunny countryside hills & wooden pasture fence!
    s.append(oval(146, 134, 48, 48, fill="white", sw=3.2))
    s.append(poly([(48, 466), (112, 386), (176, 326), (256, 362), (336, 396), (406, 344), (476, 314), (552, 466)], fill="white", sw=3.2))
    # Wooden country fence posts & rails along hillside
    s.append(line(52, 444, 548, 444, sw=2.6))
    s.append(line(52, 474, 548, 474, sw=2.6))
    for fx in range(74, 536, 68):
        s.append(rrect(fx - 6, 426, 12, 74, 3, fill="white", sw=2.6))
    _road_strip(s, y=584)
    # Vintage roadster cruising LEFT with a joyful fluttering driver's scarf streaming right!
    s.append(ribbon([(318, 412), (396, 396), (456, 424), (508, 396)], [12, 11, 10, 8], fill="white", sw=3.0))
    # Roadster chassis facing LEFT
    body = [
        (502, 514), (488, 454), (414, 444), (356, 466),
        (304, 434), (118, 438), (94, 476), (104, 534), (496, 534),
    ]
    s.append(poly(body, fill="white", sw=3.8))
    # Driver wearing retro goggles & cap!
    s.append(oval(316, 412, 26, 26, fill="white", sw=3.4))
    s.append(oval(304, 408, 11, 8, fill="white", sw=2.4))
    s.append(poly([(298, 436), (268, 368), (282, 366), (312, 436)], fill="white", sw=3.2))
    # Sweeping fenders & grille on left
    s.append(rrect(94, 442, 20, 80, 6, fill="white", sw=3.2))
    s.append(oval(96, 466, 18, 13, fill="white", sw=3.0))
    s.append(smooth_poly([(82, 534), (126, 484), (218, 484), (264, 544), (344, 544), (386, 484), (476, 484), (514, 534)], fill="white", sw=3.6))
    _vintage_wheel(s, 166, 544, r=46, spokes=8)
    _vintage_wheel(s, 434, 544, r=46, spokes=8)
    return s


def draw_04_classic_parade_convertible():
    s = []
    page_frame(s, "scroll")
    # Festive parade bunting flags strung across the top sky!
    s.extend(open_curve([(56, 134), (218, 186), (382, 186), (544, 134)], sw=3.0))
    for fx, fy in ((118, 158), (196, 178), (276, 186), (356, 184), (434, 172), (496, 152)):
        s.append(poly([(fx - 22, fy), (fx + 22, fy), (fx, fy + 48)], fill="white", sw=2.8))
    # Floating festive balloons tied to rear of parade convertible!
    for bx, by in ((118, 286), (174, 246), (226, 294)):
        s.append(line(bx, by + 36, 156, 434, sw=2.2))
        s.append(oval(bx, by, 28, 36, fill="white", sw=3.0))
    _road_strip(s, y=584)
    # Classic 1950s wide-fin Parade Convertible facing right!
    body = [
        (76, 476), (166, 474), (236, 486), (344, 486),
        (494, 476), (524, 514), (518, 554), (82, 554),
    ]
    s.append(poly(body, fill="white", sw=3.8))
    # Classic chrome tailfin & side lightning trim spear!
    s.append(poly([(82, 476), (68, 434), (166, 474)], fill="white", sw=3.4))
    s.append(poly([(104, 514), (484, 504), (484, 524), (104, 532)], fill="white", sw=2.6))
    # Giant festive floral parade wreath & ribbon on door panel!
    s.append(oval(304, 518, 32, 32, fill="white", sw=3.0))
    _daisy_flower(s, 304, 518, r=24, sw=2.2)
    # Raked panoramic windshield & folded soft-top boot
    s.append(poly([(334, 486), (366, 412), (386, 416), (356, 486)], fill="white", sw=3.2))
    s.append(rrect(154, 456, 72, 24, 10, fill="white", sw=3.0))
    _vintage_wheel(s, 174, 554, r=46, spokes=6)
    _vintage_wheel(s, 434, 554, r=46, spokes=6)
    return s


def draw_05_art_deco_coupe_cruiser():
    s = []
    page_frame(s, "corners")
    # Geometric Art Deco stepped skyscraper skyline in background!
    skyline = [
        (56, 524), (56, 266), (118, 266), (118, 196), (176, 196), (176, 336),
        (234, 336), (234, 134), (274, 134), (300, 86), (326, 134), (366, 134),
        (366, 326), (424, 326), (424, 214), (486, 214), (486, 296), (544, 296), (544, 524),
    ]
    s.append(poly(skyline, fill="white", sw=3.2))
    _road_strip(s, y=584)
    # Sleek teardrop-fastback 1937 ART DECO COUPE CRUISER!
    # Sweeping aerodynamic fastback roofline sloping all the way to the tail!
    coupe = [
        (74, 536), (104, 456), (196, 376), (318, 366),
        (414, 424), (506, 444), (528, 496), (518, 544), (82, 544),
    ]
    s.append(smooth_poly(coupe, fill="white", sw=4.0))
    # Teardrop side windows
    s.append(smooth_poly([(186, 434), (226, 392), (288, 390), (288, 434)], fill="white", sw=2.8))
    s.append(smooth_poly([(302, 434), (302, 390), (366, 396), (394, 434)], fill="white", sw=2.8))
    # Streamlined pontoon skirted fenders (classic Art Deco teardrop!)
    s.append(smooth_poly([(86, 544), (118, 476), (236, 476), (266, 544)], fill="white", sw=3.6))
    s.append(smooth_poly([(366, 544), (396, 474), (506, 474), (528, 544)], fill="white", sw=3.6))
    # Triple horizontal Art Deco speed whiskers along hood!
    for y in (454, 468, 482):
        s.append(line(412, y, 496, y, sw=2.4))
    _vintage_wheel(s, 174, 544, r=44, spokes=6)
    _vintage_wheel(s, 446, 544, r=44, spokes=6)
    return s


def draw_06_boulevard_ribbon_roadster():
    s = []
    page_frame(s, "double")
    # Classic European wrought-iron hanging streetlamps framing left & right!
    for lx, dir_x in ((84, 1), (516, -1)):
        s.append(rrect(lx - 8, 174, 16, 392, 5, fill="white", sw=3.2))
        s.append(arc(lx + dir_x * 36, 174, 36, 36, 180, 180, sw=3.0))
        s.append(poly([(lx + dir_x * 54, 174), (lx + dir_x * 86, 174), (lx + dir_x * 78, 224), (lx + dir_x * 62, 224)], fill="white", sw=2.8))
    _road_strip(s, y=566)
    # Elegant Boat-Tail Speedster with strapped vintage leather luggage trunk on rear rack!
    # Rear luggage rack & strapped suitcase
    s.append(rrect(74, 424, 64, 54, 8, fill="white", sw=3.4))
    s.append(line(92, 424, 92, 478, sw=2.6))
    s.append(line(120, 424, 120, 478, sw=2.6))
    # Pointed boat-tail roadster body
    body = [
        (126, 496), (144, 444), (246, 444), (318, 424),
        (486, 434), (518, 476), (506, 526), (126, 526),
    ]
    s.append(smooth_poly(body, fill="white", sw=3.8))
    # Sweeping side ribbon pinstripe accent
    s.extend(open_curve([(146, 486), (318, 466), (486, 486)], sw=2.8))
    # Dual racing windscreens & big side chrome exhaust pipes!
    s.append(poly([(284, 434), (314, 376), (326, 382), (298, 436)], fill="white", sw=3.2))
    s.append(ribbon([(376, 466), (318, 514), (236, 518)], [7, 7, 7], fill="white", sw=2.8))
    _vintage_wheel(s, 188, 526, r=46, spokes=8)
    _vintage_wheel(s, 438, 526, r=46, spokes=8)
    # Decorative moon & evening stars above boulevard
    s.append(crescent_moon_poly(300, 146, 42, sw=3.2))
    for sx, sy in ((214, 114), (386, 114)):
        s.append(poly(star_pts(sx, sy, 14, 6, 5), fill="white", sw=2.2))
    return s


def draw_07_heritage_wire_wheel_car():
    s = []
    page_frame(s, "arch")
    # Iconic 1915 Brass-Era Carriage Touring Car (Model-T inspired) with tall roof & spoked wooden wheels!
    _road_strip(s, y=586)
    cloud_scroll(s, 166, 134, scale=0.88, sw=2.6)
    cloud_scroll(s, 434, 156, scale=0.84, sw=2.6)
    # Tall square brass-era carriage cab roof & glass windows!
    s.append(rrect(118, 264, 246, 26, 10, fill="white", sw=3.8))
    s.append(rrect(134, 290, 214, 136, 6, fill="white", sw=3.8))
    s.append(rrect(154, 312, 76, 94, 6, fill="white", sw=3.0))
    s.append(rrect(254, 312, 76, 94, 6, fill="white", sw=3.0))
    # Lower carriage body & sloped brass engine hood
    s.append(rrect(126, 424, 234, 102, 8, fill="white", sw=3.8))
    s.append(poly([(360, 404), (476, 414), (484, 514), (360, 514)], fill="white", sw=3.8))
    # Brass radiator box, brass coach sidelamp & hand-crank starter!
    s.append(rrect(476, 408, 22, 102, 6, fill="white", sw=3.2))
    s.append(rrect(344, 376, 22, 30, 5, fill="white", sw=2.8))  # Brass coach lamp
    s.append(line(498, 496, 526, 496, sw=3.2))
    s.append(line(526, 496, 526, 526, sw=3.2))
    # Stepped flat vintage fenders & running board
    s.append(poly([(98, 524), (126, 466), (226, 466), (254, 524), (356, 524), (386, 466), (496, 466), (518, 514), (502, 536), (112, 536)], fill="white", sw=3.4))
    # Tall 12-spoke wooden artillery wheels!
    _vintage_wheel(s, 176, 536, r=52, spokes=12)
    _vintage_wheel(s, 434, 536, r=52, spokes=12)
    return s


def draw_08_coastal_highway_roadster():
    s = []
    page_frame(s, "clean")
    # Coastal cliff, striped lighthouse & sparkling ocean waves behind a parked convertible!
    # Striped lighthouse on right cliff
    s.append(poly([(434, 412), (452, 144), (498, 144), (516, 412)], fill="white", sw=3.6))
    for y in (206, 266, 326):
        s.append(line(446, y, 504, y, sw=2.8))
    s.append(rrect(448, 114, 54, 30, 6, fill="white", sw=3.2))
    s.append(poly([(442, 114), (475, 76), (508, 114)], fill="white", sw=3.4))
    # Ocean horizon & gentle sea waves on left-center
    s.append(line(52, 412, 434, 412, sw=3.0))
    for y in (444, 476):
        s.extend(open_curve([(56, y), (146, y - 12), (246, y + 10), (356, y - 10), (434, y)], sw=2.4))
    _palm_tree(s, 108, 514, 134, 214)
    # Scenic highway guardrail & road across bottom
    _road_strip(s, y=604)
    # Convertible roadster parked facing right enjoying the ocean breeze!
    body = [(118, 544), (138, 496), (264, 496), (318, 474), (476, 478), (504, 518), (496, 566), (124, 566)]
    s.append(smooth_poly(body, fill="white", sw=3.8))
    s.append(poly([(308, 476), (338, 424), (352, 428), (324, 478)], fill="white", sw=3.2))
    s.append(oval(496, 504, 18, 12, fill="white", sw=3.0))
    _vintage_wheel(s, 196, 566, r=44, spokes=8)
    _vintage_wheel(s, 424, 566, r=44, spokes=8)
    return s


def draw_09_gatsby_vintage_touring():
    s = []
    page_frame(s, "double")
    # Grand estate arched stone portico framing a long formal 1920s four-door Gatsby touring limousine!
    s.append(poly([(56, 544), (56, 174), (544, 174), (544, 544), (464, 544), (464, 286), (300, 214), (136, 286), (136, 544)], fill="white", sw=3.4))
    s.append(rrect(56, 146, 488, 28, 4, fill="white", sw=3.4))
    _road_strip(s, y=586)
    # Extra-long majestic 4-door Gatsby limousine!
    s.append(rrect(94, 366, 244, 96, 14, fill="white", sw=3.8))
    # Three stately side windows (formal chauffeur partition!)
    for wx in (112, 184, 256):
        s.append(rrect(wx, 386, 58, 64, 6, fill="white", sw=2.8))
    # Lower coach body & long regal hood
    s.append(rrect(86, 456, 418, 86, 10, fill="white", sw=4.0))
    s.append(rrect(488, 458, 22, 78, 6, fill="white", sw=3.2))
    # Dual front fender-mounted spare tire + swooping fenders
    s.append(oval(364, 506, 26, 40, fill="white", sw=3.2))
    s.append(oval(364, 506, 12, 22, fill="white", sw=2.4))
    s.append(smooth_poly([(74, 546), (108, 492), (194, 492), (226, 546), (384, 546), (416, 492), (506, 492), (528, 536)], fill="white", sw=3.6))
    _vintage_wheel(s, 152, 546, r=44, spokes=10)
    _vintage_wheel(s, 454, 546, r=44, spokes=10)
    return s


def draw_10_museum_classic_roadster():
    s = []
    page_frame(s, "medallion")
    # Overhead museum spotlights shining down on a circular velvet-roped turntable display!
    for lx, tx in ((156, 246), (300, 300), (444, 354)):
        s.append(poly([(lx - 18, 124), (lx + 18, 124), (lx + 12, 162), (lx - 12, 162)], fill="white", sw=3.0))
        s.append(line(lx, 162, tx, 314, sw=1.8))
    # Circular raised museum turntable platform!
    s.append(oval(300, 566, 224, 72, fill="white", sw=3.8))
    s.append(oval(300, 554, 212, 58, fill="white", sw=3.2))
    # Velvet stanchion posts & draped barrier rope in foreground
    for px in (118, 300, 482):
        s.append(rrect(px - 8, 594, 16, 86, 6, fill="white", sw=3.2))
        s.append(oval(px, 588, 14, 14, fill="white", sw=3.0))
    s.extend(open_curve([(118, 616), (208, 654), (300, 616)], sw=3.4))
    s.extend(open_curve([(300, 616), (392, 654), (482, 616)], sw=3.4))
    # Classic polished roadster perched proudly on turntable!
    body = [(118, 496), (138, 434), (242, 434), (304, 412), (464, 418), (486, 466), (476, 514), (124, 514)]
    s.append(smooth_poly(body, fill="white", sw=3.8))
    s.append(poly([(284, 416), (314, 354), (328, 358), (298, 418)], fill="white", sw=3.2))
    s.append(oval(176, 518, 44, 44, fill="white", sw=3.6))
    s.append(oval(424, 518, 44, 44, fill="white", sw=3.6))
    _vintage_wheel(s, 176, 518, r=44, spokes=8)
    _vintage_wheel(s, 424, 518, r=44, spokes=8)
    # Museum plaque banner at top
    s.append(rrect(218, 214, 164, 48, 10, fill="white", sw=3.2))
    s.append(line(242, 238, 358, 238, sw=2.6))
    return s


# ===========================================================================
# CATEGORY 2: RETRO CAMPERS & VANS (11 - 20)
# ===========================================================================

def draw_11_surfboard_retro_microbus():
    s = []
    page_frame(s, "double")
    # Classic sunny beach scene with palm tree, ocean waves & striped SURFBOARD on microbus roof!
    s.append(oval(476, 134, 48, 48, fill="white", sw=3.2))
    _palm_tree(s, 96, 554, 126, 224)
    _road_strip(s, y=586)
    # Two striped surfboards strapped onto chrome roof rack!
    s.append(rrect(176, 336, 214, 16, 4, fill="white", sw=2.8))
    s.append(oval(296, 314, 144, 24, fill="white", sw=3.6))
    s.append(line(166, 314, 426, 314, sw=2.4))
    s.append(oval(296, 286, 118, 16, fill="white", sw=3.0))
    # Iconic 1960s rounded VW-style Microbus body!
    s.append(rrect(108, 352, 384, 206, 42, fill="white", sw=4.0))
    # Two-tone beltline stripe running around van
    s.append(line(108, 466, 492, 466, sw=3.4))
    # Side windows (4 crisp rounded panes!)
    for wx, ww in ((134, 68), (218, 72), (306, 72), (394, 76)):
        s.append(rrect(wx, 376, ww, 74, 12, fill="white", sw=3.0))
    # Front round headlight & chrome bumpers
    s.append(oval(488, 504, 16, 18, fill="white", sw=3.2))
    s.append(rrect(94, 526, 28, 20, 6, fill="white", sw=3.0))
    s.append(rrect(478, 526, 28, 20, 6, fill="white", sw=3.0))
    # Classic hubcap wheels
    _vintage_wheel(s, 188, 556, r=44, spokes=6)
    _vintage_wheel(s, 414, 556, r=44, spokes=6)
    return s


def draw_12_mountain_road_camper_van():
    s = []
    page_frame(s, "clean")
    # Jagged snow-capped alpine mountains & pine forest behind a POP-TOP CAMPER VAN!
    s.append(poly([(48, 486), (156, 214), (264, 386), (376, 166), (486, 366), (552, 486)], fill="white", sw=3.6))
    # Snow caps
    s.append(poly([(124, 294), (156, 214), (188, 294), (156, 276)], fill="white", sw=2.6))
    s.append(poly([(338, 256), (376, 166), (414, 256), (376, 236)], fill="white", sw=2.6))
    _pine_tree(s, 96, 566, w=72, h=156)
    _pine_tree(s, 506, 566, w=72, h=156)
    s.append(line(48, 594, 552, 594, sw=3.6))
    # Pop-Top Canvas Roof Tent raised diagonally atop the camper van!
    s.append(poly([(164, 386), (164, 286), (404, 386)], fill="white", sw=3.6))
    s.append(poly([(184, 376), (184, 314), (274, 376)], fill="white", sw=2.6))  # Tent mesh window
    # Camper van body parked facing right
    s.append(rrect(146, 386, 318, 178, 30, fill="white", sw=4.0))
    s.append(line(146, 484, 464, 484, sw=3.2))
    for wx, ww in ((168, 76), (260, 82), (358, 86)):
        s.append(rrect(wx, 406, ww, 64, 10, fill="white", sw=3.0))
    _vintage_wheel(s, 218, 564, r=42, spokes=6)
    _vintage_wheel(s, 396, 564, r=42, spokes=6)
    # Cozy crackling campfire & logs beside camper in foreground!
    s.append(rrect(92, 666, 76, 16, 6, fill="white", sw=3.0))
    s.append(smooth_poly([(106, 666), (114, 606), (130, 634), (144, 594), (156, 666)], fill="white", sw=3.0))
    return s


def draw_13_sunny_beach_combi_van():
    s = []
    page_frame(s, "arch")
    # Cheerful SYMMETRICAL FRONT-VIEW face of a Retro Beach Combi Van!
    # Huge radiating beach sun behind the van!
    s.append(oval(300, 276, 156, 156, fill="white", sw=3.2))
    for i in range(11):
        a = math.radians(-170 + i * 16)
        s.append(line(300 + math.cos(a) * 168, 276 + math.sin(a) * 168,
                      300 + math.cos(a) * 214, 276 + math.sin(a) * 214, sw=2.4))
    s.append(line(52, 666, 548, 666, sw=3.6))
    # Front tires poking out below body
    s.append(rrect(152, 566, 58, 100, 14, fill="white", sw=3.8))
    s.append(rrect(390, 566, 58, 100, 14, fill="white", sw=3.8))
    # Roof rack & luggage basket atop combi van
    s.append(rrect(164, 206, 272, 42, 12, fill="white", sw=3.4))
    for x in (206, 256, 300, 344, 394):
        s.append(line(x, 206, x, 248, sw=2.4))
    # Iconic boxy-rounded front face of Retro Combi Van!
    s.append(rrect(134, 246, 332, 366, 48, fill="white", sw=4.0))
    # Side-view mirrors left & right
    s.append(rrect(94, 344, 28, 48, 8, fill="white", sw=3.0))
    s.append(line(122, 368, 134, 368, sw=3.0))
    s.append(rrect(478, 344, 28, 48, 8, fill="white", sw=3.0))
    s.append(line(466, 368, 478, 368, sw=3.0))
    # Split twin windshields with wipers!
    s.append(rrect(156, 286, 134, 118, 18, fill="white", sw=3.4))
    s.append(rrect(310, 286, 134, 118, 18, fill="white", sw=3.4))
    s.append(line(196, 396, 236, 344, sw=2.6))
    s.append(line(350, 396, 390, 344, sw=2.6))
    # Iconic V-CHEVRON NOSE PANEL & giant round emblem!
    s.append(poly([(136, 434), (300, 526), (464, 434)], fill="white", sw=3.6))
    s.append(oval(300, 504, 36, 36, fill="white", sw=3.4))
    s.append(poly(star_pts(300, 504, 24, 11, 5), fill="white", sw=2.4))
    # Big friendly round headlights & chrome bumper!
    for hx in (186, 414):
        s.append(oval(hx, 504, 32, 32, fill="white", sw=3.6))
        s.append(oval(hx, 504, 16, 16, fill="white", sw=2.4))
    s.append(rrect(112, 578, 376, 32, 14, fill="white", sw=3.8))
    return s


def draw_14_suitcase_adventure_bus():
    s = []
    page_frame(s, "double")
    _road_strip(s, y=606)
    cloud_scroll(s, 146, 126, scale=0.86, sw=2.6)
    cloud_scroll(s, 456, 134, scale=0.82, sw=2.6)
    # TALL PYRAMID STACK of belted vintage travel suitcases, hatbox & camping lantern on roof!
    s.append(rrect(144, 346, 294, 18, 5, fill="white", sw=3.2))  # Roof rack
    # Bottom big trunk
    s.append(rrect(164, 266, 166, 80, 10, fill="white", sw=3.6))
    s.append(line(198, 266, 198, 346, sw=2.6))
    s.append(line(296, 266, 296, 346, sw=2.6))
    # Right side backpack & rolled sleeping bag
    s.append(rrect(344, 276, 82, 70, 12, fill="white", sw=3.4))
    s.append(oval(385, 252, 38, 22, fill="white", sw=3.2))
    # Middle suitcase & round hatbox on top!
    s.append(rrect(186, 196, 126, 70, 10, fill="white", sw=3.4))
    s.append(oval(248, 158, 44, 36, fill="white", sw=3.4))
    # Adventure camper bus body below!
    s.append(rrect(94, 364, 412, 206, 36, fill="white", sw=4.0))
    s.append(line(94, 476, 506, 476, sw=3.2))
    for wx, ww in ((118, 66), (198, 70), (282, 70), (366, 56), (434, 54)):
        s.append(rrect(wx, 386, ww, 74, 10, fill="white", sw=2.8))
    # Adventure compass decal on side door
    s.append(oval(266, 520, 26, 26, fill="white", sw=2.8))
    s.append(poly(star_pts(266, 520, 20, 7, 4), fill="white", sw=2.2))
    _vintage_wheel(s, 176, 572, r=44, spokes=6)
    _vintage_wheel(s, 424, 572, r=44, spokes=6)
    return s


def draw_15_peace_valley_camper():
    s = []
    page_frame(s, "scroll")
    # Rolling flower-power valley hills & giant rainbow arch behind the groovy camper!
    for r in (226, 198, 170, 142):
        s.append(arc(300, 386, r, r * 0.85, 180, 180, sw=2.8))
    s.append(poly([(48, 566), (108, 486), (166, 434), (242, 468), (318, 496), (386, 456), (456, 424), (552, 566)], fill="white", sw=3.2))
    _road_strip(s, y=586)
    # Groovy Flower-Power Camper Van decorated with giant daisies & peace medallions!
    s.append(rrect(104, 356, 392, 198, 40, fill="white", sw=4.0))
    # Wavy psychedelic side stripe!
    s.extend(open_curve([(104, 474), (204, 452), (300, 494), (396, 452), (496, 474)], sw=3.4))
    for wx, ww in ((128, 72), (216, 76), (308, 76), (400, 72)):
        s.append(rrect(wx, 378, ww, 68, 12, fill="white", sw=3.0))
    # Giant flood-fillable daisies decorating the lower panels!
    _daisy_flower(s, 152, 514, r=24, sw=2.4)
    _daisy_flower(s, 300, 518, r=26, sw=2.4)
    _daisy_flower(s, 448, 514, r=24, sw=2.4)
    # Peace-symbol hubcap wheels!
    for wx in (188, 412):
        s.append(oval(wx, 556, 44, 44, fill="white", sw=3.6))
        s.append(oval(wx, 556, 26, 26, fill="white", sw=2.8))
        s.append(line(wx, 530, wx, 582, sw=2.4))
        s.append(line(wx, 556, wx - 18, 574, sw=2.4))
        s.append(line(wx, 556, wx + 18, 574, sw=2.4))
    return s


def draw_16_two_tone_touring_van():
    s = []
    page_frame(s, "clean")
    # Classic two-tone vintage station wagon towing a cute TEARDROP TRAVEL TRAILER across an arched bridge!
    cloud_scroll(s, 176, 134, scale=0.88, sw=2.6)
    cloud_scroll(s, 434, 156, scale=0.84, sw=2.6)
    # Arched stone river bridge under the road!
    s.append(line(48, 574, 552, 574, sw=3.8))
    s.append(arc(174, 676, 98, 86, 180, 180, sw=3.4))
    s.append(arc(426, 676, 98, 86, 180, 180, sw=3.4))
    s.extend(open_curve([(56, 706), (186, 692), (318, 718), (446, 692), (544, 706)], sw=2.6))
    # Cute rounded TEARDROP CAMPER TRAILER on left hitched to wagon!
    trailer = [(68, 536), (78, 434), (156, 386), (226, 412), (254, 496), (246, 544), (76, 544)]
    s.append(smooth_poly(trailer, fill="white", sw=3.8))
    s.append(rrect(128, 424, 52, 86, 18, fill="white", sw=3.0))  # Curved camper door
    s.append(oval(154, 456, 14, 16, fill="white", sw=2.4))
    s.append(line(248, 532, 286, 532, sw=3.8))  # Trailer hitch bar!
    # Classic two-tone touring wagon on right towing the trailer!
    s.append(rrect(286, 444, 164, 54, 16, fill="white", sw=3.6))
    s.append(rrect(284, 486, 246, 62, 16, fill="white", sw=3.8))
    for wx in (304, 368):
        s.append(rrect(wx, 456, 52, 32, 6, fill="white", sw=2.6))
    s.append(line(286, 518, 528, 518, sw=2.6))  # Two-tone side trim
    _vintage_wheel(s, 162, 546, r=32, spokes=6)
    _vintage_wheel(s, 336, 546, r=34, spokes=6)
    _vintage_wheel(s, 476, 546, r=34, spokes=6)
    return s


def draw_17_coastal_breeze_microbus():
    s = []
    page_frame(s, "double")
    # Seaside campground scene: Striped awning unrolled from camper, beach chair, cooler & soaring seagulls!
    for bx, by in ((166, 134), (274, 108), (386, 144)):
        s.append(arc(bx - 16, by, 16, 10, 180, 180, sw=2.6))
        s.append(arc(bx + 16, by, 16, 10, 180, 180, sw=2.6))
    s.append(line(48, 606, 552, 606, sw=3.6))
    # Retro Microbus parked on left half facing left!
    s.append(rrect(68, 344, 286, 224, 36, fill="white", sw=4.0))
    s.append(line(68, 466, 354, 466, sw=3.2))
    s.append(rrect(88, 368, 72, 78, 10, fill="white", sw=3.0))
    s.append(rrect(176, 368, 78, 78, 10, fill="white", sw=3.0))
    s.append(rrect(270, 368, 66, 78, 10, fill="white", sw=3.0))
    _vintage_wheel(s, 144, 568, r=40, spokes=6)
    _vintage_wheel(s, 294, 568, r=40, spokes=6)
    # Striped roll-out beach canopy awning extending right with support pole!
    s.append(poly([(354, 356), (528, 396), (528, 434), (354, 394)], fill="white", sw=3.6))
    for x in (396, 442, 486):
        s.append(line(x, 366, x, 418, sw=2.4))
    s.append(line(518, 434, 518, 606, sw=3.4))
    # Folding striped beach lounge chair & picnic cooler under awning!
    s.append(poly([(386, 544), (446, 544), (476, 486), (488, 492), (456, 558), (386, 558)], fill="white", sw=3.2))
    s.append(line(404, 558, 394, 606, sw=3.0))
    s.append(line(446, 558, 464, 606, sw=3.0))
    s.append(rrect(476, 554, 54, 52, 8, fill="white", sw=3.2))
    s.append(line(476, 574, 530, 574, sw=2.4))
    return s


def draw_18_road_trip_luggage_van():
    s = []
    page_frame(s, "corners")
    # Steep winding switchback mountain highway with classic delivery/expedition van climbing UP-RIGHT!
    s.append(poly([(48, 736), (48, 594), (552, 344), (552, 736)], fill="white", sw=3.6))
    # Winding road dashed climbing lines
    for k in range(5):
        x = 84 + k * 96
        y = 636 - k * 48
        s.append(line(x, y, x + 54, y - 27, sw=2.8))
    # Highway signpost at upper-left
    s.append(line(126, 294, 126, 536, sw=3.4))
    s.append(poly([(76, 294), (176, 294), (196, 324), (176, 354), (76, 354)], fill="white", sw=3.2))
    s.append(line(96, 324, 166, 324, sw=2.4))
    # Classic Expedition Luggage Van angled climbing UP the hill!
    van = [(164, 526), (118, 424), (376, 296), (434, 344), (474, 366), (476, 412), (206, 546)]
    s.append(poly(van, fill="white", sw=4.0))
    # Angled side windows & luggage rack on tilted roof
    s.append(poly([(164, 424), (242, 386), (262, 426), (184, 464)], fill="white", sw=3.0))
    s.append(poly([(264, 376), (344, 336), (364, 376), (284, 416)], fill="white", sw=3.0))
    s.append(poly([(186, 344), (274, 300), (294, 336), (206, 380)], fill="white", sw=3.2))
    _vintage_wheel(s, 246, 514, r=40, spokes=6)
    _vintage_wheel(s, 426, 424, r=40, spokes=6)
    cloud_scroll(s, 366, 134, scale=0.92, sw=2.6)
    return s


def draw_19_national_park_camper():
    s = []
    page_frame(s, "double")
    # Towering National Park Redwood pines & friendly bear cub waving beside a CABOVER PICKUP CAMPER!
    _pine_tree(s, 96, 586, w=88, h=336)
    _pine_tree(s, 504, 586, w=88, h=336)
    s.append(line(48, 586, 552, 586, sw=3.6))
    # Iconic 1960s Slide-In Cabover Pickup Truck Camper!
    # Camper shell overhanging over truck cab!
    camper = [
        (134, 514), (134, 326), (386, 326), (414, 366),
        (344, 396), (344, 514),
    ]
    s.append(poly(camper, fill="white", sw=3.8))
    s.append(rrect(164, 356, 78, 58, 8, fill="white", sw=3.0))  # Side camper window
    s.append(rrect(266, 356, 58, 58, 8, fill="white", sw=3.0))
    s.append(line(134, 444, 344, 444, sw=2.8))
    # Pickup truck cab & hood below cabover overhang!
    s.append(rrect(344, 404, 88, 72, 10, fill="white", sw=3.6))
    s.append(rrect(356, 416, 64, 48, 6, fill="white", sw=2.8))
    s.append(rrect(134, 476, 348, 72, 14, fill="white", sw=3.8))
    _vintage_wheel(s, 214, 548, r=40, spokes=6)
    _vintage_wheel(s, 424, 548, r=40, spokes=6)
    # Cute National Park signpost & friendly waving teddy-bear below!
    s.append(rrect(94, 616, 134, 68, 8, fill="white", sw=3.2))
    s.append(line(114, 642, 208, 642, sw=2.4))
    s.append(line(114, 662, 186, 662, sw=2.4))
    s.append(oval(396, 676, 42, 34, fill="white", sw=3.2))
    s.append(oval(396, 628, 28, 26, fill="white", sw=3.2))
    s.append(oval(374, 608, 10, 10, fill="white", sw=2.8))
    s.append(oval(418, 608, 10, 10, fill="white", sw=2.8))
    return s


def draw_20_horizon_classic_bus():
    s = []
    page_frame(s, "arch")
    # Giant striped retro sunset horizon behind a streamlined 1950s Silver-Bullet Cruiser Bus!
    s.append(oval(300, 314, 174, 174, fill="white", sw=3.4))
    for y in (224, 264, 304, 344):
        s.append(line(146, y, 454, y, sw=2.2))
    _road_strip(s, y=584)
    # Streamlined Art-Deco 1950s Cruiser Coach with panoramic wraparound skylight roof!
    bus = [
        (68, 544), (68, 396), (118, 344), (446, 344),
        (518, 412), (532, 514), (518, 554), (82, 554),
    ]
    s.append(smooth_poly(bus, fill="white", sw=4.0))
    # Fluted silver-bullet lower chrome ribs!
    for y in (494, 512, 530):
        s.append(line(86, y, 514, y, sw=2.4))
    # Panoramic side & upper skylight observation windows!
    for wx in (112, 196, 280, 364):
        s.append(rrect(wx, 396, 70, 74, 10, fill="white", sw=3.0))
        s.append(rrect(wx + 6, 358, 58, 24, 8, fill="white", sw=2.4))
    s.append(smooth_poly([(448, 396), (496, 404), (512, 466), (448, 466)], fill="white", sw=3.0))
    _vintage_wheel(s, 166, 554, r=42, spokes=6)
    _vintage_wheel(s, 434, 554, r=42, spokes=6)
    return s


# ===========================================================================
# CATEGORY 3: CLASSIC BEETLES & CITY CARS (21 - 25)
# ===========================================================================

def draw_21_sunny_classic_beetle():
    s = []
    page_frame(s, "double")
    # Radiant cheerful sun & clouds above an iconic domed side-profile Classic Beetle!
    s.append(oval(134, 146, 48, 48, fill="white", sw=3.4))
    for i in range(8):
        a = math.radians(i * 45)
        s.append(line(134 + math.cos(a) * 58, 146 + math.sin(a) * 58,
                      134 + math.cos(a) * 80, 146 + math.sin(a) * 80, sw=2.6))
    cloud_scroll(s, 424, 156, scale=0.92, sw=2.8)
    _road_strip(s, y=584)
    # Iconic semicircular dome-roofed Classic Beetle silhouette!
    beetle = [
        (86, 544), (96, 466), (166, 386), (274, 336),
        (366, 346), (424, 424), (504, 456), (518, 514), (506, 554), (96, 554),
    ]
    s.append(smooth_poly(beetle, fill="white", sw=4.0))
    # Rear quarter window + front door window
    s.append(smooth_poly([(186, 444), (218, 382), (276, 366), (276, 444)], fill="white", sw=3.0))
    s.append(smooth_poly([(292, 444), (292, 366), (356, 376), (394, 444)], fill="white", sw=3.0))
    # Classic sweeping rounded fenders & running board!
    s.append(smooth_poly([(88, 554), (118, 486), (224, 486), (246, 554)], fill="white", sw=3.6))
    s.append(smooth_poly([(356, 554), (382, 486), (488, 486), (516, 554)], fill="white", sw=3.6))
    s.append(rrect(244, 536, 114, 18, 5, fill="white", sw=3.0))
    # Round bug headlight, chrome bumperettes & rear engine louvers
    s.append(oval(496, 486, 18, 22, fill="white", sw=3.2))
    for y in (454, 466, 478):
        s.append(line(118, y, 152, y, sw=2.4))
    _vintage_wheel(s, 172, 554, r=44, spokes=6)
    _vintage_wheel(s, 434, 554, r=44, spokes=6)
    return s


def draw_22_cobblestone_bug_coupe():
    s = []
    page_frame(s, "scroll")
    # Charming European sidewalk café striped awning, umbrella & flower box behind a parked Bug!
    s.append(rrect(68, 126, 296, 326, 8, fill="white", sw=3.4))
    # Striped café awning!
    s.append(poly([(56, 266), (86, 186), (344, 186), (376, 266)], fill="white", sw=3.6))
    for x in (122, 186, 250, 314):
        s.append(line(x, 186, x, 266, sw=2.6))
    # Potted patio flower box & café lamppost on right
    s.append(rrect(414, 246, 108, 66, 8, fill="white", sw=3.2))
    _daisy_flower(s, 444, 226, r=20, sw=2.2)
    _daisy_flower(s, 492, 226, r=20, sw=2.2)
    # Cobblestone street stones across bottom!
    s.append(line(48, 594, 552, 594, sw=3.4))
    for row, y in enumerate((624, 664, 704)):
        for x in range(74 + (row % 2) * 26, 514, 66):
            s.append(rrect(x, y, 48, 26, 8, fill="white", sw=2.4))
    # Cute parked Beetle facing left in foreground!
    beetle = [(506, 566), (496, 486), (424, 412), (324, 376), (236, 386), (176, 456), (96, 486), (86, 544), (98, 576), (498, 576)]
    s.append(smooth_poly(beetle, fill="white", sw=4.0))
    s.append(smooth_poly([(214, 466), (246, 404), (308, 398), (308, 466)], fill="white", sw=3.0))
    s.append(smooth_poly([(324, 466), (324, 398), (386, 412), (414, 466)], fill="white", sw=3.0))
    _vintage_wheel(s, 166, 576, r=42, spokes=6)
    _vintage_wheel(s, 426, 576, r=42, spokes=6)
    return s


def draw_23_retro_city_compact():
    s = []
    page_frame(s, "clean")
    # Classic Italian Piazza tiered water fountain behind an adorable tiny 1960s FIAT 500 MICROCAR!
    s.append(rrect(256, 266, 88, 126, 8, fill="white", sw=3.2))
    s.append(oval(300, 266, 118, 32, fill="white", sw=3.4))
    s.append(oval(300, 196, 68, 22, fill="white", sw=3.2))
    s.append(line(300, 146, 300, 196, sw=3.0))
    s.extend(open_curve([(300, 146), (266, 156), (246, 194)], sw=2.4))
    s.extend(open_curve([(300, 146), (334, 156), (354, 194)], sw=2.4))
    _road_strip(s, y=586)
    # Adorable compact boxy-rounded 1960s Italian City Microcar (Fiat 500) with open roll-back canvas roof!
    car = [(146, 544), (156, 454), (218, 386), (356, 386), (404, 456), (464, 474), (474, 544)]
    s.append(smooth_poly(car, fill="white", sw=4.0))
    # Rolled-back canvas sunroof accordion bunched on rear roof!
    for rx in (224, 242, 260):
        s.append(oval(rx, 378, 12, 14, fill="white", sw=2.8))
    # Cheerful side windows & cute tiny chrome door handle
    s.append(rrect(206, 412, 68, 56, 10, fill="white", sw=3.0))
    s.append(rrect(290, 412, 86, 56, 10, fill="white", sw=3.0))
    s.append(line(156, 496, 464, 496, sw=2.6))
    s.append(oval(462, 502, 14, 18, fill="white", sw=3.0))
    _vintage_wheel(s, 214, 554, r=38, spokes=6)
    _vintage_wheel(s, 404, 554, r=38, spokes=6)
    return s


def draw_24_flower_power_bug():
    s = []
    page_frame(s, "double")
    # Joyful Flower-Power Beetle bursting with giant daisies, heart badges & floating blooms!
    for fx, fy, r in ((118, 156, 32), (242, 126, 26), (366, 134, 28), (484, 166, 32)):
        _daisy_flower(s, fx, fy, r=r, sw=2.6)
    _road_strip(s, y=584)
    # Classic Beetle dome covered in giant flood-fillable daisies & hearts!
    beetle = [(86, 544), (96, 466), (166, 386), (274, 336), (366, 346), (424, 424), (504, 456), (518, 514), (506, 554), (96, 554)]
    s.append(smooth_poly(beetle, fill="white", sw=4.0))
    s.append(smooth_poly([(186, 444), (218, 382), (276, 366), (276, 444)], fill="white", sw=3.0))
    s.append(smooth_poly([(292, 444), (292, 366), (356, 376), (394, 444)], fill="white", sw=3.0))
    # Big groovy daisies & flower garland painted directly on the Beetle!
    _daisy_flower(s, 146, 488, r=24, sw=2.4)
    _daisy_flower(s, 298, 498, r=28, sw=2.4)
    _daisy_flower(s, 452, 496, r=22, sw=2.4)
    # Giant rooftop flower crown!
    _daisy_flower(s, 312, 312, r=34, sw=2.8)
    _vintage_wheel(s, 172, 554, r=44, spokes=6)
    _vintage_wheel(s, 434, 554, r=44, spokes=6)
    return s


def draw_25_vintage_holiday_beetle():
    s = []
    page_frame(s, "corners")
    # Twinkling holiday night sky & crescent moon above a Beetle carrying a giant RIBBON GIFT & PINE TREE!
    for sx, sy, sr in ((118, 134, 16), (234, 98, 14), (376, 108, 16), (484, 146, 14)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 5), fill="white", sw=2.4))
    _road_strip(s, y=604)
    # Huge festive holiday evergreen tree & wrapped gift box strapped horizontally on roof rack!
    s.append(poly([(136, 336), (176, 266), (276, 294), (356, 266), (446, 336), (356, 376), (276, 356), (176, 384)], fill="white", sw=3.6))
    s.append(rrect(256, 206, 88, 76, 8, fill="white", sw=3.6))
    s.append(line(300, 206, 300, 282, sw=3.0))
    s.append(line(256, 244, 344, 244, sw=3.0))
    # Gift ribbon bow loops on top
    s.append(rot_oval(282, 192, 24, 12, -26, fill="white", sw=2.8))
    s.append(rot_oval(318, 192, 24, 12, 26, fill="white", sw=2.8))
    # Holiday Beetle below carrying the load!
    beetle = [(92, 564), (104, 486), (174, 406), (276, 366), (366, 376), (424, 444), (502, 476), (514, 534), (504, 574), (102, 574)]
    s.append(smooth_poly(beetle, fill="white", sw=4.0))
    s.append(smooth_poly([(194, 464), (224, 404), (282, 392), (282, 464)], fill="white", sw=3.0))
    s.append(smooth_poly([(298, 464), (298, 392), (356, 404), (392, 464)], fill="white", sw=3.0))
    _vintage_wheel(s, 178, 574, r=42, spokes=6)
    _vintage_wheel(s, 434, 574, r=42, spokes=6)
    return s


PART_1A_ITEMS = [
    ("1932 Grand Touring Roadster", "Vintage Roadsters", draw_01_1932_grand_touring_roadster),
    ("Chrome Grille Convertible", "Vintage Roadsters", draw_02_chrome_grille_convertible),
    ("Countryside Sunday Roadster", "Vintage Roadsters", draw_03_countryside_sunday_roadster),
    ("Classic Parade Convertible", "Vintage Roadsters", draw_04_classic_parade_convertible),
    ("Art Deco Coupe Cruiser", "Vintage Roadsters", draw_05_art_deco_coupe_cruiser),
    ("Boulevard Ribbon Roadster", "Vintage Roadsters", draw_06_boulevard_ribbon_roadster),
    ("Heritage Wire-Wheel Car", "Vintage Roadsters", draw_07_heritage_wire_wheel_car),
    ("Coastal Highway Roadster", "Vintage Roadsters", draw_08_coastal_highway_roadster),
    ("Gatsby Vintage Touring", "Vintage Roadsters", draw_09_gatsby_vintage_touring),
    ("Museum Classic Roadster", "Vintage Roadsters", draw_10_museum_classic_roadster),
    ("Surfboard Retro Microbus", "Retro Campers & Vans", draw_11_surfboard_retro_microbus),
    ("Mountain Road Camper Van", "Retro Campers & Vans", draw_12_mountain_road_camper_van),
    ("Sunny Beach Combi Van", "Retro Campers & Vans", draw_13_sunny_beach_combi_van),
    ("Suitcase Adventure Bus", "Retro Campers & Vans", draw_14_suitcase_adventure_bus),
    ("Peace Valley Camper", "Retro Campers & Vans", draw_15_peace_valley_camper),
    ("Two-Tone Touring Van", "Retro Campers & Vans", draw_16_two_tone_touring_van),
    ("Coastal Breeze Microbus", "Retro Campers & Vans", draw_17_coastal_breeze_microbus),
    ("Road Trip Luggage Van", "Retro Campers & Vans", draw_18_road_trip_luggage_van),
    ("National Park Camper", "Retro Campers & Vans", draw_19_national_park_camper),
    ("Horizon Classic Bus", "Retro Campers & Vans", draw_20_horizon_classic_bus),
    ("Sunny Classic Beetle", "Classic Beetles & City Cars", draw_21_sunny_classic_beetle),
    ("Cobblestone Bug Coupe", "Classic Beetles & City Cars", draw_22_cobblestone_bug_coupe),
    ("Retro City Compact", "Classic Beetles & City Cars", draw_23_retro_city_compact),
    ("Flower Power Bug", "Classic Beetles & City Cars", draw_24_flower_power_bug),
    ("Vintage Holiday Beetle", "Classic Beetles & City Cars", draw_25_vintage_holiday_beetle),
]
