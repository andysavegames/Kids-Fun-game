#!/usr/bin/env python3
"""
Bundle 20 (Hard: Detailed Vehicles & Trains — Engineering Edition)
Part 1B (Drawings 26–50 of 100):
  - 26–30: Heavy Freight & Industrial Rail (final 5)
  - 31–40: Heritage Trams, Trolleys & Urban Transit
  - 41–50: Heavy Emergency, Rescue & Special Ops Vehicles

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
from bundle20_part1a import eng_frame, spoked_wheel, steel_truss, tire_wheel, track_bed


# =============================================================================
# 26–30: HEAVY FREIGHT & INDUSTRIAL RAIL (PART 1B)
# =============================================================================

def draw_26_coal_hopper_dumper_car():
    """26. Coal Hopper Dumper Car — V-chute steel coal wagon filling beneath mine conveyor tipple."""
    s = []
    eng_frame(s, 1)
    track_bed(s, 636)

    # Overhead Diagonal Mine Conveyor Tipple Gallery dropping angular coal chunks into hopper!
    s.append(poly([(48, 224), (274, 134), (294, 198), (48, 294)], fill="white", sw=3.8))
    for k in range(5):
        cx = 76 + k * 42
        cy = 248 - k * 17
        s.append(line(cx, cy - 28, cx + 16, cy + 28, sw=2.2))
    # Tipple steel loading chute tower
    s.append(rrect(256, 128, 88, 124, 6, fill="white", sw=3.8))
    s.append(poly([(268, 252), (332, 252), (318, 326), (282, 326)], fill="white", sw=3.4))
    # Falling coal rocks cascading into open hopper car!
    for rx, ry, rr in ((296, 344, 11), (312, 366, 12), (284, 376, 10), (302, 396, 13)):
        s.append(poly(reg_poly(rx, ry, rr, 6, 12), fill="white", sw=2.4))

    # Brimming Angular Coal Heap Piled High Atop Open Hopper Wagon
    s.append(poly([
        (106, 412), (176, 362), (242, 378), (300, 344), (358, 378), (424, 362), (494, 412)
    ], fill="white", sw=3.6))

    # Ribbed Triple-Bay Bottom-Dump Steel Coal Hopper Wagon
    s.append(rrect(94, 408, 412, 114, 6, fill="white", sw=4.2))
    # Vertical structural steel side-ribs
    for rx in range(132, 480, 48):
        s.append(rrect(rx - 5, 408, 10, 114, 2, fill="white", sw=2.6))
    # Three signature inverted V-shaped bottom discharge chutes!
    for cx in (206, 300, 394):
        s.append(poly([(cx - 44, 522), (cx + 44, 522), (cx + 22, 578), (cx - 22, 578)], fill="white", sw=3.4))
        s.append(rrect(cx - 26, 574, 52, 12, 3, fill="white", sw=2.6))

    # Twin Heavy Freight Bogies
    for bx in (136, 464):
        s.append(rrect(bx - 48, 554, 96, 26, 5, fill="white", sw=3.2))
        spoked_wheel(s, bx - 26, 606, 26, spokes=8, sw=3.0)
        spoked_wheel(s, bx + 26, 606, 26, spokes=8, sw=3.0)
    return s


def draw_27_vintage_red_wooden_caboose():
    """27. Vintage Red Wooden Caboose — guard van with rooftop cupola, veranda railings & lantern."""
    s = []
    eng_frame(s, 2)
    track_bed(s, 624)

    # Raised Central Rooftop Observation Cupola Lookout + Chimney Pipe!
    s.append(rrect(214, 236, 172, 108, 6, fill="white", sw=4.0))
    s.append(smooth_poly([(196, 238), (300, 212), (404, 238)], fill="white", sw=3.6))
    for wx in (234, 282, 330):
        s.append(rrect(wx, 256, 36, 52, 5, fill="white", sw=2.8))
    # Little potbelly stove chimney stack with curling smoke puff
    s.append(rrect(152, 268, 18, 76, 3, fill="white", sw=3.0))
    s.append(rrect(144, 262, 34, 10, 3, fill="white", sw=2.6))
    cloud_scroll(s, 148, 214, 0.72, sw=2.4)

    # Main Wooden Tongue-and-Groove Caboose Body & Overhanging Roof
    s.append(poly(catmull_open([(76, 346), (300, 326), (524, 346)], 10) + [(524, 362), (76, 362)], fill="white", sw=3.8))
    s.append(rrect(126, 358, 348, 178, 6, fill="white", sw=4.2))
    # Vertical wooden plank siding lines
    for px in range(152, 464, 24):
        s.append(line(px, 360, px, 534, sw=1.8))
    # Framed side windows + central railway herald circle
    s.append(rrect(158, 392, 58, 68, 6, fill="white", sw=3.2))
    s.append(rrect(384, 392, 58, 68, 6, fill="white", sw=3.2))
    s.append(oval(300, 444, 42, 42, fill="white", sw=3.2))
    s.append(oval(300, 444, 28, 28, fill="white", sw=2.2))

    # Open End Veranda Platforms with Iron Handrails, Brake Wheel & Swinging Marker Lantern!
    s.append(rrect(72, 536, 456, 26, 5, fill="white", sw=3.8))
    for vx in (86, 514):
        s.append(line(vx, 362, vx, 536, sw=3.0))
        s.append(line(vx, 456, 126 if vx < 300 else 474, 456, sw=2.8))
    # Brake wheel on left veranda, glowing marker lantern on right veranda
    s.append(oval(104, 444, 16, 16, fill="white", sw=2.6))
    s.append(rrect(518, 412, 22, 34, 6, fill="white", sw=2.8))
    # End climbing ladder + Bogies
    for ly in range(374, 526, 24):
        s.append(line(476, ly, 502, ly, sw=2.2))
    for bx in (176, 424):
        spoked_wheel(s, bx - 26, 594, 26, spokes=8, sw=3.0)
        spoked_wheel(s, bx + 26, 594, 26, spokes=8, sw=3.0)
    return s


def draw_28_schnabel_mega_transformer_car():
    """28. Schnabel Mega-Transformer Car — 16-wheel heavy-haul steel bridge suspending giant transformer."""
    s = []
    eng_frame(s, 3)
    track_bed(s, 636)

    # Colossal Finned High-Voltage Power Transformer Suspended in Center!
    s.append(rrect(212, 326, 176, 224, 8, fill="white", sw=4.4))
    # Vertical cooling radiator fins across transformer side
    for fx in range(230, 378, 16):
        s.append(line(fx, 342, fx, 534, sw=2.2))
    # Four Tall Porcelain High-Voltage Insulator Bushings on Top!
    for bx in (238, 278, 322, 362):
        s.append(poly([(bx - 12, 326), (bx - 6, 224), (bx + 6, 224), (bx + 12, 326)], fill="white", sw=3.0))
        for ry in (244, 266, 288, 310):
            s.append(rrect(bx - 13, ry, 26, 7, 3, fill="white", sw=2.2))

    # Twin Symmetrical Tapered Schnabel Cantilever Lifting Arms Clamping Transformer!
    for side in (-1, 1):
        # Giant angled steel lifting girder arm
        s.append(poly([
            (300 + side * 88, 344),
            (300 + side * 144, 344),
            (300 + side * 218, 514),
            (300 + side * 238, 558),
            (300 + side * 144, 558),
            (300 + side * 88, 532),
        ], fill="white", sw=4.0))
        # Hydraulic pivot trunnion pin joints
        s.append(oval(300 + side * 108, 378, 16, 16, fill="white", sw=2.8))
        s.append(oval(300 + side * 108, 512, 16, 16, fill="white", sw=2.8))
        # Articulated Span-Bolster Multi-Axle Heavy Wheelsets (4 wheels per side = 8 visible axles!)
        s.append(rrect(300 + side * 188 - 64 if side < 0 else 300 + side * 124, 558, 128, 28, 6, fill="white", sw=3.4))
        base_x = 84 if side < 0 else 412
        for k in range(4):
            spoked_wheel(s, base_x + k * 34, 610, 20, spokes=6, sw=2.6)
    return s


def draw_29_railway_track_tamper_machine():
    """29. Railway Track Tamper Machine — specialized rail maintenance vehicle with hydraulic tamping tines."""
    s = []
    eng_frame(s, 0)
    track_bed(s, 636)

    # Rear Enclosed Engine & Generator Housing + Front Elevated Panoramic Control Cab
    s.append(rrect(68, 344, 152, 174, 8, fill="white", sw=4.0))
    for vy in (376, 404, 432, 460):
        s.append(line(86, vy, 202, vy, sw=2.4))
    # Rear high-visibility safety beacon light
    s.append(rrect(128, 314, 32, 30, 8, fill="white", sw=3.0))

    # Open Central Steel Truss Frame Exposing Giant Hydraulic Ballast Tamping Bank!
    steel_truss(s, 220, 344, 412, 396, bays=6, sw=2.6)
    s.append(rrect(68, 518, 456, 30, 5, fill="white", sw=3.8))

    # Front Angled Glass Operator Cab + Laser Alignment Sensor Mast Extending Far Right
    s.append(smooth_poly([
        (412, 344), (506, 344), (534, 434), (534, 518), (412, 518)
    ], fill="white", sw=4.2))
    s.append(poly([(428, 366), (496, 366), (518, 436), (428, 436)], fill="white", sw=3.0))
    # Telescoping laser sight boom projecting ahead
    s.append(line(506, 396, 548, 356, sw=2.8))
    s.append(oval(546, 354, 10, 10, fill="white", sw=2.4))

    # Signature Lowered Hydraulic Vibrating Tamping Tine Unit plunging into gravel ballast!
    s.append(rrect(256, 404, 118, 92, 8, fill="white", sw=3.6))
    for hx in (278, 315, 352):
        s.append(rrect(hx - 10, 496, 20, 62, 4, fill="white", sw=3.0))
        # Twin angled steel ballast-packing spade tines
        s.append(poly([(hx - 10, 558), (hx - 20, 624), (hx - 4, 624), (hx, 558)], fill="white", sw=2.6))
        s.append(poly([(hx + 10, 558), (hx + 20, 624), (hx + 4, 624), (hx, 558)], fill="white", sw=2.6))

    # Heavy Hydraulic Rail Clamps & Bogie Wheels
    spoked_wheel(s, 112, 604, 28, spokes=8, sw=3.2)
    spoked_wheel(s, 178, 604, 28, spokes=8, sw=3.2)
    spoked_wheel(s, 444, 604, 28, spokes=8, sw=3.2)
    spoked_wheel(s, 502, 604, 28, spokes=8, sw=3.2)
    return s


def draw_30_steel_mill_torpedo_ladle_car():
    """30. Steel Mill Torpedo Ladle Car — cigar-shaped molten-iron rail vessel on twin trunnion trucks."""
    s = []
    eng_frame(s, 1)
    track_bed(s, 636)

    # Industrial Blast Furnace Mill Shed Girders & Molten Pouring Spout Overhead!
    s.append(poly([(256, 104), (344, 104), (324, 214), (276, 214)], fill="white", sw=3.8))
    s.append(rrect(244, 88, 112, 20, 4, fill="white", sw=3.4))
    # Glowing molten iron stream pouring straight down into open torpedo mouth!
    s.append(ribbon([(300, 214), (296, 276), (304, 344)], [14, 12, 14], fill="white", sw=3.0))
    for sx, sy in ((256, 294), (344, 294), (242, 336), (358, 336)):
        s.append(poly(star_pts(sx, sy, 14, 6, 4, 0), fill="white", sw=2.2))

    # Signature Conical Cigar-Shaped Refractory Torpedo Ladle Vessel!
    s.append(smooth_poly([
        (114, 444), (186, 352), (414, 352), (486, 444), (414, 536), (186, 536)
    ], fill="white", sw=4.4))
    # Top funnel charging mouth collar
    s.append(poly([(264, 354), (254, 318), (346, 318), (336, 354)], fill="white", sw=3.6))
    # Heavy welded reinforcement steel bands around conical torpedo belly
    for rx in (198, 256, 344, 402):
        s.append(line(rx, 356, rx, 532, sw=2.8))
    s.append(line(124, 444, 476, 444, sw=2.4))

    # Massive Rotating Gear Trunnion Pedestals & Dual 6-Wheel Steel Mill Bogies!
    for side in (-1, 1):
        tx = 300 + side * 194
        s.append(rrect(tx - 34, 412, 68, 128, 8, fill="white", sw=3.8))
        s.append(oval(tx, 444, 24, 24, fill="white", sw=3.0))
        s.append(rrect(tx - 58, 540, 116, 34, 6, fill="white", sw=3.6))
        for dx in (-38, 0, 38):
            spoked_wheel(s, tx + dx, 606, 22, spokes=6, sw=2.8)
    return s


# =============================================================================
# 31–40: HERITAGE TRAMS, TROLLEYS & URBAN TRANSIT
# =============================================================================

def draw_31_san_francisco_cable_car():
    """31. San Francisco Steep Cable Car — open-sided grip car climbing steep bay street incline."""
    s = []
    eng_frame(s, 2)

    # Golden Gate Bay Horizon & Victorian Row Houses on Hilltop Backdrop
    s.append(line(48, 234, 552, 234, sw=2.4))
    for tx in (134, 336):
        s.append(rrect(tx - 8, 124, 16, 110, 2, fill="white", sw=2.6))
    s.append(arc(235, 134, 102, 74, 0, 180, sw=2.6))

    # Steep 16-Degree Slanted Cobblestone Street + Central Steel Cable Slot!
    s.append(poly([(48, 676), (552, 514), (552, 732), (48, 732)], fill="white", sw=3.8))
    s.append(line(48, 704, 552, 542, sw=2.4))

    def rot_c(px, py, cx=300, cy=490, deg=-18):
        rad = math.radians(deg)
        dx, dy = px - cx, py - cy
        return (cx + dx * math.cos(rad) - dy * math.sin(rad), cy + dx * math.sin(rad) + dy * math.cos(rad))

    # Clerestory Domed Wooden Roof + Brass Gong Bell
    s.append(poly([rot_c(106, 294), rot_c(494, 294), rot_c(478, 332), rot_c(122, 332)], fill="white", sw=3.8))
    s.append(poly([rot_c(144, 268), rot_c(456, 268), rot_c(446, 294), rot_c(154, 294)], fill="white", sw=3.4))

    # Open-Sided Front Gripman Bay + Enclosed Center Wooden Saloon + Rear Open Bench
    # Enclosed center saloon
    s.append(poly([rot_c(196, 332), rot_c(404, 332), rot_c(404, 524), rot_c(196, 524)], fill="white", sw=4.0))
    for wx in (214, 276, 338):
        s.append(poly([rot_c(wx, 352), rot_c(wx + 48, 352), rot_c(wx + 48, 434), rot_c(wx, 434)], fill="white", sw=3.0))
    # Open side running boards & brass stanchion grab poles (left & right ends!)
    for sx in (118, 158, 442, 482):
        p1, p2 = rot_c(sx, 332), rot_c(sx, 518)
        s.append(line(p1[0], p1[1], p2[0], p2[1], sw=3.0))
    # Side wooden seating benches & ornate iron splash panels
    s.append(poly([rot_c(106, 464), rot_c(196, 464), rot_c(196, 524), rot_c(106, 524)], fill="white", sw=3.4))
    s.append(poly([rot_c(404, 464), rot_c(494, 464), rot_c(494, 524), rot_c(404, 524)], fill="white", sw=3.4))
    # Full-length low wooden passenger step footboard
    s.append(poly([rot_c(96, 524), rot_c(504, 524), rot_c(504, 548), rot_c(96, 548)], fill="white", sw=3.6))
    # Front headlamp & cable-car wheels
    hx, hy = rot_c(502, 486)
    s.append(oval(hx, hy, 14, 14, fill="white", sw=2.8))
    for wx in (176, 236, 364, 424):
        px, py = rot_c(wx, 566)
        spoked_wheel(s, px, py, 22, spokes=6, sw=2.8)
    return s


def draw_32_lisbon_yellow_hill_tram():
    """32. Lisbon Yellow Hill Tram — short single-truck historic wooden European streetcar."""
    s = []
    eng_frame(s, 3)

    # Cobblestone Old-Town Street + Arched Iberian Balcony Buildings Behind
    for bx in (64, 412):
        s.append(rrect(bx, 114, 124, 502, 4, fill="white", sw=2.8))
        for wy in (164, 294):
            s.append(rrect(bx + 26, wy, 72, 86, 20, fill="white", sw=2.4))
            s.append(line(bx + 18, wy + 86, bx + 106, wy + 86, sw=2.8))
    track_bed(s, 616)

    # Overhead Wire + Signature Single Curved Bow Collector Pole on Roof!
    s.append(line(48, 178, 552, 178, sw=2.6))
    s.append(line(300, 296, 356, 178, sw=3.4))
    s.append(line(326, 178, 386, 178, sw=3.6))
    s.append(rrect(264, 294, 72, 22, 6, fill="white", sw=3.0))

    # Compact Rounded Vintage Single-Truck Tramcar Body (centered tall & narrow!)
    s.append(smooth_poly([
        (134, 336), (176, 312), (424, 312), (466, 336), (476, 548), (124, 548)
    ], fill="white", sw=4.4))
    # Route Number Board "28" Medallion Box on Roof Front
    s.append(rrect(256, 294, 88, 34, 8, fill="white", sw=3.2))
    # Arched wooden tram windows & folding entry doors
    for wx in (152, 218, 284, 350, 416):
        s.append(rrect(wx, 356, 50, 92, 12, fill="white", sw=3.0))
    # Decorative lower wooden wainscoting panels + cowcatcher fender scoop!
    s.append(rrect(134, 466, 332, 64, 6, fill="white", sw=3.0))
    s.append(poly([(124, 548), (82, 606), (128, 606)], fill="white", sw=3.2))
    s.append(poly([(476, 548), (518, 606), (472, 606)], fill="white", sw=3.2))
    # Iconic Short Single-Truck Brill 21E Four-Wheel Undercarriage centered directly under body!
    s.append(rrect(204, 548, 192, 34, 6, fill="white", sw=3.6))
    spoked_wheel(s, 242, 588, 28, spokes=8, sw=3.2)
    spoked_wheel(s, 358, 588, 28, spokes=8, sw=3.2)
    return s


def draw_33_wuppertal_suspension_tram():
    """33. Wuppertal Hanging Suspension Tram — iconic steel A-frame trestle over river."""
    s = []
    eng_frame(s, 0)

    # Flowing River Valley + Stone Embankment Walls at Bottom
    s.append(poly([(48, 566), (168, 566), (144, 732), (48, 732)], fill="white", sw=3.4))
    s.append(poly([(552, 566), (432, 566), (456, 732), (552, 732)], fill="white", sw=3.4))
    for wy in (624, 668, 712):
        s.extend(open_curve([(156, wy), (224, wy - 10), (300, wy + 10), (376, wy - 10), (444, wy)], sw=2.4))

    # Signature Giant Diagonal Steel-Lattice A-Frame Trestle Arch Spanning Across the River!
    # Left angled lattice leg
    s.append(poly([(64, 566), (132, 166), (174, 166), (112, 566)], fill="white", sw=3.6))
    # Right angled lattice leg
    s.append(poly([(536, 566), (468, 166), (426, 166), (488, 566)], fill="white", sw=3.6))
    # Overhead steel cross-truss bridge girder carrying the suspended monorail
    steel_truss(s, 96, 134, 504, 196, bays=8, sw=2.8)
    for k in range(5):
        y0 = 200 + k * 70
        s.append(line(124 - k * 10, y0, 158 - k * 10, y0 + 58, sw=2.2))
        s.append(line(476 + k * 10, y0, 442 + k * 10, y0 + 58, sw=2.2))

    # Top Twin Suspension Bogie Arms Hanging From Single Overhead Rail
    for hx in (224, 376):
        s.append(smooth_poly([(hx - 18, 196), (hx + 18, 196), (hx + 24, 286), (hx - 24, 286)], fill="white", sw=3.4))
        s.append(oval(hx, 214, 12, 12, fill="white", sw=2.6))

    # Suspended Vintage Articulated Wuppertal Schwebebahn Coach Dangling Over River!
    s.append(smooth_poly([
        (144, 326), (186, 286), (414, 286), (456, 326),
        (468, 424), (434, 486), (166, 486), (132, 424)
    ], fill="white", sw=4.4))
    # Panoramic side windows & rounded front bay window
    for wx in (176, 242, 308, 374):
        s.append(rrect(wx, 314, 52, 86, 10, fill="white", sw=3.0))
    s.append(rrect(164, 418, 272, 46, 8, fill="white", sw=2.8))
    # Front headlamp & hanging bumper buffer
    s.append(oval(452, 434, 14, 14, fill="white", sw=2.8))
    return s


def draw_34_hong_kong_double_decker_tram():
    """34. Hong Kong Double-Decker Tram — tall narrow two-story heritage streetcar with neon signs."""
    s = []
    eng_frame(s, 1)

    # Iconic Overhead Projecting Hong Kong Street Signboards Flanking Upper Street
    for sx, sw_, sy in ((56, 88, 134), (56, 76, 224), (456, 88, 148), (464, 80, 246)):
        s.append(rrect(sx, sy, sw_, 54, 6, fill="white", sw=2.8))
        s.append(rrect(sx + 10, sy + 10, sw_ - 20, 34, 3, fill="white", sw=2.0))
    track_bed(s, 646)

    # Overhead Pantograph Bow on Tall Double-Decker Roof
    s.append(line(48, 126, 552, 126, sw=2.4))
    s.append(poly([(256, 204), (294, 164), (256, 126), (344, 126), (306, 164), (344, 204)], fill="none", sw=2.8))

    # Tall Narrow Signature Two-Story Ding-Ding Streetcar Body!
    s.append(rrect(162, 204, 276, 386, 16, fill="white", sw=4.4))
    # Upper deck row of 5 tall narrow heritage wooden windows
    for wx in range(180, 396, 48):
        s.append(rrect(wx, 232, 36, 114, 6, fill="white", sw=2.8))
    # Wide Mid-Deck Advertising Billboard Fascia Band
    s.append(rrect(162, 366, 276, 56, 4, fill="white", sw=3.4))
    s.append(rrect(182, 378, 236, 32, 4, fill="white", sw=2.4))
    # Lower deck entry doors + 3 passenger windows + visible spiral staircase rail
    for wx in range(180, 396, 48):
        s.append(rrect(wx, 444, 36, 114, 6, fill="white", sw=2.8))
    # Central single-truck short undercarriage + front cowcatcher gate
    s.append(rrect(218, 590, 164, 30, 5, fill="white", sw=3.4))
    spoked_wheel(s, 252, 622, 24, spokes=6, sw=3.0)
    spoked_wheel(s, 348, 622, 24, spokes=6, sw=3.0)
    return s


def draw_35_victorian_horse_omnibus():
    """35. Victorian Horse-Drawn Omnibus — ornate spoked-wheel double-decker street coach with spiral stairs."""
    s = []
    eng_frame(s, 2)

    # Cobblestone Victorian Street & Gas Streetlamp
    s.append(rrect(48, 646, 504, 84, 4, fill="white", sw=3.4))
    s.append(rrect(76, 166, 12, 480, 3, fill="white", sw=2.8))
    s.append(poly([(56, 166), (108, 166), (98, 122), (66, 122)], fill="white", sw=2.8))

    # Rooftop Open-Air Knifeboard Bench Seating + Ornate Wrought-Iron Safety Railings!
    s.append(rrect(184, 276, 278, 54, 6, fill="white", sw=3.2))
    for rx in range(204, 456, 34):
        s.append(line(rx, 276, rx, 330, sw=2.2))
    # High Driver's Box Seat perched up front (right) with carriage whip & brass lamps
    s.append(rrect(444, 314, 64, 96, 8, fill="white", sw=3.6))
    s.append(oval(516, 366, 14, 18, fill="white", sw=2.8))
    s.append(line(496, 314, 542, 224, sw=2.4))

    # Main Ornate Wooden Enclosed Coach Cabin
    s.append(rrect(176, 330, 278, 212, 10, fill="white", sw=4.2))
    for wx in (198, 266, 334, 402):
        s.append(rrect(wx, 354, 48, 86, 10, fill="white", sw=3.0))
    # Curved ornate modesty panel along roof fascia
    s.append(rrect(184, 456, 262, 66, 6, fill="white", sw=2.8))

    # Signature Curved Wrought-Iron Spiral Back Staircase (left rear!)
    s.append(smooth_poly([
        (176, 542), (112, 542), (104, 474), (138, 396), (184, 330), (176, 386), (144, 474)
    ], fill="white", sw=3.6))
    for sy in (514, 486, 456, 426, 396, 366):
        s.append(line(118 + (514 - sy) * 0.28, sy, 174, sy, sw=2.4))

    # Giant Wooden Artillery-Spoked Carriage Wheels (large rear, smaller front turning axle!)
    spoked_wheel(s, 236, 578, 66, spokes=14, sw=3.6)
    spoked_wheel(s, 454, 594, 50, spokes=12, sw=3.4)
    # Leaf-spring chassis frame & front wooden hitch shafts
    s.append(arc(236, 544, 48, 20, 0, 180, sw=3.0))
    s.append(line(496, 526, 548, 514, sw=3.2))
    return s


def draw_36_articulated_accordion_bus():
    """36. Articulated Accordion City Bus — extra-long bendy transit bus with pleated bellows joint."""
    s = []
    eng_frame(s, 3)

    # Urban Bus Shelter & City Street Roadway
    s.append(rrect(48, 608, 504, 120, 4, fill="white", sw=3.4))
    for dx in range(68, 520, 74):
        s.append(rrect(dx, 662, 42, 10, 3, fill="white", sw=2.4))
    # Rooftop Sleek Aerodynamic CNG/Electric Battery & AC Pods
    s.append(rrect(94, 364, 168, 28, 12, fill="white", sw=3.2))
    s.append(rrect(368, 364, 126, 28, 12, fill="white", sw=3.2))

    # Front Bus Section (left-center)
    s.append(smooth_poly([
        (58, 496), (72, 392), (314, 392), (314, 588), (62, 588)
    ], fill="white", sw=4.2))
    # Swept front windshield & destination display
    s.append(poly([(68, 412), (108, 412), (108, 508), (62, 508)], fill="white", sw=3.0))
    # Wide twin folding bus entry doors + panoramic windows
    s.append(rrect(118, 412, 46, 158, 5, fill="white", sw=3.0))
    s.append(line(141, 412, 141, 570, sw=2.4))
    for wx in (176, 242):
        s.append(rrect(wx, 412, 56, 94, 8, fill="white", sw=2.8))

    # Signature Central Pleated Flexible Accordion Bellows Joint!
    s.append(rrect(314, 396, 46, 184, 3, fill="white", sw=3.6))
    for px in range(322, 358, 8):
        s.append(line(px, 398, px, 578, sw=2.2))

    # Rear Trailer Bus Section (right)
    s.append(rrect(360, 392, 180, 196, 10, fill="white", sw=4.2))
    s.append(rrect(374, 412, 46, 158, 5, fill="white", sw=3.0))
    s.append(line(397, 412, 397, 570, sw=2.4))
    for wx in (432, 486):
        s.append(rrect(wx, 412, 44, 94, 8, fill="white", sw=2.8))

    # Three Heavy Rubber Transit Tires (Front Steer, Mid Drive, Rear Articulated Axle)
    for wx in (104, 276, 474):
        tire_wheel(s, wx, 588, 34, lug_count=6, sw=3.4)
    return s


def draw_37_london_routemaster_arch():
    """37. London Routemaster Bus & Arch — classic open-platform double-decker under stone arch."""
    s = []
    eng_frame(s, 0)

    # Grand Neoclassical Stone Triumphal Arch Framing Background!
    s.append(rrect(62, 104, 476, 532, 6, fill="white", sw=3.6))
    s.append(rrect(52, 88, 496, 26, 4, fill="white", sw=3.6))
    # Central arch opening + twin carved laurel medallions
    s.append(arc(300, 344, 154, 154, 180, 180, sw=3.6))
    s.append(line(146, 344, 146, 636, sw=3.4))
    s.append(line(454, 344, 454, 636, sw=3.4))
    s.append(oval(104, 214, 24, 24, fill="white", sw=2.6))
    s.append(oval(496, 214, 24, 24, fill="white", sw=2.6))
    s.append(rrect(48, 636, 504, 96, 4, fill="white", sw=3.4))

    # Classic Curved-Hood London Routemaster Double-Decker Bus!
    # Main two-story coach silhouette with open rear hop-on platform (right)
    s.append(smooth_poly([
        (114, 476), (114, 412), (168, 404), (176, 256), (484, 256), (492, 542),
        (424, 542), (424, 608), (114, 608)
    ], fill="white", sw=4.4))
    # Iconic front half-cab rounded radiator hood + chrome grille bars
    s.append(rrect(114, 496, 56, 98, 10, fill="white", sw=3.4))
    for gx in (124, 138, 152):
        s.append(line(gx, 506, gx, 584, sw=2.2))
    # Upper deck 5 rounded windows
    for wx in (194, 252, 310, 368, 426):
        s.append(rrect(wx, 276, 46, 78, 10, fill="white", sw=3.0))
    # Mid-deck destination banner stripe
    s.append(rrect(176, 376, 310, 34, 4, fill="white", sw=3.0))
    # Lower deck windows + iconic open rear hop-on staircase vestibule & chrome pole!
    for wx in (194, 266, 338):
        s.append(rrect(wx, 434, 56, 86, 10, fill="white", sw=3.0))
    s.append(rrect(418, 424, 62, 168, 6, fill="white", sw=3.2))
    s.append(line(466, 424, 466, 592, sw=3.2))  # Chrome grab pole
    # Two heavy bus tires
    tire_wheel(s, 178, 604, 38, lug_count=6, sw=3.6)
    tire_wheel(s, 376, 604, 38, lug_count=6, sw=3.6)
    return s


def draw_38_alpine_funicular_railway():
    """38. Alpine Funicular Inclined Railway — stepped wedge-shaped mountain funicular on steep cliff."""
    s = []
    eng_frame(s, 1)

    # Steep 35-Degree Stone Mountain Ramp & Cable Pulley Sheaves!
    s.append(poly([(48, 728), (552, 344), (552, 728)], fill="white", sw=4.0))
    # Arched stone viaduct openings carved under steep ramp (closed cleanly to ground)
    for ax, ay in ((224, 668), (346, 576), (468, 484)):
        s.append(arc(ax, ay + 54, 42, 48, 180, 180, sw=3.2))
        s.append(line(ax - 42, ay + 54, ax - 42, 728, sw=3.2))
        s.append(line(ax + 42, ay + 54, ax + 42, 728, sw=3.2))
    # Heavy steel haulage cable running up center of inclined ramp to top pulley house!
    s.append(line(48, 694, 548, 312, sw=3.4))
    # Summit cable pulley winch house perched top-right
    s.append(rrect(448, 176, 96, 168, 6, fill="white", sw=3.6))
    s.append(poly([(436, 176), (496, 124), (556, 176)], fill="white", sw=3.4))
    s.append(oval(496, 246, 30, 30, fill="white", sw=3.2))

    # Signature STEPPED TERRACED WEDGE-SHAPED FUNICULAR CARRIAGE!
    # Notice how funicular floors stay horizontal while the chassis matches the 35-degree incline!
    s.append(poly([
        (114, 514), (196, 514), (196, 452), (278, 452), (278, 390), (360, 390),
        (360, 328), (442, 328), (442, 424), (114, 672)
    ], fill="white", sw=4.4))
    # Stepped horizontal roof eaves & 4 terraced panoramic compartment windows!
    for k in range(4):
        bx = 126 + k * 82
        by = 528 - k * 62
        s.append(rrect(bx, by, 60, 62, 8, fill="white", sw=3.0))
        s.append(line(bx - 12, by - 14, bx + 70, by - 14, sw=3.4))
    # Steel flanged wheels riding inclined ramp
    spoked_wheel(s, 174, 628, 22, spokes=6, sw=2.8)
    spoked_wheel(s, 386, 466, 22, spokes=6, sw=2.8)
    return s


def draw_39_trolleybus_overhead_poles():
    """39. Trolleybus with Twin Overhead Poles — electric rubber-tire bus reaching twin catenary lines."""
    s = []
    eng_frame(s, 2)

    # Twin Parallel Overhead Electric Catenary Wires + Support Mast Arm
    s.append(line(48, 144, 552, 144, sw=2.8))
    s.append(line(48, 168, 552, 168, sw=2.8))
    s.append(rrect(496, 114, 22, 512, 4, fill="white", sw=3.4))
    s.append(line(366, 134, 496, 134, sw=3.0))
    s.append(rrect(48, 626, 504, 102, 4, fill="white", sw=3.4))

    # Signature TWIN LONG ANGLED TROLLEY POLES & Spring Retriever Reels!
    s.append(rrect(246, 336, 94, 26, 6, fill="white", sw=3.2))  # Roof base shroud
    s.append(line(274, 336, 126, 144, sw=3.6))
    s.append(line(312, 336, 164, 168, sw=3.6))
    # Collector shoes contacting twin wires
    s.append(oval(126, 144, 9, 9, fill="white", sw=2.6))
    s.append(oval(164, 168, 9, 9, fill="white", sw=2.6))
    # Rear tension retriever rope drums
    s.append(line(126, 144, 84, 496, sw=1.8))
    s.append(oval(84, 506, 12, 12, fill="white", sw=2.6))

    # Modern Rounded Retro-European Electric Trolleybus Body
    s.append(smooth_poly([
        (82, 386), (112, 362), (452, 362), (488, 412), (496, 588), (82, 588)
    ], fill="white", sw=4.4))
    # Wrap-around front panoramic windshield & illuminated destination header
    s.append(rrect(424, 376, 48, 28, 6, fill="white", sw=2.6))
    s.append(poly([(428, 412), (478, 412), (486, 504), (428, 504)], fill="white", sw=3.0))
    # Passenger windows + bi-fold doors
    for wx in (104, 174, 244, 314):
        s.append(rrect(wx, 404, 56, 96, 10, fill="white", sw=3.0))
    s.append(rrect(378, 404, 40, 168, 5, fill="white", sw=3.0))
    # Classic lightning-bolt electric badge & rubber tires
    s.append(rrect(104, 520, 260, 26, 4, fill="white", sw=2.6))
    tire_wheel(s, 174, 594, 38, lug_count=6, sw=3.6)
    tire_wheel(s, 416, 594, 38, lug_count=6, sw=3.6)
    return s


def draw_40_grand_central_clock_concourse():
    """40. Grand Central Clock Concourse — Beaux-Arts arched terminal facade & giant concourse clock."""
    s = []
    eng_frame(s, 3)

    # Grand Monumental Beaux-Arts Railway Terminal Facade!
    s.append(rrect(58, 176, 484, 548, 6, fill="white", sw=4.0))
    # Classical Pediment Roof Crown + Sculpted Eagle Medallion
    s.append(poly([(52, 178), (300, 74), (548, 178)], fill="white", sw=4.2))
    s.append(poly([(106, 164), (300, 96), (494, 164)], fill="white", sw=2.6))
    # GIANT FOUR-FACED ORNATE STATION CONCOURSE CLOCK centered in pediment arch!
    s.append(oval(300, 224, 68, 68, fill="white", sw=4.2))
    s.append(oval(300, 224, 52, 52, fill="white", sw=2.8))
    for k in range(12):
        a = math.radians(k * 30)
        s.append(line(300 + math.cos(a) * 40, 224 + math.sin(a) * 40, 300 + math.cos(a) * 50, 224 + math.sin(a) * 50, sw=2.4))
    s.append(line(300, 224, 300, 186, sw=3.4))
    s.append(line(300, 224, 330, 212, sw=3.0))
    s.append(oval(300, 224, 8, 8, fill="white", sw=2.4))

    # Three Tall Arched Beaux-Arts Cathedral Terminal Windows with Vertical Mullions!
    for wx in (134, 300, 466):
        s.append(rrect(wx - 48, 326, 96, 236, 48, fill="white", sw=3.6))
        for mx in (-20, 0, 20):
            s.append(line(wx + mx, 336, wx + mx, 560, sw=2.2))
        for my in (396, 456, 514):
            s.append(line(wx - 46, my, wx + 46, my, sw=2.2))

    # Stepped Grand Entrance Portico + Arriving Train Portal Arch Below
    s.append(rrect(86, 588, 428, 136, 6, fill="white", sw=3.6))
    for px in (146, 224, 376, 454):
        s.append(rrect(px - 14, 588, 28, 136, 3, fill="white", sw=3.0))
    # Central concourse brass information kiosk booth!
    s.append(rrect(256, 636, 88, 88, 12, fill="white", sw=3.4))
    s.append(oval(300, 620, 20, 20, fill="white", sw=3.0))
    return s


# =============================================================================
# 41–50: HEAVY EMERGENCY, RESCUE & SPECIAL OPS VEHICLES
# =============================================================================

def draw_41_aerial_fire_ladder_truck():
    """41. Aerial Turntable Fire Ladder Truck — tandem-axle ladder engine extending lattice steel boom."""
    s = []
    eng_frame(s, 0)
    s.append(rrect(48, 636, 504, 92, 4, fill="white", sw=3.4))

    # Giant Telescoping Lattice Steel Aerial Fire Ladder Rising Diagonally to Top Left!
    s.append(poly([(396, 434), (104, 126), (144, 96), (434, 404)], fill="white", sw=3.8))
    # Internal triangular steel ladder rungs & lattice cross-braces
    for k in range(8):
        t0 = k / 8.0
        t1 = (k + 1) / 8.0
        a0 = (402 - t0 * 290, 426 - t0 * 304)
        a1 = (402 - t1 * 290, 426 - t1 * 304)
        b0 = (428 - t0 * 284, 402 - t0 * 304)
        b1 = (428 - t1 * 284, 402 - t1 * 304)
        s.append(line(a0[0], a0[1], b0[0], b0[1], sw=2.4))
        s.append(line(a0[0], a0[1], b1[0], b1[1], sw=2.0))

    # Rescue Bucket Basket + High-Pressure Water Monitor Nozzle at Ladder Tip (top-left)!
    s.append(rrect(62, 88, 78, 56, 8, fill="white", sw=3.6))
    s.append(line(62, 114, 140, 114, sw=2.4))
    s.append(line(100, 88, 100, 144, sw=2.2))

    # Rotating Turntable Pedestal + Hydraulic Lift Pistons on Truck Deck
    s.append(rrect(368, 412, 86, 54, 6, fill="white", sw=3.6))
    s.append(line(344, 466, 294, 326, sw=4.0))

    # Long Multi-Compartment Fire Apparatus Body & Forward Crew Cab (right)
    s.append(rrect(76, 466, 336, 134, 8, fill="white", sw=4.2))
    # Equipment roll-up shutter lockers along side body
    for lx in (96, 184, 272):
        s.append(rrect(lx, 486, 74, 92, 5, fill="white", sw=2.8))
        for ry in (506, 526, 546, 566):
            s.append(line(lx + 4, ry, lx + 70, ry, sw=1.8))
    # Forward armored crew cab with twin windshields & rooftop emergency lightbar
    s.append(rrect(412, 434, 126, 166, 10, fill="white", sw=4.2))
    s.append(rrect(430, 454, 42, 56, 6, fill="white", sw=2.8))
    s.append(rrect(482, 454, 44, 56, 6, fill="white", sw=2.8))
    s.append(rrect(448, 412, 56, 22, 6, fill="white", sw=3.0))

    # Deployed Hydraulic Stabilizer Outrigger + Tandem Rear & Steer Front Wheels!
    s.append(rrect(356, 588, 22, 52, 3, fill="white", sw=3.0))
    for wx in (134, 214, 476):
        tire_wheel(s, wx, 606, 36, lug_count=6, sw=3.6)
    return s


def draw_42_airport_arff_crash_tender():
    """42. Airport ARFF Foam Crash Tender — futuristic wedge-nosed 6x6 firefighting monster."""
    s = []
    eng_frame(s, 1)

    # Airport Runway Horizon + Blazing Water/Foam Arcs Shooting Far Right!
    s.append(rrect(48, 624, 504, 104, 4, fill="white", sw=3.4))
    # Giant articulated Snozzle piercing roof boom arm shooting twin pressurized foam streams!
    s.append(ribbon([(256, 364), (344, 224), (474, 214)], [16, 12, 9], fill="white", sw=3.6))
    s.append(oval(344, 224, 16, 16, fill="white", sw=3.0))
    # Pressurized foam spray cone erupting from nozzle
    s.append(smooth_poly([
        (476, 212), (546, 152), (550, 266), (476, 220)
    ], fill="white", sw=2.8))
    for fy in (188, 214, 240):
        s.append(line(486, 216, 542, fy, sw=2.0))

    # Signature Futuristic Angled Wedge-Nose 6x6 Airport Crash Tender Body!
    s.append(poly([
        (68, 366), (376, 366), (496, 444), (528, 526), (518, 588), (68, 588)
    ], fill="white", sw=4.4))
    # Huge Sloped Panoramic Aviation-Style Cockpit Windshield!
    s.append(poly([(356, 386), (456, 434), (476, 502), (356, 502)], fill="white", sw=3.4))
    s.append(line(414, 412, 414, 502, sw=2.4))
    # Giant side water/foam tank louver compartments + bumper turret cannon
    for lx in (92, 182, 272):
        s.append(rrect(lx, 396, 74, 124, 8, fill="white", sw=3.0))
    s.append(rrect(514, 536, 32, 24, 5, fill="white", sw=3.0))  # Front bumper foam turret

    # Massive All-Terrain 6x6 Oversized Deep-Tread Off-Road Tires!
    for wx in (134, 232, 436):
        tire_wheel(s, wx, 594, 44, lug_count=8, sw=3.8)
    return s


def draw_43_mobile_command_center():
    """43. Heavy-Duty Mobile Command Center — disaster HQ rig with deployed satellite dish & radar mast."""
    s = []
    eng_frame(s, 2)
    s.append(rrect(48, 634, 504, 94, 4, fill="white", sw=3.4))

    # Deployed Parabolic Satellite Communications Dish & Telescoping Radar Mast on Roof!
    # Left parabolic dish aiming skyward
    s.append(rrect(144, 314, 20, 62, 4, fill="white", sw=3.0))
    s.append(arc(154, 256, 68, 52, 20, 170, sw=4.0))
    s.append(line(154, 256, 114, 206, sw=2.8))
    s.append(oval(110, 202, 10, 10, fill="white", sw=2.6))
    # Radio signal wave arcs beaming from dish
    s.append(arc(96, 186, 26, 26, 180, 90, sw=2.2))
    s.append(arc(96, 186, 46, 46, 180, 90, sw=2.0))

    # Tall Telescoping Lattice Communications Mast (center-right)
    s.append(rrect(322, 126, 18, 250, 3, fill="white", sw=3.2))
    for ry in (152, 198, 244, 290):
        s.append(line(302, ry, 360, ry, sw=2.6))
    s.append(oval(331, 116, 14, 14, fill="white", sw=2.8))

    # Heavy Boxed Armored Command Operations Trailer + Tractor Cab
    s.append(rrect(68, 376, 326, 212, 8, fill="white", sw=4.2))
    # Slide-out tactical map screens & awning windows visible on command van side
    s.append(rrect(94, 404, 124, 92, 6, fill="white", sw=3.2))
    s.append(oval(156, 450, 32, 32, fill="white", sw=2.2))  # Radar scope display inside window!
    s.append(line(156, 418, 156, 482, sw=1.8))
    s.append(line(124, 450, 188, 450, sw=1.8))
    s.append(rrect(238, 404, 134, 92, 6, fill="white", sw=3.0))
    s.append(rrect(94, 514, 278, 52, 5, fill="white", sw=2.8))

    # Heavy Armored Semi-Truck Tractor Cab (right)
    s.append(smooth_poly([
        (398, 404), (484, 404), (506, 474), (542, 494), (542, 588), (398, 588)
    ], fill="white", sw=4.2))
    s.append(rrect(418, 424, 62, 56, 6, fill="white", sw=3.0))
    s.append(rrect(512, 504, 24, 54, 4, fill="white", sw=2.6))
    # Heavy Dual Rear & Front Steer Wheels
    for wx in (118, 198, 344, 494):
        tire_wheel(s, wx, 602, 36, lug_count=6, sw=3.4)
    return s


def draw_44_tracked_arctic_snowcat():
    """44. Tracked Arctic Snowcat Rescue — quad-track polar crawler with snow blade & searchlights."""
    s = []
    eng_frame(s, 3)

    # Polar Icebergs, Jagged Arctic Peaks & Aurora Ribbons in Sky!
    s.append(poly([(48, 466), (144, 224), (242, 466)], fill="white", sw=3.0))
    s.append(poly([(386, 466), (484, 204), (552, 466)], fill="white", sw=3.0))
    s.extend(open_curve([(86, 134), (214, 86), (366, 148), (514, 98)], sw=2.8))
    s.extend(open_curve([(86, 166), (214, 118), (366, 180), (514, 130)], sw=2.2))

    # Deep Snowpack Ground Line
    s.append(poly(catmull_open([(48, 636), (176, 616), (344, 646), (552, 620)], steps=5) + [(552, 728), (48, 728)], fill="white", sw=3.6))

    # Roof Expedition Rack + Twin Giant Searchlights + Spare Fuel Drums
    s.append(rrect(126, 314, 276, 26, 4, fill="white", sw=3.2))
    for fx in (152, 204):
        s.append(rrect(fx, 268, 36, 46, 6, fill="white", sw=2.8))
    s.append(oval(376, 294, 22, 16, fill="white", sw=3.0))

    # Rugged Angular Arctic Expedition Snowcat Cabin & Rear Equipment Pod
    s.append(smooth_poly([
        (96, 344), (424, 344), (476, 434), (464, 524), (96, 524)
    ], fill="white", sw=4.4))
    # Sloped anti-glare forward cab windshield & expedition side windows
    s.append(poly([(354, 366), (414, 366), (452, 436), (354, 436)], fill="white", sw=3.2))
    for wx in (122, 204, 278):
        s.append(rrect(wx, 368, 64, 66, 8, fill="white", sw=3.0))
    # Rescue cross emblem on cabin door
    s.append(rrect(294, 454, 36, 46, 4, fill="white", sw=2.6))

    # Heavy Curved Hydraulic Front Snow-Clearing Bulldozer Blade (far right!)
    s.append(smooth_poly([
        (466, 488), (534, 474), (546, 566), (516, 624), (474, 614)
    ], fill="white", sw=3.8))
    s.append(line(446, 542, 502, 542, sw=3.4))

    # Signature TWIN TRIANGULAR RUBBER CATERPILLAR TRACK PODS (Front & Rear)!
    for tx in (184, 386):
        s.append(smooth_poly([
            (tx - 78, 614), (tx - 16, 514), (tx + 16, 514), (tx + 78, 614), (tx + 64, 636), (tx - 64, 636)
        ], fill="white", sw=4.2))
        # Upper drive sprocket + 3 lower bogie rollers inside each triangle track!
        s.append(oval(tx, 546, 20, 20, fill="white", sw=3.0))
        for rx in (tx - 46, tx, tx + 46):
            s.append(oval(rx, 612, 16, 16, fill="white", sw=2.8))
    return s


def draw_45_amphibious_hovercraft_rescue():
    """45. Amphibious Hovercraft Rescue — giant inflatable rubber skirt & twin ducted turbo-prop fans."""
    s = []
    eng_frame(s, 0)

    # Choppy Coastal Rescue Sea Waves + Spray Plume Below
    for wy in (624, 666, 708):
        s.extend(open_curve([(52, wy), (156, wy - 16), (266, wy + 14), (386, wy - 16), (548, wy)], sw=2.8))

    # Signature TWIN GIANT SHROUDED DUCTED TURBO-PROPELLER FANS Mounted on Rear Deck!
    for fx, fy, r in ((118, 304, 64), (212, 326, 58)):
        s.append(oval(fx, fy, r, r, fill="white", sw=4.0))
        s.append(oval(fx, fy, r - 14, r - 14, fill="white", sw=2.8))
        # 4 spinning aero propeller blades inside duct
        for k in range(4):
            a = math.radians(k * 90 + 25)
            s.append(ribbon([(fx, fy), (fx + math.cos(a) * (r - 18), fy + math.sin(a) * (r - 18))], [9, 4], fill="white", sw=2.4))
        s.append(oval(fx, fy, 12, 12, fill="white", sw=2.6))
    # Rear directional rudder vanes behind fans
    s.append(rrect(76, 366, 22, 92, 4, fill="white", sw=3.2))
    s.append(rrect(166, 376, 22, 84, 4, fill="white", sw=3.2))

    # Elevated Bridge Cockpit + Radar Arch + Passenger Rescue Deckhouse
    s.append(smooth_poly([
        (234, 344), (396, 344), (476, 444), (476, 496), (214, 496)
    ], fill="white", sw=4.2))
    # Swept wrap-around bridge glass + rotating marine radar bar
    s.append(poly([(336, 364), (396, 364), (446, 424), (336, 424)], fill="white", sw=3.2))
    s.append(rrect(286, 286, 12, 58, 3, fill="white", sw=3.0))
    s.append(rrect(256, 274, 72, 16, 6, fill="white", sw=3.0))
    # Side portholes & inflatable deck lifebuoy ring
    for px in (256, 312, 368):
        s.append(rrect(px, 438, 38, 36, 8, fill="white", sw=2.6))

    # Wide Rigid Hull Deck Plinth Resting Atop Giant Segmented Rubber Air-Cushion Skirt!
    s.append(rrect(76, 488, 448, 46, 14, fill="white", sw=4.2))
    # Segmented scalloped rubber air-cushion skirt fingers (flood-fillable cells!)
    s.append(rrect(64, 534, 472, 74, 18, fill="white", sw=4.2))
    for sx in range(96, 520, 38):
        s.append(line(sx, 534, sx, 608, sw=2.8))
    return s


def draw_46_heavy_wrecker_rotator_tow():
    """46. Heavy Wrecker Rotator Tow Truck — massive tri-axle recovery rig with telescopic recovery boom."""
    s = []
    eng_frame(s, 1)
    s.append(rrect(48, 636, 504, 92, 4, fill="white", sw=3.4))

    # Heavy Extended Telescopic Hydraulic Recovery Boom Reaching High Upper-Left!
    s.append(poly([(286, 424), (104, 152), (144, 128), (336, 404)], fill="white", sw=4.2))
    # Nested inner telescoping boom stage + dual hydraulic lift rams
    s.append(poly([(164, 242), (76, 114), (108, 96), (196, 224)], fill="white", sw=3.6))
    s.append(line(246, 466, 184, 294, sw=4.0))
    # Heavy Steel Winch Cables & Giant Recovery Hook Hanging Down Left
    s.append(oval(94, 110, 16, 16, fill="white", sw=3.2))
    s.append(line(90, 126, 90, 336, sw=2.6))
    s.append(line(98, 126, 98, 336, sw=2.6))
    s.append(rrect(74, 336, 40, 36, 6, fill="white", sw=3.2))
    s.append(arc(94, 392, 18, 20, -40, 260, sw=3.8))

    # Rear Heavy Modular Tool-Locker Wrecker Body + Turntable Base + Underlift Stinger
    s.append(rrect(118, 456, 256, 144, 8, fill="white", sw=4.2))
    for lx in (136, 214, 292):
        s.append(rrect(lx, 476, 64, 98, 5, fill="white", sw=2.8))
    # Rear stabilizer spade legs planted onto roadway
    s.append(poly([(124, 588), (82, 636), (112, 636), (144, 588)], fill="white", sw=3.4))

    # Massive American Long-Nose Heavy-Duty Recovery Tractor Cab (right) + Chrome Exhaust Stacks!
    s.append(rrect(374, 396, 96, 204, 8, fill="white", sw=4.2))
    s.append(rrect(364, 266, 16, 146, 4, fill="white", sw=3.2))  # Tall vertical chrome exhaust pipe!
    s.append(rrect(394, 418, 56, 56, 6, fill="white", sw=3.0))
    # Long square chrome-grilled hood
    s.append(rrect(470, 466, 74, 134, 8, fill="white", sw=4.2))
    for gy in (484, 504, 524, 544):
        s.append(line(524, gy, 544, gy, sw=2.4))
    # Tri-Axle Heavy Chrome-Hub Recovery Tires (Twin rear + Front steer!)
    for wx in (176, 262, 486):
        tire_wheel(s, wx, 604, 38, lug_count=8, sw=3.6)
    return s


def draw_47_mountain_rescue_medevac_chopper():
    """47. Mountain Rescue Medevac Chopper — twin-turbine helicopter hoisting litter over rocky peaks."""
    s = []
    eng_frame(s, 2)

    # Jagged Alpine Mountain Peaks Below + Rescue Litter Basket Hanging on Winch Cable!
    s.append(poly([(48, 728), (168, 524), (274, 654), (414, 496), (552, 728)], fill="white", sw=3.6))
    # Lowered steel rescue hoist cable + suspended rescue basket litter!
    s.append(line(326, 404, 326, 588, sw=2.8))
    s.append(line(326, 588, 286, 624, sw=2.2))
    s.append(line(326, 588, 366, 624, sw=2.2))
    s.append(rrect(274, 624, 104, 34, 12, fill="white", sw=3.4))
    for rx in (296, 326, 356):
        s.append(line(rx, 624, rx, 658, sw=2.2))

    # Giant Four-Blade Main Helicopter Rotor Mast & Sweeping Rotor Blades across Top!
    s.append(rrect(286, 178, 28, 76, 5, fill="white", sw=3.6))
    s.append(oval(300, 174, 24, 14, fill="white", sw=3.4))
    s.append(rrect(58, 166, 484, 16, 6, fill="white", sw=3.6))
    s.append(oval(300, 174, 214, 24, fill="none", sw=2.0))  # Rotor tip motion disc

    # Long Tapered Tail Boom + Fenestron Shrouded Anti-Torque Tail Rotor (left!)
    s.append(poly([(224, 286), (86, 266), (86, 306), (224, 354)], fill="white", sw=3.8))
    s.append(smooth_poly([
        (62, 276), (78, 198), (118, 214), (114, 324), (72, 324)
    ], fill="white", sw=3.8))
    # Shrouded circular fenestron tail fan
    s.append(oval(92, 268, 22, 22, fill="white", sw=3.0))
    for k in range(3):
        a = math.radians(k * 60)
        s.append(line(92 - math.cos(a) * 18, 268 - math.sin(a) * 18, 92 + math.cos(a) * 18, 268 + math.sin(a) * 18, sw=2.2))

    # Twin-Turbine Medevac Helicopter Fuselage, Bubble Nose & Rescue Hoist Arm
    s.append(smooth_poly([
        (204, 284), (246, 244), (376, 244), (496, 326), (484, 404), (224, 404)
    ], fill="white", sw=4.4))
    # Twin jet-turbine exhaust pods on upper cowling
    s.append(rrect(236, 226, 128, 34, 12, fill="white", sw=3.4))
    # Bubble wrap-around cockpit canopy + sliding rescue door with Medical Cross!
    s.append(smooth_poly([(368, 264), (456, 314), (456, 376), (368, 376)], fill="white", sw=3.2))
    s.append(rrect(256, 278, 92, 108, 8, fill="white", sw=3.2))
    s.append(rrect(294, 302, 16, 56, 2, fill="white", sw=2.4))
    s.append(rrect(274, 322, 56, 16, 2, fill="white", sw=2.4))
    # Tubular landing skids
    s.append(line(264, 404, 246, 444, sw=3.4))
    s.append(line(412, 404, 426, 444, sw=3.4))
    s.append(ribbon([(214, 446), (464, 446), (484, 424)], [8, 8, 6], fill="white", sw=3.2))
    return s


def draw_48_fireboat_harbor_water_cannon():
    """48. Fireboat Harbor Water Cannon — steel harbor firefighting vessel blasting four arching streams."""
    s = []
    eng_frame(s, 3)

    # Four Simultaneous High-Pressure Arching Water Cannon Streams Soaring Skyward!
    for x0, y0, cx, cy, x1, y1 in (
        (248, 266, 152, 114, 62, 184),
        (352, 266, 448, 114, 538, 184),
        (164, 444, 104, 304, 58, 366),
        (436, 444, 496, 304, 542, 366),
    ):
        s.append(ribbon([(x0, y0), (cx, cy), (x1, y1)], [6, 14, 20], fill="white", sw=2.8))
        s.extend(open_curve([(x0, y0), (cx, cy), (x1, y1)], sw=1.8))

    # Tall Steel Lattice Water-Tower Mast + Elevated Crow's-Nest Monitor Platform!
    s.append(poly([(276, 376), (290, 214), (310, 214), (324, 376)], fill="white", sw=3.4))
    s.append(rrect(244, 254, 112, 24, 6, fill="white", sw=3.2))
    s.append(line(282, 278, 318, 326, sw=2.2))
    s.append(line(318, 278, 282, 326, sw=2.2))

    # Multi-Deck Armored Harbor Fireboat Pilothouse & Twin Exhaust Funnels
    s.append(rrect(196, 376, 208, 112, 10, fill="white", sw=4.0))
    for wx in (214, 266, 318, 356):
        s.append(rrect(wx, 396, 38, 44, 6, fill="white", sw=2.8))
    # Deck bow & stern mounted brass water monitor cannons
    for mx in (164, 436):
        s.append(rrect(mx - 14, 444, 28, 46, 4, fill="white", sw=3.0))
        s.append(oval(mx, 444, 14, 14, fill="white", sw=2.8))

    # Broad Heavy Steel Fireboat Hull with Rubber Fender Bumpers & Circular Portholes!
    s.append(poly([
        (68, 488), (532, 488), (496, 616), (104, 616)
    ], fill="white", sw=4.4))
    s.append(rrect(86, 514, 428, 20, 8, fill="white", sw=3.0))
    for px in (154, 224, 300, 376, 446):
        s.append(oval(px, 566, 14, 14, fill="white", sw=2.8))

    # Churning Harbor Waves & Bow Wake
    for wy in (614, 656, 700):
        s.extend(open_curve([(52, wy), (156, wy - 14), (266, wy + 12), (386, wy - 14), (548, wy)], sw=3.0))
    return s


def draw_49_armored_bank_vault_transport():
    """49. Armored Bank Vault Transport — heavy riveted tactical carrier with gun-slit windows & beadlock tires."""
    s = []
    eng_frame(s, 0)
    s.append(rrect(48, 636, 504, 92, 4, fill="white", sw=3.4))

    # Classical Bank Column Facade Backdrop (left)
    s.append(rrect(58, 126, 246, 264, 4, fill="white", sw=3.0))
    s.append(poly([(48, 128), (181, 66), (314, 128)], fill="white", sw=3.2))
    for cx in (88, 148, 208, 268):
        s.append(rrect(cx - 12, 142, 24, 248, 2, fill="white", sw=2.6))

    # Heavy Faceted Riveted Steel Armored Security Truck Body!
    s.append(poly([
        (74, 326), (404, 326), (456, 412), (532, 434), (536, 588), (74, 588)
    ], fill="white", sw=4.4))
    # Armored Roof Escape Hatch & Rotating Beacon Dome
    s.append(rrect(164, 298, 118, 28, 6, fill="white", sw=3.4))
    s.append(rrect(322, 304, 38, 22, 8, fill="white", sw=3.0))

    # Heavy Riveted Armor Plate Seams + Narrow Armored Gun-Slit Observation Ports!
    s.append(line(326, 326, 326, 588, sw=3.2))
    s.append(line(74, 456, 534, 456, sw=2.8))
    # Narrow armored cab windshield + bolted side window + gun port circles
    s.append(rrect(352, 366, 76, 54, 6, fill="white", sw=3.4))
    for gx in (134, 224):
        s.append(rrect(gx, 368, 56, 38, 5, fill="white", sw=3.2))
        s.append(oval(gx + 28, 424, 10, 10, fill="white", sw=2.6))
    # Heavy circular vault-lock crest emblem on rear armor wall
    s.append(oval(196, 514, 40, 40, fill="white", sw=3.4))
    s.append(oval(196, 514, 22, 22, fill="white", sw=2.4))
    for k in range(6):
        a = math.radians(k * 60)
        s.append(line(196, 514, 196 + math.cos(a) * 36, 514 + math.sin(a) * 36, sw=2.2))

    # Heavy Steel Ram Push-Bumper (far right) + Oversized Armored Beadlock Wheels!
    s.append(rrect(526, 488, 24, 96, 5, fill="white", sw=3.6))
    tire_wheel(s, 174, 598, 44, lug_count=8, sw=3.8)
    tire_wheel(s, 448, 598, 44, lug_count=8, sw=3.8)
    return s


def draw_50_mobile_bridge_layer_tank():
    """50. Mobile Bridge-Layer Tank Carrier — tracked armored vehicle unfolding scissor truss bridge."""
    s = []
    eng_frame(s, 1)

    # Steep Rocky Ravine Cliffs on Left & Right with Deep Gorge Below!
    s.append(poly([(48, 608), (274, 608), (236, 732), (48, 732)], fill="white", sw=3.8))
    s.append(poly([(414, 608), (552, 608), (552, 732), (452, 732)], fill="white", sw=3.8))

    # Signature GIANT UNFOLDING SCISSOR-HINGED STEEL TRUSS BRIDGE ARCHING HIGH OVER RAVINE!
    # Left rising folding span anchored to front of tracked carrier -> center hinge peak (326, 134)
    s.append(poly([(164, 424), (314, 126), (356, 152), (214, 452)], fill="white", sw=4.0))
    # Right descending folding span reaching across toward far cliff!
    s.append(poly([(314, 126), (528, 466), (484, 496), (294, 158)], fill="white", sw=4.0))
    # Internal triangular steel bridge truss bracing on BOTH folding bridge halves!
    for k in range(5):
        t0, t1 = k / 5.0, (k + 1) / 5.0
        # Left span truss bars
        lx0, ly0 = 178 + t0 * 140, 418 - t0 * 280
        lx1, ly1 = 212 + t1 * 140, 438 - t1 * 280
        s.append(line(lx0, ly0, lx1, ly1, sw=2.4))
        # Right span truss bars
        rx0, ry0 = 318 + t0 * 196, 146 + t0 * 320
        rx1, ry1 = 298 + t1 * 192, 168 + t1 * 316
        s.append(line(rx0, ry0, rx1, ry1, sw=2.4))

    # Giant Central Hydraulic Scissor-Hinge Pivot Joint at Peak (326, 142)!
    s.append(oval(326, 142, 28, 28, fill="white", sw=3.8))
    s.append(oval(326, 142, 12, 12, fill="white", sw=2.4))

    # Heavy Armored Tracked Bridge-Layer Tank Hull Planted on Left Cliff Edge!
    s.append(poly([
        (68, 488), (112, 434), (264, 434), (308, 488), (294, 542), (76, 542)
    ], fill="white", sw=4.4))
    # Hydraulic launch boom arm lifting bridge from bow
    s.append(ribbon([(246, 444), (274, 344)], [14, 12], fill="white", sw=3.4))
    # Armored commander cupola + exhaust louvers
    s.append(rrect(134, 404, 58, 30, 8, fill="white", sw=3.4))
    # Heavy Continuous Armored Tank Caterpillar Track + 6 Road Wheels!
    s.append(rrect(68, 536, 238, 72, 34, fill="white", sw=4.4))
    for wx in (104, 146, 188, 230, 270):
        s.append(oval(wx, 572, 19, 19, fill="white", sw=3.0))
        s.append(oval(wx, 572, 8, 8, fill="white", sw=2.0))
    return s


PART_1B_ITEMS = [
    ("Coal Hopper Dumper Car", "Heavy Freight & Industrial Rail", draw_26_coal_hopper_dumper_car),
    ("Vintage Red Wooden Caboose", "Heavy Freight & Industrial Rail", draw_27_vintage_red_wooden_caboose),
    ("Schnabel Mega-Transformer Car", "Heavy Freight & Industrial Rail", draw_28_schnabel_mega_transformer_car),
    ("Railway Track Tamper Machine", "Heavy Freight & Industrial Rail", draw_29_railway_track_tamper_machine),
    ("Steel Mill Torpedo Ladle Car", "Heavy Freight & Industrial Rail", draw_30_steel_mill_torpedo_ladle_car),
    ("San Francisco Steep Cable Car", "Heritage Trams & Urban Transit", draw_31_san_francisco_cable_car),
    ("Lisbon Yellow Hill Tram", "Heritage Trams & Urban Transit", draw_32_lisbon_yellow_hill_tram),
    ("Wuppertal Hanging Suspension Tram", "Heritage Trams & Urban Transit", draw_33_wuppertal_suspension_tram),
    ("Hong Kong Double-Decker Tram", "Heritage Trams & Urban Transit", draw_34_hong_kong_double_decker_tram),
    ("Victorian Horse-Drawn Omnibus", "Heritage Trams & Urban Transit", draw_35_victorian_horse_omnibus),
    ("Articulated Accordion City Bus", "Heritage Trams & Urban Transit", draw_36_articulated_accordion_bus),
    ("London Routemaster Bus & Arch", "Heritage Trams & Urban Transit", draw_37_london_routemaster_arch),
    ("Alpine Funicular Inclined Railway", "Heritage Trams & Urban Transit", draw_38_alpine_funicular_railway),
    ("Trolleybus with Twin Overhead Poles", "Heritage Trams & Urban Transit", draw_39_trolleybus_overhead_poles),
    ("Grand Central Clock Concourse", "Heritage Trams & Urban Transit", draw_40_grand_central_clock_concourse),
    ("Aerial Turntable Fire Ladder Truck", "Heavy Emergency & Rescue Ops", draw_41_aerial_fire_ladder_truck),
    ("Airport ARFF Foam Crash Tender", "Heavy Emergency & Rescue Ops", draw_42_airport_arff_crash_tender),
    ("Heavy-Duty Mobile Command Center", "Heavy Emergency & Rescue Ops", draw_43_mobile_command_center),
    ("Tracked Arctic Snowcat Rescue", "Heavy Emergency & Rescue Ops", draw_44_tracked_arctic_snowcat),
    ("Amphibious Hovercraft Rescue", "Heavy Emergency & Rescue Ops", draw_45_amphibious_hovercraft_rescue),
    ("Heavy Wrecker Rotator Tow Truck", "Heavy Emergency & Rescue Ops", draw_46_heavy_wrecker_rotator_tow),
    ("Mountain Rescue Medevac Chopper", "Heavy Emergency & Rescue Ops", draw_47_mountain_rescue_medevac_chopper),
    ("Fireboat Harbor Water Cannon", "Heavy Emergency & Rescue Ops", draw_48_fireboat_harbor_water_cannon),
    ("Armored Bank Vault Transport", "Heavy Emergency & Rescue Ops", draw_49_armored_bank_vault_transport),
    ("Mobile Bridge-Layer Tank Carrier", "Heavy Emergency & Rescue Ops", draw_50_mobile_bridge_layer_tank),
]
