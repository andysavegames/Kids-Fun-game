#!/usr/bin/env python3
"""
Medium Bundle 19: Classic Vehicles & Vintage Rides — Part 2B (Drawings 76-100)
Categories:
  76-80:  Paddle Steamboats (final 5)
  81-90:  Vintage Service Trucks
  91-100: Classic Grand Prix Racers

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
from bundle19_part1a import (
    _daisy_flower,
    _palm_tree,
    _pine_tree,
    _road_strip,
    _vintage_wheel,
)
from bundle19_part2a import _paddle_wheel


# ===========================================================================
# CATEGORY 8 (cont.): PADDLE STEAMBOATS (76 - 80)
# ===========================================================================

def draw_76_sternwheel_river_queen():
    s = []
    page_frame(s, "double")
    # Hanging willow branches framing upper right + wooden riverside wharf on left!
    for wx in (446, 486, 524):
        s.extend(open_curve([(wx, 64), (wx - 12, 134), (wx + 8, 206), (wx - 6, 266)], sw=2.4))
    cloud_scroll(s, 174, 128, scale=0.88, sw=2.4)
    # Wooden riverside wharf dock & mooring bollard on lower left!
    s.append(rrect(48, 566, 174, 34, 6, fill="white", sw=3.4))
    for px in (68, 126, 184):
        s.append(rrect(px, 600, 22, 114, 4, fill="white", sw=3.0))
    s.append(rrect(168, 534, 24, 34, 6, fill="white", sw=3.0))
    # Ornate STERNWHEEL RIVER QUEEN moored facing LEFT with lowered boarding gangplank!
    s.append(rrect(286, 212, 26, 146, 4, fill="white", sw=3.4))
    s.append(rrect(344, 212, 26, 146, 4, fill="white", sw=3.4))
    # Gingerbread scalloped upper canopy deck & pilothouse!
    s.append(rrect(226, 336, 206, 74, 8, fill="white", sw=3.6))
    for sx in range(232, 412, 34):
        s.append(arc(sx + 17, 344, 17, 12, 0, 180, sw=2.2))
    s.append(rrect(196, 410, 266, 78, 8, fill="white", sw=3.6))
    for wx in (222, 282, 342, 402):
        s.append(rrect(wx, 426, 42, 44, 8, fill="white", sw=2.6))
    # Riverboat hull + huge rear sternwheel on right!
    s.append(poly([(164, 488), (508, 488), (484, 566), (192, 566)], fill="white", sw=4.0))
    _paddle_wheel(s, 502, 518, r=44, blades=10, sw=3.4)
    # Lowered wooden boarding gangplank ramp to wharf!
    s.append(poly([(124, 566), (206, 496), (222, 514), (144, 578)], fill="white", sw=3.4))
    s.extend(open_curve([(224, 636), (344, 616), (456, 646), (552, 628)], sw=3.0))
    s.extend(open_curve([(224, 694), (356, 676), (468, 706), (552, 688)], sw=2.6))
    return s


def draw_77_delta_excursion_steamer():
    s = []
    page_frame(s, "scroll")
    # Lush delta riverbend marsh island with cattails & floating water lilies in foreground!
    s.append(oval(476, 128, 42, 42, fill="white", sw=3.0))
    cloud_scroll(s, 174, 124, scale=0.88, sw=2.4)
    # Distant grassy river island behind boat
    s.append(poly([(48, 476), (104, 444), (156, 424), (226, 442), (296, 456), (372, 434), (446, 412), (504, 444), (552, 476)], fill="white", sw=2.8))
    # Lively excursion steamboat cruising diagonally RIGHT!
    s.append(rrect(256, 236, 26, 134, 4, fill="white", sw=3.4))
    s.append(rrect(206, 344, 168, 66, 10, fill="white", sw=3.6))
    s.append(rrect(168, 410, 246, 74, 10, fill="white", sw=3.6))
    for wx in (192, 252, 312, 366):
        s.append(rrect(wx, 426, 38, 40, 8, fill="white", sw=2.4))
    s.append(poly([(136, 484), (476, 484), (442, 558), (158, 558)], fill="white", sw=4.0))
    _paddle_wheel(s, 146, 512, r=42, blades=8, sw=3.2)
    # Foreground marsh cattails on left & giant floating water lily pads on bottom!
    for cx, cy in ((74, 594), (104, 566), (132, 608)):
        s.append(line(cx, 736, cx, cy, sw=3.0))
        s.append(rrect(cx - 7, cy - 26, 14, 38, 7, fill="white", sw=2.6))
    for lx, ly in ((284, 686), (434, 668)):
        s.append(oval(lx, ly, 48, 22, fill="white", sw=2.8))
        _daisy_flower(s, lx, ly - 10, r=18, sw=2.2)
    s.extend(open_curve([(148, 616), (274, 596), (412, 626), (552, 604)], sw=2.8))
    return s


def draw_78_golden_wave_riverboat():
    s = []
    page_frame(s, "double")
    # DRAMATIC TOP-DOWN BIRD'S-EYE VIEW OF A PADDLE STEAMER SLICING V-SHAPED RIVER WAKES!
    # Concentric V-shaped bow wake lines sweeping backward from top bow!
    for offset in (0, 48, 96):
        s.extend(open_curve([(300, 128 + offset), (194, 244 + offset), (108, 412 + offset), (62, 578 + offset)], sw=2.8))
        s.extend(open_curve([(300, 128 + offset), (406, 244 + offset), (492, 412 + offset), (538, 578 + offset)], sw=2.8))
    # Foaming bubbly stern paddlewheel wake trail directly behind boat!
    for by in (608, 646, 686, 722):
        s.append(oval(268, by, 18, 12, fill="white", sw=2.4))
        s.append(oval(332, by, 18, 12, fill="white", sw=2.4))
        s.append(oval(300, by + 12, 22, 12, fill="white", sw=2.4))
    # Elongated oval riverboat main hull viewed directly from ABOVE!
    s.append(smooth_poly([
        (300, 118), (376, 196), (398, 376), (382, 544), (356, 574),
        (244, 574), (218, 544), (202, 376), (224, 196),
    ], fill="white", sw=4.0))
    # Stepped upper promenade roof deck from above!
    s.append(rrect(236, 224, 128, 314, 48, fill="white", sw=3.6))
    # Pilothouse roof & twin circular SMOKESTACK TOPS viewed from above!
    s.append(rrect(264, 256, 72, 66, 14, fill="white", sw=3.2))
    s.append(oval(266, 366, 24, 24, fill="white", sw=3.4))
    s.append(oval(266, 366, 12, 12, fill="white", sw=2.4))
    s.append(oval(334, 366, 24, 24, fill="white", sw=3.4))
    s.append(oval(334, 366, 12, 12, fill="white", sw=2.4))
    # Rear slatted paddlewheel bar visible at stern!
    s.append(rrect(248, 548, 104, 34, 6, fill="white", sw=3.4))
    for py in (558, 568, 578):
        s.append(line(252, py, 348, py, sw=2.4))
    return s


def draw_79_historic_canal_cruiser():
    s = []
    page_frame(s, "corners")
    # Canal-side classic DUTCH WINDMILL & stone canal lock wall behind!
    s.append(poly([(386, 466), (412, 212), (484, 212), (512, 466)], fill="white", sw=3.2))
    s.append(arc(448, 212, 38, 34, 180, 180, sw=3.0))
    # 4 classic lattice windmill sails!
    for ang in (35, 125, 215, 305):
        rad = math.radians(ang)
        x2, y2 = 448 + math.cos(rad) * 102, 212 + math.sin(rad) * 102
        s.append(line(448, 212, x2, y2, sw=3.4))
        s.append(rot_oval((448 + x2) * 0.52, (212 + y2) * 0.52, 44, 12, ang, fill="white", sw=2.4))
    s.append(oval(448, 212, 14, 14, fill="white", sw=3.0))
    # Stone arched canal lock wall on left
    s.append(rrect(48, 344, 236, 126, 6, fill="white", sw=3.0))
    s.append(arc(166, 470, 68, 72, 180, 180, sw=3.0))
    # Sleek vintage narrow European CANAL STEAM LAUNCH cruising LEFT!
    s.append(rrect(276, 368, 28, 96, 6, fill="white", sw=3.4))
    # Striped canvas canopy over passenger benches
    s.append(rrect(164, 424, 236, 22, 8, fill="white", sw=3.4))
    for px in (184, 282, 380):
        s.append(line(px, 446, px, 514, sw=2.8))
    # Long graceful narrowboat hull with portholes!
    s.append(poly([(76, 514), (496, 514), (464, 586), (114, 586)], fill="white", sw=4.0))
    for px in (164, 234, 304, 374, 434):
        s.append(oval(px, 548, 14, 14, fill="white", sw=2.6))
    s.extend(open_curve([(48, 608), (174, 592), (308, 622), (434, 594), (552, 612)], sw=3.2))
    s.extend(open_curve([(48, 668), (184, 654), (318, 684), (446, 654), (552, 672)], sw=2.8))
    return s


def draw_80_majestic_paddle_vessel():
    s = []
    page_frame(s, "double")
    # HEROIC 19TH-CENTURY OCEAN-GOING SAIL + STEAM PADDLE LINER crossing dramatic ocean waves!
    cloud_scroll(s, 124, 118, scale=0.82, sw=2.4)
    cloud_scroll(s, 476, 126, scale=0.82, sw=2.4)
    # Tall front & rear SAILING MASTS with billowing square sails + rigging lines!
    for mx in (168, 432):
        s.append(rrect(mx - 5, 128, 10, 356, 3, fill="white", sw=3.2))
        s.append(poly([(mx - 56, 194), (mx + 56, 194), (mx + 44, 278), (mx - 44, 278)], fill="white", sw=3.0))
        s.append(poly([(mx - 68, 294), (mx + 68, 294), (mx + 54, 396), (mx - 54, 396)], fill="white", sw=3.2))
    # Central tall steam liner funnel puffing dramatic steam plume!
    s.append(rrect(278, 236, 44, 248, 6, fill="white", sw=3.8))
    for py in (274, 302):
        s.append(line(278, py, 322, py, sw=2.8))
    for px, py, pr in ((268, 196, 22), (228, 174, 26), (182, 162, 24)):
        s.append(oval(px, py, pr, pr * 0.78, fill="white", sw=2.4))
    # Majestic long ocean-going hull with protruding bowsprit on right!
    s.append(poly([(76, 484), (512, 484), (476, 578), (112, 578)], fill="white", sw=4.0))
    s.append(line(506, 488, 552, 444, sw=3.6))
    # Giant central ocean paddlewheel box!
    s.append(arc(300, 566, 76, 76, 180, 180, sw=4.0))
    _paddle_wheel(s, 300, 566, r=52, blades=10, sw=3.0)
    # Dramatic curling ocean waves across bottom!
    s.extend(open_curve([(48, 608), (144, 578), (244, 624), (356, 580), (464, 624), (552, 596)], sw=3.6))
    s.extend(open_curve([(48, 676), (156, 650), (268, 694), (384, 652), (492, 692), (552, 668)], sw=3.2))
    return s


# ===========================================================================
# CATEGORY 9: VINTAGE SERVICE TRUCKS (81 - 90)
# ===========================================================================

def draw_81_retro_ice_cream_truck():
    s = []
    page_frame(s, "scroll")
    # Cheerful musical chime notes floating out from the ice cream truck!
    for nx, ny in ((128, 156), (456, 144), (506, 206)):
        s.append(oval(nx, ny + 32, 14, 11, fill="white", sw=2.8))
        s.append(line(nx + 12, ny + 30, nx + 12, ny - 12, sw=3.0))
        s.append(line(nx + 12, ny - 12, nx + 30, ny - 4, sw=3.2))
    cloud_scroll(s, 174, 116, scale=0.82, sw=2.4)
    _road_strip(s, y=584)
    # GIANT SWIRL SOFT-SERVE ICE CREAM CONE SCULPTURE mounted right on the roof!
    s.append(poly([(256, 236), (344, 236), (300, 326)], fill="white", sw=3.4))
    s.append(line(276, 236, 314, 294, sw=2.0))
    s.append(line(324, 236, 286, 294, sw=2.0))
    s.append(oval(300, 212, 48, 28, fill="white", sw=3.4))
    s.append(oval(300, 178, 36, 24, fill="white", sw=3.4))
    s.append(smooth_poly([(276, 162), (300, 116), (324, 162)], fill="white", sw=3.2))
    # Classic 1950s boxy step-van ICE CREAM TRUCK facing RIGHT!
    s.append(rrect(88, 326, 404, 232, 24, fill="white", sw=4.0))
    # Striped serving window awning & open serving counter!
    s.append(poly([(136, 354), (356, 354), (344, 406), (148, 406)], fill="white", sw=3.4))
    for sx in (180, 224, 268, 312):
        s.append(line(sx, 354, sx, 406, sw=2.4))
    s.append(rrect(152, 406, 188, 72, 6, fill="white", sw=3.2))
    s.append(rrect(136, 476, 220, 16, 5, fill="white", sw=3.0))
    # Driver cab window + playful side scallop trim + round headlamp!
    s.append(rrect(386, 356, 86, 92, 12, fill="white", sw=3.2))
    s.append(oval(494, 486, 16, 16, fill="white", sw=3.2))
    s.append(rrect(486, 528, 26, 16, 6, fill="white", sw=3.0))
    _vintage_wheel(s, 178, 566, r=42, spokes=8, sw=3.6)
    _vintage_wheel(s, 424, 566, r=42, spokes=8, sw=3.6)
    return s


def draw_82_antique_brass_fire_engine():
    s = []
    page_frame(s, "double")
    # Classic arched brick firehouse station bay behind!
    s.append(rrect(58, 124, 484, 344, 6, fill="white", sw=2.8))
    s.append(arc(300, 468, 192, 212, 180, 180, sw=3.2))
    s.append(oval(300, 192, 34, 34, fill="white", sw=2.8))
    _road_strip(s, y=584)
    # Long wooden EXTENSION LADDER mounted horizontally along the fire engine!
    s.append(rrect(188, 336, 314, 34, 6, fill="white", sw=3.4))
    for rx in range(214, 492, 28):
        s.append(line(rx, 336, rx, 370, sw=2.4))
    # Antique 1920s open-cab BRASS FIRE ENGINE facing LEFT!
    # Open body + long louvered hood + shiny brass bell on hood!
    s.append(poly([
        (88, 536), (92, 436), (224, 434), (242, 382), (314, 382),
        (318, 434), (504, 434), (508, 536),
    ], fill="white", sw=3.8))
    # Shiny brass bell on front hood + angled windshield + steering wheel!
    s.append(poly([(136, 434), (154, 392), (172, 434)], fill="white", sw=3.0))
    s.append(line(242, 434, 216, 368, sw=3.6))
    s.append(oval(248, 412, 16, 8, fill="white", sw=2.6))
    # Rear coiled canvas FIRE HOSE REEL!
    s.append(oval(448, 424, 42, 42, fill="white", sw=3.4))
    s.append(oval(448, 424, 26, 26, fill="white", sw=2.6))
    s.append(oval(448, 424, 10, 10, fill="white", sw=2.2))
    # Brass radiator & big round headlamp on left
    s.append(rrect(82, 436, 18, 88, 6, fill="white", sw=3.2))
    s.append(oval(78, 456, 14, 16, fill="white", sw=3.0))
    _vintage_wheel(s, 164, 558, r=44, spokes=10, sw=3.6)
    _vintage_wheel(s, 436, 558, r=44, spokes=10, sw=3.6)
    return s


def draw_83_summer_swirl_cone_van():
    s = []
    page_frame(s, "corners")
    # Framing tropical beach palm trees on left & right!
    _palm_tree(s, 72, 626, 94, 226, sw=2.8)
    _palm_tree(s, 528, 626, 506, 226, sw=2.8)
    s.append(line(48, 646, 552, 646, sw=3.4))
    # SYMMETRICAL FRONT-VIEW SMILING RETRO ICE CREAM VAN!
    # Giant double-treat rooftop topper (popsicle + swirl cone)!
    s.append(rrect(218, 128, 56, 88, 22, fill="white", sw=3.4))
    s.append(rrect(240, 216, 12, 34, 4, fill="white", sw=2.8))
    s.append(poly([(314, 178), (374, 178), (344, 248)], fill="white", sw=3.4))
    s.append(oval(344, 160, 34, 26, fill="white", sw=3.4))
    s.append(oval(344, 130, 14, 14, fill="white", sw=2.8))  # Cherry on top!
    # Tires at bottom corners
    s.append(rrect(158, 574, 56, 102, 14, fill="white", sw=3.8))
    s.append(rrect(386, 574, 56, 102, 14, fill="white", sw=3.8))
    # Rounded retro ice cream van front body!
    s.append(rrect(144, 246, 312, 368, 44, fill="white", sw=4.0))
    # Split panoramic smiling front windshield!
    s.append(rrect(172, 286, 122, 124, 14, fill="white", sw=3.2))
    s.append(rrect(306, 286, 122, 124, 14, fill="white", sw=3.2))
    # Striped V-chevron decorative nose & smiling grille + big cheerful headlamps!
    s.append(poly([(146, 444), (300, 504), (454, 444), (454, 474), (300, 534), (146, 474)], fill="white", sw=3.0))
    for hx in (196, 404):
        s.append(oval(hx, 526, 28, 28, fill="white", sw=3.6))
        s.append(oval(hx, 526, 14, 14, fill="white", sw=2.4))
    s.append(rrect(246, 534, 108, 44, 12, fill="white", sw=3.2))
    s.append(rrect(128, 594, 344, 28, 12, fill="white", sw=3.6))
    return s


def draw_84_heritage_ladder_fire_truck():
    s = []
    page_frame(s, "double")
    cloud_scroll(s, 146, 126, scale=0.88, sw=2.4)
    # Classic sidewalk FIRE HYDRANT on right!
    s.append(rrect(504, 526, 32, 62, 6, fill="white", sw=3.0))
    s.append(arc(520, 526, 18, 18, 180, 180, sw=3.0))
    s.append(rrect(494, 544, 52, 14, 4, fill="white", sw=2.6))
    _road_strip(s, y=584)
    # DRAMATIC EXTENDED AERIAL RESCUE LADDER reaching diagonally high into the upper right sky!
    s.append(poly([(204, 424), (484, 114), (518, 146), (238, 456)], fill="white", sw=3.6))
    for i in range(1, 10):
        t = i / 10.0
        x1 = 204 + (484 - 204) * t
        y1 = 424 + (114 - 424) * t
        x2 = 238 + (518 - 238) * t
        y2 = 456 + (146 - 456) * t
        s.append(line(x1, y1, x2, y2, sw=2.6))
    # Rotating ladder turntable pedestal on rear deck!
    s.append(rrect(176, 404, 78, 52, 8, fill="white", sw=3.4))
    # Long vintage HOOK-AND-LADDER FIRE TRUCK facing LEFT!
    s.append(rrect(86, 424, 116, 128, 14, fill="white", sw=3.8))
    s.append(rrect(104, 442, 66, 52, 8, fill="white", sw=3.0))
    s.append(rrect(202, 456, 266, 96, 10, fill="white", sw=3.8))
    for cx in (232, 314, 396):
        s.append(rrect(cx, 474, 62, 54, 6, fill="white", sw=2.6))
    # Rooftop flashing dome siren & front bumper
    s.append(oval(142, 412, 16, 14, fill="white", sw=3.0))
    _vintage_wheel(s, 148, 562, r=42, spokes=8, sw=3.6)
    _vintage_wheel(s, 396, 562, r=42, spokes=8, sw=3.6)
    return s


def draw_85_parkway_sundae_cruiser():
    s = []
    page_frame(s, "scroll")
    # Sunny park trees & clouds behind the adorable 3-wheeled SUNDAE ICE CREAM TRIKE!
    cloud_scroll(s, 434, 134, scale=0.86, sw=2.4)
    for tx in (96, 504):
        s.append(rrect(tx - 10, 376, 20, 174, 4, fill="white", sw=2.8))
        s.append(oval(tx, 336, 48, 48, fill="white", sw=3.0))
    _road_strip(s, y=584)
    # GIANT CHERRY-TOPPED ICE CREAM SUNDAE BOWL CANOPY riding atop the trike!
    # Scalloped striped umbrella roof over freezer cart
    s.append(poly([(104, 266), (344, 266), (314, 198), (134, 198)], fill="white", sw=3.4))
    for ux in (164, 224, 284):
        s.append(line(ux, 198, ux, 266, sw=2.4))
    s.append(line(224, 266, 224, 396, sw=3.4))
    # Polka-dot insulated freezer box on rear with giant sundae bowl icon!
    s.append(rrect(112, 396, 214, 152, 14, fill="white", sw=3.8))
    # Giant sundae cup drawing on the side of the cart!
    s.append(poly([(174, 456), (264, 456), (244, 514), (194, 514)], fill="white", sw=2.8))
    s.append(oval(198, 444, 22, 20, fill="white", sw=2.6))
    s.append(oval(240, 444, 22, 20, fill="white", sw=2.6))
    s.append(oval(219, 418, 12, 12, fill="white", sw=2.4))
    # Cute three-wheeled vintage SCOOTER-CAB front facing RIGHT!
    s.append(smooth_poly([
        (326, 548), (326, 376), (424, 376), (474, 456), (478, 548),
    ], fill="white", sw=3.8))
    s.append(poly([(344, 396), (414, 396), (446, 456), (344, 456)], fill="white", sw=3.0))
    s.append(oval(476, 486, 16, 16, fill="white", sw=3.2))
    _vintage_wheel(s, 186, 564, r=40, spokes=8, sw=3.6)
    _vintage_wheel(s, 434, 564, r=38, spokes=6, sw=3.6)
    return s


def draw_86_old_town_rescue_engine():
    s = []
    page_frame(s, "double")
    # Speed wind streaks & starburst siren rays flashing above roof!
    for ang in range(-160, -15, 25):
        rad = math.radians(ang)
        s.append(line(392 + math.cos(rad) * 34, 314 + math.sin(rad) * 34,
                      392 + math.cos(rad) * 84, 314 + math.sin(rad) * 84, sw=2.6))
    for ly in (366, 424, 496):
        s.append(line(48, ly, 92, ly, sw=2.8))
    cloud_scroll(s, 164, 134, scale=0.88, sw=2.4)
    _road_strip(s, y=584)
    # Classic 1940s ENCLOSED-CAB RESCUE PUMPER FIRE ENGINE racing RIGHT!
    s.append(rrect(108, 372, 224, 178, 14, fill="white", sw=3.8))
    # Water pump pressure gauges & rescue locker doors!
    for gx in (144, 186, 228):
        s.append(oval(gx, 418, 16, 16, fill="white", sw=2.6))
    s.append(rrect(134, 456, 174, 72, 8, fill="white", sw=3.0))
    s.append(line(221, 456, 221, 528, sw=2.4))
    # Rounded 1940s cab + bulbous hood + flashing dome siren!
    s.append(smooth_poly([
        (332, 550), (332, 344), (424, 344), (456, 426), (512, 444),
        (524, 514), (518, 550),
    ], fill="white", sw=3.8))
    s.append(poly([(348, 366), (414, 366), (438, 428), (348, 428)], fill="white", sw=3.0))
    s.append(rrect(376, 314, 32, 30, 12, fill="white", sw=3.2))  # Flashing beacon
    s.append(oval(512, 476, 16, 16, fill="white", sw=3.2))
    _vintage_wheel(s, 192, 566, r=44, spokes=8, sw=3.6)
    _vintage_wheel(s, 446, 566, r=44, spokes=8, sw=3.6)
    return s


def draw_87_neighborhood_treat_van():
    s = []
    page_frame(s, "corners")
    # Cozy neighborhood houses in background & sidewalk A-frame menu board on right!
    for hx in (74, 244):
        s.append(rrect(hx, 236, 124, 146, 4, fill="white", sw=2.6))
        s.append(poly([(hx - 8, 236), (hx + 62, 174), (hx + 132, 236)], fill="white", sw=2.6))
    # A-frame sidewalk chalkboard sign on right
    s.append(poly([(486, 594), (514, 496), (542, 594)], fill="white", sw=3.0))
    s.append(rrect(496, 516, 36, 44, 4, fill="white", sw=2.2))
    _road_strip(s, y=584)
    # GIANT FROSTED SPRINKLE DOUGHNUT mounted proudly on the bakery treat van roof!
    s.append(oval(266, 266, 68, 68, fill="white", sw=3.8))
    s.append(oval(266, 266, 26, 26, fill="white", sw=3.4))
    for sx, sy, ang in ((232, 232, 35), (296, 228, -30), (308, 274, 50), (224, 286, -45), (266, 212, 10)):
        s.append(rot_oval(sx, sy, 12, 5, ang, fill="white", sw=2.2))
    # Rounded pastel BAKERY TREAT VAN facing LEFT!
    s.append(rrect(86, 336, 376, 224, 44, fill="white", sw=4.0))
    # Driver cab window on left + scalloped bakery service window on right!
    s.append(rrect(108, 366, 78, 86, 16, fill="white", sw=3.2))
    s.append(rrect(212, 366, 218, 92, 14, fill="white", sw=3.2))
    for sx in range(214, 412, 36):
        s.append(arc(sx + 18, 376, 18, 14, 0, 180, sw=2.4))
    # Cute cupcake emblem on lower side door!
    s.append(poly([(288, 498), (344, 498), (334, 536), (298, 536)], fill="white", sw=2.6))
    s.append(oval(316, 488, 28, 16, fill="white", sw=2.6))
    s.append(oval(88, 494, 14, 14, fill="white", sw=3.0))
    _vintage_wheel(s, 174, 566, r=42, spokes=8, sw=3.6)
    _vintage_wheel(s, 384, 566, r=42, spokes=8, sw=3.6)
    return s


def draw_88_classic_siren_fire_rig():
    s = []
    page_frame(s, "double")
    # Crossed heritage FIRE AXES emblem crowning the top behind the rig!
    s.append(line(184, 198, 416, 104, sw=4.0))
    s.append(line(416, 198, 184, 104, sw=4.0))
    s.append(poly([(164, 104), (206, 94), (196, 134), (168, 124)], fill="white", sw=2.8))
    s.append(poly([(436, 104), (394, 94), (404, 134), (432, 124)], fill="white", sw=2.8))
    s.append(line(48, 668, 552, 668, sw=3.6))
    # SYMMETRICAL FRONT-VIEW TOWERING ANTIQUE FIRE RIG PORTRAIT!
    # Wide front tires & sweeping fenders
    s.append(rrect(112, 548, 66, 126, 16, fill="white", sw=3.8))
    s.append(rrect(422, 548, 66, 126, 16, fill="white", sw=3.8))
    s.append(smooth_poly([(94, 556), (112, 466), (194, 466), (194, 556)], fill="white", sw=3.6))
    s.append(smooth_poly([(406, 556), (406, 466), (488, 466), (506, 556)], fill="white", sw=3.6))
    # Tall fire rig cab + split windshield + rooftop dome sirens & central brass bell!
    s.append(rrect(172, 236, 256, 336, 22, fill="white", sw=4.0))
    s.append(rrect(194, 266, 98, 114, 10, fill="white", sw=3.2))
    s.append(rrect(308, 266, 98, 114, 10, fill="white", sw=3.2))
    # Twin flashing rooftop dome beacons + center bell!
    s.append(rrect(198, 198, 36, 38, 14, fill="white", sw=3.2))
    s.append(rrect(366, 198, 36, 38, 14, fill="white", sw=3.2))
    s.append(poly([(276, 236), (300, 184), (324, 236)], fill="white", sw=3.2))
    # Giant vertical slotted brass radiator grille + twin oversized round headlamps!
    s.append(rrect(236, 408, 128, 164, 12, fill="white", sw=3.6))
    for gx in (260, 280, 300, 320, 340):
        s.append(line(gx, 424, gx, 556, sw=2.6))
    for hx in (154, 446):
        s.append(oval(hx, 446, 34, 34, fill="white", sw=3.6))
        s.append(oval(hx, 446, 20, 20, fill="white", sw=2.6))
    # Heavy chrome rescue bumper!
    s.append(rrect(108, 578, 384, 34, 12, fill="white", sw=3.8))
    return s


def draw_89_carnival_gelato_truck():
    s = []
    page_frame(s, "scroll")
    # Towering CARNIVAL FERRIS WHEEL turning joyfully behind the gelato truck!
    s.append(oval(396, 236, 134, 134, fill="white", sw=3.2))
    s.append(oval(396, 236, 96, 96, fill="white", sw=2.2))
    for i in range(8):
        a = math.radians(i * 45)
        gx, gy = 396 + math.cos(a) * 134, 236 + math.sin(a) * 134
        s.append(line(396, 236, gx, gy, sw=2.0))
        s.append(rrect(gx - 14, gy - 10, 28, 22, 6, fill="white", sw=2.4))
    s.append(line(396, 236, 336, 444, sw=3.2))
    s.append(line(396, 236, 456, 444, sw=3.2))
    # Starry carnival bunting upper left
    for sx, sy in ((96, 128), (168, 108), (236, 136)):
        s.append(poly(star_pts(sx, sy, 20, 9, 5), fill="white", sw=2.4))
    _road_strip(s, y=584)
    # Triple-scoop GELATO CUP roof sign!
    s.append(poly([(164, 316), (264, 316), (248, 356), (180, 356)], fill="white", sw=3.2))
    s.append(oval(188, 304, 24, 22, fill="white", sw=3.0))
    s.append(oval(240, 304, 24, 22, fill="white", sw=3.0))
    s.append(oval(214, 276, 24, 22, fill="white", sw=3.0))
    # Circus-striped vintage Italian GELATO TRUCK facing RIGHT!
    s.append(rrect(86, 356, 384, 202, 20, fill="white", sw=4.0))
    # Bold vertical carnival stripes along lower body!
    for sx in range(118, 378, 36):
        s.append(line(sx, 466, sx, 556, sw=2.4))
    s.append(rrect(114, 382, 228, 82, 10, fill="white", sw=3.2))
    s.append(rrect(366, 382, 82, 82, 12, fill="white", sw=3.2))
    s.append(oval(472, 496, 16, 16, fill="white", sw=3.2))
    _vintage_wheel(s, 174, 566, r=42, spokes=8, sw=3.6)
    _vintage_wheel(s, 398, 566, r=42, spokes=8, sw=3.6)
    return s


def draw_90_heroic_vintage_pumper():
    s = []
    page_frame(s, "double")
    # Dramatic arching water spray stream & billowing steam clouds!
    for px, py, pr in ((216, 148, 22), (268, 126, 28), (326, 118, 24)):
        s.append(oval(px, py, pr, pr * 0.78, fill="white", sw=2.4))
    # Water arc spraying cleanly to upper right!
    s.append(ribbon([(386, 344), (446, 244), (528, 224)], [8, 14, 20], fill="white", sw=2.8))
    _road_strip(s, y=584)
    # ANTIQUE 1900s VERTICAL STEAM-BOILER FIRE PUMPER ENGINE facing RIGHT!
    # Tall gleaming copper cylindrical VERTICAL STEAM BOILER dome at rear left!
    s.append(rrect(134, 246, 118, 266, 26, fill="white", sw=4.0))
    s.append(rrect(168, 178, 50, 72, 10, fill="white", sw=3.4))  # Boiler chimney stack
    for by in (296, 356, 416, 466):
        s.append(line(134, by, 252, by, sw=2.6))
    # Heavy swan-neck iron pumper frame, high driver bench & brass water pump!
    s.append(poly([(104, 512), (484, 512), (484, 544), (104, 544)], fill="white", sw=3.8))
    s.append(rrect(274, 396, 106, 116, 12, fill="white", sw=3.6))  # Brass pump chamber
    s.append(oval(327, 376, 34, 26, fill="white", sw=3.4))         # Brass pressure dome
    # High antique coachman seat + vintage brass lantern on right!
    s.append(rrect(404, 376, 72, 136, 10, fill="white", sw=3.6))
    s.append(rrect(404, 344, 62, 34, 8, fill="white", sw=3.2))
    s.append(oval(488, 392, 16, 18, fill="white", sw=3.0))
    # Huge antique artillery spoked carriage wheels!
    _vintage_wheel(s, 186, 548, r=58, spokes=12, sw=3.8)
    _vintage_wheel(s, 434, 558, r=46, spokes=10, sw=3.6)
    return s


# ===========================================================================
# CATEGORY 10: CLASSIC GRAND PRIX RACERS (91 - 100)
# ===========================================================================

def draw_91_1955_grand_prix_racer():
    s = []
    page_frame(s, "double")
    # Giant crossed CHECKERED VICTORY FLAGS behind the 1955 Grand Prix Racer!
    s.append(line(124, 366, 294, 124, sw=3.6))
    s.append(line(476, 366, 306, 124, sw=3.6))
    s.append(poly([(284, 138), (154, 106), (132, 188), (262, 222)], fill="white", sw=3.2))
    s.append(poly([(316, 138), (446, 106), (468, 188), (338, 222)], fill="white", sw=3.2))
    _road_strip(s, y=584)
    # Iconic 1955 CIGAR-BODY OPEN-WHEEL GRAND PRIX RACER facing RIGHT!
    s.append(smooth_poly([
        (82, 476), (118, 424), (218, 412), (314, 424), (476, 444),
        (524, 486), (512, 534), (112, 534), (82, 512),
    ], fill="white", sw=4.0))
    # Aerodynamic headrest fairing, mini curved windscreen & racing driver helmet!
    s.append(smooth_poly([(136, 426), (186, 376), (226, 416)], fill="white", sw=3.4))
    s.append(oval(248, 396, 22, 22, fill="white", sw=3.4))
    s.append(oval(260, 394, 10, 8, fill="white", sw=2.4))
    s.append(line(292, 424, 274, 384, sw=3.2))
    # Classic horizontal chrome side exhaust pipe + oval racing number roundel!
    s.append(rrect(126, 486, 224, 16, 8, fill="white", sw=3.2))
    s.append(oval(326, 456, 32, 24, fill="white", sw=3.0))
    for vx in (386, 408, 430, 452):
        s.append(line(vx, 454, vx, 502, sw=2.4))
    # Exposed wide wire-spoke Grand Prix wheels!
    _vintage_wheel(s, 152, 542, r=52, spokes=10, sw=3.8)
    _vintage_wheel(s, 442, 546, r=48, spokes=10, sw=3.8)
    return s


def draw_92_checkered_flag_roadster():
    s = []
    page_frame(s, "corners")
    # Grand overhead CHECKERED FINISH LINE GANTRY ARCH spanning the track!
    s.append(rrect(58, 148, 32, 436, 6, fill="white", sw=3.4))
    s.append(rrect(510, 148, 32, 436, 6, fill="white", sw=3.4))
    s.append(rrect(58, 128, 484, 72, 8, fill="white", sw=3.6))
    # Checkered grid cells across gantry banner!
    s.append(line(58, 164, 542, 164, sw=2.4))
    for cx in range(106, 514, 48):
        s.append(line(cx, 128, cx, 200, sw=2.4))
    # Celebration confetti stars fluttering under the finish gantry!
    for sx, sy, sr in ((156, 266, 22), (264, 244, 24), (366, 268, 22), (446, 246, 20)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.44, 5), fill="white", sw=2.4))
    _road_strip(s, y=584)
    # Sleek vintage CHECKERED FLAG RACE ROADSTER blasting LEFT under the finish arch!
    s.append(smooth_poly([
        (96, 518), (112, 466), (242, 444), (344, 434), (446, 412),
        (502, 456), (496, 534), (104, 534),
    ], fill="white", sw=4.0))
    # Racing driver + raked aero screen + twin racing stripe
    s.append(oval(338, 412, 22, 22, fill="white", sw=3.2))
    s.append(line(304, 438, 322, 396, sw=3.2))
    s.append(rrect(176, 484, 186, 18, 6, fill="white", sw=2.8))
    _vintage_wheel(s, 174, 548, r=46, spokes=10, sw=3.6)
    _vintage_wheel(s, 424, 544, r=50, spokes=10, sw=3.6)
    return s


def draw_93_silver_arrow_classic():
    s = []
    page_frame(s, "double")
    # Dramatic geometric SUNBURST speed rays & wind streaks behind the 1930s Silver Arrow!
    for ly in (224, 286, 356, 424):
        s.append(line(366, ly, 542, ly, sw=2.4))
    cloud_scroll(s, 174, 136, scale=0.9, sw=2.6)
    _road_strip(s, y=584)
    # Ultra-sleek 1930s STREAMLINED ENCLOSED-FENDER SILVER ARROW RECORD CAR facing LEFT!
    s.append(smooth_poly([
        (68, 526), (96, 456), (206, 424), (318, 412), (456, 424),
        (528, 476), (522, 544), (78, 544),
    ], fill="white", sw=4.0))
    # Teardrop glass speed-record canopy + sweeping dorsal tailfin!
    s.append(smooth_poly([(242, 424), (288, 362), (376, 366), (464, 428)], fill="white", sw=3.6))
    s.append(line(334, 364, 344, 424, sw=2.6))
    # Sweeping teardrop aerodynamic wheel spats covering half the wheels!
    s.append(arc(166, 548, 58, 52, 180, 180, sw=3.8))
    s.append(arc(426, 548, 58, 52, 180, 180, sw=3.8))
    # Iconic sculpted side chrome arrow spear!
    s.append(poly([(104, 488), (476, 466), (476, 496), (104, 504)], fill="white", sw=2.8))
    _vintage_wheel(s, 166, 554, r=42, spokes=8, sw=3.4)
    _vintage_wheel(s, 426, 554, r=42, spokes=8, sw=3.4)
    return s


def draw_94_monaco_heritage_racer():
    s = []
    page_frame(s, "scroll")
    # MONACO HARBOR coastline with moored luxury sailboats, palm trees & stone harbor wall!
    _palm_tree(s, 86, 424, 114, 174, sw=2.8)
    _palm_tree(s, 514, 424, 486, 184, sw=2.8)
    s.append(line(48, 376, 552, 376, sw=2.6))
    # Moored harbor yachts
    for yx, yy in ((214, 344), (366, 336)):
        s.append(poly([(yx - 44, yy), (yx + 44, yy), (yx + 32, yy + 22), (yx - 32, yy + 22)], fill="white", sw=2.8))
        s.append(poly([(yx, yy - 4), (yx, yy - 76), (yx + 34, yy - 4)], fill="white", sw=2.6))
    # Curved Monaco harbor stone seawall & checkered race curb blocks!
    s.append(rrect(48, 412, 504, 44, 4, fill="white", sw=3.2))
    for cx in range(72, 528, 48):
        s.append(line(cx, 412, cx, 456, sw=2.4))
    _road_strip(s, y=584)
    # Classic Monaco Heritage Racer speeding RIGHT past the seawall!
    s.append(smooth_poly([
        (92, 504), (132, 444), (242, 436), (344, 446), (484, 466),
        (518, 506), (506, 544), (102, 544),
    ], fill="white", sw=4.0))
    s.append(oval(246, 418, 22, 22, fill="white", sw=3.2))
    s.append(oval(346, 488, 30, 22, fill="white", sw=2.8))
    _vintage_wheel(s, 156, 554, r=48, spokes=10, sw=3.8)
    _vintage_wheel(s, 444, 556, r=46, spokes=10, sw=3.8)
    return s


def draw_95_wire_wheel_speedster():
    s = []
    page_frame(s, "double")
    # Perspective race track lines rushing past the viewer!
    s.append(line(48, 636, 552, 636, sw=3.4))
    s.append(line(174, 424, 48, 686, sw=2.8))
    s.append(line(426, 424, 552, 686, sw=2.8))
    cloud_scroll(s, 164, 134, scale=0.84, sw=2.4)
    cloud_scroll(s, 436, 134, scale=0.84, sw=2.4)
    # SYMMETRICAL FRONT-VIEW OPEN-WHEEL GRAND PRIX RACER CHARGING STRAIGHT AT VIEWER!
    # Tall exposed vintage racing tires on far left & right + double-wishbone suspension arms!
    for tx in (86, 448):
        s.append(rrect(tx, 396, 66, 246, 20, fill="white", sw=4.0))
        for ty in range(426, 624, 28):
            s.append(line(tx + 8, ty, tx + 58, ty, sw=2.6))
    # Exposed chrome wishbone suspension struts!
    s.append(line(152, 476, 226, 466, sw=3.6))
    s.append(line(152, 544, 224, 544, sw=3.6))
    s.append(line(374, 466, 448, 476, sw=3.6))
    s.append(line(376, 544, 448, 544, sw=3.6))
    # Driver helmet & vintage goggles peeking over tiny curved windscreen!
    s.append(oval(300, 314, 38, 38, fill="white", sw=3.6))
    s.append(oval(286, 312, 13, 10, fill="white", sw=2.6))
    s.append(oval(314, 312, 13, 10, fill="white", sw=2.6))
    s.append(arc(300, 368, 56, 32, 180, 180, sw=3.2))
    # Iconic tapered oval cigar fuselage & oval wire-mesh radiator nose grille!
    s.append(oval(300, 476, 94, 128, fill="white", sw=4.0))
    s.append(oval(300, 506, 64, 78, fill="white", sw=3.4))
    for gx in (266, 284, 300, 316, 334):
        s.append(line(gx, 444, gx, 568, sw=2.2))
    for gy in (474, 506, 538):
        s.append(line(244, gy, 356, gy, sw=2.2))
    # Center hood racing number medallion!
    s.append(oval(300, 398, 22, 18, fill="white", sw=2.8))
    return s


def draw_96_trophy_circuit_classic():
    s = []
    page_frame(s, "arch")
    # GIANT GRAND PRIX CHAMPION'S CUP TROPHY standing proudly behind the winning racer!
    # Trophy base plinth
    s.append(rrect(218, 376, 164, 42, 8, fill="white", sw=3.4))
    s.append(rrect(246, 344, 108, 34, 6, fill="white", sw=3.2))
    s.append(rrect(282, 294, 36, 54, 6, fill="white", sw=3.2))
    # Trophy chalice cup & sweeping twin handles!
    s.append(smooth_poly([(212, 156), (388, 156), (356, 296), (244, 296)], fill="white", sw=3.8))
    s.append(arc(218, 224, 42, 48, 90, 180, sw=3.4))
    s.append(arc(382, 224, 42, 48, -90, 180, sw=3.4))
    s.append(poly(star_pts(300, 218, 28, 12, 5), fill="white", sw=2.6))
    # Winner's podium stage line
    s.append(rrect(58, 594, 484, 44, 8, fill="white", sw=3.6))
    # Proud vintage GRAND PRIX WINNER parked in front of the trophy!
    s.append(smooth_poly([
        (96, 506), (132, 456), (256, 444), (366, 456), (484, 474),
        (514, 514), (498, 548), (108, 548),
    ], fill="white", sw=4.0))
    s.append(oval(300, 496, 32, 24, fill="white", sw=3.0))
    _vintage_wheel(s, 164, 558, r=46, spokes=10, sw=3.8)
    _vintage_wheel(s, 436, 558, r=44, spokes=10, sw=3.8)
    return s


def draw_97_vintage_track_champion():
    s = []
    page_frame(s, "double")
    # DRAMATIC TOP-DOWN BIRD'S-EYE VIEW OF A CLASSIC GRAND PRIX RACER ON A CHECKERED RACE TRACK!
    # Vertical race track edges with alternating curb blocks on left & right!
    s.append(rrect(58, 48, 36, 704, 4, fill="white", sw=3.0))
    s.append(rrect(506, 48, 36, 704, 4, fill="white", sw=3.0))
    for cy in range(96, 720, 56):
        s.append(line(58, cy, 94, cy, sw=2.4))
        s.append(line(506, cy, 542, cy, sw=2.4))
    # Checkered start/finish line stripe across the upper track!
    s.append(rrect(94, 134, 412, 44, 2, fill="white", sw=2.8))
    s.append(line(94, 156, 506, 156, sw=2.2))
    for cx in range(134, 494, 40):
        s.append(line(cx, 134, cx, 178, sw=2.2))
    # TOP-DOWN EXPOSED FOUR WHEELS & AXLES!
    s.append(rrect(164, 266, 272, 24, 6, fill="white", sw=3.2))
    s.append(rrect(158, 548, 284, 26, 6, fill="white", sw=3.2))
    for wx, wy in ((136, 224), (416, 224), (128, 502), (420, 502)):
        s.append(rrect(wx, wy, 52, 114, 16, fill="white", sw=3.8))
    # Iconic top-down CIGAR-SHAPED GRAND PRIX CHASSIS streaking straight UP!
    s.append(smooth_poly([
        (300, 184), (356, 256), (374, 444), (344, 636), (300, 678),
        (256, 636), (226, 444), (244, 256),
    ], fill="white", sw=4.0))
    # Open cockpit cutout, steering wheel & driver helmet from directly above!
    s.append(oval(300, 444, 42, 62, fill="white", sw=3.4))
    s.append(oval(300, 466, 26, 28, fill="white", sw=3.2))
    s.append(rrect(272, 408, 56, 12, 5, fill="white", sw=2.8))
    # Hood center stripe & racing number roundel!
    s.append(line(300, 188, 300, 382, sw=3.0))
    s.append(oval(300, 294, 34, 34, fill="white", sw=3.0))
    return s


def draw_98_number_one_grand_prix():
    s = []
    page_frame(s, "corners")
    # Sweeping banked stadium curve lines & speed dust puffs!
    s.extend(open_curve([(48, 366), (264, 296), (552, 274)], sw=3.0))
    s.extend(open_curve([(48, 636), (284, 574), (552, 554)], sw=3.2))
    cloud_scroll(s, 174, 128, scale=0.88, sw=2.4)
    # TWIN VINTAGE GRAND PRIX RACERS battling wheel-to-wheel!
    # Upper-left lead racer #1!
    s.append(smooth_poly([
        (146, 368), (186, 326), (344, 336), (434, 356), (452, 392),
        (434, 418), (156, 418),
    ], fill="white", sw=3.8))
    s.append(oval(266, 314, 18, 18, fill="white", sw=3.0))
    _vintage_wheel(s, 198, 424, r=36, spokes=8, sw=3.4)
    _vintage_wheel(s, 396, 424, r=34, spokes=8, sw=3.4)
    # Lower-right challenger racer #2 drafting right behind!
    s.append(smooth_poly([
        (96, 514), (136, 468), (314, 476), (414, 496), (436, 534),
        (418, 566), (108, 566),
    ], fill="white", sw=3.8))
    s.append(oval(236, 456, 20, 20, fill="white", sw=3.0))
    _vintage_wheel(s, 156, 572, r=40, spokes=8, sw=3.6)
    _vintage_wheel(s, 376, 572, r=38, spokes=8, sw=3.6)
    # Dramatic dust puffs trailing behind tires!
    for dx, dy, dr in ((94, 412, 18), (68, 398, 14), (72, 554, 18)):
        s.append(oval(dx, dy, dr, dr * 0.78, fill="white", sw=2.4))
    return s


def draw_99_classic_pit_lane_racer():
    s = []
    page_frame(s, "double")
    # Retro wooden PIT-LANE GARAGE BAY with hanging "PIT 1" sign, stacked spare tires & vintage fuel pump!
    s.append(rrect(58, 128, 484, 374, 8, fill="white", sw=3.0))
    # Hanging Pit Bay 1 signboard at top center
    s.append(line(224, 128, 224, 168, sw=2.6))
    s.append(line(376, 128, 376, 168, sw=2.6))
    s.append(rrect(194, 168, 212, 58, 8, fill="white", sw=3.2))
    # Vintage globe-top GAS / FUEL PUMP on far left of pit bay!
    s.append(rrect(76, 304, 68, 198, 10, fill="white", sw=3.2))
    s.append(oval(110, 272, 28, 28, fill="white", sw=3.0))
    s.append(rrect(88, 326, 44, 44, 6, fill="white", sw=2.4))
    s.extend(open_curve([(144, 376), (168, 424), (144, 466)], sw=2.8))
    # Stack of 3 spare racing tires on right of pit bay!
    for ty in (448, 412, 376):
        s.append(rrect(448, ty, 78, 32, 10, fill="white", sw=3.0))
    # Garage floor line
    s.append(line(48, 608, 552, 608, sw=3.6))
    # Vintage Grand Prix Racer parked inside the pit lane bay facing LEFT!
    s.append(smooth_poly([
        (114, 544), (138, 496), (264, 476), (366, 466), (464, 488),
        (484, 548), (118, 548),
    ], fill="white", sw=4.0))
    s.append(oval(324, 514, 28, 20, fill="white", sw=2.8))
    _vintage_wheel(s, 178, 566, r=44, spokes=10, sw=3.6)
    _vintage_wheel(s, 412, 566, r=46, spokes=10, sw=3.6)
    return s


def draw_100_golden_era_speedster():
    s = []
    page_frame(s, "medallion")
    # GRAND FINALE: Heroic 1950s Golden Era Champion Racer framed by a VICTORY LAUREL WREATH & STARBURSTS!
    # Sparkling celebration stars around upper arch!
    for sx, sy, sr in ((174, 166, 22), (300, 128, 30), (426, 166, 22)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.44, 5), fill="white", sw=2.8))
    # Symmetrical Victory Laurel Leaves curving along lower medallion rim!
    for i in range(6):
        ang_l = math.radians(150 - i * 16)
        ang_r = math.radians(30 + i * 16)
        lx, ly = 300 + math.cos(ang_l) * 204, 434 + math.sin(ang_l) * 214
        rx, ry = 300 + math.cos(ang_r) * 204, 434 + math.sin(ang_r) * 214
        s.append(rot_oval(lx, ly, 24, 10, math.degrees(ang_l) - 35, fill="white", sw=2.6))
        s.append(rot_oval(rx, ry, 24, 10, math.degrees(ang_r) + 35, fill="white", sw=2.6))
    # Crossed checkered flags crowning upper center behind the speedster!
    s.append(line(184, 344, 316, 184, sw=3.4))
    s.append(line(416, 344, 284, 184, sw=3.4))
    s.append(poly([(308, 196), (206, 174), (192, 236), (294, 256)], fill="white", sw=3.0))
    s.append(poly([(292, 196), (394, 174), (408, 236), (306, 256)], fill="white", sw=3.0))
    # Heroic Golden Era Speedster centered proudly inside the victory medallion!
    s.append(smooth_poly([
        (106, 444), (144, 396), (256, 384), (366, 396), (476, 418),
        (506, 456), (492, 496), (118, 496),
    ], fill="white", sw=4.0))
    s.append(oval(248, 368, 22, 22, fill="white", sw=3.4))
    s.append(rrect(164, 448, 186, 16, 6, fill="white", sw=3.0))
    s.append(oval(336, 424, 28, 22, fill="white", sw=3.0))
    _vintage_wheel(s, 174, 506, r=46, spokes=10, sw=3.8)
    _vintage_wheel(s, 426, 506, r=46, spokes=10, sw=3.8)
    # Victory banner ribbon scroll across bottom of medallion!
    s.append(smooth_poly([(154, 624), (300, 606), (446, 624), (426, 672), (300, 656), (174, 672)], fill="white", sw=3.4))
    return s


PART_2B_ITEMS = [
    ("Sternwheel River Queen", "Paddle Steamboats", draw_76_sternwheel_river_queen),
    ("Delta Excursion Steamer", "Paddle Steamboats", draw_77_delta_excursion_steamer),
    ("Golden Wave Riverboat", "Paddle Steamboats", draw_78_golden_wave_riverboat),
    ("Historic Canal Cruiser", "Paddle Steamboats", draw_79_historic_canal_cruiser),
    ("Majestic Paddle Vessel", "Paddle Steamboats", draw_80_majestic_paddle_vessel),
    ("Retro Ice Cream Truck", "Vintage Service Trucks", draw_81_retro_ice_cream_truck),
    ("Antique Brass Fire Engine", "Vintage Service Trucks", draw_82_antique_brass_fire_engine),
    ("Summer Swirl Cone Van", "Vintage Service Trucks", draw_83_summer_swirl_cone_van),
    ("Heritage Ladder Fire Truck", "Vintage Service Trucks", draw_84_heritage_ladder_fire_truck),
    ("Parkway Sundae Cruiser", "Vintage Service Trucks", draw_85_parkway_sundae_cruiser),
    ("Old Town Rescue Engine", "Vintage Service Trucks", draw_86_old_town_rescue_engine),
    ("Neighborhood Treat Van", "Vintage Service Trucks", draw_87_neighborhood_treat_van),
    ("Classic Siren Fire Rig", "Vintage Service Trucks", draw_88_classic_siren_fire_rig),
    ("Carnival Gelato Truck", "Vintage Service Trucks", draw_89_carnival_gelato_truck),
    ("Heroic Vintage Pumper", "Vintage Service Trucks", draw_90_heroic_vintage_pumper),
    ("1955 Grand Prix Racer", "Classic Grand Prix Racers", draw_91_1955_grand_prix_racer),
    ("Checkered Flag Roadster", "Classic Grand Prix Racers", draw_92_checkered_flag_roadster),
    ("Silver Arrow Classic", "Classic Grand Prix Racers", draw_93_silver_arrow_classic),
    ("Monaco Heritage Racer", "Classic Grand Prix Racers", draw_94_monaco_heritage_racer),
    ("Wire-Wheel Speedster", "Classic Grand Prix Racers", draw_95_wire_wheel_speedster),
    ("Trophy Circuit Classic", "Classic Grand Prix Racers", draw_96_trophy_circuit_classic),
    ("Vintage Track Champion", "Classic Grand Prix Racers", draw_97_vintage_track_champion),
    ("Number One Grand Prix", "Classic Grand Prix Racers", draw_98_number_one_grand_prix),
    ("Classic Pit Lane Racer", "Classic Grand Prix Racers", draw_99_classic_pit_lane_racer),
    ("Golden Era Speedster", "Classic Grand Prix Racers", draw_100_golden_era_speedster),
]
