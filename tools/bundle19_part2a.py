#!/usr/bin/env python3
"""
Medium Bundle 19: Classic Vehicles & Vintage Rides — Part 2A (Drawings 51-75)
Categories:
  51-60: Retro Scooters
  61-70: Farm Tractors & Pickups
  71-75: Paddle Steamboats (first 5)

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


def _lugged_tractor_wheel(s, cx, cy, r=68, lugs=12, sw=3.8):
    """Chunky deep-treaded antique farm tractor wheel."""
    for i in range(lugs):
        a = math.radians(i * (360.0 / lugs))
        lx = cx + math.cos(a) * (r + 4)
        ly = cy + math.sin(a) * (r + 4)
        s.append(rot_oval(lx, ly, 10, 6, math.degrees(a), fill="white", sw=2.6))
    s.append(oval(cx, cy, r, r, fill="white", sw=sw))
    s.append(oval(cx, cy, r * 0.62, r * 0.62, fill="white", sw=3.0))
    for i in range(6):
        a = math.radians(i * 60)
        s.append(line(cx + math.cos(a) * r * 0.22, cy + math.sin(a) * r * 0.22,
                      cx + math.cos(a) * r * 0.62, cy + math.sin(a) * r * 0.62, sw=2.6))
    s.append(oval(cx, cy, r * 0.22, r * 0.22, fill="white", sw=3.0))


def _paddle_wheel(s, cx, cy, r=52, blades=10, sw=3.2):
    """Spoked riverboat wooden paddlewheel."""
    s.append(oval(cx, cy, r, r, fill="white", sw=sw))
    s.append(oval(cx, cy, r * 0.72, r * 0.72, fill="white", sw=2.4))
    for i in range(blades):
        a = math.radians(i * (360.0 / blades))
        s.append(line(cx + math.cos(a) * r * 0.24, cy + math.sin(a) * r * 0.24,
                      cx + math.cos(a) * (r + 8), cy + math.sin(a) * (r + 8), sw=2.6))
    s.append(oval(cx, cy, r * 0.24, r * 0.24, fill="white", sw=2.8))


# ===========================================================================
# CATEGORY 6: RETRO SCOOTERS (51 - 60)
# ===========================================================================

def draw_51_italian_piazza_scooter():
    s = []
    page_frame(s, "arch")
    # Classic Italian piazza cypress trees & stone fountain behind!
    for cx in (112, 488):
        s.append(rrect(cx - 8, 392, 16, 134, 4, fill="white", sw=2.6))
        s.append(oval(cx, 314, 28, 102, fill="white", sw=3.0))
    # Tiered piazza fountain in center background
    s.append(rrect(216, 444, 168, 28, 8, fill="white", sw=2.8))
    s.append(rrect(282, 356, 36, 90, 6, fill="white", sw=2.8))
    s.append(oval(300, 356, 56, 16, fill="white", sw=2.8))
    s.append(arc(266, 336, 32, 42, 180, 180, sw=2.4))
    s.append(arc(334, 336, 32, 42, 180, 180, sw=2.4))
    # Cobblestone piazza floor
    s.append(line(48, 594, 552, 594, sw=3.4))
    for cx in range(84, 516, 72):
        s.append(rrect(cx, 616, 44, 14, 5, fill="white", sw=2.2))
    # Classic Vespa step-through retro scooter facing RIGHT!
    # Rear teardrop side cowl + floorboard + sweeping curved leg shield!
    s.append(smooth_poly([
        (124, 526), (138, 456), (226, 434), (274, 466), (288, 534),
        (364, 534), (376, 412), (402, 376), (424, 384), (412, 486),
        (396, 554), (264, 558), (136, 548),
    ], fill="white", sw=3.8))
    # Ribbed contoured leather saddle seat & rear spare tire rack!
    s.append(smooth_poly([(176, 442), (192, 410), (288, 412), (298, 446)], fill="white", sw=3.4))
    s.append(rrect(98, 444, 34, 62, 10, fill="white", sw=3.2))
    # Curved handlebars, round chrome headlamp & wing mirror!
    s.append(rrect(366, 346, 58, 28, 12, fill="white", sw=3.4))
    s.append(oval(426, 360, 18, 18, fill="white", sw=3.2))
    s.append(line(384, 346, 366, 306, sw=2.8))
    s.append(oval(358, 302, 16, 12, fill="white", sw=2.8))
    # Sweeping front mudguard & compact whitewall scooter wheels!
    s.append(arc(432, 548, 54, 48, 195, 145, sw=3.6))
    _vintage_wheel(s, 188, 556, r=36, spokes=6, sw=3.4)
    _vintage_wheel(s, 432, 556, r=36, spokes=6, sw=3.4)
    return s


def draw_52_classic_seaside_vespa():
    s = []
    page_frame(s, "double")
    # Sunny coastal sea horizon, gentle waves, rising sun & seagulls!
    s.append(arc(134, 444, 58, 58, 180, 180, sw=3.0))
    s.append(line(48, 444, 552, 444, sw=2.8))
    s.extend(open_curve([(48, 476), (144, 464), (254, 486), (366, 466), (476, 486), (552, 472)], sw=2.4))
    for gx, gy in ((256, 134), (344, 114), (446, 146)):
        s.extend(open_curve([(gx - 24, gy + 6), (gx - 10, gy - 8), (gx, gy + 4), (gx + 10, gy - 8), (gx + 24, gy + 6)], sw=2.4))
    # Beach boardwalk promenade floor
    s.append(line(48, 594, 552, 594, sw=3.6))
    # Striped beach umbrella strapped behind the Vespa sidecar!
    s.append(line(174, 444, 146, 244, sw=3.4))
    s.append(poly([(76, 266), (146, 212), (224, 256)], fill="white", sw=3.4))
    s.append(line(146, 212, 114, 262, sw=2.4))
    s.append(line(146, 212, 184, 258, sw=2.4))
    # Classic Vespa scooter + sleek torpedo SIDECAR attached in front-foreground!
    # Main Vespa behind
    s.append(smooth_poly([
        (134, 524), (156, 456), (256, 448), (288, 526), (368, 526),
        (384, 396), (416, 384), (412, 544), (144, 544),
    ], fill="white", sw=3.6))
    s.append(rrect(368, 356, 56, 26, 10, fill="white", sw=3.2))
    s.append(oval(426, 368, 16, 16, fill="white", sw=3.0))
    # Sleek bullet-nose SIDECAR pod with mini curved windscreen!
    s.append(smooth_poly([
        (178, 556), (194, 484), (274, 476), (376, 484), (474, 514),
        (488, 544), (446, 566), (196, 566),
    ], fill="white", sw=3.8))
    s.append(poly([(344, 482), (372, 434), (386, 438), (360, 484)], fill="white", sw=3.0))
    s.append(oval(476, 522, 14, 12, fill="white", sw=2.8))
    # Three scooter + sidecar wheels!
    _vintage_wheel(s, 174, 564, r=34, spokes=6, sw=3.4)
    _vintage_wheel(s, 334, 568, r=36, spokes=6, sw=3.6)
    _vintage_wheel(s, 448, 564, r=32, spokes=6, sw=3.2)
    return s


def draw_53_boulevard_retro_moped():
    s = []
    page_frame(s, "corners")
    # Classic Paris boulevard wrought-iron streetlamp & clouds!
    cloud_scroll(s, 164, 134, scale=0.88, sw=2.6)
    cloud_scroll(s, 424, 152, scale=0.82, sw=2.4)
    s.append(rrect(496, 212, 14, 372, 4, fill="white", sw=2.8))
    s.append(poly([(476, 212), (530, 212), (522, 158), (484, 158)], fill="white", sw=2.8))
    s.append(poly([(472, 158), (503, 132), (534, 158)], fill="white", sw=2.8))
    _road_strip(s, y=584)
    # Slim vintage European step-through MOPED facing LEFT!
    # Rear luggage carrier & wire-spoked large wheels
    _vintage_wheel(s, 172, 544, r=46, spokes=10, sw=3.4)
    _vintage_wheel(s, 422, 544, r=46, spokes=10, sw=3.4)
    # Curved fenders over large moped wheels
    s.append(arc(172, 544, 56, 56, 185, 165, sw=3.6))
    s.append(arc(422, 544, 56, 56, 190, 165, sw=3.6))
    # Slim tubular step-through moped frame, teardrop engine shroud & exhaust!
    s.append(ribbon([(416, 486), (344, 496), (264, 514), (208, 412)], [14, 16, 14, 12], fill="white", sw=3.6))
    s.append(rrect(272, 516, 68, 36, 12, fill="white", sw=3.2))  # Moped motor + pedal crank
    s.append(oval(304, 536, 16, 16, fill="white", sw=2.6))
    s.append(rrect(368, 456, 94, 16, 6, fill="white", sw=3.0))   # Rear chrome rack
    # Sprung leather bicycle-style moped saddle
    s.append(smooth_poly([(334, 444), (356, 424), (416, 428), (404, 452)], fill="white", sw=3.2))
    # Tall swept-back chrome handlebars & front headlamp!
    s.append(line(172, 544, 218, 346, sw=4.0))
    s.append(line(218, 346, 268, 336, sw=3.6))
    s.append(oval(184, 386, 18, 16, fill="white", sw=3.2))
    # Woven front wicker BASKET overflowing with French baguette & daisies!
    s.append(rot_oval(126, 364, 14, 44, -22, fill="white", sw=2.8))  # Baguette!
    _daisy_flower(s, 158, 364, r=18, sw=2.2)
    s.append(poly([(106, 392), (178, 392), (168, 456), (116, 456)], fill="white", sw=3.2))
    for bx in (128, 142, 156):
        s.append(line(bx, 394, bx, 454, sw=1.8))
    s.append(line(112, 424, 172, 424, sw=1.8))
    return s


def draw_54_windshield_city_scooter():
    s = []
    page_frame(s, "double")
    # Flanking European café striped awnings on left and right!
    s.append(poly([(48, 112), (184, 112), (174, 166), (48, 166)], fill="white", sw=3.0))
    s.append(poly([(416, 112), (552, 112), (552, 166), (426, 166)], fill="white", sw=3.0))
    for ax in (82, 116, 150, 450, 484, 518):
        s.append(line(ax, 112, ax, 166, sw=2.2))
    # Side café round tables peeking behind scooter
    for tx in (104, 496):
        s.append(rrect(tx - 42, 476, 84, 14, 6, fill="white", sw=2.6))
        s.append(rrect(tx - 6, 490, 12, 134, 4, fill="white", sw=2.6))
        s.append(rrect(tx - 26, 616, 52, 12, 4, fill="white", sw=2.6))
    s.append(line(48, 636, 552, 636, sw=3.4))
    # SYMMETRICAL FRONT-VIEW CLASSIC WINDSHIELD SCOOTER PORTRAIT!
    # Tall clear rounded plexiglass WINDSHIELD!
    s.append(rrect(212, 148, 176, 174, 48, fill="white", sw=3.6))
    s.append(line(242, 184, 278, 158, sw=2.2))
    s.append(line(248, 206, 294, 172, sw=2.2))
    # Wide handlebars with rubber grips & flanking round mirrors!
    s.append(rrect(164, 304, 272, 28, 12, fill="white", sw=3.6))
    s.append(rrect(136, 306, 36, 24, 8, fill="white", sw=3.2))
    s.append(rrect(428, 306, 36, 24, 8, fill="white", sw=3.2))
    s.append(line(208, 304, 182, 254, sw=3.0))
    s.append(line(392, 304, 418, 254, sw=3.0))
    s.append(oval(172, 244, 24, 20, fill="white", sw=3.2))
    s.append(oval(428, 244, 24, 20, fill="white", sw=3.2))
    # Iconic handlebar-mounted round headlamp!
    s.append(oval(300, 318, 36, 36, fill="white", sw=3.8))
    s.append(oval(300, 318, 22, 22, fill="white", sw=2.6))
    # Wide flaring Vespa leg shield with center chrome horncast & badge!
    s.append(smooth_poly([
        (214, 344), (386, 344), (416, 486), (394, 578), (206, 578), (184, 486),
    ], fill="white", sw=3.8))
    s.append(rrect(282, 366, 36, 98, 12, fill="white", sw=3.0))
    s.append(oval(300, 396, 12, 12, fill="white", sw=2.2))
    for hy in (424, 436, 448):
        s.append(line(290, hy, 310, hy, sw=2.2))
    # Front mudguard & chunky front tire!
    s.append(smooth_poly([(256, 534), (274, 486), (326, 486), (344, 534)], fill="white", sw=3.4))
    s.append(rrect(272, 526, 56, 134, 18, fill="white", sw=3.8))
    for ty in (566, 594, 622):
        s.append(line(280, ty, 320, ty, sw=2.4))
    return s


def draw_55_vintage_espresso_ride():
    s = []
    page_frame(s, "scroll")
    # Steaming café bistro scalloped awning across top left!
    s.append(poly([(48, 96), (376, 96), (356, 158), (48, 158)], fill="white", sw=3.2))
    for sx in range(48, 348, 50):
        s.append(arc(sx + 25, 158, 25, 18, 0, 180, sw=2.8))
    cloud_scroll(s, 456, 138, scale=0.82, sw=2.4)
    _road_strip(s, y=584)
    # Charming Espresso Delivery Scooter facing RIGHT with rear insulated ESPRESSO CARGO BOX!
    # Boxy rear café cargo chest topped with a giant steaming espresso cup sculpture!
    s.append(rrect(86, 336, 146, 134, 12, fill="white", sw=3.8))
    for bx in (118, 158, 198):
        s.append(line(bx, 336, bx, 470, sw=2.2))
    s.append(rrect(104, 366, 110, 74, 8, fill="white", sw=3.0))
    # Giant espresso cup & saucer atop the cargo box!
    s.append(oval(159, 334, 46, 10, fill="white", sw=2.8))
    s.append(poly([(128, 276), (190, 276), (180, 330), (138, 330)], fill="white", sw=3.2))
    s.append(arc(192, 302, 16, 16, -90, 180, sw=3.0))
    for sx in (144, 162, 178):
        s.extend(open_curve([(sx, 266), (sx - 8, 246), (sx + 8, 226), (sx, 206)], sw=2.4))
    # Main scooter frame, seat & front curved shield
    s.append(smooth_poly([
        (146, 526), (242, 466), (274, 526), (368, 526), (388, 392),
        (422, 392), (412, 548), (156, 548),
    ], fill="white", sw=3.8))
    s.append(rrect(244, 434, 84, 34, 12, fill="white", sw=3.4))
    s.append(rrect(372, 356, 58, 26, 12, fill="white", sw=3.4))
    s.append(oval(432, 368, 16, 16, fill="white", sw=3.2))
    s.append(arc(438, 548, 50, 44, 195, 145, sw=3.4))
    _vintage_wheel(s, 186, 558, r=36, spokes=6, sw=3.4)
    _vintage_wheel(s, 438, 558, r=36, spokes=6, sw=3.4)
    return s


def draw_56_sunny_promenade_scooter():
    s = []
    page_frame(s, "double")
    # Radiant seaside sunburst rays & swaying palm tree on left!
    s.append(arc(466, 376, 76, 76, 180, 180, sw=3.2))
    for ang in range(-170, -5, 22):
        rad = math.radians(ang)
        s.append(line(466 + math.cos(rad) * 86, 376 + math.sin(rad) * 86,
                      466 + math.cos(rad) * 144, 376 + math.sin(rad) * 144, sw=2.4))
    _palm_tree(s, 96, 584, 124, 244, sw=3.0)
    _road_strip(s, y=584)
    # Classic 1960s MOD-STYLE RETRO SCOOTER facing RIGHT with quadruple chrome mirrors & bullseye roundel!
    s.append(smooth_poly([
        (162, 524), (176, 452), (264, 436), (308, 472), (318, 534),
        (392, 534), (404, 404), (434, 394), (428, 552), (174, 552),
    ], fill="white", sw=3.8))
    # Mod target bullseye roundel on rear panel!
    s.append(oval(224, 494, 30, 30, fill="white", sw=3.0))
    s.append(oval(224, 494, 18, 18, fill="white", sw=2.4))
    s.append(oval(224, 494, 7, 7, fill="white", sw=2.0))
    # Contoured seat + tall whip antenna with checkered pennant flag!
    s.append(rrect(218, 408, 98, 30, 12, fill="white", sw=3.4))
    s.append(line(174, 456, 144, 294, sw=2.8))
    s.append(poly([(144, 294), (206, 314), (150, 336)], fill="white", sw=2.6))
    # Iconic MOD QUAD CHROME WING MIRRORS fanning out from handlebars + twin rally fog lamps!
    s.append(rrect(396, 356, 54, 26, 10, fill="white", sw=3.4))
    for mx, my in ((378, 298), (412, 282), (452, 292), (484, 318)):
        s.append(line(422, 356, mx, my, sw=2.4))
        s.append(oval(mx, my, 15, 12, fill="white", sw=2.6))
    s.append(oval(456, 370, 16, 16, fill="white", sw=3.2))
    s.append(oval(446, 444, 14, 14, fill="white", sw=2.8))
    s.append(oval(444, 478, 14, 14, fill="white", sw=2.8))
    _vintage_wheel(s, 224, 558, r=36, spokes=8, sw=3.4)
    _vintage_wheel(s, 458, 558, r=36, spokes=8, sw=3.4)
    return s


def draw_57_heritage_chrome_moped():
    s = []
    page_frame(s, "clean")
    # Checkered vintage festival pennant string across upper sky!
    s.extend(open_curve([(56, 134), (214, 182), (386, 182), (544, 134)], sw=2.8))
    for px, py in ((118, 156), (196, 174), (276, 182), (356, 180), (436, 168), (496, 150)):
        s.append(poly([(px - 20, py), (px + 20, py), (px, py + 44)], fill="white", sw=2.6))
    _road_strip(s, y=584)
    # 1960s Café-style Heritage Chrome Moped facing RIGHT with teardrop fuel tank & chrome exhaust!
    _vintage_wheel(s, 156, 536, r=54, spokes=10, sw=3.6)
    _vintage_wheel(s, 444, 536, r=54, spokes=10, sw=3.6)
    s.append(arc(156, 536, 66, 66, 195, 145, sw=3.4))
    s.append(arc(444, 536, 66, 66, 200, 145, sw=3.4))
    # Chrome horizontal torpedo exhaust pipe along lower left!
    s.append(smooth_poly([(114, 548), (294, 532), (308, 554), (118, 566)], fill="white", sw=3.2))
    # Ribbed air-cooled engine block & tubular cradle frame
    s.append(rrect(256, 468, 86, 68, 10, fill="white", sw=3.4))
    for fy in (482, 496, 510, 524):
        s.append(line(266, fy, 332, fy, sw=2.2))
    # Iconic sculpted TEARDROP CHROME FUEL TANK & café hump saddle!
    s.append(smooth_poly([(272, 424), (314, 384), (392, 388), (404, 434), (288, 452)], fill="white", sw=3.8))
    s.append(oval(346, 412, 26, 10, fill="white", sw=2.4))
    s.append(smooth_poly([(144, 444), (168, 412), (274, 424), (268, 456), (144, 464)], fill="white", sw=3.6))
    # Telescopic front fork, speedometer & bullet headlamp!
    s.append(line(444, 536, 386, 338, sw=4.2))
    s.append(line(386, 338, 342, 348, sw=3.6))
    s.append(oval(422, 384, 24, 18, fill="white", sw=3.4))
    s.append(oval(392, 326, 14, 14, fill="white", sw=2.6))
    return s


def draw_58_riviera_coastal_scooter():
    s = []
    page_frame(s, "double")
    # Scenic terraced Riviera cliffside villas & arched viaduct overlooking coastal sailboats!
    # Distant cliff & stacked Mediterranean villas upper left
    s.append(poly([(48, 384), (48, 224), (176, 256), (264, 384)], fill="white", sw=3.0))
    for vx, vy, vw, vh in ((64, 174, 56, 62), (126, 198, 52, 64), (84, 246, 66, 56)):
        s.append(rrect(vx, vy, vw, vh, 4, fill="white", sw=2.6))
        s.append(poly([(vx - 4, vy), (vx + vw / 2, vy - 22), (vx + vw + 4, vy)], fill="white", sw=2.6))
    # Ocean cove & two sailboats on right background
    s.append(line(242, 384, 552, 384, sw=2.8))
    for sx, sy in ((356, 366), (476, 356)):
        s.append(poly([(sx - 28, sy), (sx + 28, sy), (sx + 20, sy + 14), (sx - 20, sy + 14)], fill="white", sw=2.4))
        s.append(poly([(sx, sy - 4), (sx, sy - 48), (sx + 24, sy - 4)], fill="white", sw=2.4))
    # Sweeping curved coastal cliffside ribbon road climbing gently right-to-left!
    s.append(poly([(48, 566), (552, 476), (552, 654), (48, 704)], fill="white", sw=3.2))
    # Low stone cliffside guardrail posts along ocean edge
    for px, py in ((104, 554), (194, 538), (284, 522), (374, 506), (464, 490)):
        s.append(rrect(px, py - 24, 18, 26, 4, fill="white", sw=2.4))
    # Joyful Riviera Scooter cruising LEFT along the scenic road with fluttering scarf!
    s.append(ribbon([(332, 424), (396, 408), (448, 434)], [10, 10, 8], fill="white", sw=2.6))
    s.append(smooth_poly([
        (414, 554), (396, 486), (314, 466), (274, 504), (264, 564),
        (194, 574), (184, 456), (156, 444), (166, 586), (404, 576),
    ], fill="white", sw=3.8))
    s.append(rrect(286, 444, 88, 28, 10, fill="white", sw=3.2))
    s.append(rrect(152, 412, 54, 24, 10, fill="white", sw=3.2))
    s.append(oval(146, 424, 16, 16, fill="white", sw=3.0))
    _vintage_wheel(s, 366, 584, r=36, spokes=6, sw=3.4)
    _vintage_wheel(s, 148, 594, r=36, spokes=6, sw=3.4)
    return s


def draw_59_old_town_cruiser_bike():
    s = []
    page_frame(s, "corners")
    # Old-town storybook clocktower & timber rooftops in background
    s.append(rrect(246, 148, 108, 286, 4, fill="white", sw=2.8))
    s.append(poly([(238, 148), (300, 74), (362, 148)], fill="white", sw=3.0))
    s.append(oval(300, 212, 32, 32, fill="white", sw=2.6))
    s.append(line(300, 212, 300, 190, sw=2.4))
    s.append(line(300, 212, 318, 212, sw=2.4))
    s.append(poly([(56, 434), (56, 266), (134, 206), (212, 266), (212, 434)], fill="white", sw=2.6))
    s.append(poly([(388, 434), (388, 256), (466, 196), (544, 256), (544, 434)], fill="white", sw=2.6))
    _road_strip(s, y=594)
    # Vintage Motor-Cruiser Bike facing LEFT with big leather SADDLEBAG & twin spring fork!
    _vintage_wheel(s, 162, 546, r=56, spokes=10, sw=3.6)
    _vintage_wheel(s, 438, 546, r=56, spokes=10, sw=3.6)
    s.append(arc(162, 546, 68, 68, 185, 165, sw=3.6))
    s.append(arc(438, 546, 68, 68, 190, 165, sw=3.6))
    # Heavy cruiser frame + big central V-twin vintage motor!
    s.append(rrect(254, 456, 94, 84, 14, fill="white", sw=3.6))
    s.append(rot_oval(282, 488, 18, 28, -22, fill="white", sw=2.6))
    s.append(rot_oval(322, 488, 18, 28, 22, fill="white", sw=2.6))
    # Buckled leather saddlebag strapped over rear wheel!
    s.append(rrect(386, 434, 96, 76, 12, fill="white", sw=3.6))
    s.append(rrect(384, 434, 100, 28, 10, fill="white", sw=3.2))
    s.append(rrect(412, 452, 14, 24, 3, fill="white", sw=2.4))
    s.append(rrect(448, 452, 14, 24, 3, fill="white", sw=2.4))
    # Curved cruiser tank, low spring saddle, wide handlebars & bullet headlamp!
    s.append(smooth_poly([(212, 412), (242, 378), (324, 396), (316, 436), (218, 436)], fill="white", sw=3.6))
    s.append(smooth_poly([(324, 424), (356, 404), (398, 412), (384, 444)], fill="white", sw=3.4))
    s.append(line(162, 546, 224, 344, sw=4.2))
    s.append(line(224, 344, 278, 356, sw=3.8))
    s.append(oval(176, 392, 24, 20, fill="white", sw=3.4))
    return s


def draw_60_retro_festival_scooter():
    s = []
    page_frame(s, "scroll")
    # Giant festive bouquet of 5 floating BALLOONS tied to the scooter's rear rack!
    for bx, by, br in ((96, 198, 30), (156, 152, 34), (222, 184, 32), (124, 266, 28), (192, 256, 28)):
        s.append(line(bx, by + br, 168, 448, sw=2.2))
        s.append(oval(bx, by, br, br * 1.18, fill="white", sw=3.0))
    # Sparkling confetti stars across upper right sky!
    for sx, sy, sr in ((344, 134, 24), (446, 168, 28), (496, 268, 22), (376, 244, 18)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.44, 5), fill="white", sw=2.6))
    _road_strip(s, y=584)
    # Festive Celebration Scooter facing RIGHT with flower garland on handlebars!
    s.append(smooth_poly([
        (144, 526), (162, 456), (254, 442), (294, 476), (304, 534),
        (382, 534), (394, 404), (424, 396), (416, 552), (154, 552),
    ], fill="white", sw=3.8))
    s.append(rrect(204, 412, 92, 28, 12, fill="white", sw=3.4))
    s.append(rrect(384, 358, 56, 26, 10, fill="white", sw=3.4))
    s.append(oval(442, 372, 16, 16, fill="white", sw=3.2))
    # Cheerful daisy flower wreath draping the front shield!
    _daisy_flower(s, 416, 434, r=20, sw=2.4)
    _daisy_flower(s, 436, 474, r=18, sw=2.4)
    _daisy_flower(s, 212, 496, r=22, sw=2.4)
    _vintage_wheel(s, 206, 560, r=36, spokes=6, sw=3.4)
    _vintage_wheel(s, 446, 560, r=36, spokes=6, sw=3.4)
    return s


# ===========================================================================
# CATEGORY 7: FARM TRACTORS & PICKUPS (61 - 70)
# ===========================================================================

def draw_61_antique_farm_tractor():
    s = []
    page_frame(s, "double")
    # Classic gambrel-roof red barn & tall domed grain silo in left background!
    s.append(poly([(64, 466), (64, 326), (94, 266), (144, 224), (194, 266), (224, 326), (224, 466)], fill="white", sw=3.0))
    s.append(rrect(116, 374, 56, 92, 4, fill="white", sw=2.6))
    s.append(line(116, 374, 172, 466, sw=2.2))
    s.append(line(172, 374, 116, 466, sw=2.2))
    # Silo beside barn
    s.append(rrect(224, 266, 58, 200, 4, fill="white", sw=2.8))
    s.append(arc(253, 266, 29, 29, 180, 180, sw=2.8))
    cloud_scroll(s, 412, 128, scale=0.92, sw=2.6)
    # Country dirt lane ground line
    s.append(line(48, 608, 552, 608, sw=3.6))
    # Tall upright tractor EXHAUST SMOKESTACK puffing cute round smoke clouds!
    s.append(rrect(412, 256, 20, 126, 6, fill="white", sw=3.4))
    for px, py, pr in ((412, 222, 20), (376, 198, 24), (332, 184, 28)):
        s.append(oval(px, py, pr, pr * 0.82, fill="white", sw=2.6))
    # Classic antique FARM TRACTOR body facing RIGHT!
    # Long engine hood + tall vertical radiator grille nose
    s.append(rrect(256, 382, 224, 114, 16, fill="white", sw=3.8))
    for vx in (326, 348, 370, 392, 414):
        s.append(line(vx, 404, vx, 468, sw=2.4))
    s.append(rrect(464, 386, 24, 112, 6, fill="white", sw=3.4))
    s.append(oval(496, 414, 16, 14, fill="white", sw=3.0))
    # Curved metal fender + exposed driver pan seat + angled steering column!
    s.append(arc(196, 524, 96, 94, 195, 130, sw=4.0))
    s.append(smooth_poly([(154, 418), (186, 396), (224, 414), (212, 434)], fill="white", sw=3.4))
    s.append(line(256, 412, 296, 356, sw=3.6))
    s.append(rot_oval(298, 352, 26, 9, -32, fill="white", sw=3.2))
    # Iconic HUGE LUGGED REAR TRACTOR WHEEL + small front steerable wheel!
    _lugged_tractor_wheel(s, 196, 524, r=76, lugs=14, sw=3.8)
    _vintage_wheel(s, 446, 562, r=42, spokes=6, sw=3.6)
    return s


def draw_62_1950s_harvest_pickup():
    s = []
    page_frame(s, "corners")
    # Rolling autumn harvest hills & sun!
    s.append(oval(466, 134, 44, 44, fill="white", sw=3.2))
    s.append(poly([(48, 444), (156, 344), (312, 406), (456, 336), (552, 434), (552, 544), (48, 544)], fill="white", sw=3.0))
    _road_strip(s, y=584)
    # Overflowing HARVEST APPLES & WOVEN BASKETS piled high in the pickup flatbed!
    for ax, ay, ar in ((366, 388, 22), (408, 382, 24), (452, 388, 22), (388, 352, 22), (432, 354, 22)):
        s.append(oval(ax, ay, ar, ar, fill="white", sw=2.8))
    # Wooden stake-side pickup bed rails on right
    s.append(rrect(322, 404, 186, 66, 6, fill="white", sw=3.4))
    for rx in (356, 404, 452):
        s.append(line(rx, 404, rx, 470, sw=2.8))
    s.append(line(322, 436, 508, 436, sw=2.8))
    # Classic 1950s ROUNDED-FENDER PICKUP TRUCK facing LEFT!
    # Rounded cab + bulbous hood + solid rear bed
    s.append(smooth_poly([
        (78, 524), (86, 456), (144, 436), (192, 434), (222, 356),
        (318, 356), (326, 466), (514, 466), (514, 548), (82, 548),
    ], fill="white", sw=3.8))
    # Cab side window & door line
    s.append(poly([(230, 374), (308, 374), (308, 444), (206, 444)], fill="white", sw=3.0))
    s.append(rrect(274, 462, 24, 8, 3, fill="white", sw=2.4))
    # Bulging classic 1950s front & rear fenders + chrome bumper + headlamp!
    s.append(smooth_poly([(82, 554), (108, 484), (206, 484), (234, 554)], fill="white", sw=3.6))
    s.append(smooth_poly([(366, 554), (392, 484), (488, 484), (512, 554)], fill="white", sw=3.6))
    s.append(oval(88, 476, 16, 16, fill="white", sw=3.2))
    s.append(rrect(68, 534, 28, 16, 6, fill="white", sw=3.0))
    _vintage_wheel(s, 158, 562, r=42, spokes=8, sw=3.6)
    _vintage_wheel(s, 442, 562, r=42, spokes=8, sw=3.6)
    return s


def draw_63_smokestack_field_tractor():
    s = []
    page_frame(s, "double")
    # Radiant sunrise rays across upper sky!
    for ang in range(-165, -10, 18):
        rad = math.radians(ang)
        s.append(line(300 + math.cos(rad) * 165, 390 + math.sin(rad) * 165,
                      300 + math.cos(rad) * 250, 390 + math.sin(rad) * 250, sw=2.2))
    s.append(line(48, 668, 552, 668, sw=3.6))
    # SYMMETRICAL FRONT-VIEW ANTIQUE FARM TRACTOR PORTRAIT!
    # Giant wide lugged rear tractor tires flanking LEFT and RIGHT!
    for tx in (76, 442):
        s.append(rrect(tx, 356, 82, 284, 22, fill="white", sw=4.0))
        for ty in range(384, 624, 28):
            s.append(line(tx + 8, ty, tx + 74, ty, sw=3.0))
    # Wide rear axle & curved metal fenders over both giant tires!
    s.append(rrect(158, 496, 284, 34, 8, fill="white", sw=3.6))
    s.append(rrect(112, 336, 94, 24, 10, fill="white", sw=3.4))
    s.append(rrect(394, 336, 94, 24, 10, fill="white", sw=3.4))
    # Upright tall smokestack & steering wheel rising above hood!
    s.append(rrect(344, 166, 22, 134, 6, fill="white", sw=3.4))
    s.append(oval(355, 136, 26, 18, fill="white", sw=2.6))
    s.append(oval(300, 262, 48, 16, fill="white", sw=3.2))
    s.append(line(300, 278, 300, 316, sw=3.4))
    # Iconic narrow tall vertical TRACTOR RADIATOR NOSE & horizontal grille louvers!
    s.append(rrect(224, 296, 152, 234, 26, fill="white", sw=4.0))
    s.append(rrect(244, 334, 112, 174, 14, fill="white", sw=3.2))
    for gy in range(356, 498, 22):
        s.append(line(256, gy, 344, gy, sw=2.6))
    s.append(oval(300, 316, 18, 12, fill="white", sw=2.6))
    # Flanking protruding round bug-eye headlamps on stalks!
    s.append(line(192, 386, 224, 386, sw=3.4))
    s.append(line(376, 386, 408, 386, sw=3.4))
    for hx in (184, 416):
        s.append(oval(hx, 386, 26, 26, fill="white", sw=3.6))
        s.append(oval(hx, 386, 14, 14, fill="white", sw=2.4))
    # Classic narrow-track tricycle front wheels right below radiator!
    s.append(rrect(236, 548, 48, 126, 14, fill="white", sw=3.8))
    s.append(rrect(316, 548, 48, 126, 14, fill="white", sw=3.8))
    return s


def draw_64_pumpkin_patch_pickup():
    s = []
    page_frame(s, "scroll")
    # Cheerful wooden SCARECROW standing in autumn pumpkin field on left!
    s.append(rrect(108, 276, 14, 224, 4, fill="white", sw=2.8))
    s.append(rrect(58, 326, 114, 14, 4, fill="white", sw=2.8))
    s.append(rrect(88, 326, 54, 72, 6, fill="white", sw=2.8))
    s.append(oval(115, 276, 26, 26, fill="white", sw=3.0))
    s.append(poly([(76, 256), (154, 256), (115, 206)], fill="white", sw=3.0))
    # Crescent harvest moon & clouds in sky
    s.append(crescent_moon_poly(484, 134, 34, sw=2.8))
    cloud_scroll(s, 294, 128, scale=0.88, sw=2.4)
    # Autumn ground + foreground pumpkins on patch
    s.append(line(48, 608, 552, 608, sw=3.4))
    for px, py, pr in ((96, 654, 28), (496, 654, 30)):
        s.append(oval(px, py, pr, pr * 0.78, fill="white", sw=3.0))
        s.append(oval(px, py, pr * 0.48, pr * 0.78, fill="white", sw=2.2))
        s.append(rrect(px - 5, py - pr * 0.96, 10, 14, 3, fill="white", sw=2.4))
    # GIANT PLUMP RIBBED PUMPKINS piled in the vintage pickup bed on left!
    for px, py, pr in ((144, 444, 42), (218, 442, 46), (182, 392, 36)):
        s.append(oval(px, py, pr, pr * 0.80, fill="white", sw=3.4))
        s.append(oval(px, py, pr * 0.46, pr * 0.80, fill="white", sw=2.4))
        s.append(rrect(px - 6, py - pr * 0.98, 12, 16, 3, fill="white", sw=2.6))
    # Classic Vintage Pickup Truck facing RIGHT!
    s.append(smooth_poly([
        (96, 548), (96, 468), (274, 468), (282, 362), (382, 362),
        (414, 434), (494, 448), (518, 514), (514, 554), (96, 554),
    ], fill="white", sw=3.8))
    s.append(poly([(294, 380), (372, 380), (398, 446), (294, 446)], fill="white", sw=3.0))
    s.append(smooth_poly([(106, 562), (132, 492), (226, 492), (252, 562)], fill="white", sw=3.4))
    s.append(smooth_poly([(374, 562), (402, 492), (496, 492), (516, 562)], fill="white", sw=3.4))
    s.append(oval(506, 476, 16, 16, fill="white", sw=3.2))
    _vintage_wheel(s, 178, 572, r=42, spokes=8, sw=3.6)
    _vintage_wheel(s, 448, 572, r=42, spokes=8, sw=3.6)
    return s


def draw_65_barn_yard_lugged_tractor():
    s = []
    page_frame(s, "double")
    # Barnyard wooden rail fence across midground & fluffy clouds!
    cloud_scroll(s, 184, 124, scale=0.88, sw=2.4)
    cloud_scroll(s, 434, 136, scale=0.82, sw=2.4)
    s.append(line(48, 444, 552, 444, sw=2.6))
    s.append(line(48, 484, 552, 484, sw=2.6))
    for fx in range(68, 540, 74):
        s.append(rrect(fx, 424, 12, 124, 3, fill="white", sw=2.4))
    s.append(line(48, 608, 552, 608, sw=3.6))
    # Antique CANOPY-ROOF STEEL-WHEEL TRACTOR pulling a wooden HAY WAGON!
    # Tractor canopy roof & support posts on right!
    s.append(rrect(286, 256, 152, 22, 8, fill="white", sw=3.4))
    s.append(line(304, 278, 304, 424, sw=3.2))
    s.append(line(422, 278, 422, 424, sw=3.2))
    # Tractor engine barrel & upright exhaust facing RIGHT!
    s.append(rrect(368, 396, 144, 88, 14, fill="white", sw=3.8))
    s.append(rrect(476, 306, 16, 92, 5, fill="white", sw=3.0))
    # Tractor lugged giant rear wheel & front wheel
    _lugged_tractor_wheel(s, 344, 534, r=66, lugs=12, sw=3.6)
    _vintage_wheel(s, 492, 566, r=36, spokes=6, sw=3.4)
    # Hitch bar connecting to wooden FARM HAY WAGON on left!
    s.append(line(246, 544, 286, 544, sw=3.6))
    s.append(rrect(76, 436, 174, 86, 8, fill="white", sw=3.6))
    for wx in (110, 146, 182, 218):
        s.append(line(wx, 436, wx, 522, sw=2.4))
    # Rounded mound of golden farm hay stacked inside wagon!
    s.append(smooth_poly([(84, 436), (114, 366), (168, 352), (222, 372), (242, 436)], fill="white", sw=3.2))
    _vintage_wheel(s, 118, 564, r=38, spokes=8, sw=3.4)
    _vintage_wheel(s, 212, 564, r=38, spokes=8, sw=3.4)
    return s


def draw_66_country_road_flatbed():
    s = []
    page_frame(s, "clean")
    # Classic wooden COVERED BRIDGE & pine forest behind the logging flatbed truck!
    _pine_tree(s, 96, 466, w=68, h=144, sw=2.8)
    _pine_tree(s, 504, 466, w=68, h=144, sw=2.8)
    s.append(poly([(148, 434), (148, 256), (300, 184), (452, 256), (452, 434)], fill="white", sw=3.0))
    s.append(rrect(218, 286, 164, 148, 6, fill="white", sw=2.8))
    _road_strip(s, y=584)
    # Stacked round TIMBER LOGS strapped onto the 1940s country flatbed truck!
    for ly, lx_start, count in ((426, 288, 5), (392, 306, 4), (360, 324, 3)):
        for i in range(count):
            s.append(oval(lx_start + i * 42, ly, 20, 20, fill="white", sw=3.0))
            s.append(oval(lx_start + i * 42, ly, 8, 8, fill="white", sw=1.8))
    # Heavy flat timber deck + stake posts
    s.append(rrect(264, 446, 248, 28, 6, fill="white", sw=3.6))
    for sx in (282, 496):
        s.append(rrect(sx, 364, 12, 84, 4, fill="white", sw=2.8))
    # Classic 1940s long-hood heavy FLATBED TRUCK CAB facing LEFT!
    s.append(smooth_poly([
        (76, 526), (82, 456), (166, 442), (186, 364), (266, 364),
        (268, 536), (76, 536),
    ], fill="white", sw=3.8))
    s.append(poly([(194, 382), (254, 382), (254, 446), (178, 446)], fill="white", sw=3.0))
    s.append(oval(84, 476, 16, 14, fill="white", sw=3.2))
    s.append(rrect(268, 474, 236, 54, 6, fill="white", sw=3.4))
    _vintage_wheel(s, 148, 560, r=42, spokes=8, sw=3.6)
    _vintage_wheel(s, 368, 560, r=42, spokes=8, sw=3.6)
    _vintage_wheel(s, 464, 560, r=42, spokes=8, sw=3.6)
    return s


def draw_67_orchard_classic_tractor():
    s = []
    page_frame(s, "corners")
    # Lush ORCHARD APPLE TREES full of round apples flanking left and right!
    for tx in (132, 468):
        s.append(rrect(tx - 14, 356, 28, 224, 6, fill="white", sw=3.0))
        s.append(oval(tx, 266, 66, 64, fill="white", sw=3.4))
        s.append(oval(tx - 36, 312, 40, 40, fill="white", sw=3.0))
        s.append(oval(tx + 36, 312, 40, 40, fill="white", sw=3.0))
        for ax, ay in ((tx - 24, 246), (tx + 22, 256), (tx, 294), (tx - 32, 316), (tx + 32, 316)):
            s.append(oval(ax, ay, 11, 11, fill="white", sw=2.4))
    cloud_scroll(s, 300, 118, scale=0.86, sw=2.4)
    s.append(line(48, 608, 552, 608, sw=3.4))
    # Wooden apple bushel basket on ground right
    s.append(poly([(466, 608), (528, 608), (536, 546), (458, 546)], fill="white", sw=3.0))
    for ax in (478, 498, 518):
        s.append(oval(ax, 540, 12, 12, fill="white", sw=2.4))
    # Streamlined vintage ORCHARD TRACTOR with rounded sweeping low-branch cowls facing LEFT!
    s.append(smooth_poly([
        (134, 514), (144, 434), (242, 412), (344, 412), (416, 446),
        (434, 526), (134, 526),
    ], fill="white", sw=3.8))
    # Streamlined side louver slits & steering wheel
    for vx in (186, 212, 238, 264):
        s.append(line(vx, 442, vx, 496, sw=2.4))
    s.append(line(324, 414, 296, 366, sw=3.4))
    s.append(rot_oval(292, 362, 24, 8, 32, fill="white", sw=3.0))
    s.append(oval(136, 456, 16, 14, fill="white", sw=3.0))
    # Big rear orchard lugged wheel & small front wheel
    _lugged_tractor_wheel(s, 376, 544, r=66, lugs=12, sw=3.8)
    _vintage_wheel(s, 178, 568, r=38, spokes=6, sw=3.4)
    return s


def draw_68_hay_bale_farm_truck():
    s = []
    page_frame(s, "double")
    # Tall classic farm WINDMILL TOWER spinning on left background!
    s.append(poly([(76, 536), (112, 256), (132, 256), (168, 536)], fill="white", sw=2.8))
    for wy in (326, 396, 466):
        s.append(line(92, wy, 152, wy, sw=2.2))
    # 8-blade windmill turbine wheel
    s.append(oval(122, 212, 64, 64, fill="white", sw=2.8))
    for i in range(8):
        a = math.radians(i * 45)
        s.append(line(122, 212, 122 + math.cos(a) * 62, 212 + math.sin(a) * 62, sw=2.4))
    s.append(oval(122, 212, 16, 16, fill="white", sw=2.6))
    cloud_scroll(s, 386, 124, scale=0.9, sw=2.6)
    _road_strip(s, y=584)
    # Tall pyramid of GOLDEN TIED HAY BALES stacked on the vintage farm truck!
    for bx, by in ((174, 414), (254, 414), (212, 356)):
        s.append(rrect(bx, by, 76, 56, 8, fill="white", sw=3.4))
        s.append(line(bx + 24, by, bx + 24, by + 56, sw=2.2))
        s.append(line(bx + 52, by, bx + 52, by + 56, sw=2.2))
    # Vintage 1940s farm truck facing RIGHT!
    s.append(rrect(164, 470, 178, 78, 8, fill="white", sw=3.6))
    s.append(smooth_poly([
        (342, 548), (342, 372), (424, 372), (452, 444), (506, 456),
        (522, 514), (518, 548),
    ], fill="white", sw=3.8))
    s.append(poly([(356, 390), (416, 390), (438, 448), (356, 448)], fill="white", sw=3.0))
    s.append(oval(510, 482, 16, 14, fill="white", sw=3.2))
    _vintage_wheel(s, 234, 562, r=42, spokes=8, sw=3.6)
    _vintage_wheel(s, 454, 562, r=42, spokes=8, sw=3.6)
    return s


def draw_69_heritage_plow_tractor():
    s = []
    page_frame(s, "double")
    # Sunny open sky with soaring meadow bird & rolling field furrows below!
    cloud_scroll(s, 174, 134, scale=0.88, sw=2.6)
    s.append(oval(476, 128, 38, 38, fill="white", sw=3.0))
    s.extend(open_curve([(308, 176), (326, 158), (344, 172), (362, 158), (380, 176)], sw=2.6))
    # Freshly plowed wavy farmland furrow stripes across bottom!
    s.append(line(48, 594, 552, 594, sw=3.4))
    for fy in (632, 668, 704):
        s.extend(open_curve([(56, fy), (174, fy - 14), (300, fy + 14), (426, fy - 14), (544, fy)], sw=2.6))
    # Curved MULTI-BLADE STEEL FARM PLOW hitched behind tractor on LEFT!
    s.append(line(124, 504, 246, 514, sw=4.0))
    for px in (96, 146, 196):
        s.append(smooth_poly([(px, 504), (px + 18, 504), (px + 12, 578), (px - 22, 594), (px - 10, 554)], fill="white", sw=3.4))
    # Sturdy vintage HERITAGE PLOW TRACTOR facing RIGHT!
    s.append(rrect(318, 386, 186, 102, 14, fill="white", sw=3.8))
    s.append(rrect(444, 276, 18, 112, 5, fill="white", sw=3.2))
    s.append(oval(444, 246, 22, 16, fill="white", sw=2.6))
    s.append(line(324, 396, 356, 344, sw=3.4))
    s.append(rot_oval(358, 340, 24, 8, -30, fill="white", sw=3.0))
    s.append(oval(512, 418, 14, 14, fill="white", sw=3.0))
    _lugged_tractor_wheel(s, 286, 526, r=70, lugs=14, sw=3.8)
    _vintage_wheel(s, 476, 558, r=40, spokes=6, sw=3.6)
    return s


def draw_70_rustic_market_pickup():
    s = []
    page_frame(s, "scroll")
    # Overhead striped FARM STAND MARKET AWNING canopy & hanging banner!
    s.append(poly([(56, 94), (544, 94), (528, 164), (72, 164)], fill="white", sw=3.4))
    for sx in range(106, 514, 58):
        s.append(line(sx, 94, sx, 164, sw=2.4))
    for sx in range(72, 490, 58):
        s.append(arc(sx + 29, 164, 29, 18, 0, 180, sw=2.8))
    # Wooden farm-stand awning support posts on far left & right
    s.append(rrect(72, 164, 14, 434, 4, fill="white", sw=2.8))
    s.append(rrect(514, 164, 14, 434, 4, fill="white", sw=2.8))
    s.append(line(48, 598, 552, 598, sw=3.4))
    # Flower buckets & farm market crates stacked in the pickup bed!
    _daisy_flower(s, 146, 384, r=24, sw=2.4)
    _daisy_flower(s, 202, 376, r=26, sw=2.4)
    s.append(rrect(126, 412, 114, 62, 6, fill="white", sw=3.2))
    s.append(line(126, 442, 240, 442, sw=2.2))
    # Charming Rustic Market Pickup facing RIGHT with wooden side sign board!
    s.append(smooth_poly([
        (114, 548), (114, 472), (288, 472), (298, 368), (392, 368),
        (422, 442), (484, 452), (502, 514), (498, 552), (114, 552),
    ], fill="white", sw=3.8))
    s.append(poly([(308, 386), (382, 386), (406, 448), (308, 448)], fill="white", sw=3.0))
    # Tailgate lowered flat on left displaying honey jars!
    s.append(rrect(86, 496, 32, 14, 4, fill="white", sw=3.0))
    s.append(rrect(92, 466, 20, 28, 5, fill="white", sw=2.4))
    _vintage_wheel(s, 196, 566, r=40, spokes=8, sw=3.6)
    _vintage_wheel(s, 438, 566, r=40, spokes=8, sw=3.6)
    return s


# ===========================================================================
# CATEGORY 8: PADDLE STEAMBOATS (71 - 75)
# ===========================================================================

def draw_71_mississippi_paddle_steamer():
    s = []
    page_frame(s, "double")
    cloud_scroll(s, 146, 126, scale=0.88, sw=2.6)
    cloud_scroll(s, 454, 134, scale=0.84, sw=2.4)
    # TWIN TALL CROWNED SMOKESTACKS puffing fluffy steam curls!
    for sx in (324, 378):
        s.append(rrect(sx, 184, 28, 174, 4, fill="white", sw=3.4))
        s.append(poly([(sx - 6, 184), (sx + 4, 166), (sx + 14, 182), (sx + 24, 166), (sx + 34, 184)], fill="white", sw=2.6))
    for px, py, pr in ((312, 144, 20), (268, 122, 24), (218, 114, 28)):
        s.append(oval(px, py, pr, pr * 0.78, fill="white", sw=2.4))
    # Top pilothouse wheelhouse cabin!
    s.append(rrect(224, 266, 86, 62, 8, fill="white", sw=3.4))
    s.append(rrect(214, 254, 106, 16, 6, fill="white", sw=3.2))
    for wx in (238, 264, 290):
        s.append(rrect(wx, 278, 18, 28, 4, fill="white", sw=2.2))
    # Upper & middle grand Victorian passenger saloon decks!
    s.append(rrect(164, 328, 266, 78, 8, fill="white", sw=3.6))
    for wx in range(182, 412, 42):
        s.append(rrect(wx, 344, 28, 42, 6, fill="white", sw=2.4))
    s.append(rrect(134, 406, 336, 86, 8, fill="white", sw=3.6))
    for wx in range(156, 444, 46):
        s.append(rrect(wx, 422, 32, 44, 6, fill="white", sw=2.4))
    # Long sweeping riverboat hull facing RIGHT!
    s.append(poly([(94, 492), (524, 492), (484, 578), (118, 578)], fill="white", sw=4.0))
    # Bow flagstaff & fluttering pennant on right!
    s.append(line(498, 492, 498, 412, sw=3.0))
    s.append(poly([(498, 412), (542, 426), (498, 442)], fill="white", sw=2.6))
    # Giant spoked STERNWHEEL PADDLEWHEEL churning water on rear left!
    _paddle_wheel(s, 116, 526, r=54, blades=10, sw=3.4)
    # Rolling Mississippi river waves across bottom!
    s.extend(open_curve([(48, 594), (144, 576), (254, 608), (366, 578), (476, 608), (552, 590)], sw=3.2))
    s.extend(open_curve([(48, 658), (156, 640), (268, 672), (382, 642), (488, 670), (552, 656)], sw=2.8))
    return s


def draw_72_twin_stack_riverboat():
    s = []
    page_frame(s, "arch")
    # SYMMETRICAL FRONT-VIEW GRAND TWIN-STACK RIVERBOAT STEAMING FORWARD!
    # Towering twin feathered-crown smokestacks flanking center!
    for sx in (186, 376):
        s.append(rrect(sx, 144, 38, 224, 6, fill="white", sw=3.6))
        s.append(poly([(sx - 8, 144), (sx + 4, 122), (sx + 19, 140), (sx + 34, 122), (sx + 46, 144)], fill="white", sw=2.8))
    # Raised twin bow gangplank booms angled out symmetrically!
    s.append(line(184, 484, 96, 294, sw=3.4))
    s.append(line(416, 484, 504, 294, sw=3.4))
    # Center pilothouse cupola & ship's helm window!
    s.append(rrect(246, 226, 108, 72, 10, fill="white", sw=3.6))
    s.append(poly([(236, 226), (300, 186), (364, 226)], fill="white", sw=3.2))
    for wx in (260, 288, 316):
        s.append(rrect(wx, 244, 22, 34, 4, fill="white", sw=2.4))
    # Tiered symmetrical upper & main promenade decks with arched railings!
    s.append(rrect(144, 298, 312, 92, 10, fill="white", sw=3.8))
    for wx in (166, 218, 270, 322, 374):
        s.append(rrect(wx, 318, 38, 52, 8, fill="white", sw=2.6))
    s.append(rrect(108, 390, 384, 106, 10, fill="white", sw=3.8))
    for wx in (132, 196, 260, 324, 388):
        s.append(rrect(wx, 412, 48, 60, 10, fill="white", sw=2.6))
    # Broad proud symmetrical bow hull splitting the river!
    s.append(poly([(84, 496), (516, 496), (464, 604), (300, 626), (136, 604)], fill="white", sw=4.0))
    s.append(line(300, 496, 300, 626, sw=3.4))
    # Bow anchor medallions & foaming river bow waves!
    s.append(oval(184, 544, 18, 18, fill="white", sw=2.8))
    s.append(oval(416, 544, 18, 18, fill="white", sw=2.8))
    s.extend(open_curve([(48, 634), (168, 606), (300, 654), (432, 606), (552, 634)], sw=3.4))
    s.extend(open_curve([(48, 694), (184, 672), (300, 712), (416, 672), (552, 694)], sw=2.8))
    return s


def draw_73_grand_showboat_cruiser():
    s = []
    page_frame(s, "scroll")
    # Starry theatrical night sky with crescent moon & bunting pennants!
    s.append(crescent_moon_poly(112, 128, 34, sw=2.8))
    for sx, sy, sr in ((224, 108, 18), (344, 124, 22), (468, 114, 20)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.44, 5), fill="white", sw=2.4))
    # Grand SIDE-WHEELER THEATRICAL SHOWBOAT facing LEFT!
    # Mast bunting strung bow-to-stern!
    s.append(line(106, 486, 106, 266, sw=3.0))
    s.append(line(494, 486, 494, 286, sw=3.0))
    s.extend(open_curve([(106, 266), (298, 226), (494, 286)], sw=2.6))
    for fx, fy in ((174, 252), (242, 236), (312, 234), (382, 248), (446, 268)):
        s.append(poly([(fx - 16, fy), (fx + 16, fy), (fx, fy + 34)], fill="white", sw=2.2))
    # Tall twin smokestacks & upper showboat decks
    s.append(rrect(212, 244, 26, 108, 4, fill="white", sw=3.2))
    s.append(rrect(362, 244, 26, 108, 4, fill="white", sw=3.2))
    s.append(rrect(152, 346, 296, 68, 8, fill="white", sw=3.6))
    s.append(rrect(122, 414, 356, 78, 8, fill="white", sw=3.6))
    # Hull facing left
    s.append(poly([(76, 492), (514, 492), (484, 576), (118, 576)], fill="white", sw=4.0))
    # GIANT ARCHED MIDSHIP SIDE-PADDLEWHEEL HOUSING with sunburst rays!
    s.append(arc(300, 566, 92, 92, 180, 180, sw=4.0))
    s.append(arc(300, 566, 62, 62, 180, 180, sw=2.8))
    for ang in range(-160, -15, 22):
        rad = math.radians(ang)
        s.append(line(300 + math.cos(rad) * 32, 566 + math.sin(rad) * 32,
                      300 + math.cos(rad) * 88, 566 + math.sin(rad) * 88, sw=2.4))
    s.append(oval(300, 566, 24, 24, fill="white", sw=3.0))
    # River waves
    s.extend(open_curve([(48, 608), (156, 592), (284, 622), (412, 592), (552, 612)], sw=3.2))
    s.extend(open_curve([(48, 672), (174, 656), (308, 686), (434, 656), (552, 674)], sw=2.8))
    return s


def draw_74_sunset_bayou_steamboat():
    s = []
    page_frame(s, "double")
    # Giant STRIPED SETTING BAYOU SUN behind the horizon!
    s.append(arc(300, 496, 134, 134, 180, 180, sw=3.4))
    for sy in (398, 426, 454):
        s.append(line(196, sy, 404, sy, sw=2.2))
    # Weeping Spanish-moss BAYOU CYPRESS TREES framing left and right foreground!
    for tx, dir_x in ((72, 1), (528, -1)):
        s.append(poly([(tx - 16, 636), (tx - 10, 196), (tx + 10, 196), (tx + 16, 636)], fill="white", sw=3.2))
        s.append(oval(tx + dir_x * 46, 184, 72, 48, fill="white", sw=3.2))
        for mx in (tx + dir_x * 22, tx + dir_x * 54, tx + dir_x * 84):
            s.extend(open_curve([(mx, 224), (mx - 6, 266), (mx + 6, 306), (mx, 344)], sw=2.2))
    # Calm bayou water reflections
    s.append(line(48, 548, 552, 548, sw=3.0))
    for rx, ry, rw in ((224, 616, 152), (196, 656, 208), (242, 696, 116)):
        s.append(rrect(rx, ry, rw, 12, 6, fill="white", sw=2.2))
    # Cozy Bayou Sternwheel Steamboat gliding gracefully across center!
    s.append(rrect(274, 296, 24, 108, 4, fill="white", sw=3.2))
    s.append(rrect(204, 386, 186, 56, 8, fill="white", sw=3.4))
    s.append(rrect(182, 442, 236, 56, 8, fill="white", sw=3.4))
    s.append(poly([(154, 498), (448, 498), (422, 554), (174, 554)], fill="white", sw=3.8))
    _paddle_wheel(s, 158, 518, r=38, blades=8, sw=3.2)
    return s


def draw_75_classic_harbor_ferry():
    s = []
    page_frame(s, "corners")
    # Distant suspension harbor bridge & striped lighthouse behind!
    s.append(line(48, 246, 552, 246, sw=2.6))
    s.append(rrect(128, 124, 18, 224, 3, fill="white", sw=2.6))
    s.append(rrect(454, 124, 18, 224, 3, fill="white", sw=2.6))
    s.extend(open_curve([(137, 136), (300, 236), (463, 136)], sw=2.6))
    cloud_scroll(s, 300, 112, scale=0.84, sw=2.4)
    # Symmetrical DOUBLE-ENDED CLASSIC HARBOR PADDLE FERRYBOAT!
    # Center single wide funnel smokestack + twin pilothouses at both ends!
    s.append(rrect(274, 246, 52, 114, 8, fill="white", sw=3.6))
    s.append(line(274, 278, 326, 278, sw=2.6))
    s.append(line(274, 302, 326, 302, sw=2.6))
    s.append(rrect(158, 296, 68, 58, 8, fill="white", sw=3.2))
    s.append(rrect(374, 296, 68, 58, 8, fill="white", sw=3.2))
    # Upper curved passenger promenade deck with round LIFE RINGS along rails!
    s.append(rrect(118, 354, 364, 72, 12, fill="white", sw=3.6))
    for wx in (142, 198, 254, 310, 366, 422):
        s.append(rrect(wx, 368, 40, 42, 8, fill="white", sw=2.6))
    # Lower vehicle & passenger deck with wide double-ended arched entrances!
    s.append(rrect(94, 426, 412, 74, 10, fill="white", sw=3.6))
    for lx in (134, 466):
        s.append(oval(lx, 464, 20, 20, fill="white", sw=3.0))
        s.append(oval(lx, 464, 9, 9, fill="white", sw=2.2))
    # Symmetrical double-ended ferry hull + center paddle housing!
    s.append(poly([(68, 500), (532, 500), (484, 578), (116, 578)], fill="white", sw=4.0))
    s.append(arc(300, 568, 74, 74, 180, 180, sw=3.8))
    s.append(oval(300, 568, 24, 24, fill="white", sw=3.0))
    # Harbor waves
    s.extend(open_curve([(48, 606), (164, 590), (294, 620), (424, 592), (552, 610)], sw=3.2))
    s.extend(open_curve([(48, 668), (174, 652), (308, 684), (442, 654), (552, 672)], sw=2.8))
    return s


PART_2A_ITEMS = [
    ("Italian Piazza Scooter", "Retro Scooters", draw_51_italian_piazza_scooter),
    ("Classic Seaside Vespa", "Retro Scooters", draw_52_classic_seaside_vespa),
    ("Boulevard Retro Moped", "Retro Scooters", draw_53_boulevard_retro_moped),
    ("Windshield City Scooter", "Retro Scooters", draw_54_windshield_city_scooter),
    ("Vintage Espresso Ride", "Retro Scooters", draw_55_vintage_espresso_ride),
    ("Sunny Promenade Scooter", "Retro Scooters", draw_56_sunny_promenade_scooter),
    ("Heritage Chrome Moped", "Retro Scooters", draw_57_heritage_chrome_moped),
    ("Riviera Coastal Scooter", "Retro Scooters", draw_58_riviera_coastal_scooter),
    ("Old Town Cruiser Bike", "Retro Scooters", draw_59_old_town_cruiser_bike),
    ("Retro Festival Scooter", "Retro Scooters", draw_60_retro_festival_scooter),
    ("Antique Farm Tractor", "Farm Tractors & Pickups", draw_61_antique_farm_tractor),
    ("1950s Harvest Pickup", "Farm Tractors & Pickups", draw_62_1950s_harvest_pickup),
    ("Smokestack Field Tractor", "Farm Tractors & Pickups", draw_63_smokestack_field_tractor),
    ("Pumpkin Patch Pickup", "Farm Tractors & Pickups", draw_64_pumpkin_patch_pickup),
    ("Barn Yard Lugged Tractor", "Farm Tractors & Pickups", draw_65_barn_yard_lugged_tractor),
    ("Country Road Flatbed", "Farm Tractors & Pickups", draw_66_country_road_flatbed),
    ("Orchard Classic Tractor", "Farm Tractors & Pickups", draw_67_orchard_classic_tractor),
    ("Hay Bale Farm Truck", "Farm Tractors & Pickups", draw_68_hay_bale_farm_truck),
    ("Heritage Plow Tractor", "Farm Tractors & Pickups", draw_69_heritage_plow_tractor),
    ("Rustic Market Pickup", "Farm Tractors & Pickups", draw_70_rustic_market_pickup),
    ("Mississippi Paddle Steamer", "Paddle Steamboats", draw_71_mississippi_paddle_steamer),
    ("Twin-Stack Riverboat", "Paddle Steamboats", draw_72_twin_stack_riverboat),
    ("Grand Showboat Cruiser", "Paddle Steamboats", draw_73_grand_showboat_cruiser),
    ("Sunset Bayou Steamboat", "Paddle Steamboats", draw_74_sunset_bayou_steamboat),
    ("Classic Harbor Ferry", "Paddle Steamboats", draw_75_classic_harbor_ferry),
]
