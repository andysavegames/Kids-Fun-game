#!/usr/bin/env python3
"""
Hard Bundle 23: Computer Architecture & Circuit Engineering — Part 1B (Drawings 26–50)

25 genuinely unique, intricate Hard-level engineering & data-center coloring pages:
  3. Extreme Cooling & Mechanical PC Cutaways (26–30)
  4. Storage Mechanics & Optical Precision (31–40)
  5. Supercomputers & Hyperscale Data Centers (41–50)

Every non-frame shape stays cleanly inside x=44..556, y=44..756.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle23_part1a import (
    draft_frame,
    fan_wheel,
    ic_chip,
    open_arc_curve,
    rect,
    reg_poly,
    ribbon,
)
from bundle_uniqueness import (
    line,
    open_curve,
    oval,
    poly,
    rot_oval,
    rrect,
    smooth_poly,
)


# ===========================================================================
# 26–30: EXTREME COOLING & MECHANICAL PC CUTAWAYS (PART 2)
# ===========================================================================

def draw_26_custom_distro_plate_manifold():
    s = draft_frame("blueprint")
    # CNC-Milled Acrylic PC Distro-Plate Waterway Manifold with O-Ring Channels & Integrated D5 Pump!
    s.append(rrect(76, 86, 448, 628, 22, fill="white", sw=4.4))
    # 14 Perimeter Stainless-Steel Hex Machine Screws clamping the acrylic layers!
    for sx in (98, 502):
        for sy in range(114, 690, 94):
            s.append(oval(sx, sy, 9, 9, fill="white", sw=2.2))
            s.append(reg_poly(sx, sy, 4.5, 6, fill="white", sw=1.5))
    # Sculpted Labyrinthine CNC-Milled Coolant Waterway Chambers!
    # Chamber 1 (Top Radiator Return Manifold)
    s.append(rrect(126, 118, 348, 92, 18, fill="white", sw=3.2))
    s.append(rrect(142, 134, 316, 60, 12, fill="white", sw=2.0))
    # Chamber 2 (CPU Loop Split Channel Left)
    s.append(poly([
        (126, 232), (284, 232), (284, 396), (218, 396), (218, 326), (126, 326),
    ], fill="white", sw=3.2))
    # Chamber 3 (GPU Loop Return Channel Right)
    s.append(poly([
        (316, 232), (474, 232), (474, 468), (382, 468), (382, 326), (316, 326),
    ], fill="white", sw=3.2))
    # Chamber 4 (Lower Main Reservoir Tank + Integrated D5 Impeller Volute!)
    s.append(rrect(126, 424, 234, 256, 20, fill="white", sw=3.4))
    s.append(rrect(376, 496, 98, 184, 16, fill="white", sw=3.2))
    # Integrated D5 Centrifugal Pump Impeller Window at lower-left!
    fan_wheel(s, 242, 578, 76, blades=7, hub_r=22, sw=2.4)
    # Digital Coolant Flow-Rate Turbine Indicator Wheel in center bridge!
    s.append(oval(300, 444, 34, 34, fill="white", sw=3.0))
    fan_wheel(s, 300, 444, 26, blades=6, hub_r=7, sw=1.8)
    # 8 Threaded G1/4 Compression Port Fittings with knurled rings!
    for px, py in ((168, 164), (432, 164), (168, 278), (246, 358), (354, 278), (432, 424), (425, 552), (425, 628)):
        s.append(oval(px, py, 20, 20, fill="white", sw=2.8))
        s.append(oval(px, py, 10, 10, fill="white", sw=2.0))
    return s


def draw_27_maglev_fan_exploded_assembly():
    s = draft_frame("medallion")
    # Exploded Mechanical Engineering Cutaway of a Flagship Magnetic-Levitation PC Fan!
    # LAYER 1 (Top): Aerodynamic 9-Blade Swept Impeller Rotor Hub hovering above!
    s.append(oval(300, 184, 148, 66, fill="white", sw=3.8))
    for k in range(9):
        a = math.radians(k * 40)
        s.append(rot_oval(300 + math.cos(a) * 86, 184 + math.sin(a) * 38, 42, 14, k * 40 + 20, fill="white", sw=2.2))
    s.append(oval(300, 184, 44, 22, fill="white", sw=3.2))
    s.append(rect(288, 206, 24, 52, fill="white", sw=2.8))
    # LAYER 2 (Middle): Copper-Wound 4-Pole Electromagnetic Stator Core & Ring Magnet!
    s.append(oval(300, 382, 118, 52, fill="white", sw=3.6))
    s.append(oval(300, 382, 82, 36, fill="white", sw=2.6))
    # 4 radial copper-wound electromagnetic stator poles!
    for ang in (0, 90, 180, 270):
        rad = math.radians(ang)
        px = 300 + math.cos(rad) * 52
        py = 382 + math.sin(rad) * 24
        s.append(rrect(px - 18, py - 14, 36, 28, 6, fill="white", sw=2.6))
        s.append(line(px - 10, py - 12, px - 10, py + 12, sw=1.6))
        s.append(line(px + 10, py - 12, px + 10, py + 12, sw=1.6))
    s.append(oval(300, 382, 24, 12, fill="white", sw=2.8))
    # LAYER 3 (Bottom): Isometric Square Vibration-Damped Fan Shroud Frame with 4 Rear Stator Struts!
    s.append(poly([(76, 566), (300, 462), (524, 566), (300, 670)], fill="white", sw=4.2))
    s.append(poly([(76, 566), (300, 670), (300, 704), (76, 600)], fill="white", sw=3.8))
    s.append(poly([(524, 566), (300, 670), (300, 704), (524, 600)], fill="white", sw=3.8))
    s.append(oval(300, 566, 146, 68, fill="white", sw=3.4))
    # 4 curved rear spider frame struts supporting central bearing housing
    for ex, ey in ((188, 526), (412, 526), (188, 606), (412, 606)):
        s.append(line(300, 566, ex, ey, sw=2.8))
    s.append(oval(300, 566, 36, 18, fill="white", sw=3.0))
    # Corner rubber anti-vibration screw pads on shroud
    for cx, cy in ((300, 488), (118, 566), (482, 566), (300, 644)):
        s.append(oval(cx, cy, 12, 7, fill="white", sw=2.4))
    # Vertical exploded shaft alignment dashed guide line
    s.append(line(300, 260, 300, 366, sw=1.8))
    s.append(line(300, 436, 300, 548, sw=1.8))
    return s


def draw_28_laptop_vapor_chamber_internals():
    s = draft_frame("blueprint")
    # Open-Bottom Teardown Blueprint of a Flagship Ultra-Thin Gaming Laptop Internals!
    s.append(rrect(64, 126, 472, 548, 22, fill="white", sw=4.4))
    s.append(rrect(80, 142, 440, 516, 14, fill="white", sw=2.6))
    # TOP LEFT & RIGHT: Twin Radial Centrifugal Ultrathin Blower Fans + Exhaust Fin Arrays!
    for fx in (156, 444):
        s.append(rrect(fx - 64, 152, 128, 30, 5, fill="white", sw=2.6))
        for vx in range(fx - 54, fx + 58, 12):
            s.append(line(vx, 156, vx, 178, sw=1.6))
        s.append(oval(fx, 248, 60, 60, fill="white", sw=3.4))
        fan_wheel(s, fx, 248, 50, blades=11, hub_r=16, sw=1.9)
    # Central Sculpted Full-Coverage Copper Vapor Chamber & Twin Shared Heatpipes!
    s.append(poly([
        (216, 198), (384, 198), (398, 326), (344, 344), (256, 344), (202, 326),
    ], fill="white", sw=3.4))
    # Forked flattened copper heatpipes routing from CPU & GPU dies into both blower exhausts!
    s.append(ribbon([(186, 192), (246, 232), (354, 232), (414, 192)], width=16, fill="white", sw=2.6))
    s.append(ribbon([(194, 294), (246, 276), (354, 276), (406, 294)], width=16, fill="white", sw=2.6))
    # Exposed CPU & GPU Silicon Cold-Plate Screws on Vapor Chamber!
    s.append(rrect(224, 224, 58, 68, 6, fill="white", sw=2.8))
    s.append(rrect(318, 224, 58, 68, 6, fill="white", sw=2.8))
    # MIDDLE ZONE: Twin SO-DIMM DDR5 RAM Slots (Left) + Twin M.2 NVMe SSD Bays (Right) + Wi-Fi Card!
    for ry in (362, 412):
        s.append(rrect(104, ry, 174, 42, 6, fill="white", sw=2.6))
        for cx in range(118, 264, 26):
            s.append(rect(cx, ry + 8, 18, 26, fill="white", sw=1.7))
    for my in (362, 412):
        s.append(rrect(308, my, 188, 42, 6, fill="white", sw=2.6))
        s.append(rrect(322, my + 8, 44, 26, 4, fill="white", sw=1.8))
        s.append(rrect(378, my + 8, 102, 26, 4, fill="white", sw=1.8))
    # BOTTOM ZONE: Massive 99Wh 4-Cell Lithium-Polymer Battery Pack + Left/Right Acoustic Speaker Chambers!
    s.append(rrect(164, 476, 272, 162, 12, fill="white", sw=3.6))
    for bx in (232, 300, 368):
        s.append(line(bx, 478, bx, 636, sw=2.4))
    # Left & Right internal stereo speaker chambers flanking battery
    for sx in (94, 448):
        s.append(rrect(sx, 486, 58, 146, 14, fill="white", sw=3.0))
        s.append(oval(sx + 29, 534, 18, 18, fill="white", sw=2.2))
        s.append(oval(sx + 29, 590, 18, 18, fill="white", sw=2.2))
    return s


def draw_29_phase_change_compressor_cooler():
    s = draft_frame("corners")
    # Extreme Overclocking Sub-Zero Phase-Change Compressor Cooler Engineering Schematic!
    # Lower Heavy Base Plinth housing Rotary Compressor (left) & Finned Condenser Coil (right)!
    s.append(rrect(68, 396, 464, 304, 18, fill="white", sw=4.4))
    # Cylindrical Hermetic Rotary Refrigerant Compressor Dome on lower-left!
    s.append(rrect(94, 434, 152, 232, 54, fill="white", sw=4.0))
    s.append(line(96, 496, 244, 496, sw=2.8))
    s.append(line(96, 608, 244, 608, sw=2.8))
    s.append(oval(170, 552, 38, 38, fill="white", sw=3.0))
    s.append(reg_poly(170, 552, 20, 6, fill="white", sw=2.2))
    # High-Pressure Serpentine Copper Condenser Radiator + Cooling Fan on lower-right!
    s.append(rrect(278, 434, 228, 232, 12, fill="white", sw=3.6))
    for cy in range(458, 650, 28):
        s.append(line(292, cy, 492, cy, sw=2.4))
    fan_wheel(s, 392, 550, 74, blades=7, hub_r=22, sw=2.4)
    # Analog High/Low Pressure Manifold Gauges mounted cleanly on upper deck rim!
    for gx in (134, 236):
        s.append(oval(gx, 356, 36, 36, fill="white", sw=3.2))
        s.append(oval(gx, 356, 26, 26, fill="white", sw=2.0))
        s.append(line(gx, 356, gx + 16, 342, sw=2.4))
    # Insulated Braided Stainless-Steel Suction Hose & Capillary Tube arching dramatically upward!
    s.append(ribbon([(170, 434), (170, 212), (254, 128), (384, 134), (424, 218)], width=24, fill="white", sw=3.6))
    # Ribbed flexible bellows rings along suction hose
    for bx in (208, 254, 304, 354, 396):
        s.append(oval(bx, 138 if bx > 240 else 174, 14, 14, fill="white", sw=2.0))
    # Frost-Encrusted Copper Sub-Zero CPU Evaporator Head poised above Motherboard Socket!
    s.append(rrect(368, 218, 114, 126, 16, fill="white", sw=4.0))
    # Crystalline frost snowflake emblem etched on insulated evaporator block!
    for ang in range(0, 180, 30):
        rad = math.radians(ang)
        s.append(line(425 - math.cos(rad) * 32, 281 - math.sin(rad) * 32,
                      425 + math.cos(rad) * 32, 281 + math.sin(rad) * 32, sw=2.2))
    s.append(oval(425, 281, 14, 14, fill="white", sw=2.4))
    # Return copper filter-drier cylinder connecting condenser back to evaporator
    s.append(rrect(306, 266, 36, 130, 14, fill="white", sw=3.0))
    return s


def draw_30_peltier_thermoelectric_cooler():
    s = draft_frame("blueprint")
    # Layered Physics Cross-Section of a Peltier Thermoelectric (TEC) Cryo-Cooler Assembly!
    # LAYER 1 (Top): Liquid-Cooled Hot-Side Waterblock with Twin Barbs & Internal Micro-Fins!
    s.append(rrect(112, 108, 376, 114, 14, fill="white", sw=4.2))
    s.append(rrect(164, 72, 44, 38, 6, fill="white", sw=3.2))
    s.append(rrect(392, 72, 44, 38, 6, fill="white", sw=3.2))
    for fx in range(140, 470, 20):
        s.append(line(fx, 134, fx, 204, sw=2.0))
    # LAYER 2: Upper Ceramic Hot-Side Substrate Plate!
    s.append(rect(88, 232, 424, 38, fill="white", sw=3.8))
    # LAYER 3 (Core): Alternating P-Type & N-Type Bismuth-Telluride Semiconductor Thermocouple Pillar Matrix!
    # Top & bottom alternating copper bridge bus straps connecting P and N legs in series!
    for i in range(6):
        px = 112 + i * 64
        # Semiconductor vertical thermoelectric pellet pillar
        s.append(rect(px, 294, 48, 148, fill="white", sw=3.2))
        # Subtle P (+) / N (-) visual motif inside alternating pillars
        if i % 2 == 0:
            s.append(line(px + 14, 368, px + 34, 368, sw=2.4))
            s.append(line(px + 24, 358, px + 24, 378, sw=2.4))
        else:
            s.append(line(px + 14, 368, px + 34, 368, sw=2.4))
        # Top copper bridge straps connecting pairs (0-1, 2-3, 4-5)
        if i % 2 == 0:
            s.append(rect(px, 270, 112, 24, fill="white", sw=2.8))
        # Bottom copper bridge straps connecting offset pairs (1-2, 3-4)
        if i % 2 == 1 and i < 5:
            s.append(rect(px, 442, 112, 24, fill="white", sw=2.8))
    # Outer left/right DC power lead tabs entering TEC array
    s.append(rect(68, 442, 92, 24, fill="white", sw=2.8))
    s.append(rect(432, 442, 100, 24, fill="white", sw=2.8))
    # LAYER 4: Lower Ceramic Cold-Side Plate + Sub-Zero Copper Cold-Plate + CPU Die Package!
    s.append(rect(88, 466, 424, 38, fill="white", sw=3.8))
    s.append(rrect(112, 514, 376, 68, 10, fill="white", sw=4.0))
    # CPU Silicon Package & Motherboard Socket seated directly beneath cold-plate!
    s.append(rrect(144, 592, 312, 54, 8, fill="white", sw=3.6))
    s.append(rrect(112, 654, 376, 52, 8, fill="white", sw=3.6))
    for px in range(136, 472, 24):
        s.append(line(px, 646, px, 654, sw=2.2))
    return s


# ===========================================================================
# 31–40: STORAGE MECHANICS & OPTICAL PRECISION
# ===========================================================================

def draw_31_multiplatter_enterprise_hdd():
    s = draft_frame("corners")
    # Isometric Exploded Cutaway of a 5-Platter Helium-Sealed Enterprise Hard Disk Drive!
    # Cast Aluminum Drive Base Chassis in Isometric 3D
    s.append(poly([(68, 456), (300, 336), (532, 456), (300, 576)], fill="white", sw=4.0))
    s.append(poly([(68, 456), (300, 576), (300, 676), (68, 556)], fill="white", sw=4.0))
    s.append(poly([(532, 456), (300, 576), (300, 676), (532, 556)], fill="white", sw=4.0))
    # 5 Stacked Concentric Magnetic Disk Platters Rising Upward in Isometric Precision!
    for layer in range(5):
        py = 446 - layer * 54
        s.append(oval(266, py, 162, 82, fill="white", sw=3.4))
        s.append(oval(266, py, 128, 64, fill="white", sw=1.8))
        s.append(oval(266, py, 44, 22, fill="white", sw=2.6))
    # Center Fluid-Dynamic Spindle Motor Hub Cap on top platter
    s.append(oval(266, 230, 32, 16, fill="white", sw=3.0))
    for k in range(6):
        a = math.radians(k * 60)
        s.append(oval(266 + math.cos(a) * 20, 230 + math.sin(a) * 10, 4, 3, fill="white", sw=1.6))
    # Comb-Like Multi-Head Actuator Arm Stack interleaving between all 5 platters on right!
    s.append(rrect(448, 224, 48, 256, 12, fill="white", sw=3.6))
    for layer in range(5):
        ay = 446 - layer * 54
        s.append(poly([(452, ay - 8), (452, ay + 12), (354, ay + 4), (354, ay - 2)], fill="white", sw=2.6))
    # Neodymium Voice-Coil Actuator Magnet Arc at far-right
    s.append(poly([(466, 474), (528, 434), (528, 514), (466, 548)], fill="white", sw=3.2))
    # Front-Left SAS / SATA Enterprise Backplane Connector Edge!
    s.append(poly([(106, 534), (242, 604), (242, 636), (106, 566)], fill="white", sw=3.0))
    for k in range(6):
        t = (k + 0.5) / 6.0
        s.append(line(106 + 136 * t, 538 + 70 * t, 106 + 136 * t, 562 + 70 * t, sw=2.0))
    return s


def draw_32_bluray_optical_laser_pickup():
    s = draft_frame("blueprint")
    # Precision Opto-Mechanical Cutaway of a Blu-Ray Optical Disc Drive Laser Pickup Assembly!
    # Spinning Optical Blu-Ray Disc hovering across top-half in crisp cross-section!
    s.append(oval(300, 174, 218, 62, fill="white", sw=4.2))
    s.append(oval(300, 174, 172, 46, fill="white", sw=1.8))
    s.append(oval(300, 174, 124, 32, fill="white", sw=1.8))
    s.append(oval(300, 174, 56, 16, fill="white", sw=3.0))
    # Spindle Motor & Magnetic Disc Clamping Hub beneath disc center
    s.append(rrect(256, 224, 88, 68, 10, fill="white", sw=3.4))
    # Twin Parallel Hardened-Steel Sled Guide Rails + Threaded Leadscrew Stepper Motor!
    s.append(rrect(68, 326, 464, 344, 18, fill="white", sw=4.0))
    s.append(rect(88, 368, 424, 22, fill="white", sw=3.0))
    s.append(rect(88, 616, 424, 22, fill="white", sw=3.0))
    # Threaded helical leadscrew shaft & side stepper motor
    s.append(rect(88, 558, 344, 24, fill="white", sw=2.8))
    for tx in range(106, 424, 18):
        s.append(line(tx, 558, tx + 10, 582, sw=1.8))
    s.append(rrect(432, 534, 78, 72, 10, fill="white", sw=3.4))
    # Optical Pickup Sled Carriage housing Laser Diode, Polarizing Beam-Splitter Prism & Objective Lens!
    s.append(rrect(168, 344, 246, 256, 14, fill="white", sw=3.8))
    # Blue-Violet Laser Diode Emitter (left)
    s.append(rrect(188, 456, 62, 54, 6, fill="white", sw=2.8))
    # 45-Degree Polarizing Beam-Splitter Cube Prism (center)
    s.append(rect(282, 448, 68, 68, fill="white", sw=3.0))
    s.append(line(282, 516, 350, 448, sw=2.4))
    # Quad Photodiode Detector Array (right)
    s.append(rrect(374, 456, 26, 54, 4, fill="white", sw=2.6))
    # Voice-Coil Focusing Objective Lens Assembly mounted atop sled!
    s.append(oval(316, 384, 38, 22, fill="white", sw=3.2))
    s.append(oval(316, 384, 22, 12, fill="white", sw=2.4))
    # Crisp Laser Beam Ray Path bouncing from diode -> prism -> focusing lens -> optical disc!
    s.append(line(250, 482, 316, 482, sw=2.6))
    s.append(line(316, 482, 316, 212, sw=2.6))
    s.append(line(316, 482, 374, 482, sw=2.0))
    s.append(poly([(298, 372), (316, 212), (334, 372)], fill="none", sw=1.8))
    return s


def draw_33_3d_vnand_flash_memory_array():
    s = draft_frame("blueprint")
    # Micro-Engineering 3D Isometric Blueprint of a Vertical 3D V-NAND Flash Memory Staircase Cell Array!
    # Bottom CMOS Under-Array Control Logic Base Slab
    s.append(poly([(68, 616), (300, 526), (532, 616), (300, 706)], fill="white", sw=4.0))
    # 7 Stacked Alternating Oxide/Tungsten Word-Line Staircase Decks!
    for layer in range(7):
        ly = 566 - layer * 46
        inset = layer * 16
        s.append(poly([
            (76 + inset, ly), (300, ly - 76 + layer * 4),
            (524 - inset, ly), (300, ly + 76 - layer * 4),
        ], fill="white", sw=2.8))
        # Step thickness lip
        s.append(poly([
            (76 + inset, ly), (300, ly + 76 - layer * 4),
            (300, ly + 94 - layer * 4), (76 + inset, ly + 18),
        ], fill="white", sw=2.4))
        s.append(poly([
            (524 - inset, ly), (300, ly + 76 - layer * 4),
            (300, ly + 94 - layer * 4), (524 - inset, ly + 18),
        ], fill="white", sw=2.4))
    # 12 Vertical Cylindrical Charge-Trap Channel Pillars piercing straight down through all word-lines!
    for r in range(3):
        for c in range(4):
            px = 236 + c * 42 + (r - 1) * 18
            py_top = 152 + r * 26 + c * 10
            s.append(rect(px - 8, py_top, 16, 134, fill="white", sw=2.4))
            s.append(oval(px, py_top, 10, 6, fill="white", sw=2.2))
    # Top Parallel Copper Bit-Line Metal Interconnect Rails spanning across all NAND pillars!
    for rail_y in (92, 118, 144):
        s.append(poly([(136, rail_y + 44), (434, rail_y - 10), (456, rail_y + 4), (158, rail_y + 58)], fill="white", sw=2.8))
    return s


def draw_34_rackmount_raid_storage_array():
    s = draft_frame("corners")
    # Open-Top Isometric Blueprint of a 2U 8-Bay Enterprise NVMe RAID Storage Server!
    # Outer Rackmount Steel Chassis (angled top-front engineering view)
    s.append(rrect(68, 96, 464, 598, 14, fill="white", sw=4.4))
    # FRONT FACE (Bottom): 8 Hot-Swap NVMe Drive Bays with Locking Ejector Latches!
    s.append(rrect(84, 536, 432, 142, 8, fill="white", sw=3.6))
    for r in range(2):
        for c in range(4):
            bx = 96 + c * 104
            by = 548 + r * 62
            s.append(rrect(bx, by, 96, 52, 5, fill="white", sw=2.6))
            s.append(rrect(bx + 8, by + 10, 26, 32, 4, fill="white", sw=2.0))
            for vx in (bx + 44, bx + 58, bx + 72):
                s.append(line(vx, by + 10, vx, by + 42, sw=1.7))
            s.append(oval(bx + 84, by + 26, 4.5, 4.5, fill="white", sw=1.8))
    # SAS/NVMe Expander Backplane PCB Bridge directly behind drive bays!
    s.append(rect(88, 496, 424, 34, fill="white", sw=3.0))
    for cx in range(114, 490, 52):
        s.append(rect(cx, 502, 34, 22, fill="white", sw=1.8))
    # MID-PLANE COOLING WALL: 6 High-Static-Pressure Hot-Swap Counter-Rotating Fans!
    for i in range(6):
        fx = 92 + i * 70
        s.append(rrect(fx, 412, 62, 74, 6, fill="white", sw=2.8))
        s.append(oval(fx + 31, 449, 20, 20, fill="white", sw=2.2))
        s.append(line(fx + 14, 449, fx + 48, 449, sw=1.8))
        s.append(line(fx + 31, 432, fx + 31, 466, sw=1.8))
    # REAR COMPUTE BAY (Top): Dual Xeon CPUs, 8 RAM Slots, Hardware RAID Card & Twin Redundant PSUs!
    # Twin Redundant Hot-Swap Titanium PSUs on top-left
    for px in (92, 162):
        s.append(rrect(px, 118, 60, 272, 6, fill="white", sw=3.0))
        for ly in range(142, 366, 26):
            s.append(line(px + 10, ly, px + 50, ly, sw=1.8))
    # Dual Server CPU Finned Heatsinks + 8 DIMMs on center-right
    for cy in (134, 268):
        s.append(rrect(246, cy, 118, 112, 8, fill="white", sw=3.2))
        for fx in range(262, 356, 16):
            s.append(line(fx, cy + 8, fx, cy + 104, sw=1.8))
        for rx in (380, 404, 428, 452):
            s.append(rrect(rx, cy, 16, 112, 4, fill="white", sw=2.2))
    return s


def draw_35_lto_tape_library_robot_vault():
    s = draft_frame("double")
    # Tall Open-Door Automated Enterprise LTO Magnetic Tape Library Robot Vault!
    s.append(rrect(76, 86, 448, 628, 16, fill="white", sw=4.4))
    # Left & Right Vertical Honeycomb LTO Tape Cartridge Magazine Columns (10 slots each)!
    for col_x in (96, 396):
        s.append(rrect(col_x, 108, 108, 464, 8, fill="white", sw=3.2))
        for row in range(10):
            sy = 120 + row * 44
            s.append(rrect(col_x + 10, sy, 88, 34, 4, fill="white", sw=2.2))
            # Barcode label strip on every magnetic tape cartridge spine!
            s.append(rect(col_x + 18, sy + 7, 46, 20, fill="white", sw=1.6))
            s.append(rect(col_x + 72, sy + 7, 16, 20, fill="white", sw=1.6))
    # Center Vertical Steel Linear Elevator Column & Articulated Robotic Picker Arm!
    s.append(rect(288, 108, 24, 464, fill="white", sw=3.2))
    # Robotic Picker Carriage riding along elevator shaft, extending gripper to grab Cartridge #5!
    s.append(rrect(236, 286, 128, 96, 10, fill="white", sw=3.8))
    s.append(oval(300, 334, 28, 28, fill="white", sw=2.8))
    s.append(oval(300, 334, 11, 11, fill="white", sw=2.0))
    # Telescoping picker claw reaching cleanly into left cartridge slot
    s.append(rrect(182, 314, 56, 40, 5, fill="white", sw=3.0))
    s.append(line(196, 326, 224, 326, sw=2.0))
    s.append(line(196, 342, 224, 342, sw=2.0))
    # Bottom Bay: Twin High-Speed LTO-9 Tape Read/Write Drive Units & Touchscreen Panel!
    s.append(rrect(96, 588, 408, 108, 10, fill="white", sw=3.6))
    for dx in (114, 254):
        s.append(rrect(dx, 606, 126, 72, 6, fill="white", sw=2.8))
        s.append(rrect(dx + 14, 622, 98, 22, 4, fill="white", sw=2.2))
        s.append(oval(dx + 96, 660, 7, 7, fill="white", sw=2.0))
    s.append(rrect(396, 606, 92, 72, 6, fill="white", sw=2.8))
    return s


def draw_36_nvme_pcie_quad_carrier_card():
    s = draft_frame("blueprint")
    # Intricate Quad-M.2 PCIe Gen5 Active-Cooled NVMe Expansion Carrier Card!
    # Vertical Stainless-Steel PCIe I/O Mounting Bracket on far-left
    s.append(rrect(64, 152, 36, 444, 6, fill="white", sw=3.8))
    s.append(rrect(56, 134, 64, 22, 5, fill="white", sw=3.4))
    for vy in range(212, 512, 34):
        s.append(rrect(72, vy, 20, 20, 4, fill="white", sw=2.0))
    # Main Full-Height Add-In Card Cutaway PCB & Shroud Frame!
    s.append(rrect(100, 174, 438, 368, 14, fill="white", sw=4.2))
    # PCIe x16 Gold Edge Connector Finger Strip along bottom of card
    s.append(rrect(164, 542, 256, 48, 5, fill="white", sw=3.4))
    for px in range(178, 412, 12):
        s.append(line(px, 546, px, 586, sw=2.0))
    # 4 Side-by-Side Horizontal M.2 2280 NVMe SSD Modules exposed through cutaway shroud!
    for i in range(4):
        my = 198 + i * 78
        s.append(rrect(122, my, 274, 62, 6, fill="white", sw=3.0))
        # M.2 slot connector (left) + Controller IC + 2 NAND flash packages + mounting screw (right)
        s.append(rect(122, my + 8, 22, 46, fill="white", sw=2.2))
        s.append(rrect(156, my + 12, 42, 38, 4, fill="white", sw=2.0))
        s.append(rrect(210, my + 12, 62, 38, 4, fill="white", sw=2.0))
        s.append(rrect(284, my + 12, 62, 38, 4, fill="white", sw=2.0))
        s.append(oval(376, my + 31, 10, 10, fill="white", sw=2.2))
    # Right-Side Active Radial Centrifugal Blower Fan & Finned Heatpipe Duct!
    s.append(rrect(412, 198, 112, 322, 10, fill="white", sw=3.2))
    fan_wheel(s, 468, 424, 46, blades=11, hub_r=15, sw=2.0)
    # PCIe Switch / Hardware RAID Controller Chip above blower
    ic_chip(s, 432, 224, 72, 72, pins_x=4, pins_y=4, sw=2.4)
    # Exploded Thermal Heatsink Cover Strip floating above card
    s.append(rrect(112, 92, 412, 54, 10, fill="white", sw=3.2))
    for fx in range(132, 506, 22):
        s.append(line(fx, 100, fx, 138, sw=1.8))
    return s


def draw_37_sd_and_cfexpress_teardown():
    s = draft_frame("corners")
    # Precision Split Engineering Teardown: Full-Size SDXC Card (Left) vs CFexpress / microSD (Right)!
    # LEFT: Cutaway Full-Size SDXC Memory Card with Exposed Stacked NAND Die & Gold Wire Bonds!
    s.append(poly([
        (72, 128), (242, 128), (288, 178), (288, 616), (72, 616),
    ], fill="white", sw=4.4))
    # Sliding physical write-protect lock switch on left edge
    s.append(rrect(62, 246, 20, 62, 5, fill="white", sw=3.0))
    # Top 9-Pin Gold Edge Contact Pads
    for px in range(88, 244, 22):
        s.append(rrect(px, 146, 16, 62, 4, fill="white", sw=2.4))
    # Exposed Internal Silicon Substrate: Controller ASIC + Giant Stacked NAND Flash Die!
    s.append(rrect(94, 232, 172, 356, 10, fill="white", sw=2.8))
    ic_chip(s, 136, 256, 88, 72, pins_x=5, pins_y=4, sw=2.4)
    s.append(rrect(112, 376, 136, 186, 8, fill="white", sw=3.2))
    # Intricate gold wire-bond filaments connecting NAND die to PCB pads!
    for wy in range(394, 554, 22):
        s.append(line(96, wy, 112, wy, sw=1.8))
        s.append(line(248, wy, 264, wy, sw=1.8))
    # Internal NAND memory bank matrix grids
    for r in range(3):
        for c in range(2):
            s.append(rect(124 + c * 58, 392 + r * 54, 50, 44, fill="white", sw=1.8))
    # RIGHT TOP: High-Speed CFexpress Type-B Armored Card Cutaway!
    s.append(rrect(322, 128, 206, 266, 12, fill="white", sw=4.2))
    s.append(rrect(342, 148, 166, 174, 8, fill="white", sw=2.8))
    ic_chip(s, 368, 174, 114, 118, pins_x=6, pins_y=6, sw=2.6)
    # Recessed bottom PCIe connector pin bank
    s.append(rrect(342, 338, 166, 40, 6, fill="white", sw=2.8))
    for px in range(354, 498, 12):
        s.append(line(px, 344, px, 372, sw=1.8))
    # RIGHT BOTTOM: Enlarged microSDXC Card Internal Cutaway!
    s.append(poly([
        (344, 444), (506, 444), (506, 526), (522, 544),
        (522, 668), (344, 668),
    ], fill="white", sw=4.2))
    for px in range(360, 492, 18):
        s.append(rrect(px, 458, 12, 48, 3, fill="white", sw=2.0))
    s.append(rrect(364, 526, 134, 120, 8, fill="white", sw=2.8))
    for r in range(2):
        for c in range(2):
            s.append(rect(378 + c * 56, 540 + r * 48, 48, 38, fill="white", sw=1.8))
    return s


def draw_38_magnetic_core_memory_matrix():
    s = draft_frame("blueprint")
    # Historic Computer Engineering Art: Hand-Woven Ferrite Magnetic Core Memory Plane (6x6 Toroid Matrix)!
    # Outer Phenolic Frame with Gold Solder Terminal Posts along all 4 sides!
    s.append(rrect(64, 108, 472, 584, 14, fill="white", sw=4.4))
    s.append(rrect(108, 164, 384, 472, 8, fill="white", sw=3.2))
    # X-Drive (Horizontal) & Y-Drive (Vertical) Copper Address Wires threading through the frame!
    cols = [148, 208, 268, 328, 388, 448]
    rows = [208, 282, 356, 430, 504, 578]
    for x in cols:
        s.append(line(x, 126, x, 672, sw=2.0))
        s.append(oval(x, 136, 8, 8, fill="white", sw=2.2))
        s.append(oval(x, 664, 8, 8, fill="white", sw=2.2))
    for y in rows:
        s.append(line(82, y, 518, y, sw=2.0))
        s.append(oval(88, y, 8, 8, fill="white", sw=2.2))
        s.append(oval(512, y, 8, 8, fill="white", sw=2.2))
    # Diagonal Sense & Inhibit Wire criss-crossing every ferrite ring at 45 degrees!
    for r in range(6):
        for c in range(6):
            cx, cy = cols[c], rows[r]
            s.append(line(cx - 26, cy - 26, cx + 26, cy + 26, sw=1.6))
    # 36 Alternating Tilted Ferrite Toroid Donut Cores at Every Wire Intersection!
    for r in range(6):
        for c in range(6):
            cx, cy = cols[c], rows[r]
            ang = 45 if (r + c) % 2 == 0 else -45
            s.append(rot_oval(cx, cy, 22, 13, ang, fill="white", sw=2.8))
            s.append(rot_oval(cx, cy, 10, 5, ang, fill="white", sw=1.8))
    return s


def draw_39_holographic_crystal_optical_storage():
    s = draft_frame("medallion")
    # Futuristic 5D Quartz Crystal Optical Holographic Data Storage Rig!
    # Gimbal-Mounted Precision Rotary Stage at bottom
    s.append(oval(300, 628, 148, 42, fill="white", sw=4.0))
    s.append(rrect(178, 594, 244, 44, 14, fill="white", sw=3.6))
    s.append(rrect(246, 544, 108, 52, 8, fill="white", sw=3.4))
    # Faceted Quartz Silica Data Crystal suspended inside precision optical gimbal ring!
    s.append(oval(300, 396, 174, 174, fill="white", sw=3.2))
    s.append(oval(300, 396, 152, 152, fill="white", sw=2.2))
    # Iconic 3D Isometric Cube Quartz Crystal storing Volumetric Holographic Voxel Layers!
    s.append(poly([(300, 268), (412, 332), (412, 460), (300, 524), (188, 460), (188, 332)], fill="white", sw=4.0))
    s.append(line(188, 332, 300, 396, sw=2.6))
    s.append(line(412, 332, 300, 396, sw=2.6))
    s.append(line(300, 396, 300, 524, sw=2.6))
    # Internal volumetric holographic data voxel matrix suspended inside the quartz crystal!
    for vy in (326, 376, 426):
        s.append(poly([(246, vy), (300, vy - 24), (354, vy), (300, vy + 24)], fill="white", sw=2.0))
    # Dual Femtosecond Writing Laser Emitters flanking top-left & top-right converging into crystal!
    for side, ex in ((-1, 108), (1, 492)):
        s.append(rrect(ex - 36, 114, 72, 108, 12, fill="white", sw=3.6))
        s.append(oval(ex, 222, 22, 14, fill="white", sw=2.8))
        # Converging laser beam cone intersecting crystal core
        s.append(line(ex, 232, 300, 376, sw=2.6))
        s.append(line(ex + side * 12, 228, 300, 376, sw=1.6))
    # Top Reference Beam Collimator Lens Module
    s.append(rrect(246, 86, 108, 66, 10, fill="white", sw=3.4))
    s.append(line(300, 152, 300, 268, sw=2.6))
    return s


def draw_40_dual_actuator_hdd_gimbal_macro():
    s = draft_frame("blueprint")
    # Extreme Mechanical Macro Blueprint: Dual Independent HDD Actuator Arms Hovering Over Servo Tracks!
    # Giant Sweeping Curved Magnetic Platter Sector Edge Filling Right Half of Canvas!
    for r in (212, 268, 324, 380, 436):
        open_arc_curve(s, 526, 400, r, r, 118, 242, steps=16, sw=2.2)
    # Radial servo timing wedge spokes radiating across magnetic tracks
    for ang in (140, 160, 180, 200, 220):
        rad = math.radians(ang)
        s.append(line(526 + math.cos(rad) * 212, 400 + math.sin(rad) * 212,
                      526 + math.cos(rad) * 436, 400 + math.sin(rad) * 436, sw=1.6))
    # UPPER ACTUATOR ARM & PIVOT BEARING (Actuator 1)
    s.append(poly([(148, 224), (176, 266), (412, 336), (402, 314)], fill="white", sw=3.6))
    # Micro-piezo suspension gimbal & read/write slider tip
    s.append(rrect(402, 312, 46, 28, 5, fill="white", sw=2.8))
    s.append(oval(156, 244, 56, 56, fill="white", sw=4.0))
    s.append(oval(156, 244, 30, 30, fill="white", sw=2.6))
    s.append(reg_poly(156, 244, 14, 6, fill="white", sw=2.0))
    # LOWER ACTUATOR ARM & PIVOT BEARING (Actuator 2 — Independent Dual-Actuator!)
    s.append(poly([(148, 576), (176, 534), (412, 464), (402, 486)], fill="white", sw=3.6))
    s.append(rrect(402, 460, 46, 28, 5, fill="white", sw=2.8))
    s.append(oval(156, 556, 56, 56, fill="white", sw=4.0))
    s.append(oval(156, 556, 30, 30, fill="white", sw=2.6))
    s.append(reg_poly(156, 556, 14, 6, fill="white", sw=2.0))
    # Twin Flexible Polyimide Copper Circuit Ribbons linking both actuators to pre-amp IC!
    s.append(ribbon([(132, 296), (92, 356), (134, 400)], width=16, fill="white", sw=2.6))
    s.append(ribbon([(132, 504), (92, 444), (134, 400)], width=16, fill="white", sw=2.6))
    ic_chip(s, 128, 366, 72, 68, pins_x=4, pins_y=4, sw=2.6)
    # Magnetic Voice-Coil Copper Windings on far-left tails of both arms
    s.append(rrect(68, 134, 98, 72, 14, fill="white", sw=3.2))
    s.append(rrect(68, 594, 98, 72, 14, fill="white", sw=3.2))
    return s


# ===========================================================================
# 41–50: SUPERCOMPUTERS & HYPERSCALE DATA CENTERS
# ===========================================================================

def draw_41_hyperscale_datacenter_corridor():
    s = draft_frame("blueprint")
    # Dramatic One-Point Architectural Perspective of a Hyperscale Data Center Cold-Aisle Corridor!
    vx, vy = 300, 386  # Central vanishing point
    # Vanishing-point rear glass airlock door
    s.append(rrect(256, 312, 88, 152, 6, fill="white", sw=3.2))
    s.append(line(300, 312, 300, 464, sw=2.4))
    # Raised Cold-Aisle Perforated Floor Tile Grid converging to vanishing point!
    for fx in (64, 144, 224, 300, 376, 456, 536):
        s.append(line(fx, 724, vx + (fx - vx) * 0.16, 464, sw=2.0))
    for fy in (494, 532, 578, 634, 696):
        t = (fy - 464) / 260.0
        xl = 256 - t * 192
        xr = 344 + t * 192
        s.append(line(xl, fy, xr, fy, sw=2.0))
    # Overhead Cable-Ladder Trays & Cold-Aisle Containment Ceiling Arches!
    for cy in (114, 178, 236, 282):
        t = (312 - cy) / 220.0
        xl = 256 - t * 192
        xr = 344 + t * 192
        s.append(line(xl, cy, xr, cy, sw=2.4))
    s.append(line(124, 72, 268, 312, sw=2.4))
    s.append(line(476, 72, 332, 312, sw=2.4))
    # LEFT & RIGHT Towering Perspective Server Rack Walls (4 receding cabinets per side)!
    depths = [(0.0, 0.34), (0.34, 0.62), (0.62, 0.82), (0.82, 0.96)]
    for side in (-1, 1):
        for t1, t2 in depths:
            x1 = vx + side * (238 * (1 - t1) + 44 * t1)
            x2 = vx + side * (238 * (1 - t2) + 44 * t2)
            yt1 = 76 * (1 - t1) + 312 * t1
            yb1 = 716 * (1 - t1) + 464 * t1
            yt2 = 76 * (1 - t2) + 312 * t2
            yb2 = 716 * (1 - t2) + 464 * t2
            s.append(poly([(x1, yt1), (x2, yt2), (x2, yb2), (x1, yb1)], fill="white", sw=3.2))
            # Horizontal 4U blade server tiers inside every receding cabinet!
            for row in range(1, 7):
                rf = row / 7.0
                s.append(line(x1, yt1 + (yb1 - yt1) * rf, x2, yt2 + (yb2 - yt2) * rf, sw=1.7))
    return s


def draw_42_exascale_supercomputer_hall():
    s = draft_frame("corners")
    # Sweeping Architectural Vista of a Liquid-Cooled Exascale Supercomputer Compute Hall!
    # Elevated Steel Observation Catwalk & Overhead Chilled-Water Coolant Manifold Pipes across top!
    s.append(rect(64, 96, 472, 28, fill="white", sw=3.4))
    s.append(rect(64, 140, 472, 24, fill="white", sw=3.0))
    for px in (148, 300, 452):
        s.append(rect(px - 10, 124, 20, 96, fill="white", sw=2.8))
    # 3 Monumental Angled Geometric Exascale Compute Monolith Cabinets!
    # Center Hero Monolith (tallest, faceted geometric chassis with glowing chevron vents)
    s.append(poly([(204, 198), (396, 198), (416, 654), (184, 654)], fill="white", sw=4.4))
    s.append(poly([(224, 224), (376, 224), (392, 628), (208, 628)], fill="white", sw=2.8))
    # Geometric chevron liquid-manifold louver lattice down center monolith
    for cy in range(256, 598, 42):
        s.append(poly([(228, cy + 16), (300, cy - 12), (372, cy + 16), (372, cy + 30), (300, cy + 2), (228, cy + 30)], fill="white", sw=2.2))
    # Left & Right Flanking Compute Wing Monoliths angled inward!
    s.append(poly([(68, 246), (176, 222), (176, 636), (68, 616)], fill="white", sw=4.0))
    s.append(poly([(532, 246), (424, 222), (424, 636), (532, 616)], fill="white", sw=4.0))
    for ly in range(274, 596, 46):
        s.append(line(84, ly, 162, ly - 10, sw=2.2))
        s.append(line(516, ly, 438, ly - 10, sw=2.2))
    # Polished Reflective Floor & Under-Floor Fiber Bus Conduits!
    s.append(line(56, 654, 544, 654, sw=3.6))
    for bx in (122, 212, 300, 388, 478):
        s.append(line(bx, 654, bx + (bx - 300) * 0.22, 728, sw=2.2))
    return s


def draw_43_subsea_underwater_datacenter_pod():
    s = draft_frame("arch")
    # Detailed Engineering Cutaway of an Ocean-Floor Cylindrical Subsea Data Center Vessel!
    # Ocean Floor Seabed Contour & Heavy Steel Tripod Anchor Frame!
    s.extend(open_curve([(56, 654), (174, 632), (300, 660), (426, 636), (544, 658)], sw=3.0))
    s.append(poly([(148, 526), (184, 526), (156, 650), (112, 650)], fill="white", sw=3.8))
    s.append(poly([(416, 526), (452, 526), (488, 650), (444, 650)], fill="white", sw=3.8))
    s.append(rect(164, 586, 272, 26, fill="white", sw=3.4))
    # Pressurized Cylindrical Titanium Subsea Pressure Vessel Hull with Hemispherical End Caps!
    s.append(rrect(72, 246, 456, 286, 134, fill="white", sw=4.4))
    # External Seawater Heat-Exchanger Radiator Cooling Fins lining the outer hull!
    for fx in range(164, 444, 24):
        s.append(rect(fx, 224, 12, 26, fill="white", sw=2.4))
        s.append(rect(fx, 528, 12, 26, fill="white", sw=2.4))
    # Cutaway Window inside Pressure Hull revealing 4 High-Density Nitrogen-Cooled Server Racks!
    s.append(rrect(136, 286, 328, 206, 26, fill="white", sw=3.4))
    for i in range(4):
        rx = 154 + i * 74
        s.append(rrect(rx, 304, 62, 170, 6, fill="white", sw=2.8))
        for by in range(320, 464, 24):
            s.append(rect(rx + 8, by, 46, 14, fill="white", sw=1.8))
    # Armored Subsea Fiber-Optic & Power Umbilical Cable sweeping from right bulkhead to ocean surface!
    s.append(rrect(512, 366, 34, 46, 6, fill="white", sw=3.2))
    s.append(ribbon([(526, 366), (534, 246), (456, 148), (300, 134)], width=16, fill="white", sw=2.8))
    # Rising ocean bubbles & deep-sea telemetry sonar waves above vessel!
    for bx, by, br in ((132, 168, 12), (168, 134, 8), (212, 176, 15), (412, 194, 10)):
        s.append(oval(bx, by, br, br, fill="white", sw=2.2))
    return s


def draw_44_modular_container_edge_datacenter():
    s = draft_frame("blueprint")
    # Cutaway Architectural Blueprint of a 40-Foot Ruggedized Modular Shipping-Container Data Center!
    # Rooftop Solar Panel Array & Dual Packaged HVAC Chiller Condenser Units!
    for sx in (96, 212):
        s.append(poly([(sx, 186), (sx + 98, 134), (sx + 108, 156), (sx + 10, 208)], fill="white", sw=3.0))
    for hx in (356, 444):
        s.append(rrect(hx, 134, 74, 72, 8, fill="white", sw=3.4))
        fan_wheel(s, hx + 37, 170, 24, blades=6, hub_r=7, sw=1.8)
    # Main Corrugated ISO Shipping Container Shell (Cutaway Side Elevation)!
    s.append(rrect(64, 212, 472, 384, 12, fill="white", sw=4.4))
    # Corrugated steel side-wall ribs on far-left & far-right exterior columns
    for vx in (78, 94, 506, 522):
        s.append(line(vx, 224, vx, 584, sw=2.2))
    # Cutaway Interior: Overhead Cold-Air Plenum Duct + 5 High-Density Racks + Battery UPS Cabinet!
    s.append(rrect(112, 232, 376, 344, 8, fill="white", sw=3.2))
    # Overhead HVAC Cold-Air Supply Ducting with Downward Vent Diffusers!
    s.append(rect(112, 232, 376, 48, fill="white", sw=3.0))
    for vx in range(148, 464, 76):
        s.append(rrect(vx, 250, 44, 22, 4, fill="white", sw=2.0))
    # 4 Server Rack Cabinets + 1 Tall Lithium UPS Power Cabinet inside container!
    for i in range(5):
        rx = 124 + i * 72
        s.append(rrect(rx, 298, 62, 262, 5, fill="white", sw=2.8))
        if i == 4:
            # Lithium-Ion Battery UPS Power Wall with lightning badge!
            s.append(rrect(rx + 10, 318, 42, 66, 4, fill="white", sw=2.2))
            for by in range(404, 544, 34):
                s.append(rrect(rx + 8, by, 46, 24, 4, fill="white", sw=2.0))
        else:
            for by in range(314, 548, 28):
                s.append(rect(rx + 8, by, 46, 18, fill="white", sw=1.8))
    # Heavy ISO Corner Castings & Concrete Foundation Piers underneath container!
    for px in (96, 282, 468):
        s.append(rrect(px, 596, 46, 78, 6, fill="white", sw=3.6))
    s.append(line(56, 676, 544, 676, sw=3.4))
    return s


def draw_45_submarine_fiber_cable_cross_section():
    s = draft_frame("medallion")
    # Precision Concentric Engineering Cross-Section of a Deep-Sea Transoceanic Submarine Fiber Cable!
    cx, cy = 300, 396
    # Layer 1 (Outermost): Thick Abrasion-Resistant Polyethylene Outer Jacket
    s.append(oval(cx, cy, 224, 224, fill="white", sw=4.4))
    s.append(oval(cx, cy, 198, 198, fill="white", sw=3.2))
    # Layer 2: Ring of 20 Stranded High-Tensile Galvanized Steel Armor Wires!
    for k in range(20):
        a = math.radians(k * 18)
        wx = cx + math.cos(a) * 174
        wy = cy + math.sin(a) * 174
        s.append(oval(wx, wy, 22, 22, fill="white", sw=2.8))
        s.append(oval(wx, wy, 8, 8, fill="white", sw=1.8))
    # Layer 3: Inner Waterproof Polyethylene Insulation Barrier
    s.append(oval(cx, cy, 148, 148, fill="white", sw=3.4))
    # Layer 4: High-Voltage Copper Power-Feed Conductor Ring + 12 Inner Steel Vault Strands!
    s.append(oval(cx, cy, 126, 126, fill="white", sw=3.0))
    for k in range(12):
        a = math.radians(k * 30)
        sx = cx + math.cos(a) * 102
        sy = cy + math.sin(a) * 102
        s.append(oval(sx, sy, 18, 18, fill="white", sw=2.4))
    # Layer 5: Hermetic Copper Tube Core Housing 6 Loose-Tube Optical Fiber Bundles!
    s.append(oval(cx, cy, 80, 80, fill="white", sw=3.6))
    s.append(oval(cx, cy, 66, 66, fill="white", sw=2.4))
    # Central King-Wire Strength Member + 6 Surrounding Multi-Fiber Optical Glass Tubes!
    s.append(oval(cx, cy, 16, 16, fill="white", sw=2.8))
    for k in range(6):
        a = math.radians(k * 60)
        fx = cx + math.cos(a) * 40
        fy = cy + math.sin(a) * 40
        s.append(oval(fx, fy, 18, 18, fill="white", sw=2.6))
        # Individual hair-thin optical fiber glass strands inside each tube!
        for j in range(3):
            ja = math.radians(j * 120)
            s.append(oval(fx + math.cos(ja) * 6, fy + math.sin(ja) * 6, 3.5, 3.5, fill="white", sw=1.6))
    # Bottom Callout Technical Spec Banner Bar
    s.append(rrect(88, 654, 424, 58, 10, fill="white", sw=3.0))
    for tx in (194, 300, 406):
        s.append(line(tx, 656, tx, 710, sw=2.0))
    return s


def draw_46_satellite_ground_control_station():
    s = draft_frame("arch")
    # High-Tech Satellite Constellation Ground Control Teleport Campus!
    # Orbital Satellite Trajectory Arcs & Two Relay Satellites gliding across upper sky!
    open_arc_curve(s, 300, 424, 248, 326, -155, -25, steps=18, sw=2.2)
    open_arc_curve(s, 300, 464, 232, 316, -150, -30, steps=16, sw=1.8)
    for sx, sy in ((184, 152), (416, 162)):
        s.append(rrect(sx - 16, sy - 16, 32, 32, 5, fill="white", sw=2.8))
        s.append(rect(sx - 56, sy - 10, 38, 20, fill="white", sw=2.2))
        s.append(rect(sx + 18, sy - 10, 38, 20, fill="white", sw=2.2))
    # Ground Horizon Line
    s.append(line(56, 636, 544, 636, sw=3.4))
    # LEFT: Giant Steerable Parabolic Telemetry Dish on Reinforced Concrete Pedestal!
    s.append(poly([(106, 636), (194, 636), (178, 468), (122, 468)], fill="white", sw=3.8))
    # Tilted parabolic dish bowl with tripod feedhorn!
    s.append(smooth_poly([(68, 366), (112, 456), (224, 444), (242, 336), (168, 366)], fill="white", sw=4.0))
    s.append(line(96, 388, 174, 298, sw=2.6))
    s.append(line(214, 366, 174, 298, sw=2.6))
    s.append(oval(174, 294, 14, 14, fill="white", sw=2.8))
    # CENTER: Iconic Geodesic Triangulated Radome Sphere protecting High-Speed Optical Dish!
    s.append(rrect(236, 578, 148, 58, 8, fill="white", sw=3.6))
    s.append(oval(310, 488, 102, 102, fill="white", sw=4.2))
    # Geodesic triangulated dome strut lattice inside sphere!
    s.append(reg_poly(310, 488, 54, 6, rot_deg=30, fill="white", sw=2.2))
    for k in range(6):
        a = math.radians(k * 60 + 30)
        s.append(line(310 + math.cos(a) * 54, 488 + math.sin(a) * 54,
                      310 + math.cos(a) * 100, 488 + math.sin(a) * 100, sw=2.0))
        a2 = math.radians((k + 1) * 60 + 30)
        s.append(line(310, 488, 310 + math.cos(a) * 54, 488 + math.sin(a) * 54, sw=1.8))
        s.append(line(310 + math.cos(a) * 54, 488 + math.sin(a) * 54,
                      310 + math.cos(a2) * 100, 488 + math.sin(a2) * 100, sw=1.6))
    # RIGHT: Secondary Dish & Operations Network Control Building!
    s.append(rrect(412, 496, 118, 140, 8, fill="white", sw=3.8))
    for wy in (520, 560):
        for wx in (428, 464, 496):
            s.append(rect(wx, wy, 24, 24, fill="white", sw=2.0))
    # Secondary steerable tracking dish mounted atop building roof
    s.append(rect(460, 434, 22, 62, fill="white", sw=3.0))
    s.append(rot_oval(471, 404, 52, 22, -28, fill="white", sw=3.4))
    s.append(line(471, 404, 444, 356, sw=2.4))
    s.append(oval(444, 354, 8, 8, fill="white", sw=2.2))
    return s


def draw_47_eight_gpu_ai_training_node():
    s = draft_frame("blueprint")
    # Open-Chassis Top-Down Engineering Blueprint of an Enterprise 8-GPU SXM AI Training Server Node!
    s.append(rrect(64, 86, 472, 628, 16, fill="white", sw=4.4))
    # FRONT COOLING WALL (Top): 6 High-Static-Pressure Dual-Rotor Hot-Swap Server Fans!
    for i in range(6):
        fx = 82 + i * 74
        s.append(rrect(fx, 106, 66, 66, 8, fill="white", sw=2.8))
        s.append(oval(fx + 33, 139, 22, 22, fill="white", sw=2.2))
        s.append(line(fx + 14, 139, fx + 52, 139, sw=1.8))
        s.append(line(fx + 33, 120, fx + 33, 158, sw=1.8))
    # CENTER HERO ZONE: 8x SXM Flagship AI Accelerator GPU Finned Heatsinks (2 Rows of 4) on NVLink Baseboard!
    s.append(rrect(82, 192, 436, 266, 10, fill="white", sw=3.4))
    # NVLink High-Speed Optical Switch Crossbar Bridge running down center between GPU rows!
    s.append(rect(96, 312, 408, 28, fill="white", sw=2.6))
    for nx in range(118, 490, 54):
        s.append(rect(nx, 316, 34, 20, fill="white", sw=1.8))
    for row in range(2):
        for col in range(4):
            gx = 96 + col * 104
            gy = 206 + row * 144
            s.append(rrect(gx, gy, 94, 96, 6, fill="white", sw=3.0))
            # Dense copper-fin heatsink cooling bars on every SXM GPU!
            for fx in range(gx + 12, gx + 88, 12):
                s.append(line(fx, gy + 8, fx, gy + 88, sw=1.7))
    # REAR HOST COMPUTE BAY (Bottom): Dual Host CPUs + 12 DDR5 Memory Channels + 4 Titanium Redundant PSUs!
    for cx in (188, 396):
        s.append(rrect(cx - 46, 482, 92, 92, 8, fill="white", sw=3.2))
        s.append(rrect(cx - 28, 500, 56, 56, 5, fill="white", sw=2.2))
        for dx in (cx - 78, cx - 62, cx + 52, cx + 68):
            s.append(rrect(dx, 482, 10, 92, 3, fill="white", sw=2.0))
    # 4 Rear Redundant 3000W Titanium Power Supplies along bottom edge!
    for i in range(4):
        px = 86 + i * 110
        s.append(rrect(px, 598, 98, 96, 8, fill="white", sw=3.2))
        s.append(rrect(px + 14, 616, 70, 32, 5, fill="white", sw=2.2))
        s.append(oval(px + 49, 672, 14, 14, fill="white", sw=2.2))
    return s


def draw_48_datacenter_chiller_cooling_plant():
    s = draft_frame("corners")
    # Industrial Infrastructure Engineering Scene: Data Center Chiller Plant & Twin Evaporative Cooling Towers!
    # Concrete Equipment Pad Horizon
    s.append(line(56, 686, 544, 686, sw=3.6))
    # UPPER HALF: Twin Industrial Mechanical-Draft Evaporative Cooling Towers with Fan Stacks!
    for tx in (86, 324):
        # Tapered upper exhaust fan shroud stack
        s.append(poly([(tx + 34, 104), (tx + 156, 104), (tx + 174, 168), (tx + 16, 168)], fill="white", sw=3.8))
        # Main slatted cooling tower louver body
        s.append(rrect(tx, 168, 190, 214, 10, fill="white", sw=4.2))
        for ly in range(192, 366, 26):
            s.append(rrect(tx + 16, ly, 158, 14, 4, fill="white", sw=2.0))
        # Tower cold-water collection basin plinth
        s.append(rrect(tx - 6, 382, 202, 34, 6, fill="white", sw=3.6))
    # Interconnecting Insulated Chilled-Water Supply & Return Header Pipes with Gate Valves!
    s.append(ribbon([(181, 416), (181, 474), (419, 474), (419, 416)], width=22, fill="white", sw=3.2))
    s.append(oval(300, 474, 24, 24, fill="white", sw=3.2))
    s.append(line(284, 474, 316, 474, sw=2.4))
    s.append(line(300, 458, 300, 490, sw=2.4))
    # LOWER HALF: Heavy Horizontal Centrifugal Shell-and-Tube Chiller Barrel & Dual Circulation Pumps!
    s.append(rrect(88, 524, 296, 134, 46, fill="white", sw=4.4))
    # Internal heat-exchanger ribbed bundle bands
    for cx in (152, 216, 280, 344):
        s.append(line(cx, 528, cx, 654, sw=2.6))
    s.append(rrect(176, 558, 120, 66, 8, fill="white", sw=3.0))
    # Structural saddle feet under chiller barrel
    s.append(rect(134, 658, 36, 28, fill="white", sw=3.4))
    s.append(rect(304, 658, 36, 28, fill="white", sw=3.4))
    # Vertical High-Flow Centrifugal Water Pump Skid & Pressure Gauge on bottom-right!
    s.append(rrect(418, 544, 104, 142, 12, fill="white", sw=4.0))
    s.append(oval(470, 616, 36, 36, fill="white", sw=3.2))
    s.append(oval(470, 616, 16, 16, fill="white", sw=2.4))
    s.append(ribbon([(384, 592), (418, 592)], width=18, fill="white", sw=3.0))
    return s


def draw_49_biometric_server_vault_entrance():
    s = draft_frame("arch")
    # Architectural Perspective of a Zero-Trust Biometric Data Center Security Vault Airlock!
    # Outer Armored Steel Blast Door Frame & Overhead Security Status Header!
    s.append(rrect(82, 114, 436, 596, 18, fill="white", sw=4.4))
    s.append(rrect(128, 132, 344, 48, 8, fill="white", sw=3.0))
    for lx in (164, 232, 300, 368, 436):
        s.append(oval(lx, 156, 10, 10, fill="white", sw=2.2))
    # Twin Ceiling Security CCTV Domes flanking vault entrance
    for cx in (132, 468):
        s.append(oval(cx, 212, 24, 18, fill="white", sw=2.8))
        s.append(oval(cx, 216, 9, 9, fill="white", sw=2.2))
    # Heavy Split Sliding Armored Vault Doors with Ballistic Glass Observation Window!
    s.append(rrect(108, 244, 248, 448, 10, fill="white", sw=4.0))
    # Reinforced Ballistic Glass Window revealing glowing Data Center Server Racks inside!
    s.append(rrect(134, 272, 196, 256, 10, fill="white", sw=3.4))
    for rx in (152, 206, 260):
        s.append(rrect(rx, 294, 44, 216, 4, fill="white", sw=2.4))
        for sy in range(312, 492, 26):
            s.append(line(rx + 6, sy, rx + 38, sy, sw=1.7))
    # Heavy horizontal steel crash-bar handle on armored door
    s.append(rrect(144, 558, 176, 36, 8, fill="white", sw=3.2))
    # RIGHT WALL PANEL: Multi-Factor Biometric Palm-Vein, Iris Retinal & Keycard Security Console!
    s.append(rrect(376, 256, 126, 412, 12, fill="white", sw=3.8))
    # Retinal Iris Optical Scanner Lens at top of security terminal
    s.append(rrect(394, 276, 90, 96, 8, fill="white", sw=2.8))
    s.append(oval(439, 324, 30, 30, fill="white", sw=2.8))
    s.append(oval(439, 324, 14, 14, fill="white", sw=2.2))
    # Illuminated Biometric Palm-Print Hand Scanner Pad in middle!
    s.append(rrect(394, 392, 90, 126, 8, fill="white", sw=2.8))
    s.append(rrect(418, 446, 42, 46, 12, fill="white", sw=2.4))
    for fx, fh in ((412, 34), (426, 46), (440, 48), (454, 42), (466, 28)):
        s.append(rrect(fx, 448 - fh, 10, fh, 5, fill="white", sw=2.0))
    # Numeric PIN Keypad Matrix at bottom of security console
    for r in range(3):
        for c in range(3):
            s.append(rrect(396 + c * 30, 538 + r * 34, 24, 26, 4, fill="white", sw=2.2))
    return s


def draw_50_cloud_edge_micro_datacenter_tower():
    s = draft_frame("blueprint")
    # Futuristic Vertical Cloud-Edge Micro-Datacenter Tower Integrated with 5G/6G Millimeter-Wave Mast!
    # Radiating Millimeter-Wave 5G/6G Signal Arcs from Top Mast Crown!
    for r in (44, 82, 120):
        open_arc_curve(s, 300, 152, r * 1.4, r * 0.85, -165, -15, steps=12, sw=2.2)
    # Upper Lattice Telecom Spire with 3 Directional 5G Sector Antenna Panels & Microwave Drum!
    s.append(poly([(276, 336), (292, 96), (308, 96), (324, 336)], fill="white", sw=3.6))
    # Cross-bracing lattice inside steel mast spire
    for my in (148, 206, 264):
        s.append(line(284, my, 316, my + 48, sw=2.0))
        s.append(line(316, my, 284, my + 48, sw=2.0))
    # Directional 5G/6G Sector Antenna Arrays mounted around mast head!
    s.append(rrect(224, 134, 34, 126, 8, fill="white", sw=3.2))
    s.append(rrect(342, 134, 34, 126, 8, fill="white", sw=3.2))
    s.append(line(258, 174, 288, 174, sw=2.6))
    s.append(line(312, 174, 342, 174, sw=2.6))
    s.append(line(258, 224, 284, 224, sw=2.6))
    s.append(line(316, 224, 342, 224, sw=2.6))
    # Circular Backhaul Microwave Relay Drum Dish on mid-mast
    s.append(oval(364, 294, 34, 34, fill="white", sw=3.2))
    s.append(oval(364, 294, 16, 16, fill="white", sw=2.2))
    # LOWER TOWER BASE: Armored Cylindrical/Hexagonal Multi-Deck Edge Compute Pod!
    s.append(rrect(134, 336, 332, 356, 20, fill="white", sw=4.4))
    # Deck 1 (Top): Edge AI Inference Compute Blade Shelf
    s.append(rrect(158, 360, 284, 96, 8, fill="white", sw=3.2))
    for bx in range(174, 424, 38):
        s.append(rrect(bx, 376, 28, 64, 4, fill="white", sw=2.2))
    # Deck 2 (Middle): Active Liquid-to-Air Cooling Heat-Exchanger Fan Bay!
    s.append(rrect(158, 472, 284, 92, 8, fill="white", sw=3.2))
    fan_wheel(s, 232, 518, 34, blades=7, hub_r=11, sw=2.0)
    fan_wheel(s, 368, 518, 34, blades=7, hub_r=11, sw=2.0)
    # Deck 3 (Bottom): Modular Lithium-Iron-Phosphate Battery Backup & Fiber Vault!
    s.append(rrect(158, 580, 284, 92, 8, fill="white", sw=3.2))
    for bx in (176, 266, 356):
        s.append(rrect(bx, 596, 74, 60, 6, fill="white", sw=2.4))
        s.append(line(bx + 14, 626, bx + 60, 626, sw=2.0))
    # Reinforced ground concrete foundation base
    s.append(rrect(96, 692, 408, 32, 8, fill="white", sw=4.0))
    return s


PART_1B_ITEMS = [
    # 3. Extreme Cooling & Mechanical PC Cutaways (26–30)
    ("Custom Distro-Plate Waterway Manifold", "Extreme Cooling & Mechanical PC Cutaways", draw_26_custom_distro_plate_manifold),
    ("Magnetic-Levitation Fan Exploded Assembly", "Extreme Cooling & Mechanical PC Cutaways", draw_27_maglev_fan_exploded_assembly),
    ("Laptop Vapor-Chamber & Blower Internals", "Extreme Cooling & Mechanical PC Cutaways", draw_28_laptop_vapor_chamber_internals),
    ("Phase-Change Sub-Zero Compressor Cooler", "Extreme Cooling & Mechanical PC Cutaways", draw_29_phase_change_compressor_cooler),
    ("Peltier Thermoelectric Cryo-Cooler Array", "Extreme Cooling & Mechanical PC Cutaways", draw_30_peltier_thermoelectric_cooler),
    # 4. Storage Mechanics & Optical Precision (31–40)
    ("Multi-Platter Enterprise Hard Drive Cutaway", "Storage Mechanics & Optical Precision", draw_31_multiplatter_enterprise_hdd),
    ("Blu-Ray Optical Laser Pickup Mechanism", "Storage Mechanics & Optical Precision", draw_32_bluray_optical_laser_pickup),
    ("3D V-NAND Flash Memory Staircase Array", "Storage Mechanics & Optical Precision", draw_33_3d_vnand_flash_memory_array),
    ("8-Bay Rackmount RAID Storage Cutaway", "Storage Mechanics & Optical Precision", draw_34_rackmount_raid_storage_array),
    ("Enterprise LTO Tape Library Robot Vault", "Storage Mechanics & Optical Precision", draw_35_lto_tape_library_robot_vault),
    ("Quad-NVMe PCIe Gen5 Active Carrier Card", "Storage Mechanics & Optical Precision", draw_36_nvme_pcie_quad_carrier_card),
    ("SDXC & CFexpress Card Internal Teardown", "Storage Mechanics & Optical Precision", draw_37_sd_and_cfexpress_teardown),
    ("Vintage Magnetic Core Memory Woven Matrix", "Storage Mechanics & Optical Precision", draw_38_magnetic_core_memory_matrix),
    ("Holographic Glass Crystal Optical Storage", "Storage Mechanics & Optical Precision", draw_39_holographic_crystal_optical_storage),
    ("Dual-Actuator Hard Drive Gimbal Macro", "Storage Mechanics & Optical Precision", draw_40_dual_actuator_hdd_gimbal_macro),
    # 5. Supercomputers & Hyperscale Data Centers (41–50)
    ("Hyperscale Data Center Cold-Aisle Corridor", "Supercomputers & Hyperscale Data Centers", draw_41_hyperscale_datacenter_corridor),
    ("Exascale Liquid-Cooled Supercomputer Hall", "Supercomputers & Hyperscale Data Centers", draw_42_exascale_supercomputer_hall),
    ("Subsea Underwater Data Center Vessel", "Supercomputers & Hyperscale Data Centers", draw_43_subsea_underwater_datacenter_pod),
    ("Modular Shipping-Container Edge Datacenter", "Supercomputers & Hyperscale Data Centers", draw_44_modular_container_edge_datacenter),
    ("Submarine Transoceanic Fiber Cable Cutaway", "Supercomputers & Hyperscale Data Centers", draw_45_submarine_fiber_cable_cross_section),
    ("Satellite Constellation Ground Station", "Supercomputers & Hyperscale Data Centers", draw_46_satellite_ground_control_station),
    ("8-GPU SXM AI Training Server Blueprint", "Supercomputers & Hyperscale Data Centers", draw_47_eight_gpu_ai_training_node),
    ("Data Center Chiller Plant & Cooling Towers", "Supercomputers & Hyperscale Data Centers", draw_48_datacenter_chiller_cooling_plant),
    ("Zero-Trust Biometric Server Vault Airlock", "Supercomputers & Hyperscale Data Centers", draw_49_biometric_server_vault_entrance),
    ("Cloud Edge 5G Micro-Datacenter Tower", "Supercomputers & Hyperscale Data Centers", draw_50_cloud_edge_micro_datacenter_tower),
]
