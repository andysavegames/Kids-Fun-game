#!/usr/bin/env python3
"""
Bundle 20 (Hard: Detailed Vehicles & Trains — Engineering Edition)
Part 1A (Drawings 1–25 of 100):
  - 01–10: Classic Steam & Heritage Rail
  - 11–20: High-Speed & Modern Electric Rail
  - 21–25: Heavy Freight & Industrial Rail (first 5)

Every drawing is a genuinely bespoke black-and-white technical illustration
kept cleanly inside the 600x800 page frame with rich flood-fillable cells.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
    arc,
    catmull_open,
    cloud_scroll,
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


def eng_frame(s, style=0):
    """Engineering blueprint page framing with varied drafting borders."""
    styles = ["double", "corners", "clean", "scroll"]
    page_frame(s, styles[style % len(styles)])
    # Subtle technical title-block ticks at top/bottom center
    if style % 2 == 0:
        s.append(line(240, 44, 360, 44, sw=2.4))
        s.append(line(240, 756, 360, 756, sw=2.4))


def spoked_wheel(s, cx, cy, r=38, spokes=10, sw=3.2):
    """Detailed steel railway / engineering spoked wheel with hub & flange."""
    s.append(oval(cx, cy, r, r, fill="white", sw=sw))
    s.append(oval(cx, cy, r * 0.78, r * 0.78, fill="white", sw=max(2.0, sw - 0.8)))
    s.append(oval(cx, cy, r * 0.28, r * 0.28, fill="white", sw=max(2.0, sw - 0.6)))
    for k in range(spokes):
        a = math.radians(k * (360.0 / spokes))
        s.append(line(
            cx + math.cos(a) * r * 0.28, cy + math.sin(a) * r * 0.28,
            cx + math.cos(a) * r * 0.78, cy + math.sin(a) * r * 0.78,
            sw=max(1.8, sw - 1.2)
        ))


def tire_wheel(s, cx, cy, r=36, lug_count=6, sw=3.4):
    """Heavy rubber truck/bus tire with steel rim & lug bolts."""
    s.append(oval(cx, cy, r, r, fill="white", sw=sw))
    s.append(oval(cx, cy, r * 0.62, r * 0.62, fill="white", sw=max(2.2, sw - 0.8)))
    s.append(oval(cx, cy, r * 0.26, r * 0.26, fill="white", sw=max(2.0, sw - 0.8)))
    for k in range(lug_count):
        a = math.radians(k * (360.0 / lug_count))
        s.append(oval(cx + math.cos(a) * r * 0.44, cy + math.sin(a) * r * 0.44, 3.8, 3.8, fill="white", sw=1.8))


def steel_truss(s, x1, y1, x2, y2, bays=8, sw=2.6):
    """Triangulated Warren steel truss girder."""
    s.append(rrect(x1, y1, x2 - x1, y2 - y1, 3, fill="white", sw=sw + 0.4))
    step = (x2 - x1) / float(bays)
    for k in range(bays):
        bx = x1 + k * step
        s.append(line(bx, y1, bx, y2, sw=sw - 0.2))
        if k % 2 == 0:
            s.append(line(bx, y1, bx + step, y2, sw=max(1.8, sw - 0.6)))
        else:
            s.append(line(bx, y2, bx + step, y1, sw=max(1.8, sw - 0.6)))


def track_bed(s, y=612, x1=48, x2=552, sw=3.2):
    """Steel rail + tie sleepers."""
    s.append(rrect(x1, y, x2 - x1, 12, 2, fill="white", sw=sw))
    for tx in range(int(x1) + 12, int(x2) - 18, 28):
        s.append(rrect(tx, y + 12, 16, 18, 2, fill="white", sw=2.4))
    s.append(line(x1, y + 30, x2, y + 30, sw=2.6))


# =============================================================================
# 01–10: CLASSIC STEAM & HERITAGE RAIL
# =============================================================================

def draw_01_pacific_steam_express():
    """01. 4-6-2 Pacific Steam Express — grand side-profile express steam locomotive."""
    s = []
    eng_frame(s, 0)
    track_bed(s, 610)

    # Billowing steam plume streaming back from tall stack
    cloud_scroll(s, 424, 212, 0.85, sw=2.8)
    cloud_scroll(s, 314, 174, 1.15, sw=3.0)
    cloud_scroll(s, 174, 152, 1.25, sw=3.0)

    # Tall flared smokestack, sand dome & steam dome
    s.append(poly([(414, 378), (402, 268), (456, 268), (444, 378)], fill="white", sw=3.6))
    s.append(rrect(396, 260, 66, 14, 4, fill="white", sw=3.2))
    s.append(arc(348, 380, 26, 40, 180, 180, sw=3.6))
    s.append(arc(278, 380, 30, 48, 180, 180, sw=3.6))

    # Engineer Cab
    s.append(rrect(74, 326, 134, 206, 8, fill="white", sw=4.0))
    s.append(rrect(60, 308, 162, 22, 6, fill="white", sw=3.6))
    s.append(rrect(94, 352, 42, 68, 6, fill="white", sw=2.8))
    s.append(rrect(148, 352, 44, 68, 6, fill="white", sw=2.8))
    s.append(rrect(88, 440, 106, 62, 6, fill="white", sw=2.6))

    # Long Horizontal Pressurized Boiler & Smokebox
    s.append(rrect(208, 378, 258, 136, 12, fill="white", sw=4.0))
    for bx in (260, 314, 368, 422):
        s.append(line(bx, 378, bx, 514, sw=2.6))
    # Front smokebox door + giant headlamp
    s.append(smooth_poly([(466, 386), (484, 406), (484, 488), (466, 506)], fill="white", sw=3.4))
    s.append(rrect(468, 350, 28, 34, 6, fill="white", sw=3.0))

    # Slatted Iron Cowcatcher
    s.append(poly([(466, 514), (542, 606), (466, 606)], fill="white", sw=3.6))
    for k in range(1, 5):
        s.append(line(466, 514 + k * 17, 466 + k * 15, 606, sw=2.2))

    # Heavy Running Board Frame & 4-6-2 Wheel Arrangement
    s.append(rrect(70, 514, 404, 26, 5, fill="white", sw=3.8))
    spoked_wheel(s, 108, 578, 28, spokes=8, sw=3.0)
    for wx in (188, 282, 376):
        spoked_wheel(s, wx, 562, 46, spokes=12, sw=3.4)
    for wx in (444, 488):
        spoked_wheel(s, wx, 584, 22, spokes=6, sw=2.8)
    # Horizontal Steel Coupling Piston Rod + Valve Cylinder
    s.append(rrect(406, 536, 58, 36, 6, fill="white", sw=3.2))
    s.append(rrect(172, 554, 242, 14, 4, fill="white", sw=3.0))
    return s


def draw_02_mountain_shay_logger():
    """02. Mountain Shay Geared Logger — vertical-piston timber locomotive crossing log trestle."""
    s = []
    eng_frame(s, 1)

    # Tall Wooden Timber Trestle Bridge spanning ravine
    s.append(rrect(48, 526, 504, 24, 4, fill="white", sw=3.6))
    for px in (96, 206, 316, 426, 512):
        s.append(rrect(px - 10, 550, 20, 186, 3, fill="white", sw=3.0))
    for x1, x2 in ((106, 196), (216, 306), (326, 416), (436, 502)):
        s.append(line(x1, 554, x2, 646, sw=2.4))
        s.append(line(x2, 554, x1, 646, sw=2.4))
        s.append(line(x1, 646, x2, 732, sw=2.4))
        s.append(line(x2, 646, x1, 732, sw=2.4))
    s.append(line(48, 646, 552, 646, sw=2.8))

    # Pine tree mountain backdrop
    for tx, ty, th in ((92, 344, 152), (496, 336, 164)):
        s.append(poly([(tx, ty - th), (tx + 38, ty), (tx - 38, ty)], fill="white", sw=2.8))
        s.append(poly([(tx, ty - th * 0.65), (tx + 46, ty + 48), (tx - 46, ty + 48)], fill="white", sw=2.8))

    # Flatcar Loaded With Giant Stacked Redwood Logs (Left)
    s.append(rrect(64, 456, 178, 28, 5, fill="white", sw=3.6))
    spoked_wheel(s, 104, 504, 22, spokes=6, sw=2.8)
    spoked_wheel(s, 202, 504, 22, spokes=6, sw=2.8)
    # Stacked circular end-view logs lashed with vertical stakes
    for ly, xs in ((434, (94, 134, 174, 214)), (398, (114, 154, 194)), (362, (134, 174))):
        for lx in xs:
            s.append(oval(lx, ly, 20, 20, fill="white", sw=3.0))
            s.append(oval(lx, ly, 9, 9, fill="white", sw=1.8))
    s.append(rrect(68, 348, 12, 108, 3, fill="white", sw=2.8))
    s.append(rrect(226, 348, 12, 108, 3, fill="white", sw=2.8))

    # Shay Geared Locomotive (Right) with Signature Vertical Side Steam Cylinders!
    s.append(rrect(256, 452, 266, 32, 6, fill="white", sw=3.8))
    # Rear wood-bunker cab
    s.append(rrect(264, 286, 104, 166, 8, fill="white", sw=3.8))
    s.append(rrect(252, 270, 128, 20, 5, fill="white", sw=3.4))
    s.append(rrect(282, 306, 68, 54, 6, fill="white", sw=2.8))
    # Offset cylindrical boiler + spark-arrestor balloon funnel
    s.append(rrect(368, 344, 138, 108, 10, fill="white", sw=3.8))
    s.append(poly([(452, 344), (442, 276), (484, 276), (474, 344)], fill="white", sw=3.4))
    s.append(smooth_poly([(430, 278), (424, 228), (463, 214), (502, 228), (496, 278)], fill="white", sw=3.4))
    cloud_scroll(s, 456, 162, 0.95, sw=2.8)
    # Signature THREE vertical Shay steam cylinders mounted right in front of cab!
    for cx in (362, 388, 414):
        s.append(rrect(cx - 10, 368, 20, 74, 4, fill="white", sw=3.0))
        s.append(line(cx, 442, cx, 496, sw=2.6))
    # Exposed longitudinal geared driveshaft connecting front & rear geared trucks
    s.append(rrect(294, 494, 198, 14, 4, fill="white", sw=3.0))
    for wx in (296, 352, 434, 490):
        spoked_wheel(s, wx, 502, 24, spokes=8, sw=3.0)
    return s


def draw_03_articulated_big_boy():
    """03. Articulated Big Boy Locomotive — colossal 4-8-8-4 dual-engine super locomotive."""
    s = []
    eng_frame(s, 2)
    track_bed(s, 622)

    # Overhead twin smoke trails sweeping full width
    cloud_scroll(s, 456, 254, 0.9, sw=2.8)
    cloud_scroll(s, 336, 216, 1.15, sw=3.0)
    cloud_scroll(s, 186, 196, 1.25, sw=3.0)

    # Massive 14-wheel Coal Tender behind cab (far left)
    s.append(rrect(56, 396, 118, 134, 6, fill="white", sw=3.8))
    s.append(poly([(62, 396), (92, 366), (138, 374), (168, 396)], fill="white", sw=3.0))
    for wx in (82, 114, 146):
        spoked_wheel(s, wx, 594, 24, spokes=6, sw=2.8)

    # Heavy All-Weather Cab
    s.append(rrect(174, 368, 86, 162, 6, fill="white", sw=3.8))
    s.append(rrect(190, 390, 24, 44, 4, fill="white", sw=2.6))
    s.append(rrect(222, 390, 24, 44, 4, fill="white", sw=2.6))

    # Colossal Extra-Long Articulated Boiler with Twin Stacks & Multiple Sand Domes
    s.append(rrect(260, 384, 266, 132, 14, fill="white", sw=4.2))
    for bx in (306, 356, 406, 456, 496):
        s.append(line(bx, 384, bx, 516, sw=2.6))
    # Twin stubby dual-exhaust stacks + 3 armored domes
    s.append(rrect(466, 344, 18, 40, 3, fill="white", sw=3.2))
    s.append(rrect(492, 344, 18, 40, 3, fill="white", sw=3.2))
    for dx in (302, 362, 422):
        s.append(rrect(dx - 20, 358, 40, 26, 10, fill="white", sw=3.0))
    # Front armored headlight shield & smokebox grille
    s.append(rrect(526, 404, 18, 88, 6, fill="white", sw=3.2))
    s.append(poly([(520, 516), (550, 616), (512, 616)], fill="white", sw=3.2))

    # Running frame + TWO ARTICULATED SETS OF 4 DRIVE WHEELS EACH (8 total!)
    s.append(rrect(56, 516, 474, 26, 5, fill="white", sw=3.8))
    for wx in (202, 248, 294, 340):
        spoked_wheel(s, wx, 582, 36, spokes=10, sw=3.0)
    for wx in (398, 444, 490):
        spoked_wheel(s, wx, 582, 36, spokes=10, sw=3.0)
    # Dual articulated piston rods
    s.append(rrect(190, 574, 162, 12, 4, fill="white", sw=2.8))
    s.append(rrect(386, 574, 118, 12, 4, fill="white", sw=2.8))

    # Distant desert mesas on horizon
    s.append(poly([(52, 344), (112, 286), (218, 286), (254, 344)], fill="white", sw=2.4))
    return s


def draw_04_victorian_tank_engine():
    """04. Victorian Tank Engine — compact saddle-tank shunter under arched brick station canopy."""
    s = []
    eng_frame(s, 3)

    # Grand Victorian Iron & Glass Arched Train Shed Roof Canopy
    s.append(arc(300, 268, 242, 178, 180, 180, sw=4.0))
    s.append(arc(300, 268, 212, 152, 180, 180, sw=2.6))
    for k in range(7):
        a = math.radians(180 + k * 30)
        s.append(line(300 + math.cos(a) * 212, 268 + math.sin(a) * 152, 300 + math.cos(a) * 242, 268 + math.sin(a) * 178, sw=2.4))
    # Hanging Victorian station clock centered under roof arch
    s.append(line(300, 116, 300, 168, sw=2.8))
    s.append(oval(300, 204, 38, 38, fill="white", sw=3.4))
    s.append(oval(300, 204, 28, 28, fill="white", sw=2.2))
    s.append(line(300, 204, 300, 184, sw=2.8))
    s.append(line(300, 204, 316, 208, sw=2.6))

    # Station brick platform & track
    track_bed(s, 624)
    s.append(rrect(52, 544, 72, 112, 4, fill="white", sw=3.2))
    s.append(rrect(476, 544, 72, 112, 4, fill="white", sw=3.2))

    # Compact Tall-Funnel Saddle-Tank Shunter Engine (centered)
    # Coal bunker & open-sided cab
    s.append(rrect(144, 356, 116, 188, 8, fill="white", sw=4.0))
    s.append(rrect(134, 338, 138, 22, 6, fill="white", sw=3.6))
    s.append(oval(184, 398, 24, 30, fill="white", sw=2.8))  # Circular brass cab window
    s.append(rrect(218, 376, 32, 66, 6, fill="white", sw=2.8))
    # Rounded Saddle Water Tank hugging boiler top
    s.append(smooth_poly([
        (260, 404), (274, 356), (394, 356), (408, 404), (408, 524), (260, 524)
    ], fill="white", sw=4.0))
    s.append(rrect(278, 412, 114, 74, 8, fill="white", sw=2.8))  # Side nameplate panel
    # Tall brass steam dome & copper-capped chimney
    s.append(arc(334, 356, 24, 42, 180, 180, sw=3.4))
    s.append(rrect(408, 404, 52, 120, 6, fill="white", sw=3.6))
    s.append(poly([(422, 404), (414, 286), (452, 286), (444, 404)], fill="white", sw=3.4))
    s.append(rrect(408, 276, 50, 14, 5, fill="white", sw=3.0))
    # Front spring buffers
    s.append(rrect(460, 514, 24, 24, 4, fill="white", sw=3.0))
    s.append(rrect(484, 504, 10, 44, 4, fill="white", sw=3.0))

    # Running frame + 3 coupled tank-engine wheels
    s.append(rrect(136, 524, 332, 26, 5, fill="white", sw=3.8))
    for wx in (194, 300, 406):
        spoked_wheel(s, wx, 578, 44, spokes=10, sw=3.4)
    s.append(rrect(182, 572, 236, 14, 4, fill="white", sw=3.0))
    return s


def draw_05_rotary_steam_snowplow():
    """05. Rotary Steam Snowplow Train — dramatic front-facing giant bladed rotary snowblower."""
    s = []
    eng_frame(s, 0)

    # Steep snow-drifted alpine canyon walls framing left and right
    s.append(poly([(46, 256), (178, 294), (138, 728), (46, 728)], fill="white", sw=3.6))
    s.append(poly([(554, 256), (422, 294), (462, 728), (554, 728)], fill="white", sw=3.6))
    # Giant twin spraying snow-plume fountains bursting from top chute!
    s.append(smooth_poly([
        (274, 236), (186, 126), (92, 134), (72, 206), (144, 234), (242, 266)
    ], fill="white", sw=3.4))
    s.append(smooth_poly([
        (326, 236), (414, 126), (508, 134), (528, 206), (456, 234), (358, 266)
    ], fill="white", sw=3.4))
    # Swirling snow crystals
    for sx, sy in ((152, 174), (448, 174), (104, 92), (496, 92), (300, 96)):
        s.append(poly(star_pts(sx, sy, 14, 6, 6, 0), fill="white", sw=2.2))

    # Tall Boxed Armored Snowplow Car Body behind front rotary hood
    s.append(rrect(144, 236, 312, 396, 12, fill="white", sw=4.2))
    # Top directional snow-discharge chute hood
    s.append(poly([(254, 236), (266, 178), (334, 178), (346, 236)], fill="white", sw=3.6))
    # Elevated armored observation windows & giant cyclops headlamp
    s.append(oval(300, 276, 26, 26, fill="white", sw=3.4))
    s.append(oval(300, 276, 14, 14, fill="white", sw=2.2))
    s.append(rrect(176, 264, 72, 46, 6, fill="white", sw=3.0))
    s.append(rrect(352, 264, 72, 46, 6, fill="white", sw=3.0))

    # Iconic GIANT CIRCULAR ROTARY SNOWBLOWER DRUM & 12 STEEL CUTTING BLADES!
    rcx, rcy = 300, 488
    # Square riveted steel cowling framing circular drum
    s.append(rrect(126, 326, 348, 322, 14, fill="white", sw=4.2))
    s.append(oval(rcx, rcy, 152, 152, fill="white", sw=4.4))
    s.append(oval(rcx, rcy, 134, 134, fill="white", sw=3.0))
    # 12 angled radial cutting scoops
    for k in range(12):
        a1 = math.radians(k * 30)
        a2 = math.radians(k * 30 + 14)
        s.append(poly([
            (rcx + math.cos(a1) * 34, rcy + math.sin(a1) * 34),
            (rcx + math.cos(a1) * 134, rcy + math.sin(a1) * 134),
            (rcx + math.cos(a2) * 134, rcy + math.sin(a2) * 134),
            (rcx + math.cos(a2) * 34, rcy + math.sin(a2) * 34),
        ], fill="white", sw=2.6))
    # Central armored conical auger spinner hub
    s.append(oval(rcx, rcy, 40, 40, fill="white", sw=3.8))
    s.append(oval(rcx, rcy, 18, 18, fill="white", sw=2.6))

    # Perspective receding steel railway rails below plow
    s.append(poly([(184, 648), (222, 648), (156, 738), (94, 738)], fill="white", sw=3.4))
    s.append(poly([(378, 648), (416, 648), (506, 738), (444, 738)], fill="white", sw=3.4))
    for ty in (674, 704, 730):
        s.append(line(124, ty, 476, ty, sw=2.6))
    return s


def draw_06_orient_express_dining_car():
    """06. Orient Express Dining Car — ornate clerestory-roof luxury parlor carriage."""
    s = []
    eng_frame(s, 1)
    track_bed(s, 616)

    # Ornate European Grand Station Arched Iron Lamps in background
    for lx in (118, 482):
        s.append(rrect(lx - 6, 174, 12, 442, 3, fill="white", sw=2.6))
        s.append(poly([(lx - 24, 174), (lx + 24, 174), (lx + 16, 134), (lx - 16, 134)], fill="white", sw=2.8))
        s.append(poly([(lx - 26, 134), (lx, 108), (lx + 26, 134)], fill="white", sw=2.8))

    # Clerestory Domed Ventilation Roof with Brass Ventilator Cowls
    s.append(smooth_poly([(82, 314), (112, 268), (488, 268), (518, 314)], fill="white", sw=3.8))
    s.append(rrect(114, 242, 372, 30, 8, fill="white", sw=3.4))
    for vx in range(138, 474, 48):
        s.append(rrect(vx, 248, 28, 16, 4, fill="white", sw=2.2))
        s.append(rrect(vx + 6, 226, 16, 16, 4, fill="white", sw=2.4))

    # Main Ornate Teak-and-Gold Coach Body
    s.append(rrect(68, 312, 464, 212, 8, fill="white", sw=4.2))
    # End entry vestibules + brass grab-rail doors
    for dx in (76, 488):
        s.append(rrect(dx, 336, 36, 178, 5, fill="white", sw=3.0))
        s.append(rrect(dx + 7, 352, 22, 68, 8, fill="white", sw=2.4))
    # Five Grand Arched Dining Windows with Draped Curtains & Table Lamps!
    for wx in (132, 202, 272, 342, 412):
        s.append(rrect(wx, 338, 56, 98, 16, fill="white", sw=3.2))
        # Draped curtains inside window corners
        s.append(arc(wx + 8, 356, 18, 28, 0, 90, sw=2.2))
        s.append(arc(wx + 48, 356, 18, 28, 90, 90, sw=2.2))
        # Tiny glowing dining table lampshade inside each window!
        s.append(poly([(wx + 20, 416), (wx + 36, 416), (wx + 32, 398), (wx + 24, 398)], fill="white", sw=2.2))
        s.append(line(wx + 28, 416, wx + 28, 434, sw=2.2))

    # Decorative Royal Filigree Waistband & Central Heraldic Crest Medallion
    s.append(rrect(120, 454, 360, 56, 6, fill="white", sw=3.0))
    s.append(oval(300, 482, 36, 24, fill="white", sw=3.0))
    s.append(poly(star_pts(300, 482, 18, 8, 8, 0), fill="white", sw=2.2))

    # Heavy Underframe Truss Rod + Twin 4-Wheel Pullman Bogie Trucks
    s.append(rrect(74, 524, 452, 24, 4, fill="white", sw=3.6))
    s.append(poly([(184, 548), (224, 582), (376, 582), (416, 548)], fill="none", sw=3.0))
    for bx in (136, 464):
        s.append(rrect(bx - 56, 554, 112, 26, 6, fill="white", sw=3.2))
        spoked_wheel(s, bx - 32, 586, 26, spokes=8, sw=3.0)
        spoked_wheel(s, bx + 32, 586, 26, spokes=8, sw=3.0)
    return s


def draw_07_old_west_440_general():
    """07. Old West Brass 4-4-0 General — frontier locomotive with giant diamond stack & oil lamp."""
    s = []
    eng_frame(s, 2)
    track_bed(s, 616)

    # Desert saguaro cacti & western canyon mesas in background
    for cx, cy in ((86, 424), (514, 436)):
        s.append(rrect(cx - 10, cy - 86, 20, 128, 10, fill="white", sw=2.6))
        s.append(rrect(cx - 32, cy - 48, 22, 16, 6, fill="white", sw=2.4))
        s.append(rrect(cx - 32, cy - 72, 14, 34, 6, fill="white", sw=2.4))

    # Iconic Oversized Flared Diamond-Funnel Smokestack!
    s.append(poly([(386, 376), (372, 294), (424, 294), (410, 376)], fill="white", sw=3.6))
    s.append(poly([(338, 236), (366, 178), (430, 178), (458, 236), (424, 294), (372, 294)], fill="white", sw=4.0))
    s.append(line(338, 236, 458, 236, sw=2.8))
    cloud_scroll(s, 314, 124, 1.15, sw=2.8)

    # Ornate Brass Bell Frame & Tall Sand/Steam Domes
    s.append(rrect(322, 332, 28, 46, 10, fill="white", sw=3.2))
    s.append(rrect(256, 318, 38, 60, 12, fill="white", sw=3.4))
    # Swinging brass bell
    s.append(smooth_poly([(324, 366), (336, 338), (348, 366)], fill="white", sw=2.6))

    # Vintage Arched-Window Wooden Frontier Cab
    s.append(rrect(86, 306, 138, 218, 8, fill="white", sw=4.0))
    s.append(smooth_poly([(70, 306), (155, 274), (240, 306)], fill="white", sw=3.6))
    s.append(rrect(104, 332, 46, 82, 16, fill="white", sw=3.0))
    s.append(rrect(162, 332, 46, 82, 16, fill="white", sw=3.0))
    s.append(rrect(104, 434, 104, 66, 6, fill="white", sw=2.8))

    # Tapered Boiler + Giant Square Boxed Brass Oil Headlamp
    s.append(rrect(224, 378, 212, 118, 10, fill="white", sw=4.0))
    for bx in (274, 326, 378):
        s.append(line(bx, 378, bx, 496, sw=2.6))
    s.append(rrect(424, 316, 48, 56, 6, fill="white", sw=3.4))
    s.append(oval(472, 344, 12, 22, fill="white", sw=3.0))

    # Extra-Long Pointed Slatted Frontier Cowcatcher
    s.append(poly([(436, 498), (546, 610), (436, 610)], fill="white", sw=4.0))
    for k in range(1, 6):
        s.append(line(436, 498 + k * 18, 436 + k * 17, 610, sw=2.2))

    # Classic 4-4-0 American Wheelset (2 huge drivers + 2 pilot wheels)
    s.append(rrect(84, 498, 358, 28, 5, fill="white", sw=3.8))
    spoked_wheel(s, 152, 562, 52, spokes=12, sw=3.6)
    spoked_wheel(s, 274, 562, 52, spokes=12, sw=3.6)
    spoked_wheel(s, 368, 586, 26, spokes=8, sw=3.0)
    spoked_wheel(s, 428, 586, 26, spokes=8, sw=3.0)
    s.append(rrect(142, 554, 148, 14, 4, fill="white", sw=3.0))
    return s


def draw_08_rack_mountain_cog_train():
    """08. Narrow-Gauge Rack Mountain Train — tilted steep-incline cogwheel train climbing alpine slope."""
    s = []
    eng_frame(s, 3)

    # Steep Craggy Alpine Peak & Glacier Ridge Background
    s.append(poly([(48, 436), (218, 124), (366, 376), (482, 168), (552, 336), (552, 728), (48, 728)], fill="white", sw=3.4))
    s.append(poly([(164, 222), (218, 124), (264, 206), (232, 218), (214, 192), (192, 224)], fill="white", sw=2.6))
    cloud_scroll(s, 366, 134, 0.85, sw=2.6)

    # Steep 26-Degree Diagonal Toothed Cog-Rack Railway Track!
    # Going from bottom-left (52, 684) up to top-right (548, 412)
    s.append(poly([(48, 694), (552, 422), (552, 466), (48, 738)], fill="white", sw=3.8))
    # Saw-tooth central rack rail gears along incline
    for k in range(16):
        t = k / 15.0
        tx = 64 + t * 472
        ty = 684 - t * 256
        s.append(poly([(tx - 8, ty), (tx + 2, ty - 16), (tx + 12, ty - 6)], fill="white", sw=2.4))

    # Tilted Mountain Cog-Train Locomotive + Passenger Coach (rotated -28 deg along slope!)
    def rot_pt(px, py, cx=300, cy=480, deg=-28):
        rad = math.radians(deg)
        dx, dy = px - cx, py - cy
        return (cx + dx * math.cos(rad) - dy * math.sin(rad), cy + dx * math.sin(rad) + dy * math.cos(rad))

    # Passenger Car (lower-left behind pusher engine) + Cog Locomotive (upper-right)
    for ox1, ox2, oy1, oy2 in ((110, 294, 366, 486), (308, 488, 356, 486)):
        corners = [rot_pt(ox1, oy1), rot_pt(ox2, oy1), rot_pt(ox2, oy2), rot_pt(ox1, oy2)]
        s.append(poly(corners, fill="white", sw=4.0))
        # Roof cap
        rc = [rot_pt(ox1 - 6, oy1 - 14), rot_pt(ox2 + 6, oy1 - 14), rot_pt(ox2 + 6, oy1), rot_pt(ox1 - 6, oy1)]
        s.append(poly(rc, fill="white", sw=3.4))
    # Panoramic angled mountain windows along both cars
    for wx in (130, 178, 226, 326, 374, 422):
        wc = [rot_pt(wx, 384), rot_pt(wx + 36, 384), rot_pt(wx + 36, 434), rot_pt(wx, 434)]
        s.append(poly(wc, fill="white", sw=2.8))

    # Cogwheel Toothed Drive Gears + Bogie Wheels engaging the rack rail!
    for gx in (152, 246, 356, 444):
        wx, wy = rot_pt(gx, 508)
        spoked_wheel(s, wx, wy, 26, spokes=8, sw=3.0)
    # Central oversized toothed brass cog gear right under the locomotive!
    cgx, cgy = rot_pt(400, 504)
    s.append(poly(star_pts(cgx, cgy, 34, 24, 12, 0), fill="white", sw=3.0))
    s.append(oval(cgx, cgy, 14, 14, fill="white", sw=2.4))

    # Overhead Catenary Pantograph on roof reaching slanted mountain power wire
    p1 = rot_pt(380, 342)
    p2 = rot_pt(410, 294)
    p3 = rot_pt(366, 256)
    p4 = rot_pt(432, 256)
    s.append(line(p1[0], p1[1], p2[0], p2[1], sw=2.8))
    s.append(line(p2[0], p2[1], p3[0], p3[1], sw=2.8))
    s.append(line(p3[0], p3[1], p4[0], p4[1], sw=3.0))
    s.append(line(48, 434, 552, 162, sw=2.6))
    return s


def draw_09_railway_turntable_roundhouse():
    """09. Railway Turntable Roundhouse — elevated top-down view of rotating locomotive & fanned stalls."""
    s = []
    eng_frame(s, 0)

    # Outer Fanned Brick Roundhouse Arc Building at Top Half (center cx=300, cy=486)
    cx, cy = 300, 486
    # 7 radiating radial track bays fanning from -160 deg to -20 deg!
    s.append(arc(cx, cy, 246, 246, 195, 150, sw=4.0))
    s.append(arc(cx, cy, 174, 174, 195, 150, sw=3.6))
    for k in range(6):
        a = math.radians(195 + k * 30)
        s.append(line(cx + math.cos(a) * 174, cy + math.sin(a) * 174, cx + math.cos(a) * 246, cy + math.sin(a) * 246, sw=3.2))
        # Radial stall tracks extending from turntable pit into roundhouse doors
        ma = math.radians(210 + k * 30)
        if k < 5:
            for offset in (-8, 8):
                nx, ny = -math.sin(ma) * offset, math.cos(ma) * offset
                s.append(line(
                    cx + math.cos(ma) * 114 + nx, cy + math.sin(ma) * 114 + ny,
                    cx + math.cos(ma) * 176 + nx, cy + math.sin(ma) * 176 + ny,
                    sw=2.4
                ))
            # Skylight roof vents atop each roundhouse stall
            sx = cx + math.cos(ma) * 210
            sy = cy + math.sin(ma) * 210
            s.append(rot_oval(sx, sy, 22, 10, 210 + k * 30 + 90, fill="white", sw=2.4))

    # Outbound mainline tracks exiting bottom left & right
    for a_deg in (72, 108):
        rad = math.radians(a_deg)
        for offset in (-8, 8):
            nx, ny = -math.sin(rad) * offset, math.cos(rad) * offset
            s.append(line(
                cx + math.cos(rad) * 114 + nx, cy + math.sin(rad) * 114 + ny,
                cx + math.cos(rad) * 238 + nx, cy + math.sin(rad) * 238 + ny,
                sw=2.6
            ))

    # Giant Recessed Circular Steel Turntable Pit
    s.append(oval(cx, cy, 128, 128, fill="white", sw=4.2))
    s.append(oval(cx, cy, 114, 114, fill="white", sw=3.0))
    s.append(oval(cx, cy, 88, 88, fill="none", sw=2.2))  # Ring rail inside pit

    # Rotating Steel Truss Turntable Bridge Spanning Pit Diagonally (-24 deg)
    ang = math.radians(-24)
    ca, sa = math.cos(ang), math.sin(ang)
    def br(u, v):
        return (cx + u * ca - v * sa, cy + u * sa + v * ca)

    s.append(poly([br(-112, -28), br(112, -28), br(112, 28), br(-112, 28)], fill="white", sw=3.8))
    # Side steel truss girders on bridge
    for side in (-24, 24):
        s.append(line(br(-112, side)[0], br(-112, side)[1], br(112, side)[0], br(112, side)[1], sw=2.6))
    # Top-Down Detailed Steam Locomotive + Tender Centered on Turntable Bridge!
    # Coal tender (left half)
    s.append(poly([br(-92, -18), br(-34, -18), br(-34, 18), br(-92, 18)], fill="white", sw=3.2))
    s.append(poly([br(-84, -12), br(-42, -12), br(-42, 12), br(-84, 12)], fill="white", sw=2.2))
    # Cab roof
    s.append(poly([br(-30, -20), br(6, -20), br(6, 20), br(-30, 20)], fill="white", sw=3.4))
    # Boiler top + circular sand dome, steam dome & smokestack top view!
    s.append(poly([br(6, -16), br(92, -16), br(92, 16), br(6, 16)], fill="white", sw=3.4))
    for u, r in ((28, 11), (54, 10), (78, 12)):
        px, py = br(u, 0)
        s.append(oval(px, py, r, r, fill="white", sw=2.6))
    # Operator control booth perched on bridge rim
    s.append(poly([br(-18, -46), br(18, -46), br(18, -28), br(-18, -28)], fill="white", sw=3.0))
    return s


def draw_10_water_tower_coaling_stage():
    """10. Water Tower & Coal Coaling Stage — tall timber railway water tank refilling locomotive."""
    s = []
    eng_frame(s, 1)
    track_bed(s, 636)

    # Tall Timber Railroad Water Tank (Left, x=156)
    # Cross-braced wooden trestle legs
    for lx in (96, 136, 176, 216):
        s.append(rrect(lx - 6, 366, 12, 270, 2, fill="white", sw=2.8))
    for y1, y2 in ((378, 498), (498, 626)):
        s.append(line(102, y1, 210, y2, sw=2.4))
        s.append(line(210, y1, 102, y2, sw=2.4))
    s.append(rrect(82, 356, 148, 16, 3, fill="white", sw=3.2))
    # Cylindrical Banded Redwood Water Tank Vat & Conical Roof
    s.append(rrect(88, 196, 136, 160, 6, fill="white", sw=4.0))
    for hy in (224, 254, 284, 314, 340):
        s.append(line(88, hy, 224, hy, sw=2.6))
    for vx in (116, 144, 172, 198):
        s.append(line(vx, 196, vx, 356, sw=1.8))
    s.append(poly([(72, 198), (156, 114), (240, 198)], fill="white", sw=3.8))
    s.append(line(156, 114, 156, 84, sw=3.0))
    s.append(oval(156, 80, 7, 7, fill="white", sw=2.4))
    # Lowered Hinged Iron Water Spout & Counterweight Pulley
    s.append(ribbon([(224, 336), (294, 394), (324, 456)], [16, 14, 12], fill="white", sw=3.4))
    s.append(line(224, 254, 294, 386, sw=2.2))

    # Riveted Concrete/Steel Railway Coaling Tower (Right, x=464)
    s.append(rrect(412, 178, 118, 226, 6, fill="white", sw=3.8))
    s.append(poly([(404, 178), (471, 124), (538, 178)], fill="white", sw=3.4))
    s.append(rrect(424, 404, 24, 232, 3, fill="white", sw=3.2))
    s.append(rrect(494, 404, 24, 232, 3, fill="white", sw=3.2))
    # Hinged coal apron chute angled toward tracks
    s.append(poly([(412, 344), (354, 404), (366, 424), (412, 384)], fill="white", sw=3.0))
    for wy in (214, 266, 318):
        s.append(rrect(438, wy, 66, 24, 4, fill="white", sw=2.4))

    # Refilling Steam Tender & Rear Cab parked under the lowered water spout
    s.append(rrect(254, 472, 154, 108, 6, fill="white", sw=4.0))
    s.append(rrect(288, 452, 68, 22, 4, fill="white", sw=3.2))  # Open water hatch
    for wx in (284, 330, 378):
        spoked_wheel(s, wx, 606, 26, spokes=8, sw=3.0)
    return s


# =============================================================================
# 11–20: HIGH-SPEED & MODERN ELECTRIC RAIL
# =============================================================================

def draw_11_shinkansen_bullet_train():
    """11. Shinkansen N700 Bullet Train — aerodynamic duck-bill nose crossing viaduct by Mt. Fuji."""
    s = []
    eng_frame(s, 2)

    # Iconic Snow-Capped Mount Fuji & Rising Sun Disc Backdrop
    s.append(oval(446, 154, 48, 48, fill="white", sw=3.2))
    s.append(poly([(64, 404), (254, 146), (346, 146), (536, 404)], fill="white", sw=3.6))
    s.append(poly([
        (214, 204), (254, 146), (346, 146), (386, 204),
        (348, 226), (318, 198), (300, 228), (282, 198), (252, 226)
    ], fill="white", sw=3.0))
    cloud_scroll(s, 142, 198, 0.85, sw=2.6)

    # High-Speed Concrete & Steel Truss Viaduct Bridge
    steel_truss(s, 48, 556, 552, 616, bays=10, sw=2.6)
    for px in (148, 300, 452):
        s.append(rrect(px - 24, 616, 48, 122, 5, fill="white", sw=3.6))
        s.append(line(px, 622, px, 732, sw=2.2))

    # Overhead High-Voltage Catenary Line + Aerodynamic Single-Arm Pantograph
    s.append(line(48, 314, 552, 314, sw=2.8))
    s.append(line(48, 334, 552, 334, sw=2.0))
    for mx in (118, 482):
        s.append(line(mx, 314, mx, 556, sw=2.8))
    s.append(poly([(184, 408), (222, 360), (176, 334), (242, 334), (222, 360), (246, 408)], fill="none", sw=3.0))

    # Sleek Long Duck-Billed Shinkansen N700 Bullet Train Body (cleanly inside border)
    s.append(poly(
        [(62, 554), (62, 406)]
        + catmull_open([(62, 406), (366, 406), (458, 444), (538, 514), (534, 554)], steps=5),
        fill="white", sw=4.4
    ))
    # Signature twin high-speed livery stripes
    s.append(line(62, 504, 526, 504, sw=3.2))
    s.append(line(62, 522, 534, 522, sw=2.6))
    # Wrap-around swept cockpit glass & aerodynamic flush passenger windows
    s.append(smooth_poly([(352, 420), (434, 442), (406, 470), (344, 470)], fill="white", sw=3.2))
    for wx in range(72, 326, 46):
        s.append(rrect(wx, 434, 34, 40, 8, fill="white", sw=2.8))
    # Flush LED headlights
    s.append(rot_oval(496, 486, 18, 8, 28, fill="white", sw=2.6))
    return s


def draw_12_maglev_levitation_monorail():
    """12. Maglev Levitation Monorail — floating electromagnetic beam train banking over curved pylons."""
    s = []
    eng_frame(s, 3)

    # Futuristic Skyline Towers Behind Elevated Curved Guideway
    for bx, bw, bh in ((76, 54, 246), (144, 62, 316), (414, 58, 288), (484, 52, 224)):
        s.append(rrect(bx, 686 - bh, bw, bh, 6, fill="white", sw=2.8))
        for wy in range(686 - bh + 24, 666, 26):
            s.append(line(bx + 10, wy, bx + bw - 10, wy, sw=1.8))

    # Sweeping Curved Concrete Guideway Beam + Y-Shaped Concrete Sky-Pylons
    for px in (136, 300, 464):
        s.append(poly([(px - 36, 476), (px + 36, 476), (px + 18, 546), (px + 22, 728), (px - 22, 728), (px - 18, 546)], fill="white", sw=3.4))
    s.append(ribbon([(62, 534), (218, 456), (394, 444), (538, 496)], [28, 30, 30, 26], fill="white", sw=4.0))
    # Electromagnetic levitation stator coils along side of guideway beam
    for kx in range(84, 526, 36):
        ky = 486 - math.sin((kx - 48) / 504.0 * math.pi) * 44
        s.append(rrect(kx - 10, ky - 8, 20, 14, 3, fill="white", sw=2.2))

    # Floating Aerodynamic Wedge-Nose Maglev Train Hovering Above Beam (visible air-gap!)
    s.append(poly(
        [(82, 444), (82, 344)] + catmull_open([(82, 344), (396, 314), (518, 376), (506, 424)], 8),
        fill="white", sw=4.4
    ))
    # Magnetic flux levitation lines shimmering in the air gap
    for lx in range(114, 486, 44):
        s.append(line(lx, 434, lx + 14, 444, sw=2.2))
    # Continuous futuristic panoramic visor ribbon window
    s.append(smooth_poly([
        (104, 364), (384, 336), (456, 368), (446, 388), (104, 404)
    ], fill="white", sw=3.2))
    for div_x in (176, 248, 320, 392):
        s.append(line(div_x, 344, div_x, 398, sw=2.6))
    return s


def draw_13_double_decker_tgv_duplex():
    """13. Double-Decker TGV Duplex — two-level European express with twin window decks."""
    s = []
    eng_frame(s, 0)
    track_bed(s, 616)

    # Overhead European Catenary Gantry Arch & Twin Pantographs
    s.append(rrect(62, 166, 20, 450, 3, fill="white", sw=3.0))
    s.append(rrect(518, 166, 20, 450, 3, fill="white", sw=3.0))
    steel_truss(s, 62, 166, 538, 202, bays=10, sw=2.4)
    s.append(line(62, 266, 538, 266, sw=2.6))
    # Scissor pantograph diamond rising from power-car roof
    s.append(poly([(338, 322), (376, 294), (344, 266), (396, 266), (366, 294), (402, 322)], fill="none", sw=2.8))

    # Bi-Level Passenger Coach (Left) with UPPER & LOWER Window Decks!
    s.append(rrect(64, 322, 232, 244, 14, fill="white", sw=4.2))
    # Upper deck row of windows
    for wx in range(82, 264, 44):
        s.append(rrect(wx, 344, 32, 44, 6, fill="white", sw=2.8))
    # Central structural deck beltline stripe
    s.append(rrect(64, 408, 232, 22, 3, fill="white", sw=3.0))
    # Lower deck row of windows
    for wx in range(82, 264, 44):
        s.append(rrect(wx, 448, 32, 44, 6, fill="white", sw=2.8))

    # Articulated Jacobs Bogie Shared Between Cars!
    s.append(rrect(266, 548, 68, 28, 6, fill="white", sw=3.2))
    spoked_wheel(s, 282, 590, 24, spokes=6, sw=2.8)
    spoked_wheel(s, 318, 590, 24, spokes=6, sw=2.8)

    # Sloped Aerodynamic TGV Power Car (Right)
    s.append(smooth_poly([
        (304, 322), (424, 322), (496, 404), (542, 496), (532, 566), (304, 566)
    ], fill="white", sw=4.4))
    # Sloped cockpit windshield + cooling radiator louvers
    s.append(poly([(414, 344), (476, 404), (444, 424), (396, 396)], fill="white", sw=3.2))
    for ly in range(366, 486, 18):
        s.append(line(322, ly, 384, ly, sw=2.4))
    # Rear & front bogies
    for bx in (118, 466):
        spoked_wheel(s, bx - 22, 590, 24, spokes=6, sw=2.8)
        spoked_wheel(s, bx + 22, 590, 24, spokes=6, sw=2.8)
    return s


def draw_14_subway_tunnel_metro():
    """14. Subway Tunnel Metro Train — front-view underground tiled metro station & tunnel arch."""
    s = []
    eng_frame(s, 1)

    # Grand Circular Underground Metro Bore Tunnel Rings (concentric depth perspective!)
    s.append(arc(300, 384, 236, 262, 180, 180, sw=4.2))
    s.append(arc(300, 384, 204, 224, 180, 180, sw=3.0))
    s.append(arc(300, 384, 172, 186, 180, 180, sw=2.4))
    # Radial tunnel lining ribs
    for k in range(7):
        a = math.radians(180 + k * 30)
        s.append(line(300 + math.cos(a) * 172, 384 + math.sin(a) * 186, 300 + math.cos(a) * 236, 384 + math.sin(a) * 262, sw=2.4))

    # Station Platform Concrete Ledge (Left) with Safety Tactile Strip & Hanging Sign
    s.append(poly([(48, 566), (174, 566), (134, 732), (48, 732)], fill="white", sw=3.8))
    s.append(line(156, 566, 114, 732, sw=2.4))
    # Hanging Metro Station Name Signboard top-left
    s.append(line(122, 174, 122, 224, sw=2.4))
    s.append(line(196, 174, 196, 224, sw=2.4))
    s.append(rrect(94, 224, 132, 42, 8, fill="white", sw=3.2))
    s.append(line(114, 245, 206, 245, sw=3.0))

    # Subway Rails Converging Toward Center
    s.append(poly([(188, 608), (224, 608), (186, 732), (144, 732)], fill="white", sw=3.2))
    s.append(poly([(376, 608), (412, 608), (456, 732), (414, 732)], fill="white", sw=3.2))
    for ty in (636, 668, 704):
        s.append(line(166, ty, 434, ty, sw=2.4))

    # Front-View Sleek Stainless Steel Underground Metro Car (centered)
    s.append(rrect(166, 276, 268, 336, 28, fill="white", sw=4.4))
    # Destination LED Route Box above windshield
    s.append(rrect(226, 294, 148, 32, 8, fill="white", sw=3.0))
    s.append(oval(252, 310, 8, 8, fill="white", sw=2.2))
    s.append(line(274, 310, 356, 310, sw=2.6))
    # Split panoramic front cab windshields + central emergency walk-through door
    s.append(rrect(186, 344, 78, 108, 10, fill="white", sw=3.2))
    s.append(rrect(336, 344, 78, 108, 10, fill="white", sw=3.2))
    s.append(rrect(274, 344, 52, 186, 6, fill="white", sw=3.2))
    s.append(rrect(282, 356, 36, 86, 6, fill="white", sw=2.4))
    # Twin Circular Headlamps + Steel Coupler Knuckle + Ribbed Corrugated Panels
    for hx in (212, 388):
        s.append(oval(hx, 496, 20, 20, fill="white", sw=3.2))
        s.append(oval(hx, 496, 10, 10, fill="white", sw=2.2))
    for ry in (536, 554, 572):
        s.append(line(184, ry, 416, ry, sw=2.2))
    s.append(rrect(274, 590, 52, 34, 8, fill="white", sw=3.4))
    return s


def draw_15_airport_skytrain_suspended():
    """15. Overhead Airport Skytrain — hanging monorail gliding beneath elevated girder over runway."""
    s = []
    eng_frame(s, 2)

    # Airport Control Tower & Jetliner on Distant Runway Below
    s.append(poly([(434, 728), (452, 536), (496, 536), (514, 728)], fill="white", sw=3.2))
    s.append(poly([(414, 488), (534, 488), (514, 536), (434, 536)], fill="white", sw=3.4))
    s.append(rrect(430, 474, 88, 16, 4, fill="white", sw=2.8))
    s.append(line(474, 474, 474, 424, sw=2.8))
    # Runway horizon line + dashed markings
    s.append(line(48, 668, 552, 668, sw=3.2))
    for dx in range(74, 410, 56):
        s.append(rrect(dx, 692, 32, 10, 2, fill="white", sw=2.4))

    # Massive Elevated Overhead Steel Box-Girder Monorail Beam across Top!
    steel_truss(s, 48, 128, 552, 186, bays=10, sw=2.8)
    # Inverted L-shaped Support Pylons anchoring beam from ground
    s.append(rrect(64, 186, 36, 542, 4, fill="white", sw=3.8))
    s.append(poly([(100, 186), (176, 186), (100, 266)], fill="white", sw=3.2))

    # Twin Articulated Hanging Bogie Hangers Gripping Under-Track Slot
    for hx in (214, 404):
        s.append(rrect(hx - 24, 186, 48, 52, 6, fill="white", sw=3.4))
        s.append(oval(hx - 12, 198, 8, 8, fill="white", sw=2.2))
        s.append(oval(hx + 12, 198, 8, 8, fill="white", sw=2.2))
        s.append(rrect(hx - 14, 238, 28, 36, 4, fill="white", sw=3.2))

    # Sleek Suspended Glass-Walled Airport Skytrain Pod Hanging Below Beam!
    s.append(smooth_poly([
        (134, 286), (174, 268), (446, 268), (486, 286),
        (508, 368), (486, 434), (134, 434), (112, 368)
    ], fill="white", sw=4.4))
    # Huge panoramic cabin windows & sliding glass boarding doors
    for wx in (154, 224, 294, 364, 424):
        w = 48 if wx != 424 else 42
        s.append(rrect(wx, 294, w, 92, 10, fill="white", sw=3.0))
    s.append(line(124, 406, 496, 406, sw=2.8))
    return s


def draw_16_alpine_panoramic_glass_train():
    """16. Alpine Panoramic Glass Train — curved sky-dome mountain express crossing waterfall gorge."""
    s = []
    eng_frame(s, 3)

    # Twin Cascading Alpine Waterfalls & Jagged Snow Peaks Backdrop
    s.append(poly([(48, 384), (168, 126), (294, 314), (424, 104), (552, 364), (552, 424), (48, 424)], fill="white", sw=3.4))
    s.append(ribbon([(388, 224), (376, 336), (396, 424)], [18, 24, 30], fill="white", sw=2.8))
    s.append(line(384, 238, 384, 412, sw=2.0))

    # Stone Embankment Ledge + Steel Track
    s.append(rrect(48, 574, 504, 154, 6, fill="white", sw=3.6))
    for rx in range(68, 540, 68):
        s.append(line(rx, 574, rx, 728, sw=2.2))
    s.append(line(48, 636, 552, 636, sw=2.2))
    s.append(line(48, 686, 552, 686, sw=2.2))
    track_bed(s, 544)

    # Panoramic Glass Sky-Dome Coach Body (with wrap-over curved glass roof ribs!)
    s.append(poly([
        (66, 396), (98, 304), (502, 304), (534, 396), (534, 514), (66, 514)
    ], fill="white", sw=4.4))
    # Wrap-around curved skylight glass mullions
    s.append(line(74, 434, 526, 434, sw=3.2))
    for mx in (134, 214, 300, 386, 466):
        s.append(line(mx, 306, mx, 434, sw=3.0))
    # Visible seated mountain tourists / headrests inside panoramic dome
    for sx in (164, 246, 334, 416):
        s.append(rrect(sx, 392, 24, 42, 6, fill="white", sw=2.4))
        s.append(oval(sx + 12, 376, 11, 11, fill="white", sw=2.4))
    # Lower coach body livery wave & Swiss cross emblem
    s.append(rrect(274, 452, 52, 46, 6, fill="white", sw=2.8))
    s.append(rrect(294, 460, 12, 30, 2, fill="white", sw=2.2))
    s.append(rrect(284, 469, 32, 12, 2, fill="white", sw=2.2))
    # Bogie trucks
    for bx in (152, 448):
        spoked_wheel(s, bx - 26, 528, 22, spokes=6, sw=2.8)
        spoked_wheel(s, bx + 26, 528, 22, spokes=6, sw=2.8)
    return s


def draw_17_hyperloop_vacuum_pod():
    """17. Hyperloop Vacuum Tube Pod — cutaway pressurized transit tube revealing turbine pod inside."""
    s = []
    eng_frame(s, 0)

    # Solar Farm Canopy Panels Mounted Along Top of Vacuum Tube!
    for px in range(74, 480, 68):
        s.append(poly([(px, 246), (px + 54, 246), (px + 62, 294), (px - 8, 294)], fill="white", sw=2.8))
        s.append(line(px + 27, 246, px + 27, 294, sw=2.0))

    # Giant Concrete Seismic Support Pylons anchoring elevated vacuum tube
    for px in (142, 458):
        s.append(poly([(px - 36, 496), (px + 36, 496), (px + 52, 728), (px - 52, 728)], fill="white", sw=3.8))
        s.append(rrect(px - 20, 526, 40, 174, 6, fill="white", sw=2.6))

    # Giant Cutaway Transparent Pressurized Steel Tube (full width)
    s.append(rrect(48, 294, 504, 206, 12, fill="white", sw=4.4))
    # Heavy circular steel flange expansion rings around tube exterior
    for rx in (84, 204, 396, 516):
        s.append(rrect(rx - 10, 286, 20, 222, 6, fill="white", sw=3.4))
        for ry in (306, 396, 486):
            s.append(oval(rx, ry, 4, 4, fill="white", sw=1.8))

    # Cutaway Window Opening revealing Sleek Hyperloop Passenger Pod Gliding Inside!
    s.append(rrect(112, 314, 376, 166, 22, fill="white", sw=3.2))
    # Sleek bullet-capsule pod hull
    s.append(smooth_poly([
        (134, 396), (174, 344), (416, 344), (474, 396), (456, 446), (154, 446)
    ], fill="white", sw=4.0))
    # Front intake compressor fan cone + circular passenger porthole windows
    s.append(oval(444, 396, 16, 26, fill="white", sw=2.8))
    for wx in (196, 254, 312, 370):
        s.append(oval(wx, 388, 18, 14, fill="white", sw=2.6))
    # Magnetic air-bearing skis beneath pod + airflow speed streaks
    s.append(rrect(184, 446, 72, 14, 5, fill="white", sw=2.8))
    s.append(rrect(334, 446, 72, 14, 5, fill="white", sw=2.8))
    for sy in (330, 466):
        s.append(line(128, sy, 234, sy, sw=2.2))
        s.append(line(324, sy, 448, sy, sw=2.2))
    return s


def draw_18_articulated_light_rail_streetcar():
    """18. Articulated Light-Rail Streetcar — multi-section low-floor city tram past clocktower."""
    s = []
    eng_frame(s, 1)

    # Tall European City Clocktower Rising Behind Tram (right side)
    s.append(rrect(386, 144, 124, 476, 6, fill="white", sw=3.4))
    s.append(poly([(374, 144), (448, 62), (522, 144)], fill="white", sw=3.4))
    s.append(oval(448, 224, 42, 42, fill="white", sw=3.2))
    s.append(oval(448, 224, 30, 30, fill="white", sw=2.2))
    s.append(line(448, 224, 448, 200, sw=2.8))
    s.append(line(448, 224, 468, 224, sw=2.6))

    # Embedded Streetcar Grooved Rail Roadway
    s.append(rrect(48, 616, 504, 112, 4, fill="white", sw=3.4))
    s.append(line(48, 636, 552, 636, sw=2.8))
    s.append(line(48, 682, 552, 682, sw=2.2))

    # Overhead Streetcar Power Wire + Rooftop Equipment Pods & Pantograph
    s.append(line(48, 304, 552, 304, sw=2.4))
    s.append(poly([(256, 396), (288, 344), (246, 304), (314, 304), (288, 344), (312, 396)], fill="none", sw=2.8))

    # Three-Module Articulated Low-Floor Tram (Front Nose + Pleated Joint + Center Module + Rear)
    # Front cab module (left)
    s.append(smooth_poly([
        (58, 526), (86, 404), (218, 404), (218, 604), (62, 604)
    ], fill="white", sw=4.2))
    s.append(poly([(82, 422), (126, 422), (126, 514), (68, 514)], fill="white", sw=3.0))
    s.append(rrect(138, 422, 64, 146, 6, fill="white", sw=3.0))  # Low-floor boarding glass door
    # Accordion articulated rubber joint #1
    s.append(rrect(218, 412, 26, 186, 3, fill="white", sw=3.2))
    for jx in (224, 231, 238):
        s.append(line(jx, 414, jx, 596, sw=2.0))
    # Center low-floor module
    s.append(rrect(244, 404, 142, 200, 6, fill="white", sw=4.0))
    for wx in (258, 322):
        s.append(rrect(wx, 422, 50, 96, 8, fill="white", sw=2.8))
    # Accordion joint #2
    s.append(rrect(386, 412, 26, 186, 3, fill="white", sw=3.2))
    for jx in (392, 399, 406):
        s.append(line(jx, 414, jx, 596, sw=2.0))
    # Rear module
    s.append(rrect(412, 404, 128, 200, 12, fill="white", sw=4.0))
    s.append(rrect(428, 422, 44, 146, 6, fill="white", sw=3.0))
    s.append(rrect(482, 422, 44, 96, 8, fill="white", sw=2.8))
    # Low recessed tram bogie wheel covers
    for wx in (106, 286, 344, 496):
        spoked_wheel(s, wx, 604, 20, spokes=6, sw=2.6)
    return s


def draw_19_eurostar_channel_portal():
    """19. Eurostar Channel Tunnel Portal — high-speed train roaring out of monumental twin-bore tunnel."""
    s = []
    eng_frame(s, 2)

    # Massive Stepped Concrete Channel Tunnel Cliff Retaining Wall
    s.append(rrect(52, 144, 496, 476, 8, fill="white", sw=4.0))
    # Concrete ribbed retaining buttresses
    for bx in (86, 514):
        s.append(rrect(bx - 22, 144, 44, 476, 4, fill="white", sw=3.2))
    # Carved Year Plaque / Heraldic Arch Lintel Above Portal
    s.append(rrect(166, 166, 268, 56, 8, fill="white", sw=3.4))
    s.append(rrect(184, 178, 232, 32, 4, fill="white", sw=2.4))
    # Twin Signal Traffic Masts mounted on portal pillars
    for sx in (134, 466):
        s.append(rrect(sx - 12, 246, 24, 72, 10, fill="white", sw=3.0))
        s.append(oval(sx, 266, 7, 7, fill="white", sw=2.2))
        s.append(oval(sx, 298, 7, 7, fill="white", sw=2.2))

    # Grand Horseshoe Concrete Tunnel Bore Opening
    s.append(arc(300, 414, 152, 172, 180, 180, sw=4.4))
    s.append(line(148, 414, 148, 620, sw=4.2))
    s.append(line(452, 414, 452, 620, sw=4.2))
    s.append(arc(300, 414, 128, 148, 180, 180, sw=2.6))

    # Perspective High-Speed Track Emerging Straight Toward Viewer
    s.append(poly([(196, 608), (228, 608), (154, 738), (98, 738)], fill="white", sw=3.6))
    s.append(poly([(372, 608), (404, 608), (502, 738), (446, 738)], fill="white", sw=3.6))
    for ty in (636, 668, 704):
        s.append(line(124, ty, 476, ty, sw=2.6))

    # Sleek Wedge-Nosed Eurostar High-Speed Train Emerging Center-Frame!
    s.append(smooth_poly([
        (214, 344), (386, 344), (424, 474), (414, 616), (186, 616), (176, 474)
    ], fill="white", sw=4.4))
    # Deep swept aerodynamic wrap-around cab glass
    s.append(smooth_poly([
        (222, 372), (378, 372), (398, 444), (202, 444)
    ], fill="white", sw=3.4))
    s.append(line(300, 372, 300, 444, sw=2.6))
    # Pointed nose cone fairing + twin sleek diagonal headlights + star emblem
    s.append(poly([(226, 456), (374, 456), (344, 578), (256, 578)], fill="white", sw=3.2))
    s.append(poly(star_pts(300, 504, 24, 10, 5, -90), fill="white", sw=2.6))
    s.append(poly([(192, 496), (236, 514), (226, 536), (188, 524)], fill="white", sw=2.8))
    s.append(poly([(408, 496), (364, 514), (374, 536), (412, 524)], fill="white", sw=2.8))
    return s


def draw_20_solar_commuter_causeway():
    """20. Solar Electric Commuter Coach — photovoltaic-roofed train gliding past offshore wind turbines."""
    s = []
    eng_frame(s, 3)

    # Three Giant Offshore Wind Turbines Spinning Behind Coastal Causeway!
    for tx, ty, r in ((136, 224, 74), (308, 178, 92), (474, 232, 70)):
        s.append(poly([(tx - 10, 496), (tx - 4, ty), (tx + 4, ty), (tx + 10, 496)], fill="white", sw=2.8))
        s.append(oval(tx, ty, 12, 12, fill="white", sw=2.8))
        for k in range(3):
            a = math.radians(k * 120 - 30)
            s.append(ribbon([(tx, ty), (tx + math.cos(a) * r * 0.55, ty + math.sin(a) * r * 0.55), (tx + math.cos(a) * r, ty + math.sin(a) * r)], [8, 6, 2], fill="white", sw=2.6))

    # Coastal Causeway Bridge & Sparkling Sea Waves Below
    s.append(rrect(48, 566, 504, 34, 4, fill="white", sw=3.6))
    for px in (118, 242, 366, 488):
        s.append(rrect(px - 18, 600, 36, 128, 4, fill="white", sw=3.2))
    for wy in (656, 696):
        s.extend(open_curve([(56, wy), (156, wy - 14), (266, wy + 12), (386, wy - 14), (544, wy)], sw=2.6))

    # Solar-Roofed Sleek Electric Commuter Train
    s.append(poly([
        (68, 424), (474, 424), (536, 496), (526, 558), (68, 558)
    ], fill="white", sw=4.4))
    # Tilted Rooftop Solar Array Panels along entire train roof!
    for sx in range(88, 434, 58):
        s.append(poly([(sx, 424), (sx + 12, 396), (sx + 56, 396), (sx + 48, 424)], fill="white", sw=2.8))
        s.append(line(sx + 28, 396, sx + 22, 424, sw=2.0))
    # Panoramic green-energy leaf-emblem side windows
    for wx in range(92, 412, 62):
        s.append(rrect(wx, 444, 46, 56, 10, fill="white", sw=3.0))
    s.append(smooth_poly([(436, 442), (496, 474), (484, 504), (436, 504)], fill="white", sw=3.0))
    # Eco lightning-bolt badge on side skirt
    s.append(poly([(284, 514), (316, 514), (302, 532), (324, 532), (288, 554), (298, 536), (278, 536)], fill="white", sw=2.4))
    return s


# =============================================================================
# 21–25: HEAVY FREIGHT & INDUSTRIAL RAIL (PART 1A)
# =============================================================================

def draw_21_twin_diesel_freight_hauler():
    """21. Twin-Unit Diesel Freight Hauler — heavy ribbed-hood freight locomotive under signal gantry."""
    s = []
    eng_frame(s, 0)
    track_bed(s, 616)

    # Massive Overhead Steel Signal Gantry Truss spanning railyard
    steel_truss(s, 54, 152, 546, 198, bays=10, sw=2.6)
    s.append(rrect(62, 198, 22, 418, 3, fill="white", sw=3.2))
    s.append(rrect(516, 198, 22, 418, 3, fill="white", sw=3.2))
    for sx in (186, 300, 414):
        s.append(rrect(sx - 14, 198, 28, 66, 10, fill="white", sw=2.8))
        s.append(oval(sx, 218, 7, 7, fill="white", sw=2.0))
        s.append(oval(sx, 244, 7, 7, fill="white", sw=2.0))

    # Heavy Boxy Diesel-Electric Freight Locomotive (SD70 style)
    # Heavy underframe deck & front safety plow
    s.append(rrect(88, 506, 416, 32, 5, fill="white", sw=4.0))
    s.append(poly([(486, 538), (512, 598), (476, 598), (464, 538)], fill="white", sw=3.4))
    # Long ribbed engine hood + roof radiator exhaust fans
    s.append(rrect(104, 376, 266, 130, 6, fill="white", sw=4.0))
    for rx in range(124, 354, 28):
        s.append(rrect(rx, 396, 16, 86, 3, fill="white", sw=2.4))
    for fx in (154, 224, 294):
        s.append(rrect(fx - 22, 356, 44, 20, 4, fill="white", sw=3.0))
    # Angular high-visibility Safety Cab + short nose hood (right)
    s.append(rrect(370, 352, 74, 154, 6, fill="white", sw=4.0))
    s.append(rrect(386, 372, 46, 48, 6, fill="white", sw=3.0))
    s.append(poly([(444, 412), (492, 424), (492, 506), (444, 506)], fill="white", sw=3.8))
    # Safety handrail stanchions along side walkway
    s.append(line(96, 474, 496, 474, sw=2.6))
    for px in range(114, 490, 52):
        s.append(line(px, 474, px, 506, sw=2.2))
    # Giant belly fuel tank + Twin 6-wheel (C-C) Heavy Bogie Trucks!
    s.append(rrect(226, 538, 146, 58, 8, fill="white", sw=3.6))
    for wx in (122, 166, 210, 392, 436, 480):
        spoked_wheel(s, wx, 586, 22, spokes=6, sw=2.8)
    return s


def draw_22_double_stack_intermodal_car():
    """22. Intermodal Double-Stack Well Car — two stacked shipping containers under giant gantry crane."""
    s = []
    eng_frame(s, 1)
    track_bed(s, 636)

    # Giant Port Container Straddle Crane Hoisting Upper Container!
    s.append(rrect(58, 108, 484, 34, 5, fill="white", sw=3.8))
    s.append(rrect(74, 142, 30, 494, 4, fill="white", sw=3.6))
    s.append(rrect(496, 142, 30, 494, 4, fill="white", sw=3.6))
    # Trolley hoist carriage + steel spreader beam cables
    s.append(rrect(246, 142, 108, 32, 5, fill="white", sw=3.2))
    s.append(rrect(152, 232, 296, 24, 5, fill="white", sw=3.4))
    for cx in (264, 336):
        s.append(line(cx, 174, cx, 232, sw=2.8))

    # Upper Corrugated 40-ft Shipping Container being lowered into well car
    s.append(rrect(152, 256, 296, 134, 4, fill="white", sw=4.0))
    for rx in range(174, 434, 22):
        s.append(line(rx, 262, rx, 384, sw=2.2))
    s.append(rrect(246, 294, 108, 56, 4, fill="white", sw=2.8))

    # Lower Corrugated Shipping Container seated deep in dropped well-car frame
    s.append(rrect(152, 404, 296, 134, 4, fill="white", sw=4.0))
    for rx in range(174, 434, 22):
        s.append(line(rx, 410, rx, 532, sw=2.2))
    # Dropped-Center Intermodal Steel Well Car Frame + End Platforms
    s.append(poly([
        (112, 526), (152, 526), (152, 566), (448, 566), (448, 526), (488, 526),
        (488, 588), (442, 588), (432, 608), (168, 608), (158, 588), (112, 588)
    ], fill="white", sw=4.0))
    for wx in (128, 168, 432, 472):
        spoked_wheel(s, wx, 610, 22, spokes=6, sw=2.8)
    return s


def draw_23_pressurized_cylinder_tanker():
    """23. Pressurized Cylinder Tanker Car — riveted horizontal rail tanker with dome hatch & ladder."""
    s = []
    eng_frame(s, 2)

    # Industrial Refinery Towers & Silo Tanks on Horizon
    for sx, sw_, sh in ((84, 58, 184), (158, 42, 236), (448, 64, 198)):
        s.append(rrect(sx, 436 - sh, sw_, sh, 8, fill="white", sw=2.6))
    s.append(line(179, 200, 179, 136, sw=2.6))

    track_bed(s, 622)

    # Massive Horizontal Cylindrical Pressurized Steel Tanker Body (capsule ends)
    s.append(rrect(76, 336, 448, 186, 86, fill="white", sw=4.4))
    # Steel structural stiffening rings & longitudinal weld seam
    for rx in (164, 236, 364, 436):
        s.append(line(rx, 338, rx, 520, sw=2.8))
    s.append(line(86, 428, 514, 428, sw=2.2))

    # Top Pressure Manway Expansion Dome, Relief Valves & Overhead Catwalk Railing
    s.append(rrect(254, 276, 92, 62, 10, fill="white", sw=3.8))
    s.append(rrect(244, 266, 112, 16, 6, fill="white", sw=3.4))
    s.append(rrect(288, 242, 24, 24, 4, fill="white", sw=2.8))
    # Top safety railing platform
    s.append(rrect(194, 304, 212, 12, 3, fill="white", sw=2.6))
    for rx in (204, 242, 358, 396):
        s.append(line(rx, 304, rx, 336, sw=2.4))

    # Vertical Steel Inspection Ladder Climbing Center of Tanker!
    s.append(line(284, 336, 284, 548, sw=3.0))
    s.append(line(316, 336, 316, 548, sw=3.0))
    for ly in range(354, 542, 24):
        s.append(line(284, ly, 316, ly, sw=2.4))

    # Placard Hazard Diamond Badge + Underframe Chassis + Bogies
    s.append(poly(reg_poly(198, 428, 28, 4, 0), fill="white", sw=3.0))
    s.append(poly(reg_poly(402, 428, 28, 4, 0), fill="white", sw=3.0))
    s.append(rrect(68, 522, 464, 28, 5, fill="white", sw=3.8))
    for bx in (148, 452):
        s.append(rrect(bx - 52, 550, 104, 24, 5, fill="white", sw=3.2))
        spoked_wheel(s, bx - 28, 594, 26, spokes=8, sw=3.0)
        spoked_wheel(s, bx + 28, 594, 26, spokes=8, sw=3.0)
    return s


def draw_24_auto_rack_car_carrier():
    """24. Auto-Rack Car Carrier Train — bi-level steel mesh railcar loaded with six cars."""
    s = []
    eng_frame(s, 3)
    track_bed(s, 628)

    # Tall Enclosed Bi-Level Auto-Rack Superstructure Frame
    s.append(rrect(62, 244, 476, 308, 8, fill="white", sw=4.2))
    # Corrugated roof cap
    s.append(rrect(56, 226, 488, 22, 6, fill="white", sw=3.6))
    # Horizontal upper & lower steel auto decks
    s.append(rrect(62, 384, 476, 18, 3, fill="white", sw=3.4))
    s.append(rrect(62, 526, 476, 26, 4, fill="white", sw=3.6))

    # SIX Distinct Cars Parked Across Upper Deck (3) and Lower Deck (3)!
    def mini_car(cx, cy):
        s.append(smooth_poly([
            (cx - 56, cy), (cx - 52, cy - 26), (cx - 28, cy - 48), (cx + 22, cy - 48),
            (cx + 46, cy - 24), (cx + 58, cy - 16), (cx + 58, cy)
        ], fill="white", sw=3.0))
        s.append(poly([(cx - 24, cy - 26), (cx - 14, cy - 42), (cx + 18, cy - 42), (cx + 32, cy - 26)], fill="white", sw=2.2))
        s.append(oval(cx - 34, cy, 13, 13, fill="white", sw=2.6))
        s.append(oval(cx + 34, cy, 13, 13, fill="white", sw=2.6))

    for deck_y in (372, 514):
        for cx in (148, 300, 452):
            mini_car(cx, deck_y)

    # Heavy Vertical Steel Side-Post Lattice Framing the Cars
    for px in (82, 224, 376, 518):
        s.append(rrect(px - 6, 244, 12, 282, 2, fill="white", sw=2.8))

    # End Clamshell Loading Doors & Heavy Rail Bogies
    for bx in (146, 454):
        s.append(rrect(bx - 54, 552, 108, 24, 5, fill="white", sw=3.2))
        spoked_wheel(s, bx - 30, 598, 26, spokes=8, sw=3.0)
        spoked_wheel(s, bx + 30, 598, 26, spokes=8, sw=3.0)
    return s


def draw_25_railroad_breakdown_crane():
    """25. Railroad Breakdown Crane Car — rail-mounted rotating wrecking crane hoisting steel I-beam."""
    s = []
    eng_frame(s, 0)
    track_bed(s, 634)

    # Curved Angled Steel Lattice Breakdown Jib Boom extending high upper-right!
    s.append(poly([(256, 404), (444, 152), (484, 178), (304, 444)], fill="white", sw=4.0))
    # Internal lattice cross-bracing inside crane boom
    for k in range(5):
        t0 = k / 5.0
        t1 = (k + 1) / 5.0
        p0 = (264 + t0 * 184, 404 - t0 * 244)
        p1 = (264 + t1 * 184, 404 - t1 * 244)
        q0 = (304 + t0 * 176, 434 - t0 * 248)
        q1 = (304 + t1 * 176, 434 - t1 * 248)
        s.append(line(p0[0], p0[1], q1[0], q1[1], sw=2.2))
        s.append(line(q0[0], q0[1], p1[0], p1[1], sw=2.2))

    # Pulley Sheave Wheel at Boom Tip + Steel Hoist Cables + Suspended Girder Load!
    s.append(oval(468, 166, 22, 22, fill="white", sw=3.4))
    s.append(oval(468, 166, 9, 9, fill="white", sw=2.2))
    s.append(line(462, 188, 462, 344, sw=2.6))
    s.append(line(474, 188, 474, 344, sw=2.6))
    # Heavy Hook Block & Hoisted Steel Bridge Girder
    s.append(rrect(448, 344, 40, 34, 6, fill="white", sw=3.2))
    s.append(arc(468, 396, 16, 18, -40, 260, sw=3.6))
    s.append(line(468, 414, 412, 468, sw=2.4))
    s.append(line(468, 414, 524, 468, sw=2.4))
    s.append(rrect(392, 468, 152, 34, 4, fill="white", sw=3.6))
    s.append(line(392, 485, 544, 485, sw=2.4))

    # Counterweighted Rotating Crane House Cab on Rail Flatbed
    s.append(rrect(86, 366, 214, 152, 10, fill="white", sw=4.2))
    s.append(rrect(72, 396, 32, 106, 6, fill="white", sw=3.4))  # Heavy iron counterweight slab
    s.append(rrect(226, 386, 56, 62, 6, fill="white", sw=3.0))  # Operator glass booth
    s.append(rrect(122, 326, 24, 40, 4, fill="white", sw=3.0))  # Exhaust stack
    # Guy-wire cables from cab roof to boom tip
    s.append(line(166, 366, 456, 154, sw=2.6))
    s.append(line(184, 366, 464, 160, sw=2.2))

    # Heavy Multi-Axle Rail Flatbed + Deployed Outrigger Stabilizer Jacks
    s.append(rrect(68, 518, 296, 34, 5, fill="white", sw=4.0))
    s.append(poly([(344, 552), (376, 632), (352, 632), (322, 552)], fill="white", sw=3.2))
    for wx in (104, 152, 256, 304):
        spoked_wheel(s, wx, 604, 28, spokes=8, sw=3.0)
    return s


PART_1A_ITEMS = [
    ("4-6-2 Pacific Steam Express", "Classic Steam & Heritage Rail", draw_01_pacific_steam_express),
    ("Mountain Shay Geared Logger", "Classic Steam & Heritage Rail", draw_02_mountain_shay_logger),
    ("Articulated Big Boy Locomotive", "Classic Steam & Heritage Rail", draw_03_articulated_big_boy),
    ("Victorian Tank Engine", "Classic Steam & Heritage Rail", draw_04_victorian_tank_engine),
    ("Rotary Steam Snowplow Train", "Classic Steam & Heritage Rail", draw_05_rotary_steam_snowplow),
    ("Orient Express Dining Car", "Classic Steam & Heritage Rail", draw_06_orient_express_dining_car),
    ("Old West Brass 4-4-0 General", "Classic Steam & Heritage Rail", draw_07_old_west_440_general),
    ("Narrow-Gauge Rack Mountain Train", "Classic Steam & Heritage Rail", draw_08_rack_mountain_cog_train),
    ("Railway Turntable Roundhouse", "Classic Steam & Heritage Rail", draw_09_railway_turntable_roundhouse),
    ("Water Tower & Coal Coaling Stage", "Classic Steam & Heritage Rail", draw_10_water_tower_coaling_stage),
    ("Shinkansen N700 Bullet Train", "High-Speed & Electric Rail", draw_11_shinkansen_bullet_train),
    ("Maglev Levitation Monorail", "High-Speed & Electric Rail", draw_12_maglev_levitation_monorail),
    ("Double-Decker TGV Duplex", "High-Speed & Electric Rail", draw_13_double_decker_tgv_duplex),
    ("Subway Tunnel Metro Train", "High-Speed & Electric Rail", draw_14_subway_tunnel_metro),
    ("Overhead Airport Skytrain", "High-Speed & Electric Rail", draw_15_airport_skytrain_suspended),
    ("Alpine Panoramic Glass Train", "High-Speed & Electric Rail", draw_16_alpine_panoramic_glass_train),
    ("Hyperloop Vacuum Tube Pod", "High-Speed & Electric Rail", draw_17_hyperloop_vacuum_pod),
    ("Articulated Light-Rail Streetcar", "High-Speed & Electric Rail", draw_18_articulated_light_rail_streetcar),
    ("Eurostar Channel Tunnel Portal", "High-Speed & Electric Rail", draw_19_eurostar_channel_portal),
    ("Solar Electric Commuter Coach", "High-Speed & Electric Rail", draw_20_solar_commuter_causeway),
    ("Twin-Unit Diesel Freight Hauler", "Heavy Freight & Industrial Rail", draw_21_twin_diesel_freight_hauler),
    ("Intermodal Double-Stack Well Car", "Heavy Freight & Industrial Rail", draw_22_double_stack_intermodal_car),
    ("Pressurized Cylinder Tanker Car", "Heavy Freight & Industrial Rail", draw_23_pressurized_cylinder_tanker),
    ("Auto-Rack Car Carrier Train", "Heavy Freight & Industrial Rail", draw_24_auto_rack_car_carrier),
    ("Railroad Breakdown Crane Car", "Heavy Freight & Industrial Rail", draw_25_railroad_breakdown_crane),
]
