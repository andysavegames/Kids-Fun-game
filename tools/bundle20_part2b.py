#!/usr/bin/env python3
"""
Bundle 20 (Hard: Detailed Vehicles & Trains — Engineering Edition)
Part 2B (Drawings 76–100 of 100):
  - 76–80: Heavy Aviation, Airships & Rotorcraft (final 5)
  - 81–90: Rockets, Space Shuttles & Orbital Hardware
  - 91–100: Iconic Bridges, Canals & Mega-Structures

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
    crescent_moon_poly,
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
# 76–80: HEAVY AVIATION & ROTORCRAFT (PART 2B)
# =============================================================================

def draw_76_super_transporter_beluga():
    """76. Super-Transporter Cargo Beluga — bulbous whale-forehead aerospace cargo plane opening nose."""
    s = []
    eng_frame(s, 1)
    s.append(line(48, 636, 552, 636, sw=3.4))

    # Tall Swept Vertical Tail Fin + Twin Endplate Stabilizer Wingtips (left)
    s.append(poly([(96, 424), (58, 224), (126, 224), (176, 424)], fill="white", sw=4.0))
    s.append(rrect(72, 376, 94, 48, 8, fill="white", sw=3.2))

    # Signature SWOLLEN WHALE-FOREHEAD BELUGA SUPER-CARGO FUSELAGE!
    s.append(smooth_poly([
        (76, 444), (144, 344), (246, 286), (396, 286), (434, 344),
        (434, 536), (112, 536)
    ], fill="white", sw=4.4))

    # Hinged Giant Forehead Cargo Door Swung Wide Open Upward (revealing aircraft wing cargo inside!)
    s.append(smooth_poly([
        (396, 286), (476, 152), (534, 206), (446, 344)
    ], fill="white", sw=4.0))
    s.append(line(424, 314, 496, 236, sw=2.6))  # Hydraulic door opener strut
    # Lower Dropped Cockpit Below Cargo Bay Floor + Loading Scissor Ramp!
    s.append(smooth_poly([
        (424, 466), (518, 488), (528, 536), (424, 536)
    ], fill="white", sw=4.0))
    s.append(poly([(456, 476), (506, 494), (496, 514), (456, 514)], fill="white", sw=2.8))
    # Rocket/Wing Aerospace Payload Rolling Into Open Belly on Scissor Loader!
    s.append(rrect(412, 376, 118, 56, 14, fill="white", sw=3.4))
    s.append(rrect(436, 536, 98, 98, 4, fill="none", sw=3.0))
    s.append(line(436, 536, 534, 634, sw=2.4))
    s.append(line(534, 536, 436, 634, sw=2.4))

    # Low Swept Wing Root, Giant Underwing Turbofan Engine & Tricycle Landing Gear!
    s.append(poly([(236, 496), (376, 496), (334, 566), (218, 556)], fill="white", sw=3.8))
    s.append(rrect(274, 536, 78, 44, 14, fill="white", sw=3.6))
    for lx in (294, 466):
        s.append(line(lx, 536, lx, 608, sw=3.4))
        tire_wheel(s, lx, 616, 20, lug_count=4, sw=3.0)
    return s


def draw_77_tandem_rotor_chinook():
    """77. Tandem-Rotor Heavy-Lift Chinook — twin overlapping rotor chopper slinging armored vehicle."""
    s = []
    eng_frame(s, 2)

    # Signature FRONT & REAR OVERLAPPING TANDEM HELICOPTER ROTORS!
    for rx, ry in ((166, 174), (434, 214)):
        s.append(rrect(rx - 14, ry, 28, 66, 4, fill="white", sw=3.4))
        s.append(rrect(rx - 118, ry - 10, 236, 16, 6, fill="white", sw=3.4))
        s.append(oval(rx, ry, 112, 18, fill="none", sw=2.0))

    # Tall Rear Vertical Rotor Pylon & Forward Cabin Pylon + Iconic Banana-Shaped Chinook Fuselage!
    s.append(smooth_poly([
        (104, 296), (138, 224), (204, 236), (224, 286),
        (386, 286), (414, 266), (484, 276), (528, 344),
        (518, 412), (124, 412), (82, 376)
    ], fill="white", sw=4.4))
    # Rear loading ramp + circular cabin portholes + wrap-around cockpit + twin side fuel sponsons!
    s.append(poly([(446, 296), (508, 336), (496, 376), (446, 376)], fill="white", sw=3.0))
    for px in (224, 274, 324, 374):
        s.append(oval(px, 334, 13, 13, fill="white", sw=2.6))
    s.append(rrect(152, 376, 296, 36, 12, fill="white", sw=3.4))
    # Twin side external jet turbines flanking rear pylon
    s.append(rrect(126, 276, 86, 32, 10, fill="white", sw=3.2))

    # Heavy Underslung Cargo Sling Cables Carrying an Armored Expedition Jeep Mid-Air!
    s.append(line(256, 412, 234, 578, sw=2.6))
    s.append(line(344, 412, 366, 578, sw=2.6))
    s.append(line(300, 412, 300, 566, sw=2.4))
    # Suspended 4x4 Expedition Jeep below chopper!
    s.append(rrect(206, 578, 188, 66, 8, fill="white", sw=3.8))
    s.append(rrect(236, 544, 104, 40, 6, fill="white", sw=3.4))
    tire_wheel(s, 246, 650, 28, lug_count=5, sw=3.2)
    tire_wheel(s, 354, 650, 28, lug_count=5, sw=3.2)
    return s


def draw_78_twin_boom_cargo_airlifter():
    """78. Twin-Boom Heavy Cargo Airlifter — high-wing four-turboprop freighter with twin tail booms."""
    s = []
    eng_frame(s, 3)

    # Top-Front 3/4 Elevated View Showing Signature TWIN TAIL BOOMS & High Straight Wing!
    # Sweeping High-Mounted Straight Cargo Wing Spanning Full Width (y=294..358)
    s.append(poly([(56, 314), (544, 314), (528, 366), (72, 366)], fill="white", sw=4.2))
    # Four Wing-Mounted Heavy Turboprop Nacelles & Spinning 4-Blade Propellers!
    for px in (122, 212, 388, 478):
        s.append(rrect(px - 16, 304, 32, 72, 10, fill="white", sw=3.4))
        s.append(oval(px, 376, 36, 12, fill="none", sw=2.4))
        s.append(line(px - 34, 376, px + 34, 376, sw=2.6))
        s.append(oval(px, 376, 8, 8, fill="white", sw=2.4))

    # Signature TWIN LONG PARALLEL TAIL BOOMS Connecting Wings Back to High H-Tailplane!
    for bx in (194, 406):
        s.append(poly([(bx - 16, 314), (bx - 10, 128), (bx + 10, 128), (bx + 16, 314)], fill="white", sw=3.6))
        s.append(poly([(bx - 8, 128), (bx, 74), (bx + 8, 128)], fill="white", sw=3.2))
    s.append(rrect(184, 128, 232, 30, 6, fill="white", sw=3.6))

    # Broad Boxy Central Underslung Cargo Pod Fuselage with Open Rear Parachute Drop Bay!
    s.append(smooth_poly([
        (234, 314), (366, 314), (376, 488), (344, 578), (300, 608), (256, 578), (224, 488)
    ], fill="white", sw=4.4))
    # Multi-pane panoramic airlifter cockpit glass across nose
    s.append(smooth_poly([(244, 526), (356, 526), (344, 566), (256, 566)], fill="white", sw=3.2))
    for gx in (276, 300, 324):
        s.append(line(gx, 526, gx, 566, sw=2.2))
    # Weather radar nose cone + wingtip fuel tanks
    s.append(oval(300, 588, 26, 18, fill="white", sw=3.0))
    cloud_scroll(s, 118, 666, 0.95, sw=2.6)
    cloud_scroll(s, 482, 654, 0.95, sw=2.6)
    return s


def draw_79_stratosphere_solar_wing():
    """79. Stratosphere Solar Wing Glider — ultra-wide photovoltaic flying wing soaring over curved Earth."""
    s = []
    eng_frame(s, 0)

    # Curved Earth Stratosphere Limb Horizon + High-Altitude Stars Above!
    s.append(arc(300, 960, 480, 360, 218, 104, sw=3.8))
    s.append(arc(300, 990, 480, 360, 218, 104, sw=2.4))
    for sx, sy, sr in ((108, 124, 14), (218, 96, 10), (394, 108, 16), (492, 134, 12), (144, 214, 9)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.4, 4, 0), fill="white", sw=2.2))
    s.append(crescent_moon_poly(484, 206, 26, sw=2.6))

    # Signature ULTRA-SLENDER HIGH-ASPECT-RATIO ARCHED SOLAR FLYING WING!
    # Spanning edge-to-edge with gently upturned dihedral tips
    s.append(smooth_poly([
        (52, 336), (168, 396), (300, 412), (432, 396), (548, 336),
        (536, 396), (432, 466), (300, 488), (168, 466), (64, 396)
    ], fill="white", sw=4.2))
    # Gridded Photovoltaic Solar Cell Array Lines covering entire wing surface!
    s.extend(open_curve([(58, 366), (170, 432), (300, 450), (430, 432), (542, 366)], sw=2.4))
    for sx in range(96, 512, 34):
        y_top = 412 - abs(sx - 300) * 0.24
        s.append(line(sx, y_top, sx, y_top + 68, sw=2.0))

    # EIGHT Tiny Electric High-Altitude Propellers Mounted Along Leading Edge + Twin Underwing Sensor Pods!
    for px in (112, 166, 220, 274, 326, 380, 434, 488):
        py = 412 - abs(px - 300) * 0.24
        s.append(rrect(px - 5, py - 18, 10, 22, 3, fill="white", sw=2.4))
        s.append(line(px - 16, py - 18, px + 16, py - 18, sw=2.4))
    # Twin slender underslung payload/battery landing pods
    for pod_x in (204, 396):
        s.append(rrect(pod_x - 12, 466, 24, 68, 10, fill="white", sw=3.2))
        s.append(oval(pod_x, 542, 10, 10, fill="white", sw=2.4))
    return s


def draw_80_vintage_open_cockpit_autogyro():
    """80. Vintage Open-Cockpit Autogyro — pioneering gyroplane with nose prop & tilted overhead rotor."""
    s = []
    eng_frame(s, 1)

    # Signature TALL TRIPOD PYLON & TILTED FREE-SPINNING 3-BLADE OVERHEAD AUTOGYRO ROTOR!
    s.append(poly([(256, 384), (306, 212), (344, 384)], fill="none", sw=3.6))
    s.append(line(306, 212, 306, 174, sw=4.0))
    s.append(oval(306, 172, 20, 14, fill="white", sw=3.4))
    # Tilted angled rotor blade sweeping upper-left to upper-right
    s.append(ribbon([(72, 218), (306, 172), (536, 126)], [10, 12, 10], fill="white", sw=3.4))
    s.append(rot_oval(306, 172, 228, 32, -11, fill="none", sw=2.2))

    # Classic Vintage Biplane-Style Tapered Fuselage with Open Tandem Cockpits & Radial Nose Prop!
    s.append(smooth_poly([
        (96, 424), (224, 384), (456, 384), (474, 444), (446, 488), (96, 466)
    ], fill="white", sw=4.4))
    # Two open-air aviator windscreens & cockpits
    s.append(poly([(242, 384), (264, 356), (274, 384)], fill="white", sw=2.6))
    s.append(poly([(332, 384), (354, 356), (364, 384)], fill="white", sw=2.6))
    # Classic scalloped vertical rudder fin (left)
    s.append(smooth_poly([(68, 434), (92, 336), (144, 356), (144, 476), (76, 476)], fill="white", sw=3.8))
    # Exposed 5-cylinder radial engine cowling + Tractor Wooden Nose Propeller (far right!)
    s.append(rrect(448, 392, 34, 88, 10, fill="white", sw=3.6))
    s.append(oval(496, 436, 16, 14, fill="white", sw=3.2))
    s.append(oval(502, 436, 12, 76, fill="white", sw=3.0))  # Spinning nose propeller!

    # Stubby Upturned Lower Stabilizer Stub-Wing + Tall Strutted Taildragger Landing Gear!
    s.append(poly([(284, 466), (404, 466), (376, 514), (264, 514)], fill="white", sw=3.6))
    s.append(line(366, 488, 412, 594, sw=3.4))
    s.append(line(314, 488, 412, 594, sw=3.2))
    tire_wheel(s, 412, 594, 32, lug_count=5, sw=3.4)
    s.append(oval(104, 496, 12, 12, fill="white", sw=2.8))
    s.append(line(48, 636, 552, 636, sw=3.2))
    return s


# =============================================================================
# 81–90: ROCKETS, SPACE SHUTTLES & ORBITAL HARDWARE
# =============================================================================

def draw_81_space_shuttle_launch_gantry():
    """81. Space Shuttle on Launch Gantry — winged orbiter mated to ET & twin SRBs beside lattice tower."""
    s = []
    eng_frame(s, 2)

    # Tall Steel Lattice Launch Umbilical Service Tower & Swing Arms on Left (x=76..168)!
    s.append(rrect(74, 96, 86, 562, 3, fill="white", sw=3.8))
    for ky in range(106, 636, 48):
        s.append(line(74, ky, 160, ky + 48, sw=2.2))
        s.append(line(160, ky, 74, ky + 48, sw=2.2))
        s.append(line(74, ky, 160, ky, sw=2.2))
    # Retractable Crew Access Swing Arm & Gaseous Oxygen Beanie Cap Arm reaching to Shuttle!
    s.append(rrect(160, 214, 148, 22, 4, fill="white", sw=3.0))
    s.append(rrect(160, 344, 152, 24, 4, fill="white", sw=3.0))
    # Lightning protection mast at tower summit
    s.append(line(117, 96, 117, 56, sw=3.0))

    # Giant Orange-Style Pointed External Fuel Tank (center x=346) & Twin Solid Rocket Boosters!
    s.append(smooth_poly([
        (346, 86), (392, 174), (392, 588), (346, 616), (300, 588), (300, 174)
    ], fill="white", sw=4.0))
    # Left & Right Tall Pencil-Thin Solid Rocket Boosters (SRBs) with Flared Exhaust Skirts!
    for sx in (268, 424):
        s.append(poly([
            (sx, 134), (sx + 20, 186), (sx + 20, 614), (sx + 28, 654),
            (sx - 28, 654), (sx - 20, 614), (sx - 20, 186)
        ], fill="white", sw=3.6))
        for ry in (224, 344, 464, 574):
            s.append(line(sx - 20, ry, sx + 20, ry, sw=2.2))

    # ICONIC DELTA-WINGED SPACE SHUTTLE ORBITER Mounted Front-Center Over External Tank!
    # Swept black-tiled delta wings
    s.append(smooth_poly([
        (346, 244), (376, 304), (382, 434), (496, 566), (488, 608),
        (382, 594), (310, 594), (204, 608), (196, 566), (310, 434), (316, 304)
    ], fill="white", sw=4.4))
    # Central Orbiter Fuselage Spine, Cockpit Windows, Cargo Bay Doors & Vertical Tail Fin!
    s.append(smooth_poly([
        (346, 244), (378, 326), (378, 608), (314, 608), (314, 326)
    ], fill="white", sw=3.8))
    s.append(line(346, 344, 346, 554, sw=2.4))  # Cargo bay door centerline seam
    s.append(poly([(324, 314), (346, 294), (368, 314), (346, 324)], fill="white", sw=2.6))  # Cockpit glass
    # Three Main Engine Nozzles + Launch Platform Concrete Deck!
    for nx in (326, 346, 366):
        s.append(poly([(nx - 9, 608), (nx + 9, 608), (nx + 13, 636), (nx - 13, 636)], fill="white", sw=2.6))
    s.append(rrect(52, 654, 496, 74, 6, fill="white", sw=4.0))
    return s


def draw_82_saturn_v_crawler_transporter():
    """82. Saturn V Moon Rocket Crawler — colossal Apollo rocket riding giant 8-track crawlerway transporter."""
    s = []
    eng_frame(s, 3)
    s.append(line(48, 704, 552, 704, sw=3.6))

    # Towering Multi-Stage Stepped Saturn V Lunar Rocket Standing Vertically Center-Right (x=334)!
    # Launch Escape Tower needle at apex
    s.append(line(334, 62, 334, 126, sw=3.2))
    s.append(poly([(316, 166), (334, 122), (352, 166)], fill="white", sw=3.4))  # Apollo Command Module!
    # S-IVB Third Stage
    s.append(rrect(314, 166, 40, 88, 3, fill="white", sw=3.6))
    # Tapered interstage adapter
    s.append(poly([(314, 254), (354, 254), (372, 296), (296, 296)], fill="white", sw=3.6))
    # S-II Second Stage + S-IC First Stage Core + Roll-Pattern Bands + 4 Stabilizer Fins!
    s.append(rrect(296, 296, 76, 248, 4, fill="white", sw=4.2))
    for by in (366, 412, 488, 524):
        s.append(line(296, by, 372, by, sw=2.6))
    s.append(poly([(296, 496), (256, 548), (296, 548)], fill="white", sw=3.4))
    s.append(poly([(372, 496), (412, 548), (372, 548)], fill="white", sw=3.4))

    # Red Lattice Mobile Launcher Umbilical Tower Standing Right Next to Saturn V on Same Platform!
    s.append(rrect(164, 114, 66, 444, 3, fill="white", sw=3.6))
    for ky in range(124, 540, 44):
        s.append(line(164, ky, 230, ky + 44, sw=2.0))
        s.append(line(230, ky, 164, ky + 44, sw=2.0))
    for sy in (198, 314, 424):
        s.append(rrect(230, sy, 68, 16, 3, fill="white", sw=2.6))

    # MASSIVE FLAT MOBILE LAUNCHER BASE & GIANT CRAWLER-TRANSPORTER WITH MASSIVE DUAL TRACKS!
    s.append(rrect(104, 558, 392, 48, 5, fill="white", sw=4.2))
    s.append(rrect(134, 606, 332, 34, 4, fill="white", sw=3.8))
    # Two gigantic visible multi-roller crawlerway tank-tread corner trucks!
    for tx in (164, 436):
        s.append(rrect(tx - 68, 636, 136, 68, 30, fill="white", sw=4.4))
        for rx in (tx - 38, tx, tx + 38):
            s.append(oval(rx, 670, 16, 16, fill="white", sw=2.8))
    return s


def draw_83_lunar_roving_buggy():
    """83. Lunar Roving Buggy & Dish — wire-mesh-wheeled Apollo Moon buggy with umbrella dish & Earthrise."""
    s = []
    eng_frame(s, 0)

    # Rising Planet Earth & Starry Lunar Sky Above Cratered Horizon!
    s.append(oval(446, 152, 56, 56, fill="white", sw=3.6))
    s.extend(open_curve([(412, 134), (446, 152), (484, 138)], sw=2.4))
    s.extend(open_curve([(418, 174), (456, 168), (482, 184)], sw=2.4))
    for sx, sy in ((96, 114), (176, 156), (274, 96), (344, 146)):
        s.append(poly(star_pts(sx, sy, 12, 5, 4, 0), fill="white", sw=2.2))

    # Cratered Lunar Mare Hills & Foreground Moon Craters
    s.append(poly(catmull_open([(48, 594), (176, 548), (344, 586), (552, 556)], steps=5) + [(552, 728), (48, 728)], fill="white", sw=3.6))
    s.append(oval(146, 676, 52, 18, fill="white", sw=2.8))
    s.append(oval(434, 686, 68, 22, fill="white", sw=2.8))

    # Signature OPEN UMBRELLA HIGH-GAIN PARABOLIC DISH ANTENNA Mast Front-Right!
    s.append(rrect(418, 326, 14, 168, 3, fill="white", sw=3.2))
    s.append(arc(425, 314, 78, 56, 195, 150, sw=3.8))
    for dx in (-52, -26, 0, 26, 52):
        s.append(line(425, 258, 425 + dx, 314, sw=2.0))
    # Rear Color TV Camera Mast & Low-Gain Whip Antenna (left)
    s.append(rrect(118, 326, 14, 168, 3, fill="white", sw=3.0))
    s.append(rrect(104, 294, 44, 34, 6, fill="white", sw=3.2))
    s.append(oval(148, 311, 10, 10, fill="white", sw=2.6))

    # Lightweight Folding Tubular Aluminum Lunar Buggy Chassis, Dual Astronaut Lawn-Chair Seats & Control T-Stick!
    s.append(rrect(106, 488, 388, 42, 8, fill="white", sw=4.2))
    # Two iconic webbed folding astronaut seats + center joystick console!
    for sx in (184, 286):
        s.append(poly([(sx, 488), (sx - 18, 396), (sx + 6, 396), (sx + 22, 466), (sx + 74, 466), (sx + 74, 488)], fill="white", sw=3.6))
    s.append(rrect(368, 424, 36, 64, 5, fill="white", sw=3.2))
    # Front Lunar Battery Box + Arched Dust Fenders over 4 Open Wire-Mesh Titanium Wheels!
    s.append(rrect(412, 434, 68, 54, 6, fill="white", sw=3.6))
    for wx in (164, 436):
        s.append(arc(wx, 544, 68, 56, 195, 150, sw=3.6))
        spoked_wheel(s, wx, 564, 54, spokes=12, sw=3.6)
        s.append(oval(wx, 564, 38, 38, fill="none", sw=2.2))  # Wire-mesh lattice ring!
    return s


def draw_84_mars_sky_crane_descent():
    """84. Mars Sky-Crane Rover Descent — hovering rocket jetpack lowering 6-wheel Mars rover on cables."""
    s = []
    eng_frame(s, 1)

    # Red Planet Layered Canyon Buttes & Dusty Landing Zone Below!
    s.append(poly([(48, 668), (118, 566), (206, 566), (256, 668)], fill="white", sw=3.2))
    s.append(poly([(376, 668), (444, 548), (528, 548), (552, 668)], fill="white", sw=3.2))
    s.append(rrect(48, 668, 504, 60, 4, fill="white", sw=3.6))

    # HOVERING OCTAGONAL ROCKET SKY-CRANE DESCENT STAGE Firing 4 Angled Thrusters Overhead!
    s.append(rrect(184, 152, 232, 86, 12, fill="white", sw=4.2))
    s.append(rrect(236, 126, 128, 28, 6, fill="white", sw=3.4))
    # Four Outrigger Rocket Thruster Pods Firing Dramatic Exhaust Plumes Outward!
    for side in (-1, 1):
        px = 300 + side * 144
        s.append(poly([
            (300 + side * 116, 174), (px + side * 24, 174), (px + side * 34, 236), (300 + side * 116, 224)
        ], fill="white", sw=3.6))
        # Blazing rocket exhaust flame plumes angled away from rover!
        flame_plume(s, px + side * 14, 236, px + side * 56, 366, width=22, sw=2.8)
        flame_plume(s, px - side * 8, 236, px + side * 14, 326, width=14, sw=2.2)

    # THREE Taut Nylon Bridle Cables Lowering the Six-Wheeled Mars Rover Below!
    for bx, rx in ((224, 214), (300, 300), (376, 386)):
        s.append(line(bx, 238, rx, 456, sw=2.8))

    # SIX-WHEELED NUCLEAR MARS ROVER (Perseverance/Curiosity style) Suspended Mid-Air!
    # Main warm-electronics rover body + Rear RTG Finned Nuclear Power Generator!
    s.append(rrect(186, 456, 228, 84, 8, fill="white", sw=4.2))
    s.append(poly([(186, 466), (134, 434), (124, 476), (186, 514)], fill="white", sw=3.6))  # Finned RTG tail
    # Tall Head-Camera Remote Sensing Mast ("ChemCam" Eye Box!) rising right-top
    s.append(rrect(368, 376, 22, 80, 4, fill="white", sw=3.4))
    s.append(rrect(344, 344, 72, 38, 8, fill="white", sw=3.6))
    s.append(oval(392, 363, 11, 11, fill="white", sw=2.6))
    # Articulated Robotic Sample-Coring Arm tucked front-right
    s.append(ribbon([(414, 496), (476, 476), (484, 536)], [10, 8, 8], fill="white", sw=3.0))
    # Rocker-Bogie Articulated Suspension Legs + SIX Cleated Titanium Rover Wheels!
    s.append(line(204, 540, 174, 608, sw=3.4))
    s.append(line(276, 540, 294, 608, sw=3.4))
    s.append(line(386, 540, 424, 608, sw=3.4))
    for wx in (174, 294, 424):
        spoked_wheel(s, wx, 616, 34, spokes=8, sw=3.4)
    return s


def draw_85_modular_orbital_space_station():
    """85. Modular Orbital Space Station — sprawling ISS silhouette with 8 giant solar wings & modules."""
    s = []
    eng_frame(s, 2)

    # Curved Earth Atmosphere Horizon & Stars Below!
    s.append(arc(300, 1020, 520, 390, 224, 92, sw=3.6))
    for sx, sy in ((84, 114), (516, 114), (96, 614), (504, 614)):
        s.append(poly(star_pts(sx, sy, 12, 5, 4, 0), fill="white", sw=2.2))

    # Central Long Horizontal Integrated Steel Truss Spine Spanning Full Page Width (y=366..404)!
    steel_truss(s, 58, 366, 542, 404, bays=12, sw=2.6)

    # Signature EIGHT COLOSSAL ACCORDION SOLAR-ARRAY WINGS (4 upper, 4 lower)!
    for ax in (84, 152, 408, 476):
        # Upper solar wing
        s.append(rrect(ax, 108, 42, 244, 4, fill="white", sw=3.4))
        s.append(line(ax + 21, 108, ax + 21, 366, sw=2.4))
        for ry in range(138, 348, 30):
            s.append(line(ax, ry, ax + 42, ry, sw=1.8))
        # Lower solar wing
        s.append(rrect(ax, 418, 42, 244, 4, fill="white", sw=3.4))
        s.append(line(ax + 21, 404, ax + 21, 662, sw=2.4))
        for ry in range(448, 658, 30):
            s.append(line(ax, ry, ax + 42, ry, sw=1.8))

    # Central Pressurized Cylindrical Habitat & Laboratory Modules Stacked Along Spine!
    s.append(rrect(268, 224, 64, 344, 14, fill="white", sw=4.2))
    # Cross-axis Harmony/Columbus/Kibo Science Lab Modules + Cupola Dome!
    s.append(rrect(212, 286, 176, 56, 14, fill="white", sw=3.8))
    s.append(rrect(224, 434, 152, 52, 14, fill="white", sw=3.8))
    # Docked Soyuz/Dragon Crew Capsule at Bottom Node + Thermal Radiator Fins!
    s.append(poly([(276, 568), (324, 568), (314, 616), (286, 616)], fill="white", sw=3.4))
    s.append(oval(300, 385, 22, 22, fill="white", sw=3.0))
    return s


def draw_86_reusable_booster_drone_landing():
    """86. Reusable Booster Drone-Ship Landing — orbital rocket descending tail-first onto ocean barge."""
    s = []
    eng_frame(s, 3)

    # Ocean Autonomous Spaceport Drone Ship Barge & Bullseye "X" Landing Pad Floating on Waves!
    s.append(poly([(68, 636), (532, 636), (496, 686), (104, 686)], fill="white", sw=4.2))
    s.append(oval(300, 646, 146, 20, fill="white", sw=3.0))
    s.append(oval(300, 646, 86, 12, fill="white", sw=2.4))
    # Side barge thruster equipment pods
    s.append(rrect(86, 608, 42, 28, 4, fill="white", sw=3.0))
    s.append(rrect(472, 608, 42, 28, 4, fill="white", sw=3.0))
    for wy in (694, 722):
        s.extend(open_curve([(48, wy), (156, wy - 12), (300, wy + 12), (444, wy - 12), (552, wy)], sw=2.6))

    # Blazing Center Retro-Propulsion Landing Burn Flame & Expanding Deck Steam Clouds!
    cloud_scroll(s, 176, 604, 0.95, sw=2.8)
    cloud_scroll(s, 424, 604, 0.95, sw=2.8)
    flame_plume(s, 300, 496, 300, 636, width=36, sw=3.2)

    # Sleek Tall First-Stage Reusable Orbital Booster Descending Vertically (center x=300)!
    s.append(rrect(266, 86, 68, 412, 8, fill="white", sw=4.4))
    # Hollow interstage collar at top + Signature Deployed Waffle Titanium Grid Fins!
    s.append(rrect(266, 86, 68, 56, 4, fill="white", sw=3.6))
    for side in (-1, 1):
        gx = 300 + side * 66
        s.append(rrect(gx - 28, 114, 56, 44, 4, fill="white", sw=3.2))
        s.append(line(gx - 10, 114, gx - 10, 158, sw=1.8))
        s.append(line(gx + 10, 114, gx + 10, 158, sw=1.8))
        s.append(line(gx - 28, 136, gx + 28, 136, sw=1.8))

    # FOUR UNFOLDED CARBON-FIBER TELESCOPING LANDING LEGS Flaring Outward at Base!
    for side in (-1, 1):
        s.append(poly([
            (300 + side * 34, 444), (300 + side * 124, 566),
            (300 + side * 102, 574), (300 + side * 34, 494)
        ], fill="white", sw=3.8))
        # Upper telescoping pneumatic deployment strut
        s.append(line(300 + side * 34, 376, 300 + side * 98, 534, sw=3.2))
    # Vertical raceway cable tunnel + engine bell cluster
    s.append(rrect(294, 148, 12, 344, 3, fill="white", sw=2.4))
    return s


def draw_87_deep_space_radio_dish():
    """87. Deep-Space Parabolic Radio Dish — 70-meter lattice dish antenna aiming toward ringed Saturn."""
    s = []
    eng_frame(s, 0)

    # Ringed Saturn & Starfield High in Upper-Right Sky!
    s.append(oval(466, 134, 30, 30, fill="white", sw=3.2))
    s.append(rot_oval(466, 134, 68, 18, -22, fill="none", sw=3.0))
    for sx, sy in ((96, 118), (186, 94), (336, 96), (514, 246)):
        s.append(poly(star_pts(sx, sy, 13, 5, 4, 0), fill="white", sw=2.2))

    # Concrete Azimuth Gear Turret Pedestal & Ground Control Bunker at Bottom!
    s.append(rrect(48, 676, 504, 52, 4, fill="white", sw=3.4))
    s.append(poly([(164, 676), (196, 488), (356, 488), (388, 676)], fill="white", sw=4.2))
    s.append(rrect(218, 534, 116, 92, 6, fill="white", sw=3.0))
    # Huge semicircular toothed elevation gear sector driving dish tilt!
    s.append(arc(276, 444, 78, 78, 20, 140, sw=4.0))

    # Signature GIGANTIC STEERABLE PARABOLIC REFLECTOR DISH Angled -36 Degrees Skyward!
    # Tilted elliptical parabolic bowl + ribbed radial lattice backing truss!
    s.append(rot_oval(276, 314, 186, 76, -34, fill="white", sw=4.6))
    s.append(rot_oval(276, 314, 146, 54, -34, fill="white", sw=2.8))
    s.append(rot_oval(276, 314, 88, 30, -34, fill="white", sw=2.4))
    # Radial parabolic reflector panel ribs
    for k in range(8):
        a = math.radians(k * 45)
        rx = 186 * math.cos(a)
        ry = 76 * math.sin(a)
        ang = math.radians(-34)
        px = 276 + rx * math.cos(ang) - ry * math.sin(ang)
        py = 314 + rx * math.sin(ang) + ry * math.cos(ang)
        s.append(line(276, 314, px, py, sw=2.0))

    # Iconic Tall Tripod Quadrupod Feed-Horn Receiver Boom Projecting Out Toward Saturn!
    fx, fy = 366, 204
    s.append(line(184, 376, fx, fy, sw=3.2))
    s.append(line(366, 254, fx, fy, sw=3.2))
    s.append(line(256, 314, fx, fy, sw=3.2))
    s.append(oval(fx, fy, 22, 22, fill="white", sw=3.4))
    # Radio signal arcs beaming outward toward deep space!
    s.append(arc(fx + 22, fy - 18, 34, 34, -70, 90, sw=2.4))
    s.append(arc(fx + 22, fy - 18, 58, 58, -70, 90, sw=2.2))
    return s


def draw_88_interplanetary_solar_sail():
    """88. Interplanetary Solar Sail Probe — four colossal diamond reflective mylar sail quadrants."""
    s = []
    eng_frame(s, 1)

    # Radiant Sun Disc in Top-Left Corner Beaming Photon Wind Rays Across Sail!
    s.append(oval(118, 122, 34, 34, fill="white", sw=3.2))
    for k in range(8):
        a = math.radians(k * 45)
        s.append(line(118 + math.cos(a) * 42, 122 + math.sin(a) * 42, 118 + math.cos(a) * 60, 122 + math.sin(a) * 60, sw=2.2))

    # Signature FOUR COLOSSAL TRIANGULAR/DIAMOND SOLAR SAIL QUADRANTS Stretching Corner-to-Corner!
    scx, scy = 300, 412
    # Four huge sail membranes between crossed diagonal carbon-fiber spars!
    quads = [
        [(scx, scy), (104, 216), (300, 126), (496, 216)],  # Top sail quadrant
        [(scx, scy), (496, 216), (546, 412), (496, 608)],  # Right sail quadrant
        [(scx, scy), (496, 608), (300, 698), (104, 608)],  # Bottom sail quadrant
        [(scx, scy), (104, 608), (54, 412), (104, 216)],   # Left sail quadrant
    ]
    for q in quads:
        s.append(poly(q, fill="white", sw=3.8))
    # Concentric rip-stop mylar panel seam chevrons inside every quadrant!
    for frac in (0.35, 0.65):
        pts = [
            (scx + (300 - scx) * frac, scy + (126 - scy) * frac),
            (scx + (496 - scx) * frac, scy + (216 - scy) * frac),
            (scx + (546 - scx) * frac, scy + (412 - scy) * frac),
            (scx + (496 - scx) * frac, scy + (608 - scy) * frac),
            (scx + (300 - scx) * frac, scy + (698 - scy) * frac),
            (scx + (104 - scx) * frac, scy + (608 - scy) * frac),
            (scx + (54 - scx) * frac, scy + (412 - scy) * frac),
            (scx + (104 - scx) * frac, scy + (216 - scy) * frac),
        ]
        s.append(poly(pts, fill="none", sw=2.2))

    # Four Heavy Crossed Diagonal Carbon-Fiber Deployment Booms!
    s.append(line(96, 208, 504, 616, sw=4.4))
    s.append(line(504, 208, 96, 616, sw=4.4))

    # Central Octagonal Deep-Space Probe Core + High-Gain Dish + Star Tracker Lenses!
    s.append(poly(reg_poly(scx, scy, 58, 8, 22.5), fill="white", sw=4.2))
    s.append(oval(scx, scy, 32, 32, fill="white", sw=3.2))
    s.append(oval(scx, scy, 14, 14, fill="white", sw=2.4))
    return s


def draw_89_rotating_space_wheel_habitat():
    """89. Rotating Space Wheel Habitat — classic von Braun spoked torus centrifuge space station."""
    s = []
    eng_frame(s, 2)

    # Background Stars & Crescent Planet
    s.append(crescent_moon_poly(104, 126, 32, sw=2.8))
    for sx, sy in ((496, 114), (484, 668), (112, 676)):
        s.append(poly(star_pts(sx, sy, 14, 6, 4, 0), fill="white", sw=2.2))

    # MASSIVE SYMMETRICAL SPOKED TORUS CENTRIFUGE HABITAT RING (center 300, 400)!
    cx, cy = 300, 400
    s.append(oval(cx, cy, 234, 234, fill="white", sw=4.6))
    s.append(oval(cx, cy, 174, 174, fill="white", sw=4.2))
    # 16 Modular Pressurized Habitat Sections & Viewport Windows Around Outer Ring!
    for k in range(16):
        a = math.radians(k * 22.5)
        s.append(line(cx + math.cos(a) * 174, cy + math.sin(a) * 174, cx + math.cos(a) * 234, cy + math.sin(a) * 234, sw=2.8))
        ma = math.radians(k * 22.5 + 11.25)
        s.append(oval(cx + math.cos(ma) * 204, cy + math.sin(ma) * 204, 10, 10, fill="white", sw=2.2))

    # FOUR Heavy Pressurized Elevator Transfer Spokes Connecting Outer Ring to Zero-G Hub!
    for k in range(4):
        a = math.radians(k * 90 + 45)
        nx, ny = -math.sin(a) * 18, math.cos(a) * 18
        s.append(poly([
            (cx + math.cos(a) * 58 + nx, cy + math.sin(a) * 58 + ny),
            (cx + math.cos(a) * 174 + nx, cy + math.sin(a) * 174 + ny),
            (cx + math.cos(a) * 174 - nx, cy + math.sin(a) * 174 - ny),
            (cx + math.cos(a) * 58 - nx, cy + math.sin(a) * 58 - ny),
        ], fill="white", sw=3.6))
        s.append(line(cx + math.cos(a) * 62, cy + math.sin(a) * 62, cx + math.cos(a) * 170, cy + math.sin(a) * 170, sw=2.2))

    # Central Zero-G Docking Hub Sphere + Approaching Space Shuttle Pod!
    s.append(oval(cx, cy, 66, 66, fill="white", sw=4.2))
    s.append(oval(cx, cy, 38, 38, fill="white", sw=3.0))
    s.append(poly(star_pts(cx, cy, 24, 11, 6, 0), fill="white", sw=2.4))
    return s


def draw_90_heavy_lift_triple_core_rocket():
    """90. Heavy-Lift Triple-Core Rocket — triple-booster launch stack blasting off from flame trench."""
    s = []
    eng_frame(s, 3)

    # Massive Billowing White Launch Exhaust Plumes Roaring Left & Right Out of Flame Trench!
    cloud_scroll(s, 134, 676, 1.35, sw=3.2)
    cloud_scroll(s, 466, 676, 1.35, sw=3.2)
    cloud_scroll(s, 300, 696, 1.25, sw=3.2)
    # Three Blazing White-Hot Rocket Thrust Plumes!
    for rx in (212, 300, 388):
        flame_plume(s, rx, 514, rx, 668, width=32, sw=3.0)

    # Twin Side Heavy Boosters (x=212 & x=388) with Aerodynamic Nose Cones & Folded Landing Legs!
    for bx in (212, 388):
        s.append(smooth_poly([
            (bx, 186), (bx + 32, 246), (bx + 32, 514), (bx - 32, 514), (bx - 32, 246)
        ], fill="white", sw=4.2))
        # Structural interstage & folded carbon landing leg fairings
        s.append(line(bx - 32, 266, bx + 32, 266, sw=2.6))
        s.append(poly([(bx - 24, 412), (bx, 396), (bx + 24, 412), (bx + 30, 514), (bx - 30, 514)], fill="white", sw=2.8))

    # Tall Central Core Rocket Stage & Oversized Bulbous Payload Fairing Nose Cone (x=300)!
    s.append(rrect(264, 214, 72, 300, 6, fill="white", sw=4.4))
    # Bulbous Clam-Shell Payload Fairing Crowning Top!
    s.append(smooth_poly([
        (300, 64), (344, 134), (344, 214), (336, 232), (264, 232), (256, 214), (256, 134)
    ], fill="white", sw=4.4))
    s.append(line(300, 68, 300, 230, sw=2.4))  # Payload fairing split seam
    # Heavy horizontal structural cross-struts binding all 3 rocket cores together!
    s.append(rrect(240, 294, 120, 16, 3, fill="white", sw=3.0))
    s.append(rrect(240, 456, 120, 16, 3, fill="white", sw=3.0))

    # Flanking Retracted Launch Pad Strongback Towers on Left & Right Edges
    s.append(poly([(58, 728), (74, 412), (118, 412), (134, 728)], fill="white", sw=3.2))
    s.append(poly([(466, 728), (482, 412), (526, 412), (542, 728)], fill="white", sw=3.2))
    return s


# =============================================================================
# 91–100: ICONIC BRIDGES, CANALS & MEGA-STRUCTURES
# =============================================================================

def draw_91_twin_tower_suspension_bridge():
    """91. Twin-Tower Suspension Bridge — Art Deco tiered steel towers & sweeping parabolic main cables."""
    s = []
    eng_frame(s, 0)

    # Distant Bay Horizon, Sun Disc & Sailing Yachts Passing Below Bridge!
    s.append(oval(300, 152, 42, 42, fill="white", sw=3.0))
    for wy in (646, 688):
        s.extend(open_curve([(48, wy), (156, wy - 14), (300, wy + 14), (444, wy - 14), (552, wy)], sw=2.8))

    # Sweeping Parabolic Main Suspension Cables + 14 Vertical Suspender Ropes!
    # Center parabolic main span curve from (148, 124) down to (300, 444) up to (452, 124)
    pts_mid = []
    for k in range(13):
        t = k / 12.0
        x = 148 + t * 304
        y = 124 + 320 * (1.0 - (2.0 * t - 1.0) ** 2)
        pts_mid.append((x, y))
        if 0 < k < 12:
            s.append(line(x, y, x, 468, sw=2.0))
    for i in range(len(pts_mid) - 1):
        s.append(line(pts_mid[i][0], pts_mid[i][1], pts_mid[i + 1][0], pts_mid[i + 1][1], sw=4.0))
    # Outer back-span cables sloping to bridge edges!
    s.append(line(48, 468, 148, 124, sw=4.0))
    s.append(line(452, 124, 552, 468, sw=4.0))
    for sx in (76, 104, 496, 524):
        sy = 468 - (abs(sx - 48) if sx < 300 else abs(552 - sx)) * 3.44
        s.append(line(sx, sy, sx, 468, sw=2.0))

    # TWIN ART DECO TIERED STEEL SUSPENSION TOWERS Rising Above Concrete Piers (x=148 & x=452)!
    for tx in (148, 452):
        # Twin vertical steel tower legs
        s.append(rrect(tx - 38, 124, 24, 522, 3, fill="white", sw=3.6))
        s.append(rrect(tx + 14, 124, 24, 522, 3, fill="white", sw=3.6))
        # Four Art Deco stepped horizontal cross-struts linking tower legs!
        for cy in (152, 236, 326, 412, 544):
            s.append(rrect(tx - 38, cy, 76, 22, 3, fill="white", sw=3.2))
        # Concrete fender pier base
        s.append(rrect(tx - 52, 616, 104, 46, 6, fill="white", sw=3.8))

    # Full-Width Steel Truss Roadway Deck + Little Sailboat Crossing Underneath!
    steel_truss(s, 48, 468, 552, 504, bays=12, sw=2.6)
    s.append(poly([(272, 624), (328, 624), (318, 644), (282, 644)], fill="white", sw=2.8))
    s.append(poly([(300, 624), (300, 556), (334, 614)], fill="white", sw=2.6))
    return s


def draw_92_raised_bascule_drawbridge():
    """92. Raised Bascule Drawbridge Towers — twin Gothic stone towers with roadway raised 45° for tall ship."""
    s = []
    eng_frame(s, 1)

    # Twin High Pedestrian Suspension Skywalks Linking Left & Right Gothic Bridge Towers!
    steel_truss(s, 174, 224, 426, 266, bays=6, sw=2.6)
    # Suspension side chains dropping gracefully to outer riverbanks
    s.extend(open_curve([(48, 466), (96, 376), (126, 246)], sw=3.4))
    s.extend(open_curve([(552, 466), (504, 376), (474, 246)], sw=3.4))

    # TWIN VICTORIAN GOTHIC STONE BRIDGE TOWERS WITH CONICAL TURRET ROOFS!
    for tx in (148, 452):
        s.append(rrect(tx - 44, 196, 88, 434, 4, fill="white", sw=4.2))
        # Steep Gothic spire roof + twin corner turret pinnacles
        s.append(poly([(tx - 48, 198), (tx, 96), (tx + 48, 198)], fill="white", sw=4.0))
        s.append(poly([(tx - 52, 206), (tx - 38, 148), (tx - 24, 206)], fill="white", sw=2.8))
        s.append(poly([(tx + 24, 206), (tx + 38, 148), (tx + 52, 206)], fill="white", sw=2.8))
        # Gothic arched windows & roadway portal arch
        for wy in (276, 366):
            s.append(rrect(tx - 18, wy, 36, 56, 16, fill="white", sw=2.8))
        s.append(rrect(tx - 26, 488, 52, 86, 22, fill="white", sw=3.2))
        # Massive stone pier base
        s.append(rrect(tx - 56, 616, 112, 54, 6, fill="white", sw=3.8))

    # Side Fixed Bridge Decks + Signature TWIN COUNTERWEIGHTED BASCULE LEAVES RAISED 45°!
    s.append(rrect(48, 548, 60, 26, 3, fill="white", sw=3.6))
    s.append(rrect(492, 548, 60, 26, 3, fill="white", sw=3.6))
    s.append(poly([(188, 554), (274, 424), (294, 438), (206, 574)], fill="white", sw=4.0))
    s.append(poly([(412, 554), (326, 424), (306, 438), (394, 574)], fill="white", sw=4.0))

    # Tall Sailing Vessel Passing Cleanly Through Raised Drawbridge Center!
    s.append(poly([(256, 624), (344, 624), (328, 662), (272, 662)], fill="white", sw=3.4))
    s.append(line(300, 624, 300, 496, sw=3.0))
    s.append(poly([(300, 506), (344, 594), (300, 594)], fill="white", sw=2.8))
    for wy in (668, 704):
        s.extend(open_curve([(48, wy), (156, wy - 12), (300, wy + 12), (444, wy - 12), (552, wy)], sw=2.8))
    return s


def draw_93_triple_diamond_cantilever_bridge():
    """93. Triple-Diamond Cantilever Bridge — iconic Forth-style riveted tubular steel cantilever spans."""
    s = []
    eng_frame(s, 2)

    # Estuary Water Waves & Stone Masonry Caisson Piers Below!
    for wy in (636, 684):
        s.extend(open_curve([(48, wy), (156, wy - 14), (300, wy + 14), (444, wy - 14), (552, wy)], sw=2.8))

    # Iconic TWIN GIGANTIC RIVETED TUBULAR STEEL CANTILEVER DIAMOND TOWERS!
    for cx in (176, 424):
        # Twin masonry water caisson piers
        s.append(rrect(cx - 56, 566, 34, 86, 4, fill="white", sw=3.6))
        s.append(rrect(cx + 22, 566, 34, 86, 4, fill="white", sw=3.6))
        # Massive Diamond Cantilever Superstructure (wide arched base + peaked diamond top!)
        s.append(poly([
            (cx - 126, 412), (cx - 42, 186), (cx + 42, 186), (cx + 126, 412),
            (cx + 42, 566), (cx - 42, 566)
        ], fill="white", sw=4.4))
        # Bold internal tubular X-bracing diagonals & vertical center struts!
        s.append(line(cx - 42, 186, cx + 42, 566, sw=3.4))
        s.append(line(cx + 42, 186, cx - 42, 566, sw=3.4))
        s.append(line(cx - 42, 186, cx - 42, 566, sw=3.4))
        s.append(line(cx + 42, 186, cx + 42, 566, sw=3.4))
        # Cantilever outer triangular brace ribs
        s.append(line(cx - 84, 300, cx - 42, 412, sw=2.8))
        s.append(line(cx + 84, 300, cx + 42, 412, sw=2.8))
        s.append(line(cx - 84, 490, cx - 42, 412, sw=2.8))
        s.append(line(cx + 84, 490, cx + 42, 412, sw=2.8))

    # Horizontal Steel Railway Viaduct Deck Piercing Straight Through Both Diamond Spans!
    steel_truss(s, 48, 396, 552, 434, bays=12, sw=2.8)
    # Express Passenger Train Crossing Center Suspended Span!
    for tx in (218, 314):
        s.append(rrect(tx, 356, 86, 40, 6, fill="white", sw=3.4))
        for wx in range(tx + 12, tx + 74, 22):
            s.append(rrect(wx, 366, 14, 16, 3, fill="white", sw=2.2))
    return s


def draw_94_alpine_gondola_cableway():
    """94. Alpine Gondola Cableway Tower — towering steel ski-lift pylon & panoramic hanging glass cabin."""
    s = []
    eng_frame(s, 3)

    # Jagged Snow-Capped Alpine Peaks Backdrop
    s.append(poly([(48, 728), (186, 266), (324, 548), (476, 198), (552, 444), (552, 728)], fill="white", sw=3.4))

    # Towering Tapered Steel Lattice Cableway Pylon Tower Perched on Right Ridge (x=426)!
    s.append(poly([(374, 728), (414, 198), (456, 198), (496, 728)], fill="white", sw=4.0))
    for ky in range(218, 700, 64):
        frac = (ky - 198) / 530.0
        hw = 21 + frac * 40
        s.append(line(435 - hw, ky, 435 + hw, ky + 64, sw=2.4))
        s.append(line(435 + hw, ky, 435 - hw, ky + 64, sw=2.4))
        s.append(line(435 - hw, ky, 435 + hw, ky, sw=2.4))
    # Wide Horizontal Steel Sheave-Wheel Crossarm atop Tower!
    s.append(rrect(324, 184, 218, 28, 6, fill="white", sw=3.8))
    for sx in (348, 382, 488, 522):
        s.append(oval(sx, 184, 14, 14, fill="white", sw=2.8))

    # Slanted Heavy Steel Track & Haulage Cables Descending Across Mountain Gorge!
    s.append(line(48, 344, 552, 134, sw=3.6))
    s.append(line(48, 376, 552, 166, sw=2.6))

    # Signature PANORAMIC HANGING GLASS ALPINE AERIAL TRAMWAY CABIN Swinging Left-Center!
    # 8-wheel overhead track carriage + long curved steel hanger arm!
    s.append(poly([(164, 286), (264, 244), (274, 268), (174, 310)], fill="white", sw=3.6))
    s.append(ribbon([(220, 286), (220, 404)], [10, 10], fill="white", sw=3.6))
    # Big octagonal panoramic ski-gondola passenger cabin!
    s.append(smooth_poly([
        (114, 434), (144, 404), (296, 404), (326, 434),
        (326, 576), (296, 608), (144, 608), (114, 576)
    ], fill="white", sw=4.4))
    for wx in (134, 194, 254):
        s.append(rrect(wx, 424, 50, 96, 8, fill="white", sw=3.0))
    # Side exterior ski & snowboard rack baskets + Swiss emblem
    s.append(rrect(94, 466, 20, 92, 5, fill="white", sw=3.0))
    s.append(rrect(326, 466, 20, 92, 5, fill="white", sw=3.0))
    return s


def draw_95_panama_canal_lock_gate():
    """95. Panama Canal Miter Lock Gate — stepped concrete canal walls, miter doors & passing freighter."""
    s = []
    eng_frame(s, 0)

    # Perspective Stepped Concrete Panama Canal Chamber Walls Flanking Left & Right!
    s.append(poly([(48, 176), (218, 254), (176, 728), (48, 728)], fill="white", sw=4.2))
    s.append(poly([(552, 176), (382, 254), (424, 728), (552, 728)], fill="white", sw=4.2))
    # Canal tow-track railways & twin Electric "Mule" Towing Locomotives pulling ship along walls!
    for side in (-1, 1):
        mx = 300 + side * 194
        s.append(rrect(mx - 24, 476, 48, 72, 8, fill="white", sw=3.4))
        s.append(line(mx - side * 24, 512, 300 + side * 72, 434, sw=2.4))  # Towing steel hawser cable!
    # Concrete lock control house perched top-left
    s.append(rrect(62, 126, 114, 78, 6, fill="white", sw=3.4))
    s.append(rrect(78, 144, 82, 28, 4, fill="white", sw=2.4))

    # Signature COLOSSAL ANGLED STEEL MITER LOCK GATES Opening Wide at Bottom Foreground!
    s.append(poly([(176, 548), (278, 594), (278, 728), (176, 728)], fill="white", sw=4.2))
    s.append(poly([(424, 548), (322, 594), (322, 728), (424, 728)], fill="white", sw=4.2))
    for gy in (604, 646, 688):
        s.append(line(176, gy, 278, gy + 20, sw=2.4))
        s.append(line(424, gy, 322, gy + 20, sw=2.4))

    # Giant Panamax Cargo Ship Gliding Straight Through Narrow Lock Chamber!
    s.append(smooth_poly([
        (228, 366), (372, 366), (366, 514), (300, 566), (234, 514)
    ], fill="white", sw=4.4))
    s.append(rrect(246, 266, 108, 104, 6, fill="white", sw=3.8))  # High bridge tower
    s.append(rrect(262, 284, 76, 24, 4, fill="white", sw=2.6))
    # Stacked cargo hatches on forward ship deck
    for cy in (394, 444):
        s.append(rrect(254, cy, 92, 36, 4, fill="white", sw=2.8))
    return s


def draw_96_rotating_wheel_boat_lift():
    """96. Rotating Wheel Canal Boat Lift — Falkirk-style gigantic rotating gear arm lifting two boats."""
    s = []
    eng_frame(s, 1)

    # Elevated Upper Concrete Aqueduct Canal Approach Pier (left-top) & Lower Canal Basin (bottom)!
    s.append(rrect(48, 224, 152, 46, 4, fill="white", sw=3.8))
    s.append(rrect(76, 270, 32, 386, 4, fill="white", sw=3.4))
    s.append(rrect(48, 656, 504, 72, 4, fill="white", sw=3.6))

    # Giant Central Structural Axle Support Tower Column
    s.append(poly([(264, 656), (278, 412), (322, 412), (336, 656)], fill="white", sw=4.0))

    # Signature GIGANTIC SYMMETRICAL TWIN-ARM ROTATING BOAT-LIFT WHEEL (center 300, 412)!
    cx, cy = 300, 412
    # Sculpted curved double-ended Celtic-axe steel rotating wheel frame tilted 24 degrees!
    ang = math.radians(22)
    ca, sa = math.cos(ang), math.sin(ang)
    def wp(u, v):
        return (cx + u * ca - v * sa, cy + u * sa + v * ca)

    # Outer concentric structural wheel rings + twin flared caisson-cradle arms!
    s.append(oval(cx, cy, 134, 134, fill="white", sw=3.4))
    s.append(smooth_poly([
        wp(-88, -214), wp(88, -214), wp(52, -74), wp(52, 74),
        wp(88, 214), wp(-88, 214), wp(-52, 74), wp(-52, -74)
    ], fill="white", sw=4.4))
    # Central colossal toothed bull-gear axle hub
    s.append(poly(star_pts(cx, cy, 56, 44, 14, 0), fill="white", sw=3.4))
    s.append(oval(cx, cy, 28, 28, fill="white", sw=2.8))

    # TWO LEVEL HORIZONTAL WATER-FILLED BOAT CAISSON GONDOLAS Holding Floating Canal Boats!
    for gx, gy in (wp(0, -172), wp(0, 172)):
        s.append(oval(gx, gy, 56, 56, fill="white", sw=3.8))
        # Level horizontal water trough + little canal boat riding level inside!
        s.append(rrect(gx - 42, gy - 12, 84, 34, 8, fill="white", sw=3.4))
        s.append(poly([(gx - 28, gy - 12), (gx + 28, gy - 12), (gx + 18, gy - 26), (gx - 18, gy - 26)], fill="white", sw=2.6))
    return s


def draw_97_concrete_arch_hydro_dam():
    """97. Concrete Arch Hydroelectric Dam — monumental curved canyon dam with spillways & powerhouse."""
    s = []
    eng_frame(s, 2)

    # Steep Sheer Rocky Canyon Cliffs Framing Dam Left & Right!
    s.append(poly([(48, 126), (174, 214), (206, 588), (48, 728)], fill="white", sw=4.0))
    s.append(poly([(552, 126), (426, 214), (394, 588), (552, 728)], fill="white", sw=4.0))

    # Twin Tall Cylindrical Art Deco Reservoir Intake Towers Rising Behind Dam Crest!
    for ix in (218, 382):
        s.append(rrect(ix - 20, 134, 40, 118, 6, fill="white", sw=3.4))
        s.append(rrect(ix - 26, 124, 52, 16, 4, fill="white", sw=3.0))
        for fy in (152, 176, 200):
            s.append(line(ix - 18, fy, ix + 18, fy, sw=2.0))

    # MONUMENTAL CURVED CONCRETE ARCH HYDROELECTRIC DAM WALL!
    s.append(smooth_poly([
        (144, 236), (300, 276), (456, 236),
        (414, 588), (300, 616), (186, 588)
    ], fill="white", sw=4.6))
    # Roadway parapet crest + vertical concrete monolith pour joints curving down face!
    s.extend(open_curve([(148, 266), (300, 304), (452, 266)], sw=3.2))
    for rx in (214, 256, 300, 344, 386):
        s.append(line(rx, 274 + (1.0 - abs(rx - 300) / 150.0) * 24, rx + (300 - rx) * 0.14, 598, sw=2.4))

    # Gushing Arching Spillway Waterfalls & Mist Plumes Pouring Into Powerhouse Tailrace!
    s.append(ribbon([(256, 424), (242, 544), (236, 668)], [16, 22, 28], fill="white", sw=3.0))
    s.append(ribbon([(344, 424), (358, 544), (364, 668)], [16, 22, 28], fill="white", sw=3.0))
    # Hydroelectric Turbine Powerhouse Building Flanking Canyon River Floor!
    s.append(rrect(164, 588, 272, 76, 6, fill="white", sw=3.8))
    for wx in (188, 236, 284, 332, 380):
        s.append(rrect(wx, 606, 28, 42, 6, fill="white", sw=2.6))
    cloud_scroll(s, 300, 694, 1.15, sw=2.8)
    return s


def draw_98_offshore_jackup_wind_rig():
    """98. Offshore Jack-Up Wind Turbine Rig — four-legged jack-up barge installing sea wind turbine."""
    s = []
    eng_frame(s, 3)

    # Choppy North Sea Waves Below Elevated Jack-Up Hull!
    for wy in (624, 672, 716):
        s.extend(open_curve([(48, wy), (156, wy - 16), (266, wy + 14), (386, wy - 16), (552, wy)], sw=3.0))

    # THREE Towering Open-Lattice Steel Jack-Up Spud Legs Extending Far Above Deck Down Into Seabed!
    for lx in (96, 214, 344):
        s.append(rrect(lx - 18, 134, 36, 514, 3, fill="white", sw=3.6))
        for ky in range(148, 626, 42):
            s.append(line(lx - 18, ky, lx + 18, ky + 42, sw=2.0))
            s.append(line(lx + 18, ky, lx - 18, ky + 42, sw=2.0))

    # Elevated Heavy Steel Jack-Up Marine Barge Hull Suspended High Above Ocean Waves!
    s.append(rrect(68, 466, 308, 72, 8, fill="white", sw=4.4))
    # Forward crew accommodation block & bow helipad
    s.append(rrect(118, 396, 86, 70, 6, fill="white", sw=3.6))
    s.append(rrect(128, 412, 66, 22, 4, fill="white", sw=2.4))

    # Heavy Pedestal Marine Crane on Jack-Up Stern Lifting Giant Offshore Wind Turbine Nacelle!
    s.append(rrect(276, 396, 52, 70, 6, fill="white", sw=3.6))
    s.append(poly([(298, 404), (446, 152), (474, 170), (326, 424)], fill="white", sw=3.8))
    s.append(line(460, 166, 460, 276, sw=2.6))

    # Giant Offshore Wind Turbine Monopile & Rotating Blades Being Assembled Right Side!
    s.append(poly([(444, 636), (452, 294), (474, 294), (482, 636)], fill="white", sw=4.0))
    s.append(rrect(434, 266, 58, 34, 8, fill="white", sw=3.6))  # Turbine generator nacelle!
    s.append(oval(484, 283, 14, 14, fill="white", sw=3.2))
    for k in range(3):
        a = math.radians(k * 120 - 30)
        s.append(ribbon([(484, 283), (484 + math.cos(a) * 66, 283 + math.sin(a) * 66)], [9, 3], fill="white", sw=2.8))
    return s


def draw_99_cast_iron_lighthouse_pier():
    """99. Cast-Iron Lighthouse & Foghorn Pier — banded coastal lighthouse with Fresnel glass lantern."""
    s = []
    eng_frame(s, 0)

    # Radiant Sweeping Lighthouse Beams Piercing Night Sky Left & Right!
    s.append(poly([(276, 176), (52, 104), (52, 246), (276, 198)], fill="white", sw=2.4))
    s.append(poly([(324, 176), (548, 104), (548, 246), (324, 198)], fill="white", sw=2.4))

    # Tall Tapered Banded Coastal Lighthouse Tower Centered (x=300)!
    s.append(poly([(236, 588), (264, 256), (336, 256), (364, 588)], fill="white", sw=4.4))
    # Iconic horizontal striped coastal paint bands & stacked stair windows!
    for by in (324, 392, 460, 526):
        frac = (by - 256) / 332.0
        hw = 36 + frac * 28
        s.append(line(300 - hw, by, 300 + hw, by, sw=3.0))
    for wy in (286, 356, 424, 492):
        s.append(rrect(288, wy, 24, 30, 8, fill="white", sw=2.8))

    # Cantilevered Wrought-Iron Gallery Balcony, Glass Fresnel Lens Lantern Room & Domed Cupola!
    s.append(rrect(244, 232, 112, 24, 5, fill="white", sw=3.6))
    for rx in range(256, 350, 18):
        s.append(line(rx, 212, rx, 232, sw=2.2))
    s.append(line(248, 212, 352, 212, sw=2.6))
    # Glass Fresnel lantern room + giant prism lens core + domed copper roof & weathervane!
    s.append(rrect(264, 148, 72, 84, 6, fill="white", sw=3.8))
    s.append(oval(300, 188, 24, 28, fill="white", sw=2.8))
    s.append(line(282, 148, 282, 232, sw=2.2))
    s.append(line(318, 148, 318, 232, sw=2.2))
    s.append(arc(300, 152, 40, 42, 180, 180, sw=3.8))
    s.append(line(300, 110, 300, 74, sw=3.0))
    s.append(oval(300, 72, 8, 8, fill="white", sw=2.4))

    # Keeper's Stone Foghorn Cottage, Masonry Seawall Breakwater Pier & Crashing Ocean Spray!
    s.append(rrect(112, 504, 128, 84, 4, fill="white", sw=3.6))
    s.append(poly([(100, 506), (176, 444), (248, 506)], fill="white", sw=3.6))
    s.append(rrect(144, 534, 44, 34, 4, fill="white", sw=2.6))
    # Massive Masonry Breakwater Pier + Crashing Waves
    s.append(rrect(68, 588, 464, 78, 8, fill="white", sw=4.2))
    for wy in (656, 698):
        s.extend(open_curve([(48, wy), (156, wy - 18), (266, wy + 16), (386, wy - 18), (552, wy)], sw=3.2))
    return s


def draw_100_grand_observation_ferris_wheel():
    """100. Grand Observation Ferris Wheel — cantilevered 16-capsule waterfront wheel on twin A-frames."""
    s = []
    eng_frame(s, 1)

    # Waterfront Promenade Pier Deck & Sparkling River Reflections Below!
    s.append(rrect(48, 636, 504, 34, 4, fill="white", sw=3.8))
    for wy in (694, 722):
        s.extend(open_curve([(52, wy), (168, wy - 12), (300, wy + 12), (432, wy - 12), (548, wy)], sw=2.6))

    # Twin Heavy Angled Tubular Steel A-Frame Support Legs Anchoring Central Hub!
    wcx, wcy = 300, 356
    s.append(poly([(144, 636), (284, 344), (316, 344), (192, 636)], fill="white", sw=4.0))
    s.append(poly([(456, 636), (316, 344), (284, 344), (408, 636)], fill="white", sw=4.0))
    # Boarding platform pavilion centered under wheel
    s.append(rrect(224, 588, 152, 48, 8, fill="white", sw=3.6))

    # ENORMOUS CANTILEVERED TRUSS STEEL OBSERVATION WHEEL (r=214) WITH 16 GLASS PODS!
    s.append(oval(wcx, wcy, 214, 214, fill="none", sw=4.6))
    s.append(oval(wcx, wcy, 186, 186, fill="none", sw=3.6))
    s.append(oval(wcx, wcy, 128, 128, fill="none", sw=2.4))

    # 16 Radial Tension Cable Spokes + 16 External Glass Observation Passenger Capsules!
    for k in range(16):
        a = math.radians(k * 22.5)
        s.append(line(wcx + math.cos(a) * 34, wcy + math.sin(a) * 34, wcx + math.cos(a) * 214, wcy + math.sin(a) * 214, sw=2.2))
        # Truss chord zig-zag between inner & outer rim
        a_next = math.radians((k + 1) * 22.5)
        s.append(line(wcx + math.cos(a) * 186, wcy + math.sin(a) * 186, wcx + math.cos(a_next) * 214, wcy + math.sin(a_next) * 214, sw=2.0))
        # External oval panoramic glass passenger capsule mounted around rim!
        px = wcx + math.cos(a) * 226
        py = wcy + math.sin(a) * 226
        s.append(oval(px, py, 19, 13, fill="white", sw=2.8))
        s.append(line(px - 16, py, px + 16, py, sw=1.8))

    # Giant Central Engineered Steel Hub Spindle & Starburst Flange
    s.append(oval(wcx, wcy, 44, 44, fill="white", sw=4.2))
    s.append(poly(star_pts(wcx, wcy, 30, 14, 8, 0), fill="white", sw=2.6))
    s.append(oval(wcx, wcy, 12, 12, fill="white", sw=2.2))
    return s


PART_2B_ITEMS = [
    ("Super-Transporter Cargo Beluga", "Heavy Aviation & Rotorcraft", draw_76_super_transporter_beluga),
    ("Tandem-Rotor Heavy-Lift Chinook", "Heavy Aviation & Rotorcraft", draw_77_tandem_rotor_chinook),
    ("Twin-Boom Heavy Cargo Airlifter", "Heavy Aviation & Rotorcraft", draw_78_twin_boom_cargo_airlifter),
    ("Stratosphere Solar Wing Glider", "Heavy Aviation & Rotorcraft", draw_79_stratosphere_solar_wing),
    ("Vintage Open-Cockpit Autogyro", "Heavy Aviation & Rotorcraft", draw_80_vintage_open_cockpit_autogyro),
    ("Space Shuttle on Launch Gantry", "Rockets & Orbital Hardware", draw_81_space_shuttle_launch_gantry),
    ("Saturn V Moon Rocket Crawler", "Rockets & Orbital Hardware", draw_82_saturn_v_crawler_transporter),
    ("Lunar Roving Buggy & Dish", "Rockets & Orbital Hardware", draw_83_lunar_roving_buggy),
    ("Mars Sky-Crane Rover Descent", "Rockets & Orbital Hardware", draw_84_mars_sky_crane_descent),
    ("Modular Orbital Space Station", "Rockets & Orbital Hardware", draw_85_modular_orbital_space_station),
    ("Reusable Booster Drone-Ship Landing", "Rockets & Orbital Hardware", draw_86_reusable_booster_drone_landing),
    ("Deep-Space Parabolic Radio Dish", "Rockets & Orbital Hardware", draw_87_deep_space_radio_dish),
    ("Interplanetary Solar Sail Probe", "Rockets & Orbital Hardware", draw_88_interplanetary_solar_sail),
    ("Rotating Space Wheel Habitat", "Rockets & Orbital Hardware", draw_89_rotating_space_wheel_habitat),
    ("Heavy-Lift Triple-Core Rocket", "Rockets & Orbital Hardware", draw_90_heavy_lift_triple_core_rocket),
    ("Twin-Tower Suspension Bridge", "Iconic Bridges & Mega-Structures", draw_91_twin_tower_suspension_bridge),
    ("Raised Bascule Drawbridge Towers", "Iconic Bridges & Mega-Structures", draw_92_raised_bascule_drawbridge),
    ("Triple-Diamond Cantilever Bridge", "Iconic Bridges & Mega-Structures", draw_93_triple_diamond_cantilever_bridge),
    ("Alpine Gondola Cableway Tower", "Iconic Bridges & Mega-Structures", draw_94_alpine_gondola_cableway),
    ("Panama Canal Miter Lock Gate", "Iconic Bridges & Mega-Structures", draw_95_panama_canal_lock_gate),
    ("Rotating Wheel Canal Boat Lift", "Iconic Bridges & Mega-Structures", draw_96_rotating_wheel_boat_lift),
    ("Concrete Arch Hydroelectric Dam", "Iconic Bridges & Mega-Structures", draw_97_concrete_arch_hydro_dam),
    ("Offshore Jack-Up Wind Turbine Rig", "Iconic Bridges & Mega-Structures", draw_98_offshore_jackup_wind_rig),
    ("Cast-Iron Lighthouse & Foghorn Pier", "Iconic Bridges & Mega-Structures", draw_99_cast_iron_lighthouse_pier),
    ("Grand Observation Ferris Wheel", "Iconic Bridges & Mega-Structures", draw_100_grand_observation_ferris_wheel),
]
