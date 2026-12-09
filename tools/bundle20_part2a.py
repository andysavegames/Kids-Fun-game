#!/usr/bin/env python3
"""
Bundle 20 (Hard: Detailed Vehicles & Trains — Engineering Edition)
Part 2A (Drawings 51–75 of 100):
  - 51–60: Mega Construction & Mining Machines
  - 61–70: Grand Ocean Liners, Icebreakers & Submarines
  - 71–75: Heavy Aviation, Airships & Rotorcraft (first 5)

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
    flame_plume,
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
from bundle20_part1a import eng_frame, spoked_wheel, steel_truss, tire_wheel


# =============================================================================
# 51–60: MEGA CONSTRUCTION & MINING MACHINES
# =============================================================================

def draw_51_lattice_boom_crawler_crane():
    """51. Lattice Boom Crawler Crane — tall angled lattice jib hoisting steel I-beam on crawler tracks."""
    s = []
    eng_frame(s, 0)
    s.append(line(48, 676, 552, 676, sw=3.6))

    # Towering Angled Steel Lattice Crane Boom Rising from Cab (216, 488) to Apex (446, 98)!
    s.append(poly([(196, 486), (434, 88), (474, 112), (242, 514)], fill="white", sw=4.0))
    for k in range(8):
        t0, t1 = k / 8.0, (k + 1) / 8.0
        a0 = (202 + t0 * 234, 484 - t0 * 390)
        a1 = (202 + t1 * 234, 484 - t1 * 390)
        b0 = (238 + t0 * 232, 506 - t0 * 390)
        b1 = (238 + t1 * 232, 506 - t1 * 390)
        s.append(line(a0[0], a0[1], b0[0], b0[1], sw=2.2))
        s.append(line(a0[0], a0[1], b1[0], b1[1], sw=2.0))

    # A-Frame Mast Gantry & Tension Pendant Cables anchoring boom back to counterweight
    s.append(poly([(106, 466), (144, 304), (176, 304), (206, 466)], fill="none", sw=3.6))
    s.append(oval(160, 304, 16, 16, fill="white", sw=3.0))
    s.append(line(168, 294, 444, 96, sw=2.6))
    s.append(line(154, 304, 78, 486, sw=2.6))

    # Boom Tip Sheave + Hoist Cables + Suspended Construction Steel I-Beam!
    s.append(oval(456, 106, 22, 22, fill="white", sw=3.4))
    s.append(oval(456, 106, 9, 9, fill="white", sw=2.2))
    s.append(line(450, 128, 450, 356, sw=2.4))
    s.append(line(462, 128, 462, 356, sw=2.4))
    s.append(rrect(436, 356, 40, 36, 6, fill="white", sw=3.2))
    s.append(arc(456, 412, 16, 18, -40, 260, sw=3.6))
    s.append(line(456, 430, 396, 488, sw=2.4))
    s.append(line(456, 430, 516, 488, sw=2.4))
    steel_truss(s, 376, 488, 536, 536, bays=5, sw=2.4)

    # Heavy Rotating Crane Machinery House, Slab Counterweights & Glass Operator Booth
    s.append(rrect(76, 466, 206, 112, 10, fill="white", sw=4.2))
    s.append(rrect(58, 486, 30, 86, 6, fill="white", sw=3.6))
    s.append(rrect(218, 484, 54, 68, 6, fill="white", sw=3.0))
    # Heavy Steel Crawler Track Undercarriage with 6 Bogie Rollers!
    s.append(rrect(74, 594, 246, 82, 38, fill="white", sw=4.4))
    s.append(rrect(98, 610, 198, 50, 22, fill="white", sw=3.0))
    for rx in (114, 156, 198, 240, 282):
        s.append(oval(rx, 635, 16, 16, fill="white", sw=2.6))
    return s


def draw_52_bucket_wheel_excavator():
    """52. Giant Bucket-Wheel Excavator — colossal open-pit rotary digging wheel mining mega-machine."""
    s = []
    eng_frame(s, 1)
    s.append(line(48, 686, 552, 686, sw=3.6))

    # Tall Central Steel Gantry Pylon + Counterweight Boom (left) + Digging Wheel Boom (right)!
    s.append(poly([(204, 514), (242, 166), (274, 166), (312, 514)], fill="white", sw=3.6))
    s.append(line(224, 344, 292, 344, sw=2.6))
    # Left angled counterweight boom + heavy concrete ballast box
    steel_truss(s, 68, 404, 236, 456, bays=5, sw=2.6)
    s.append(rrect(56, 412, 58, 86, 6, fill="white", sw=3.6))
    # Right giant inclined conveyor digging truss boom reaching out to rotary bucket wheel!
    s.append(poly([(264, 414), (446, 294), (464, 344), (276, 466)], fill="white", sw=3.8))
    # Suspension guy cables from mast top (258, 166) to both boom tips!
    s.append(line(258, 166, 82, 412, sw=2.8))
    s.append(line(258, 166, 446, 294, sw=2.8))
    s.append(line(258, 192, 434, 314, sw=2.2))

    # Signature ENORMOUS SPOKED ROTARY BUCKET DIGGING WHEEL (center cx=452, cy=324, r=92)!
    wcx, wcy = 446, 326
    s.append(oval(wcx, wcy, 90, 90, fill="white", sw=4.2))
    s.append(oval(wcx, wcy, 68, 68, fill="white", sw=3.0))
    s.append(oval(wcx, wcy, 24, 24, fill="white", sw=3.2))
    for k in range(10):
        a = math.radians(k * 36)
        # Radial wheel spoke
        s.append(line(wcx + math.cos(a) * 24, wcy + math.sin(a) * 24, wcx + math.cos(a) * 68, wcy + math.sin(a) * 68, sw=2.4))
        # Individual scoop digging bucket bolted around outer wheel rim!
        bx = wcx + math.cos(a) * 98
        by = wcy + math.sin(a) * 98
        s.append(rot_oval(bx, by, 18, 12, k * 36 + 70, fill="white", sw=2.6))

    # Central Rotating Machinery Deckhouse + Giant Triple Crawler Base Tracks!
    s.append(rrect(168, 504, 186, 86, 8, fill="white", sw=4.0))
    for wx in (188, 246, 304):
        s.append(rrect(wx, 522, 38, 42, 5, fill="white", sw=2.6))
    for tx in (186, 336):
        s.append(rrect(tx - 62, 608, 124, 76, 34, fill="white", sw=4.2))
        for rx in (tx - 34, tx, tx + 34):
            s.append(oval(rx, 646, 15, 15, fill="white", sw=2.6))
    return s


def draw_53_tunnel_boring_shield_machine():
    """53. Tunnel Boring Shield Machine — dramatic front circular roller-cutterhead boring underground."""
    s = []
    eng_frame(s, 2)

    # Outer Carved Rock Strata & Concrete Segmented Tunnel Lining Ring!
    tcx, tcy = 300, 396
    s.append(oval(tcx, tcy, 242, 242, fill="white", sw=4.4))
    s.append(oval(tcx, tcy, 214, 214, fill="white", sw=3.4))
    # Concrete tunnel lining bolt segment seams around perimeter
    for k in range(12):
        a = math.radians(k * 30)
        s.append(line(tcx + math.cos(a) * 214, tcy + math.sin(a) * 214, tcx + math.cos(a) * 242, tcy + math.sin(a) * 242, sw=2.6))

    # MASSIVE CIRCULAR ARMORED TBM CUTTERHEAD FACEPLATE!
    s.append(oval(tcx, tcy, 198, 198, fill="white", sw=4.2))
    # Six Bold Heavy Radial Cutter Spoke Arms with Rectangular Muck Intake Slots!
    for k in range(6):
        a_deg = k * 60
        rad = math.radians(a_deg)
        nx, ny = -math.sin(rad), math.cos(rad)
        p1 = (tcx + math.cos(rad) * 44 + nx * 24, tcy + math.sin(rad) * 44 + ny * 24)
        p2 = (tcx + math.cos(rad) * 192 + nx * 26, tcy + math.sin(rad) * 192 + ny * 26)
        p3 = (tcx + math.cos(rad) * 192 - nx * 26, tcy + math.sin(rad) * 192 - ny * 26)
        p4 = (tcx + math.cos(rad) * 44 - nx * 24, tcy + math.sin(rad) * 44 - ny * 24)
        s.append(poly([p1, p2, p3, p4], fill="white", sw=3.4))
        # Individual Twin Steel Roller-Disc Cutters studded along each spoke!
        for r_dist in (78, 118, 158):
            cx = tcx + math.cos(rad) * r_dist
            cy = tcy + math.sin(rad) * r_dist
            s.append(rot_oval(cx, cy, 14, 8, a_deg + 90, fill="white", sw=2.4))

    # Central Armored Center Nose Cone Cutter Hub
    s.append(oval(tcx, tcy, 52, 52, fill="white", sw=4.0))
    s.append(poly(reg_poly(tcx, tcy, 34, 6, 0), fill="white", sw=2.8))
    s.append(oval(tcx, tcy, 14, 14, fill="white", sw=2.4))

    # Bottom Steel Invert Floor Rail Deck + Muck Conveyor Tunnel Base
    s.append(rrect(112, 624, 376, 86, 8, fill="white", sw=3.8))
    s.append(line(184, 624, 152, 710, sw=3.0))
    s.append(line(416, 624, 448, 710, sw=3.0))
    s.append(rrect(246, 644, 108, 44, 6, fill="white", sw=3.0))
    return s


def draw_54_ultra_class_mining_haul_truck():
    """54. Ultra-Class Mining Haul Truck — giant two-story quarry dumper with diagonal front stairs."""
    s = []
    eng_frame(s, 3)

    # Terraced Open-Pit Quarry Bench Steps in Background
    s.append(poly([(48, 304), (186, 304), (218, 376), (376, 376), (414, 444), (552, 444), (552, 692), (48, 692)], fill="white", sw=2.8))
    s.append(line(48, 686, 552, 686, sw=3.6))

    # Giant Angular Rock Pile Mound Filling Dump Bed
    s.append(poly([(104, 244), (176, 174), (268, 206), (344, 166), (424, 244)], fill="white", sw=3.6))

    # Signature Massive Ribbed Dump Bed with Overhanging Rock Canopy Shield Over Cab!
    s.append(poly([
        (68, 244), (518, 244), (518, 286), (404, 286), (386, 456), (92, 456)
    ], fill="white", sw=4.4))
    # Heavy diagonal steel structural side ribs on dump bed
    for rx in (134, 206, 278, 348):
        s.append(line(rx, 244, rx + 14, 456, sw=3.0))

    # Tiny Two-Story Corner Operator Cab + Front Deck Walkway + Signature Diagonal Front Staircase!
    s.append(rrect(412, 294, 102, 114, 8, fill="white", sw=3.8))
    s.append(rrect(430, 314, 66, 54, 6, fill="white", sw=3.0))
    # Tall vertical engine radiator deck housing + diagonal safety staircase handrail!
    s.append(rrect(368, 408, 166, 146, 6, fill="white", sw=4.0))
    for gy in (428, 454, 480, 506):
        s.append(line(466, gy, 524, gy, sw=2.4))
    # Diagonal safety access stairs crossing front deck
    s.append(line(384, 412, 464, 546, sw=3.4))
    s.append(line(372, 426, 448, 552, sw=3.0))
    # Heavy underframe chassis + hydraulic dump lift piston
    s.append(rrect(94, 456, 274, 108, 6, fill="white", sw=3.8))
    s.append(line(256, 548, 312, 456, sw=4.0))

    # TWO COLOSSAL 12-FOOT QUARRY HAUL TIRES (r=86!)
    tire_wheel(s, 178, 600, 86, lug_count=10, sw=4.4)
    tire_wheel(s, 434, 600, 86, lug_count=10, sw=4.4)
    return s


def draw_55_articulated_concrete_pump_boom():
    """55. Articulated Concrete Pump Boom — 4-axle truck extending tall Z-folded concrete delivery arm."""
    s = []
    eng_frame(s, 0)
    s.append(rrect(48, 646, 504, 82, 4, fill="white", sw=3.4))

    # Signature 4-SECTION Z-ARTICULATED CONCRETE PUMPING BOOM ARCHING OVER SITE!
    # Section 1: rising steep from turret (214, 474) -> elbow 1 (118, 256)
    s.append(ribbon([(214, 474), (118, 256)], [18, 14], fill="white", sw=3.8))
    # Section 2: climbing up-right to high apex (294, 114)
    s.append(ribbon([(118, 256), (294, 114)], [15, 12], fill="white", sw=3.8))
    # Section 3: spanning across right to elbow 3 (476, 174)
    s.append(ribbon([(294, 114), (476, 174)], [13, 10], fill="white", sw=3.6))
    # Section 4: angling down to vertical pouring hose (496, 366)
    s.append(ribbon([(476, 174), (496, 366)], [10, 8], fill="white", sw=3.4))
    # Flexible rubber pouring trunk hose dropping into rebar concrete foundation form!
    s.append(ribbon([(496, 366), (484, 466), (502, 554)], [9, 8, 9], fill="white", sw=3.0))
    # Hydraulic knuckle pin joints at every articulated fold!
    for jx, jy in ((118, 256), (294, 114), (476, 174)):
        s.append(oval(jx, jy, 18, 18, fill="white", sw=3.2))
        s.append(oval(jx, jy, 7, 7, fill="white", sw=2.2))

    # Rebar Foundation Pouring Wall Form (bottom right)
    s.append(rrect(448, 554, 96, 92, 4, fill="white", sw=3.4))
    for rx in (466, 488, 510, 530):
        s.append(line(rx, 526, rx, 554, sw=2.4))

    # 4-Axle Heavy Concrete Pump Carrier Truck + Rear Hopper + Outrigger Stabilizers!
    s.append(rrect(68, 496, 266, 96, 8, fill="white", sw=4.2))
    s.append(poly([(68, 514), (48, 544), (68, 588)], fill="white", sw=3.4))  # Rear concrete hopper
    # Forward cabover truck cab
    s.append(rrect(334, 464, 96, 128, 10, fill="white", sw=4.2))
    s.append(rrect(368, 482, 52, 48, 6, fill="white", sw=3.0))
    # Extended stabilizer jack legs planted firmly on ground
    s.append(rrect(214, 592, 22, 54, 3, fill="white", sw=3.2))
    # Four heavy axles!
    for wx in (112, 176, 314, 386):
        tire_wheel(s, wx, 610, 32, lug_count=6, sw=3.2)
    return s


def draw_56_skyscraper_hammerhead_tower_crane():
    """56. Skyscraper Hammerhead Tower Crane — towering lattice mast & horizontal jib over steel frame."""
    s = []
    eng_frame(s, 1)

    # Half-Built Multi-Story Skyscraper Steel Girder Skeleton on Left!
    s.append(rrect(58, 294, 214, 434, 4, fill="white", sw=3.8))
    for fy in range(366, 720, 72):
        s.append(line(58, fy, 272, fy, sw=3.2))
    for cx in (112, 166, 220):
        s.append(line(cx, 294, cx, 728, sw=2.8))
    # Diagonal seismic steel wind-bracing in skyscraper bays
    s.append(line(58, 366, 112, 438, sw=2.2))
    s.append(line(166, 438, 220, 510, sw=2.2))
    s.append(line(112, 510, 166, 582, sw=2.2))

    # Tall Vertical Lattice Steel Tower Crane Mast Rising Right-Center (x=344)!
    s.append(rrect(318, 174, 52, 554, 3, fill="white", sw=3.8))
    for ky in range(178, 700, 44):
        s.append(line(318, ky, 370, ky + 44, sw=2.4))
        s.append(line(370, ky, 318, ky + 44, sw=2.4))
        s.append(line(318, ky, 370, ky, sw=2.4))

    # Operator Glass Sky-Booth & Peak A-Frame Cathead Tower Top!
    s.append(rrect(278, 178, 42, 48, 6, fill="white", sw=3.2))
    s.append(poly([(318, 144), (344, 66), (370, 144)], fill="white", sw=3.6))

    # Long Horizontal Hammerhead Lattice Jib Beam Spanning Full Page Width (y=138..178)!
    steel_truss(s, 58, 138, 542, 178, bays=12, sw=2.6)
    # Concrete Counterweight Slabs at Rear (right) + Pendant Tension Cables!
    for cx in (466, 496, 526):
        s.append(rrect(cx - 12, 144, 24, 54, 4, fill="white", sw=3.2))
    s.append(line(344, 66, 86, 138, sw=2.6))
    s.append(line(344, 66, 512, 138, sw=2.6))

    # Traveling Trolley Hoisting a Glass Curtain-Wall Panel onto Skyscraper Top!
    s.append(rrect(152, 178, 46, 22, 4, fill="white", sw=3.0))
    s.append(line(166, 200, 166, 266, sw=2.4))
    s.append(line(184, 200, 184, 266, sw=2.4))
    s.append(rrect(126, 266, 98, 26, 4, fill="white", sw=3.0))
    return s


def draw_57_hydraulic_pile_driver_rig():
    """57. Hydraulic Pile-Driver Rig — towering vertical leader mast hammering foundation pile."""
    s = []
    eng_frame(s, 2)
    s.append(rrect(48, 654, 504, 74, 4, fill="white", sw=3.6))

    # Tall Vertical Steel Lattice Pile-Driver Leader Mast (right-center, x=386)
    s.append(rrect(364, 78, 44, 576, 4, fill="white", sw=4.0))
    for ky in range(96, 636, 42):
        s.append(line(364, ky, 408, ky + 42, sw=2.2))
        s.append(line(408, ky, 364, ky + 42, sw=2.2))
    # Top twin pulley crown block
    s.append(rrect(352, 68, 68, 22, 5, fill="white", sw=3.4))

    # Heavy Sliding Diesel/Hydraulic Impact Hammer Block + Concrete Foundation Pile Being Driven!
    s.append(rrect(408, 256, 56, 128, 6, fill="white", sw=4.0))
    s.append(line(408, 294, 464, 294, sw=2.6))
    s.append(line(408, 344, 464, 344, sw=2.6))
    # Impact energy burst lines where hammer strikes pile cap!
    for dx, dy in ((482, 378), (496, 396), (480, 412)):
        s.append(line(466, 394, dx, dy, sw=2.4))
    # Giant vertical concrete piling column driven half into earth
    s.append(rrect(418, 394, 36, 260, 4, fill="white", sw=3.8))
    for py in range(424, 640, 32):
        s.append(line(418, py, 454, py, sw=2.0))

    # Diagonal Hydraulic Mast Support Struts Connecting Mast to Tracked Base Carrier!
    s.append(ribbon([(256, 476), (364, 286)], [12, 10], fill="white", sw=3.4))
    s.append(ribbon([(294, 526), (364, 526)], [12, 12], fill="white", sw=3.4))

    # Heavy Tracked Excavator Carrier Base (left)
    s.append(rrect(86, 444, 212, 126, 10, fill="white", sw=4.2))
    s.append(rrect(218, 462, 66, 68, 6, fill="white", sw=3.0))
    s.append(rrect(72, 578, 268, 76, 34, fill="white", sw=4.4))
    for rx in (108, 156, 204, 252, 300):
        s.append(oval(rx, 616, 16, 16, fill="white", sw=2.6))
    return s


def draw_58_six_wheel_road_grader():
    """58. Six-Wheel Articulated Road Grader — long arched-frame motor grader with circular center blade."""
    s = []
    eng_frame(s, 3)
    s.append(rrect(48, 624, 504, 104, 4, fill="white", sw=3.4))

    # Rear Engine Compartment + High Glass Panoramic Cab (left-center)
    s.append(rrect(76, 404, 126, 126, 8, fill="white", sw=4.2))
    for ly in (428, 452, 476, 500):
        s.append(line(94, ly, 184, ly, sw=2.4))
    s.append(rrect(94, 336, 18, 68, 4, fill="white", sw=3.0))  # Vertical exhaust pipe
    # Tall Angular Forward-Sloped Grader Cab
    s.append(smooth_poly([
        (202, 314), (294, 314), (318, 434), (304, 526), (202, 526)
    ], fill="white", sw=4.2))
    s.append(poly([(218, 336), (284, 336), (302, 434), (218, 434)], fill="white", sw=3.0))

    # Signature Long High-Arched Gooseneck Steel Front Frame Reaching Far Right Front Axle!
    s.append(ribbon([
        (304, 466), (394, 404), (484, 434), (502, 536)
    ], [24, 20, 18, 16], fill="white", sw=4.2))

    # Signature Circular Blade Turntable Ring & Angled Steel Moldboard Grading Blade Under Frame!
    s.append(oval(376, 514, 52, 22, fill="white", sw=3.6))
    # Twin vertical hydraulic lift cylinders suspending circle from arched gooseneck
    s.append(line(352, 424, 352, 514, sw=3.4))
    s.append(line(402, 412, 402, 514, sw=3.4))
    # Wide curved road-grading steel scraper blade touching road surface!
    s.append(smooth_poly([
        (312, 558), (434, 544), (446, 616), (302, 622)
    ], fill="white", sw=4.0))

    # Six-Wheel Configuration: Tandem Rear Drive Bogie (2 huge wheels) + Tall Front Leaning Steer Tire!
    s.append(rrect(88, 536, 168, 36, 10, fill="white", sw=3.4))
    tire_wheel(s, 122, 586, 44, lug_count=6, sw=3.6)
    tire_wheel(s, 224, 586, 44, lug_count=6, sw=3.6)
    tire_wheel(s, 496, 586, 44, lug_count=6, sw=3.6)
    return s


def draw_59_walking_dragline_excavator():
    """59. Walking Dragline Mining Excavator — giant quarry house with walking shoes & drag-rope bucket."""
    s = []
    eng_frame(s, 0)

    # Stepped Quarry Pit Trench on Right Below Hanging Dragline Bucket!
    s.append(poly([(48, 626), (324, 626), (384, 728), (48, 728)], fill="white", sw=3.8))
    s.append(line(384, 728, 552, 728, sw=3.4))

    # Colossal Angled Twin-Chord Steel Lattice Boom Stretching High Upper-Right!
    s.append(poly([(256, 456), (488, 96), (522, 118), (294, 488)], fill="white", sw=4.0))
    for k in range(8):
        t0, t1 = k / 8.0, (k + 1) / 8.0
        a0 = (260 + t0 * 230, 454 - t0 * 354)
        b0 = (292 + t0 * 228, 484 - t0 * 362)
        b1 = (292 + t1 * 228, 484 - t1 * 362)
        s.append(line(a0[0], a0[1], b0[0], b0[1], sw=2.2))
        s.append(line(a0[0], a0[1], b1[0], b1[1], sw=2.0))

    # Tall Roof A-Frame Mast + Hoist & Drag Steel Cables Pulling Giant Drag Bucket!
    s.append(poly([(134, 424), (176, 266), (256, 424)], fill="none", sw=3.8))
    s.append(line(176, 266, 504, 108, sw=2.8))
    # Vertical hoist rope from boom tip + horizontal drag rope from house fairlead!
    s.append(line(506, 118, 476, 544, sw=2.8))
    s.append(line(294, 536, 426, 586, sw=2.8))
    # Giant Open-Jaw Toothed Dragline Mining Bucket Scooping Pit!
    s.append(smooth_poly([
        (424, 544), (534, 544), (546, 646), (434, 646), (412, 608)
    ], fill="white", sw=4.0))
    for tx in (402, 412, 424):
        s.append(poly([(tx, 616), (tx - 18, 630), (tx, 642)], fill="white", sw=2.4))

    # Massive Boxy Rotating Dragline Machinery House + Signature External Walking Pontoon Shoe!
    s.append(rrect(68, 424, 232, 134, 8, fill="white", sw=4.4))
    s.append(rrect(236, 444, 52, 54, 6, fill="white", sw=3.0))
    for vy in (452, 476, 500, 524):
        s.append(line(88, vy, 212, vy, sw=2.4))
    # Circular rotating tub base + Signature Eccentric Cam & Giant Side Walking Shoe!
    s.append(rrect(94, 558, 178, 68, 6, fill="white", sw=3.8))
    s.append(rrect(112, 594, 146, 36, 12, fill="white", sw=3.8))  # Walking pontoon shoe!
    s.append(oval(184, 514, 24, 24, fill="white", sw=3.2))  # Eccentric walking cam hub
    s.append(line(184, 514, 184, 594, sw=4.0))
    return s


def draw_60_heavy_ripper_quarry_bulldozer():
    """60. Heavy Ripper Quarry Bulldozer — high-drive triangle-track dozer with U-blade & rock rippers."""
    s = []
    eng_frame(s, 1)
    s.append(line(48, 648, 552, 648, sw=3.6))

    # Signature REAR HYDRAULIC MULTI-SHANK ROCK RIPPER TEARING GROUND (far left!)
    s.append(rrect(94, 476, 46, 86, 6, fill="white", sw=3.6))
    s.append(ribbon([(104, 548), (68, 604), (86, 666)], [14, 12, 6], fill="white", sw=3.6))
    s.append(ribbon([(124, 548), (94, 604), (112, 666)], [12, 10, 5], fill="white", sw=3.2))
    s.append(line(134, 488, 94, 566, sw=3.2))

    # Elevated ROPS Armored Roll-Cage Cab + Long Sloped Diesel Hood & Twin Exhaust Stacks!
    s.append(poly([(174, 412), (206, 294), (314, 294), (336, 412)], fill="white", sw=4.0))
    s.append(poly([(196, 314), (298, 314), (314, 404), (196, 404)], fill="white", sw=3.0))
    # Heavy armored engine hood sloping forward + vertical exhaust stack + air pre-cleaner!
    s.append(poly([(144, 412), (434, 412), (456, 444), (456, 526), (144, 526)], fill="white", sw=4.4))
    s.append(rrect(344, 326, 20, 86, 4, fill="white", sw=3.2))
    s.append(rrect(392, 356, 22, 56, 4, fill="white", sw=3.0))

    # GIANT CURVED HEAVY-DUTY QUARRY U-BLADE WITH PUSH ARMS & LIFT CYLINDERS (right!)
    s.append(smooth_poly([
        (476, 424), (534, 412), (518, 526), (546, 624), (528, 654), (476, 646)
    ], fill="white", sw=4.4))
    s.append(line(424, 434, 496, 496, sw=3.8))  # Lift cylinder
    s.append(rrect(344, 578, 144, 24, 4, fill="white", sw=3.6))  # Lower steel push beam

    # Signature HIGH-DRIVE ELEVATED TRIANGULAR CATERPILLAR TRACK (D11 style!)
    s.append(smooth_poly([
        (146, 624), (242, 466), (296, 466), (412, 624), (394, 652), (164, 652)
    ], fill="white", sw=4.6))
    # Elevated top drive sprocket + front/rear idlers + 4 lower track rollers!
    s.append(oval(268, 504, 34, 34, fill="white", sw=3.6))
    s.append(oval(268, 504, 14, 14, fill="white", sw=2.4))
    for rx in (184, 236, 288, 340, 384):
        s.append(oval(rx, 624, 18, 18, fill="white", sw=2.8))
    return s


# =============================================================================
# 61–70: GRAND OCEAN LINERS, ICEBREAKERS & SUBMARINES
# =============================================================================

def draw_61_four_funnel_ocean_liner():
    """61. Four-Funnel Grand Ocean Liner — classic transatlantic steamship with 4 raked funnels."""
    s = []
    eng_frame(s, 2)

    # Billowing Coal Smoke Plumes Streaming Back Across Sky!
    cloud_scroll(s, 234, 162, 1.05, sw=2.8)
    cloud_scroll(s, 356, 134, 1.25, sw=2.8)
    cloud_scroll(s, 118, 198, 0.85, sw=2.6)

    # Twin Tall Marconi Rigged Steel Masts (bow & stern)
    s.append(line(124, 214, 124, 474, sw=3.0))
    s.append(line(476, 214, 476, 474, sw=3.0))
    s.append(line(124, 224, 476, 224, sw=1.8))  # Radio wireless rigging

    # Signature FOUR RAKED GIANT STEAM FUNNELS with Black Top Bands!
    for fx in (194, 264, 334, 404):
        s.append(poly([(fx - 18, 376), (fx - 10, 266), (fx + 22, 266), (fx + 14, 376)], fill="white", sw=3.6))
        s.append(line(fx - 12, 294, fx + 20, 294, sw=2.8))

    # Multi-Tiered White Promenade Superstructure Decks + Row of Lifeboats!
    s.append(rrect(152, 376, 296, 44, 6, fill="white", sw=3.6))
    s.append(rrect(118, 420, 364, 46, 6, fill="white", sw=3.8))
    for lx in range(168, 430, 44):
        s.append(oval(lx, 396, 16, 8, fill="white", sw=2.4))
    for wx in range(136, 468, 26):
        s.append(rrect(wx, 434, 14, 20, 3, fill="white", sw=2.2))

    # Long Sweeping Riveted Steel Ocean Liner Hull + Rows of Circular Portholes!
    s.append(poly([
        (58, 474), (542, 474), (526, 546), (496, 604), (104, 604), (74, 546)
    ], fill="white", sw=4.4))
    s.append(line(68, 536, 532, 536, sw=3.0))  # Plimsoll waterline stripe
    for px in range(106, 504, 32):
        s.append(oval(px, 504, 8, 8, fill="white", sw=2.2))

    # Rolling Atlantic Ocean Swells Below Hull
    for wy in (604, 648, 692):
        s.extend(open_curve([(48, wy), (156, wy - 16), (266, wy + 14), (386, wy - 16), (552, wy)], sw=3.0))
    return s


def draw_62_nuclear_arctic_icebreaker():
    """62. Nuclear Arctic Icebreaker Ship — spoon-bow polar ship smashing jagged sea-ice floes."""
    s = []
    eng_frame(s, 3)

    # Jagged Polar Icebergs & Midnight Sun on Arctic Horizon
    s.append(oval(122, 134, 34, 34, fill="white", sw=2.8))
    s.append(poly([(48, 396), (134, 236), (218, 396)], fill="white", sw=2.8))
    s.append(poly([(424, 396), (496, 246), (552, 396)], fill="white", sw=2.8))

    # Tall Armored Enclosed Radome Mast & Stepped Polar Command Bridge!
    s.append(poly([(256, 276), (272, 166), (296, 166), (312, 276)], fill="white", sw=3.4))
    s.append(oval(284, 152, 26, 26, fill="white", sw=3.2))  # Enclosed Arctic weather radome!
    s.append(rrect(214, 276, 152, 114, 8, fill="white", sw=4.0))
    s.append(rrect(236, 296, 108, 34, 6, fill="white", sw=3.0))
    # Rear Helicopter Flight Deck & Parked Polar Chopper Tail on Stern (left)
    s.append(rrect(86, 390, 144, 72, 6, fill="white", sw=3.8))
    s.append(line(96, 390, 214, 390, sw=3.6))

    # Heavy Reinforced Steep Spoon-Bow Icebreaker Hull Rising Over Cracked Ice Slab!
    s.append(poly([
        (68, 462), (534, 444), (476, 566), (412, 616), (92, 616)
    ], fill="white", sw=4.4))
    # Heavy bow ice-knife reinforcement plates & bow crane
    s.append(line(386, 452, 386, 616, sw=3.0))
    s.append(line(86, 536, 488, 536, sw=3.0))
    s.append(rrect(424, 396, 18, 56, 3, fill="white", sw=3.0))
    s.append(line(434, 396, 488, 344, sw=3.2))

    # Dramatic Shattered Angular Sea-Ice Floes Cracking Under Spoon Bow!
    s.append(poly([(446, 594), (546, 554), (552, 654), (414, 666)], fill="white", sw=3.8))
    s.append(poly([(52, 616), (174, 596), (214, 668), (52, 684)], fill="white", sw=3.6))
    s.append(poly([(236, 636), (366, 616), (394, 696), (218, 704)], fill="white", sw=3.6))
    return s


def draw_63_mega_container_cargo_vessel():
    """63. Mega Container Cargo Vessel — giant ocean freighter piled 5 tiers high with containers."""
    s = []
    eng_frame(s, 0)

    # Tall Towering Rear Bridge Accommodation Superstructure & Funnel (left-rear!)
    s.append(rrect(94, 214, 86, 266, 6, fill="white", sw=4.2))
    s.append(rrect(74, 224, 126, 28, 4, fill="white", sw=3.6))  # Wide bridge wings!
    for wy in (276, 314, 352, 390, 428):
        s.append(line(110, wy, 164, wy, sw=2.4))
    s.append(rrect(118, 152, 36, 62, 5, fill="white", sw=3.6))

    # Signature FIVE-TIER STACKED INTERMODAL CONTAINER BLOCKS Filling Main Deck!
    for col in range(5):
        cx = 192 + col * 64
        tiers = 5 if col < 4 else 3
        for tier in range(tiers):
            cy = 446 - tier * 36
            s.append(rrect(cx, cy, 58, 32, 2, fill="white", sw=2.8))
            s.append(line(cx + 18, cy + 4, cx + 18, cy + 28, sw=1.8))
            s.append(line(cx + 40, cy + 4, cx + 40, cy + 28, sw=1.8))

    # Deep Heavy Steel Panamax Cargo Hull + Bulbous Bow Projection + Anchor Hawse!
    s.append(poly([
        (62, 480), (538, 480), (522, 548), (496, 608), (104, 608), (78, 548)
    ], fill="white", sw=4.4))
    s.append(line(76, 548, 522, 548, sw=3.0))
    s.append(oval(496, 514, 12, 16, fill="white", sw=2.8))  # Bow anchor pocket
    # Churning deep-sea cargo wake
    for wy in (608, 654, 700):
        s.extend(open_curve([(48, wy), (156, wy - 14), (266, wy + 12), (386, wy - 14), (552, wy)], sw=3.0))
    return s


def draw_64_deep_sea_bathyscaphe():
    """64. Deep-Sea Research Bathyscaphe — abyssal pressure-sphere submersible with robotic claws."""
    s = []
    eng_frame(s, 1)

    # Abyssal Ocean Trench Floor, Hydrothermal Vent & Rising Bubbles!
    s.append(poly([(48, 676), (176, 626), (344, 668), (476, 616), (552, 668), (552, 728), (48, 728)], fill="white", sw=3.4))
    for bx, by, br in ((112, 212, 12), (128, 174, 8), (484, 198, 14), (464, 156, 9)):
        s.append(oval(bx, by, br, br, fill="white", sw=2.4))

    # Streamlined Upper Buoyancy Flotation Tank Hull + Conning Tower Sail + Rear Thruster Duct!
    s.append(smooth_poly([
        (74, 344), (144, 276), (446, 276), (514, 344), (476, 404), (112, 404)
    ], fill="white", sw=4.4))
    s.append(rrect(256, 206, 88, 74, 10, fill="white", sw=3.8))  # Conning sail
    s.append(line(300, 206, 300, 144, sw=3.2))  # Sonar mast
    # Vertical panel ribs along flotation hull
    for rx in (176, 256, 344, 424):
        s.append(line(rx, 282, rx, 400, sw=2.4))
    # Rear shrouded propeller thruster nozzle (left)
    s.append(rrect(58, 314, 36, 64, 6, fill="white", sw=3.4))

    # Signature TITANIUM SPHERICAL PRESSURE OBSERVATION CAPSULE Suspended Underneath!
    s.append(oval(326, 488, 88, 88, fill="white", sw=4.4))
    # Giant thick acrylic hemispherical viewport window + bolt ring
    s.append(oval(364, 484, 42, 42, fill="white", sw=3.6))
    s.append(oval(364, 484, 28, 28, fill="white", sw=2.4))
    # Top twin deep-sea halogen floodlights shining ahead!
    s.append(oval(446, 434, 16, 12, fill="white", sw=3.0))
    s.append(line(464, 430, 542, 396, sw=2.0))
    s.append(line(464, 438, 542, 476, sw=2.0))

    # Articulated Twin Robotic Research Manipulator Claws Reaching Out Front-Bottom!
    s.append(ribbon([(386, 554), (456, 586), (508, 548)], [14, 11, 8], fill="white", sw=3.2))
    s.append(poly([(508, 548), (538, 526), (522, 552), (542, 568), (508, 558)], fill="white", sw=2.6))
    # Ballast sled skids below pressure sphere
    s.append(rrect(214, 576, 224, 24, 8, fill="white", sw=3.6))
    return s


def draw_65_naval_aircraft_carrier():
    """65. Naval Aircraft Carrier Deck — dramatic elevated view of angled flight deck & radar island."""
    s = []
    eng_frame(s, 2)

    # Ocean Horizon & Wake Lines Surrounding Carrier
    for wy in (656, 698):
        s.extend(open_curve([(48, wy), (156, wy - 12), (300, wy + 12), (444, wy - 12), (552, wy)], sw=2.6))

    # Dramatic Elevated Perspective Angled Flight Deck Supercarrier!
    # Massive angled cantilevered flight deck platform
    s.append(poly([
        (68, 444), (176, 366), (486, 366), (538, 434), (484, 514), (96, 514)
    ], fill="white", sw=4.4))
    # Deep flared armored carrier steel hull below flight deck + hangar bay openings
    s.append(poly([
        (96, 514), (484, 514), (446, 636), (134, 636)
    ], fill="white", sw=4.2))
    for hx in (164, 246, 328):
        s.append(rrect(hx, 534, 58, 48, 4, fill="white", sw=2.8))

    # Flight Deck Runway Centerline Stripes & Catapult Tracks!
    s.append(line(124, 466, 464, 396, sw=2.8))
    s.append(line(134, 486, 486, 418, sw=2.4))
    # Giant Carrier Hull Number Box on Bow
    s.append(rrect(412, 436, 48, 34, 4, fill="white", sw=2.6))

    # Towering Starboard Command Island Bridge + Rotating Phased-Array Radar Masts!
    s.append(rrect(218, 224, 118, 152, 6, fill="white", sw=4.2))
    s.append(rrect(236, 246, 82, 34, 4, fill="white", sw=3.0))  # Bridge glass
    # Tall lattice radar tower & rotating dish atop island
    s.append(poly([(254, 224), (274, 114), (294, 114), (314, 224)], fill="white", sw=3.4))
    s.append(rrect(244, 126, 80, 18, 4, fill="white", sw=3.0))
    s.append(oval(284, 96, 16, 16, fill="white", sw=2.8))

    # Two Swept-Wing Carrier Fighter Jets Taking Off & Parked on Flight Deck!
    for jx, jy in ((164, 424), (434, 344)):
        s.append(poly([
            (jx - 34, jy + 14), (jx + 38, jy - 8), (jx + 8, jy + 22), (jx - 16, jy + 24)
        ], fill="white", sw=2.8))
    return s


def draw_66_three_masted_tall_clipper():
    """66. Three-Masted Tall Clipper Ship — historic windjammer billowing 9 tiered square canvas sails."""
    s = []
    eng_frame(s, 3)

    # Three Tall Wooden Masts (Foremast, Mainmast, Mizzenmast) + Long Angled Bowsprit (right)!
    for mx, top_y in ((168, 152), (288, 104), (408, 156)):
        s.append(rrect(mx - 5, top_y, 10, 404 - top_y + 134, 2, fill="white", sw=3.0))
        # Masthead pennant flag
        s.append(poly([(mx, top_y), (mx - 34, top_y + 8), (mx, top_y + 16)], fill="white", sw=2.2))

    # Nine Billowing Layered Square Canvas Sails (3 tiered sails per mast!)
    for mx, widths, ys in (
        (168, (64, 86, 104), (204, 286, 386)),
        (288, (76, 102, 122), (166, 256, 366)),
        (408, (62, 84, 100), (208, 290, 386)),
    ):
        for w, sy in zip(widths, ys):
            s.append(smooth_poly([
                (mx - w * 0.5, sy), (mx + w * 0.5, sy),
                (mx + w * 0.62, sy + 64), (mx - w * 0.42, sy + 64)
            ], fill="white", sw=3.2))
            s.append(line(mx - w * 0.55, sy, mx + w * 0.55, sy, sw=3.4))  # Wooden yardarm

    # Long Pointing Bowsprit & Triangular Jib Sails at Bow (far right)
    s.append(line(476, 514, 548, 434, sw=3.6))
    s.append(poly([(408, 236), (542, 434), (464, 444)], fill="white", sw=2.8))

    # Sweeping Sleek Clipper Wooden Hull + Poop Deck Cabin & Gunports!
    s.append(smooth_poly([
        (82, 488), (164, 488), (184, 514), (488, 514), (456, 616), (112, 616)
    ], fill="white", sw=4.4))
    s.append(line(96, 556, 474, 556, sw=2.8))
    for px in range(134, 440, 36):
        s.append(rrect(px, 526, 16, 16, 3, fill="white", sw=2.4))
    # Rolling clipper sea waves
    for wy in (614, 656, 700):
        s.extend(open_curve([(48, wy), (156, wy - 16), (266, wy + 14), (386, wy - 16), (552, wy)], sw=3.0))
    return s


def draw_67_harbor_escort_tugboat():
    """67. Harbor Escort Tugboat — muscular port tug with stacked rubber bow fenders & giant stack."""
    s = []
    eng_frame(s, 0)

    # Billowing tug exhaust smoke + seagulls
    cloud_scroll(s, 174, 152, 0.95, sw=2.8)
    s.extend(open_curve([(412, 134), (434, 118), (456, 134)], sw=2.4))

    # Tall Muscular Swept Exhaust Funnel + Mast & Radar Arch!
    s.append(poly([(204, 344), (218, 212), (274, 212), (288, 344)], fill="white", sw=4.0))
    s.append(line(214, 246, 278, 246, sw=3.0))
    s.append(line(212, 276, 280, 276, sw=2.6))

    # Rounded Armored Tug Wheelhouse Bridge with All-Around Brass Windows!
    s.append(rrect(256, 314, 154, 146, 14, fill="white", sw=4.2))
    for wx in (274, 322, 370):
        s.append(rrect(wx, 334, 34, 48, 6, fill="white", sw=3.0))
    # Roof searchlight & radar dome
    s.append(rrect(322, 268, 12, 46, 3, fill="white", sw=3.0))
    s.append(rrect(298, 256, 60, 14, 5, fill="white", sw=2.8))

    # Rear Coiled Steel Tow-Winch Drum & Heavy Towing Arch on Stern (left)
    s.append(rrect(112, 412, 86, 52, 8, fill="white", sw=3.4))
    s.append(oval(155, 438, 22, 22, fill="white", sw=2.8))

    # Deep Muscular High-Bow Tugboat Hull + Signature Stacked Tire Bumpers Hanging Along Side & Bow!
    s.append(smooth_poly([
        (74, 464), (446, 464), (518, 434), (484, 608), (104, 608)
    ], fill="white", sw=4.4))
    # Huge cylindrical rubber bow-pushing fender + 4 hanging side rubber tires!
    s.append(rrect(476, 444, 44, 114, 18, fill="white", sw=3.8))
    for tx in (154, 234, 314, 394):
        s.append(oval(tx, 524, 26, 26, fill="white", sw=3.4))
        s.append(oval(tx, 524, 12, 12, fill="white", sw=2.4))
    # Harbor water ripples
    for wy in (606, 650, 694):
        s.extend(open_curve([(48, wy), (156, wy - 16), (266, wy + 14), (386, wy - 16), (552, wy)], sw=3.0))
    return s


def draw_68_offshore_supply_vessel():
    """68. Offshore Platform Supply Vessel — high-bow North Sea ship with bow helipad & rear drill pipes."""
    s = []
    eng_frame(s, 1)

    # Elevated Circular Bow Helipad Platform Cantilevered Over Forward Bridge!
    s.append(rrect(396, 268, 142, 20, 6, fill="white", sw=3.8))
    s.append(line(426, 288, 412, 336, sw=3.2))
    s.append(line(508, 288, 488, 356, sw=3.2))
    # Towering Forward Rounded Offshore Bridge Superstructure (right half!)
    s.append(smooth_poly([
        (308, 304), (456, 304), (496, 456), (308, 456)
    ], fill="white", sw=4.4))
    for wy in (324, 378):
        for wx in (332, 386, 434):
            s.append(rrect(wx, wy, 38, 34, 5, fill="white", sw=2.6))
    # Twin tall radar masts above bridge
    s.append(line(356, 304, 356, 178, sw=3.2))
    s.append(line(332, 212, 380, 212, sw=2.6))

    # Long Low Open Rear Work Deck Loaded with Stacked Offshore Drill Pipes & Knuckle Crane!
    for py in (454, 424, 394):
        s.append(rrect(88, py, 198, 24, 10, fill="white", sw=3.0))
    # Deck knuckle-boom offshore crane behind bridge
    s.append(rrect(264, 366, 22, 114, 4, fill="white", sw=3.2))
    s.append(ribbon([(274, 366), (204, 286), (134, 336)], [12, 10, 8], fill="white", sw=3.0))

    # Deep Modern Inverted-X-Bow Offshore Hull + Heavy Sea Waves!
    s.append(smooth_poly([
        (68, 476), (312, 476), (344, 444), (528, 444), (506, 608), (94, 608)
    ], fill="white", sw=4.4))
    s.append(line(82, 544, 514, 544, sw=3.0))
    for wy in (606, 650, 694):
        s.extend(open_curve([(48, wy), (156, wy - 16), (266, wy + 14), (386, wy - 16), (552, wy)], sw=3.0))
    return s


def draw_69_skimming_hydrofoil_ferry():
    """69. Skimming Hydrofoil Passenger Ferry — sleek marine craft flying above ocean waves on foil struts."""
    s = []
    eng_frame(s, 2)

    # Choppy Ocean Waves & Spray Far BELOW the Flying Hull!
    for wy in (594, 646, 698):
        s.extend(open_curve([(48, wy), (146, wy - 18), (266, wy + 16), (386, wy - 18), (552, wy)], sw=3.2))

    # Signature SUBMERGED ANGLED HYDROFOIL WING STRUTS Lifting Entire Boat Cleanly Above Water!
    # Rear foil strut + submerged horizontal lifting wing
    s.append(poly([(154, 456), (186, 456), (174, 616), (142, 616)], fill="white", sw=3.6))
    s.append(rrect(112, 594, 96, 18, 6, fill="white", sw=3.4))
    # Front angled V-foil strut + submerged forward hydrofoil wing
    s.append(poly([(386, 456), (420, 456), (434, 616), (402, 616)], fill="white", sw=3.6))
    s.append(rrect(368, 594, 96, 18, 6, fill="white", sw=3.4))
    # Mid stabilizer diagonal brace
    s.append(line(174, 536, 404, 536, sw=2.4))

    # Sleek Aerodynamic Bullet-Shaped Hydrofoil Passenger Ferry Hull Flying Through Air!
    s.append(smooth_poly([
        (68, 412), (144, 344), (404, 344), (534, 412), (484, 466), (92, 466)
    ], fill="white", sw=4.4))
    # Swept jet-like cockpit canopy + streamlined panoramic passenger window band!
    s.append(smooth_poly([(314, 344), (374, 294), (456, 336), (436, 366), (314, 366)], fill="white", sw=3.6))
    for wx in (134, 198, 262, 326, 390):
        s.append(rrect(wx, 376, 48, 36, 8, fill="white", sw=3.0))
    # Swept aerodynamic dorsal radar fin + dynamic speed lines
    s.append(poly([(164, 344), (124, 268), (196, 344)], fill="white", sw=3.4))
    for sy in (244, 276):
        s.append(line(74, sy, 236, sy, sw=2.2))
    return s


def draw_70_floating_drydock_ship():
    """70. Floating Drydock & Ship Hull — dramatic front cross-section U-dock cradling giant ship."""
    s = []
    eng_frame(s, 3)

    # Harbor Water Level Outside Drydock Walls
    for wy in (626, 676):
        s.extend(open_curve([(48, wy), (112, wy - 12), (164, wy)], sw=2.6))
        s.extend(open_curve([(436, wy), (496, wy - 12), (552, wy)], sw=2.6))

    # Massive Symmetrical U-Shaped Floating Steel Drydock Wing Walls & Pontoon Floor!
    s.append(poly([
        (68, 276), (138, 276), (138, 566), (462, 566), (462, 276), (532, 276),
        (532, 686), (68, 686)
    ], fill="white", sw=4.4))
    # Internal watertight ballast tank chambers shown along pontoon base!
    for bx in (138, 218, 300, 382, 462):
        s.append(line(bx, 566, bx, 686, sw=2.6))
    s.append(line(68, 626, 532, 626, sw=2.6))

    # Twin Rail-Mounted Portal Drydock Cranes Perched Atop Left & Right Dock Walls!
    for side in (-1, 1):
        cx = 300 + side * 198
        s.append(rrect(cx - 24, 214, 48, 62, 5, fill="white", sw=3.4))
        s.append(ribbon([(cx, 214), (cx - side * 78, 124)], [10, 7], fill="white", sw=3.2))
        s.append(line(cx - side * 78, 124, cx - side * 78, 246, sw=2.2))

    # Giant Head-On Ship Hull Cradled High & Dry Atop Wooden Keel Support Blocks!
    s.append(rrect(268, 514, 64, 52, 4, fill="white", sw=3.4))  # Central keel block
    for sx in (206, 394):
        s.append(rrect(sx - 18, 526, 36, 40, 4, fill="white", sw=3.0))  # Side bilge blocks
    # Dramatic front-view flared ship bow & bridge tower centered inside U-dock!
    s.append(smooth_poly([
        (164, 326), (436, 326), (396, 488), (300, 526), (204, 488)
    ], fill="white", sw=4.4))
    s.append(line(300, 326, 300, 524, sw=3.2))  # Center bow stem line
    # Twin giant hanging ship anchors flanking bow
    for ax in (218, 382):
        s.append(oval(ax, 386, 16, 20, fill="white", sw=2.8))
    # Stepped ship bridge superstructure rising above bow
    s.append(rrect(218, 224, 164, 102, 6, fill="white", sw=3.8))
    s.append(rrect(236, 244, 128, 32, 4, fill="white", sw=2.8))
    return s


# =============================================================================
# 71–75: HEAVY AVIATION, AIRSHIPS & ROTORCRAFT (PART 2A)
# =============================================================================

def draw_71_rigid_zeppelin_airship():
    """71. Rigid-Frame Zeppelin Airship — monumental ribbed dirigible above clouds with gondola."""
    s = []
    eng_frame(s, 0)

    # High-Altitude Cumulus Clouds & Mooring Mast Skyline Far Below
    cloud_scroll(s, 134, 616, 1.15, sw=2.8)
    cloud_scroll(s, 456, 636, 1.15, sw=2.8)
    s.append(poly([(276, 728), (294, 566), (306, 566), (324, 728)], fill="white", sw=3.0))  # Mooring mast!

    # Signature Cruciform Tail Stabilizer Fins (top, bottom, left/side)
    s.append(poly([(104, 286), (176, 196), (214, 276)], fill="white", sw=3.6))
    s.append(poly([(104, 424), (176, 514), (214, 434)], fill="white", sw=3.6))

    # MONUMENTAL RIGID-FRAME CIGAR ZEPPELIN HULL with Longitudinal Girders & Rib Frames!
    s.append(oval(312, 356, 226, 114, fill="white", sw=4.6))
    # Curved longitudinal duralumin geodesic frame lines along hull!
    s.extend(open_curve([(92, 356), (312, 294), (532, 356)], sw=2.4))
    s.extend(open_curve([(92, 356), (312, 418), (532, 356)], sw=2.4))
    s.append(line(86, 356, 538, 356, sw=2.6))
    # Vertical structural ring frames
    for rx, ry in ((164, 86), (236, 106), (312, 114), (388, 106), (460, 86)):
        s.append(line(rx, 356 - ry, rx, 356 + ry, sw=2.2))

    # Underslung Glass Panoramic Control & Passenger Gondola Car + Side Engine Pods!
    s.append(smooth_poly([
        (294, 466), (414, 466), (424, 514), (304, 514)
    ], fill="white", sw=3.8))
    for wx in (314, 348, 382):
        s.append(rrect(wx, 478, 24, 22, 4, fill="white", sw=2.4))
    # Two streamlined side engine nacelles with spinning propellers!
    for ex, ey in ((214, 444), (354, 444)):
        s.append(oval(ex, ey, 26, 12, fill="white", sw=3.0))
        s.append(line(ex - 28, ey - 18, ex - 28, ey + 18, sw=2.8))
    return s


def draw_72_super_jumbo_747():
    """72. Double-Deck Super Jumbo Jet — iconic humped-deck 747 four-engine jet banking through clouds."""
    s = []
    eng_frame(s, 1)

    cloud_scroll(s, 122, 174, 0.95, sw=2.6)
    cloud_scroll(s, 468, 626, 1.05, sw=2.6)

    # Far-Side Swept Wing + High Swept Tail Fin Rising Behind Fuselage
    s.append(poly([(104, 376), (62, 198), (126, 198), (196, 376)], fill="white", sw=4.0))
    s.append(poly([(256, 376), (336, 236), (396, 246), (356, 376)], fill="white", sw=3.4))

    # Signature HUMPED UPPER-DECK 747 SUPER JUMBO FUSELAGE!
    s.append(smooth_poly([
        (76, 404), (326, 366), (366, 326), (464, 326), (538, 412),
        (518, 456), (92, 456)
    ], fill="white", sw=4.4))
    # Upper-deck cockpit glass + upper cabin portholes!
    s.append(poly([(446, 344), (492, 368), (474, 386), (446, 386)], fill="white", sw=3.0))
    for wx in (368, 396, 424):
        s.append(rrect(wx, 348, 16, 18, 4, fill="white", sw=2.2))
    # Main-deck long passenger window row
    for wx in range(134, 488, 28):
        s.append(rrect(wx, 404, 16, 20, 4, fill="white", sw=2.2))

    # Near-Side Massive Swept Delta Wing + TWO UNDERSLUNG HIGH-BYPASS TURBOFAN ENGINES!
    s.append(poly([(236, 434), (376, 434), (246, 616), (176, 604)], fill="white", sw=4.2))
    for ex, ey, er in ((324, 514, 24), (256, 566, 22)):
        s.append(rrect(ex - 26, ey - er * 0.7, 56, er * 1.4, 12, fill="white", sw=3.6))
        s.append(oval(ex + 28, ey, 12, er * 0.7, fill="white", sw=3.0))
    return s


def draw_73_tiltrotor_osprey_aircraft():
    """73. Tiltrotor VTOL Osprey Aircraft — head-on twin wingtip giant proprotors & H-tail."""
    s = []
    eng_frame(s, 2)

    # Sweeping High-Mounted Straight Wing Spanning Full Width (y=268..318)!
    s.append(rrect(94, 276, 412, 44, 8, fill="white", sw=4.2))

    # Signature TWIN ROTATING WINGTIP ENGINE NACELLES WITH GIANT 3-BLADE PROPROTORS!
    for side in (-1, 1):
        nx = 300 + side * 172
        # Massive cylindrical tilting engine pod
        s.append(rrect(nx - 24, 246, 48, 118, 14, fill="white", sw=4.0))
        s.append(oval(nx, 246, 24, 14, fill="white", sw=3.4))
        # Spinning giant 3-blade tiltrotor disc overhead!
        s.append(oval(nx, 204, 78, 20, fill="none", sw=2.4))
        s.append(line(nx, 244, nx, 204, sw=3.8))
        for k in range(3):
            a = math.radians(k * 120 + (20 if side > 0 else -20))
            s.append(ribbon([(nx, 204), (nx + math.cos(a) * 74, 204 + math.sin(a) * 24)], [9, 4], fill="white", sw=2.6))

    # Twin H-Shaped Vertical Tail Fins Rising Behind High Wing
    for tx in (204, 396):
        s.append(poly([(tx - 12, 276), (tx - 6, 178), (tx + 12, 178), (tx + 18, 276)], fill="white", sw=3.4))

    # Muscular Boxy Front-View Osprey Fuselage, Armored Cockpit & Wide Landing Sponsons!
    s.append(smooth_poly([
        (224, 344), (256, 286), (344, 286), (376, 344),
        (396, 488), (366, 548), (234, 548), (204, 488)
    ], fill="white", sw=4.4))
    # Angular wrap-around helicopter-style cockpit windshields
    s.append(poly([(236, 366), (294, 344), (294, 412), (224, 412)], fill="white", sw=3.2))
    s.append(poly([(364, 366), (306, 344), (306, 412), (376, 412)], fill="white", sw=3.2))
    # Nose weather radar dome + refueling probe + twin stubby wheeled landing sponsons!
    s.append(oval(300, 474, 42, 34, fill="white", sw=3.4))
    for lx in (214, 386):
        s.append(rrect(lx - 18, 548, 36, 62, 6, fill="white", sw=3.4))
        s.append(oval(lx, 624, 18, 24, fill="white", sw=3.4))
    # Ground runway horizon
    s.append(line(48, 654, 552, 654, sw=3.2))
    return s


def draw_74_vintage_clipper_flying_boat():
    """74. Vintage Clipper Flying Boat — transatlantic four-propeller seaplane skimming harbor water."""
    s = []
    eng_frame(s, 3)

    # Ocean Harbor Waves & Sparkling Wake Spray Under Stepped Seaplane Boat Hull!
    for wy in (574, 626, 682):
        s.extend(open_curve([(48, wy), (156, wy - 16), (266, wy + 14), (386, wy - 16), (552, wy)], sw=3.0))

    # High-Mounted Swept Seaplane Wing + Four Radial Piston Propellers + Wingtip Floats!
    s.append(poly([(164, 314), (446, 266), (484, 304), (196, 356)], fill="white", sw=4.0))
    for px, py in ((236, 314), (304, 300), (374, 286), (434, 274)):
        s.append(rrect(px - 14, py - 14, 28, 32, 8, fill="white", sw=3.2))
        s.append(oval(px, py + 4, 8, 36, fill="none", sw=2.4))  # Spinning propeller arc!

    # Sweeping Tail Fin + High Horizontal Stabilizer
    s.append(poly([(104, 412), (68, 256), (134, 268), (176, 412)], fill="white", sw=3.8))
    s.append(rrect(62, 304, 96, 18, 6, fill="white", sw=3.2))

    # Iconic Deep Stepped Boat-Hull Seaplane Fuselage + Wide Side Sea-Wing Sponson Float!
    s.append(smooth_poly([
        (92, 412), (246, 356), (446, 366), (528, 434), (474, 554), (274, 554), (254, 514), (92, 476)
    ], fill="white", sw=4.4))
    # Cockpit brow windows + circular transatlantic cabin portholes
    s.append(poly([(414, 378), (474, 404), (456, 434), (414, 434)], fill="white", sw=3.0))
    for wx in (224, 274, 324, 374):
        s.append(oval(wx, 434, 14, 14, fill="white", sw=2.6))
    # Signature stubby lower sea-wing sponson stabilizer float hugging water!
    s.append(smooth_poly([(276, 488), (376, 488), (344, 544), (246, 544)], fill="white", sw=3.6))
    return s


def draw_75_supersonic_delta_concorde():
    """75. Supersonic Delta-Wing Concorde — dramatic top-down planform view of ogival delta jet."""
    s = []
    eng_frame(s, 0)

    # Dramatic High-Altitude Sonic-Boom Shockwave Mach Cone Lines Behind Jet!
    s.append(line(300, 68, 52, 654, sw=2.4))
    s.append(line(300, 68, 548, 654, sw=2.4))
    s.append(line(300, 126, 52, 712, sw=1.8))
    s.append(line(300, 126, 548, 712, sw=1.8))

    # Signature Sweeping S-Curved OGIVAL DELTA WINGS (top-down symmetrical planform!)
    s.append(smooth_poly([
        (300, 68),
        (322, 166), (334, 286), (424, 456), (534, 594), (512, 636),
        (344, 616), (324, 686), (300, 728), (276, 686), (256, 616),
        (88, 636), (66, 594), (176, 456), (266, 286), (278, 166)
    ], fill="white", sw=4.4))

    # Slender Pencil-Thin Supersonic Fuselage Spine & Needle Nose Cone!
    s.append(smooth_poly([
        (300, 68), (326, 186), (326, 646), (300, 728), (274, 646), (274, 186)
    ], fill="white", sw=3.8))
    # Cockpit visor V-window + structural wing elevon control flaps
    s.append(poly([(284, 186), (300, 152), (316, 186), (300, 174)], fill="white", sw=2.8))
    for side in (-1, 1):
        # Twin underwing rectangular Olympus afterburner engine exhaust pods!
        s.append(rrect(300 + side * 88 - 22, 588, 44, 56, 4, fill="white", sw=3.4))
        s.append(line(300 + side * 88, 588, 300 + side * 88, 644, sw=2.6))
        # Structural wing panel lines & trailing elevons
        s.append(line(300 + side * 26, 466, 300 + side * 196, 608, sw=2.4))
        s.append(line(300 + side * 34, 576, 300 + side * 212, 616, sw=2.6))
        # Afterburner mach diamond exhaust flames!
        flame_plume(s, 300 + side * 88, 644, 300 + side * 88, 718, width=16, sw=2.6)
    return s


PART_2A_ITEMS = [
    ("Lattice Boom Crawler Crane", "Mega Construction & Mining", draw_51_lattice_boom_crawler_crane),
    ("Giant Bucket-Wheel Excavator", "Mega Construction & Mining", draw_52_bucket_wheel_excavator),
    ("Tunnel Boring Shield Machine", "Mega Construction & Mining", draw_53_tunnel_boring_shield_machine),
    ("Ultra-Class Mining Haul Truck", "Mega Construction & Mining", draw_54_ultra_class_mining_haul_truck),
    ("Articulated Concrete Pump Boom", "Mega Construction & Mining", draw_55_articulated_concrete_pump_boom),
    ("Skyscraper Hammerhead Tower Crane", "Mega Construction & Mining", draw_56_skyscraper_hammerhead_tower_crane),
    ("Hydraulic Pile-Driver Rig", "Mega Construction & Mining", draw_57_hydraulic_pile_driver_rig),
    ("Six-Wheel Articulated Road Grader", "Mega Construction & Mining", draw_58_six_wheel_road_grader),
    ("Walking Dragline Mining Excavator", "Mega Construction & Mining", draw_59_walking_dragline_excavator),
    ("Heavy Ripper Quarry Bulldozer", "Mega Construction & Mining", draw_60_heavy_ripper_quarry_bulldozer),
    ("Four-Funnel Grand Ocean Liner", "Grand Ocean Liners & Vessels", draw_61_four_funnel_ocean_liner),
    ("Nuclear Arctic Icebreaker Ship", "Grand Ocean Liners & Vessels", draw_62_nuclear_arctic_icebreaker),
    ("Mega Container Cargo Vessel", "Grand Ocean Liners & Vessels", draw_63_mega_container_cargo_vessel),
    ("Deep-Sea Research Bathyscaphe", "Grand Ocean Liners & Vessels", draw_64_deep_sea_bathyscaphe),
    ("Naval Aircraft Carrier Deck", "Grand Ocean Liners & Vessels", draw_65_naval_aircraft_carrier),
    ("Three-Masted Tall Clipper Ship", "Grand Ocean Liners & Vessels", draw_66_three_masted_tall_clipper),
    ("Harbor Escort Tugboat", "Grand Ocean Liners & Vessels", draw_67_harbor_escort_tugboat),
    ("Offshore Platform Supply Vessel", "Grand Ocean Liners & Vessels", draw_68_offshore_supply_vessel),
    ("Skimming Hydrofoil Passenger Ferry", "Grand Ocean Liners & Vessels", draw_69_skimming_hydrofoil_ferry),
    ("Floating Drydock & Ship Hull", "Grand Ocean Liners & Vessels", draw_70_floating_drydock_ship),
    ("Rigid-Frame Zeppelin Airship", "Heavy Aviation & Rotorcraft", draw_71_rigid_zeppelin_airship),
    ("Double-Deck Super Jumbo Jet", "Heavy Aviation & Rotorcraft", draw_72_super_jumbo_747),
    ("Tiltrotor VTOL Osprey Aircraft", "Heavy Aviation & Rotorcraft", draw_73_tiltrotor_osprey_aircraft),
    ("Vintage Clipper Flying Boat", "Heavy Aviation & Rotorcraft", draw_74_vintage_clipper_flying_boat),
    ("Supersonic Delta-Wing Concorde", "Heavy Aviation & Rotorcraft", draw_75_supersonic_delta_concorde),
]
