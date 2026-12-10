#!/usr/bin/env python3
"""
Medium Bundle 19: Classic Vehicles & Vintage Rides — Part 1B (Drawings 26-50)
Categories:
  26-30: Classic Beetles & City Cars (final 5)
  31-40: Double-Decker & City Buses
  41-50: Vintage Biplanes

Every drawing is hand-crafted with unique silhouette, perspective, and clean flood-fill regions.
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


# ===========================================================================
# CATEGORY 3 (cont.): CLASSIC BEETLES & CITY CARS (26 - 30)
# ===========================================================================

def draw_26_parkway_bubble_car():
    s = []
    page_frame(s, "double")
    # Sunny parkway sky with clouds & ornate streetlamp on right
    cloud_scroll(s, 146, 128, scale=0.88, sw=2.6)
    cloud_scroll(s, 368, 114, scale=0.78, sw=2.4)
    # Parkway lamppost on right
    s.append(rrect(488, 224, 16, 336, 4, fill="white", sw=3.0))
    s.append(rrect(476, 540, 40, 22, 6, fill="white", sw=3.0))
    s.append(poly([(466, 224), (526, 224), (518, 162), (474, 162)], fill="white", sw=3.0))
    s.append(poly([(462, 162), (496, 134), (530, 162)], fill="white", sw=3.0))
    s.append(oval(496, 192, 10, 14, fill="white", sw=2.2))
    # Rolling parkway bushes behind
    for bx, by, br in ((108, 498, 48), (178, 484, 56), (254, 502, 46), (376, 498, 42)):
        s.append(oval(bx, by, br, br * 0.78, fill="white", sw=3.0))
    _road_strip(s, y=566)
    # Rear luggage rack & woven picnic basket on back of bubble car
    s.append(rrect(94, 412, 62, 46, 8, fill="white", sw=3.0))
    for gx in (110, 126, 142):
        s.append(line(gx, 414, gx, 456, sw=1.8))
    s.append(line(96, 434, 154, 434, sw=2.0))
    s.append(rrect(104, 398, 42, 16, 6, fill="white", sw=2.8))
    s.append(line(108, 458, 162, 482, sw=3.2))
    # Iconic egg-shaped Isetta micro bubble car body facing right!
    bubble = smooth_poly([
        (146, 514), (138, 436), (172, 344), (256, 312), (356, 318),
        (424, 374), (448, 456), (434, 534), (344, 548), (186, 542),
    ], fill="white", sw=3.8)
    s.append(bubble)
    # Huge panoramic wraparound bubble glass canopy!
    s.append(smooth_poly([
        (182, 420), (194, 356), (266, 330), (348, 334), (408, 384),
        (418, 434), (274, 432),
    ], fill="white", sw=3.2))
    s.append(line(292, 332, 298, 430, sw=2.8))
    s.append(line(214, 348, 226, 428, sw=2.4))
    # Side chrome belt trim & front-hinged door handle + steering wheel inside
    s.append(line(156, 458, 438, 462, sw=3.0))
    s.append(rrect(372, 476, 26, 10, 4, fill="white", sw=2.4))
    s.append(oval(338, 404, 18, 10, fill="white", sw=2.4))
    # Cute protruding pod headlight & curved tubular front bumper
    s.append(oval(444, 444, 18, 14, fill="white", sw=3.2))
    s.append(rrect(424, 516, 34, 14, 6, fill="white", sw=3.0))
    # Classic narrow-track rear wheel & prominent front whitewall wheel
    _vintage_wheel(s, 206, 546, r=36, spokes=6, sw=3.2)
    _vintage_wheel(s, 366, 544, r=44, spokes=8, sw=3.6)
    return s


def draw_27_sunday_drive_classic():
    s = []
    page_frame(s, "corners")
    # Rolling Sunday countryside hills & stone pasture wall
    s.append(poly([(48, 438), (108, 384), (168, 354), (242, 378), (318, 396), (388, 356), (456, 332), (552, 394), (552, 544), (48, 544)], fill="white", sw=3.2))
    # Cheerful sun with rays on upper right
    s.append(oval(476, 134, 42, 42, fill="white", sw=3.2))
    for i in range(10):
        a = math.radians(i * 36)
        s.append(line(476 + math.cos(a) * 50, 134 + math.sin(a) * 50,
                      476 + math.cos(a) * 66, 134 + math.sin(a) * 66, sw=2.6))
    cloud_scroll(s, 174, 136, scale=0.92, sw=2.6)
    # Country stone wall along middle distance
    s.append(rrect(48, 472, 504, 34, 4, fill="white", sw=2.8))
    for sx in range(84, 536, 48):
        s.append(line(sx, 472, sx, 506, sw=2.0))
    # Country lane base
    _road_strip(s, y=574)
    # Boxy British Mini Cooper rally hatchback facing LEFT!
    body = [
        (92, 518), (94, 454), (124, 424), (204, 412), (242, 338),
        (444, 336), (484, 416), (506, 444), (508, 526), (92, 526),
    ]
    s.append(poly(body, fill="white", sw=3.8))
    # Flat contrasting roof cap & sporty geometric racing stripes!
    s.append(rrect(236, 326, 214, 18, 8, fill="white", sw=3.2))
    s.append(poly([(136, 422), (166, 418), (192, 454), (162, 458)], fill="white", sw=2.4))
    # Crisp boxy side windows (3 panes)
    s.append(poly([(252, 352), (318, 352), (318, 416), (222, 416)], fill="white", sw=3.0))
    s.append(rrect(330, 352, 68, 64, 6, fill="white", sw=3.0))
    s.append(poly([(408, 352), (440, 352), (466, 416), (408, 416)], fill="white", sw=3.0))
    # Checkered rally door stripe & racing number roundel (7)
    s.append(rrect(224, 456, 224, 22, 4, fill="white", sw=2.4))
    for cx in range(244, 440, 24):
        s.append(line(cx, 456, cx, 478, sw=2.0))
    s.append(oval(334, 466, 32, 26, fill="white", sw=3.0))
    # Door handle & chrome wing mirror
    s.append(rrect(310, 430, 24, 8, 3, fill="white", sw=2.2))
    s.append(oval(210, 404, 14, 10, fill="white", sw=2.6))
    # Iconic round front headlamp + twin rally fog lamps on nose + bumper
    s.append(oval(98, 456, 16, 18, fill="white", sw=3.2))
    s.append(oval(78, 492, 14, 14, fill="white", sw=2.8))
    s.append(rrect(72, 514, 34, 16, 6, fill="white", sw=3.0))
    s.append(rrect(498, 514, 24, 16, 6, fill="white", sw=3.0))
    # Flared rally wheel arches & chunky Mini wheels!
    s.append(oval(172, 542, 48, 44, fill="white", sw=3.6))
    s.append(oval(432, 542, 48, 44, fill="white", sw=3.6))
    _vintage_wheel(s, 172, 544, r=38, spokes=8, sw=3.4)
    _vintage_wheel(s, 432, 544, r=38, spokes=8, sw=3.4)
    return s


def draw_28_european_street_bug():
    s = []
    page_frame(s, "scroll")
    # Old-town European gabled rooftops across the top skyline
    s.append(poly([(48, 224), (48, 126), (96, 82), (144, 126), (144, 224)], fill="white", sw=3.0))
    s.append(poly([(144, 224), (144, 140), (196, 98), (248, 140), (248, 224)], fill="white", sw=3.0))
    s.append(poly([(352, 224), (352, 134), (404, 90), (456, 134), (456, 224)], fill="white", sw=3.0))
    s.append(poly([(456, 224), (456, 118), (504, 78), (552, 118), (552, 224)], fill="white", sw=3.0))
    for wx in (86, 186, 394, 494):
        s.append(rrect(wx, 146, 22, 32, 4, fill="white", sw=2.2))
    # Grand European arched stone street bridge framing the upper half!
    s.append(poly([
        (48, 214), (552, 214), (552, 488), (474, 488),
        (466, 366), (412, 286), (300, 256), (188, 286), (134, 366), (126, 488), (48, 488),
    ], fill="white", sw=3.6))
    # Balustrade posts along top of stone bridge
    s.append(line(48, 238, 552, 238, sw=2.8))
    for bx in range(74, 540, 38):
        s.append(rrect(bx, 214, 14, 24, 3, fill="white", sw=2.2))
    # Hanging wrought-iron lantern suspended from the keystone of the arch!
    s.append(line(300, 256, 300, 294, sw=3.0))
    s.append(poly([(284, 294), (316, 294), (310, 332), (290, 332)], fill="white", sw=2.8))
    s.append(poly([(280, 294), (300, 276), (320, 294)], fill="white", sw=2.8))
    # Cobblestone street roadway & canal water band below!
    s.append(rrect(48, 548, 504, 62, 4, fill="white", sw=3.2))
    for cx in range(78, 530, 56):
        s.append(rrect(cx, 566, 36, 14, 5, fill="white", sw=2.0))
    # Canal waves & small moored wooden rowboat at very bottom
    s.extend(open_curve([(48, 650), (140, 636), (240, 662), (350, 638), (456, 662), (552, 646)], sw=2.8))
    s.extend(open_curve([(48, 704), (156, 690), (264, 718), (380, 692), (482, 716), (552, 702)], sw=2.6))
    s.append(poly([(374, 668), (506, 668), (484, 704), (396, 704)], fill="white", sw=3.0))
    s.append(line(436, 640, 436, 668, sw=2.6))
    # Classic European Beetle cruising right beneath the stone arch!
    s.append(smooth_poly([
        (146, 514), (176, 456), (236, 396), (316, 390), (382, 424),
        (434, 464), (456, 514), (446, 532), (154, 532),
    ], fill="white", sw=3.8))
    # Curved split windows
    s.append(smooth_poly([(222, 456), (254, 412), (298, 410), (298, 456)], fill="white", sw=2.8))
    s.append(smooth_poly([(310, 410), (354, 414), (382, 456), (310, 456)], fill="white", sw=2.8))
    # Rounded fenders & headlights
    s.append(smooth_poly([(150, 534), (168, 484), (234, 484), (254, 534)], fill="white", sw=3.2))
    s.append(smooth_poly([(352, 534), (372, 484), (438, 484), (454, 534)], fill="white", sw=3.2))
    s.append(oval(446, 484, 14, 12, fill="white", sw=2.8))
    s.append(rrect(448, 520, 22, 12, 5, fill="white", sw=2.6))
    s.append(rrect(134, 520, 22, 12, 5, fill="white", sw=2.6))
    _vintage_wheel(s, 202, 536, r=34, spokes=6, sw=3.2)
    _vintage_wheel(s, 404, 536, r=34, spokes=6, sw=3.2)
    return s


def draw_29_polka_dot_vintage_car():
    s = []
    page_frame(s, "double")
    # Cheerful backyard picket fence behind the polka-dot car!
    s.append(rrect(48, 392, 504, 18, 4, fill="white", sw=2.6))
    s.append(rrect(48, 456, 504, 18, 4, fill="white", sw=2.6))
    for px in range(58, 534, 38):
        s.append(poly([(px, 506), (px, 360), (px + 13, 336), (px + 26, 360), (px + 26, 506)], fill="white", sw=2.6))
    # Big smiling sunflowers peeking over the picket fence
    for fx, fy in ((104, 214), (492, 224)):
        s.append(rrect(fx - 6, fy + 40, 12, 134, 4, fill="white", sw=2.8))
        s.append(rot_oval(fx - 26, fy + 94, 24, 11, -30, fill="white", sw=2.4))
        s.append(rot_oval(fx + 26, fy + 114, 24, 11, 30, fill="white", sw=2.4))
        for i in range(10):
            a = math.radians(i * 36)
            s.append(rot_oval(fx + math.cos(a) * 34, fy + math.sin(a) * 34, 16, 9, i * 36, fill="white", sw=2.4))
        s.append(oval(fx, fy, 24, 24, fill="white", sw=2.8))
    # Festive floating hearts & bubbles in sky
    cloud_scroll(s, 294, 128, scale=0.9, sw=2.6)
    # Garden driveway band
    s.append(line(48, 608, 552, 608, sw=3.4))
    for fx in (92, 508):
        _daisy_flower(s, fx, 666, r=24, sw=2.4)
    # GIANT festive gift ribbon bow sitting right on top of the Beetle roof!
    s.append(smooth_poly([(298, 336), (222, 266), (206, 308), (242, 344)], fill="white", sw=3.4))
    s.append(smooth_poly([(302, 336), (378, 266), (394, 308), (358, 344)], fill="white", sw=3.4))
    s.append(oval(300, 336, 22, 18, fill="white", sw=3.4))
    # Iconic curvy vintage Beetle facing right!
    s.append(smooth_poly([
        (92, 542), (118, 464), (192, 356), (308, 342), (396, 378),
        (468, 456), (506, 536), (496, 566), (104, 566),
    ], fill="white", sw=3.8))
    # Rounded side windows
    s.append(smooth_poly([(188, 444), (224, 374), (294, 366), (294, 444)], fill="white", sw=3.0))
    s.append(smooth_poly([(308, 366), (364, 378), (402, 444), (308, 444)], fill="white", sw=3.0))
    # Big fun colorable POLKA DOTS across doors, hood, and rear!
    for dx, dy, dr in (
        (146, 488, 18), (218, 488, 20), (274, 514, 22), (332, 484, 20),
        (386, 512, 18), (446, 488, 18), (246, 540, 14),
    ):
        s.append(oval(dx, dy, dr, dr, fill="white", sw=2.6))
    # Rounded fenders, chrome bumpers, headlamp
    s.append(smooth_poly([(94, 566), (124, 496), (214, 496), (242, 566)], fill="white", sw=3.4))
    s.append(smooth_poly([(358, 566), (388, 496), (478, 496), (504, 566)], fill="white", sw=3.4))
    s.append(oval(494, 496, 18, 16, fill="white", sw=3.2))
    s.append(rrect(496, 548, 28, 16, 6, fill="white", sw=3.0))
    s.append(rrect(76, 548, 28, 16, 6, fill="white", sw=3.0))
    _vintage_wheel(s, 168, 574, r=44, spokes=8, sw=3.6)
    _vintage_wheel(s, 434, 574, r=44, spokes=8, sw=3.6)
    return s


def draw_30_timeless_city_cruiser():
    s = []
    page_frame(s, "double")
    # Classic city avenue buildings with striped shop awnings flanking left & right
    s.append(rrect(48, 92, 118, 456, 4, fill="white", sw=3.0))
    s.append(rrect(434, 92, 118, 456, 4, fill="white", sw=3.0))
    for wy in (132, 212, 292):
        s.append(rrect(72, wy, 32, 46, 4, fill="white", sw=2.4))
        s.append(rrect(116, wy, 32, 46, 4, fill="white", sw=2.4))
        s.append(rrect(452, wy, 32, 46, 4, fill="white", sw=2.4))
        s.append(rrect(496, wy, 32, 46, 4, fill="white", sw=2.4))
    # Striped awnings over street cafes
    s.append(poly([(48, 376), (176, 376), (166, 418), (48, 418)], fill="white", sw=2.8))
    s.append(poly([(424, 376), (552, 376), (552, 418), (434, 418)], fill="white", sw=2.8))
    for ax in (80, 112, 144, 456, 488, 520):
        s.append(line(ax, 376, ax, 418, sw=2.0))
    cloud_scroll(s, 300, 118, scale=0.92, sw=2.6)
    # Perspective avenue road receding behind the car
    s.append(line(48, 636, 552, 636, sw=3.4))
    s.append(line(166, 548, 48, 668, sw=2.6))
    s.append(line(434, 548, 552, 668, sw=2.6))
    # FRONT-VIEW SYMMETRICAL TIMELESS BEETLE CRUISER PORTRAIT!
    # Tires peeking beneath fenders
    s.append(rrect(126, 548, 64, 128, 18, fill="white", sw=3.8))
    s.append(rrect(410, 548, 64, 128, 18, fill="white", sw=3.8))
    for ty in (584, 612, 640):
        s.append(line(134, ty, 182, ty, sw=2.4))
        s.append(line(418, ty, 466, ty, sw=2.4))
    # Sweeping domed roof & cabin
    s.append(smooth_poly([
        (172, 364), (194, 248), (248, 206), (352, 206), (406, 248), (428, 364),
    ], fill="white", sw=3.8))
    # Big front curved windshield with wiper blades & rearview mirror!
    s.append(smooth_poly([
        (192, 354), (212, 266), (262, 242), (338, 242), (388, 266), (408, 354),
    ], fill="white", sw=3.2))
    s.append(rrect(278, 256, 44, 14, 5, fill="white", sw=2.4))
    s.append(line(248, 352, 286, 308, sw=2.8))
    s.append(line(336, 352, 372, 308, sw=2.8))
    # Side mirrors
    s.append(oval(150, 326, 18, 14, fill="white", sw=3.0))
    s.append(oval(450, 326, 18, 14, fill="white", sw=3.0))
    # Bulbous iconic front fenders & central tapered hood!
    s.append(smooth_poly([
        (106, 558), (108, 444), (144, 378), (210, 372), (214, 558),
    ], fill="white", sw=3.8))
    s.append(smooth_poly([
        (386, 558), (390, 372), (456, 378), (492, 444), (494, 558),
    ], fill="white", sw=3.8))
    s.append(smooth_poly([
        (194, 566), (206, 366), (394, 366), (406, 566),
    ], fill="white", sw=3.8))
    # Hood center chrome strip, round hood badge & smiling grille vents
    s.append(line(300, 370, 300, 496, sw=3.2))
    s.append(oval(300, 412, 18, 18, fill="white", sw=2.8))
    # Iconic round bug-eye headlights with inner rings!
    for hx in (158, 442):
        s.append(oval(hx, 442, 38, 38, fill="white", sw=3.6))
        s.append(oval(hx, 442, 26, 26, fill="white", sw=2.6))
        s.append(oval(hx, 442, 10, 10, fill="white", sw=2.2))
    # Wide smiling chrome front bumper with twin upright over-riders & license plate
    s.append(rrect(108, 544, 384, 34, 14, fill="white", sw=3.8))
    s.append(rrect(210, 526, 22, 64, 8, fill="white", sw=3.2))
    s.append(rrect(368, 526, 22, 64, 8, fill="white", sw=3.2))
    s.append(rrect(254, 586, 92, 42, 6, fill="white", sw=3.0))
    return s


# ===========================================================================
# CATEGORY 4: DOUBLE-DECKER & CITY BUSES (31 - 40)
# ===========================================================================

def draw_31_london_red_double_decker():
    s = []
    page_frame(s, "double")
    # Big Ben (Elizabeth Tower) iconic silhouette in right background!
    s.append(rrect(448, 222, 86, 316, 4, fill="white", sw=3.0))
    s.append(poly([(444, 222), (491, 96), (538, 222)], fill="white", sw=3.0))
    s.append(rrect(456, 238, 70, 70, 6, fill="white", sw=2.8))
    s.append(oval(491, 273, 26, 26, fill="white", sw=2.6))
    s.append(line(491, 273, 491, 254, sw=2.4))
    s.append(line(491, 273, 506, 273, sw=2.4))
    cloud_scroll(s, 172, 128, scale=0.92, sw=2.6)
    cloud_scroll(s, 342, 152, scale=0.76, sw=2.4)
    _road_strip(s, y=584)
    # Classic London Routemaster double-decker facing RIGHT!
    # Main tall rectangular body + protruding half-cab front nose
    s.append(rrect(76, 246, 376, 316, 22, fill="white", sw=3.8))
    # Protruding engine hood nose on right
    s.append(rrect(442, 434, 72, 124, 18, fill="white", sw=3.8))
    # Open rear boarding platform with vertical brass conductor pole!
    s.append(rrect(84, 412, 64, 146, 8, fill="white", sw=3.2))
    s.append(line(116, 412, 116, 558, sw=3.4))
    # Upper deck row of 5 rounded classic windows
    for wx in range(96, 408, 68):
        s.append(rrect(wx, 274, 54, 72, 10, fill="white", sw=3.0))
    # Side horizontal destination / advert banner stripe between decks
    s.append(rrect(78, 366, 372, 34, 4, fill="white", sw=3.0))
    # Lower deck windows (3 main + driver cab window)
    for wx in (164, 234, 304):
        s.append(rrect(wx, 418, 58, 72, 10, fill="white", sw=3.0))
    s.append(rrect(376, 418, 58, 72, 10, fill="white", sw=3.0))
    # Engine hood vents, round headlamp & front bumper
    for vx in (466, 480, 494):
        s.append(line(vx, 456, vx, 514, sw=2.2))
    s.append(oval(512, 474, 14, 14, fill="white", sw=3.0))
    s.append(rrect(504, 536, 22, 16, 5, fill="white", sw=2.8))
    # Front and rear heavy-duty bus wheels with arches
    s.append(oval(198, 566, 48, 46, fill="white", sw=3.4))
    s.append(oval(426, 566, 48, 46, fill="white", sw=3.4))
    _vintage_wheel(s, 198, 568, r=42, spokes=8, sw=3.6)
    _vintage_wheel(s, 426, 568, r=42, spokes=8, sw=3.6)
    return s


def draw_32_heritage_city_sightseer():
    s = []
    page_frame(s, "corners")
    # Classical city museum dome skyline behind
    s.append(rrect(64, 212, 134, 152, 4, fill="white", sw=2.6))
    s.append(arc(131, 212, 54, 48, 180, 180, sw=2.8))
    s.append(line(131, 164, 131, 136, sw=2.6))
    s.append(rrect(412, 196, 120, 168, 4, fill="white", sw=2.6))
    s.append(poly([(408, 196), (472, 148), (536, 196)], fill="white", sw=2.8))
    cloud_scroll(s, 294, 118, scale=0.92, sw=2.6)
    _road_strip(s, y=584)
    # Open-top sightseeing double-decker facing LEFT!
    # Lower enclosed deck
    s.append(rrect(88, 396, 424, 168, 20, fill="white", sw=3.8))
    # Open-air upper deck side railing wall!
    s.append(rrect(94, 316, 412, 82, 12, fill="white", sw=3.6))
    # Rear half striped sun canopy supported by slender stanchion poles!
    for px in (276, 390, 496):
        s.append(line(px, 212, px, 316, sw=3.2))
    s.append(poly([(264, 212), (512, 212), (506, 248), (270, 248)], fill="white", sw=3.4))
    for sx in range(298, 498, 34):
        s.append(line(sx, 212, sx, 248, sw=2.2))
    # Open upper-deck sightseeing benches peeking above the railing!
    for bx in (132, 192, 252, 316, 378, 440):
        s.append(rrect(bx, 286, 36, 30, 8, fill="white", sw=2.8))
    # Festive triangular tour pennants draped along upper deck side!
    s.append(line(102, 328, 498, 328, sw=2.6))
    for tx in range(108, 480, 44):
        s.append(poly([(tx, 328), (tx + 38, 328), (tx + 19, 366)], fill="white", sw=2.4))
    # Front megaphone tour speaker & slanted front windshield on left
    s.append(poly([(106, 296), (132, 282), (132, 312)], fill="white", sw=2.6))
    s.append(poly([(96, 412), (144, 412), (144, 492), (96, 492)], fill="white", sw=3.0))
    # Panoramic lower tour windows
    for wx in (160, 232, 304, 376, 448):
        s.append(rrect(wx, 414, 56, 76, 10, fill="white", sw=3.0))
    # Headlight, front bumper & wide touring wheels
    s.append(oval(86, 514, 14, 14, fill="white", sw=3.0))
    s.append(rrect(72, 542, 30, 14, 5, fill="white", sw=2.8))
    _vintage_wheel(s, 174, 570, r=42, spokes=8, sw=3.6)
    _vintage_wheel(s, 426, 570, r=42, spokes=8, sw=3.6)
    return s


def draw_33_classic_express_omnibus():
    s = []
    page_frame(s, "double")
    # Flanking Victorian wrought-iron streetlamps on left and right!
    for lx in (90, 510):
        s.append(rrect(lx - 8, 224, 16, 412, 4, fill="white", sw=3.0))
        s.append(rrect(lx - 20, 616, 40, 24, 6, fill="white", sw=3.0))
        s.append(poly([(lx - 26, 224), (lx + 26, 224), (lx + 20, 158), (lx - 20, 158)], fill="white", sw=3.0))
        s.append(poly([(lx - 30, 158), (lx, 128), (lx + 30, 158)], fill="white", sw=3.0))
        s.append(oval(lx, 192, 10, 14, fill="white", sw=2.2))
    cloud_scroll(s, 300, 92, scale=0.88, sw=2.4)
    # Street base line
    s.append(line(48, 668, 552, 668, sw=3.6))
    # SYMMETRICAL FRONT-VIEW TOWERING DOUBLE-DECKER OMNIBUS!
    # Tires visible at lower left & right corners
    s.append(rrect(164, 588, 58, 104, 14, fill="white", sw=3.8))
    s.append(rrect(378, 588, 58, 104, 14, fill="white", sw=3.8))
    # Main towering bus front elevation
    s.append(rrect(152, 148, 296, 484, 28, fill="white", sw=4.0))
    # Roof curved destination crest & route number box
    s.append(rrect(218, 172, 164, 42, 8, fill="white", sw=3.0))
    # Upper-deck wide 4-pane panoramic windshield!
    for wx in (176, 240, 304, 368):
        s.append(rrect(wx, 232, 56, 118, 8, fill="white", sw=3.0))
    # Mid-deck horizontal classic express band
    s.append(rrect(154, 366, 292, 40, 4, fill="white", sw=3.2))
    # Lower deck driver windshield (left) + passenger entry glass (right)
    s.append(rrect(176, 424, 114, 96, 10, fill="white", sw=3.2))
    s.append(rrect(306, 424, 118, 96, 10, fill="white", sw=3.2))
    s.append(line(365, 424, 365, 520, sw=2.6))
    # Steering wheel silhouette inside driver window
    s.append(oval(232, 496, 26, 16, fill="white", sw=2.6))
    # Classic radiator grille slats & flanking round headlamps
    s.append(rrect(236, 536, 128, 72, 10, fill="white", sw=3.2))
    for gy in (550, 564, 578, 592):
        s.append(line(246, gy, 354, gy, sw=2.4))
    for hx in (194, 406):
        s.append(oval(hx, 568, 24, 24, fill="white", sw=3.4))
        s.append(oval(hx, 568, 12, 12, fill="white", sw=2.2))
    # Chrome front bumper & side wing mirrors
    s.append(rrect(136, 616, 328, 26, 10, fill="white", sw=3.6))
    s.append(rrect(126, 412, 18, 44, 6, fill="white", sw=2.8))
    s.append(rrect(456, 412, 18, 44, 6, fill="white", sw=2.8))
    return s


def draw_34_downtown_route_double_decker():
    s = []
    page_frame(s, "double")
    # Distant downtown city skyscrapers across top horizon
    for bx, bw, bh in ((60, 46, 146), (112, 54, 198), (172, 44, 134), (376, 52, 168), (434, 58, 214), (498, 46, 142)):
        s.append(rrect(bx, 342 - bh, bw, bh, 4, fill="white", sw=2.6))
    cloud_scroll(s, 276, 112, scale=0.86, sw=2.4)
    # Multi-arch grand stone city bridge spanning full width!
    s.append(poly([
        (48, 434), (552, 434), (552, 626), (518, 626),
        (508, 524), (452, 488), (396, 524), (386, 626),
        (344, 626), (334, 524), (278, 488), (222, 524), (212, 626),
        (170, 626), (160, 524), (104, 488), (64, 524), (48, 626),
    ], fill="white", sw=3.4))
    # Bridge railing posts
    s.append(line(48, 452, 552, 452, sw=2.6))
    # Flowing river waves & two sailboats gliding below the bridge!
    s.extend(open_curve([(48, 646), (148, 632), (248, 660), (356, 634), (464, 660), (552, 644)], sw=2.8))
    s.extend(open_curve([(48, 706), (162, 692), (280, 720), (392, 694), (496, 716), (552, 704)], sw=2.6))
    # Sailboat 1 (left) & Sailboat 2 (right)
    for sx, sy in ((152, 672), (432, 662)):
        s.append(poly([(sx - 44, sy), (sx + 44, sy), (sx + 30, sy + 24), (sx - 30, sy + 24)], fill="white", sw=2.8))
        s.append(poly([(sx - 4, sy - 6), (sx - 4, sy - 68), (sx + 34, sy - 6)], fill="white", sw=2.8))
        s.append(poly([(sx - 10, sy - 6), (sx - 10, sy - 54), (sx - 38, sy - 6)], fill="white", sw=2.6))
    # Sleek downtown double-decker cruising right across the bridge top!
    s.append(rrect(118, 224, 344, 188, 18, fill="white", sw=3.8))
    for wx in (136, 198, 260, 322, 384):
        s.append(rrect(wx, 244, 48, 52, 8, fill="white", sw=2.8))
    s.append(rrect(120, 308, 340, 20, 4, fill="white", sw=2.6))
    for wx in (136, 204, 272, 340):
        s.append(rrect(wx, 340, 54, 50, 8, fill="white", sw=2.8))
    s.append(rrect(406, 340, 42, 62, 6, fill="white", sw=2.8))
    _vintage_wheel(s, 194, 418, r=30, spokes=6, sw=3.2)
    _vintage_wheel(s, 392, 418, r=30, spokes=6, sw=3.2)
    return s


def draw_35_vintage_tramway_bus():
    s = []
    page_frame(s, "double")
    # Overhead catenary trolley power wire & support pole on left
    s.append(line(48, 154, 552, 154, sw=3.0))
    s.append(rrect(68, 134, 16, 466, 4, fill="white", sw=3.0))
    s.append(line(84, 154, 146, 188, sw=2.6))
    # Steep hillside European/San Francisco terraced townhouses behind
    for tx, ty, tw, th in ((128, 224, 96, 192), (232, 196, 108, 220), (348, 212, 102, 204), (456, 236, 92, 180)):
        s.append(rrect(tx, ty, tw, th, 4, fill="white", sw=2.6))
        s.append(rrect(tx + 16, ty + 24, 24, 34, 3, fill="white", sw=2.0))
        s.append(rrect(tx + tw - 40, ty + 24, 24, 34, 3, fill="white", sw=2.0))
    # Steel tram rail tracks along bottom street
    s.append(line(48, 608, 552, 608, sw=3.6))
    s.append(line(48, 624, 552, 624, sw=3.0))
    for rx in range(74, 536, 48):
        s.append(line(rx, 608, rx - 14, 624, sw=2.2))
    # Angled spring-loaded rooftop trolley pole reaching wire!
    s.append(line(272, 294, 424, 154, sw=3.6))
    s.append(oval(424, 154, 10, 10, fill="white", sw=2.6))
    # Heritage vintage tramway streetcar with raised clerestory roof!
    s.append(rrect(164, 290, 272, 34, 10, fill="white", sw=3.4))
    for cx in range(182, 412, 38):
        s.append(rrect(cx, 298, 26, 18, 4, fill="white", sw=2.2))
    # Overhanging curved tram main roof
    s.append(rrect(94, 320, 412, 26, 12, fill="white", sw=3.6))
    # Open-sided veranda decks + center enclosed cabin + brass bell!
    s.append(rrect(108, 346, 384, 214, 14, fill="white", sw=3.8))
    # Scalloped awning stripes below roofline
    for sx in range(120, 470, 44):
        s.append(arc(sx + 22, 358, 22, 14, 0, 180, sw=2.6))
    # Arched heritage tram windows
    for wx in (176, 236, 296, 356):
        s.append(rrect(wx, 378, 48, 86, 14, fill="white", sw=3.0))
    # Open front & rear conductor vestibules with railings & bell
    s.append(rrect(116, 378, 48, 114, 8, fill="white", sw=2.8))
    s.append(rrect(436, 378, 48, 114, 8, fill="white", sw=2.8))
    s.append(oval(468, 356, 12, 12, fill="white", sw=2.6))
    # Lower wood paneling trim & cowcatcher fenders at both ends
    s.append(rrect(112, 492, 376, 56, 6, fill="white", sw=3.0))
    for px in range(156, 456, 48):
        s.append(rrect(px, 502, 34, 36, 4, fill="white", sw=2.2))
    s.append(poly([(108, 558), (74, 594), (114, 594)], fill="white", sw=3.0))
    s.append(poly([(492, 558), (526, 594), (486, 594)], fill="white", sw=3.0))
    # Twin steel rail bogie wheels!
    for wx in (194, 258, 342, 406):
        _vintage_wheel(s, wx, 586, r=26, spokes=6, sw=3.0)
    return s


def draw_36_royal_square_tour_bus():
    s = []
    page_frame(s, "corners")
    # Ornate wrought-iron royal palace gates & crowned stone pillars behind!
    for px in (72, 484):
        s.append(rrect(px, 184, 44, 376, 4, fill="white", sw=3.2))
        s.append(oval(px + 22, 162, 22, 22, fill="white", sw=3.0))
    s.append(line(116, 226, 484, 226, sw=3.2))
    s.append(line(116, 268, 484, 268, sw=2.6))
    for gx in range(140, 476, 32):
        s.append(line(gx, 210, gx, 434, sw=2.2))
    # Royal crown medallion atop the center palace archway
    s.append(arc(300, 226, 84, 62, 180, 180, sw=3.2))
    s.append(poly([(272, 164), (278, 134), (292, 152), (300, 126), (308, 152), (322, 134), (328, 164)], fill="white", sw=2.8))
    # Stone royal plaza tiles along bottom
    s.append(line(48, 596, 552, 596, sw=3.4))
    for tx in range(88, 540, 68):
        s.append(line(tx, 596, tx - 26, 654, sw=2.2))
    # 1920s EDWARDIAN OPEN-STAIRCASE OMNIBUS facing right!
    # Open upper railing deck with wooden slat benches
    s.append(rrect(128, 286, 288, 78, 8, fill="white", sw=3.6))
    for rx in range(152, 404, 34):
        s.append(line(rx, 286, rx, 364, sw=2.2))
    for bx in (164, 224, 284, 344):
        s.append(rrect(bx, 262, 40, 24, 6, fill="white", sw=2.8))
    # Main enclosed lower coach body + brass engine bonnet
    s.append(rrect(124, 364, 296, 186, 12, fill="white", sw=3.8))
    s.append(poly([(420, 424), (496, 434), (504, 542), (420, 542)], fill="white", sw=3.8))
    # Sweeping exposed CURVED REAR STAIRCASE climbing to the upper deck!
    s.append(ribbon([(74, 536), (78, 434), (124, 336)], [16, 16, 16], fill="white", sw=3.4))
    for sy in (506, 474, 442, 410, 378):
        s.append(line(68, sy, 118, sy - 14, sw=2.6))
    # Arched coach windows & vintage brass carriage headlamp
    for wx in (148, 214, 280, 346):
        s.append(rrect(wx, 386, 54, 78, 12, fill="white", sw=3.0))
    s.append(oval(504, 464, 16, 18, fill="white", sw=3.2))
    s.append(rrect(496, 526, 26, 14, 5, fill="white", sw=2.8))
    # Large antique spoked carriage-style bus wheels!
    _vintage_wheel(s, 188, 562, r=46, spokes=10, sw=3.6)
    _vintage_wheel(s, 438, 562, r=44, spokes=10, sw=3.6)
    return s


def draw_37_upper_deck_panorama_bus():
    s = []
    page_frame(s, "double")
    # Classic 1950s desert highway mesas & saguaro cacti in backdrop!
    s.append(poly([(48, 464), (96, 326), (222, 326), (264, 464)], fill="white", sw=3.0))
    s.append(poly([(386, 464), (434, 348), (534, 348), (552, 412), (552, 464)], fill="white", sw=3.0))
    # Saguaro cactus on far right
    s.append(rrect(504, 374, 18, 134, 9, fill="white", sw=2.8))
    s.append(rrect(480, 408, 26, 14, 6, fill="white", sw=2.6))
    s.append(rrect(480, 382, 14, 36, 6, fill="white", sw=2.6))
    s.append(rrect(520, 424, 24, 14, 6, fill="white", sw=2.6))
    s.append(rrect(532, 396, 14, 38, 6, fill="white", sw=2.6))
    cloud_scroll(s, 304, 136, scale=0.96, sw=2.6)
    _road_strip(s, y=584)
    # 1950s STEPPED TWIN-LEVEL SCENICRUISER PANORAMA COACH facing LEFT!
    # Sweeping lower nose + dramatic stepped-up upper observation dome!
    coach = poly([
        (68, 548), (68, 422), (104, 364), (214, 356), (242, 302),
        (518, 302), (532, 346), (528, 548),
    ], fill="white", sw=3.8)
    s.append(coach)
    # Iconic wraparound driver windshield & lower front windows
    s.append(poly([(84, 386), (144, 382), (144, 456), (78, 456)], fill="white", sw=3.0))
    s.append(rrect(158, 384, 58, 70, 8, fill="white", sw=3.0))
    # Stepped-up upper panoramic glass dome windows + curved skylight roof!
    for wx in (242, 312, 382, 452):
        s.append(rrect(wx, 326, 60, 74, 10, fill="white", sw=3.0))
    s.append(line(246, 314, 514, 314, sw=2.4))
    # Classic 1950s ribbed chrome side fluting lines along lower hull
    for fy in (466, 482, 498, 514):
        s.append(line(164, fy, 518, fy, sw=2.2))
    # Sweeping side decorative speed-wing arrow
    s.append(poly([(106, 486), (242, 466), (242, 504)], fill="white", sw=2.8))
    # Headlight & chrome front bumper
    s.append(oval(72, 498, 14, 14, fill="white", sw=3.0))
    s.append(rrect(56, 532, 28, 16, 6, fill="white", sw=2.8))
    # Iconic TANDEM REAR AXLES (two rear wheels!) + front wheel!
    _vintage_wheel(s, 148, 566, r=36, spokes=6, sw=3.4)
    _vintage_wheel(s, 376, 566, r=36, spokes=6, sw=3.4)
    _vintage_wheel(s, 458, 566, r=36, spokes=6, sw=3.4)
    return s


def draw_38_old_town_transit_bus():
    s = []
    page_frame(s, "double")
    # Overhead TWIN catenary electric trolleybus power wires!
    s.append(line(48, 148, 552, 148, sw=2.8))
    s.append(line(48, 174, 552, 174, sw=2.8))
    # Classic round "BUS STOP" lollipop sign on right curb!
    s.append(rrect(510, 294, 12, 276, 4, fill="white", sw=2.8))
    s.append(oval(516, 266, 34, 34, fill="white", sw=3.2))
    s.append(oval(516, 266, 22, 22, fill="white", sw=2.2))
    # Old-town brick storefront façade behind
    s.append(rrect(58, 224, 384, 212, 4, fill="white", sw=2.6))
    for wx in (86, 172, 258, 344):
        s.append(rrect(wx, 254, 58, 72, 6, fill="white", sw=2.4))
    _road_strip(s, y=578)
    # Twin parallel angled trolley poles reaching both overhead power wires!
    s.append(line(238, 368, 108, 148, sw=3.4))
    s.append(line(268, 368, 146, 174, sw=3.4))
    s.append(oval(108, 148, 9, 9, fill="white", sw=2.4))
    s.append(oval(146, 174, 9, 9, fill="white", sw=2.4))
    # Retro rounded 1950s single-deck electric trolleybus facing RIGHT!
    s.append(rrect(74, 368, 412, 188, 34, fill="white", sw=3.8))
    # Rooftop power retriever box
    s.append(rrect(218, 352, 74, 18, 6, fill="white", sw=3.0))
    # Rounded panoramic passenger windows + bi-fold front accordion door!
    for wx in (100, 168, 236, 304):
        s.append(rrect(wx, 396, 56, 68, 12, fill="white", sw=3.0))
    # Bi-fold accordion entry door near front
    s.append(rrect(374, 396, 50, 146, 8, fill="white", sw=3.0))
    s.append(line(399, 396, 399, 542, sw=2.6))
    s.append(rrect(382, 408, 12, 54, 3, fill="white", sw=2.0))
    s.append(rrect(405, 408, 12, 54, 3, fill="white", sw=2.0))
    # Curved wraparound front windshield & route sign box
    s.append(rrect(436, 396, 38, 68, 10, fill="white", sw=3.0))
    s.append(rrect(434, 374, 34, 16, 4, fill="white", sw=2.4))
    # Retro chrome swooping side belt molding
    s.append(line(78, 482, 372, 482, sw=3.2))
    s.append(line(78, 496, 372, 496, sw=2.2))
    # Front headlight & bumper
    s.append(oval(484, 502, 14, 14, fill="white", sw=3.0))
    s.append(rrect(476, 534, 24, 16, 6, fill="white", sw=2.8))
    _vintage_wheel(s, 174, 564, r=42, spokes=8, sw=3.6)
    _vintage_wheel(s, 406, 564, r=42, spokes=8, sw=3.6)
    return s


def draw_39_grand_avenue_omnibus():
    s = []
    page_frame(s, "scroll")
    # Grand winter/holiday boulevard trees on left and right + starry sky
    for tx in (88, 512):
        s.append(rrect(tx - 10, 296, 20, 274, 4, fill="white", sw=3.0))
        s.append(oval(tx, 254, 46, 54, fill="white", sw=3.0))
        s.append(oval(tx, 198, 36, 40, fill="white", sw=2.8))
    for sx, sy, sr in ((176, 118, 18), (300, 96, 22), (424, 122, 18)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.44, 5), fill="white", sw=2.4))
    _road_strip(s, y=584)
    # Festive holiday double-decker omnibus facing RIGHT!
    s.append(rrect(112, 232, 364, 326, 24, fill="white", sw=3.8))
    # Upper-deck windows with cozy curtains
    for wx in (134, 204, 274, 344, 412):
        s.append(rrect(wx, 258, 54, 72, 10, fill="white", sw=3.0))
    # Draped holiday PINE GARLANDS & hanging round ornaments along middle deck!
    for gx in (152, 232, 312, 392):
        s.append(arc(gx + 34, 344, 42, 24, 0, 180, sw=3.6))
        s.append(oval(gx + 34, 378, 14, 14, fill="white", sw=2.6))
    # Lower deck windows
    for wx in (134, 212, 290, 368):
        s.append(rrect(wx, 412, 62, 74, 10, fill="white", sw=3.0))
    # Giant festive HOLIDAY WREATH & RIBBON BOW mounted on the front nose!
    s.append(oval(476, 474, 36, 36, fill="white", sw=3.4))
    s.append(oval(476, 474, 16, 16, fill="white", sw=2.8))
    s.append(poly([(462, 442), (446, 422), (476, 436), (506, 422), (490, 442)], fill="white", sw=2.6))
    # Rooftop festive bell & gift boxes strapped to the roof!
    s.append(rrect(164, 184, 56, 48, 6, fill="white", sw=3.0))
    s.append(line(192, 184, 192, 232, sw=2.4))
    s.append(line(164, 208, 220, 208, sw=2.4))
    s.append(rrect(236, 196, 48, 36, 6, fill="white", sw=3.0))
    s.append(line(260, 196, 260, 232, sw=2.4))
    # Wheels
    _vintage_wheel(s, 196, 566, r=42, spokes=8, sw=3.6)
    _vintage_wheel(s, 398, 566, r=42, spokes=8, sw=3.6)
    return s


def draw_40_museum_double_decker():
    s = []
    page_frame(s, "double")
    # Grand vaulted glass-roof transport museum hall arching overhead!
    s.append(arc(300, 316, 252, 246, 180, 180, sw=3.4))
    s.append(arc(300, 316, 214, 208, 180, 180, sw=2.4))
    for ang in (210, 240, 270, 300, 330):
        rad = math.radians(ang)
        s.append(line(300 + math.cos(rad) * 214, 316 + math.sin(rad) * 208,
                      300 + math.cos(rad) * 252, 316 + math.sin(rad) * 246, sw=2.4))
    # Museum display plinth / polished floor + framed heritage plaque on right
    s.append(rrect(58, 594, 484, 36, 8, fill="white", sw=3.4))
    s.append(rrect(476, 496, 58, 98, 6, fill="white", sw=2.8))
    s.append(rrect(486, 508, 38, 34, 4, fill="white", sw=2.2))
    # Antique 1912 spoked-wheel wooden double-decker museum coach facing LEFT!
    # Open upper railing with decorative scrolled end panels
    s.append(rrect(164, 252, 268, 76, 10, fill="white", sw=3.6))
    for ux in range(192, 412, 36):
        s.append(oval(ux, 290, 12, 22, fill="white", sw=2.2))
    # Main wooden heritage coach body + open front driver bench + brass radiator nose
    s.append(rrect(158, 328, 280, 198, 12, fill="white", sw=3.8))
    s.append(poly([(158, 408), (94, 418), (88, 522), (158, 522)], fill="white", sw=3.8))
    # Tall brass radiator shell & carriage lamp on front left
    s.append(rrect(84, 416, 18, 96, 6, fill="white", sw=3.0))
    s.append(oval(94, 400, 14, 14, fill="white", sw=2.8))
    # Arched museum coach windows + scrolled woodwork panels
    for wx in (176, 238, 300, 362):
        s.append(rrect(wx, 352, 50, 82, 14, fill="white", sw=3.0))
    s.append(rrect(176, 452, 236, 54, 8, fill="white", sw=2.8))
    s.append(oval(294, 479, 54, 18, fill="white", sw=2.4))
    # Large antique wooden artillery-spoke wheels!
    _vintage_wheel(s, 146, 546, r=46, spokes=12, sw=3.6)
    _vintage_wheel(s, 384, 546, r=48, spokes=12, sw=3.6)
    # Velvet museum stanchion posts & draped barrier ropes in foreground!
    for sx in (94, 232, 368, 504):
        s.append(rrect(sx - 6, 646, 12, 68, 4, fill="white", sw=2.8))
        s.append(oval(sx, 642, 12, 12, fill="white", sw=2.8))
        s.append(rrect(sx - 16, 708, 32, 12, 4, fill="white", sw=2.8))
    for rx in (163, 300, 436):
        s.append(arc(rx, 654, 68, 26, 0, 180, sw=3.2))
    return s


# ===========================================================================
# CATEGORY 5: VINTAGE BIPLANES (41 - 50)
# ===========================================================================

def draw_41_barnstormer_stunt_biplane():
    s = []
    page_frame(s, "double")
    # Billowy sky clouds across top & bottom
    cloud_scroll(s, 144, 146, scale=1.0, sw=2.8)
    cloud_scroll(s, 444, 174, scale=0.92, sw=2.8)
    cloud_scroll(s, 168, 642, scale=1.08, sw=2.8)
    cloud_scroll(s, 438, 668, scale=0.96, sw=2.8)
    # Classic SIDE-PROFILE barnstormer biplane flying RIGHT!
    # Tapered fuselage + tail rudder fin
    fuselage = smooth_poly([
        (88, 382), (104, 304), (144, 306), (174, 368), (274, 364),
        (366, 352), (464, 354), (484, 398), (464, 442), (354, 446),
        (178, 424), (92, 412),
    ], fill="white", sw=3.8)
    s.append(fuselage)
    # Tail horizontal stabilizer & vertical rudder stripes
    s.append(oval(128, 396, 34, 14, fill="white", sw=3.0))
    s.append(line(122, 308, 122, 382, sw=2.4))
    # Pilot head with goggles & long fluttering scarf streaming behind!
    s.append(oval(266, 344, 20, 20, fill="white", sw=3.2))
    s.append(oval(278, 342, 10, 8, fill="white", sw=2.6))
    s.append(ribbon([(252, 354), (212, 336), (174, 354)], [10, 12, 8], fill="white", sw=2.8))
    # Fuselage racing lightning stripe & round aviation star emblem!
    s.append(poly([(176, 394), (356, 386), (356, 408), (176, 404)], fill="white", sw=2.6))
    s.append(oval(224, 398, 22, 22, fill="white", sw=2.6))
    s.append(poly(star_pts(224, 398, 14, 6, 5), fill="white", sw=2.0))
    # Sweeping UPPER & LOWER stacked biplane wings with N-struts & rigging wires!
    s.append(rrect(264, 244, 186, 34, 16, fill="white", sw=3.8))
    s.append(rrect(276, 434, 174, 32, 14, fill="white", sw=3.8))
    # Interplane N-struts & bracing wires
    s.append(rrect(306, 276, 12, 158, 4, fill="white", sw=3.0))
    s.append(rrect(404, 276, 12, 158, 4, fill="white", sw=3.0))
    s.append(line(318, 278, 404, 434, sw=2.4))
    s.append(line(404, 278, 318, 434, sw=2.4))
    # Nose spinner & spinning propeller disc!
    s.append(oval(492, 398, 18, 24, fill="white", sw=3.4))
    s.append(oval(506, 398, 14, 96, fill="white", sw=3.2))
    # Fixed V-strut landing gear & spoked wheel!
    s.append(line(362, 464, 392, 536, sw=3.4))
    s.append(line(426, 464, 392, 536, sw=3.4))
    _vintage_wheel(s, 392, 542, r=32, spokes=6, sw=3.4)
    # Speed wind streaks behind tail
    s.append(line(58, 346, 98, 346, sw=2.4))
    s.append(line(54, 428, 108, 428, sw=2.4))
    return s


def draw_42_sky_mail_twin_wing():
    s = []
    page_frame(s, "corners")
    # Radiant sky rays behind the front-view biplane
    for ang in range(-150, -20, 22):
        rad = math.radians(ang)
        s.append(line(300 + math.cos(rad) * 140, 390 + math.sin(rad) * 140,
                      300 + math.cos(rad) * 244, 390 + math.sin(rad) * 244, sw=2.2))
    cloud_scroll(s, 142, 654, scale=0.96, sw=2.6)
    cloud_scroll(s, 458, 654, scale=0.96, sw=2.6)
    # DRAMATIC SYMMETRICAL FRONT-VIEW BIPLANE FLYING STRAIGHT TOWARD VIEWER!
    # Vertical tail fin peeking over center top
    s.append(smooth_poly([(284, 316), (292, 224), (308, 224), (316, 316)], fill="white", sw=3.4))
    # Horizontal tailplane behind wings
    s.append(rrect(214, 336, 172, 18, 8, fill="white", sw=3.0))
    # Full-span UPPER & LOWER wings!
    s.append(rrect(58, 284, 484, 40, 18, fill="white", sw=4.0))
    s.append(rrect(74, 456, 452, 38, 18, fill="white", sw=4.0))
    # 4 vertical interplane struts + dramatic X-cross rigging wires!
    for sx in (128, 214, 376, 462):
        s.append(rrect(sx, 324, 12, 132, 4, fill="white", sw=3.0))
    s.append(line(140, 324, 214, 456, sw=2.2))
    s.append(line(214, 324, 140, 456, sw=2.2))
    s.append(line(388, 324, 462, 456, sw=2.2))
    s.append(line(462, 324, 388, 456, sw=2.2))
    # Round radial engine cowling + star cylinder fins!
    s.append(oval(300, 412, 74, 74, fill="white", sw=4.0))
    s.append(oval(300, 412, 54, 54, fill="white", sw=3.0))
    for i in range(7):
        a = math.radians(i * (360.0 / 7.0) - 90)
        s.append(rot_oval(300 + math.cos(a) * 42, 412 + math.sin(a) * 42, 16, 10, math.degrees(a), fill="white", sw=2.4))
    # Giant angled 2-blade wooden propeller + center spinner hub!
    s.append(rot_oval(300, 412, 134, 18, -28, fill="white", sw=3.6))
    s.append(oval(300, 412, 22, 22, fill="white", sw=3.4))
    # Symmetrical V-strut fixed landing gear & front-view tires!
    s.append(line(248, 494, 214, 588, sw=3.6))
    s.append(line(352, 494, 386, 588, sw=3.6))
    s.append(line(214, 588, 386, 588, sw=3.4))
    s.append(rrect(192, 550, 32, 78, 12, fill="white", sw=3.6))
    s.append(rrect(376, 550, 32, 78, 12, fill="white", sw=3.6))
    # Mail wings badge banner underneath
    s.append(rrect(244, 654, 112, 42, 10, fill="white", sw=3.0))
    return s


def draw_43_cloud_hopper_biplane():
    s = []
    page_frame(s, "double")
    # Giant dramatic LOOP-DE-LOOP circular stunt smoke ribbon filling the sky!
    loop_pts = []
    for i in range(28):
        ang = math.radians(145 - i * 13.5)
        lx = 300 + math.cos(ang) * 182
        ly = 434 + math.sin(ang) * 182
        loop_pts.append((lx, ly))
    s.append(ribbon([(72, 616), (144, 608), (224, 588)] + loop_pts, [16] * (len(loop_pts) + 3), fill="white", sw=3.0))
    # Fluffy cumulus clouds & sparkling stars framing the loop!
    cloud_scroll(s, 118, 164, scale=0.82, sw=2.6)
    cloud_scroll(s, 482, 184, scale=0.82, sw=2.6)
    cloud_scroll(s, 468, 668, scale=0.92, sw=2.6)
    for sx, sy, sr in ((108, 384, 18), (496, 404, 20), (300, 434, 24), (138, 684, 16)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.44, 5), fill="white", sw=2.4))
    # INVERTED (UPSIDE-DOWN) STUNT BIPLANE flying LEFT at the top apex of the loop!
    # Fuselage upside-down
    s.append(smooth_poly([
        (202, 232), (224, 198), (384, 212), (434, 236), (424, 286),
        (394, 284), (374, 248), (224, 264),
    ], fill="white", sw=3.8))
    # Inverted wheels pointing UP into the sky!
    s.append(line(246, 202, 232, 146, sw=3.2))
    s.append(line(286, 204, 232, 146, sw=3.2))
    _vintage_wheel(s, 232, 136, r=24, spokes=6, sw=3.0)
    # Inverted stacked wings (upper wing now below fuselage, lower wing above!)
    s.append(rrect(218, 286, 136, 26, 12, fill="white", sw=3.6))
    s.append(rrect(232, 188, 122, 24, 10, fill="white", sw=3.4))
    s.append(rrect(256, 212, 10, 74, 4, fill="white", sw=2.8))
    s.append(rrect(318, 212, 10, 74, 4, fill="white", sw=2.8))
    # Nose spinner & propeller on left
    s.append(oval(196, 232, 14, 18, fill="white", sw=3.2))
    s.append(oval(184, 232, 12, 68, fill="white", sw=3.0))
    # Inverted pilot helmet peeking downward!
    s.append(oval(338, 268, 16, 16, fill="white", sw=2.8))
    return s


def draw_44_airshow_star_biplane():
    s = []
    page_frame(s, "scroll")
    # Big sunburst rays radiating from lower left corner!
    s.append(arc(96, 684, 92, 92, 270, 90, sw=3.2))
    for ang in range(-85, 5, 18):
        rad = math.radians(ang)
        s.append(line(96 + math.cos(rad) * 102, 684 + math.sin(rad) * 102,
                      96 + math.cos(rad) * 260, 684 + math.sin(rad) * 260, sw=2.2))
    cloud_scroll(s, 446, 134, scale=0.88, sw=2.6)
    cloud_scroll(s, 142, 496, scale=0.84, sw=2.6)
    # Tow rope connecting biplane tail to a LONG WAVING CHECKERED AIRSHOW BANNER!
    s.append(line(242, 286, 278, 344, sw=2.8))
    banner = smooth_poly([
        (264, 344), (356, 376), (446, 358), (534, 404), (508, 456),
        (536, 514), (444, 476), (352, 494), (254, 458),
    ], fill="white", sw=3.6)
    s.append(banner)
    # Bold stars & decorative bands inside the waving airshow banner!
    s.append(poly(star_pts(318, 418, 28, 12, 5), fill="white", sw=2.8))
    s.append(poly(star_pts(398, 424, 32, 14, 5), fill="white", sw=2.8))
    s.append(poly(star_pts(472, 434, 24, 10, 5), fill="white", sw=2.6))
    # Sleek climbing airshow biplane angled UP-LEFT in upper left quadrant!
    s.append(smooth_poly([
        (88, 198), (114, 166), (222, 224), (272, 242), (256, 294),
        (224, 284), (194, 254), (96, 234),
    ], fill="white", sw=3.8))
    # Stacked angled wings via rotated ovals + struts
    s.append(rot_oval(162, 164, 74, 16, 24, fill="white", sw=3.6))
    s.append(rot_oval(146, 258, 68, 15, 24, fill="white", sw=3.6))
    s.append(line(128, 166, 118, 246, sw=3.0))
    s.append(line(192, 186, 182, 266, sw=3.0))
    # Spinning propeller & landing wheel
    s.append(rot_oval(78, 196, 12, 58, 24, fill="white", sw=3.0))
    _vintage_wheel(s, 116, 288, r=22, spokes=6, sw=3.0)
    # Sparkle stars around sky
    for sx, sy, sr in ((346, 214, 20), (476, 268, 22), (376, 616, 24), (474, 654, 18)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.44, 5), fill="white", sw=2.4))
    return s


def draw_45_pioneer_prop_plane():
    s = []
    page_frame(s, "double")
    # Rising horizon sun & wheeling seagulls over calm sea!
    s.append(arc(444, 496, 72, 72, 180, 180, sw=3.0))
    for ang in (-160, -130, -100, -70, -40, -15):
        rad = math.radians(ang)
        s.append(line(444 + math.cos(rad) * 84, 496 + math.sin(rad) * 84,
                      444 + math.cos(rad) * 110, 496 + math.sin(rad) * 110, sw=2.4))
    for gx, gy in ((136, 154), (212, 122), (434, 164)):
        s.extend(open_curve([(gx - 28, gy + 8), (gx - 12, gy - 8), (gx, gy + 4), (gx + 12, gy - 8), (gx + 28, gy + 8)], sw=2.6))
    cloud_scroll(s, 314, 146, scale=0.88, sw=2.4)
    # Horizon water line & rolling foreground sea waves!
    s.append(line(48, 496, 552, 496, sw=2.8))
    # Vintage maritime FLOATPLANE BIPLANE skimming right above the water!
    s.append(smooth_poly([
        (86, 366), (104, 298), (138, 300), (166, 354), (356, 344),
        (444, 348), (464, 384), (444, 422), (336, 426), (164, 404), (92, 396),
    ], fill="white", sw=3.8))
    # Upper & lower biplane wings + struts
    s.append(rrect(248, 254, 174, 30, 14, fill="white", sw=3.8))
    s.append(rrect(264, 414, 158, 28, 12, fill="white", sw=3.8))
    s.append(rrect(292, 284, 12, 130, 4, fill="white", sw=3.0))
    s.append(rrect(382, 284, 12, 130, 4, fill="white", sw=3.0))
    # Pilot cockpit + nose propeller
    s.append(oval(248, 336, 18, 18, fill="white", sw=3.0))
    s.append(oval(476, 384, 14, 82, fill="white", sw=3.2))
    # Sturdy V-struts holding TWIN LONG STEPPED PONTOON FLOATS!
    s.append(line(292, 442, 276, 514, sw=3.6))
    s.append(line(384, 442, 406, 514, sw=3.6))
    s.append(line(292, 442, 406, 514, sw=2.8))
    # Rear pontoon (slightly offset behind) + primary foreground pontoon!
    s.append(smooth_poly([(244, 518), (484, 518), (506, 542), (468, 556), (254, 552)], fill="white", sw=3.2))
    s.append(smooth_poly([(216, 536), (468, 536), (496, 566), (452, 584), (224, 578)], fill="white", sw=3.8))
    # Trailing water splash droplets behind floats
    for dx, dy, dr in ((174, 558, 12), (144, 536, 10), (118, 554, 8)):
        s.append(oval(dx, dy, dr, dr * 0.72, fill="white", sw=2.4))
    # Rolling ocean waves across bottom
    s.extend(open_curve([(48, 614), (142, 594), (242, 628), (354, 596), (462, 628), (552, 610)], sw=3.2))
    s.extend(open_curve([(48, 676), (156, 658), (268, 692), (378, 660), (478, 690), (552, 672)], sw=3.0))
    return s


def draw_46_alpine_courier_biplane():
    s = []
    page_frame(s, "corners")
    # Towering jagged snow-capped ALPINE MOUNTAIN PEAKS!
    s.append(poly([(48, 728), (168, 412), (288, 728)], fill="white", sw=3.4))
    s.append(poly([(132, 506), (168, 412), (204, 506), (186, 492), (168, 512), (150, 492)], fill="white", sw=2.6))
    s.append(poly([(204, 728), (344, 344), (484, 728)], fill="white", sw=3.6))
    s.append(poly([(294, 480), (344, 344), (394, 480), (368, 462), (344, 490), (320, 462)], fill="white", sw=2.6))
    s.append(poly([(374, 728), (484, 444), (552, 646), (552, 728)], fill="white", sw=3.2))
    # Alpine pine trees tucked in lower snow valley
    _pine_tree(s, 112, 728, w=58, h=114, sw=2.8)
    _pine_tree(s, 488, 728, w=62, h=122, sw=2.8)
    # Crisp 6-pointed geometric winter snowflakes floating in sky!
    for fx, fy, fr in ((114, 134, 24), (488, 128, 26), (496, 304, 20), (102, 336, 18)):
        for i in range(3):
            a = math.radians(i * 60)
            s.append(line(fx - math.cos(a) * fr, fy - math.sin(a) * fr,
                          fx + math.cos(a) * fr, fy + math.sin(a) * fr, sw=2.4))
        s.append(oval(fx, fy, fr * 0.28, fr * 0.28, fill="white", sw=2.2))
    # SKI-EQUIPPED WINTER COURIER BIPLANE flying LEFT over the alpine peaks!
    s.append(smooth_poly([
        (134, 248), (156, 214), (242, 212), (416, 224), (452, 168),
        (484, 170), (492, 246), (434, 266), (256, 286), (156, 284),
    ], fill="white", sw=3.8))
    # Stacked upper & lower wings + struts
    s.append(rrect(168, 136, 166, 28, 12, fill="white", sw=3.8))
    s.append(rrect(176, 278, 152, 26, 12, fill="white", sw=3.8))
    s.append(rrect(206, 164, 12, 114, 4, fill="white", sw=3.0))
    s.append(rrect(292, 164, 12, 114, 4, fill="white", sw=3.0))
    # Pilot with winter scarf & spinning nose prop
    s.append(oval(338, 208, 18, 18, fill="white", sw=3.0))
    s.append(oval(122, 248, 14, 78, fill="white", sw=3.2))
    # Curved SNOW SKIS mounted on V-struts beneath the lower wing!
    s.append(line(208, 304, 214, 356, sw=3.4))
    s.append(line(272, 304, 264, 356, sw=3.4))
    s.append(smooth_poly([(154, 342), (176, 360), (308, 360), (308, 374), (168, 374), (144, 350)], fill="white", sw=3.4))
    return s


def draw_47_golden_age_flyer():
    s = []
    page_frame(s, "double")
    # BIRD'S-EYE TOP-DOWN PATCHWORK COUNTRYSIDE FARM FIELDS BELOW!
    # Curved winding river ribbon cutting diagonally across the farm quilt
    s.append(ribbon([(72, 574), (196, 514), (356, 572), (528, 486)], [22, 26, 24, 24], fill="white", sw=3.2))
    # Patchwork field borders & crop furrow lines
    s.append(line(214, 48, 214, 520, sw=2.6))
    s.append(line(408, 48, 408, 550, sw=2.6))
    s.append(line(48, 236, 552, 236, sw=2.6))
    s.append(line(48, 636, 552, 636, sw=2.6))
    for fy in range(78, 224, 26):
        s.append(line(58, fy, 198, fy, sw=1.8))
    for fx in range(428, 542, 24):
        s.append(line(fx, 62, fx, 220, sw=1.8))
    # Tiny top-down red barn roof & round orchard trees on ground!
    s.append(rrect(76, 658, 92, 64, 6, fill="white", sw=3.0))
    s.append(line(76, 690, 168, 690, sw=2.6))
    for tx, ty, tr in ((464, 676, 26), (512, 694, 24), (492, 646, 22), (104, 312, 24), (148, 346, 22)):
        s.append(oval(tx, ty, tr, tr, fill="white", sw=2.6))
    # HEROIC TOP-DOWN BIRD'S-EYE VIEW GOLDEN AGE BIPLANE!
    # Tapered fuselage pointing straight UP (north) slightly angled!
    s.append(smooth_poly([
        (300, 134), (336, 174), (344, 368), (324, 566), (300, 608),
        (276, 566), (256, 368), (264, 174),
    ], fill="white", sw=4.0))
    # Wide sweeping rounded upper biplane wing from directly above!
    s.append(rrect(68, 226, 464, 114, 48, fill="white", sw=4.0))
    # Wing rib details & wingtip roundels!
    for rx in (148, 198, 248, 352, 402, 452):
        s.append(line(rx, 234, rx, 332, sw=2.2))
    for cx in (122, 478):
        s.append(oval(cx, 283, 30, 30, fill="white", sw=2.8))
        s.append(poly(star_pts(cx, 283, 18, 8, 5), fill="white", sw=2.2))
    # Twin tandem open cockpit cutouts!
    s.append(oval(300, 356, 24, 28, fill="white", sw=3.2))
    s.append(oval(300, 424, 22, 26, fill="white", sw=3.2))
    # Wide rounded horizontal tailplane & rudder line
    s.append(rrect(194, 526, 212, 58, 24, fill="white", sw=3.8))
    s.append(line(300, 526, 300, 606, sw=3.4))
    # Nose propeller bar spinning at front
    s.append(rrect(226, 120, 148, 18, 8, fill="white", sw=3.4))
    s.append(oval(300, 129, 16, 16, fill="white", sw=3.0))
    return s


def draw_48_sunburst_aerobatic_plane():
    s = []
    page_frame(s, "corners")
    # Giant geometric SUNBURST SUN at bottom-center with bold alternating rays!
    s.append(arc(300, 728, 142, 142, 180, 180, sw=3.8))
    s.append(arc(300, 728, 96, 96, 180, 180, sw=2.6))
    for ang in range(-170, -5, 16):
        rad = math.radians(ang)
        x1, y1 = 300 + math.cos(rad) * 154, 728 + math.sin(rad) * 154
        x2 = max(48, min(552, 300 + math.cos(rad) * 460))
        y2 = max(48, min(728, 728 + math.sin(rad) * 460))
        s.append(line(x1, y1, x2, y2, sw=2.2))
    # Twin parallel curving smoke trails sweeping across the sunburst sky!
    s.append(ribbon([(56, 444), (138, 364), (218, 284)], [14, 18, 22], fill="white", sw=2.8))
    s.append(ribbon([(132, 558), (226, 488), (318, 412)], [14, 18, 22], fill="white", sw=2.8))
    # FORMATION OF TWO MATCHING STUNT BIPLANES flying diagonally up-right!
    for ox, oy, sc in ((256, 226, 0.88), (376, 356, 0.88)):
        # Fuselage
        pts = [
            (ox - 88 * sc, oy + 26 * sc),
            (ox - 92 * sc, oy - 24 * sc),
            (ox - 62 * sc, oy - 16 * sc),
            (ox + 68 * sc, oy - 48 * sc),
            (ox + 92 * sc, oy - 28 * sc),
            (ox + 78 * sc, oy + 6 * sc),
            (ox - 74 * sc, oy + 44 * sc),
        ]
        s.append(smooth_poly(pts, fill="white", sw=3.6))
        # Upper & lower tilted wings
        s.append(rot_oval(ox + 8 * sc, oy - 68 * sc, 72 * sc, 15 * sc, -18, fill="white", sw=3.4))
        s.append(rot_oval(ox + 22 * sc, oy + 14 * sc, 66 * sc, 14 * sc, -18, fill="white", sw=3.4))
        s.append(line(ox - 16 * sc, oy - 56 * sc, ox - 4 * sc, oy + 22 * sc, sw=2.8))
        s.append(line(ox + 36 * sc, oy - 74 * sc, ox + 48 * sc, oy + 4 * sc, sw=2.8))
        # Spinning nose prop & landing wheel
        s.append(rot_oval(ox + 98 * sc, oy - 30 * sc, 11 * sc, 54 * sc, -18, fill="white", sw=3.0))
        _vintage_wheel(s, ox + 46 * sc, oy + 54 * sc, r=18 * sc, spokes=6, sw=2.8)
    # Cheerful sky stars
    for sx, sy, sr in ((112, 134, 22), (476, 138, 24), (104, 624, 20), (496, 616, 20)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.44, 5), fill="white", sw=2.4))
    return s


def draw_49_island_hopper_biplane():
    s = []
    page_frame(s, "double")
    # Ocean horizon & concentric tropical cove ripples at bottom!
    s.append(line(48, 528, 552, 528, sw=2.6))
    s.extend(open_curve([(48, 668), (154, 650), (274, 682), (404, 652), (552, 676)], sw=2.8))
    s.extend(open_curve([(48, 718), (168, 704), (308, 730), (442, 706), (552, 724)], sw=2.6))
    # Curved sandy tropical island dome!
    s.append(smooth_poly([(136, 618), (214, 556), (344, 544), (474, 566), (528, 618), (332, 642)], fill="white", sw=3.6))
    # Tall striped LIGHTHOUSE standing proudly on right side of island!
    s.append(poly([(392, 574), (408, 396), (456, 396), (472, 574)], fill="white", sw=3.4))
    for ly in (436, 476, 516, 552):
        s.append(line(402, ly, 462, ly, sw=2.6))
    s.append(rrect(402, 362, 60, 34, 6, fill="white", sw=3.2))
    s.append(poly([(396, 362), (432, 326), (468, 362)], fill="white", sw=3.2))
    # Lighthouse light beams shining out
    s.append(line(470, 374, 536, 356, sw=2.4))
    s.append(line(470, 384, 536, 404, sw=2.4))
    # Swaying beach palm tree on left of island
    _palm_tree(s, 232, 584, 198, 444, sw=3.0)
    # Tiny sailboat floating on left ocean cove
    s.append(poly([(68, 594), (132, 594), (120, 614), (80, 614)], fill="white", sw=2.6))
    s.append(poly([(98, 590), (98, 544), (128, 590)], fill="white", sw=2.6))
    # Tropical ISLAND HOPPER BIPLANE banking joyfully across upper sky!
    cloud_scroll(s, 456, 134, scale=0.86, sw=2.4)
    s.append(smooth_poly([
        (96, 236), (112, 182), (144, 184), (168, 228), (324, 218),
        (396, 224), (414, 256), (396, 286), (312, 290), (164, 272), (102, 264),
    ], fill="white", sw=3.8))
    s.append(rrect(226, 146, 148, 26, 12, fill="white", sw=3.6))
    s.append(rrect(238, 278, 136, 24, 12, fill="white", sw=3.6))
    s.append(rrect(264, 172, 10, 106, 4, fill="white", sw=2.8))
    s.append(rrect(342, 172, 10, 106, 4, fill="white", sw=2.8))
    s.append(oval(224, 212, 16, 16, fill="white", sw=2.8))
    s.append(oval(424, 254, 12, 68, fill="white", sw=3.0))
    _vintage_wheel(s, 334, 332, r=22, spokes=6, sw=3.0)
    return s


def draw_50_classic_aviation_hero():
    s = []
    page_frame(s, "double")
    cloud_scroll(s, 144, 118, scale=0.88, sw=2.6)
    cloud_scroll(s, 444, 126, scale=0.84, sw=2.6)
    # Classic curved arched corrugated AIRCRAFT HANGAR DOME behind!
    s.append(arc(328, 496, 216, 244, 180, 180, sw=3.8))
    s.append(line(112, 496, 544, 496, sw=3.4))
    # Corrugated roof ribs on hangar dome
    for rx in (184, 256, 328, 400, 472):
        s.append(line(rx, 294 if rx == 328 else 326, rx, 496, sw=2.2))
    # Open dark-framed hangar sliding doors
    s.append(rrect(218, 354, 220, 142, 6, fill="white", sw=3.4))
    s.append(rrect(164, 354, 54, 142, 4, fill="white", sw=2.8))
    s.append(rrect(438, 354, 54, 142, 4, fill="white", sw=2.8))
    # Tall airfield striped WINDSOCK POLE on left!
    s.append(rrect(76, 214, 12, 316, 4, fill="white", sw=3.0))
    s.append(poly([(88, 224), (176, 236), (176, 266), (88, 276)], fill="white", sw=3.0))
    for wx in (110, 134, 156):
        s.append(line(wx, 228, wx, 272, sw=2.4))
    # Checkered airfield tarmac runway floor!
    s.append(line(48, 530, 552, 530, sw=3.6))
    s.append(line(48, 656, 552, 656, sw=3.0))
    for rx in range(74, 534, 82):
        s.append(rrect(rx, 616, 48, 14, 4, fill="white", sw=2.2))
    # Proud VINTAGE BIPLANE parked nose-high on the tarmac!
    s.append(smooth_poly([
        (96, 578), (112, 524), (144, 526), (168, 558), (336, 486),
        (424, 466), (452, 496), (436, 538), (344, 558), (164, 588), (102, 594),
    ], fill="white", sw=3.8))
    # Stacked upper & lower wings resting at classic ground tail-dragger pitch!
    s.append(rot_oval(322, 404, 102, 19, -12, fill="white", sw=3.8))
    s.append(rot_oval(346, 548, 94, 18, -12, fill="white", sw=3.8))
    s.append(line(276, 424, 294, 544, sw=3.2))
    s.append(line(372, 404, 390, 524, sw=3.2))
    s.append(line(276, 424, 390, 524, sw=2.2))
    s.append(line(372, 404, 294, 544, sw=2.2))
    # Stationary 2-blade wooden prop + chocked main wheel + tail skid wheel!
    s.append(rot_oval(456, 496, 12, 74, -12, fill="white", sw=3.2))
    s.append(oval(456, 496, 14, 14, fill="white", sw=3.0))
    s.append(line(354, 560, 384, 622, sw=3.4))
    s.append(line(406, 548, 384, 622, sw=3.4))
    _vintage_wheel(s, 384, 624, r=32, spokes=8, sw=3.6)
    _vintage_wheel(s, 114, 608, r=14, spokes=4, sw=2.8)
    return s


PART_1B_ITEMS = [
    ("Parkway Bubble Car", "Classic Beetles & City Cars", draw_26_parkway_bubble_car),
    ("Sunday Drive Classic", "Classic Beetles & City Cars", draw_27_sunday_drive_classic),
    ("European Street Bug", "Classic Beetles & City Cars", draw_28_european_street_bug),
    ("Polka-Dot Vintage Car", "Classic Beetles & City Cars", draw_29_polka_dot_vintage_car),
    ("Timeless City Cruiser", "Classic Beetles & City Cars", draw_30_timeless_city_cruiser),
    ("London Red Double-Decker", "Double-Decker & City Buses", draw_31_london_red_double_decker),
    ("Heritage City Sightseer", "Double-Decker & City Buses", draw_32_heritage_city_sightseer),
    ("Classic Express Omnibus", "Double-Decker & City Buses", draw_33_classic_express_omnibus),
    ("Downtown Route Double-Decker", "Double-Decker & City Buses", draw_34_downtown_route_double_decker),
    ("Vintage Tramway Bus", "Double-Decker & City Buses", draw_35_vintage_tramway_bus),
    ("Royal Square Tour Bus", "Double-Decker & City Buses", draw_36_royal_square_tour_bus),
    ("Upper-Deck Panorama Bus", "Double-Decker & City Buses", draw_37_upper_deck_panorama_bus),
    ("Old Town Transit Bus", "Double-Decker & City Buses", draw_38_old_town_transit_bus),
    ("Grand Avenue Omnibus", "Double-Decker & City Buses", draw_39_grand_avenue_omnibus),
    ("Museum Double-Decker", "Double-Decker & City Buses", draw_40_museum_double_decker),
    ("Barnstormer Stunt Biplane", "Vintage Biplanes", draw_41_barnstormer_stunt_biplane),
    ("Sky Mail Twin-Wing", "Vintage Biplanes", draw_42_sky_mail_twin_wing),
    ("Cloud Hopper Biplane", "Vintage Biplanes", draw_43_cloud_hopper_biplane),
    ("Airshow Star Biplane", "Vintage Biplanes", draw_44_airshow_star_biplane),
    ("Pioneer Prop Plane", "Vintage Biplanes", draw_45_pioneer_prop_plane),
    ("Alpine Courier Biplane", "Vintage Biplanes", draw_46_alpine_courier_biplane),
    ("Golden Age Flyer", "Vintage Biplanes", draw_47_golden_age_flyer),
    ("Sunburst Aerobatic Plane", "Vintage Biplanes", draw_48_sunburst_aerobatic_plane),
    ("Island Hopper Biplane", "Vintage Biplanes", draw_49_island_hopper_biplane),
    ("Classic Aviation Hero", "Vintage Biplanes", draw_50_classic_aviation_hero),
]
