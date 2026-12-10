#!/usr/bin/env python3
"""
Medium Bundle 22: Computer Hardware & Digital Studio — Part 1B (Drawings 26–50)

25 genuinely unique, studio-grade Medium-level computer hardware & input gear coloring pages:
  3. Processors, Motherboards & Core Parts (26–30)
  4. Laptops, Tablets & Mobile Tech (31–40)
  5. Keyboards, Mice & Input Gear (41–50)

Every non-frame shape stays cleanly inside x=44..556, y=44..756.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle22_part1a import (
    code_lines,
    desk_keyboard,
    fan_wheel,
    open_arc_curve,
    page_frame,
    rect,
)
from bundle_uniqueness import (
    line,
    open_curve,
    oval,
    poly,
    reg_poly as _raw_reg_poly,
    ribbon as _raw_ribbon,
    rot_oval,
    rrect,
    smooth_poly,
)


def ribbon(centerline, width=14, fill="white", sw=3.0):
    hw = [width * 0.5] * len(centerline)
    return _raw_ribbon(centerline, hw, fill=fill, sw=sw)


def reg_poly(cx, cy, r, sides, rot_deg=0, fill="white", sw=2.6):
    return poly(_raw_reg_poly(cx, cy, r, sides, rot_deg), fill=fill, sw=sw)


# ===========================================================================
# 26–30: PROCESSORS, MOTHERBOARDS & CORE PARTS (PART 2)
# ===========================================================================

def draw_26_aio_liquid_cpu_cooler():
    s = page_frame("double")
    # 240mm dual-fan radiator mounted cleanly across the upper half
    s.append(rrect(74, 104, 452, 224, 14, fill="white", sw=4.2))
    s.append(rrect(92, 120, 416, 192, 8, fill="white", sw=3.0))
    # Radiator fin grill lines behind the dual fans
    for fx in range(106, 500, 14):
        s.append(line(fx, 122, fx, 310, sw=1.8))
    # Dual 120mm fans mounted on the radiator face
    for fcx in (196, 404):
        s.append(rrect(fcx - 90, 126, 180, 180, 16, fill="white", sw=3.4))
        for sx in (fcx - 74, fcx + 74):
            for sy in (142, 290):
                s.append(oval(sx, sy, 6, 6, fill="white", sw=2.2))
        fan_wheel(s, fcx, 216, 76, blades=7, hub_r=22, sw=2.6)
    # Right-side radiator hose barb fittings
    s.append(rrect(448, 326, 26, 26, 5, fill="white", sw=3.0))
    s.append(rrect(486, 326, 26, 26, 5, fill="white", sw=3.0))
    # Twin curved braided cooling hoses looping smoothly down to the CPU pump block
    s.append(ribbon([(461, 352), (470, 444), (428, 524), (366, 558)], width=18, fill="white", sw=3.2))
    s.append(ribbon([(499, 352), (516, 466), (464, 570), (374, 594)], width=18, fill="white", sw=3.2))
    # Hose sleeves / braided band rings
    for hx, hy in ((464, 422), (446, 492), (506, 448), (478, 542)):
        s.append(oval(hx, hy, 10, 10, fill="white", sw=2.2))
    # CPU pump block mounting bracket arms (X-bracket)
    for ang in (45, 135, 225, 315):
        rad = math.radians(ang)
        ex = 250 + math.cos(rad) * 124
        ey = 568 + math.sin(rad) * 124
        s.append(ribbon([(250, 568), (ex, ey)], width=24, fill="white", sw=3.2))
        s.append(oval(ex, ey, 14, 14, fill="white", sw=3.0))
        s.append(oval(ex, ey, 5, 5, fill="white", sw=2.2))
    # Circular copper cold-plate flange + pump housing
    s.append(oval(250, 568, 96, 96, fill="white", sw=4.2))
    s.append(oval(250, 568, 78, 78, fill="white", sw=3.2))
    s.append(oval(250, 568, 56, 56, fill="white", sw=2.8))
    # Infinity-mirror geometric core inside pump cap
    s.append(reg_poly(250, 568, 36, 6, rot_deg=30, fill="white", sw=2.6))
    s.append(reg_poly(250, 568, 18, 6, rot_deg=0, fill="white", sw=2.2))
    # Side rotary tube fittings on pump block
    s.append(rrect(334, 544, 34, 24, 6, fill="white", sw=3.0))
    s.append(rrect(336, 580, 38, 24, 6, fill="white", sw=3.0))
    # Braided 3-pin pump power wire trailing left
    s.extend(open_curve([(164, 532), (110, 500), (88, 558), (112, 636)], sw=3.0))
    s.append(rrect(98, 634, 28, 22, 4, fill="white", sw=2.6))
    return s


def draw_27_modular_atx_power_supply():
    s = page_frame("corners")
    # Isometric 3D ATX Power Supply Unit chassis
    # Top face (contains recessed cooling fan grille)
    s.append(poly([(100, 266), (316, 152), (518, 250), (304, 376)], fill="white", sw=4.2))
    # Front-left exhaust face
    s.append(poly([(100, 266), (304, 376), (304, 568), (100, 456)], fill="white", sw=4.2))
    # Front-right modular connector panel face
    s.append(poly([(304, 376), (518, 250), (518, 440), (304, 568)], fill="white", sw=4.2))
    # Top elliptical fan opening + concentric wire grille
    s.append(oval(310, 262, 108, 62, fill="white", sw=3.6))
    for rx, ry in ((84, 48), (60, 34), (36, 20)):
        s.append(oval(310, 262, rx, ry, fill="white", sw=2.2))
    for ang in (0, 45, 90, 135):
        rad = math.radians(ang)
        s.append(line(310 - math.cos(rad) * 106, 262 - math.sin(rad) * 60,
                      310 + math.cos(rad) * 106, 262 + math.sin(rad) * 60, sw=2.2))
    s.append(oval(310, 262, 22, 13, fill="white", sw=2.8))
    # Front-left exhaust face: honeycomb louver panel, AC C14 power inlet & rocker switch
    s.append(poly([(120, 304), (218, 356), (218, 486), (120, 434)], fill="white", sw=2.8))
    for row in range(4):
        for col in range(3):
            hx = 138 + col * 28
            hy = 334 + col * 14 + row * 28
            s.append(reg_poly(hx, hy, 10, 6, rot_deg=30, fill="white", sw=2.0))
    # AC inlet socket
    s.append(poly([(234, 368), (288, 398), (288, 450), (234, 420)], fill="white", sw=2.8))
    for px, py in ((250, 404), (262, 422), (274, 416)):
        s.append(rect(px - 3, py - 6, 6, 12, fill="white", sw=2.0))
    # Rocker power switch
    s.append(poly([(238, 456), (284, 480), (284, 524), (238, 500)], fill="white", sw=2.8))
    s.append(line(248, 486, 274, 500, sw=2.2))
    # Front-right modular connector ports (24-pin, CPU, PCIe, SATA banks)
    port_specs = [
        (326, 386, 402, 342, 42),
        (416, 334, 494, 288, 42),
        (326, 444, 386, 408, 36),
        (398, 402, 452, 370, 36),
        (462, 364, 502, 340, 36),
        (326, 496, 412, 446, 36),
        (424, 438, 502, 392, 36),
    ]
    for x1, y1, x2, y2, h in port_specs:
        s.append(poly([(x1, y1), (x2, y2), (x2, y2 + h), (x1, y1 + h)], fill="white", sw=2.6))
    # Two sleeved modular cable harnesses sweeping from bottom into foreground
    s.append(ribbon([(364, 536), (394, 622), (296, 678), (154, 672)], width=24, fill="white", sw=3.2))
    s.append(ribbon([(446, 492), (484, 594), (434, 686), (292, 706)], width=20, fill="white", sw=3.2))
    # 24-pin connector block at end of harness + 8-pin PCIe plug on second harness
    s.append(rrect(94, 646, 66, 48, 6, fill="white", sw=3.4))
    for cx in range(104, 152, 12):
        s.append(rect(cx, 656, 8, 12, fill="white", sw=2.0))
        s.append(rect(cx, 674, 8, 12, fill="white", sw=2.0))
    s.append(rrect(246, 686, 52, 42, 6, fill="white", sw=3.2))
    for cx in range(256, 290, 11):
        s.append(rect(cx, 695, 7, 10, fill="white", sw=2.0))
        s.append(rect(cx, 710, 7, 10, fill="white", sw=2.0))
    return s


def draw_28_nvme_m2_ssd_module():
    s = page_frame("clean")
    # Dramatic diagonal M.2 2280 NVMe SSD with ribbed aluminum heatsink & gold M-key pins
    # Back PCB edge shadow / thickness
    s.append(poly([(94, 514), (446, 156), (528, 238), (176, 596)], fill="white", sw=4.2))
    # Main PCB substrate top surface
    s.append(poly([(86, 498), (438, 140), (520, 222), (168, 580)], fill="white", sw=4.2))
    # Rear semicircular M.2 mounting screw notch at upper-right
    s.append(oval(479, 181, 14, 14, fill="white", sw=3.0))
    s.append(oval(479, 181, 6, 6, fill="white", sw=2.2))
    # Gold M-key edge connector fingers at bottom-left
    s.append(poly([(86, 498), (132, 452), (214, 534), (168, 580)], fill="white", sw=3.4))
    # Key notch cutout
    s.append(poly([(106, 518), (130, 494), (144, 508), (120, 532)], fill="white", sw=2.8))
    # Individual gold contact pins along connector edge
    for k in range(6):
        t = 0.28 + k * 0.11
        px = 86 + (168 - 86) * t
        py = 498 + (580 - 498) * t
        s.append(line(px, py, px + 34, py - 34, sw=2.4))
    # Exposed NVMe controller chip near connector
    s.append(poly([(176, 434), (222, 388), (272, 438), (226, 484)], fill="white", sw=3.2))
    s.append(poly([(192, 434), (222, 404), (256, 438), (226, 468)], fill="white", sw=2.4))
    # Sculpted finned aluminum heatsink covering middle-to-top NAND banks
    s.append(poly([(236, 362), (416, 178), (490, 252), (310, 436)], fill="white", sw=3.8))
    # 5 crisp parallel cooling fin ridges along the heatsink length
    for k in range(1, 6):
        frac = k / 6.0
        x1 = 236 + (310 - 236) * frac
        y1 = 362 + (436 - 362) * frac
        x2 = 416 + (490 - 416) * frac
        y2 = 178 + (252 - 178) * frac
        s.append(line(x1, y1, x2, y2, sw=2.6))
    # Geometric speed badge across center of heatsink
    s.append(poly([(308, 304), (376, 236), (416, 276), (348, 344)], fill="white", sw=3.0))
    s.append(poly([(338, 290), (370, 258), (366, 286), (390, 282), (356, 318), (360, 292)], fill="white", sw=2.2))
    # Floating exploded mounting standoff & tiny screw in lower-right
    s.append(oval(432, 616, 36, 22, fill="white", sw=3.4))
    s.append(rect(418, 578, 28, 36, fill="white", sw=3.0))
    s.append(oval(432, 578, 22, 12, fill="white", sw=3.0))
    s.append(line(422, 578, 442, 578, sw=2.4))
    s.append(line(432, 572, 432, 584, sw=2.4))
    # Exploded thermal pad card shown cleanly beneath SSD in lower-left
    s.append(poly([(96, 654), (268, 608), (326, 666), (154, 712)], fill="white", sw=3.0))
    s.append(line(126, 672, 274, 632, sw=2.0))
    s.append(line(146, 690, 294, 650, sw=2.0))
    return s


def draw_29_open_platter_hard_drive():
    s = page_frame("double")
    # 3.5-inch mechanical Hard Disk Drive top cutaway
    s.append(rrect(94, 82, 412, 628, 22, fill="white", sw=4.4))
    s.append(rrect(114, 102, 372, 588, 16, fill="white", sw=3.2))
    # Six perimeter Torx mounting screw bosses
    for sx in (128, 472):
        for sy in (118, 396, 672):
            s.append(oval(sx, sy, 12, 12, fill="white", sw=2.6))
            s.append(reg_poly(sx, sy, 5, 6, fill="white", sw=1.8))
    # Recessed circular platter bay
    s.append(oval(300, 304, 174, 174, fill="white", sw=3.4))
    # Gleaming magnetic disk platter with concentric data tracks
    s.append(oval(300, 304, 162, 162, fill="white", sw=3.8))
    s.append(oval(300, 304, 134, 134, fill="white", sw=2.0))
    s.append(oval(300, 304, 102, 102, fill="white", sw=2.0))
    # Precision center spindle hub + 6 radial hub screws
    s.append(oval(300, 304, 54, 54, fill="white", sw=3.4))
    s.append(oval(300, 304, 24, 24, fill="white", sw=2.8))
    for k in range(6):
        a = math.radians(k * 60)
        s.append(oval(300 + math.cos(a) * 38, 304 + math.sin(a) * 38, 5, 5, fill="white", sw=2.0))
    # Voice-coil magnet assembly at bottom-left
    s.append(poly([(136, 544), (218, 514), (268, 584), (236, 654), (144, 636)], fill="white", sw=3.6))
    s.append(poly([(154, 558), (210, 536), (246, 588), (222, 636), (160, 622)], fill="white", sw=2.4))
    # Pivoting triangular actuator arm sweeping over the platter
    s.append(poly([(228, 554), (274, 518), (382, 344), (366, 332), (226, 488)], fill="white", sw=3.6))
    # Read/write gimbal tip hovering over track
    s.append(poly([(366, 332), (382, 344), (402, 312), (392, 304)], fill="white", sw=2.8))
    # Actuator pivot bearing hub
    s.append(oval(246, 516, 34, 34, fill="white", sw=3.6))
    s.append(oval(246, 516, 16, 16, fill="white", sw=2.6))
    # Flexible copper ribbon cable curving from pivot to bottom controller block
    s.append(ribbon([(278, 524), (344, 552), (358, 616)], width=18, fill="white", sw=2.8))
    # Bottom-right PCB interface header & filter pad
    s.append(rrect(322, 608, 134, 58, 8, fill="white", sw=3.0))
    for cx in range(338, 446, 16):
        s.append(rect(cx, 620, 8, 34, fill="white", sw=2.0))
    # Air filter pocket in upper-left corner
    s.append(rrect(136, 144, 42, 68, 10, fill="white", sw=2.6))
    # SATA data & power port silhouette along bottom edge
    s.append(rrect(164, 690, 118, 22, 4, fill="white", sw=3.0))
    s.append(rrect(314, 690, 84, 22, 4, fill="white", sw=3.0))
    return s


def draw_30_rgb_case_fan_assembly():
    s = page_frame("medallion")
    # Large showcase 120mm high-airflow PC case fan
    s.append(rrect(88, 128, 424, 424, 38, fill="white", sw=4.4))
    # Four vibration-damping corner pads with screw mounting rings
    for cx, cy in ((128, 168), (472, 168), (128, 512), (472, 512)):
        s.append(rrect(cx - 28, cy - 28, 56, 56, 14, fill="white", sw=3.0))
        s.append(oval(cx, cy, 13, 13, fill="white", sw=2.8))
    # Outer RGB diffuser halo ring + inner shroud
    s.append(oval(300, 340, 192, 192, fill="white", sw=3.8))
    s.append(oval(300, 340, 174, 174, fill="white", sw=3.2))
    # 9 swept aerodynamic fan blades
    fan_wheel(s, 300, 340, 166, blades=9, hub_r=54, sw=3.0)
    # Central brushed-metal spinner ring accents
    s.append(oval(300, 340, 36, 36, fill="white", sw=2.6))
    s.append(reg_poly(300, 340, 16, 6, fill="white", sw=2.2))
    # Corner cable-routing clip & braided 4-pin PWM wire curving below
    s.append(rrect(418, 548, 32, 22, 6, fill="white", sw=3.0))
    s.append(ribbon([(434, 570), (432, 640), (344, 682), (218, 660), (144, 622)], width=14, fill="white", sw=3.0))
    # 4-pin PWM motherboard fan header plug
    s.append(rrect(94, 594, 58, 48, 6, fill="white", sw=3.4))
    for px in range(106, 144, 10):
        s.append(rect(px, 606, 6, 24, fill="white", sw=2.0))
    # Airflow directional indicator pill badges along bottom-right
    s.append(rrect(256, 596, 152, 42, 16, fill="white", sw=2.8))
    for ax in (282, 316, 350):
        s.append(poly([(ax, 608), (ax + 22, 617), (ax, 626)], fill="white", sw=2.2))
    return s


# ===========================================================================
# 31–40: LAPTOPS, TABLETS & MOBILE TECH
# ===========================================================================

def draw_31_sleek_aluminum_ultrabook():
    s = page_frame("double")
    # Clean desk surface horizon
    s.append(line(56, 646, 544, 646, sw=3.2))
    # Top display lid (thin bezel aluminum shell)
    s.append(rrect(108, 146, 384, 266, 18, fill="white", sw=4.2))
    s.append(rrect(124, 162, 352, 232, 10, fill="white", sw=3.0))
    # Webcam notch at top center
    s.append(rrect(270, 162, 60, 14, 5, fill="white", sw=2.4))
    s.append(oval(300, 169, 3, 3, fill="white", sw=2.0))
    # Clean productivity dashboard UI on screen (sidebar + chart + calendar cards)
    s.append(rect(136, 184, 72, 198, fill="white", sw=2.4))
    for sy in (200, 224, 248, 272, 296):
        s.append(rrect(146, sy, 52, 14, 4, fill="white", sw=2.0))
    s.append(rrect(222, 184, 242, 92, 8, fill="white", sw=2.4))
    for i, bh in enumerate((34, 52, 42, 66, 56, 48)):
        s.append(rect(238 + i * 36, 266 - bh, 22, bh, fill="white", sw=2.0))
    s.append(rrect(222, 288, 114, 94, 8, fill="white", sw=2.4))
    s.append(oval(279, 335, 32, 32, fill="white", sw=2.2))
    s.append(line(279, 335, 279, 303, sw=2.2))
    s.append(line(279, 335, 306, 350, sw=2.2))
    s.append(rrect(348, 288, 116, 94, 8, fill="white", sw=2.4))
    code_lines(s, 360, 302, 92, rows=4, gap=18, sw=2.0)
    # Precision barrel hinge
    s.append(rrect(164, 408, 272, 14, 5, fill="white", sw=3.2))
    # Perspective angled aluminum keyboard deck
    s.append(poly([(106, 420), (494, 420), (546, 610), (54, 610)], fill="white", sw=4.2))
    # Front tapered aluminum lip & thumb notch
    s.append(poly([(54, 610), (546, 610), (534, 636), (66, 636)], fill="white", sw=3.8))
    s.append(rrect(260, 610, 80, 12, 5, fill="white", sw=2.6))
    # Speaker grilles flanking keyboard
    for sx in (116, 456):
        s.append(poly([(sx, 436), (sx + 28, 436), (sx + 28, 526), (sx, 526)], fill="white", sw=2.4))
    # Recessed perspective keyboard grid
    desk_keyboard(s, 152, 436, 296, 92, rows=4, cols=10, sw=2.2)
    # Wide glass haptic trackpad
    s.append(poly([(224, 540), (376, 540), (390, 598), (210, 598)], fill="white", sw=2.8))
    return s


def draw_32_rugged_field_engineering_laptop():
    s = page_frame("corners")
    # Integrated heavy-duty top carry handle
    s.append(rrect(210, 88, 180, 46, 16, fill="white", sw=4.0))
    s.append(rrect(236, 102, 128, 22, 8, fill="white", sw=3.0))
    # Armored lid with beveled rubber corner bumpers
    s.append(poly([(102, 134), (498, 134), (518, 158), (518, 408), (496, 428), (104, 428), (82, 408), (82, 158)], fill="white", sw=4.4))
    # Four thick corner rubber bumper brackets
    for bx, by in ((86, 138), (464, 138), (86, 378), (464, 378)):
        s.append(rrect(bx, by, 50, 48, 8, fill="white", sw=3.2))
    # Recessed sunlight-readable display
    s.append(rrect(128, 164, 344, 232, 8, fill="white", sw=3.4))
    # Field engineering telemetry UI: radar circle on left + terrain elevation graph on right
    s.append(oval(216, 280, 66, 66, fill="white", sw=2.6))
    s.append(oval(216, 280, 42, 42, fill="white", sw=2.0))
    s.append(oval(216, 280, 18, 18, fill="white", sw=2.0))
    s.append(line(150, 280, 282, 280, sw=2.0))
    s.append(line(216, 214, 216, 346, sw=2.0))
    s.append(line(216, 280, 260, 234, sw=2.6))
    # Elevation profile panel
    s.append(rrect(300, 186, 154, 92, 6, fill="white", sw=2.4))
    s.append(poly([(308, 270), (336, 234), (366, 250), (398, 206), (430, 240), (446, 226), (446, 270)], fill="white", sw=2.4))
    # Status bar meters
    for i, bw in enumerate((132, 98, 118)):
        s.append(rrect(300, 294 + i * 26, bw, 16, 4, fill="white", sw=2.2))
    # Twin heavy-duty metal hinge knuckles
    s.append(rrect(134, 418, 66, 24, 6, fill="white", sw=3.6))
    s.append(rrect(400, 418, 66, 24, 6, fill="white", sw=3.6))
    # Thick armored base deck
    s.append(poly([(88, 438), (512, 438), (546, 636), (54, 636)], fill="white", sw=4.4))
    s.append(poly([(54, 636), (546, 636), (536, 686), (64, 686)], fill="white", sw=4.2))
    # Front rugged latch clasps & port cover doors
    s.append(rrect(256, 646, 88, 30, 6, fill="white", sw=3.2))
    s.append(rrect(94, 648, 86, 26, 5, fill="white", sw=2.8))
    s.append(rrect(420, 648, 86, 26, 5, fill="white", sw=2.8))
    # Sealed waterproof keyboard + rugged trackpad with physical click bars
    desk_keyboard(s, 118, 456, 364, 96, rows=4, cols=10, sw=2.4)
    s.append(rrect(230, 562, 140, 46, 6, fill="white", sw=2.8))
    s.append(rrect(230, 612, 66, 16, 4, fill="white", sw=2.4))
    s.append(rrect(304, 612, 66, 16, 4, fill="white", sw=2.4))
    return s


def draw_33_dual_screen_creator_laptop():
    s = page_frame("double")
    # Primary upper 16:10 creator display
    s.append(rrect(98, 108, 404, 268, 14, fill="white", sw=4.2))
    s.append(rrect(114, 124, 372, 236, 8, fill="white", sw=3.0))
    # 3D wireframe crystal & color-wheel viewport inside primary display
    s.append(rrect(128, 138, 224, 208, 6, fill="white", sw=2.4))
    s.append(reg_poly(240, 242, 72, 6, rot_deg=30, fill="white", sw=2.8))
    s.append(poly([(240, 170), (240, 242), (302, 206)], fill="white", sw=2.2))
    s.append(poly([(240, 242), (178, 206), (178, 278), (240, 314)], fill="white", sw=2.2))
    # Right inspector pane with color wheel & sliders
    s.append(rrect(364, 138, 108, 208, 6, fill="white", sw=2.4))
    s.append(oval(418, 192, 34, 34, fill="white", sw=2.4))
    s.append(oval(418, 192, 16, 16, fill="white", sw=2.0))
    for sy in (252, 282, 312):
        s.append(line(378, sy, 458, sy, sw=2.2))
        s.append(oval(396 + (sy % 30) * 2, sy, 7, 7, fill="white", sw=2.2))
    # Tilted secondary touchscreen panel rising above keyboard deck!
    s.append(poly([(104, 382), (496, 382), (518, 474), (82, 474)], fill="white", sw=4.0))
    s.append(poly([(120, 394), (480, 394), (498, 462), (102, 462)], fill="white", sw=2.8))
    # Timeline clips & audio wave on secondary screen
    for i, tw in enumerate((92, 118, 86)):
        s.append(rrect(124 + i * 116, 404, tw, 20, 4, fill="white", sw=2.2))
    for i in range(14):
        bh = 10 + (i * 7) % 18
        s.append(rect(134 + i * 24, 454 - bh, 12, bh, fill="white", sw=2.0))
    # Forward-shifted keyboard & right-hand numeric trackpad deck
    s.append(poly([(82, 474), (518, 474), (546, 628), (54, 628)], fill="white", sw=4.2))
    s.append(poly([(54, 628), (546, 628), (534, 654), (66, 654)], fill="white", sw=3.6))
    desk_keyboard(s, 96, 490, 298, 118, rows=4, cols=9, sw=2.2)
    # Right-side vertical touch-pad / dial module
    s.append(rrect(408, 494, 96, 112, 8, fill="white", sw=2.8))
    s.append(oval(456, 536, 24, 24, fill="white", sw=2.2))
    # Creator stylus resting neatly in front of laptop
    s.append(poly([(146, 692), (424, 692), (456, 702), (424, 712), (146, 712)], fill="white", sw=3.2))
    s.append(line(424, 692, 424, 712, sw=2.4))
    s.append(rrect(176, 695, 58, 14, 4, fill="white", sw=2.2))
    return s


def draw_34_convertible_stylus_laptop():
    s = page_frame("arch")
    # 360-degree 2-in-1 convertible laptop propped in iconic tent mode!
    # Rear folded keyboard wing peeking out behind the tent apex
    s.append(poly([(300, 142), (456, 174), (528, 542), (464, 566)], fill="white", sw=4.0))
    # Twin 360-degree geared hinges along the top ridge
    s.append(rrect(164, 134, 58, 22, 8, fill="white", sw=3.4))
    s.append(rrect(348, 134, 58, 22, 8, fill="white", sw=3.4))
    # Front tilted touchscreen slate facing viewer
    s.append(poly([(112, 146), (454, 146), (496, 566), (72, 566)], fill="white", sw=4.4))
    s.append(poly([(132, 168), (434, 168), (470, 536), (98, 536)], fill="white", sw=3.0))
    # Architectural floorplan & sketch toolbar inside the touchscreen!
    s.append(rrect(144, 186, 48, 326, 8, fill="white", sw=2.4))
    for ty in range(204, 490, 44):
        s.append(oval(168, ty, 13, 13, fill="white", sw=2.2))
    # Floorplan / isometric house sketch in main canvas area
    s.append(poly([(222, 322), (332, 246), (432, 322), (432, 476), (222, 476)], fill="white", sw=2.8))
    s.append(poly([(246, 322), (332, 266), (408, 322)], fill="white", sw=2.2))
    s.append(rect(256, 354, 54, 62, fill="white", sw=2.2))
    s.append(rect(334, 366, 64, 110, fill="white", sw=2.4))
    s.append(line(222, 322, 432, 322, sw=2.4))
    # Color swatch pill dock across top of screen
    s.append(rrect(218, 186, 206, 34, 12, fill="white", sw=2.4))
    for sx in range(238, 410, 32):
        s.append(oval(sx, 203, 10, 10, fill="white", sw=2.0))
    # Desk surface line + resting magnetic active stylus in front
    s.append(line(58, 594, 542, 594, sw=2.8))
    s.append(poly([(132, 644), (432, 624), (474, 636), (434, 650), (134, 670)], fill="white", sw=3.4))
    s.append(line(432, 624, 434, 650, sw=2.4))
    s.append(rrect(198, 636, 72, 18, 6, fill="white", sw=2.4))
    return s


def draw_35_pro_tablet_magnetic_stand():
    s = page_frame("clean")
    # Weighted circular aluminum stand base & cantilevered neck
    s.append(oval(300, 672, 124, 34, fill="white", sw=4.2))
    s.append(oval(300, 662, 116, 28, fill="white", sw=3.2))
    s.append(poly([(276, 654), (294, 456), (334, 456), (324, 654)], fill="white", sw=3.8))
    # Cantilever hinge knuckle
    s.append(oval(314, 466, 22, 22, fill="white", sw=3.2))
    # Docked digital pencil attached magnetically along the top edge
    s.append(rrect(182, 146, 236, 20, 10, fill="white", sw=3.2))
    s.append(poly([(414, 148), (442, 156), (414, 164)], fill="white", sw=2.8))
    # Floating edge-to-edge Pro Tablet chassis
    s.append(rrect(76, 174, 448, 306, 24, fill="white", sw=4.4))
    s.append(rrect(94, 192, 412, 270, 14, fill="white", sw=3.0))
    # Clean widget grid UI: weather/clock card, photo gallery tile, note card & dock bar
    s.append(rrect(112, 208, 128, 128, 16, fill="white", sw=2.6))
    s.append(oval(176, 272, 44, 44, fill="white", sw=2.4))
    s.append(line(176, 272, 176, 242, sw=2.6))
    s.append(line(176, 272, 202, 284, sw=2.6))
    # App icons 2x2 grid in middle
    for r in range(2):
        for c in range(2):
            s.append(rrect(256 + c * 58, 212 + r * 62, 46, 46, 12, fill="white", sw=2.4))
    # Right creative notes & checklist card
    s.append(rrect(376, 208, 114, 184, 16, fill="white", sw=2.6))
    for ny in (232, 266, 300, 334, 366):
        s.append(oval(396, ny, 7, 7, fill="white", sw=2.0))
        s.append(line(412, ny, 474, ny, sw=2.2))
    # Wide media/music player widget lower-left
    s.append(rrect(112, 348, 248, 44, 12, fill="white", sw=2.4))
    s.append(poly([(136, 360), (154, 370), (136, 380)], fill="white", sw=2.2))
    s.append(line(172, 370, 338, 370, sw=2.4))
    s.append(oval(236, 370, 7, 7, fill="white", sw=2.2))
    # Floating bottom app dock pill
    s.append(rrect(164, 408, 272, 40, 16, fill="white", sw=2.6))
    for dx in range(186, 412, 42):
        s.append(rrect(dx, 416, 26, 24, 7, fill="white", sw=2.0))
    # Compact wireless keyboard resting neatly in front of base
    desk_keyboard(s, 148, 698, 304, 42, rows=2, cols=9, sw=2.4)
    return s


def draw_36_artist_pen_display_pad():
    s = page_frame("double")
    # Braided 3-in-1 cable looping out upper-right
    s.append(ribbon([(478, 174), (528, 134), (520, 82), (434, 76)], width=12, fill="white", sw=2.8))
    # Tilted artist pen-display tablet body on easel feet
    s.append(rrect(144, 578, 56, 34, 8, fill="white", sw=3.4))
    s.append(rrect(400, 578, 56, 34, 8, fill="white", sw=3.4))
    s.append(rrect(66, 148, 468, 438, 22, fill="white", sw=4.4))
    # Left physical express-key control column + precision rotary dial wheel!
    s.append(rrect(82, 172, 64, 390, 14, fill="white", sw=2.8))
    for ky in (194, 232, 270, 466, 504):
        s.append(rrect(94, ky, 40, 26, 6, fill="white", sw=2.4))
    s.append(oval(114, 372, 28, 28, fill="white", sw=3.2))
    s.append(oval(114, 372, 14, 14, fill="white", sw=2.4))
    # Active drawing display screen
    s.append(rrect(160, 172, 354, 390, 12, fill="white", sw=3.2))
    # Top toolbar & brush size bar
    s.append(rrect(172, 184, 330, 32, 6, fill="white", sw=2.2))
    for bx in range(186, 486, 46):
        s.append(rrect(bx, 190, 30, 20, 4, fill="white", sw=2.0))
    # Layered vector botanical emblem being illustrated on the canvas
    s.append(rrect(174, 228, 238, 320, 8, fill="white", sw=2.4))
    s.append(oval(293, 388, 86, 86, fill="white", sw=2.6))
    for ang in range(0, 360, 45):
        rad = math.radians(ang)
        s.append(rot_oval(293 + math.cos(rad) * 44, 388 + math.sin(rad) * 44, 18, 34, ang + 90, fill="white", sw=2.4))
    s.append(oval(293, 388, 22, 22, fill="white", sw=2.6))
    # Right layers panel
    s.append(rrect(422, 228, 80, 320, 8, fill="white", sw=2.4))
    for ly in range(244, 514, 44):
        s.append(rrect(430, ly, 64, 32, 5, fill="white", sw=2.0))
    # Pen stand cylinder & ergonomic drawing stylus in foreground
    s.append(oval(476, 678, 38, 22, fill="white", sw=3.4))
    s.append(rrect(450, 628, 52, 48, 12, fill="white", sw=3.2))
    s.append(poly([(106, 668), (384, 650), (424, 660), (386, 676), (108, 694)], fill="white", sw=3.4))
    s.append(rrect(274, 654, 48, 22, 8, fill="white", sw=2.6))
    return s


def draw_37_handheld_pc_gaming_console():
    s = page_frame("corners")
    # Shoulder bumper buttons peeking above ergonomic handles
    s.append(rrect(92, 222, 108, 36, 16, fill="white", sw=3.6))
    s.append(rrect(400, 222, 108, 36, 16, fill="white", sw=3.6))
    # Top exhaust vent slot & volume rocker
    s.append(rrect(236, 226, 128, 22, 8, fill="white", sw=3.0))
    for vx in range(252, 352, 14):
        s.append(line(vx, 230, vx, 244, sw=2.2))
    # Wide contoured handheld PC chassis
    s.append(rrect(58, 246, 484, 284, 72, fill="white", sw=4.4))
    # Sculpted left & right palm grip seams
    s.extend(open_curve([(164, 250), (144, 388), (168, 524)], sw=2.6))
    s.extend(open_curve([(436, 250), (456, 388), (432, 524)], sw=2.6))
    # Center 7-inch widescreen display
    s.append(rrect(168, 276, 264, 212, 14, fill="white", sw=3.6))
    s.append(rrect(180, 288, 240, 188, 8, fill="white", sw=2.6))
    # Cockpit racing / space telemetry HUD inside the screen
    s.append(line(180, 382, 420, 382, sw=2.2))
    s.append(poly([(196, 476), (272, 382), (328, 382), (404, 476)], fill="white", sw=2.6))
    s.append(line(300, 382, 300, 476, sw=2.2))
    s.append(oval(300, 336, 26, 26, fill="white", sw=2.4))
    s.append(rrect(192, 298, 64, 20, 5, fill="white", sw=2.0))
    s.append(rrect(344, 298, 64, 20, 5, fill="white", sw=2.0))
    # Left controls: upper analog thumbstick + lower crisp D-pad
    s.append(oval(112, 326, 30, 30, fill="white", sw=3.2))
    s.append(oval(112, 326, 17, 17, fill="white", sw=2.4))
    # Crisp cross D-pad
    s.append(poly([
        (104, 386), (124, 386), (124, 408), (146, 408),
        (146, 428), (124, 428), (124, 450), (104, 450),
        (104, 428), (82, 428), (82, 408), (104, 408),
    ], fill="white", sw=2.8))
    # Right controls: ABXY diamond buttons + lower analog thumbstick
    for bx, by in ((488, 298), (512, 322), (488, 346), (464, 322)):
        s.append(oval(bx, by, 13, 13, fill="white", sw=2.6))
    s.append(oval(482, 422, 30, 30, fill="white", sw=3.2))
    s.append(oval(482, 422, 17, 17, fill="white", sw=2.4))
    # Compact charging dock cradle underneath
    s.append(rrect(176, 558, 248, 66, 14, fill="white", sw=3.8))
    s.append(rrect(210, 580, 180, 22, 6, fill="white", sw=2.6))
    s.append(line(300, 530, 300, 558, sw=3.0))
    return s


def draw_38_eink_digital_notebook():
    s = page_frame("clean")
    # Textured leather magnetic folio backing peeking cleanly behind tablet
    s.append(rrect(94, 114, 384, 578, 22, fill="white", sw=3.8))
    # Main ultra-thin E-Ink slate with asymmetric left grip bezel
    s.append(rrect(114, 96, 392, 578, 20, fill="white", sw=4.4))
    # Left physical page-turn buttons on grip bezel
    s.append(rrect(132, 316, 22, 64, 8, fill="white", sw=2.6))
    s.append(rrect(132, 396, 22, 64, 8, fill="white", sw=2.6))
    # Paper-white E-Ink screen canvas
    s.append(rrect(170, 122, 312, 526, 10, fill="white", sw=3.2))
    # Notebook header & date pill
    s.append(rrect(188, 140, 168, 28, 6, fill="white", sw=2.4))
    s.append(rrect(370, 140, 94, 28, 6, fill="white", sw=2.4))
    # Mind-map diagram sketch in upper half of page
    s.append(rrect(274, 228, 108, 46, 14, fill="white", sw=2.6))
    for nx, ny in ((220, 198), (428, 198), (220, 304), (428, 304)):
        s.append(line(328, 251, nx, ny, sw=2.2))
        s.append(rrect(nx - 32, ny - 16, 64, 32, 10, fill="white", sw=2.4))
    # Ruled checklist & handwriting lines in lower half
    for i, cy in enumerate(range(372, 598, 42)):
        s.append(rrect(194, cy - 10, 22, 22, 4, fill="white", sw=2.4))
        if i < 2:
            s.append(line(198, cy + 2, 204, cy + 8, sw=2.2))
            s.append(line(204, cy + 8, 214, cy - 6, sw=2.2))
        s.append(line(230, cy + 6, 460, cy + 6, sw=2.2))
    # Classic hexagonal digital stylus resting diagonally beside right edge
    s.append(poly([(494, 226), (522, 226), (522, 566), (508, 612), (494, 566)], fill="white", sw=3.6))
    s.append(rrect(494, 200, 28, 28, 6, fill="white", sw=3.2))
    s.append(line(508, 228, 508, 566, sw=2.0))
    return s


def draw_39_foldable_dual_panel_computer():
    s = page_frame("double")
    # Open book-fold dual-panel ultra-mobile computer
    # Left display wing (angled slightly toward viewer)
    s.append(poly([(70, 148), (294, 174), (294, 570), (70, 598)], fill="white", sw=4.4))
    s.append(poly([(86, 170), (280, 192), (280, 548), (86, 572)], fill="white", sw=3.0))
    # Right display wing
    s.append(poly([(306, 174), (530, 148), (530, 598), (306, 570)], fill="white", sw=4.4))
    s.append(poly([(320, 192), (514, 170), (514, 572), (320, 548)], fill="white", sw=3.0))
    # Central flexible spine hinge spine
    s.append(rrect(288, 162, 24, 420, 8, fill="white", sw=3.8))
    for hy in (224, 372, 520):
        s.append(line(290, hy, 310, hy, sw=2.4))
    # Left screen: document reader & hero image card
    s.append(rrect(104, 208, 158, 112, 8, fill="white", sw=2.4))
    s.append(poly([(114, 310), (156, 250), (196, 288), (222, 260), (252, 310)], fill="white", sw=2.2))
    s.append(oval(224, 236, 14, 14, fill="white", sw=2.2))
    code_lines(s, 104, 342, 158, rows=8, gap=24, sw=2.2)
    # Right screen: calendar schedule blocks & route map card
    for i, cy in enumerate((208, 264, 320)):
        s.append(rrect(338, cy, 158, 44, 8, fill="white", sw=2.4))
        s.append(oval(358, cy + 22, 10, 10, fill="white", sw=2.0))
        s.append(line(378, cy + 16, 478, cy + 16, sw=2.2))
        s.append(line(378, cy + 30, 448, cy + 30, sw=2.0))
    # Interactive map card on lower right panel
    s.append(rrect(338, 382, 158, 150, 10, fill="white", sw=2.4))
    s.extend(open_curve([(352, 514), (394, 464), (442, 474), (476, 412)], sw=2.6))
    s.append(oval(476, 412, 10, 10, fill="white", sw=2.4))
    s.append(oval(358, 510, 8, 8, fill="white", sw=2.4))
    # Ultra-slim magnetic snap-on mini keyboard floating neatly below
    desk_keyboard(s, 134, 628, 332, 92, rows=3, cols=9, sw=2.6)
    return s


def draw_40_laptop_cooling_pad_dock():
    s = page_frame("corners")
    # Elevated rear folding stand struts
    s.append(poly([(118, 180), (144, 180), (132, 310), (104, 310)], fill="white", sw=3.4))
    s.append(poly([(456, 180), (482, 180), (496, 310), (468, 310)], fill="white", sw=3.4))
    # Angled perforated cooling pad chassis
    s.append(poly([(96, 158), (504, 158), (544, 494), (56, 494)], fill="white", sw=4.4))
    s.append(poly([(56, 494), (544, 494), (534, 536), (66, 536)], fill="white", sw=4.0))
    # Inner honeycomb mesh deck framing dual high-airflow fans
    s.append(poly([(124, 184), (476, 184), (508, 464), (92, 464)], fill="white", sw=3.0))
    # Dual large cooling fans visible cleanly through the grille
    fan_wheel(s, 212, 326, 86, blades=7, hub_r=26, sw=2.8)
    fan_wheel(s, 388, 326, 86, blades=7, hub_r=26, sw=2.8)
    # Front anti-slip flip-up laptop retention tabs
    s.append(rrect(152, 474, 44, 32, 6, fill="white", sw=3.2))
    s.append(rrect(404, 474, 44, 32, 6, fill="white", sw=3.2))
    # Digital fan-speed LCD display & +/- buttons on front lip
    s.append(rrect(246, 502, 108, 24, 6, fill="white", sw=2.6))
    s.append(oval(222, 514, 9, 9, fill="white", sw=2.2))
    s.append(oval(378, 514, 9, 9, fill="white", sw=2.2))
    # Companion USB-C Thunderbolt docking hub bar resting below with connected cables
    s.append(rrect(92, 594, 416, 84, 14, fill="white", sw=4.0))
    # Port bank: HDMI, Ethernet, 3x USB-A, SD card slot, audio jack
    s.append(rrect(116, 622, 44, 24, 4, fill="white", sw=2.6))
    s.append(rrect(176, 616, 38, 36, 4, fill="white", sw=2.6))
    for ux in (232, 276, 320):
        s.append(rrect(ux, 624, 32, 20, 3, fill="white", sw=2.6))
    s.append(rrect(372, 624, 54, 18, 4, fill="white", sw=2.6))
    s.append(oval(462, 634, 12, 12, fill="white", sw=2.6))
    # Braided link cable connecting cooling pad to dock
    s.append(ribbon([(300, 536), (300, 594)], width=14, fill="white", sw=2.8))
    return s


# ===========================================================================
# 41–50: KEYBOARDS, MICE & INPUT GEAR
# ===========================================================================

def draw_41_custom_75_mechanical_keyboard():
    s = page_frame("double")
    # Signature coiled USB-C aviator cable looping dramatically across upper canvas
    s.append(ribbon([(200, 304), (200, 224), (160, 224)], width=12, fill="white", sw=3.0))
    # Thick tightly-wound cable coil loops
    for cx in range(148, 344, 18):
        s.append(rrect(cx, 174, 18, 92, 9, fill="white", sw=3.0))
    # Knurled cylindrical metal aviator quick-disconnect coupler!
    s.append(rrect(352, 202, 86, 38, 10, fill="white", sw=3.6))
    for kx in (372, 390, 408, 422):
        s.append(line(kx, 204, kx, 238, sw=2.2))
    s.append(ribbon([(438, 221), (506, 221), (506, 124)], width=12, fill="white", sw=3.0))
    # Heavy CNC anodized aluminum 75% keyboard frame
    s.append(rrect(58, 304, 484, 336, 20, fill="white", sw=4.4))
    s.append(rrect(76, 322, 448, 300, 12, fill="white", sw=3.0))
    # Top function row (Esc + F1-F10 + Knurled Rotary Volume Knob!)
    s.append(rrect(88, 334, 36, 34, 6, fill="white", sw=2.6))
    for i in range(9):
        s.append(rrect(134 + i * 36, 334, 32, 34, 6, fill="white", sw=2.4))
    # Rotary volume knob top-right
    s.append(oval(490, 352, 22, 22, fill="white", sw=3.4))
    s.append(oval(490, 352, 12, 12, fill="white", sw=2.2))
    # Number & alphanumeric staggered keycap rows
    row_y = [382, 426, 470, 514]
    row_cols = [12, 11, 10, 10]
    for r_idx, (ry, ncols) in enumerate(zip(row_y, row_cols)):
        x = 88
        if r_idx == 1:
            s.append(rrect(x, ry, 46, 36, 6, fill="white", sw=2.4))
            x += 50
        elif r_idx == 2:
            s.append(rrect(x, ry, 58, 36, 6, fill="white", sw=2.4))
            x += 62
        elif r_idx == 3:
            s.append(rrect(x, ry, 72, 36, 6, fill="white", sw=2.4))
            x += 76
        for c in range(ncols):
            if x + 32 > 462:
                break
            s.append(rrect(x, ry, 30, 36, 6, fill="white", sw=2.2))
            x += 34
        # Right column special keys (Del/PgUp/PgDn/End)
        s.append(rrect(476, ry, 36, 36, 6, fill="white", sw=2.4))
    # Bottom row with sculpted spacebar & inverted-T arrow cluster
    s.append(rrect(88, 560, 42, 38, 6, fill="white", sw=2.4))
    s.append(rrect(134, 560, 42, 38, 6, fill="white", sw=2.4))
    s.append(rrect(180, 560, 186, 38, 6, fill="white", sw=2.8))
    s.append(rrect(372, 560, 32, 38, 6, fill="white", sw=2.4))
    # Inverted-T arrow keys
    for ax in (412, 446, 480):
        s.append(rrect(ax, 566, 30, 32, 6, fill="white", sw=2.4))
    # Wrist rest bar resting cleanly below keyboard
    s.append(rrect(68, 658, 464, 58, 16, fill="white", sw=3.6))
    s.append(line(96, 686, 504, 686, sw=2.0))
    return s


def draw_42_split_ergonomic_tenting_keyboard():
    s = page_frame("clean")
    # Coiled TRS interconnect cable bridging left and right split halves
    s.append(ribbon([(252, 232), (300, 174), (348, 232)], width=12, fill="white", sw=3.0))
    for cx in range(266, 336, 14):
        s.append(oval(cx, 194, 8, 16, fill="white", sw=2.4))
    # LEFT ergonomic split keyboard half (rotated gently outward)
    s.append(poly([
        (66, 266), (254, 224), (282, 476), (242, 558),
        (162, 552), (96, 514), (58, 434),
    ], fill="white", sw=4.2))
    # Columnar staggered keys on left half (5 columns x 4 rows)
    col_offsets = [28, 14, 0, 12, 26]
    for c, dy in enumerate(col_offsets):
        kx = 82 + c * 36
        for r in range(4):
            ky = 278 + dy + r * 42
            s.append(rrect(kx, ky, 30, 34, 6, fill="white", sw=2.4))
    # Sculpted thumb key fan on lower-right of left half
    s.append(rrect(182, 488, 36, 48, 7, fill="white", sw=2.6))
    s.append(rrect(224, 474, 38, 56, 7, fill="white", sw=2.6))
    # Left padded wrist rest
    s.append(poly([(62, 558), (222, 584), (206, 686), (56, 656)], fill="white", sw=3.6))
    # RIGHT ergonomic split keyboard half (mirror image)
    s.append(poly([
        (534, 266), (346, 224), (318, 476), (358, 558),
        (438, 552), (504, 514), (542, 434),
    ], fill="white", sw=4.2))
    for c, dy in enumerate(reversed(col_offsets)):
        kx = 344 + c * 36
        for r in range(4):
            ky = 278 + dy + r * 42
            s.append(rrect(kx, ky, 30, 34, 6, fill="white", sw=2.4))
    # Right thumb key fan
    s.append(rrect(382, 488, 36, 48, 7, fill="white", sw=2.6))
    s.append(rrect(338, 474, 38, 56, 7, fill="white", sw=2.6))
    # Right padded wrist rest
    s.append(poly([(538, 558), (378, 584), (394, 686), (544, 656)], fill="white", sw=3.6))
    # Center tenting angle indicator badge
    s.append(oval(300, 366, 20, 20, fill="white", sw=2.6))
    s.append(oval(300, 366, 8, 8, fill="white", sw=2.0))
    return s


def draw_43_mechanical_key_switch_cutaway():
    s = page_frame("medallion")
    # Engineering cross-section of a single tactile mechanical switch!
    # Sculpted profile keycap floating slightly above the '+' stem
    s.append(poly([(148, 124), (452, 124), (492, 266), (108, 266)], fill="white", sw=4.4))
    s.append(poly([(176, 146), (424, 146), (448, 240), (152, 240)], fill="white", sw=2.8))
    # Inner keycap cross-stem socket
    s.append(rect(278, 240, 44, 48, fill="white", sw=3.2))
    # Cross-shaped '+' tactile stem plunger descending into switch housing
    s.append(rect(284, 288, 32, 74, fill="white", sw=3.6))
    s.append(rect(256, 306, 88, 22, fill="white", sw=3.2))
    # Upper translucent switch housing shell (tapered trapezoid)
    s.append(poly([(178, 354), (422, 354), (474, 466), (126, 466)], fill="white", sw=4.2))
    # Mounting plate flange lip
    s.append(rrect(98, 464, 404, 28, 8, fill="white", sw=4.0))
    # Lower opaque switch housing cutaway chamber
    s.append(rrect(136, 492, 328, 144, 14, fill="white", sw=4.2))
    s.append(rrect(162, 506, 276, 114, 8, fill="white", sw=2.8))
    # Slider stem rails & center pole inside cutaway
    s.append(rect(264, 362, 72, 134, fill="white", sw=3.2))
    # Coiled helical steel spring zig-zagging down center column
    spring_pts = []
    for k in range(9):
        sy = 496 + k * 14
        sx = 272 if k % 2 == 0 else 328
        spring_pts.append((sx, sy))
    for i in range(len(spring_pts) - 1):
        s.append(line(spring_pts[i][0], spring_pts[i][1], spring_pts[i + 1][0], spring_pts[i + 1][1], sw=3.0))
    # Copper contact leaf assembly on right wall of cutaway
    s.append(poly([(386, 514), (416, 514), (416, 616), (386, 616)], fill="white", sw=2.8))
    s.append(poly([(352, 536), (386, 554), (352, 578)], fill="white", sw=2.8))
    s.append(oval(356, 556, 7, 7, fill="white", sw=2.2))
    # LED light-pipe channel on left wall
    s.append(rrect(182, 524, 38, 76, 8, fill="white", sw=2.6))
    # Center PCB stabilizer post + twin brass solder pins protruding beneath
    s.append(rrect(282, 636, 36, 48, 8, fill="white", sw=3.4))
    s.append(rect(206, 636, 18, 74, fill="white", sw=3.4))
    s.append(rect(378, 636, 18, 74, fill="white", sw=3.4))
    return s


def draw_44_ergonomic_vertical_wireless_mouse():
    s = page_frame("arch")
    # Desk baseline shadow
    s.append(line(72, 620, 528, 620, sw=3.2))
    # Sculpted handshake-angle vertical ergonomic mouse silhouette
    # Wide flat gliding base plinth
    s.append(rrect(118, 560, 326, 56, 26, fill="white", sw=4.2))
    # Towering contoured ergonomic fin / palm arch
    s.append(smooth_poly([
        (134, 560), (124, 424), (178, 246), (274, 166),
        (366, 206), (424, 344), (434, 560),
    ], fill="white", sw=4.4))
    # Sweeping sculpted thumb saddle recess on left face
    s.append(smooth_poly([
        (146, 536), (154, 434), (214, 376), (276, 424), (262, 536),
    ], fill="white", sw=3.2))
    # Forward & Back contoured thumb buttons along upper thumb ridge
    s.append(rrect(176, 356, 48, 22, 9, fill="white", sw=2.8))
    s.append(rrect(232, 342, 48, 22, 9, fill="white", sw=2.8))
    # Angled right-hand primary click surface & split divider
    s.append(poly([(284, 182), (358, 214), (408, 352), (414, 528), (308, 528), (302, 336)], fill="white", sw=3.2))
    s.append(line(304, 344, 408, 366, sw=2.8))
    # Grooved metallic scroll wheel nestled between primary click plates
    s.append(rot_oval(358, 348, 18, 36, -16, fill="white", sw=3.4))
    for gy in (-16, -6, 4, 14):
        s.append(line(344, 348 + gy, 372, 342 + gy, sw=2.0))
    # DPI speed toggle pill along top spine ridge
    s.append(rot_oval(252, 220, 12, 26, 32, fill="white", sw=2.6))
    # Tiny wireless USB nano-dongle resting beside the mouse!
    s.append(rrect(456, 558, 56, 34, 6, fill="white", sw=3.2))
    s.append(rrect(496, 564, 24, 22, 4, fill="white", sw=2.8))
    # Subtle wireless signal arcs above the dongle
    open_arc_curve(s, 486, 540, 18, 18, -145, -35, steps=8, sw=2.6)
    open_arc_curve(s, 486, 540, 32, 32, -145, -35, steps=10, sw=2.6)
    return s


def draw_45_ultralight_honeycomb_gaming_mouse():
    s = page_frame("double")
    # Sweeping paracord mouse cable curving from top nose
    s.append(ribbon([(300, 178), (300, 118), (392, 96), (484, 126)], width=12, fill="white", sw=3.0))
    s.append(rrect(286, 168, 28, 24, 5, fill="white", sw=3.0))
    # Symmetrical esports ultralight mouse top-down shell
    s.append(rrect(166, 190, 268, 492, 126, fill="white", sw=4.4))
    # Side ergonomic thumb buttons on left flank
    s.append(rrect(152, 344, 18, 54, 6, fill="white", sw=3.0))
    s.append(rrect(152, 412, 18, 54, 6, fill="white", sw=3.0))
    # Split left & right main click paddles
    s.append(line(172, 374, 428, 374, sw=3.2))
    s.append(line(300, 192, 300, 374, sw=3.2))
    # Center scroll-wheel well + notched rubber scroll wheel
    s.append(rrect(278, 232, 44, 96, 18, fill="white", sw=3.0))
    s.append(rrect(286, 242, 28, 62, 10, fill="white", sw=3.0))
    for sy in (254, 266, 278, 290):
        s.append(line(288, sy, 312, sy, sw=2.2))
    # DPI diamond button below scroll wheel
    s.append(poly([(300, 336), (314, 352), (300, 366), (286, 352)], fill="white", sw=2.6))
    # Crisp geometric honeycomb weight-reduction hexagon grid across the palm rest!
    hex_rows = [
        (414, 3),
        (454, 4),
        (494, 5),
        (534, 4),
        (574, 3),
        (614, 2),
    ]
    for hy, count in hex_rows:
        start_x = 300 - (count - 1) * 22
        for k in range(count):
            s.append(reg_poly(start_x + k * 44, hy, 18, 6, rot_deg=30, fill="white", sw=2.4))
    # Lower RGB underglow rim band
    open_arc_curve(s, 300, 566, 120, 102, 25, 155, steps=12, sw=3.0)
    return s


def draw_46_studio_precision_trackball():
    s = page_frame("clean")
    # Wide contoured studio desktop trackball mouse (top-3/4 angled showcase)
    s.append(smooth_poly([
        (114, 514), (92, 368), (144, 224), (274, 166),
        (424, 194), (506, 316), (492, 496), (382, 628),
        (222, 646),
    ], fill="white", sw=4.4))
    # Sculpted primary wraparound click paddles flanking the upper deck
    s.append(poly([(132, 368), (156, 244), (252, 196), (258, 316), (178, 396)], fill="white", sw=3.0))
    s.append(poly([(472, 336), (434, 218), (336, 194), (356, 314), (434, 396)], fill="white", sw=3.0))
    # Secondary programmable macro buttons below paddles
    s.append(rrect(128, 434, 62, 46, 14, fill="white", sw=2.8))
    s.append(rrect(414, 424, 62, 46, 14, fill="white", sw=2.8))
    # Knurled scroll ring collar framing the center trackball socket
    s.append(oval(304, 386, 114, 114, fill="white", sw=3.8))
    s.append(oval(304, 386, 94, 94, fill="white", sw=3.2))
    # Glossy large precision trackball orb seated in center
    s.append(oval(304, 386, 82, 82, fill="white", sw=3.8))
    # Subtle meridian / glossy specular bands for great color-fill sections
    open_arc_curve(s, 304, 386, 62, 62, -145, -45, steps=10, sw=2.6)
    s.append(oval(276, 354, 18, 12, fill="white", sw=2.4))
    open_arc_curve(s, 304, 386, 78, 32, 15, 165, steps=10, sw=2.2)
    # Ergonomic stitched palm cushion ridge at bottom
    s.append(rrect(214, 548, 174, 58, 24, fill="white", sw=3.0))
    # Wireless status LED dots
    for lx in (276, 300, 324):
        s.append(oval(lx, 522, 6, 6, fill="white", sw=2.2))
    return s


def draw_47_macro_stream_deck_pad():
    s = page_frame("double")
    # Braided USB cable rising cleanly from top center
    s.append(ribbon([(300, 174), (300, 112), (404, 94)], width=12, fill="white", sw=3.0))
    # Rear angled desk stand cradle legs peeking below
    s.append(rrect(144, 586, 312, 54, 14, fill="white", sw=3.8))
    s.append(rrect(176, 622, 248, 36, 10, fill="white", sw=3.4))
    # Main tilted desktop macro stream controller body
    s.append(rrect(74, 174, 452, 424, 26, fill="white", sw=4.4))
    s.append(rrect(94, 194, 412, 344, 16, fill="white", sw=3.2))
    # 4 x 3 grid of 12 crisp LCD macro keys with distinct studio icons!
    for r in range(3):
        for c in range(4):
            kx = 112 + c * 96
            ky = 212 + r * 106
            s.append(rrect(kx, ky, 82, 88, 14, fill="white", sw=3.0))
            cx, cy = kx + 41, ky + 44
            idx = r * 4 + c
            if idx == 0:  # Play triangle
                s.append(poly([(cx - 12, cy - 16), (cx + 18, cy), (cx - 12, cy + 16)], fill="white", sw=2.4))
            elif idx == 1:  # Record dot
                s.append(oval(cx, cy, 16, 16, fill="white", sw=2.4))
            elif idx == 2:  # Mic capsule
                s.append(rrect(cx - 10, cy - 20, 20, 28, 10, fill="white", sw=2.4))
                s.append(line(cx, cy + 8, cx, cy + 22, sw=2.4))
            elif idx == 3:  # Camera lens
                s.append(rrect(cx - 20, cy - 14, 40, 28, 6, fill="white", sw=2.4))
                s.append(oval(cx, cy, 9, 9, fill="white", sw=2.2))
            elif idx == 4:  # Audio EQ bars
                for bi, bh in enumerate((16, 30, 22)):
                    s.append(rect(cx - 18 + bi * 14, cy + 16 - bh, 8, bh, fill="white", sw=2.0))
            elif idx == 5:  # Sun/studio key-light
                s.append(oval(cx, cy, 12, 12, fill="white", sw=2.4))
                for a in range(0, 360, 60):
                    rad = math.radians(a)
                    s.append(line(cx + math.cos(rad) * 16, cy + math.sin(rad) * 16,
                                  cx + math.cos(rad) * 24, cy + math.sin(rad) * 24, sw=2.0))
            elif idx == 6:  # Chat bubble
                s.append(rrect(cx - 20, cy - 14, 40, 24, 8, fill="white", sw=2.4))
            elif idx == 7:  # Folder/scene
                s.append(rrect(cx - 20, cy - 12, 40, 26, 5, fill="white", sw=2.4))
            elif idx == 8:  # Bell alert
                s.append(oval(cx, cy - 2, 14, 16, fill="white", sw=2.4))
                s.append(line(cx - 18, cy + 14, cx + 18, cy + 14, sw=2.4))
            elif idx == 9:  # Timer clock
                s.append(oval(cx, cy, 18, 18, fill="white", sw=2.4))
                s.append(line(cx, cy, cx, cy - 11, sw=2.2))
                s.append(line(cx, cy, cx + 9, cy + 4, sw=2.2))
            elif idx == 10:  # Scissors/clip
                s.append(oval(cx - 10, cy + 10, 7, 7, fill="white", sw=2.2))
                s.append(oval(cx + 10, cy + 10, 7, 7, fill="white", sw=2.2))
                s.append(line(cx - 6, cy + 4, cx + 14, cy - 18, sw=2.2))
                s.append(line(cx + 6, cy + 4, cx - 14, cy - 18, sw=2.2))
            else:  # Broadcast antenna
                s.append(oval(cx, cy + 10, 7, 7, fill="white", sw=2.2))
                open_arc_curve(s, cx, cy + 10, 16, 16, -140, -40, steps=6, sw=2.2)
                open_arc_curve(s, cx, cy + 10, 26, 26, -140, -40, steps=6, sw=2.2)
    # Four physical rotary encoder dials along bottom bezel
    for dx in (148, 248, 352, 452):
        s.append(oval(dx, 566, 18, 18, fill="white", sw=3.0))
        s.append(oval(dx, 566, 8, 8, fill="white", sw=2.2))
    return s


def draw_48_video_editor_jog_shuttle_console():
    s = page_frame("corners")
    # Pro NLE Video Editing & Color Grading Desk Console
    s.append(rrect(62, 152, 476, 486, 24, fill="white", sw=4.4))
    # Top OLED Timecode & Waveform Strip
    s.append(rrect(88, 178, 424, 62, 10, fill="white", sw=3.2))
    s.append(rrect(104, 192, 142, 34, 6, fill="white", sw=2.4))
    for i in range(11):
        bh = 10 + ((i * 11) % 24)
        s.append(rect(266 + i * 21, 226 - bh, 11, bh, fill="white", sw=2.0))
    # Left section: 3 precision rotary color-grading encoder knobs + transport key cluster
    for i, kx in enumerate((126, 206, 286)):
        s.append(oval(kx, 304, 30, 30, fill="white", sw=3.2))
        s.append(oval(kx, 304, 18, 18, fill="white", sw=2.2))
        s.append(line(kx, 286, kx, 276, sw=2.4))
    # Transport & edit-mode key grid (Cut, Trim, Split, Mark-In, Mark-Out, Play)
    for r in range(3):
        for c in range(4):
            s.append(rrect(92 + c * 56, 366 + r * 58, 44, 44, 8, fill="white", sw=2.6))
    # Wide timeline Play/Stop bar at bottom-left
    s.append(rrect(92, 548, 212, 56, 12, fill="white", sw=3.2))
    s.append(poly([(188, 562), (214, 576), (188, 590)], fill="white", sw=2.4))
    # Right section: Iconic heavy weighted machined-metal Jog-Shuttle Wheel!
    s.append(oval(422, 466, 98, 98, fill="white", sw=4.2))
    s.append(oval(422, 466, 76, 76, fill="white", sw=3.4))
    # Knurled notches around outer shuttle ring
    for ang in range(0, 360, 30):
        rad = math.radians(ang)
        s.append(line(422 + math.cos(rad) * 78, 466 + math.sin(rad) * 78,
                      422 + math.cos(rad) * 96, 466 + math.sin(rad) * 96, sw=2.2))
    # Recessed ergonomic finger dimple inside jog wheel
    s.append(oval(452, 434, 22, 22, fill="white", sw=3.0))
    s.append(oval(422, 466, 20, 20, fill="white", sw=2.4))
    # Top-right quick mode toggle pills (Shuttle / Jog / Scroll)
    for mx in (348, 404, 460):
        s.append(rrect(mx, 282, 46, 36, 8, fill="white", sw=2.6))
    return s


def draw_49_trackpad_and_wireless_keypad():
    s = page_frame("double")
    # Large stitched felt studio desk mat framing the paired input duo
    s.append(rrect(62, 186, 476, 436, 26, fill="white", sw=4.0))
    s.append(rrect(76, 200, 448, 408, 18, fill="white", sw=2.4))
    # Left unit: Sleek aluminum multi-touch glass trackpad
    s.append(rrect(98, 242, 202, 316, 18, fill="white", sw=4.2))
    s.append(rrect(112, 258, 174, 284, 12, fill="white", sw=2.8))
    # Subtle concentric multi-touch ripple rings & swipe chevron motif on glass
    s.append(oval(199, 400, 56, 56, fill="white", sw=2.4))
    s.append(oval(199, 400, 32, 32, fill="white", sw=2.2))
    s.append(oval(199, 400, 12, 12, fill="white", sw=2.2))
    s.append(poly([(188, 322), (199, 306), (210, 322)], fill="white", sw=2.2))
    s.append(poly([(188, 478), (199, 494), (210, 478)], fill="white", sw=2.2))
    # Right unit: Compact 20-key wireless mechanical numeric keypad
    s.append(rrect(322, 242, 180, 316, 18, fill="white", sw=4.2))
    s.append(rrect(336, 258, 152, 284, 10, fill="white", sw=2.8))
    # Top calculator/status LED bar
    s.append(rrect(348, 268, 128, 24, 6, fill="white", sw=2.4))
    # 4 x 5 numeric keycap grid with tall '+' and Enter keys on right column
    for r in range(5):
        for c in range(3):
            if r == 4 and c == 1:
                continue  # wide '0' key spans cols 0-1
            w = 66 if (r == 4 and c == 0) else 30
            s.append(rrect(348 + c * 36, 304 + r * 46, w, 38, 6, fill="white", sw=2.4))
    # Tall right-column keys ('-', '+', 'Enter')
    s.append(rrect(456, 304, 24, 38, 6, fill="white", sw=2.4))
    s.append(rrect(456, 350, 24, 84, 6, fill="white", sw=2.4))
    s.append(rrect(456, 442, 24, 84, 6, fill="white", sw=2.4))
    # Minimalist wireless USB-C charging cable coiled at bottom
    s.append(rrect(214, 646, 172, 36, 16, fill="white", sw=3.2))
    s.append(line(242, 664, 358, 664, sw=2.4))
    return s


def draw_50_flight_joystick_and_throttle():
    s = page_frame("corners")
    # Desk baseline
    s.append(line(56, 658, 544, 658, sw=3.2))
    # LEFT UNIT: Twin-Lever Flight Throttle Quadrant
    # Weighted angled throttle base
    s.append(poly([(68, 496), (256, 496), (274, 650), (54, 650)], fill="white", sw=4.2))
    # Detent scale gauge arc & toggle switches on throttle base
    s.append(rrect(88, 514, 148, 56, 8, fill="white", sw=2.8))
    for tx in (110, 148, 186, 214):
        s.append(line(tx, 520, tx, 564, sw=2.2))
    for bx in (96, 140, 184, 226):
        s.append(oval(bx, 608, 12, 12, fill="white", sw=2.6))
    # Sweeping twin throttle lever arms rising upward
    s.append(poly([(136, 514), (168, 352), (206, 352), (186, 514)], fill="white", sw=3.6))
    # Ergonomic split throttle grip handle bar at top of lever
    s.append(rrect(94, 294, 152, 66, 20, fill="white", sw=4.2))
    s.append(line(170, 296, 170, 358, sw=2.8))
    s.append(oval(128, 326, 14, 14, fill="white", sw=2.4))
    s.append(oval(212, 326, 14, 14, fill="white", sw=2.4))
    # RIGHT UNIT: Pro Contoured Flight Control Joystick
    # Wide weighted joystick plinth base
    s.append(poly([(320, 504), (522, 504), (544, 650), (298, 650)], fill="white", sw=4.2))
    # Rubberized flexible dust-boot gimbal bellows
    for i, (bw, by) in enumerate(((112, 488), (94, 466), (76, 444))):
        s.append(rrect(422 - bw / 2, by, bw, 22, 10, fill="white", sw=3.0))
    # Sculpted contoured vertical flight stick grip
    s.append(smooth_poly([
        (388, 444), (376, 312), (358, 224), (394, 154),
        (466, 168), (484, 242), (464, 344), (456, 444),
    ], fill="white", sw=4.4))
    # Iconic 8-way POV hat switch & fire buttons on top head of stick
    s.append(oval(416, 206, 24, 24, fill="white", sw=3.0))
    s.append(reg_poly(416, 206, 13, 8, fill="white", sw=2.2))
    s.append(oval(458, 224, 12, 12, fill="white", sw=2.6))
    # Front flip-guard dual-stage fire trigger
    s.append(poly([(368, 266), (332, 286), (344, 328), (376, 320)], fill="white", sw=3.2))
    # Sculpted lower hand-rest shelf on stick
    s.append(rrect(368, 404, 114, 28, 12, fill="white", sw=3.2))
    # Base auxiliary flap/landing-gear buttons
    for bx in (338, 382, 462, 504):
        s.append(rrect(bx - 14, 588, 28, 36, 6, fill="white", sw=2.6))
    return s


PART_1B_ITEMS = [
    # 3. Processors, Motherboards & Core Parts (26–30)
    ("All-in-One Liquid CPU Cooler", "Processors, Motherboards & Core Parts", draw_26_aio_liquid_cpu_cooler),
    ("Modular ATX Power Supply Unit", "Processors, Motherboards & Core Parts", draw_27_modular_atx_power_supply),
    ("High-Speed NVMe M.2 SSD Module", "Processors, Motherboards & Core Parts", draw_28_nvme_m2_ssd_module),
    ("Open-Platter Mechanical Hard Drive", "Processors, Motherboards & Core Parts", draw_29_open_platter_hard_drive),
    ("High-Airflow RGB Case Fan Assembly", "Processors, Motherboards & Core Parts", draw_30_rgb_case_fan_assembly),
    # 4. Laptops, Tablets & Mobile Tech (31–40)
    ("Sleek Aluminum Ultrabook Laptop", "Laptops, Tablets & Mobile Tech", draw_31_sleek_aluminum_ultrabook),
    ("Rugged Field Engineering Laptop", "Laptops, Tablets & Mobile Tech", draw_32_rugged_field_engineering_laptop),
    ("Dual-Screen Creator Pro Laptop", "Laptops, Tablets & Mobile Tech", draw_33_dual_screen_creator_laptop),
    ("360-Degree Convertible Stylus Laptop", "Laptops, Tablets & Mobile Tech", draw_34_convertible_stylus_laptop),
    ("Pro Tablet on Floating Magnetic Stand", "Laptops, Tablets & Mobile Tech", draw_35_pro_tablet_magnetic_stand),
    ("Artist Pen-Display Drawing Pad", "Laptops, Tablets & Mobile Tech", draw_36_artist_pen_display_pad),
    ("Handheld PC Gaming Console", "Laptops, Tablets & Mobile Tech", draw_37_handheld_pc_gaming_console),
    ("E-Ink Digital Notebook Tablet", "Laptops, Tablets & Mobile Tech", draw_38_eink_digital_notebook),
    ("Foldable Dual-Panel Pocket Computer", "Laptops, Tablets & Mobile Tech", draw_39_foldable_dual_panel_computer),
    ("Laptop Cooling Pad & Docking Stand", "Laptops, Tablets & Mobile Tech", draw_40_laptop_cooling_pad_dock),
    # 5. Keyboards, Mice & Input Gear (41–50)
    ("Custom 75% Mechanical Keyboard", "Keyboards, Mice & Input Gear", draw_41_custom_75_mechanical_keyboard),
    ("Split Ergonomic Tenting Keyboard", "Keyboards, Mice & Input Gear", draw_42_split_ergonomic_tenting_keyboard),
    ("Mechanical Key Switch Cutaway", "Keyboards, Mice & Input Gear", draw_43_mechanical_key_switch_cutaway),
    ("Ergonomic Vertical Wireless Mouse", "Keyboards, Mice & Input Gear", draw_44_ergonomic_vertical_wireless_mouse),
    ("Ultralight Honeycomb Gaming Mouse", "Keyboards, Mice & Input Gear", draw_45_ultralight_honeycomb_gaming_mouse),
    ("Studio Precision Trackball Mouse", "Keyboards, Mice & Input Gear", draw_46_studio_precision_trackball),
    ("Macro Stream Deck Control Pad", "Keyboards, Mice & Input Gear", draw_47_macro_stream_deck_pad),
    ("Video Editor Jog-Shuttle Console", "Keyboards, Mice & Input Gear", draw_48_video_editor_jog_shuttle_console),
    ("Trackpad & Wireless Keypad Pair", "Keyboards, Mice & Input Gear", draw_49_trackpad_and_wireless_keypad),
    ("Pro Flight Joystick & Throttle Quadrant", "Keyboards, Mice & Input Gear", draw_50_flight_joystick_and_throttle),
]
