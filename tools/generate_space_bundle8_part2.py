#!/usr/bin/env python3
"""
Generates Color Fill Bundle 8: Outer Space & Sci-Fi Explorers (Part 2 — Drawings #51–#100)
and exports the complete 100-drawing Outer Space collection:
  - 100 crisp 600x800 B&W flood-fillable PNGs in bundles/bundle-8/images/b8_001.png .. b8_100.png
  - bundles/bundle-8/manifest.json (status: ready, version: 2)
  - bundles/bundle-8/README.md
  - app/src/main/assets/bundle_8_recipes.json
  - bundles/catalog.json (upgraded to status: ready, version: 2)
"""

import json
import math
import os
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_sea_creatures_part1 import (
    W,
    H,
    RAW_BASE,
    oval,
    rrect,
    poly,
    line,
    arc,
    rot_oval,
    smooth_poly,
    catmull_open,
    ribbon_pts,
    eye,
    star_pts,
    reg_poly,
    render_png,
)
from generate_space_bundle8_part1 import SPACE_BUNDLE_PART_1, bg_stars


# ===========================================================================
# 51–60: SPACE STATIONS & SATELLITES
# ===========================================================================

def draw_51_iss_space_station():
    s = []
    s.extend(bg_stars([(96, 130, 20), (506, 140, 22), (96, 680, 18), (504, 675, 20)]))
    # Long horizontal backbone truss beam
    s.append(rrect(52, 386, 496, 36, 8))
    # 8 giant solar array wings (4 pairs)
    for sx in (82, 152, 412, 482):
        # Upper solar panel wing
        s.append(rrect(sx - 24, 158, 48, 222, 6))
        for gy in range(202, 376, 42):
            s.append(line(sx - 24, gy, sx + 24, gy, sw=5))
        s.append(line(sx, 158, sx, 380, sw=5))
        # Lower solar panel wing
        s.append(rrect(sx - 24, 428, 48, 222, 6))
        for gy in range(472, 646, 42):
            s.append(line(sx - 24, gy, sx + 24, gy, sw=5))
        s.append(line(sx, 428, sx, 650, sw=5))
    # Pressurized habitat modules stacked vertically through center
    s.append(rrect(268, 240, 64, 340, 22))
    s.append(rrect(218, 365, 164, 78, 22))
    # Cupola observation dome & docked capsule
    s.append(oval(300, 232, 34, 24))
    s.append(oval(300, 404, 26, 26))
    s.append(oval(300, 588, 28, 24))
    s.append(line(268, 310, 332, 310, sw=7))
    s.append(line(268, 496, 332, 496, sw=7))
    return s


def draw_52_rotating_wheel_station():
    s = []
    s.extend(bg_stars([(86, 145, 20), (514, 145, 22), (86, 665, 20), (514, 665, 22)]))
    # 4 heavy spoke corridors radiating from central hub
    s.append(rrect(278, 175, 44, 460, 10))
    s.append(rrect(70, 383, 460, 44, 10))
    # Outer giant torus habitat ring
    s.append(oval(300, 405, 234, 234, fill="none", sw=54))
    s.append(oval(300, 405, 262, 262, fill="none", sw=8))
    s.append(oval(300, 405, 206, 206, fill="none", sw=8))
    # Ring window ports all around the torus!
    for i in range(12):
        ang = math.radians(i * 30 + 15)
        wx = 300 + 234 * math.cos(ang)
        wy = 405 + 234 * math.sin(ang)
        s.append(oval(wx, wy, 16, 16))
    # Central zero-G docking hub
    s.append(oval(300, 405, 76, 76))
    s.append(oval(300, 405, 42, 42))
    s.append(oval(300, 405, 16, 16))
    return s


def draw_53_dish_comms_satellite():
    s = []
    s.extend(bg_stars([(96, 150, 20), (506, 155, 22), (105, 650, 18)]))
    # Twin extended solar wing paddles (left & right)
    s.append(rrect(44, 342, 162, 118, 10))
    s.append(rrect(394, 342, 162, 118, 10))
    for gx in (98, 152, 448, 502):
        s.append(line(gx, 342, gx, 460, sw=6))
    s.append(line(44, 401, 206, 401, sw=6))
    s.append(line(394, 401, 556, 401, sw=6))
    # Connecting struts
    s.append(rrect(200, 386, 200, 30, 6))
    # Central foil-wrapped satellite cube body
    s.append(rrect(226, 315, 148, 174, 18))
    s.append(rrect(250, 340, 100, 124, 10))
    s.append(line(250, 402, 350, 402, sw=6))
    s.append(line(300, 340, 300, 464, sw=6))
    # Big parabolic communications dish on top emitting radio waves
    s.append(line(300, 315, 300, 265, sw=9))
    s.append(smooth_poly([(188, 212), (242, 268), (300, 282), (358, 268), (412, 212), (300, 236)]))
    s.append(line(300, 245, 300, 176, sw=7))
    s.append(oval(300, 170, 16, 16))
    # Radio signal arcs
    s.append(arc(300, 170, 58, 42, 210, 120, sw=6))
    s.append(arc(300, 170, 102, 72, 210, 120, sw=6))
    # Thruster nozzle at bottom
    s.append(poly([(274, 489), (326, 489), (344, 545), (256, 545)]))
    return s


def draw_54_webb_hex_telescope():
    s = []
    s.extend(bg_stars([(96, 145, 22), (506, 150, 22)]))
    # 3-layer diamond kite sunshield underneath!
    for dy in (44, 22, 0):
        s.append(poly([(300, 435 + dy), (532, 558 + dy), (300, 668 + dy), (68, 558 + dy)]))
    # Central support post
    s.append(rrect(278, 395, 44, 125, 8))
    # 7-hexagon honeycomb primary mirror array (center + 6 surrounding hexes)
    hex_r = 56
    dx = hex_r * 1.62
    dy_h = hex_r * 1.42
    centers = [
        (300, 275),
        (300 - dx, 275),
        (300 + dx, 275),
        (300 - dx * 0.5, 275 - dy_h),
        (300 + dx * 0.5, 275 - dy_h),
        (300 - dx * 0.5, 275 + dy_h),
        (300 + dx * 0.5, 275 + dy_h),
    ]
    for hx, hy in centers:
        s.append(poly(reg_poly(hx, hy, hex_r, 6, 30)))
    # Secondary mirror tripod sticking forward
    s.append(line(208, 225, 300, 105, sw=7))
    s.append(line(392, 225, 300, 105, sw=7))
    s.append(line(300, 355, 300, 105, sw=7))
    s.append(oval(300, 105, 24, 24))
    return s


def draw_55_hubble_telescope():
    s = []
    s.extend(bg_stars([(92, 130, 22), (512, 140, 22), (500, 660, 20), (108, 650, 18)]))
    # Tilted solar wings
    s.append(poly([(105, 295), (218, 345), (185, 435), (72, 385)]))
    s.append(poly([(382, 345), (495, 295), (528, 385), (415, 435)]))
    s.append(line(145, 315, 112, 402, sw=6))
    s.append(line(455, 315, 488, 402, sw=6))
    # Main optical telescope tube cylinder (angled slightly)
    s.append(rrect(218, 205, 164, 388, 24))
    s.append(rrect(198, 425, 204, 152, 22))
    # Hinged open aperture lens cover at top!
    s.append(poly([(222, 205), (382, 205), (446, 118), (288, 118)]))
    # Optical aperture rim ellipse
    s.append(oval(300, 208, 82, 26))
    s.append(oval(300, 208, 56, 16))
    # Equipment bay detail lines & rear dish
    s.append(line(218, 315, 382, 315, sw=7))
    s.append(rrect(245, 455, 110, 88, 12))
    s.append(line(265, 577, 235, 650, sw=7))
    s.append(oval(232, 658, 26, 14))
    return s


def draw_56_orbital_docking_ring():
    s = []
    s.extend(bg_stars([(88, 135, 20), (512, 135, 20), (88, 665, 20), (512, 665, 20)]))
    # Huge circular airlock bulkhead ring
    s.append(oval(300, 405, 238, 238))
    s.append(oval(300, 405, 178, 178))
    # 8 radial docking clamp latches around ring
    for i in range(8):
        ang = math.radians(i * 45)
        x1, y1 = 300 + 178 * math.cos(ang), 405 + 178 * math.sin(ang)
        x2, y2 = 300 + 238 * math.cos(ang), 405 + 238 * math.sin(ang)
        s.append(line(x1, y1, x2, y2, sw=9))
        mx, my = 300 + 208 * math.cos(ang + math.radians(22.5)), 405 + 208 * math.sin(ang + math.radians(22.5))
        s.append(oval(mx, my, 14, 14))
    # Heavy vault hatch door inside airlock
    s.append(rrect(192, 297, 216, 216, 42))
    # Central locking handwheel with 4 spokes
    s.append(oval(300, 405, 66, 66, fill="none", sw=12))
    s.append(line(234, 405, 366, 405, sw=9))
    s.append(line(300, 339, 300, 471, sw=9))
    s.append(oval(300, 405, 24, 24))
    return s


def draw_57_weather_radar_sat():
    s = []
    # Earth horizon & fluffy storm cloud below
    s.append(arc(300, 960, 500, 290, 200, 140, sw=8))
    s.append(oval(235, 645, 58, 36))
    s.append(oval(300, 628, 72, 44))
    s.append(oval(368, 648, 56, 34))
    # Radar scan cone beams sweeping down to cloud
    s.append(line(268, 435, 175, 615, sw=6))
    s.append(line(332, 435, 425, 615, sw=6))
    s.append(arc(300, 455, 86, 36, 25, 130, sw=6))
    s.append(arc(300, 515, 128, 44, 25, 130, sw=6))
    # Whip antennae on top
    s.append(line(245, 198, 175, 112, sw=7))
    s.append(oval(170, 108, 12, 12))
    s.append(line(355, 198, 425, 112, sw=7))
    s.append(oval(430, 108, 12, 12))
    s.append(line(300, 185, 300, 100, sw=7))
    s.append(oval(300, 94, 14, 14))
    # Downward conical radar scanner horn
    s.append(poly([(256, 368), (344, 368), (368, 442), (232, 442)]))
    # Octagonal weather drum satellite body
    s.append(poly(reg_poly(300, 278, 116, 8, 22.5)))
    # Vertical solar wrap stripes on drum
    for sx in (238, 278, 322, 362):
        s.append(line(sx, 176, sx, 380, sw=6))
    s.append(line(194, 278, 406, 278, sw=6))
    return s


def draw_58_space_elevator():
    s = []
    s.extend(bg_stars([(102, 155, 20), (498, 165, 22), (112, 455, 18)]))
    # Curved Earth surface base platform
    s.append(arc(300, 935, 460, 260, 200, 140, sw=8))
    s.append(poly([(190, 682), (235, 608), (365, 608), (410, 682)]))
    # Tall carbon-nanotube lattice tether rising straight to orbit!
    s.append(line(276, 188, 276, 610, sw=8))
    s.append(line(324, 188, 324, 610, sw=8))
    for ty in range(215, 600, 48):
        s.append(line(276, ty, 324, ty + 48, sw=5))
        s.append(line(324, ty, 276, ty + 48, sw=5))
    # Climbing elevator cabin halfway up!
    s.append(rrect(225, 365, 150, 98, 22))
    s.append(rrect(248, 386, 104, 52, 10))
    s.append(line(300, 386, 300, 438, sw=6))
    # Orbital counterweight space station anchored at top
    s.append(rrect(112, 146, 115, 42, 8))
    s.append(rrect(373, 146, 115, 42, 8))
    s.append(poly([(222, 115), (378, 115), (402, 198), (198, 198)]))
    s.append(oval(300, 156, 32, 24))
    return s


def draw_59_asteroid_mining_rig():
    s = []
    s.extend(bg_stars([(92, 138, 20), (508, 145, 22)]))
    # Giant craggy asteroid boulder across bottom
    s.append(poly([(56, 565), (156, 485), (305, 502), (455, 480), (544, 558), (528, 695), (310, 720), (88, 692)]))
    s.append(oval(158, 596, 38, 26))
    s.append(oval(445, 608, 42, 28))
    # Glowing crystal chunks embedded in asteroid!
    s.append(poly([(105, 515), (122, 462), (142, 505)]))
    s.append(poly([(462, 508), (492, 455), (508, 515)]))
    # 4 mechanical clamping legs gripping the rock
    s.append(line(212, 342, 142, 496, sw=11))
    s.append(line(388, 342, 458, 496, sw=11))
    s.append(oval(142, 496, 20, 14))
    s.append(oval(458, 496, 20, 14))
    # Giant spiral mining drill bit boring into center of asteroid
    s.append(poly([(264, 375), (336, 375), (300, 588)]))
    for dy in (415, 455, 495, 535):
        half = 36 * (588 - dy) / 213.0
        s.append(line(300 - half, dy, 300 + half, dy + 12, sw=6))
    # Rig industrial hopper & beacon tower on top
    s.append(rrect(192, 242, 216, 134, 18))
    s.append(rrect(225, 268, 150, 74, 10))
    s.append(poly([(255, 242), (275, 165), (325, 165), (345, 242)]))
    s.append(oval(300, 152, 24, 24))
    return s


def draw_60_deep_space_beacon():
    s = []
    # Rocky moonlet base
    s.append(arc(300, 930, 440, 260, 200, 140, sw=8))
    s.append(oval(172, 705, 36, 14))
    s.append(oval(432, 708, 44, 16))
    # Concentric expanding broadcast radio wave rings!
    for r in (66, 118, 174):
        s.append(arc(300, 172, r, r, 145, 70, sw=7))
        s.append(arc(300, 172, r, r, -35, 70, sw=7))
    # Tall tapered lattice radio tower spire
    s.append(poly([(284, 218), (316, 218), (378, 675), (222, 675)]))
    # Horizontal steel cross-beams & X bracing
    for ty in (295, 385, 480, 575):
        half = 16 + (ty - 218) * (62.0 / 457.0)
        s.append(line(300 - half, ty, 300 + half, ty, sw=7))
    s.append(line(274, 295, 342, 385, sw=6))
    s.append(line(326, 295, 258, 385, sw=6))
    s.append(line(258, 385, 355, 480, sw=6))
    s.append(line(342, 385, 245, 480, sw=6))
    s.append(line(245, 480, 368, 575, sw=6))
    s.append(line(355, 480, 232, 575, sw=6))
    # Glowing beacon crystal orb on summit
    s.append(oval(300, 172, 36, 36))
    s.append(oval(300, 172, 16, 16))
    # Control bunker at base
    s.append(rrect(256, 610, 88, 68, 10))
    return s


# ===========================================================================
# 61–70: SPACE ROBOTS & MECHS
# ===========================================================================

def draw_61_retro_tin_robot():
    s = []
    # Top antenna
    s.append(line(300, 168, 300, 102, sw=8))
    s.append(oval(300, 96, 18, 18))
    # Accordion bendable arms & pincer claw hands
    s.append(poly(ribbon_pts([(192, 382), (118, 398), (94, 472)], [20, 18, 16])))
    s.append(arc(90, 502, 28, 28, 195, 150, sw=9))
    s.append(poly(ribbon_pts([(408, 382), (482, 365), (506, 298)], [20, 18, 16])))
    s.append(arc(510, 268, 28, 28, 15, 150, sw=9))
    # Accordion legs & heavy metal boots
    s.append(rrect(225, 558, 54, 96, 10))
    s.append(rrect(321, 558, 54, 96, 10))
    for ly in (588, 622):
        s.append(line(225, ly, 279, ly, sw=6))
        s.append(line(321, ly, 375, ly, sw=6))
    s.append(rrect(198, 646, 94, 44, 16))
    s.append(rrect(308, 646, 94, 44, 16))
    # Square boxy torso with gauges & switches
    s.append(rrect(192, 336, 216, 226, 22))
    s.append(rrect(222, 368, 156, 86, 12))
    s.append(oval(266, 411, 26, 26))
    s.append(line(266, 411, 280, 396, sw=6))
    s.append(oval(334, 411, 26, 26))
    s.append(line(334, 411, 320, 396, sw=6))
    for bx in (244, 300, 356):
        s.append(rrect(bx - 18, 482, 36, 42, 8))
    # Neck + boxy retro head with ear bolts
    s.append(rrect(272, 302, 56, 38, 8))
    s.append(rrect(170, 220, 28, 56, 10))
    s.append(rrect(402, 220, 28, 56, 10))
    s.append(rrect(198, 168, 204, 142, 24))
    s.append(oval(256, 226, 28, 28))
    s.append(oval(344, 226, 28, 28))
    s.append(oval(256, 226, 11, 11))
    s.append(oval(344, 226, 11, 11))
    # Gridded speaker mouth
    s.append(rrect(246, 268, 108, 26, 8))
    for mx in (272, 300, 328):
        s.append(line(mx, 268, mx, 294, sw=6))
    return s


def draw_62_rolling_astro_droid():
    s = []
    # Ground shadow line
    s.append(line(90, 690, 510, 690, sw=7))
    # Left & right tripod wheeled legs
    s.append(rrect(128, 358, 54, 248, 16))
    s.append(rrect(418, 358, 54, 248, 16))
    s.append(poly([(110, 606), (200, 606), (218, 682), (92, 682)]))
    s.append(poly([(400, 606), (490, 606), (508, 682), (382, 682)]))
    # Center retractable wheel leg
    s.append(rrect(268, 580, 64, 72, 10))
    s.append(poly([(245, 648), (355, 648), (368, 686), (232, 686)]))
    # Shoulder connector hubs
    s.append(rrect(168, 352, 40, 66, 10))
    s.append(rrect(392, 352, 40, 66, 10))
    # Cylindrical droid chassis body
    s.append(rrect(192, 302, 216, 286, 18))
    # Chest vents & utility doors
    for vy in (342, 368, 394):
        s.append(rrect(236, vy, 128, 16, 6))
    s.append(rrect(226, 434, 62, 118, 10))
    s.append(rrect(312, 434, 62, 118, 10))
    # Iconic hemispherical rotating dome head!
    s.append(smooth_poly([(192, 304), (200, 215), (242, 152), (300, 134), (358, 152), (400, 215), (408, 304)]))
    s.append(line(192, 304, 408, 304, sw=8))
    # Dome scanner eye & holo-projector
    s.append(rrect(262, 186, 76, 56, 12))
    s.append(oval(300, 214, 20, 20))
    s.append(oval(356, 268, 22, 22))
    s.append(rrect(222, 254, 48, 30, 8))
    return s


def draw_63_spider_explorer_bot():
    s = []
    # 6 jointed mechanical arachnid legs (3 left, 3 right)
    leg_pairs = [
        (215, 365, 110, 265, 68, 385),
        (206, 415, 92, 425, 62, 562),
        (228, 468, 135, 565, 112, 685),
    ]
    for sx, sy, kx, ky, fx, fy in leg_pairs:
        # Left leg
        s.append(line(sx, sy, kx, ky, sw=11))
        s.append(line(kx, ky, fx, fy, sw=10))
        s.append(oval(kx, ky, 16, 16))
        s.append(oval(fx, fy, 14, 14))
        # Mirrored right leg
        rsx, rkx, rfx = 600 - sx, 600 - kx, 600 - fx
        s.append(line(rsx, sy, rkx, ky, sw=11))
        s.append(line(rkx, ky, rfx, fy, sw=10))
        s.append(oval(rkx, ky, 16, 16))
        s.append(oval(rfx, fy, 14, 14))
    # Hexagonal armored spider robot body
    s.append(poly(reg_poly(300, 415, 116, 6, 0)))
    s.append(poly(reg_poly(300, 415, 76, 6, 0)))
    # Multi-lens camera turret on front
    s.append(oval(300, 415, 42, 42))
    s.append(oval(300, 415, 18, 18))
    s.append(oval(248, 376, 16, 16))
    s.append(oval(352, 376, 16, 16))
    # Top radar whip
    s.append(line(300, 298, 300, 205, sw=8))
    s.append(oval(300, 196, 18, 18))
    return s


def draw_64_flying_drone_buddy():
    s = []
    # Downward spotlight scanner cone
    s.append(poly([(255, 515), (345, 515), (445, 705), (155, 705)]))
    # Horizontal rotor arms
    s.append(rrect(92, 342, 416, 36, 12))
    # Twin side ducted fan nacelles with spinning blades!
    for rx in (112, 488):
        s.append(rrect(rx - 48, 308, 96, 98, 22))
        s.append(oval(rx, 294, 62, 16))
        s.append(line(rx - 52, 294, rx + 52, 294, sw=6))
        s.append(smooth_poly([(rx - 22, 408), (rx, 462), (rx + 22, 408)]))
    # Smiling round spherical drone body
    s.append(oval(300, 385, 134, 134))
    # Wide cheerful digital LED visor face
    s.append(rrect(200, 326, 200, 108, 44))
    s.append(arc(258, 375, 24, 24, 195, 150, sw=8))
    s.append(arc(342, 375, 24, 24, 195, 150, sw=8))
    s.append(arc(300, 392, 34, 20, 15, 150, sw=7))
    # Top bunny-ear twin antennae
    s.append(line(265, 256, 242, 188, sw=8))
    s.append(oval(238, 182, 16, 16))
    s.append(line(335, 256, 358, 188, sw=8))
    s.append(oval(362, 182, 16, 16))
    return s


def draw_65_giant_space_mech():
    s = []
    # Big armored legs & hydraulic boots
    s.append(rrect(192, 495, 84, 155, 16))
    s.append(rrect(324, 495, 84, 155, 16))
    s.append(poly([(162, 645), (288, 645), (298, 705), (146, 705)]))
    s.append(poly([(312, 645), (438, 645), (454, 705), (302, 705)]))
    # Knee armor plates
    s.append(rrect(204, 545, 60, 48, 12))
    s.append(rrect(336, 545, 60, 48, 12))
    # Massive shoulder pauldrons & hydraulic gauntlet arms
    s.append(rrect(68, 245, 98, 96, 24))
    s.append(rrect(434, 245, 98, 96, 24))
    s.append(rrect(82, 338, 72, 148, 18))
    s.append(rrect(446, 338, 72, 148, 18))
    s.append(rrect(72, 482, 90, 68, 18))
    s.append(rrect(438, 482, 90, 68, 18))
    # Broad armored chest fuselage with domed cockpit window!
    s.append(poly([(162, 232), (438, 232), (402, 498), (198, 498)]))
    s.append(rrect(228, 282, 144, 114, 26))
    s.append(oval(300, 338, 36, 34))
    # Waist belt
    s.append(rrect(196, 446, 208, 54, 12))
    # Small heroic mech head with V-crest fin on top!
    s.append(rrect(246, 138, 108, 96, 22))
    s.append(poly([(300, 142), (222, 94), (274, 156)]))
    s.append(poly([(300, 142), (378, 94), (326, 156)]))
    s.append(rrect(266, 174, 68, 28, 10))
    return s


def draw_66_jetpack_helper_bot():
    s = []
    # Twin side booster pods + flames
    for bx in (176, 424):
        s.append(rrect(bx - 30, 385, 60, 142, 22))
        s.append(smooth_poly([(bx - 20, 527), (bx, 635), (bx + 20, 527)]))
    # Bottom hovering thruster nozzle
    s.append(poly([(255, 558), (345, 558), (325, 605), (275, 605)]))
    s.append(smooth_poly([(272, 605), (300, 695), (328, 605)]))
    # Cute rounded egg torso
    s.append(oval(300, 445, 118, 124))
    # Heart-shaped energy meter on chest!
    s.append(smooth_poly([(300, 498), (255, 456), (262, 422), (288, 420), (300, 438), (312, 420), (338, 422), (345, 456)]))
    # Floating cute pill-shaped arms waving
    s.append(rot_oval(128, 345, 46, 22, 38))
    s.append(rot_oval(472, 345, 46, 22, -38))
    # Rounded TV-screen head
    s.append(rrect(198, 182, 204, 146, 48))
    s.append(rrect(224, 208, 152, 94, 28))
    s.extend(eye(266, 250, 18, 2, -1))
    s.extend(eye(334, 250, 18, -2, -1))
    s.append(arc(300, 266, 24, 14, 15, 150, sw=6))
    return s


def draw_67_tank_tread_cargo_bot():
    s = []
    # Heavy rubber tank-tread base with 4 internal roller wheels
    s.append(rrect(92, 545, 416, 112, 54))
    s.append(rrect(122, 568, 356, 66, 32))
    for wx in (165, 255, 345, 435):
        s.append(oval(wx, 601, 28, 28))
        s.append(oval(wx, 601, 10, 10))
    # Flatbed cargo platform with stacked space crates!
    s.append(rrect(112, 465, 376, 84, 16))
    s.append(rrect(138, 355, 118, 112, 12))
    s.append(line(138, 355, 256, 467, sw=6))
    s.append(line(256, 355, 138, 467, sw=6))
    # Robot cab head on right side
    s.append(rrect(292, 282, 168, 186, 28))
    s.append(rrect(318, 310, 116, 82, 18))
    s.extend(eye(352, 348, 15, 2, 0))
    s.extend(eye(400, 348, 15, -2, 0))
    # Mini overhead crane boom lifting a glowing sphere
    s.append(line(286, 465, 195, 215, sw=11))
    s.append(line(195, 215, 345, 185, sw=10))
    s.append(line(345, 185, 345, 232, sw=6))
    s.append(oval(345, 246, 22, 22))
    return s


def draw_68_floating_halo_orb():
    s = []
    s.extend(bg_stars([(95, 145, 22), (505, 150, 22), (100, 665, 20), (500, 660, 20)]))
    # Two intersecting diagonal gyroscope halo rings!
    s.append(rot_oval(300, 405, 242, 82, -32, fill="none", sw=14))
    s.append(rot_oval(300, 405, 242, 82, 32, fill="none", sw=14))
    # 4 orbiting mini sensor satellites on ring tips
    for ox, oy in ((108, 295), (492, 295), (108, 515), (492, 515)):
        s.append(oval(ox, oy, 22, 22))
    # Central sleek AI core sphere
    s.append(oval(300, 405, 132, 132))
    # Equatorial seam & glowing camera iris eye
    s.append(line(168, 405, 432, 405, sw=7))
    s.append(oval(300, 405, 62, 62))
    s.append(oval(300, 405, 34, 34))
    s.append(oval(300, 405, 14, 14, fill="#111111", sw=0))
    return s


def draw_69_claw_repair_arm():
    s = []
    # Heavy bolted spacecraft floor pedestal
    s.append(rrect(108, 612, 242, 74, 16))
    s.append(oval(146, 649, 14, 14))
    s.append(oval(312, 649, 14, 14))
    # Lower hydraulic arm segment angled up-left
    s.append(poly([(195, 612), (265, 612), (195, 412), (132, 428)]))
    # Hydraulic piston rod beside lower arm
    s.append(line(268, 595, 212, 442, sw=9))
    # Elbow hinge drum
    s.append(oval(166, 412, 46, 46))
    s.append(oval(166, 412, 20, 20))
    # Upper arm segment reaching up-right
    s.append(poly([(155, 378), (188, 442), (382, 322), (352, 266)]))
    # Wrist swivel joint
    s.append(oval(376, 290, 38, 38))
    # Twin mechanical pincer claws gripping a floating space hex nut!
    s.append(smooth_poly([(388, 256), (455, 195), (528, 222), (492, 254), (446, 238), (408, 278)]))
    s.append(smooth_poly([(404, 315), (475, 342), (532, 298), (495, 278), (452, 304), (412, 292)]))
    # Floating hex bolt nut between pincers
    s.append(poly(reg_poly(492, 266, 32, 6, 0)))
    s.append(oval(492, 266, 14, 14))
    return s


def draw_70_musical_boombox_bot():
    s = []
    # Floating musical eighth notes around bot!
    for nx, ny in ((112, 210), (492, 225)):
        s.append(oval(nx, ny + 42, 18, 14))
        s.append(line(nx + 16, ny + 40, nx + 16, ny - 18, sw=7))
        s.append(line(nx + 16, ny - 18, nx + 42, ny - 6, sw=8))
    # Legs & bouncy sneakers
    s.append(rrect(224, 578, 52, 82, 16))
    s.append(rrect(324, 578, 52, 82, 16))
    s.append(rrect(198, 646, 94, 42, 20))
    s.append(rrect(308, 646, 94, 42, 20))
    # Arms grooving
    s.append(rot_oval(105, 455, 54, 24, 36))
    s.append(rot_oval(495, 425, 54, 24, -36))
    # Giant boombox cassette-deck torso!
    s.append(rrect(134, 348, 332, 236, 26))
    # Left & right woofer speakers
    for sx in (202, 398):
        s.append(oval(sx, 472, 54, 54))
        s.append(oval(sx, 472, 28, 28))
        s.append(oval(sx, 472, 10, 10))
    # Center cassette tape deck window
    s.append(rrect(264, 422, 72, 92, 10))
    s.append(oval(284, 466, 12, 12))
    s.append(oval(316, 466, 12, 12))
    # Equalizer bars along top of chest
    for i, h in enumerate((26, 42, 32, 48, 28, 38)):
        bx = 212 + i * 32
        s.append(rrect(bx, 402 - h, 18, h, 4))
    # Headphone-wearing cheerful robot head!
    s.append(arc(300, 268, 118, 118, 180, 180, sw=12))
    s.append(rrect(168, 228, 34, 78, 14))
    s.append(rrect(398, 228, 34, 78, 14))
    s.append(rrect(202, 205, 196, 142, 34))
    s.extend(eye(262, 265, 20, 2, -1))
    s.extend(eye(338, 265, 20, -2, -1))
    s.append(arc(300, 292, 34, 20, 15, 150, sw=7))
    return s


# ===========================================================================
# 71–80: STARS, GALAXIES & COSMIC WONDERS
# ===========================================================================

def draw_71_spiral_galaxy():
    s = []
    # 4 sweeping logarithmic spiral galaxy arms built from tapered ribbons!
    for arm_idx in range(4):
        base_ang = arm_idx * (math.pi / 2.0)
        cl = []
        hw = []
        for k in range(10):
            t = k / 9.0
            ang = base_ang + t * 2.55
            rad = 38 + t * 218
            cl.append((300 + rad * math.cos(ang), 405 + rad * 0.82 * math.sin(ang)))
            hw.append(26 * (1.0 - t * 0.72) + 5)
        s.append(poly(ribbon_pts(cl, hw)))
    # Bright glowing galactic bulge core
    s.append(oval(300, 405, 72, 62))
    s.append(oval(300, 405, 36, 30))
    # Star clusters embedded around outer arms
    s.extend(bg_stars([(115, 185, 22), (485, 195, 20), (110, 620, 22), (492, 615, 20), (300, 130, 18)]))
    return s


def draw_72_blazing_comet():
    s = []
    s.extend(bg_stars([(105, 165, 20), (485, 595, 22), (125, 650, 18)]))
    # Outer broad sweeping stardust flame tail (from lower-left head to upper-right)
    s.append(smooth_poly([
        (165, 495), (295, 345), (512, 118), (442, 275),
        (535, 218), (402, 402), (518, 365), (322, 545), (210, 588),
    ]))
    # Inner hot plasma stream tail
    s.append(smooth_poly([(188, 515), (320, 385), (455, 255), (355, 435), (225, 558)]))
    # Glowing comet coma aura ring
    s.append(oval(182, 545, 108, 104))
    # Cratered icy comet nucleus boulder
    s.append(smooth_poly([(118, 518), (168, 472), (235, 492), (248, 562), (202, 616), (132, 602)]))
    s.append(oval(162, 534, 22, 18))
    s.append(oval(205, 572, 16, 14))
    return s


def draw_73_black_hole_vortex():
    s = []
    s.extend(bg_stars([(92, 140, 20), (508, 145, 22), (96, 665, 18), (504, 660, 20)]))
    # Gravitationally lensed upper & lower photon halo arches!
    s.append(oval(300, 405, 162, 178))
    s.append(oval(300, 405, 128, 142))
    # Massive equatorial swirling accretion disc rings
    s.append(rot_oval(300, 405, 266, 74, -12))
    s.append(rot_oval(300, 405, 215, 54, -12))
    # Event horizon pitch-black sphere at center!
    s.append(oval(300, 405, 98, 98, fill="#111111", sw=8))
    # Bright equatorial stream crossing in front of event horizon
    front_o, front_i = [], []
    rad = math.radians(-12)
    ca, sa = math.cos(rad), math.sin(rad)
    for i in range(17):
        th = math.radians(-8 + i * 12.25)
        lx, ly = 266 * math.cos(th), 74 * math.sin(th)
        front_o.append((300 + lx * ca - ly * sa, 405 + lx * sa + ly * ca))
    for i in range(16, -1, -1):
        th = math.radians(-8 + i * 12.25)
        lx, ly = 186 * math.cos(th), 46 * math.sin(th)
        front_i.append((300 + lx * ca - ly * sa, 405 + lx * sa + ly * ca))
    s.append(poly(front_o + front_i))
    return s


def draw_74_supernova_starburst():
    s = []
    # Outer expanding shockwave rings
    s.append(oval(300, 405, 255, 255, fill="none", sw=6))
    s.append(oval(300, 405, 212, 212, fill="none", sw=6))
    # Giant 12-point explosive supernova blast burst
    s.append(poly(star_pts(300, 405, 262, 128, 12, -90)))
    # Middle rotated 8-point plasma burst
    s.append(poly(star_pts(300, 405, 185, 86, 8, -67.5)))
    # Inner white-hot neutron star diamond core
    s.append(poly(star_pts(300, 405, 108, 48, 4, -90)))
    s.append(oval(300, 405, 42, 42))
    # Flying debris sparkles at 4 corners
    s.extend(bg_stars([(96, 145, 24), (504, 145, 24), (96, 665, 24), (504, 665, 24)]))
    return s


def draw_75_nebula_cloud_pillar():
    s = []
    # Towering Pillars-of-Creation cosmic gas clouds rising from base!
    # Back right pillar
    s.append(smooth_poly([
        (342, 685), (348, 520), (392, 455), (382, 345), (442, 282),
        (508, 325), (528, 435), (502, 545), (535, 685),
    ]))
    # Center tallest pillar
    s.append(smooth_poly([
        (188, 695), (178, 525), (218, 428), (195, 295), (255, 178),
        (338, 168), (382, 265), (358, 385), (402, 498), (385, 695),
    ]))
    # Front left rounded nebula cloud puff
    s.append(smooth_poly([
        (66, 695), (62, 558), (112, 465), (175, 485), (225, 562), (242, 695),
    ]))
    # Glowing newborn stars shining inside and around the nebula!
    s.append(poly(star_pts(300, 262, 42, 16, 4, -90)))
    s.append(poly(star_pts(445, 365, 34, 14, 4, -90)))
    s.append(poly(star_pts(135, 325, 36, 15, 5, -90)))
    s.append(poly(star_pts(275, 535, 32, 13, 4, -90)))
    s.append(poly(star_pts(482, 178, 28, 12, 5, -90)))
    s.append(oval(155, 588, 22, 22))
    s.append(oval(318, 425, 18, 18))
    return s


def draw_76_big_dipper_constellation():
    s = []
    # Framed night-sky constellation medallion circle
    s.append(oval(300, 405, 256, 256, fill="none", sw=8))
    s.append(oval(300, 405, 236, 236, fill="none", sw=5))
    # Exact Big Dipper 7-star coordinates inside medallion
    dipper = [
        (118, 338),  # Alkaid (handle tip)
        (195, 352),  # Mizar
        (258, 392),  # Alioth
        (326, 432),  # Megrez (bowl corner)
        (345, 522),  # Phecda
        (456, 502),  # Merak
        (462, 404),  # Dubhe
    ]
    # Connecting constellation lines (handle + closed ladle bowl)
    for i in range(len(dipper) - 1):
        s.append(line(dipper[i][0], dipper[i][1], dipper[i + 1][0], dipper[i + 1][1], sw=7))
    s.append(line(dipper[6][0], dipper[6][1], dipper[3][0], dipper[3][1], sw=7))
    # Pointer line up to Polaris (North Star!)
    s.append(line(462, 404, 412, 238, sw=5))
    s.append(poly(star_pts(412, 238, 38, 16, 5, -90)))
    # Draw each of the 7 bright Big Dipper stars
    for sx, sy in dipper:
        s.append(poly(star_pts(sx, sy, 32, 14, 5, -90)))
    # Tiny crescent ornament at bottom of sky circle
    s.append(oval(222, 558, 16, 16))
    return s


def draw_77_celestial_moon_wheel():
    s = []
    # Outer zodiac/moon-phase wheel ring
    s.append(oval(300, 405, 248, 248, fill="none", sw=8))
    s.append(oval(300, 405, 168, 168, fill="none", sw=8))
    # 8 phases of the moon arranged cleanly around the outer band!
    for i in range(8):
        ang = math.radians(-90 + i * 45)
        mx = 300 + 208 * math.cos(ang)
        my = 405 + 208 * math.sin(ang)
        s.append(oval(mx, my, 28, 28))
        if i % 2 == 1:
            s.append(arc(mx, my, 16, 26, -90, 180, sw=6))
        elif i == 2 or i == 6:
            s.append(line(mx, my - 28, mx, my + 28, sw=6))
    # Ornate 8-point celestial compass star inside center!
    s.append(poly(star_pts(300, 405, 158, 52, 8, -90)))
    s.append(poly(star_pts(300, 405, 96, 36, 4, -45)))
    s.append(oval(300, 405, 36, 36))
    return s


def draw_78_solar_eclipse_ring():
    s = []
    s.extend(bg_stars([(96, 150, 20), (506, 150, 22), (102, 665, 18), (498, 665, 20)]))
    # Dramatic spiky eclipse corona radiating outward
    s.append(poly(star_pts(300, 405, 265, 178, 16, -90)))
    # Glowing solar ring of fire
    s.append(oval(300, 405, 178, 178))
    # Dark moon silhouette eclipsing the sun slightly offset
    s.append(oval(292, 405, 146, 146, fill="#111111", sw=8))
    # Iconic "Diamond Ring" flare burst on the right rim!
    s.append(poly(star_pts(448, 372, 68, 24, 4, -90)))
    s.append(oval(448, 372, 26, 26))
    return s


def draw_79_meteor_shower_trio():
    s = []
    # Curved night-time hilltop silhouettes with pine trees below
    s.append(arc(300, 930, 460, 275, 200, 140, sw=8))
    for tx, ty, sc in ((128, 675, 0.9), (186, 658, 1.0), (432, 662, 1.05), (488, 678, 0.85)):
        s.append(poly([(tx, ty - 75 * sc), (tx + 32 * sc, ty), (tx - 32 * sc, ty)]))
    # Three flaming meteors streaking diagonally down-left across the sky!
    meteors = [
        (165, 325, 42, 235),
        (308, 452, 52, 255),
        (215, 565, 36, 210),
    ]
    for mx, my, mr, tail_len in meteors:
        tx, ty = mx + tail_len * 0.82, my - tail_len * 0.62
        s.append(poly([
            (mx - mr * 0.5, my - mr * 0.7),
            (tx, ty),
            (mx + mr * 0.7, my + mr * 0.5),
        ]))
        s.append(oval(mx, my, mr, mr))
        s.append(oval(mx - mr * 0.25, my - mr * 0.2, mr * 0.28, mr * 0.28))
    s.extend(bg_stars([(110, 165, 22), (482, 465, 20), (355, 155, 18)]))
    return s


def draw_80_wormhole_portal():
    s = []
    # Concentric perspective tunnel ovals shrinking toward glowing center star
    radii = [(258, 258), (218, 218), (176, 176), (136, 136), (96, 96), (56, 56)]
    for rx, ry in radii:
        s.append(oval(300, 405, rx, ry, fill="none", sw=7))
    # 12 curved perspective warp ribs spiraling inward!
    for i in range(12):
        a0 = math.radians(i * 30)
        pts = []
        for k in range(7):
            t = k / 6.0
            r = 258 * (1.0 - t * 0.78)
            ang = a0 + t * 0.55
            pts.append((300 + r * math.cos(ang), 405 + r * math.sin(ang)))
        for k in range(len(pts) - 1):
            s.append(line(pts[k][0], pts[k][1], pts[k + 1][0], pts[k + 1][1], sw=6))
    # Bright exit portal star at the very heart of the wormhole!
    s.append(poly(star_pts(300, 405, 58, 22, 4, -90)))
    return s


# ===========================================================================
# 81–90: MOON & MARS BASES
# ===========================================================================

def draw_81_geodesic_biodome():
    s = []
    s.extend(bg_stars([(96, 150, 20), (506, 155, 22)]))
    # Lunar horizon
    s.append(line(42, 615, 558, 615, sw=8))
    s.append(oval(122, 668, 42, 16))
    s.append(oval(475, 675, 48, 18))
    # Side airlock entry tunnel on right
    s.append(rrect(432, 525, 98, 90, 14))
    s.append(rrect(456, 545, 48, 70, 8))
    # Main geodesic dome hemisphere
    s.append(smooth_poly([(92, 615), (96, 455), (155, 345), (295, 295), (435, 345), (492, 455), (496, 615)]))
    # Foundation ring
    s.append(rrect(80, 585, 428, 36, 10))
    # Geodesic triangulated dome ribs!
    s.append(line(124, 485, 466, 485, sw=7))
    s.append(line(175, 388, 415, 388, sw=7))
    # Vertical & zigzag triangulation struts
    s.append(line(295, 295, 175, 388, sw=6))
    s.append(line(295, 295, 295, 388, sw=6))
    s.append(line(295, 295, 415, 388, sw=6))
    s.append(line(175, 388, 124, 485, sw=6))
    s.append(line(175, 388, 235, 485, sw=6))
    s.append(line(295, 388, 235, 485, sw=6))
    s.append(line(295, 388, 355, 485, sw=6))
    s.append(line(415, 388, 355, 485, sw=6))
    s.append(line(415, 388, 466, 485, sw=6))
    # Tiny city skyline towers visible inside biodome base!
    s.append(rrect(168, 512, 44, 74, 6))
    s.append(rrect(236, 494, 54, 92, 6))
    s.append(rrect(318, 520, 48, 66, 6))
    return s


def draw_82_lunar_crater_outpost():
    s = []
    # Giant moon crater ridge framing the background
    s.append(poly([(38, 495), (112, 365), (205, 412), (312, 358), (438, 405), (508, 355), (562, 495), (562, 685), (38, 685)]))
    # Connecting pressurized walkway tunnel between pods
    s.append(rrect(210, 515, 180, 46, 10))
    # Left cylindrical habitat pod on stilts
    s.append(line(115, 588, 105, 645, sw=8))
    s.append(line(208, 588, 218, 645, sw=8))
    s.append(rrect(88, 455, 148, 136, 32))
    s.append(oval(142, 522, 24, 24))
    s.append(oval(195, 522, 18, 18))
    # Right double-story lab pod with dish on roof
    s.append(line(388, 588, 378, 645, sw=8))
    s.append(line(482, 588, 492, 645, sw=8))
    s.append(rrect(364, 425, 148, 166, 26))
    s.append(rrect(392, 456, 92, 46, 10))
    s.append(rrect(412, 524, 52, 66, 8))
    s.append(line(438, 425, 438, 365, sw=8))
    s.append(arc(438, 355, 48, 28, 15, 150, sw=7))
    # Earth rising in the black sky above the crater!
    s.append(oval(300, 198, 72, 72))
    s.append(smooth_poly([(256, 178), (295, 165), (305, 205), (272, 232)]))
    s.append(smooth_poly([(325, 182), (358, 192), (348, 228), (322, 215)]))
    return s


def draw_83_space_greenhouse():
    s = []
    # Greenhouse base deck with water pipes
    s.append(rrect(68, 578, 464, 72, 18))
    for px in (122, 205, 395, 478):
        s.append(oval(px, 614, 16, 16))
    # Arched glass greenhouse dome
    s.append(smooth_poly([(88, 578), (88, 345), (155, 212), (300, 165), (445, 212), (512, 345), (512, 578)]))
    # Overhead grow-lamp bar hanging inside top of dome
    s.append(line(300, 165, 300, 238, sw=7))
    s.append(rrect(218, 238, 164, 30, 12))
    for rx in (245, 300, 355):
        s.append(line(rx, 272, rx, 305, sw=6))
    # 3 distinct space-grown plants in high-tech hydroponic pots!
    # Left potted fern/leaf plant
    s.append(poly([(125, 578), (195, 578), (205, 515), (115, 515)]))
    s.append(rot_oval(135, 468, 22, 48, -32))
    s.append(rot_oval(185, 468, 22, 48, 32))
    s.append(oval(160, 445, 22, 48))
    # Center tall sunflower!
    s.append(poly([(260, 578), (340, 578), (350, 512), (250, 512)]))
    s.append(line(300, 512, 300, 395, sw=8))
    s.append(rot_oval(270, 462, 26, 14, 24))
    s.append(rot_oval(330, 452, 26, 14, -24))
    s.append(poly(star_pts(300, 378, 56, 36, 10, -90)))
    s.append(oval(300, 378, 26, 26))
    # Right potted space cactus
    s.append(poly([(405, 578), (475, 578), (485, 515), (395, 515)]))
    s.append(rrect(424, 412, 32, 104, 16))
    s.append(rrect(396, 446, 32, 24, 10))
    s.append(rrect(452, 434, 32, 24, 10))
    return s


def draw_84_mars_launch_pad():
    s = []
    # Launchpad concrete flame trench base
    s.append(poly([(56, 675), (96, 595), (504, 595), (544, 675)]))
    s.append(rrect(256, 622, 168, 53, 10))
    # Tall steel launch gantry lattice tower on left!
    s.append(rrect(108, 152, 104, 445, 8))
    for gy in (225, 300, 375, 450, 525):
        s.append(line(108, gy, 212, gy, sw=7))
        s.append(line(108, gy - 73, 212, gy, sw=5))
        s.append(line(212, gy - 73, 108, gy, sw=5))
    # Crane jib on top of tower
    s.append(line(160, 152, 160, 105, sw=8))
    s.append(line(115, 118, 245, 118, sw=8))
    # Crew access swing arms extending to rocket
    s.append(rrect(210, 268, 128, 24, 6))
    s.append(rrect(210, 412, 122, 24, 6))
    # Ready-to-launch Mars rocket standing on pad on right!
    s.append(smooth_poly([(386, 138), (436, 232), (446, 548), (326, 548), (336, 232)]))
    s.append(poly([(326, 472), (288, 565), (328, 565)]))
    s.append(poly([(446, 472), (484, 565), (444, 565)]))
    s.append(poly([(352, 548), (420, 548), (432, 595), (340, 595)]))
    s.append(oval(386, 322, 28, 28))
    s.append(line(336, 234, 436, 234, sw=7))
    return s


def draw_85_underground_mars_base():
    s = []
    # Surface ground divider line (cross-section cutaway!)
    s.append(line(42, 338, 558, 338, sw=9))
    # Surface observatory dome & radio antenna above ground
    s.append(smooth_poly([(205, 338), (218, 232), (300, 188), (382, 232), (395, 338)]))
    s.append(oval(300, 278, 42, 34))
    s.append(line(435, 338, 435, 212, sw=8))
    s.append(oval(435, 204, 16, 16))
    s.append(arc(435, 204, 44, 44, 210, 120, sw=6))
    # Central vertical elevator shaft going deep underground
    s.append(rrect(268, 338, 64, 338, 8))
    s.append(rrect(280, 455, 40, 62, 8))  # Elevator car!
    # 4 subterranean cutaway chambers (2 left, 2 right)
    # Upper-left sleeping bunk pod
    s.append(rrect(68, 385, 198, 112, 22))
    s.append(rrect(92, 445, 112, 34, 8))
    s.append(oval(114, 434, 18, 12))
    # Upper-right computer control room
    s.append(rrect(334, 385, 198, 112, 22))
    s.append(rrect(368, 412, 132, 52, 8))
    # Lower-left hydroponic garden room
    s.append(rrect(68, 542, 198, 124, 22))
    for px in (112, 168, 224):
        s.append(rrect(px - 18, 622, 36, 30, 6))
        s.append(oval(px, 596, 18, 24))
    # Lower-right reactor energy core room
    s.append(rrect(334, 542, 198, 124, 22))
    s.append(oval(433, 604, 42, 42))
    s.append(oval(433, 604, 18, 18))
    return s


def draw_86_lunar_solar_farm():
    s = []
    # Radiant bright sun in upper-left shining beams onto panels
    s.append(oval(135, 182, 62, 62))
    for ang in range(0, 360, 45):
        r = math.radians(ang)
        s.append(line(135 + 76 * math.cos(r), 182 + 76 * math.sin(r), 135 + 105 * math.cos(r), 182 + 105 * math.sin(r), sw=7))
    # Lunar rolling hills across bottom
    s.append(arc(300, 920, 460, 270, 200, 140, sw=8))
    # 4 tilted gridded solar panel arrays on pedestals!
    panels = [(145, 475), (365, 445), (215, 615), (445, 595)]
    for cx, cy in panels:
        s.append(line(cx, cy + 28, cx, cy + 78, sw=9))
        s.append(line(cx - 28, cy + 78, cx + 28, cy + 78, sw=8))
        # Tilted parallelogram solar panel
        pts = [(cx - 88, cy - 38), (cx + 68, cy - 58), (cx + 88, cy + 32), (cx - 68, cy + 52)]
        s.append(poly(pts))
        # Grid cells inside panel
        s.append(line(cx - 78, cy + 7, cx + 78, cy - 13, sw=5))
        s.append(line(cx - 32, cy - 45, cx - 12, cy + 45, sw=5))
        s.append(line(cx + 22, cy - 52, cx + 42, cy + 38, sw=5))
    return s


def draw_87_moon_buggy_hangar():
    s = []
    # Ground line
    s.append(line(42, 655, 558, 655, sw=8))
    # Big ribbed arched Quonset hangar shell
    s.append(smooth_poly([(68, 655), (72, 412), (145, 268), (300, 222), (455, 268), (528, 412), (532, 655)]))
    # Corrugated roof rib arches
    s.append(arc(300, 465, 226, 200, 205, 130, sw=6))
    s.append(arc(300, 525, 228, 200, 205, 130, sw=6))
    # Huge open garage bay doorway
    s.append(rrect(142, 395, 316, 260, 24))
    # Rolled-up shutter door slats at top of bay
    s.append(rrect(142, 395, 316, 52, 10))
    s.append(line(142, 422, 458, 422, sw=6))
    # Cute parked lunar buggy inside/outside the bay!
    s.append(rrect(198, 545, 204, 62, 18))
    s.append(poly([(225, 545), (255, 488), (345, 488), (375, 545)]))
    s.append(oval(238, 622, 36, 36))
    s.append(oval(238, 622, 14, 14))
    s.append(oval(362, 622, 36, 36))
    s.append(oval(362, 622, 14, 14))
    s.append(line(382, 545, 415, 482, sw=6))
    s.append(oval(418, 476, 12, 12))
    return s


def draw_88_space_lighthouse():
    s = []
    s.extend(bg_stars([(105, 140, 20), (495, 140, 22), (112, 485, 18)]))
    # Rocky moon cliff base
    s.append(smooth_poly([(68, 705), (125, 595), (295, 580), (465, 598), (532, 705)]))
    # Sweeping twin lighthouse starlight beams radiating left & right!
    s.append(poly([(260, 248), (42, 178), (42, 326), (260, 278)]))
    s.append(poly([(340, 248), (558, 178), (558, 326), (340, 278)]))
    # Tapered striped cosmic lighthouse tower
    s.append(poly([(242, 305), (358, 305), (398, 595), (202, 595)]))
    for sy in (375, 445, 515):
        half = 58 + (sy - 305) * (40.0 / 290.0)
        s.append(line(300 - half, sy, 300 + half, sy, sw=8))
    # Balcony gallery rail & glass lantern room
    s.append(rrect(218, 288, 164, 26, 8))
    s.append(rrect(248, 202, 104, 88, 12))
    s.append(oval(300, 246, 28, 28))
    # Domed observatory cap & spire
    s.append(smooth_poly([(236, 202), (255, 148), (300, 128), (345, 148), (364, 202)]))
    s.append(line(300, 128, 300, 86, sw=8))
    s.append(oval(300, 82, 14, 14))
    # Doorway at base
    s.append(rrect(274, 526, 52, 68, 18))
    return s


def draw_89_martian_water_tower():
    s = []
    # Martian ground
    s.append(line(56, 685, 544, 685, sw=8))
    # 4 tall cross-braced metal tripod stilts
    s.append(line(208, 385, 138, 685, sw=11))
    s.append(line(392, 385, 462, 685, sw=11))
    s.append(line(268, 415, 245, 685, sw=10))
    s.append(line(332, 415, 355, 685, sw=10))
    # X cross braces
    s.append(line(182, 495, 418, 495, sw=7))
    s.append(line(162, 588, 438, 588, sw=7))
    s.append(line(182, 495, 345, 588, sw=6))
    s.append(line(418, 495, 255, 588, sw=6))
    # Central vertical supply pipe & valve wheel!
    s.append(rrect(286, 422, 28, 263, 6))
    s.append(oval(300, 542, 32, 32, fill="none", sw=8))
    # Giant spherical water-ice storage tank on top
    s.append(oval(300, 275, 148, 148))
    # Water droplet emblem on tank front
    s.append(smooth_poly([(300, 205), (342, 272), (344, 315), (300, 342), (256, 315), (258, 272)]))
    # Equatorial catwalk band & roof hatch
    s.append(rrect(142, 262, 316, 26, 10))
    s.append(rrect(268, 108, 64, 24, 8))
    return s


def draw_90_astro_lab_observatory():
    s = []
    s.extend(bg_stars([(96, 135, 22), (496, 145, 24), (125, 265, 18)]))
    # Hilltop base
    s.append(arc(300, 935, 460, 265, 200, 140, sw=8))
    # Giant telescope barrel poking diagonally out of the open dome slit!
    s.append(poly([(285, 322), (345, 362), (475, 198), (418, 158)]))
    s.append(rot_oval(446, 178, 36, 16, 38))
    # Cylindrical observatory building base
    s.append(rrect(128, 452, 344, 224, 16))
    s.append(rrect(256, 548, 88, 128, 14))
    s.append(oval(188, 542, 28, 28))
    s.append(oval(412, 542, 28, 28))
    # Rotating white hemispherical dome with dark slit opening
    s.append(smooth_poly([(116, 452), (122, 332), (186, 242), (300, 212), (414, 242), (478, 332), (484, 452)]))
    # Slit seam line & rotating track ledge
    s.append(rrect(108, 434, 384, 32, 12))
    s.append(arc(300, 434, 102, 216, 225, 90, sw=7))
    return s


# ===========================================================================
# 91–100: FUTURISTIC SCI-FI GADGETS
# ===========================================================================

def draw_91_bubble_raygun_toy():
    s = []
    # Floating colorful space bubbles popping out of nozzle on right!
    for bx, by, br in ((482, 285, 28), (528, 220, 20), (532, 336, 22), (448, 218, 16)):
        s.append(oval(bx, by, br, br))
        s.append(arc(bx - br * 0.25, by - br * 0.25, br * 0.45, br * 0.45, 190, 80, sw=5))
    # Ergonomic curved pistol grip handle & trigger guard
    s.append(smooth_poly([(128, 425), (218, 425), (195, 622), (112, 608), (138, 495)]))
    s.append(oval(232, 472, 38, 36, fill="none", sw=8))
    s.append(line(225, 442, 232, 478, sw=8))
    # Retro finned barrel body
    s.append(smooth_poly([(92, 345), (132, 285), (322, 295), (392, 328), (392, 388), (322, 425), (128, 428), (92, 385)]))
    # Bubble liquid canister dome on top!
    s.append(oval(210, 256, 56, 52))
    s.append(oval(196, 252, 14, 14))
    s.append(oval(226, 266, 11, 11))
    # 3 classic retro ray-gun cooling rings along barrel!
    for rx, ry in ((335, 66), (376, 52), (415, 38)):
        s.append(oval(rx, 358, 18, ry))
    # Bubble-wand emitter tip
    s.append(oval(446, 358, 18, 24))
    # Side star badge
    s.append(poly(star_pts(198, 362, 28, 12, 5, -90)))
    return s


def draw_92_hologram_wristwatch():
    s = []
    # Vertical chunky sci-fi watch straps (top & bottom)
    s.append(rrect(225, 88, 150, 198, 22))
    s.append(rrect(225, 526, 150, 198, 22))
    for sy in (142, 192, 242, 578, 628, 678):
        s.append(line(225, sy, 375, sy, sw=7))
    # Chunky octagonal watch bezel housing
    s.append(rrect(154, 272, 292, 268, 46))
    s.append(rrect(186, 304, 228, 204, 28))
    # Side control crown & pushers
    s.append(rrect(446, 368, 32, 76, 10))
    s.append(rrect(446, 312, 24, 38, 8))
    s.append(rrect(446, 462, 24, 38, 8))
    # Hologram projection beam & floating Saturn inside/above screen!
    s.append(poly([(252, 480), (348, 480), (402, 336), (198, 336)]))
    s.append(rot_oval(300, 396, 86, 26, -18))
    s.append(oval(300, 396, 44, 44))
    s.extend(bg_stars([(110, 355, 18), (508, 355, 20)]))
    return s


def draw_93_hoverboard_cruiser():
    s = []
    # Anti-gravity hover energy wave arcs below board!
    for hx in (165, 435):
        s.append(oval(hx, 495, 58, 24))
        s.append(arc(hx, 542, 68, 22, 15, 150, sw=7))
        s.append(arc(hx, 578, 48, 18, 15, 150, sw=6))
    # Swept aerodynamic hoverboard deck (tilted gracefully)
    s.append(smooth_poly([
        (66, 425), (145, 342), (455, 308), (538, 365),
        (465, 465), (145, 498),
    ]))
    # Inner footpad grip zones
    s.append(rot_oval(195, 422, 68, 42, -8))
    s.append(rot_oval(402, 396, 68, 42, -8))
    # Racing lightning bolt decal across center of deck!
    s.append(poly([(255, 435), (305, 358), (318, 395), (358, 378), (308, 456), (294, 418)]))
    # Speed wind lines trailing behind
    s.append(line(58, 298, 155, 286, sw=7))
    s.append(line(42, 336, 118, 326, sw=6))
    s.extend(bg_stars([(475, 220, 22), (115, 215, 18)]))
    return s


def draw_94_cosmic_jetpack():
    s = []
    # Twin roaring exhaust flames below nozzles!
    for jx in (202, 398):
        s.append(smooth_poly([(jx - 32, 545), (jx - 42, 635), (jx, 720), (jx + 42, 635), (jx + 32, 545)]))
        s.append(smooth_poly([(jx - 16, 545), (jx, 650), (jx + 16, 545)]))
    # Curved shoulder harness straps arching out sides
    s.append(arc(145, 365, 68, 142, 95, 170, sw=16))
    s.append(arc(455, 365, 68, 142, -85, 170, sw=16))
    # Center bridge connector with pressure dial gauge
    s.append(rrect(235, 295, 130, 176, 18))
    s.append(oval(300, 365, 44, 44))
    s.append(line(300, 365, 326, 342, sw=7))
    s.append(rrect(264, 425, 72, 26, 8))
    # Twin tall fuel thruster cylinders
    for jx in (202, 398):
        s.append(poly([(jx - 38, 510), (jx + 38, 510), (jx + 48, 550), (jx - 48, 550)]))
        s.append(rrect(jx - 56, 175, 112, 338, 52))
        s.append(line(jx - 56, 268, jx + 56, 268, sw=8))
        s.append(line(jx - 56, 438, jx + 56, 438, sw=8))
        s.append(oval(jx, 355, 24, 24))
    return s


def draw_95_galactic_star_compass():
    s = []
    # Top pocket-watch bail loop
    s.append(oval(300, 136, 42, 42, fill="none", sw=12))
    s.append(rrect(274, 172, 52, 38, 10))
    # Outer ornate circular compass bezel
    s.append(oval(300, 425, 224, 224))
    s.append(oval(300, 425, 182, 182))
    # 8 cardinal tick marks around compass dial
    for i in range(8):
        ang = math.radians(i * 45)
        r1 = 152 if i % 2 == 0 else 164
        s.append(line(300 + r1 * math.cos(ang), 425 + r1 * math.sin(ang), 300 + 182 * math.cos(ang), 425 + 182 * math.sin(ang), sw=7))
    # 4 mini cosmic symbols at N/E/S/W
    s.append(poly(star_pts(300, 295, 22, 9, 5, -90)))
    s.append(oval(430, 425, 18, 18))
    s.append(oval(170, 425, 18, 18))
    s.append(oval(300, 555, 18, 18))
    # Bold tilted diamond compass needle pointing to adventure!
    s.append(poly([(300, 425), (382, 342), (326, 448), (218, 508), (274, 402)]))
    s.append(line(218, 508, 382, 342, sw=6))
    s.append(oval(300, 425, 24, 24))
    return s


def draw_96_starmap_tablet():
    s = []
    # Futuristic beveled sci-fi tablet frame
    s.append(poly([(98, 132), (502, 132), (534, 178), (534, 632), (502, 678), (98, 678), (66, 632), (66, 178)]))
    # Glowing display screen
    s.append(rrect(108, 178, 384, 392, 22))
    # Subtle star-map coordinate grid lines
    for gx in (204, 300, 396):
        s.append(line(gx, 178, gx, 570, sw=4))
    for gy in (276, 374, 472):
        s.append(line(108, gy, 492, gy, sw=4))
    # Flight trajectory curve from Planet A to Planet B!
    pts = catmull_open([(178, 495), (265, 365), (415, 262)])
    for i in range(len(pts) - 1):
        s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=7))
    # Origin planet & destination ringed planet on screen
    s.append(oval(178, 495, 42, 42))
    s.append(rot_oval(415, 262, 66, 20, -20))
    s.append(oval(415, 262, 34, 34))
    # Tiny rocket icon traveling along route
    s.append(poly([(305, 315), (322, 355), (288, 355)]))
    # Bottom touch control buttons on bezel
    for bx in (185, 262, 338, 415):
        s.append(oval(bx, 622, 20, 20))
    return s


def draw_97_crystal_energy_sword():
    s = []
    s.extend(bg_stars([(122, 195, 22), (478, 225, 24), (138, 455, 18), (468, 468, 20)]))
    # Glowing faceted crystal energy blade rising tall!
    s.append(poly([(300, 72), (344, 148), (336, 468), (264, 468), (256, 148)]))
    s.append(line(300, 72, 300, 468, sw=7))
    s.append(poly([(300, 125), (318, 175), (314, 468), (286, 468), (282, 175)]))
    # Sci-fi winged emitter cross-guard
    s.append(poly([(188, 452), (412, 452), (382, 512), (218, 512)]))
    s.append(oval(300, 482, 28, 24))
    # Ribbed metallic grip hilt
    s.append(rrect(266, 512, 68, 148, 12))
    for gy in (545, 578, 612, 642):
        s.append(line(266, gy, 334, gy, sw=7))
    # Side activation switch box
    s.append(rrect(334, 535, 24, 58, 6))
    # Heavy pommel cap at bottom
    s.append(poly([(256, 660), (344, 660), (328, 708), (272, 708)]))
    return s


def draw_98_teleportation_pad():
    s = []
    # Rising energy teleporter beam column & shimmering floating rings!
    s.append(poly([(168, 155), (432, 155), (418, 565), (182, 565)]))
    for ry, rx in ((235, 118), (325, 134), (425, 122), (512, 138)):
        s.append(oval(300, ry, rx, 26, fill="none", sw=7))
    # Twinkling teleportation sparkles inside beam!
    s.extend(bg_stars([(245, 280, 24), (358, 368, 28), (275, 458, 22), (342, 212, 20)]))
    # Tiered circular sci-fi teleportation dais platform at bottom
    s.append(oval(300, 628, 242, 68))
    s.append(oval(300, 592, 198, 54))
    s.append(oval(300, 565, 142, 36))
    # Glowing indicator pads around dais rim
    for ang in (20, 60, 120, 160):
        r = math.radians(ang)
        s.append(oval(300 + 204 * math.cos(r), 628 + 48 * math.sin(r), 16, 10))
    return s


def draw_99_plasma_battery_cell():
    s = []
    s.extend(bg_stars([(102, 185, 20), (498, 185, 22), (102, 620, 18), (498, 620, 20)]))
    # Positive terminal button cap on top
    s.append(rrect(245, 112, 110, 48, 14))
    # Top & bottom metallic battery end-caps
    s.append(rrect(168, 156, 264, 78, 20))
    s.append(rrect(168, 588, 264, 78, 20))
    # Clear cylindrical plasma chamber middle
    s.append(rrect(188, 234, 224, 354, 14))
    # Side vertical power level bars
    for by in (276, 336, 396, 456, 516):
        s.append(line(188, by, 218, by, sw=7))
        s.append(line(382, by, 412, by, sw=7))
    # Big bold lightning bolt emblem glowing inside plasma core!
    s.append(poly([
        (318, 272), (242, 422), (296, 422),
        (274, 548), (358, 392), (304, 392),
    ]))
    return s


def draw_100_space_comm_radio():
    s = []
    # Tall telescopic antenna on top-left emitting signal waves!
    s.append(rrect(188, 118, 28, 138, 12))
    s.append(oval(202, 108, 22, 22))
    s.append(arc(202, 108, 66, 66, -55, 110, sw=7))
    s.append(arc(202, 108, 112, 112, -55, 110, sw=7))
    # Side push-to-talk grip button
    s.append(rrect(128, 335, 34, 118, 12))
    # Chunky ergonomic walkie-talkie body
    s.append(rrect(158, 245, 284, 442, 42))
    # Radar green-screen display at top with planet blip
    s.append(rrect(194, 284, 212, 152, 20))
    s.append(oval(300, 360, 56, 56, fill="none", sw=6))
    s.append(oval(300, 360, 26, 26, fill="none", sw=5))
    s.append(line(300, 304, 300, 416, sw=5))
    s.append(line(244, 360, 356, 360, sw=5))
    s.append(oval(325, 338, 11, 11))
    # Circular frequency tuning dial + power buttons
    s.append(oval(238, 492, 34, 34))
    s.append(line(238, 492, 258, 474, sw=6))
    s.append(rrect(308, 466, 94, 22, 8))
    s.append(rrect(308, 502, 94, 22, 8))
    # Horizontal ribbed speaker grille slots at bottom
    for sy in (562, 594, 626, 654):
        s.append(rrect(198, sy, 204, 16, 8))
    return s


SPACE_BUNDLE_PART_2 = [
    ("International Space Station", "Space Stations & Satellites", draw_51_iss_space_station),
    ("Rotating Wheel Space Habitat", "Space Stations & Satellites", draw_52_rotating_wheel_station),
    ("Dish Communications Satellite", "Space Stations & Satellites", draw_53_dish_comms_satellite),
    ("Hexagon Space Telescope", "Space Stations & Satellites", draw_54_webb_hex_telescope),
    ("Hubble Orbiting Telescope", "Space Stations & Satellites", draw_55_hubble_telescope),
    ("Orbital Docking Airlock Ring", "Space Stations & Satellites", draw_56_orbital_docking_ring),
    ("Weather Radar Satellite", "Space Stations & Satellites", draw_57_weather_radar_sat),
    ("Space Elevator Tower", "Space Stations & Satellites", draw_58_space_elevator),
    ("Asteroid Mining Rig", "Space Stations & Satellites", draw_59_asteroid_mining_rig),
    ("Deep-Space Beacon Spire", "Space Stations & Satellites", draw_60_deep_space_beacon),
    ("Retro Boxy Tin Robot", "Space Robots & Mechs", draw_61_retro_tin_robot),
    ("Rolling Wheel Astro-Droid", "Space Robots & Mechs", draw_62_rolling_astro_droid),
    ("Spider Explorer Bot", "Space Robots & Mechs", draw_63_spider_explorer_bot),
    ("Flying Propeller Drone Buddy", "Space Robots & Mechs", draw_64_flying_drone_buddy),
    ("Giant Friendly Space Mech", "Space Robots & Mechs", draw_65_giant_space_mech),
    ("Jetpack Helper Bot", "Space Robots & Mechs", draw_66_jetpack_helper_bot),
    ("Tank-Tread Cargo Bot", "Space Robots & Mechs", draw_67_tank_tread_cargo_bot),
    ("Floating Halo AI Orb", "Space Robots & Mechs", draw_68_floating_halo_orb),
    ("Claw-Arm Repair Robot", "Space Robots & Mechs", draw_69_claw_repair_arm),
    ("Musical Boombox Antenna Bot", "Space Robots & Mechs", draw_70_musical_boombox_bot),
    ("Grand Spiral Galaxy", "Stars, Galaxies & Cosmic Wonders", draw_71_spiral_galaxy),
    ("Blazing Shooting Comet", "Stars, Galaxies & Cosmic Wonders", draw_72_blazing_comet),
    ("Black Hole Accretion Vortex", "Stars, Galaxies & Cosmic Wonders", draw_73_black_hole_vortex),
    ("Supernova Starburst Explosion", "Stars, Galaxies & Cosmic Wonders", draw_74_supernova_starburst),
    ("Cosmic Nebula Cloud Pillar", "Stars, Galaxies & Cosmic Wonders", draw_75_nebula_cloud_pillar),
    ("Big Dipper Constellation", "Stars, Galaxies & Cosmic Wonders", draw_76_big_dipper_constellation),
    ("Celestial Moon-Phase Wheel", "Stars, Galaxies & Cosmic Wonders", draw_77_celestial_moon_wheel),
    ("Solar Eclipse Ring of Fire", "Stars, Galaxies & Cosmic Wonders", draw_78_solar_eclipse_ring),
    ("Meteor Shower Trio", "Stars, Galaxies & Cosmic Wonders", draw_79_meteor_shower_trio),
    ("Wormhole Portal Tunnel", "Stars, Galaxies & Cosmic Wonders", draw_80_wormhole_portal),
    ("Geodesic Moon Biodome", "Moon & Mars Bases", draw_81_geodesic_biodome),
    ("Lunar Crater Outpost", "Moon & Mars Bases", draw_82_lunar_crater_outpost),
    ("Space Greenhouse Dome", "Moon & Mars Bases", draw_83_space_greenhouse),
    ("Mars Rocket Launch Pad", "Moon & Mars Bases", draw_84_mars_launch_pad),
    ("Underground Martian Base", "Moon & Mars Bases", draw_85_underground_mars_base),
    ("Lunar Solar Farm Array", "Moon & Mars Bases", draw_86_lunar_solar_farm),
    ("Moon Buggy Garage Hangar", "Moon & Mars Bases", draw_87_moon_buggy_hangar),
    ("Cosmic Space Lighthouse", "Moon & Mars Bases", draw_88_space_lighthouse),
    ("Martian Water Tank Tower", "Moon & Mars Bases", draw_89_martian_water_tower),
    ("Astro-Lab Dome Observatory", "Moon & Mars Bases", draw_90_astro_lab_observatory),
    ("Kid Bubble Ray-Gun Toy", "Futuristic Sci-Fi Gadgets", draw_91_bubble_raygun_toy),
    ("Hologram Space Wristwatch", "Futuristic Sci-Fi Gadgets", draw_92_hologram_wristwatch),
    ("Anti-Gravity Hoverboard", "Futuristic Sci-Fi Gadgets", draw_93_hoverboard_cruiser),
    ("Twin-Tank Cosmic Jetpack", "Futuristic Sci-Fi Gadgets", draw_94_cosmic_jetpack),
    ("Galactic Star Compass", "Futuristic Sci-Fi Gadgets", draw_95_galactic_star_compass),
    ("Star-Map Hologram Tablet", "Futuristic Sci-Fi Gadgets", draw_96_starmap_tablet),
    ("Crystal Energy Sword", "Futuristic Sci-Fi Gadgets", draw_97_crystal_energy_sword),
    ("Teleportation Pad Platform", "Futuristic Sci-Fi Gadgets", draw_98_teleportation_pad),
    ("Plasma Energy Battery Cell", "Futuristic Sci-Fi Gadgets", draw_99_plasma_battery_cell),
    ("Space Explorer Comm Radio", "Futuristic Sci-Fi Gadgets", draw_100_space_comm_radio),
]


def main():
    all_drawings = SPACE_BUNDLE_PART_1 + SPACE_BUNDLE_PART_2
    assert len(all_drawings) == 100, f"Expected 100 unique drawings, got {len(all_drawings)}"
    titles = [t for t, _, _ in all_drawings]
    assert len(set(titles)) == 100, "Duplicate title detected in Bundle 8!"

    folder = os.path.join("bundles", "bundle-8")
    img_dir = os.path.join(folder, "images")
    os.makedirs(img_dir, exist_ok=True)

    # Clear old placeholder PNGs so all 100 images are freshly rendered
    for existing in os.listdir(img_dir):
        if existing.endswith(".png"):
            os.remove(os.path.join(img_dir, existing))

    render_tasks = []
    manifest_items = []
    recipes = []

    for i, (title, category, fn) in enumerate(all_drawings, start=1):
        shapes = fn()
        item_id = f"b8_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        render_tasks.append((out_png, shapes))
        manifest_items.append({
            "id": item_id,
            "title": title,
            "category": category,
            "imageUrl": f"{RAW_BASE}/bundle-8/images/{file_name}",
        })
        recipes.append({
            "id": item_id,
            "title": title,
            "category": category,
            "shapes": shapes,
        })

    print(f"Rendering all {len(render_tasks)} unique Outer Space & Sci-Fi PNGs for Bundle 8...", flush=True)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, render_tasks))

    bundle_title = "Color Fill Bundle 8: Outer Space & Sci-Fi Explorers"
    bundle_subtitle = "100 Truly Unique Cosmic Drawings • 10 Space Themes"
    bundle_desc = (
        "100 completely unique cosmic & sci-fi coloring pages — Apollo Rockets, Space Shuttle, Mars Rover, "
        "Ringed Saturn, Earth, Astronauts, Space Pets, Friendly Aliens, UFOs, Space Stations, Robots & Mechs, "
        "Galaxies, Black Holes, Moon Biodomes, and Sci-Fi Gadgets! Zero repeats."
    )

    manifest = {
        "bundleId": "color-fill-bundle-8",
        "title": bundle_title,
        "version": 2,
        "status": "ready",
        "itemCount": len(manifest_items),
        "description": bundle_desc,
        "items": manifest_items,
    }
    with open(os.path.join(folder, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    readme_lines = [
        f"# {bundle_title}",
        "",
        bundle_desc,
        "",
        "## Complete Cosmic Collection (100 Unique Drawings)",
        "",
    ]
    for item in manifest_items:
        readme_lines.append(f"- `{item['id']}` — **{item['title']}** ({item['category']})")
    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines) + "\n")

    recipe_asset = os.path.join("app", "src", "main", "assets", "bundle_8_recipes.json")
    os.makedirs(os.path.dirname(recipe_asset), exist_ok=True)
    with open(recipe_asset, "w", encoding="utf-8") as f:
        json.dump({"items": recipes}, f, separators=(",", ":"))

    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    preview_urls = [
        f"{RAW_BASE}/bundle-8/images/b8_001.png",
        f"{RAW_BASE}/bundle-8/images/b8_011.png",
        f"{RAW_BASE}/bundle-8/images/b8_031.png",
        f"{RAW_BASE}/bundle-8/images/b8_041.png",
    ]
    for entry in catalog.get("bundles", []):
        if entry.get("id") == "color-fill-bundle-8":
            entry["title"] = bundle_title
            entry["subtitle"] = bundle_subtitle
            entry["description"] = bundle_desc
            entry["itemCount"] = 100
            entry["version"] = 2
            entry["status"] = "ready"
            entry["previewUrls"] = preview_urls
            break

    catalog["version"] = max(catalog.get("version", 5), 6)
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    print("Successfully rendered all 100 truly unique Outer Space & Sci-Fi drawings in Bundle 8!")


if __name__ == "__main__":
    main()
