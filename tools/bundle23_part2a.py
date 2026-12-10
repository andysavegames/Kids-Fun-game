"""
Bundle 23 Part 2A — Drawings 51–75 (Hard Level: Computer Architecture & Circuit Engineering)
  51–60: Historic Computing Machines & Mechanical Logic
  61–70: Robotics, Mechatronics & Embedded Actuators
  71–75: Network, Telecom & Photonic Routing (Part 1)
All coordinates strictly within x=[44..556], y=[44..756] on 600x800 canvas.
"""
import math
from bundle_uniqueness import poly, oval, rrect, line, open_curve as _raw_open_curve
from bundle23_part1a import (
    rect,
    ribbon,
    reg_poly,
    open_arc_curve,
    draft_frame,
    fan_wheel,
    ic_chip,
)


def open_curve(s, ctrl, sw=3.0, steps=5):
    s.extend(_raw_open_curve(ctrl, sw=sw, steps=steps))


def gear_wheel(s, cx, cy, r_outer, r_inner, teeth=12, hub_r=18, sw=2.6):
    """Draws a crisp mechanical spur gear with square teeth and spoked hub."""
    pts = []
    step = 360.0 / teeth
    for i in range(teeth):
        a0 = math.radians(i * step)
        a1 = math.radians(i * step + step * 0.22)
        a2 = math.radians(i * step + step * 0.30)
        a3 = math.radians(i * step + step * 0.70)
        a4 = math.radians(i * step + step * 0.78)
        pts.append((cx + math.cos(a0) * r_inner, cy + math.sin(a0) * r_inner))
        pts.append((cx + math.cos(a1) * r_inner, cy + math.sin(a1) * r_inner))
        pts.append((cx + math.cos(a2) * r_outer, cy + math.sin(a2) * r_outer))
        pts.append((cx + math.cos(a3) * r_outer, cy + math.sin(a3) * r_outer))
        pts.append((cx + math.cos(a4) * r_inner, cy + math.sin(a4) * r_inner))
    s.append(poly(pts, fill="white", sw=sw))
    s.append(oval(cx, cy, r_inner * 0.74, r_inner * 0.74, fill="white", sw=max(1.8, sw - 0.6)))
    for k in range(4):
        ang = math.radians(k * 90 + 45)
        s.append(line(
            cx + math.cos(ang) * hub_r, cy + math.sin(ang) * hub_r,
            cx + math.cos(ang) * (r_inner * 0.74), cy + math.sin(ang) * (r_inner * 0.74),
            sw=2.0,
        ))
    s.append(oval(cx, cy, hub_r, hub_r, fill="white", sw=2.2))
    s.append(oval(cx, cy, max(5, hub_r * 0.42), max(5, hub_r * 0.42), fill="white", sw=1.8))


# ===========================================================================
# 51–60: HISTORIC COMPUTING MACHINES & MECHANICAL LOGIC
# ===========================================================================

def draw_51_babbage_analytical_engine():
    s = draft_frame("arch")
    # Victorian Brass Mechanical Mill: Interlocking Columnar Number Wheels & Differential Spur Gears!
    # Cast-iron Gothic-style base pedestal & crown entablature
    s.append(rrect(74, 650, 452, 54, 10, fill="white", sw=4.0))
    s.append(rrect(94, 622, 412, 32, 8, fill="white", sw=3.2))
    s.append(rrect(88, 126, 424, 34, 8, fill="white", sw=3.6))
    # 3 Towering Vertical Brass Number-Wheel Register Shafts!
    for sx in (154, 300, 446):
        s.append(rect(sx - 9, 158, 18, 466, fill="white", sw=2.8))
        # Stacked engraved decimal counting drums along each column
        for dy in (194, 276, 358, 440, 522):
            s.append(rrect(sx - 44, dy, 88, 46, 8, fill="white", sw=3.0))
            for tx in range(sx - 28, sx + 32, 14):
                s.append(line(tx, dy + 6, tx, dy + 40, sw=1.6))
    # Giant Central Interlocking Horizontal Transfer Gears Bridging the 3 Columns!
    gear_wheel(s, 227, 320, 56, 44, teeth=10, hub_r=14, sw=2.6)
    gear_wheel(s, 373, 402, 56, 44, teeth=10, hub_r=14, sw=2.6)
    gear_wheel(s, 227, 484, 52, 40, teeth=10, hub_r=13, sw=2.6)
    # Right Hand-Crank Flywheel & Jacquard Punch-Card Chain Feed at Top!
    s.append(ribbon([(470, 564), (534, 564), (534, 492)], width=14, fill="white", sw=2.8))
    s.append(rrect(518, 466, 32, 34, 6, fill="white", sw=2.8))
    return s


def draw_52_enigma_cipher_rotor_machine():
    s = draft_frame("corners")
    # Classic Electro-Mechanical 3-Rotor Cipher Machine Cutaway: Scrambler Wheels + Lampboard + Steckerbrett Plugboard!
    # Oak outer housing frame
    s.append(rrect(68, 86, 464, 622, 16, fill="white", sw=4.2))
    # TOP SECTION: 3 Stepped Thumbwheel Scrambler Rotors + Reflector Drum + Letter Windows!
    s.append(rrect(92, 110, 416, 178, 10, fill="white", sw=3.2))
    for rx in (164, 274, 384):
        # Notched brass thumbwheel ring
        s.append(rrect(rx - 22, 128, 44, 142, 8, fill="white", sw=3.2))
        for ny in range(140, 264, 16):
            s.append(line(rx - 18, ny, rx + 18, ny, sw=2.0))
        # Adjacent alphabet display window
        s.append(rrect(rx + 28, 176, 32, 44, 5, fill="white", sw=2.4))
        s.append(rect(rx + 35, 186, 18, 24, fill="white", sw=1.8))
    # Internal wiring reflector drum on far left
    s.append(rrect(104, 144, 30, 110, 6, fill="white", sw=2.8))
    # MIDDLE SECTION: Illuminated Circular Glow-Lamp Matrix (3 staggered rows)!
    s.append(rrect(92, 304, 416, 152, 10, fill="white", sw=3.0))
    for row_i, (cnt, rx0) in enumerate(((8, 132), (7, 156), (8, 132))):
        ly = 336 + row_i * 44
        for c in range(cnt):
            s.append(oval(rx0 + c * 48, ly, 16, 16, fill="white", sw=2.2))
            s.append(oval(rx0 + c * 48, ly, 7, 7, fill="white", sw=1.5))
    # LOWER SECTION: Typewriter Mechanical Keys + Front Steckerbrett Patch-Cable Plugboard!
    s.append(rrect(92, 472, 416, 98, 10, fill="white", sw=3.0))
    for row_i, cnt in ((0, 9), (1, 8)):
        ky = 500 + row_i * 42
        kx0 = 124 + row_i * 22
        for c in range(cnt):
            s.append(oval(kx0 + c * 44, ky, 15, 15, fill="white", sw=2.4))
    # Front Patchboard sockets with sweeping cross-patched cipher cords!
    s.append(rrect(92, 586, 416, 100, 10, fill="white", sw=3.2))
    for px in range(122, 488, 36):
        s.append(oval(px, 616, 8, 8, fill="white", sw=2.0))
        s.append(oval(px, 654, 8, 8, fill="white", sw=2.0))
    open_curve(s, [(158, 616), (220, 682), (338, 654)], sw=3.2)
    open_curve(s, [(266, 616), (344, 686), (446, 616)], sw=3.2)
    return s


def draw_53_eniac_vacuum_tube_rack():
    s = draft_frame("blueprint")
    # Monumental 1946 ENIAC Electronic Numerical Integrator Accumulator Panel & Vacuum Tube Bay!
    # Twin tall steel equipment cabinets side-by-side
    for cx in (72, 312):
        s.append(rrect(cx, 88, 216, 618, 10, fill="white", sw=3.8))
        # Top Neon Decade-Counter Indicator Matrix (4 rows x 5 bulbs)
        s.append(rrect(cx + 16, 108, 184, 144, 6, fill="white", sw=2.8))
        for r in range(4):
            for c in range(5):
                s.append(oval(cx + 38 + c * 35, 132 + r * 32, 9, 9, fill="white", sw=2.0))
        # Exposed Glass Thermionic Vacuum Tube Rack Shelf (6 tall tubes per cabinet!)
        s.append(rrect(cx + 16, 268, 184, 126, 6, fill="white", sw=2.8))
        for i in range(5):
            tx = cx + 38 + i * 35
            s.append(rrect(tx - 11, 290, 22, 68, 10, fill="white", sw=2.4))
            s.append(line(tx, 304, tx, 354, sw=1.6))
            s.append(rect(tx - 12, 358, 24, 18, fill="white", sw=2.2))
        # Rotary Function-Table Selector Dials (3x2 grid)
        for r in range(2):
            for c in range(3):
                dx = cx + 46 + c * 62
                dy = 442 + r * 66
                s.append(oval(dx, dy, 22, 22, fill="white", sw=2.6))
                s.append(line(dx, dy, dx + 14, dy - 10, sw=2.4))
        # Bottom Heavy Trunk-Cable Patch Bay Sockets!
        s.append(rrect(cx + 16, 558, 184, 128, 6, fill="white", sw=2.8))
        for r in range(3):
            for c in range(5):
                s.append(oval(cx + 38 + c * 35, 586 + r * 36, 9, 9, fill="white", sw=2.0))
    # Heavy braided trunk patch cords looping across the twin cabinets!
    open_curve(s, [(145, 622), (300, 696), (420, 586)], sw=3.6)
    open_curve(s, [(215, 658), (300, 722), (385, 658)], sw=3.6)
    return s


def draw_54_punch_card_tabulator():
    s = draft_frame("corners")
    # Classic 80-Column Hollerith Punch Card & Electro-Mechanical Card Reader Roller Blueprint!
    # Top Precision 80-Column Corner-Clipped Hollerith Punch Card!
    s.append(poly([(106, 92), (528, 92), (528, 344), (72, 344), (72, 128)], fill="white", sw=4.0))
    # Printed column rule tracks & crisp rectangular punched bit-holes in binary cadence!
    for ry in range(132, 328, 24):
        s.append(line(92, ry, 508, ry, sw=1.3))
    punch_pattern = [
        (0, 1), (0, 4), (1, 2), (1, 6), (2, 0), (2, 5), (3, 3), (3, 7),
        (4, 1), (4, 5), (5, 2), (5, 4), (6, 0), (6, 6), (7, 3), (7, 7),
        (8, 1), (8, 4), (9, 2), (9, 6), (10, 0), (10, 5), (11, 3), (11, 7),
    ]
    for col, row in punch_pattern:
        px = 104 + col * 33
        py = 136 + row * 24
        s.append(rect(px, py, 16, 18, fill="white", sw=2.4))
    # Bottom Cutaway: Motorized Card-Feed Rollers, Brass Contact Brushes & Sorting Pockets!
    s.append(rrect(72, 392, 456, 304, 14, fill="white", sw=4.0))
    # Twin rubber pinch feed rollers + stainless contact sensing drum!
    for rx in (148, 300, 452):
        s.append(oval(rx, 466, 46, 46, fill="white", sw=3.4))
        s.append(oval(rx, 466, 18, 18, fill="white", sw=2.4))
        s.append(line(rx - 32, 466, rx + 32, 466, sw=1.8))
    # Brass wire-brush reader comb hovering over sensing drum
    s.append(rrect(224, 370, 152, 38, 6, fill="white", sw=3.0))
    for bx in range(242, 368, 14):
        s.append(line(bx, 408, bx, 434, sw=2.0))
    # 5 Electromechanical Solenoid Relay Counter Wheels at base!
    for i in range(5):
        sx = 100 + i * 82
        s.append(rrect(sx, 558, 68, 114, 8, fill="white", sw=2.8))
        s.append(rrect(sx + 10, 574, 48, 38, 4, fill="white", sw=2.0))
        s.append(oval(sx + 34, 642, 16, 16, fill="white", sw=2.2))
    return s


def draw_55_apollo_guidance_rope_memory():
    s = draft_frame("medallion")
    # Historic Apollo Guidance Computer (AGC) DSKY Interface + Woven Core-Rope Memory Module!
    # Upper-Half: Iconic AGC DSKY Display & Keyboard Unit!
    s.append(rrect(88, 92, 424, 344, 14, fill="white", sw=4.0))
    # Left Caution & Warning Annunciator Matrix (2x5 indicator tiles)
    s.append(rrect(112, 116, 156, 182, 8, fill="white", sw=2.8))
    for r in range(5):
        for c in range(2):
            s.append(rect(122 + c * 70, 128 + r * 32, 62, 24, fill="white", sw=1.8))
    # Right Electroluminescent 7-Segment PROG / VERB / NOUN & 3 Register Readouts!
    s.append(rrect(288, 116, 200, 182, 8, fill="white", sw=3.0))
    for r in range(3):
        s.append(rrect(304, 132 + r * 54, 168, 40, 4, fill="white", sw=2.2))
        for dx in range(324, 464, 32):
            s.append(line(dx, 138 + r * 54, dx, 166 + r * 54, sw=1.6))
    # Bottom DSKY Square Pushbutton Keypad (2 rows x 7 square tactile keys)
    for r in range(2):
        for c in range(7):
            s.append(rrect(116 + c * 54, 320 + r * 52, 44, 42, 5, fill="white", sw=2.4))
    # Lower-Half: Hand-Woven Ferrite Core-Rope Read-Only Memory Tray Module!
    s.append(rrect(88, 462, 424, 242, 14, fill="white", sw=3.8))
    # 2 Rows of 6 Toroidal Permalloy Ribbon Cores threaded with serpentine sense-wires!
    for r in range(2):
        cy = 532 + r * 98
        s.append(line(110, cy, 490, cy, sw=2.2))
        for c in range(6):
            cx = 140 + c * 64
            s.append(oval(cx, cy, 24, 24, fill="white", sw=3.0))
            s.append(oval(cx, cy, 11, 11, fill="white", sw=2.2))
            # Threaded wire stitch diagonals
            s.append(line(cx - 18, cy - 26, cx + 18, cy + 26, sw=1.8))
    return s


def draw_56_pdp11_front_switch_panel():
    s = draft_frame("blueprint")
    # Iconic 1970s PDP-11 Minicomputer Front Console with Binary Address/Data Lamps & Paddle Toggle Switches!
    # Heavy Rackmount Bezel with Side Rack-Ears & Mounting Slots
    s.append(rrect(58, 126, 484, 548, 12, fill="white", sw=4.2))
    for ex in (74, 526):
        for ey in (164, 398, 634):
            s.append(rrect(ex - 8, ey - 16, 16, 32, 6, fill="white", sw=2.4))
    # Inner Recessed Control Console Faceplate
    s.append(rrect(98, 148, 404, 504, 8, fill="white", sw=3.2))
    # Section 1: 16-Bit Binary ADDRESS LED Indicator Bank (grouped in octal triplets!)
    s.append(rrect(116, 174, 368, 92, 6, fill="white", sw=2.6))
    for i in range(12):
        lx = 136 + i * 29 + (8 if i >= 6 else 0)
        s.append(oval(lx, 214, 10, 10, fill="white", sw=2.2))
        s.append(rect(lx - 7, 236, 14, 16, fill="white", sw=1.6))
    # Section 2: 16-Bit Binary DATA Register & Status Lamps + Rotary Mode Knob!
    s.append(rrect(116, 286, 368, 112, 6, fill="white", sw=2.6))
    for i in range(8):
        lx = 136 + i * 32
        s.append(oval(lx, 326, 10, 10, fill="white", sw=2.2))
        s.append(oval(lx, 364, 10, 10, fill="white", sw=2.2))
    # Keyed Power Lock & Rotary Display Selector Dial on right
    s.append(oval(432, 344, 34, 34, fill="white", sw=3.0))
    s.append(poly([(422, 314), (442, 314), (438, 374), (426, 374)], fill="white", sw=2.2))
    # Section 3: Signature Row of 10 Color-Grouped Molded Paddle Toggle Switches (Load Addr, Exam, Dep, Cont, Start)!
    s.append(rrect(116, 422, 368, 198, 6, fill="white", sw=3.0))
    for i in range(9):
        sx = 132 + i * 38
        # Switch recess pocket
        s.append(rrect(sx, 456, 30, 118, 4, fill="white", sw=2.2))
        # Tapered paddle lever (alternating UP and DOWN positions!)
        if i % 3 == 0:
            s.append(poly([(sx + 4, 464), (sx + 26, 464), (sx + 22, 520), (sx + 8, 520)], fill="white", sw=2.4))
        else:
            s.append(poly([(sx + 8, 514), (sx + 22, 514), (sx + 26, 566), (sx + 4, 566)], fill="white", sw=2.4))
    return s


def draw_57_cray1_vector_supercomputer():
    s = draft_frame("arch")
    # Iconic 1976 Cray-1 C-Shaped Horseshoe Vector Supercomputer with Padded Bench & Freon Cooling Columns!
    # Architectural 3/4 Isometric Elevation of the 12-Column C-Shaped Tower!
    # Circular outer cushioned power-supply bench base wrapping around tower
    s.append(oval(300, 614, 218, 76, fill="white", sw=4.0))
    s.append(oval(300, 580, 218, 76, fill="white", sw=4.0))
    # Radial bench seat upholstery segments around the circular plinth
    for k in range(10):
        ang = math.radians(15 + k * 16.5)
        x1, y1 = 300 + math.cos(ang) * 144, 580 + math.sin(ang) * 50
        x2, y2 = 300 + math.cos(ang) * 218, 580 + math.sin(ang) * 76
        s.append(line(x1, y1, x2, y2, sw=2.2))
    # Central Cylindrical-Polygon Vector-Logic Column Core (9 visible vertical faceted modules!)
    col_xs = [146, 178, 214, 256, 300, 344, 386, 422, 454]
    # Top C-shaped crown cap
    s.append(oval(300, 168, 154, 46, fill="white", sw=4.0))
    s.append(oval(300, 168, 76, 22, fill="white", sw=2.8))
    # Main tower drum walls & vertical glass-door PCB module columns
    s.append(poly([(146, 168), (146, 564), (300, 612), (454, 564), (454, 168)], fill="white", sw=3.8))
    for i in range(len(col_xs) - 1):
        x1, x2 = col_xs[i], col_xs[i + 1]
        y_bot1 = 564 + math.sin(math.pi * i / 8.0) * 44
        y_bot2 = 564 + math.sin(math.pi * (i + 1) / 8.0) * 44
        s.append(line(x1, 186, x1, y_bot1, sw=2.6))
        # Stacked horizontal ECL logic module cards inside each glass column!
        for ly in range(226, 540, 38):
            s.append(line(x1 + 4, ly, x2 - 4, ly, sw=1.6))
    # Overhead Freon cooling manifold crown pipes & floor conduit
    for cx in (224, 300, 376):
        s.append(rect(cx - 10, 108, 20, 62, fill="white", sw=2.6))
    s.append(rrect(196, 94, 208, 26, 8, fill="white", sw=3.2))
    return s


def draw_58_curta_mechanical_calculator():
    s = draft_frame("medallion")
    # Precision Cutaway of a Curta Hand-Cranked Cylindrical Stepped-Drum Pocket Calculator!
    # Top Operating Crank Handle & Knurled Shaft
    s.append(rrect(280, 92, 40, 88, 6, fill="white", sw=3.4))
    s.append(rrect(280, 92, 162, 28, 8, fill="white", sw=3.4))
    s.append(rrect(418, 64, 34, 72, 12, fill="white", sw=3.2))
    # Upper Knurled Rotating Result & Revolution Counter Carriage Collar!
    s.append(rrect(162, 178, 276, 86, 12, fill="white", sw=4.0))
    for cx in range(182, 424, 28):
        s.append(rect(cx, 198, 20, 42, fill="white", sw=2.0))
    # Main Cylindrical Body Split into Precision Cutaway Showing the Central Leibniz Stepped Drum!
    s.append(rrect(152, 264, 296, 382, 16, fill="white", sw=4.2))
    # Left Half: External Digit-Setting Slider Knobs (4 vertical stepped setting channels)
    for i in range(4):
        sx = 176 + i * 28
        s.append(rrect(sx, 294, 16, 316, 5, fill="white", sw=2.2))
        ky = 328 + (i * 58) % 210
        s.append(rrect(sx - 5, ky, 26, 34, 6, fill="white", sw=2.6))
    # Right Half Cutaway Window: Central Stepped Leibniz Drum Cylinder with 9 Graduated Gear Ribs!
    s.append(rrect(294, 292, 134, 324, 8, fill="white", sw=3.0))
    s.append(rect(348, 292, 24, 324, fill="white", sw=2.4))
    for step_i in range(9):
        ty = 314 + step_i * 31
        w = 24 + step_i * 10
        s.append(rect(360 - w * 0.5, ty, w, 18, fill="white", sw=2.2))
    # Bottom Knurled Grip Base Ring & Clearing Ring Lever!
    s.append(rrect(142, 646, 316, 56, 12, fill="white", sw=4.0))
    for kx in range(162, 444, 18):
        s.append(line(kx, 654, kx, 694, sw=2.0))
    return s


def draw_59_crt_electron_gun_cutaway():
    s = draft_frame("blueprint")
    # Cross-Sectional Engineering Diagram of a Color Cathode-Ray Tube (CRT) Monitor Electron Gun & Shadow Mask!
    # Iconic Flared Glass Vacuum Funnel & Curved Phosphor Screen Faceplate (oriented horizontally!)
    s.append(poly([
        (72, 340), (224, 340), (446, 152), (518, 152),
        (532, 400), (518, 648), (446, 648), (224, 460), (72, 460),
    ], fill="white", sw=4.2))
    # Rear Glass Neck Internal RGB Electron Gun Assembly (Heater, Cathode, Control Grids, Focusing Anodes)!
    s.append(rrect(88, 362, 134, 76, 6, fill="white", sw=2.8))
    for gx in (116, 146, 176, 202):
        s.append(rect(gx, 356, 16, 88, fill="white", sw=2.4))
    # Copper Electromagnetic Horizontal & Vertical Deflection Yoke Coils hugging the neck-to-funnel flare!
    s.append(poly([(224, 320), (308, 266), (308, 344), (224, 366)], fill="white", sw=3.2))
    s.append(poly([(224, 480), (308, 534), (308, 456), (224, 434)], fill="white", sw=3.2))
    for cy in range(282, 340, 14):
        s.append(line(236, cy + 36, 302, cy, sw=1.8))
        s.append(line(236, 800 - cy - 36, 302, 800 - cy, sw=1.8))
    # High-Voltage Anode Cap & Flyback Transformer Lead on top of funnel!
    s.append(rrect(334, 126, 64, 42, 8, fill="white", sw=3.0))
    s.append(ribbon([(366, 126), (366, 92), (168, 92), (168, 268)], width=12, fill="white", sw=2.6))
    s.append(rrect(128, 232, 80, 68, 8, fill="white", sw=3.0))
    # 3 Diverging RGB Electron Beams Sweeping Across Vacuum Interior to Aperture Grille & Phosphor Triad Screen!
    for by in (206, 304, 400, 496, 594):
        s.append(line(222, 400, 486, by, sw=2.0))
    # Perforated Invar Shadow Mask & RGB Phosphor Stripe Screen on Right!
    s.append(rect(476, 168, 18, 464, fill="white", sw=2.8))
    s.append(rect(498, 168, 18, 464, fill="white", sw=2.8))
    for py in range(186, 622, 26):
        s.append(line(478, py, 514, py, sw=1.8))
    return s


def draw_60_teletype_paper_tape_punch():
    s = draft_frame("corners")
    # Vintage 8-Channel Perforated Paper Tape Reader/Punch Mechanism & Sprocket Feed Reels!
    # Twin Large Flanged Tape Supply & Take-Up Reels at Top Left & Top Right!
    for rx in (168, 432):
        s.append(oval(rx, 218, 102, 102, fill="white", sw=4.0))
        s.append(oval(rx, 218, 82, 82, fill="white", sw=2.6))
        for k in range(3):
            ang = math.radians(k * 120 - 30)
            s.append(oval(rx + math.cos(ang) * 48, 218 + math.sin(ang) * 48, 20, 20, fill="white", sw=2.4))
        s.append(oval(rx, 218, 22, 22, fill="white", sw=3.0))
        s.append(oval(rx, 218, 9, 9, fill="white", sw=2.0))
    # Continuous Perforated Paper Tape Looping Through Lower Precision Punch-Die Block!
    s.append(ribbon([(106, 298), (106, 488), (494, 488), (494, 298)], width=56, fill="white", sw=3.4))
    # Crisp 8-Bit Perforated ASCII Hole Rows + Tiny Center Sprocket Feed Holes along horizontal tape span!
    for tx in range(138, 476, 24):
        # Center sprocket drive hole
        s.append(oval(tx, 488, 4, 4, fill="white", sw=1.8))
        # Data channel punch holes above & below sprocket track
        if (tx // 24) % 2 == 0:
            s.append(oval(tx, 468, 6, 6, fill="white", sw=2.0))
        if (tx // 24) % 3 != 0:
            s.append(oval(tx, 506, 6, 6, fill="white", sw=2.0))
    # Central Electromagnetic 8-Pin Punch Head & Star-Wheel Optical Reader Assembly!
    s.append(rrect(218, 366, 164, 92, 10, fill="white", sw=3.6))
    for px in range(236, 370, 18):
        s.append(rect(px, 386, 10, 56, fill="white", sw=2.0))
    # Bottom Mechanical Solenoid Camshaft & Drive Motor Housing!
    s.append(rrect(112, 566, 376, 126, 12, fill="white", sw=4.0))
    gear_wheel(s, 184, 628, 42, 32, teeth=10, hub_r=11, sw=2.4)
    gear_wheel(s, 416, 628, 42, 32, teeth=10, hub_r=11, sw=2.4)
    s.append(rrect(246, 588, 108, 80, 8, fill="white", sw=2.8))
    for cy in (608, 628, 648):
        s.append(line(258, cy, 342, cy, sw=1.8))
    return s


# ===========================================================================
# 61–70: ROBOTICS, MECHATRONICS & EMBEDDED ACTUATORS
# ===========================================================================

def draw_61_six_axis_robot_arm():
    s = draft_frame("blueprint")
    # Heavy-Duty 6-Axis Articulated Industrial Manufacturing Robot Arm Blueprint!
    # Heavy Anchored Turret Pedestal Base (Axis 1 Yaw)
    s.append(rrect(126, 636, 236, 66, 10, fill="white", sw=4.2))
    for bx in (152, 206, 282, 336):
        s.append(oval(bx, 668, 9, 9, fill="white", sw=2.2))
    s.append(poly([(164, 636), (186, 524), (302, 524), (324, 636)], fill="white", sw=4.0))
    # Lower Arm Casting (Axis 2 Shoulder to Axis 3 Elbow) sweeping upward-left!
    s.append(ribbon([(244, 524), (144, 312)], width=68, fill="white", sw=4.0))
    # Hydraulic / Pneumatic Counterbalance Cylinder alongside Lower Arm
    s.append(ribbon([(298, 562), (206, 362)], width=24, fill="white", sw=2.8))
    # Upper Forearm Boom (Axis 3 Elbow to Axis 4/5 Wrist) sweeping rightward across upper canvas!
    s.append(ribbon([(144, 312), (412, 212)], width=54, fill="white", sw=4.0))
    # Flexible Dress-Pack Corrugated Cable Conduit arching smoothly over elbow!
    open_curve(s, [(172, 474), (82, 338), (134, 218), (334, 168)], sw=4.2)
    open_curve(s, [(184, 468), (96, 338), (144, 232), (336, 182)], sw=2.2)
    # 3 Precision Circular Servo-Actuator Joint Housings (Shoulder, Elbow, Wrist)!
    for jx, jy, jr in ((244, 524, 46), (144, 312, 42), (412, 212, 34)):
        s.append(oval(jx, jy, jr, jr, fill="white", sw=3.8))
        s.append(oval(jx, jy, jr * 0.56, jr * 0.56, fill="white", sw=2.6))
        for k in range(6):
            ang = math.radians(k * 60)
            s.append(oval(jx + math.cos(ang) * (jr * 0.78), jy + math.sin(ang) * (jr * 0.78), 4, 4, fill="white", sw=1.6))
    # Axis 6 Rotating Flange & Parallel Pneumatic End-Effector Gripper Holding a Silicon Wafer/Part!
    s.append(rrect(438, 194, 44, 82, 6, fill="white", sw=3.2))
    s.append(poly([(444, 276), (432, 354), (452, 354), (458, 276)], fill="white", sw=2.8))
    s.append(poly([(476, 276), (488, 354), (468, 354), (462, 276)], fill="white", sw=2.8))
    s.append(rrect(444, 334, 32, 42, 5, fill="white", sw=2.4))
    return s


def draw_62_harmonic_drive_gear_cutaway():
    s = draft_frame("medallion")
    # Precision Concentric Cross-Section of a Zero-Backlash Harmonic Strain-Wave Robot Joint Gear!
    # Outer Rigid Circular Spline Housing with 8 Mounting Bolt Flanges!
    s.append(oval(300, 400, 216, 216, fill="white", sw=4.2))
    for k in range(8):
        ang = math.radians(k * 45)
        bx, by = 300 + math.cos(ang) * 194, 400 + math.sin(ang) * 194
        s.append(oval(bx, by, 14, 14, fill="white", sw=2.4))
        s.append(oval(bx, by, 6, 6, fill="white", sw=1.8))
    # Internal Toothed Circular Spline Ring (24 radial gear notches!)
    s.append(oval(300, 400, 172, 172, fill="white", sw=3.4))
    for k in range(24):
        ang = math.radians(k * 15)
        x1, y1 = 300 + math.cos(ang) * 158, 400 + math.sin(ang) * 158
        x2, y2 = 300 + math.cos(ang) * 172, 400 + math.sin(ang) * 172
        s.append(line(x1, y1, x2, y2, sw=2.4))
    # Flexible Elliptical Thin-Walled Steel Flexspline Ring engaging teeth at major axis poles!
    s.append(oval(300, 400, 158, 126, fill="white", sw=3.6))
    s.append(oval(300, 400, 138, 108, fill="white", sw=2.8))
    # Elliptical Wave-Generator Ball Bearing Ring (16 precision steel bearing balls arranged on ellipse!)
    for k in range(16):
        ang = math.radians(k * 22.5)
        bx = 300 + math.cos(ang) * 124
        by = 400 + math.sin(ang) * 94
        s.append(oval(bx, by, 13, 13, fill="white", sw=2.4))
    # Inner Elliptical Wave-Generator Cam Plug & Splined Motor Input Shaft!
    s.append(oval(300, 400, 108, 78, fill="white", sw=3.4))
    s.append(oval(300, 400, 48, 48, fill="white", sw=3.2))
    s.append(rect(288, 344, 24, 22, fill="white", sw=2.4))  # Keyway slot
    s.append(oval(300, 400, 22, 22, fill="white", sw=2.4))
    return s


def draw_63_brushless_gimbal_motor():
    s = draft_frame("blueprint")
    # Detailed Axial Cutaway of a High-Torque Brushless Outrunner Servo Motor & Optical Encoder Disc!
    # Outer Neodymium Permanent-Magnet Bell Rotor Ring (16 alternating curved magnet arcs!)
    s.append(oval(300, 348, 198, 198, fill="white", sw=4.2))
    s.append(oval(300, 348, 174, 174, fill="white", sw=3.0))
    for k in range(16):
        ang = math.radians(k * 22.5)
        s.append(line(
            300 + math.cos(ang) * 174, 348 + math.sin(ang) * 174,
            300 + math.cos(ang) * 198, 348 + math.sin(ang) * 198, sw=2.2,
        ))
    # 12 Radial Copper-Wound Laminated Silicon-Steel Stator Poles (T-shaped teeth with coil windings!)
    s.append(oval(300, 348, 160, 160, fill="white", sw=2.6))
    for k in range(12):
        ang = math.radians(k * 30)
        ca, sa = math.cos(ang), math.sin(ang)
        px, py = -sa, ca
        # T-pole stem & flared stator shoe
        stem = [
            (300 + ca * 56 - px * 11, 348 + sa * 56 - py * 11),
            (300 + ca * 136 - px * 11, 348 + sa * 136 - py * 11),
            (300 + ca * 144 - px * 24, 348 + sa * 144 - py * 24),
            (300 + ca * 158 - px * 22, 348 + sa * 158 - py * 22),
            (300 + ca * 158 + px * 22, 348 + sa * 158 + py * 22),
            (300 + ca * 144 + px * 24, 348 + sa * 144 + py * 24),
            (300 + ca * 136 + px * 11, 348 + sa * 136 + py * 11),
            (300 + ca * 56 + px * 11, 348 + sa * 56 + py * 11),
        ]
        s.append(poly(stem, fill="white", sw=2.4))
        # Copper wire coil wraps across each pole stem
        for r_w in (82, 98, 114):
            s.append(line(
                300 + ca * r_w - px * 15, 348 + sa * r_w - py * 15,
                300 + ca * r_w + px * 15, 348 + sa * r_w + py * 15, sw=2.0,
            ))
    # Central Precision Ball-Bearing Hub & Hollow Through-Bore Shaft!
    s.append(oval(300, 348, 62, 62, fill="white", sw=3.4))
    s.append(oval(300, 348, 30, 30, fill="white", sw=2.8))
    # Bottom High-Resolution Slotted Optical Encoder PCB & 3-Phase Driver Terminals!
    s.append(rrect(92, 586, 416, 112, 12, fill="white", sw=3.6))
    for i in range(3):
        tx = 148 + i * 74
        s.append(oval(tx, 642, 24, 24, fill="white", sw=2.8))
        s.append(oval(tx, 642, 10, 10, fill="white", sw=2.0))
    ic_chip(s, 368, 608, 108, 68, pins_x=5, pins_y=3, sw=2.4)
    return s


def draw_64_autonomous_lidar_turret():
    s = draft_frame("arch")
    # Exploded Engineering Cutaway of a 64-Beam Spinning Autonomous-Vehicle LiDAR Turret!
    # Outer Cylindrical Infrared-Transparent Optical Window Dome
    s.append(rrect(112, 152, 376, 368, 28, fill="white", sw=4.2))
    s.append(rrect(112, 126, 376, 56, 20, fill="white", sw=3.8))
    # Horizontal ribbed heat-dissipation cooling collar at base
    s.append(rrect(96, 518, 408, 134, 16, fill="white", sw=4.2))
    for fy in range(542, 636, 20):
        s.append(line(108, fy, 492, fy, sw=2.2))
    # Internal Rotating Optical Bench: Left Laser Diode Emitter Stack + Right Avalanche Photodiode Receiver!
    s.append(rrect(152, 212, 92, 266, 8, fill="white", sw=3.2))
    for ly in range(236, 464, 26):
        s.append(rect(168, ly, 58, 14, fill="white", sw=2.0))
    # Precision Multi-Element Collimating Glass Lens Stack on Right!
    s.append(oval(364, 344, 34, 118, fill="white", sw=3.2))
    s.append(oval(412, 344, 26, 98, fill="white", sw=2.8))
    # Central 45-Degree Rotating Gold-Coated Polygon Mirror Turret!
    s.append(poly([(272, 236), (328, 236), (328, 452), (272, 452)], fill="white", sw=3.2))
    s.append(line(272, 268, 328, 420, sw=2.6))
    # Pulsed Time-of-Flight Laser Scan Rays radiating cleanly outward left & right!
    for dy in (-90, -45, 0, 45, 90):
        s.append(line(438, 344, 536, 344 + dy, sw=2.0))
        s.append(line(152, 344, 64, 344 + dy, sw=2.0))
    # Slip-Ring Bearing & Ethernet/Power Harness Connectors at base
    s.append(rrect(218, 652, 164, 48, 8, fill="white", sw=3.4))
    for px in (254, 300, 346):
        s.append(oval(px, 676, 12, 12, fill="white", sw=2.2))
    return s


def draw_65_quadruped_robot_actuator_leg():
    s = draft_frame("blueprint")
    # Engineering Side-Elevation of a Dynamic Quadruped Robot Leg with Coaxial Hip/Knee Actuators & Carbon Tendons!
    # Upper Chassis Spine Mounting Bracket & LiDAR/IMU Nose Block
    s.append(rrect(88, 92, 348, 122, 14, fill="white", sw=4.0))
    for vx in range(114, 332, 24):
        s.append(line(vx, 112, vx, 192, sw=2.0))
    s.append(rrect(356, 116, 56, 74, 8, fill="white", sw=2.8))
    # Coaxial Quasi-Direct-Drive Hip Motor Drum (Top-Right of Chassis)
    s.append(oval(364, 214, 62, 62, fill="white", sw=4.0))
    s.append(oval(364, 214, 36, 36, fill="white", sw=2.8))
    # Machined Truss-Pocketed Upper Femur Link sweeping down-left to Knee!
    s.append(ribbon([(364, 214), (176, 426)], width=62, fill="white", sw=4.0))
    # Weight-saving triangular CNC pockets inside femur
    s.append(poly([(308, 256), (256, 314), (288, 318)], fill="white", sw=2.2))
    s.append(poly([(244, 328), (198, 380), (232, 384)], fill="white", sw=2.2))
    # High-Precision Belt / Ball-Screw Hydraulic Knee Actuator Rod spanning Hip-to-Knee!
    s.append(ribbon([(396, 266), (224, 458)], width=20, fill="white", sw=2.6))
    # Knee Pivot Joint & Carbon-Fiber Lower Tibia Shin sweeping down-right to Ground!
    s.append(ribbon([(176, 426), (344, 662)], width=46, fill="white", sw=4.0))
    s.append(oval(176, 426, 44, 44, fill="white", sw=3.8))
    s.append(oval(176, 426, 20, 20, fill="white", sw=2.6))
    # Spring-Loaded Shock-Absorber Coil alongside Lower Shin!
    for cy in range(474, 608, 20):
        t = (cy - 474) / 134.0
        cx = 232 + t * 92
        s.append(line(cx - 16, cy, cx + 16, cy + 10, sw=2.4))
    # Spherical High-Grip Rubber Foot Pad with Force-Torque Pressure Sensor!
    s.append(oval(356, 676, 38, 32, fill="white", sw=3.8))
    s.append(line(120, 708, 480, 708, sw=2.8))
    return s


def draw_66_corexy_3d_printer_gantry():
    s = draft_frame("corners")
    # Precision Engineering Blueprint of a High-Speed CoreXY 3D Printer Linear-Rail Gantry & Direct-Drive Extruder!
    # Rigid Extruded-Aluminum Cubical Frame Perimeter
    s.append(rrect(72, 86, 456, 622, 10, fill="white", sw=4.2))
    s.append(rrect(104, 118, 392, 558, 6, fill="white", sw=3.0))
    # Top Dual Stepper Motors (Motor A & Motor B) + Timing Belt Idler Pulleys!
    for mx in (148, 452):
        s.append(rrect(mx - 34, 132, 68, 68, 8, fill="white", sw=3.2))
        s.append(oval(mx, 166, 20, 20, fill="white", sw=2.4))
    # Horizontal Linear Rail X-Gantry Beam spanning left-to-right!
    s.append(rect(104, 244, 392, 34, fill="white", sw=3.4))
    s.append(line(104, 261, 496, 261, sw=1.8))
    # Precision CoreXY Direct-Drive Printhead Carriage: Dual Cooling Ducts, Finned Hotend & Brass Nozzle!
    s.append(rrect(228, 218, 144, 144, 10, fill="white", sw=3.6))
    fan_wheel(s, 300, 278, 36, blades=7, sw=2.4)
    # Finned aluminum heatbreak & silicon heater block + tapered brass nozzle!
    s.append(rect(274, 362, 52, 48, fill="white", sw=2.8))
    for fy in (372, 384, 396):
        s.append(line(276, fy, 324, fy, sw=1.8))
    s.append(poly([(284, 410), (316, 410), (306, 438), (294, 438)], fill="white", sw=2.8))
    # Heated Magnetic PEI Build Plate with Printed Lattice Cube & Twin Vertical Z-Axis Lead Screws!
    for zx in (134, 466):
        s.append(rect(zx - 9, 278, 18, 388, fill="white", sw=2.4))
        for zy in range(298, 650, 22):
            s.append(line(zx - 9, zy, zx + 9, zy + 8, sw=1.5))
    # Build bed platform & isometric test calibration cube being printed!
    s.append(poly([(164, 534), (436, 534), (464, 578), (136, 578)], fill="white", sw=3.6))
    s.append(rect(136, 578, 328, 24, fill="white", sw=3.2))
    # Geometric lattice tower emerging directly beneath nozzle!
    s.append(rect(246, 444, 108, 106, fill="white", sw=3.0))
    for lx in range(264, 346, 18):
        s.append(line(lx, 444, lx, 550, sw=1.6))
    for ly in range(462, 540, 18):
        s.append(line(246, ly, 354, ly, sw=1.6))
    return s


def draw_67_five_axis_cnc_spindle():
    s = draft_frame("blueprint")
    # Precision 5-Axis Vertical Machining Center CNC Spindle & Trunnion Rotary Indexing Cradle!
    # Massive Cast-Iron Vertical Column & Twin Linear Ball-Screw Guideways
    s.append(rrect(164, 86, 272, 232, 12, fill="white", sw=4.0))
    for rx in (198, 402):
        s.append(rect(rx - 10, 106, 20, 200, fill="white", sw=2.6))
    # High-RPM Liquid-Cooled Tapered Spindle Cartridge & Collet Chuck!
    s.append(rrect(242, 134, 116, 198, 10, fill="white", sw=3.6))
    for fy in range(156, 260, 20):
        s.append(line(252, fy, 348, fy, sw=2.0))
    # Stepped ISO-30 Toolholder + Fluted Carbide End-Mill Cutter!
    s.append(poly([(264, 332), (336, 332), (322, 386), (278, 386)], fill="white", sw=3.2))
    s.append(rect(286, 386, 28, 86, fill="white", sw=3.0))
    for fy in (400, 420, 440, 460):
        s.append(line(286, fy, 314, fy + 14, sw=2.2))
    # Dual Coolant Mist Nozzles angled toward cutting tip!
    s.append(ribbon([(212, 318), (212, 386), (264, 428)], width=14, fill="white", sw=2.6))
    s.append(ribbon([(388, 318), (388, 386), (336, 428)], width=14, fill="white", sw=2.6))
    # Lower 2-Axis Tilting Trunnion Rotary Table & T-Slot Fixture Chuck Machining an Aerospace Impeller!
    s.append(rrect(76, 488, 72, 196, 10, fill="white", sw=3.8))
    s.append(rrect(452, 488, 72, 196, 10, fill="white", sw=3.8))
    s.append(oval(112, 562, 24, 24, fill="white", sw=2.8))
    s.append(oval(488, 562, 24, 24, fill="white", sw=2.8))
    # Tilting cradle bridge & rotary platter
    s.append(rrect(148, 542, 304, 64, 10, fill="white", sw=3.8))
    s.append(rrect(178, 492, 244, 52, 8, fill="white", sw=3.4))
    # Machined precision billet part clamped on platter!
    s.append(rrect(224, 456, 152, 40, 6, fill="white", sw=3.0))
    for sx in range(198, 412, 26):
        s.append(line(sx, 502, sx, 536, sw=1.8))
    s.append(rrect(76, 656, 448, 46, 8, fill="white", sw=4.0))
    return s


def draw_68_bionic_prosthetic_hand():
    s = draft_frame("arch")
    # Precision Mechatronic Bionic Myoelectric Hand Blueprint with Tendon Actuators & Articulated Phalanges!
    # Forearm Carbon-Fiber Socket Housing with EMG Sensor Pods & 4 Linear Micro-Motors!
    s.append(poly([(198, 698), (402, 698), (382, 514), (218, 514)], fill="white", sw=4.0))
    for mx in (238, 274, 310, 346):
        s.append(rrect(mx, 546, 24, 118, 5, fill="white", sw=2.4))
        s.append(line(mx + 12, 514, mx + 12, 546, sw=2.0))
    # Central Wrist Dual-Axis Gimbal Ring
    s.append(rrect(212, 474, 176, 42, 10, fill="white", sw=3.6))
    # Mechanical Exoskeleton Palm Chassis with Central Servo-Pulley Gearbox Window!
    s.append(poly([(188, 474), (168, 312), (416, 298), (402, 474)], fill="white", sw=4.0))
    s.append(rrect(218, 342, 154, 106, 10, fill="white", sw=2.8))
    gear_wheel(s, 268, 396, 30, 22, teeth=8, hub_r=8, sw=2.2)
    gear_wheel(s, 330, 396, 26, 19, teeth=8, hub_r=7, sw=2.2)
    # 4 Articulated Multi-Jointed Robotic Fingers (Index, Middle, Ring, Pinky)!
    fingers = [
        (194, 308, 196, 134, 34),
        (262, 302, 268, 108, 36),
        (332, 300, 342, 124, 34),
        (394, 304, 412, 166, 30),
    ]
    for bx, by, tx, ty, w in fingers:
        s.append(ribbon([(bx, by), (tx, ty)], width=w, fill="white", sw=3.2))
        # 2 precision knuckle pivot pins along each finger
        for f in (0.34, 0.68):
            jx = bx + (tx - bx) * f
            jy = by + (ty - by) * f
            s.append(oval(jx, jy, 11, 11, fill="white", sw=2.4))
    # Opposable Articulated Robotic Thumb pivoting outward on Left!
    s.append(ribbon([(184, 434), (104, 362), (96, 286)], width=34, fill="white", sw=3.4))
    s.append(oval(184, 434, 16, 16, fill="white", sw=2.6))
    s.append(oval(104, 362, 13, 13, fill="white", sw=2.4))
    return s


def draw_69_mars_rover_avionics_blueprint():
    s = draft_frame("blueprint")
    # Technical Side-Elevation Blueprint of an Autonomous Planetary Rover (Rocker-Bogie + RTG + Mastcam)!
    # Martian Ground Horizon Baseline
    s.append(line(64, 654, 536, 654, sw=3.2))
    # Warm Electronics Box (Avionics Chassis) with Gold Thermal Insulation Louvers!
    s.append(poly([(154, 376), (444, 376), (464, 474), (134, 474)], fill="white", sw=4.0))
    for lx in range(186, 424, 34):
        s.append(rrect(lx, 396, 24, 58, 4, fill="white", sw=2.2))
    # Rear Finned Radioisotope Thermoelectric Generator (RTG Nuclear Battery) tilted at back-left!
    s.append(poly([(86, 316), (174, 366), (152, 424), (66, 374)], fill="white", sw=3.6))
    for k in range(1, 5):
        t = k / 5.0
        s.append(line(86 + 88 * t, 316 + 50 * t, 66 + 86 * t, 374 + 50 * t, sw=2.0))
    # High-Gain Parabolic Dish Antenna & Mastcam Stereo-Vision Head Tower rising from top deck!
    s.append(rect(348, 178, 28, 198, fill="white", sw=3.4))
    s.append(rrect(318, 116, 114, 68, 10, fill="white", sw=3.6))
    s.append(oval(398, 150, 22, 22, fill="white", sw=2.8))  # Laser spectrometer eye
    s.append(oval(346, 150, 12, 12, fill="white", sw=2.2))  # Navcam
    # Parabolic High-Gain Dish on rear deck
    open_arc_curve(s, 236, 256, 72, 54, 15, 165, steps=12, sw=3.6)
    s.append(line(174, 272, 298, 272, sw=2.8))
    s.append(line(236, 272, 236, 376, sw=3.0))
    s.append(line(236, 272, 236, 212, sw=2.4))
    s.append(oval(236, 206, 10, 10, fill="white", sw=2.2))
    # Iconic Rocker-Bogie Titanium Articulated Suspension Struts!
    s.append(ribbon([(132, 598), (226, 474), (318, 598)], width=18, fill="white", sw=2.8))
    s.append(ribbon([(264, 474), (468, 598)], width=18, fill="white", sw=2.8))
    # 3 Large Grouser-Treaded Machined Aluminum Wheels (Front, Middle, Rear)!
    for wx in (132, 308, 468):
        s.append(oval(wx, 598, 56, 56, fill="white", sw=4.0))
        s.append(oval(wx, 598, 38, 38, fill="white", sw=2.6))
        for k in range(6):
            ang = math.radians(k * 60)
            s.append(line(wx + math.cos(ang) * 14, 598 + math.sin(ang) * 14,
                          wx + math.cos(ang) * 38, 598 + math.sin(ang) * 38, sw=2.2))
        s.append(oval(wx, 598, 15, 15, fill="white", sw=2.6))
    return s


def draw_70_delta_pcb_pick_place_robot():
    s = draft_frame("corners")
    # High-Speed 3-Arm Parallel Kinematic Delta Robot Assembling SMT Microchips onto a Conveyor PCB!
    # Triangular Overhead Actuator Base Platform housing 3 High-Speed Servo Drums!
    s.append(poly([(106, 126), (494, 126), (528, 188), (72, 188)], fill="white", sw=4.0))
    for sx in (152, 300, 448):
        s.append(rrect(sx - 36, 94, 72, 52, 8, fill="white", sw=3.2))
        s.append(oval(sx, 158, 22, 22, fill="white", sw=2.8))
    # 3 Symmetrical Parallel Carbon-Fiber Parallelogram Arms converging onto Central Vacuum Toolhead!
    arms = [
        ((152, 158), (98, 308), (254, 468)),
        ((300, 158), (300, 294), (300, 468)),
        ((448, 158), (502, 308), (346, 468)),
    ]
    for (x0, y0), (xe, ye), (xt, yt) in arms:
        # Upper driven lever arm
        s.append(ribbon([(x0, y0), (xe, ye)], width=24, fill="white", sw=3.2))
        # Dual parallel lower carbon-fiber pushrods (signature of Delta robots!)
        s.append(line(xe - 9, ye, xt - 9, yt, sw=2.8))
        s.append(line(xe + 9, ye, xt + 9, yt, sw=2.8))
        s.append(oval(xe, ye, 16, 16, fill="white", sw=2.8))
    # Central Suspended Delta End-Effector Platform & Vacuum Pick-and-Place Suction Quill!
    s.append(rrect(236, 462, 128, 42, 10, fill="white", sw=3.6))
    s.append(rect(286, 504, 28, 66, fill="white", sw=3.0))
    # Miniature QFN IC chip held right at tip of vacuum nozzle!
    s.append(rrect(276, 570, 48, 24, 4, fill="white", sw=2.6))
    # Lower Motorized SMT Conveyor Track carrying a Populated Circuit Board!
    s.append(rrect(72, 616, 456, 82, 10, fill="white", sw=4.0))
    s.append(rrect(128, 632, 344, 50, 6, fill="white", sw=2.8))
    for cx in (164, 232, 368, 436):
        s.append(rrect(cx - 18, 642, 36, 30, 4, fill="white", sw=2.2))
    return s


# ===========================================================================
# 71–75: NETWORK, TELECOM & PHOTONIC ROUTING (PART 1)
# ===========================================================================

def draw_71_400g_optical_backplane_switch():
    s = draft_frame("blueprint")
    # Modular Enterprise 400G Spine Core Network Switch Chassis with QSFP-DD Transceiver Blades!
    s.append(rrect(68, 86, 464, 622, 12, fill="white", sw=4.2))
    # 6 Horizontal Hot-Swappable Optical Line-Card Blades stacked vertically!
    for blade in range(6):
        by = 108 + blade * 82
        s.append(rrect(88, by, 424, 68, 6, fill="white", sw=3.2))
        # Left & Right Quick-Release Ejector Latches
        s.append(rrect(98, by + 12, 22, 44, 4, fill="white", sw=2.2))
        s.append(rrect(480, by + 12, 22, 44, 4, fill="white", sw=2.2))
        if blade == 2:
            # Dual Redundant Supervisor Route-Processor Engine Blade in middle!
            s.append(rrect(134, by + 12, 160, 44, 5, fill="white", sw=2.4))
            s.append(rrect(306, by + 12, 160, 44, 5, fill="white", sw=2.4))
            for lx in range(154, 282, 24):
                s.append(oval(lx, by + 34, 6, 6, fill="white", sw=1.8))
            for lx in range(326, 454, 24):
                s.append(oval(lx, by + 34, 6, 6, fill="white", sw=1.8))
        else:
            # 8 Twin-Stack QSFP-DD 400G Optical Cage Ports across blade!
            for p in range(8):
                px = 132 + p * 42
                s.append(rect(px, by + 10, 34, 22, fill="white", sw=2.0))
                s.append(rect(px, by + 36, 34, 22, fill="white", sw=2.0))
    # Bottom High-Airflow Redundant Fan Tray & 4x 3000W Power Shelf!
    for i in range(4):
        px = 88 + i * 108
        s.append(rrect(px, 608, 98, 82, 6, fill="white", sw=3.0))
        s.append(oval(px + 49, 649, 26, 26, fill="white", sw=2.2))
        s.append(line(px + 29, 649, px + 69, 649, sw=1.8))
    return s


def draw_72_wdm_fiber_prism_multiplexer():
    s = draft_frame("medallion")
    # Optical Engineering Blueprint: Dense Wavelength-Division Multiplexing (DWDM) Prism & Dichroic Filter Array!
    # Left Input Single-Mode Optical Fiber Ferrule + Collimating Ball Lens!
    s.append(rrect(64, 366, 98, 68, 8, fill="white", sw=3.6))
    s.append(oval(176, 400, 26, 42, fill="white", sw=3.2))
    # Thick multiplexed white-light carrier beam hitting central precision Equilateral Dispersive Prism!
    s.append(ribbon([(202, 400), (264, 400)], width=24, fill="white", sw=3.0))
    # Central Precision Equilateral Optical Dispersion Prism!
    s.append(poly([(300, 212), (434, 512), (166, 512)], fill="white", sw=4.2))
    s.append(poly([(300, 256), (398, 488), (202, 488)], fill="white", sw=2.4))
    # 7 Crisp Refracted Spectral Wavelength Channels Fanning Outward on Right into Individual Fiber Collimators!
    for i in range(7):
        ty = 148 + i * 84
        # Internal refracted ray inside prism -> exiting right face -> reaching target detector!
        ex = 326 + i * 14
        ey = 278 + i * 34
        s.append(line(248, 400, ex, ey, sw=2.0))
        s.append(line(ex, ey, 466, ty, sw=2.8))
        # Individual wavelength bandpass filter & fiber receiver coupler on right wall!
        s.append(oval(474, ty, 12, 22, fill="white", sw=2.4))
        s.append(rrect(488, ty - 18, 54, 36, 5, fill="white", sw=2.8))
    # Top & Bottom Optical Bench Micrometer Vernier Alignment Stages!
    for by in (92, 624):
        s.append(rrect(128, by, 264, 62, 10, fill="white", sw=3.2))
        for vx in range(158, 372, 26):
            s.append(line(vx, by + 12, vx, by + 50, sw=1.8))
    return s


def draw_73_phased_array_5g_antenna():
    s = draft_frame("blueprint")
    # Precision RF Engineering Blueprint of a 64-Element 5G Millimeter-Wave Beamforming Phased-Array Patch Antenna!
    # Main Ceramic Rogers High-Frequency RF Substrate Panel
    s.append(rrect(76, 86, 448, 448, 14, fill="white", sw=4.2))
    # 4 x 4 Symmetric Corporate-Feed Microstrip Patch Antenna Matrix (16 faceted diamond/square patch radiators)!
    xs = [148, 248, 352, 452]
    ys = [156, 256, 360, 460]
    # Corporate-feed impedance-matching power-divider tree traces connecting all 16 patches!
    for y in ys:
        s.append(line(148, y, 452, y, sw=2.4))
    for x in (198, 402):
        s.append(line(x, 156, x, 460, sw=2.4))
    s.append(line(198, 308, 402, 308, sw=3.0))
    s.append(line(300, 308, 300, 566, sw=3.4))
    # 16 Inset-Fed Copper Patch Radiators!
    for x in xs:
        for y in ys:
            s.append(rrect(x - 32, y - 32, 64, 64, 6, fill="white", sw=3.0))
            s.append(reg_poly(x, y, 22, 4, rot_deg=0, fill="white", sw=2.2))
            s.append(oval(x, y, 7, 7, fill="white", sw=1.8))
    # Bottom Beamforming Phase-Shifter IC Bank & Directional Steering Lobe Diagram!
    s.append(rrect(76, 564, 448, 138, 12, fill="white", sw=3.8))
    for i in range(4):
        bx = 104 + i * 102
        ic_chip(s, bx, 594, 82, 76, pins_x=4, pins_y=3, sw=2.4)
    return s


def draw_74_deep_space_parabolic_dish():
    s = draft_frame("arch")
    # Deep-Space Network 70-Meter Cassegrain Parabolic Dish Antenna & Azimuth-Elevation Pedestal Blueprint!
    # Massive Parabolic Dish Bowl tilted skyward at 30 degrees!
    s.append(oval(300, 294, 212, 118, fill="white", sw=4.4))
    s.append(oval(300, 294, 154, 84, fill="white", sw=2.8))
    s.append(oval(300, 294, 92, 50, fill="white", sw=2.4))
    # 12 Radial Aluminum Structural Rib Panels dividing dish surface!
    for k in range(12):
        ang = math.radians(k * 30)
        s.append(line(
            300 + math.cos(ang) * 32, 294 + math.sin(ang) * 18,
            300 + math.cos(ang) * 212, 294 + math.sin(ang) * 118, sw=1.8,
        ))
    # Central Cryogenic Low-Noise Feed Horn Cone + Quadrupod Sub-Reflector Struts!
    s.append(oval(300, 294, 34, 22, fill="white", sw=3.2))
    for sx, sy in ((154, 228), (446, 228), (186, 376), (414, 376)):
        s.append(line(sx, sy, 300, 128, sw=3.2))
    # Overhead Hyperbolic Sub-Reflector Cap
    s.append(oval(300, 128, 46, 18, fill="white", sw=3.6))
    s.append(rrect(282, 102, 36, 24, 5, fill="white", sw=2.6))
    # Heavy Azimuth-Elevation Steel Bull-Gear Trunnion & Concrete Reinforced Pedestal Base!
    s.append(poly([(196, 410), (404, 410), (366, 514), (234, 514)], fill="white", sw=3.8))
    gear_wheel(s, 300, 462, 46, 36, teeth=10, hub_r=12, sw=2.4)
    s.append(poly([(164, 514), (436, 514), (474, 696), (126, 696)], fill="white", sw=4.2))
    # Control room equipment windows in base pedestal
    for wx in (204, 276, 348):
        s.append(rrect(wx, 558, 48, 66, 6, fill="white", sw=2.6))
    s.append(rrect(256, 642, 88, 54, 6, fill="white", sw=2.8))
    return s


def draw_75_fiber_fusion_splicer_rig():
    s = draft_frame("corners")
    # Micro-Precision Optical Fiber-Optic Arc Fusion Splicer Alignment Chamber & Microscope Blueprint!
    # Upper Dual-Axis Optical Microscope Viewing Objective Lenses peering down at splice point!
    s.append(rrect(218, 92, 164, 152, 12, fill="white", sw=4.0))
    for lx in (256, 344):
        s.append(rect(lx - 18, 244, 36, 72, fill="white", sw=3.0))
        s.append(oval(lx, 168, 28, 28, fill="white", sw=2.6))
        s.append(oval(lx, 168, 12, 12, fill="white", sw=2.0))
    # Left & Right Precision 3-Axis Piezo V-Groove Fiber Clamps holding Glass Cores facing each other!
    for side in (-1, 1):
        cx = 300 + side * 168
        s.append(rrect(cx - 64, 376, 128, 126, 10, fill="white", sw=3.8))
        # Micrometer vernier thumbwheel dial on outer side
        s.append(rrect(cx + side * 64 - (0 if side > 0 else 28), 412, 28, 54, 6, fill="white", sw=3.0))
        # Optical fiber cladding + inner glass core extending cleanly toward center arc gap!
        x_start = cx - side * 64
        x_tip = 300 + side * 12
        s.append(rect(min(x_start, x_tip), 426, abs(x_start - x_tip), 26, fill="white", sw=3.0))
        s.append(line(x_start, 439, x_tip, 439, sw=1.8))
    # Upper & Lower Tungsten Electric-Arc Welding Electrodes converging on the Micron Splice Gap!
    s.append(poly([(284, 326), (316, 326), (304, 412), (296, 412)], fill="white", sw=3.2))
    s.append(poly([(296, 466), (304, 466), (316, 552), (284, 552)], fill="white", sw=3.2))
    # Crisp Geometric Plasma-Arc Fusion Starburst Halo at center splice point!
    s.append(reg_poly(300, 439, 26, 8, rot_deg=22.5, fill="white", sw=2.4))
    s.append(oval(300, 439, 10, 10, fill="white", sw=2.2))
    # Bottom Real-Time Core-Alignment LCD Screen & Heat-Shrink Splice Oven!
    s.append(rrect(88, 568, 424, 134, 12, fill="white", sw=4.0))
    s.append(rrect(112, 588, 224, 94, 8, fill="white", sw=2.8))
    s.append(line(124, 635, 324, 635, sw=2.4))
    s.append(line(224, 598, 224, 672, sw=1.8))
    # Control buttons on right of screen
    for r in range(2):
        for c in range(3):
            s.append(oval(376 + c * 46, 616 + r * 42, 14, 14, fill="white", sw=2.4))
    return s


PART_2A_ITEMS = [
    ("Babbage Analytical Engine Gearwork", "Historic Computing", draw_51_babbage_analytical_engine),
    ("Enigma Cipher Rotor & Plugboard", "Historic Computing", draw_52_enigma_cipher_rotor_machine),
    ("ENIAC Vacuum Tube Rack Array", "Historic Computing", draw_53_eniac_vacuum_tube_rack),
    ("IBM Punch Card Tabulator Blueprint", "Historic Computing", draw_54_punch_card_tabulator),
    ("Apollo Guidance Computer Rope Memory", "Historic Computing", draw_55_apollo_guidance_rope_memory),
    ("PDP-11 Minicomputer Front Switch Panel", "Historic Computing", draw_56_pdp11_front_switch_panel),
    ("Cray-1 Vector Supercomputer Horseshoe", "Historic Computing", draw_57_cray1_vector_supercomputer),
    ("Mechanical Curta Stepped-Drum Calculator", "Historic Computing", draw_58_curta_mechanical_calculator),
    ("Cathode-Ray Tube Electron Gun Cutaway", "Historic Computing", draw_59_crt_electron_gun_cutaway),
    ("Teletype Paper-Tape Punch Mechanism", "Historic Computing", draw_60_teletype_paper_tape_punch),
    ("6-Axis Articulated Industrial Robot Arm", "Robotics & Actuators", draw_61_six_axis_robot_arm),
    ("Harmonic Drive Strain-Wave Gear Cutaway", "Robotics & Actuators", draw_62_harmonic_drive_gear_cutaway),
    ("Brushless Gimbal & Optical Encoder Motor", "Robotics & Actuators", draw_63_brushless_gimbal_motor),
    ("Autonomous LiDAR Spinning Turret Cutaway", "Robotics & Actuators", draw_64_autonomous_lidar_turret),
    ("Quadruped Robot Hydraulic Actuator Leg", "Robotics & Actuators", draw_65_quadruped_robot_actuator_leg),
    ("CoreXY 3D Printer Extruder & Gantry", "Robotics & Actuators", draw_66_corexy_3d_printer_gantry),
    ("5-Axis CNC Spindle & Ball-Screw Stage", "Robotics & Actuators", draw_67_five_axis_cnc_spindle),
    ("Bionic Myoelectric Prosthetic Hand Blueprint", "Robotics & Actuators", draw_68_bionic_prosthetic_hand),
    ("Planetary Mars Rover Avionics & Suspension", "Robotics & Actuators", draw_69_mars_rover_avionics_blueprint),
    ("Precision Delta Pick-and-Place PCB Robot", "Robotics & Actuators", draw_70_delta_pcb_pick_place_robot),
    ("Core 400G Optical Backplane Switch Chassis", "Network & Telecom", draw_71_400g_optical_backplane_switch),
    ("Dense WDM Fiber Prism Multiplexer Blueprint", "Network & Telecom", draw_72_wdm_fiber_prism_multiplexer),
    ("Phased-Array 5G Millimeter-Wave Antenna", "Network & Telecom", draw_73_phased_array_5g_antenna),
    ("Deep-Space Parabolic Dish Feed Horn", "Network & Telecom", draw_74_deep_space_parabolic_dish),
    ("Fiber-Optic Fusion Splicer Alignment Rig", "Network & Telecom", draw_75_fiber_fusion_splicer_rig),
]
