#!/usr/bin/env python3
"""
Medium Bundle 22: Computer Hardware & Digital Studio — Part 2B (Drawings 76–100)

25 genuinely unique, studio-grade Medium-level computer hardware & digital studio coloring pages:
  8. Printers, Scanners & 3D Makers (76–80)
  9. Retro & Historic Computers (81–90)
 10. Robotics, Coding & Maker Labs (91–100)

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
from bundle22_part1b import reg_poly, ribbon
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
# 76–80: PRINTERS, SCANNERS & 3D MAKERS (PART 2)
# ===========================================================================

def draw_76_flatbed_document_scanner():
    s = page_frame("double")
    # Open hinged upper scanner lid angled upward in crisp perspective
    s.append(poly([(106, 98), (494, 98), (528, 326), (72, 326)], fill="white", sw=4.2))
    s.append(poly([(128, 120), (472, 120), (498, 304), (102, 304)], fill="white", sw=2.6))
    # Twin rear lid hinges
    s.append(rrect(134, 316, 48, 22, 5, fill="white", sw=3.2))
    s.append(rrect(418, 316, 48, 22, 5, fill="white", sw=3.2))
    # Lower flatbed glass scanner deck
    s.append(poly([(72, 336), (528, 336), (546, 616), (54, 616)], fill="white", sw=4.4))
    s.append(rrect(54, 616, 492, 64, 14, fill="white", sw=4.2))
    # Glass scan bed recess
    s.append(poly([(102, 358), (498, 358), (512, 590), (88, 590)], fill="white", sw=3.2))
    # Angled botanical illustration sheet lying face-up on the glass bed!
    s.append(poly([(156, 384), (376, 376), (394, 566), (174, 574)], fill="white", sw=3.2))
    s.append(oval(276, 462, 46, 46, fill="white", sw=2.4))
    s.append(poly([(256, 494), (276, 434), (296, 494)], fill="white", sw=2.2))
    for ly in (524, 544):
        s.append(line(204, ly, 352, ly - 4, sw=2.2))
    # Glowing LED optical scan carriage bar gliding horizontally under glass!
    s.append(rect(96, 474, 408, 24, fill="white", sw=3.4))
    s.append(line(106, 486, 494, 486, sw=2.2))
    # Front quick-action buttons (Scan, PDF, Copy, Email)
    for bx in (152, 224, 296, 368):
        s.append(rrect(bx, 634, 48, 28, 8, fill="white", sw=2.6))
    s.append(oval(468, 648, 12, 12, fill="white", sw=2.6))
    return s


def draw_77_thermal_shipping_label_printer():
    s = page_frame("clean")
    # Compact rounded clamshell thermal desktop label printer
    s.append(rrect(126, 126, 348, 266, 38, fill="white", sw=4.4))
    # Clamshell lid release seam & transparent media window on top
    s.append(rrect(176, 152, 248, 84, 18, fill="white", sw=3.0))
    # Visible internal label roll core inside top window
    s.append(rrect(212, 168, 176, 52, 12, fill="white", sw=2.6))
    s.append(line(128, 276, 472, 276, sw=3.2))
    # Top feed button & status LED ring
    s.append(oval(422, 326, 22, 22, fill="white", sw=3.2))
    s.append(oval(422, 326, 10, 10, fill="white", sw=2.2))
    # Front serrated tear-off label exit slot
    s.append(rrect(164, 344, 272, 26, 8, fill="white", sw=3.2))
    # Continuous thermal shipping label strip cascading cleanly down foreground!
    s.append(poly([(182, 358), (418, 358), (442, 694), (158, 694)], fill="white", sw=4.0))
    # Perforated fold crease between two adhesive shipping labels
    for dx in range(178, 424, 22):
        s.append(line(dx, 558, dx + 12, 558, sw=2.2))
    # Top shipping label contents: Priority box, address lines & crisp barcode!
    s.append(rrect(198, 378, 204, 162, 8, fill="white", sw=2.8))
    s.append(rrect(212, 392, 62, 54, 6, fill="white", sw=2.6))
    s.append(line(290, 404, 386, 404, sw=2.4))
    s.append(line(290, 424, 366, 424, sw=2.2))
    s.append(line(290, 444, 378, 444, sw=2.2))
    # Barcode stripe bars along bottom of shipping label
    for i, bw in enumerate((6, 12, 5, 10, 6, 14, 5, 8, 12, 6, 10)):
        s.append(rect(214 + i * 16, 466, bw, 58, fill="white", sw=2.0))
    # Second partial label peeking below perforation
    s.append(rrect(182, 578, 236, 98, 8, fill="white", sw=2.8))
    s.append(rrect(200, 596, 56, 56, 6, fill="white", sw=2.4))
    s.append(line(274, 612, 398, 612, sw=2.4))
    s.append(line(274, 636, 374, 636, sw=2.2))
    return s


def draw_78_handheld_3d_laser_scanner():
    s = page_frame("medallion")
    # Rotary motorized scanning turntable on bottom-right holding a faceted geometric crystal!
    s.append(oval(396, 616, 128, 38, fill="white", sw=4.0))
    s.append(rrect(268, 616, 256, 44, 14, fill="white", sw=3.8))
    s.append(oval(396, 660, 128, 34, fill="white", sw=3.8))
    # Faceted low-poly geometric crystal sculpture sitting on turntable
    s.append(poly([
        (396, 326), (474, 412), (452, 588), (340, 588), (318, 412),
    ], fill="white", sw=4.0))
    s.append(line(396, 326, 396, 588, sw=2.4))
    s.append(line(318, 412, 474, 412, sw=2.4))
    s.append(line(318, 412, 396, 504, sw=2.2))
    s.append(line(474, 412, 396, 504, sw=2.2))
    # Structured-light laser projection fan rays sweeping from scanner head across crystal!
    for ty in (362, 424, 486, 548):
        s.append(line(208, 252, 356, ty, sw=2.2))
    # Ergonomic handheld structured-light 3D scanner held at upper-left!
    # Curved pistol grip handle
    s.append(smooth_poly([
        (106, 286), (168, 286), (156, 476), (112, 514), (84, 492), (96, 382),
    ], fill="white", sw=4.2))
    # Trigger button on grip
    s.append(rrect(152, 316, 24, 48, 8, fill="white", sw=2.8))
    # Upper dual-camera optical scanner bar head
    s.append(rrect(76, 152, 154, 142, 24, fill="white", sw=4.4))
    # Dual stereo optical tracking lenses & center laser projector lens
    s.append(oval(184, 194, 24, 24, fill="white", sw=3.0))
    s.append(oval(184, 194, 11, 11, fill="white", sw=2.2))
    s.append(oval(184, 256, 24, 24, fill="white", sw=3.0))
    s.append(oval(184, 256, 11, 11, fill="white", sw=2.2))
    s.append(rrect(104, 186, 42, 74, 10, fill="white", sw=2.6))
    # Coiled USB data cable trailing from base of handle
    s.append(ribbon([(112, 514), (104, 608), (186, 658), (242, 646)], width=12, fill="white", sw=2.8))
    return s


def draw_79_cnc_desktop_pcb_mill():
    s = page_frame("corners")
    # Compact aluminum-extrusion Desktop CNC Wood & PCB Milling Machine!
    # Vertical side aluminum gantry uprights
    s.append(rrect(76, 134, 48, 536, 8, fill="white", sw=4.2))
    s.append(rrect(476, 134, 48, 536, 8, fill="white", sw=4.2))
    # Stepper motor housings mounted on top of side uprights & gantry
    s.append(rrect(68, 88, 64, 52, 8, fill="white", sw=3.4))
    s.append(rrect(468, 88, 64, 52, 8, fill="white", sw=3.4))
    s.append(rrect(264, 92, 72, 64, 8, fill="white", sw=3.6))
    # Dual horizontal steel X-axis linear rods & leadscrew bridging uprights
    s.append(rect(124, 168, 352, 20, fill="white", sw=3.4))
    s.append(rect(124, 254, 352, 20, fill="white", sw=3.4))
    # Vertical Z-axis spindle carriage & cylindrical rotary milling motor!
    s.append(rrect(246, 152, 108, 174, 10, fill="white", sw=4.0))
    s.append(rrect(264, 212, 72, 148, 12, fill="white", sw=3.8))
    # Precision collet chuck & V-bit milling cutter descending toward PCB
    s.append(poly([(278, 360), (322, 360), (312, 396), (288, 396)], fill="white", sw=3.2))
    s.append(poly([(294, 396), (306, 396), (300, 444)], fill="white", sw=3.0))
    # T-slot aluminum workbed base with 4 corner hold-down clamps
    s.append(poly([(106, 444), (494, 444), (528, 608), (72, 608)], fill="white", sw=4.2))
    s.append(rrect(72, 608, 456, 62, 10, fill="white", sw=4.2))
    # Clamped copper-clad circuit board (PCB) with carved trace paths on bed!
    s.append(poly([(164, 466), (436, 466), (456, 586), (144, 586)], fill="white", sw=3.4))
    # Hold-down clamp bars gripping corners of PCB
    for cx, cy in ((144, 476), (414, 476), (132, 558), (422, 558)):
        s.append(rrect(cx, cy, 42, 18, 4, fill="white", sw=2.6))
    # Carved geometric PCB circuit paths & solder pads on board
    s.append(line(196, 526, 266, 526, sw=2.4))
    s.append(line(266, 526, 300, 492, sw=2.4))
    s.append(line(300, 492, 386, 492, sw=2.4))
    s.append(line(246, 558, 344, 558, sw=2.4))
    for px, py in ((196, 526), (386, 492), (246, 558), (344, 558)):
        s.append(oval(px, py, 9, 9, fill="white", sw=2.4))
    # Front emergency-stop button & speed knob on base rail
    s.append(oval(144, 639, 18, 18, fill="white", sw=3.0))
    s.append(rrect(214, 624, 172, 30, 6, fill="white", sw=2.6))
    s.append(oval(456, 639, 16, 16, fill="white", sw=2.8))
    return s


def draw_80_3d_pen_and_filament_rack():
    s = page_frame("double")
    # Desk surface baseline
    s.append(line(56, 676, 544, 676, sw=3.2))
    # LEFT SIDE: Tidy tabletop filament spool rack holding 3 colorful PLA spools!
    s.append(rrect(76, 646, 246, 28, 8, fill="white", sw=3.8))
    s.append(rect(92, 232, 24, 414, fill="white", sw=3.6))
    s.append(rect(282, 232, 24, 414, fill="white", sw=3.6))
    s.append(rrect(78, 212, 242, 24, 8, fill="white", sw=3.6))
    # 3 stacked horizontal filament reels mounted on rack dowels
    for sy in (296, 424, 552):
        s.append(rect(116, sy - 8, 166, 16, fill="white", sw=2.6))
        s.append(rrect(128, sy - 46, 22, 92, 6, fill="white", sw=3.0))
        s.append(rrect(248, sy - 46, 22, 92, 6, fill="white", sw=3.0))
        s.append(rrect(150, sy - 38, 98, 76, 6, fill="white", sw=3.2))
        for fx in range(164, 240, 14):
            s.append(line(fx, sy - 36, fx, sy + 36, sw=2.0))
    # Flowing filament strand curving from top spool directly into top of 3D Printing Pen!
    s.append(ribbon([(252, 266), (344, 134), (434, 148), (438, 222)], width=10, fill="white", sw=2.8))
    # RIGHT SIDE: Ergonomic 3D Printing Pen poised above a sculpted 3D lattice pyramid!
    # Tapered ergonomic 3D pen barrel
    s.append(smooth_poly([
        (398, 224), (476, 224), (484, 376), (456, 488),
        (418, 488), (390, 376),
    ], fill="white", sw=4.4))
    # Ceramic nozzle tip extruding hot filament
    s.append(poly([(422, 488), (452, 488), (442, 536), (432, 536)], fill="white", sw=3.4))
    # OLED temperature display & feed speed buttons on pen barrel
    s.append(rrect(414, 264, 46, 78, 10, fill="white", sw=2.8))
    s.append(oval(437, 382, 14, 14, fill="white", sw=2.6))
    s.append(oval(437, 424, 12, 12, fill="white", sw=2.4))
    # Extruded geometric 3D-pen lattice pyramid resting on desk beneath nozzle!
    s.append(poly([(352, 672), (437, 540), (522, 672)], fill="white", sw=3.6))
    s.append(line(437, 540, 437, 672, sw=2.6))
    s.append(line(384, 622, 490, 622, sw=2.4))
    s.append(line(406, 586, 468, 586, sw=2.4))
    s.append(line(384, 622, 437, 672, sw=2.2))
    s.append(line(490, 622, 437, 672, sw=2.2))
    return s


# ===========================================================================
# 81–90: RETRO & HISTORIC COMPUTERS
# ===========================================================================

def draw_81_classic_1984_all_in_one_mac():
    s = page_frame("double")
    # Desk horizon
    s.append(line(56, 686, 544, 686, sw=3.2))
    # Iconic 1984 vertical beige All-in-One personal computer box!
    s.append(rrect(144, 96, 312, 408, 18, fill="white", sw=4.4))
    # Recessed lower chin plinth under main cube
    s.append(rrect(160, 488, 280, 38, 8, fill="white", sw=3.8))
    # Recessed 9-inch CRT monitor bezel & rounded curved glass tube
    s.append(rrect(176, 132, 248, 204, 16, fill="white", sw=3.4))
    s.append(rrect(192, 148, 216, 172, 22, fill="white", sw=3.0))
    # Classic retro desktop window & menu bar on CRT screen!
    s.append(line(194, 174, 406, 174, sw=2.2))
    s.append(rrect(212, 188, 176, 114, 6, fill="white", sw=2.4))
    s.append(line(214, 210, 386, 210, sw=2.2))
    s.append(rrect(232, 226, 46, 46, 5, fill="white", sw=2.0))
    s.append(rrect(300, 226, 66, 14, 4, fill="white", sw=2.0))
    s.append(rrect(300, 252, 54, 14, 4, fill="white", sw=2.0))
    # Classic 3.5-inch floppy disk drive slot & eject pinhole on lower-right!
    s.append(rrect(288, 384, 136, 22, 5, fill="white", sw=3.2))
    s.append(rrect(334, 378, 44, 34, 6, fill="white", sw=2.4))
    s.append(oval(412, 418, 4, 4, fill="white", sw=2.0))
    # Classic square rainbow-stripe badge recess on lower-left
    s.append(rrect(180, 424, 42, 42, 6, fill="white", sw=2.6))
    for sy in (434, 445, 456):
        s.append(line(186, sy, 216, sy, sw=2.0))
    # Coiled phone-style keyboard cord curving cleanly to chunky mechanical keyboard!
    s.append(ribbon([(188, 526), (112, 548), (112, 616)], width=10, fill="white", sw=2.8))
    # Chunky 1984 wedge mechanical keyboard
    desk_keyboard(s, 78, 566, 336, 108, rows=4, cols=10, sw=2.6)
    # Iconic boxy single-button rectangular mouse on right
    s.append(ribbon([(416, 526), (484, 548), (484, 578)], width=9, fill="white", sw=2.6))
    s.append(rrect(444, 574, 82, 104, 12, fill="white", sw=3.8))
    s.append(rrect(458, 588, 54, 42, 6, fill="white", sw=2.6))
    return s


def draw_82_1980s_home_computer_cassette():
    s = page_frame("corners")
    # TOP-LEFT: Retro Datasette Cassette Tape Drive Deck!
    s.append(rrect(76, 104, 246, 218, 16, fill="white", sw=4.2))
    # Clear cassette window revealing twin spoked tape reels
    s.append(rrect(98, 126, 202, 118, 10, fill="white", sw=3.0))
    for rx in (152, 246):
        s.append(oval(rx, 185, 32, 32, fill="white", sw=2.8))
        s.append(oval(rx, 185, 12, 12, fill="white", sw=2.2))
    s.append(rrect(176, 174, 46, 22, 4, fill="white", sw=2.2))
    # 5 chunky piano-style tape transport keys (Rec, Play, Rew, Fwd, Stop)
    for i in range(5):
        s.append(rrect(100 + i * 40, 260, 34, 44, 5, fill="white", sw=2.6))
    # TOP-RIGHT: Iconic 1980s Square Base Arcade Joystick with single red fire button!
    s.append(rrect(364, 168, 158, 154, 14, fill="white", sw=4.2))
    s.append(oval(398, 204, 18, 18, fill="white", sw=3.0))
    # Rubber gaiter collar & tall ball-top arcade stick
    s.append(oval(454, 256, 38, 38, fill="white", sw=3.2))
    s.append(poly([(444, 256), (464, 256), (460, 126), (448, 126)], fill="white", sw=3.4))
    s.append(oval(454, 116, 24, 24, fill="white", sw=3.6))
    # Connecting ribbon cords from cassette & joystick down into breadbox computer
    s.append(ribbon([(198, 322), (198, 396)], width=12, fill="white", sw=2.8))
    s.append(ribbon([(442, 322), (442, 396)], width=12, fill="white", sw=2.8))
    # BOTTOM: Classic 1980s Wedge Breadbox All-in-One Keyboard Home Computer!
    s.append(rrect(62, 396, 476, 286, 26, fill="white", sw=4.4))
    # Top ribbed ventilation slots & retro badge nameplate strip
    s.append(rrect(88, 418, 206, 42, 8, fill="white", sw=2.8))
    for vx in range(314, 506, 18):
        s.append(line(vx, 422, vx, 456, sw=2.6))
    # Chunky recessed sculpted home-computer keyboard
    desk_keyboard(s, 84, 482, 432, 174, rows=4, cols=10, sw=2.8)
    return s


def draw_83_mainframe_reel_tape_drive():
    s = page_frame("double")
    # 1970s Vintage Mainframe Magnetic Reel-to-Reel Tape Cabinet!
    s.append(rrect(108, 86, 384, 628, 16, fill="white", sw=4.4))
    # Upper smoked-glass tape transport bay housing twin giant 10.5-inch tape reels!
    s.append(rrect(132, 112, 336, 256, 12, fill="white", sw=3.6))
    # Magnetic tape ribbon threading from left reel down through capstan read/write head to right reel
    s.append(line(188, 288, 276, 344, sw=3.0))
    s.append(line(412, 288, 324, 344, sw=3.0))
    # Central read/write magnetic tape head block
    s.append(rrect(272, 318, 56, 38, 6, fill="white", sw=3.0))
    # Twin giant 3-spoke flanged magnetic tape reels!
    for rx in (218, 382):
        s.append(oval(rx, 218, 76, 76, fill="white", sw=4.0))
        s.append(oval(rx, 218, 60, 60, fill="white", sw=2.6))
        # 3 classic cutout reel flange windows
        for ang in (30, 150, 270):
            rad = math.radians(ang)
            s.append(oval(rx + math.cos(rad) * 38, 218 + math.sin(rad) * 38, 16, 16, fill="white", sw=2.4))
        s.append(oval(rx, 218, 20, 20, fill="white", sw=3.0))
        s.append(oval(rx, 218, 8, 8, fill="white", sw=2.2))
    # Mid control console: Illuminated vintage toggle switches & status indicator lights!
    s.append(rrect(132, 386, 336, 98, 10, fill="white", sw=3.4))
    for i in range(6):
        sx = 154 + i * 50
        s.append(rrect(sx, 404, 36, 32, 5, fill="white", sw=2.4))
        s.append(oval(sx + 18, 456, 9, 9, fill="white", sw=2.2))
    # Lower vertical vacuum tape-loop columns & bottom louver grille
    for vx in (148, 224, 300, 376):
        s.append(rrect(vx, 504, 62, 118, 8, fill="white", sw=2.8))
        s.append(line(vx + 31, 514, vx + 31, 612, sw=2.0))
    s.append(rrect(132, 638, 336, 54, 8, fill="white", sw=3.0))
    for gy in (654, 672):
        s.append(line(152, gy, 448, gy, sw=2.2))
    return s


def draw_84_1990s_translucent_bubble_crt():
    s = page_frame("arch")
    # Iconic late-1990s curvy bubble translucent CRT all-in-one desktop computer!
    # Rear rounded translucent teardrop shell peeking behind front bezel
    s.append(oval(300, 326, 224, 214, fill="white", sw=4.4))
    # Integrated sculpted top carry handle cutout!
    s.append(rrect(228, 134, 144, 34, 16, fill="white", sw=3.4))
    # Front frosted white teardrop face bezel framing curved CRT display
    s.append(rrect(108, 184, 384, 324, 68, fill="white", sw=4.2))
    s.append(rrect(144, 214, 312, 224, 32, fill="white", sw=3.6))
    # Classic late-90s geometric wallpaper & bouncing screensaver spheres on CRT!
    s.append(oval(246, 312, 46, 46, fill="white", sw=2.6))
    s.append(oval(346, 344, 34, 34, fill="white", sw=2.6))
    s.append(oval(324, 266, 22, 22, fill="white", sw=2.4))
    # Twin circular stereo speakers & slot-loading CD-ROM tray in lower chin
    s.append(oval(166, 466, 22, 22, fill="white", sw=2.8))
    s.append(oval(434, 466, 22, 22, fill="white", sw=2.8))
    s.append(rrect(224, 456, 152, 20, 8, fill="white", sw=3.0))
    # Curved flip-out desktop pedestal base
    s.append(poly([(176, 508), (424, 508), (456, 558), (144, 558)], fill="white", sw=4.0))
    # Translucent compact keyboard & iconic circular hockey-puck mouse!
    desk_keyboard(s, 72, 594, 324, 96, rows=3, cols=9, sw=2.6)
    s.append(oval(472, 642, 52, 52, fill="white", sw=4.0))
    s.append(oval(472, 642, 34, 34, fill="white", sw=2.6))
    s.append(rrect(456, 600, 32, 34, 8, fill="white", sw=2.6))
    return s


def draw_85_vintage_floppy_disk_set():
    s = page_frame("double")
    # Studio flat-lay pairing a classic 5.25" flexible floppy disk & a hard-shell 3.5" diskette!
    # BACK/UPPER-LEFT: Iconic large 5.25-inch flexible magnetic floppy disk!
    s.append(rrect(76, 96, 324, 324, 12, fill="white", sw=4.4))
    # Top white paper write-on label strip
    s.append(rrect(112, 114, 252, 76, 6, fill="white", sw=2.8))
    for ly in (134, 154, 174):
        s.append(line(128, ly, 346, ly, sw=2.0))
    # Side write-protect square notch on right edge
    s.append(rect(384, 168, 16, 28, fill="white", sw=2.8))
    # Large center circular hub spindle cutout & reinforcement hub ring!
    s.append(oval(238, 258, 54, 54, fill="white", sw=3.6))
    s.append(oval(238, 258, 38, 38, fill="white", sw=2.8))
    # Index timing pinhole beside hub
    s.append(oval(312, 286, 10, 10, fill="white", sw=2.4))
    # Vertical oval magnetic read/write head access window below hub
    s.append(rrect(218, 324, 40, 76, 20, fill="white", sw=3.2))
    # Lower corner stress-relief notches
    s.append(oval(156, 420, 12, 12, fill="white", sw=2.6))
    s.append(oval(320, 420, 12, 12, fill="white", sw=2.6))
    # FRONT/LOWER-RIGHT: Iconic hard-shell 3.5-inch 1.44MB floppy diskette!
    s.append(poly([
        (216, 376), (484, 376), (518, 412), (518, 686), (216, 686),
    ], fill="white", sw=4.4))
    # Top sliding brushed-metal shutter with rectangular read-slot!
    s.append(rrect(288, 376, 168, 114, 8, fill="white", sw=3.8))
    s.append(rrect(382, 394, 44, 78, 6, fill="white", sw=3.0))
    # Bottom large lined writable paper label sticker
    s.append(rrect(256, 514, 224, 156, 10, fill="white", sw=3.2))
    s.append(rect(256, 514, 224, 34, fill="white", sw=2.8))
    for ly in (574, 602, 630, 654):
        s.append(line(276, ly, 460, ly, sw=2.2))
    # Corner write-protect sliding tab windows
    s.append(rrect(230, 646, 18, 22, 4, fill="white", sw=2.4))
    s.append(rrect(488, 646, 18, 22, 4, fill="white", sw=2.4))
    return s


def draw_86_retro_crt_lan_party_desk():
    s = page_frame("corners")
    # Classic late-90s beige CRT LAN party desk with CD jewel cases & beige speakers!
    # Desk surface
    s.append(rect(56, 544, 488, 30, fill="white", sw=4.0))
    s.append(rect(82, 574, 28, 144, fill="white", sw=3.6))
    s.append(rect(490, 574, 28, 144, fill="white", sw=3.6))
    # Chunky 17-inch beige CRT monitor on swivel tilt base
    s.append(rrect(144, 168, 312, 266, 22, fill="white", sw=4.4))
    s.append(rrect(170, 194, 260, 198, 18, fill="white", sw=3.2))
    # Retro 3D dungeon/maze corridor game wireframe on CRT screen!
    s.append(rect(236, 246, 128, 92, fill="white", sw=2.4))
    s.append(line(174, 198, 236, 246, sw=2.2))
    s.append(line(426, 198, 364, 246, sw=2.2))
    s.append(line(174, 388, 236, 338, sw=2.2))
    s.append(line(426, 388, 364, 338, sw=2.2))
    # Power button & CRT geometry buttons along bottom bezel
    for bx in (348, 372, 396):
        s.append(oval(bx, 412, 6, 6, fill="white", sw=2.2))
    # Swivel neck & wide saucer monitor stand
    s.append(poly([(256, 434), (344, 434), (364, 474), (236, 474)], fill="white", sw=3.4))
    s.append(rrect(198, 470, 204, 22, 8, fill="white", sw=3.4))
    # Pair of tall beige 1990s desktop speakers flanking CRT
    for sx in (68, 466):
        s.append(rrect(sx, 286, 66, 206, 12, fill="white", sw=3.6))
        s.append(rrect(sx + 10, 304, 46, 124, 8, fill="white", sw=2.4))
        s.append(oval(sx + 33, 456, 12, 12, fill="white", sw=2.4))
    # Stack of retro CD-ROM jewel cases resting on desk left & pizza/soda can on right!
    for cy in (514, 496, 478):
        s.append(rrect(68, cy, 86, 16, 4, fill="white", sw=2.4))
    # Beige keyboard & ball mouse on padded mousepad
    desk_keyboard(s, 174, 502, 224, 40, rows=2, cols=8, sw=2.2)
    s.append(rrect(418, 514, 86, 28, 12, fill="white", sw=2.8))
    # Under-desk beige mid-tower PC box with CD-ROM & floppy slots
    s.append(rrect(134, 574, 146, 144, 10, fill="white", sw=3.6))
    s.append(rrect(152, 594, 110, 24, 4, fill="white", sw=2.4))
    s.append(rrect(152, 628, 110, 20, 4, fill="white", sw=2.4))
    s.append(oval(242, 682, 12, 12, fill="white", sw=2.4))
    return s


def draw_87_mechanical_punch_card_reader():
    s = page_frame("double")
    # Historic Early-Computing 80-Column Punched Card & Slanted Card-Reader Hopper!
    # Large showcase 80-column IBM-style punched data card hovering prominently across top!
    s.append(poly([(106, 98), (528, 98), (528, 326), (72, 326), (72, 134)], fill="white", sw=4.4))
    # Top printed column header bar
    s.append(line(98, 138, 510, 138, sw=2.2))
    # Neat matrix of punched rectangular binary data perforations across card!
    hole_pattern = [
        (0, 1), (0, 4), (0, 7), (0, 11),
        (1, 2), (1, 5), (1, 9), (1, 13),
        (2, 0), (2, 3), (2, 6), (2, 10), (2, 12),
        (3, 1), (3, 4), (3, 8), (3, 11), (3, 14),
        (4, 2), (4, 5), (4, 7), (4, 12),
    ]
    for r, c in hole_pattern:
        s.append(rect(96 + c * 27, 154 + r * 32, 14, 20, fill="white", sw=2.2))
    # Below: Slanted vintage desktop mechanical Punch-Card Reader hopper machine!
    s.append(poly([(112, 412), (488, 412), (534, 676), (66, 676)], fill="white", sw=4.4))
    # Input card feed hopper chute on left + output stacker bin on right
    s.append(rrect(128, 358, 138, 114, 10, fill="white", sw=3.8))
    for cy in (374, 392, 410):
        s.append(line(142, cy, 252, cy, sw=2.2))
    s.append(rrect(334, 358, 138, 114, 10, fill="white", sw=3.8))
    for cy in (398, 416, 434):
        s.append(line(348, cy, 458, cy, sw=2.2))
    # Front mechanical brush-sensor roller window & status lamps
    s.append(rrect(112, 504, 376, 136, 12, fill="white", sw=3.4))
    s.append(rrect(134, 526, 212, 92, 8, fill="white", sw=2.6))
    for rx in (176, 240, 304):
        s.append(oval(rx, 572, 22, 22, fill="white", sw=2.6))
        s.append(oval(rx, 572, 8, 8, fill="white", sw=2.0))
    # Vintage Start / Stop / Feed push-buttons on right panel
    for by in (534, 566, 598):
        s.append(rrect(370, by, 92, 22, 6, fill="white", sw=2.4))
    return s


def draw_88_early_2000s_pocket_pda():
    s = page_frame("clean")
    # Classic early-2000s silver Personal Digital Assistant docked in its desktop sync cradle!
    # Weighted angled USB HotSync desktop dock cradle at bottom
    s.append(poly([(136, 544), (464, 544), (496, 694), (104, 694)], fill="white", sw=4.4))
    s.append(rrect(256, 616, 88, 46, 12, fill="white", sw=3.2))
    s.append(oval(300, 639, 14, 14, fill="white", sw=2.4))
    # Sleek tapered metallic PDA handheld body seated upright in cradle
    s.append(rrect(152, 98, 296, 488, 44, fill="white", sw=4.4))
    # Pull-out telescoping stylus nestled along right silo edge
    s.append(rrect(448, 148, 26, 336, 12, fill="white", sw=3.6))
    s.append(poly([(450, 484), (472, 484), (461, 522)], fill="white", sw=3.0))
    # Top speaker grille & power LED
    s.append(rrect(252, 118, 96, 14, 6, fill="white", sw=2.6))
    s.append(oval(216, 125, 7, 7, fill="white", sw=2.2))
    # Resistive monochrome LCD touchscreen displaying retro PIM calendar & Graffiti pad!
    s.append(rrect(182, 152, 236, 296, 12, fill="white", sw=3.4))
    # Top status bar & Today's Schedule agenda rows
    s.append(line(184, 182, 416, 182, sw=2.4))
    for ay in (202, 236, 270, 304, 338):
        s.append(rrect(198, ay, 48, 22, 4, fill="white", sw=2.0))
        s.append(line(258, ay + 11, 398, ay + 11, sw=2.2))
    # Classic bottom Graffiti handwriting recognition zone divided into ABC / 123 boxes
    s.append(line(184, 376, 416, 376, sw=2.6))
    s.append(line(322, 376, 322, 446, sw=2.4))
    s.append(oval(206, 412, 12, 12, fill="white", sw=2.0))
    s.append(oval(394, 412, 12, 12, fill="white", sw=2.0))
    # Physical 4-way navigation rocker & 4 quick-launch app buttons below screen
    s.append(oval(300, 514, 32, 32, fill="white", sw=3.2))
    s.append(oval(300, 514, 14, 14, fill="white", sw=2.4))
    for bx in (192, 242, 358, 408):
        s.append(oval(bx, 514, 16, 16, fill="white", sw=2.8))
    return s


def draw_89_1980s_dot_matrix_printer():
    s = page_frame("double")
    # Classic chunky 1980s Dot-Matrix Impact Printer feeding perforated tractor-feed fan-fold paper!
    # Rising sheet of continuous green-bar tractor-feed paper exiting top platen!
    s.append(poly([(136, 88), (464, 88), (452, 344), (148, 344)], fill="white", sw=4.0))
    # Left & right vertical tractor-feed sprocket pinholes along paper margins!
    for py in range(114, 326, 32):
        s.append(oval(162, py, 7, 7, fill="white", sw=2.2))
        s.append(oval(438, py, 7, 7, fill="white", sw=2.2))
    # Alternating tractor-paper horizontal print bands
    for by in (124, 178, 232, 286):
        s.append(rrect(186, by, 228, 30, 4, fill="white", sw=2.2))
    # Manual platen paper-advance crank knob protruding on right side!
    s.append(rect(512, 378, 26, 34, fill="white", sw=3.2))
    s.append(oval(536, 395, 18, 36, fill="white", sw=3.6))
    # Wide retro beige dot-matrix printer body
    s.append(rrect(68, 326, 448, 256, 22, fill="white", sw=4.4))
    # Smoked acoustic cover flip lid over impact printhead rail
    s.append(rrect(108, 348, 368, 108, 14, fill="white", sw=3.4))
    s.append(line(112, 402, 472, 402, sw=2.8))
    s.append(rrect(246, 376, 68, 52, 8, fill="white", sw=3.0))
    # Front tactile membrane control panel (Online, FF, LF, Draft/NLQ)
    s.append(rrect(108, 482, 368, 72, 10, fill="white", sw=3.0))
    for i in range(4):
        s.append(rrect(128 + i * 68, 498, 52, 40, 6, fill="white", sw=2.6))
    for ly in (506, 530):
        s.append(oval(438, ly, 7, 7, fill="white", sw=2.2))
    # Accordion fan-fold paper stack folded neatly below front feed tray!
    s.append(poly([(136, 582), (464, 582), (484, 654), (116, 654)], fill="white", sw=3.6))
    s.append(poly([(116, 654), (484, 654), (464, 712), (136, 712)], fill="white", sw=3.6))
    s.append(line(152, 622, 448, 622, sw=2.2))
    s.append(line(152, 684, 448, 684, sw=2.2))
    return s


def draw_90_vintage_acoustic_coupler_modem():
    s = page_frame("corners")
    # Classic 1970s/80s Acoustic Coupler Telephone Modem with rotary handset seated in rubber cups!
    # Main wedge-shaped vintage modem box
    s.append(poly([(98, 304), (502, 304), (538, 616), (62, 616)], fill="white", sw=4.4))
    s.append(rrect(62, 616, 476, 58, 12, fill="white", sw=4.2))
    # Recessed top cradle bed housing twin circular rubber acoustic coupler ear/mouth cups!
    s.append(rrect(122, 326, 356, 174, 24, fill="white", sw=3.2))
    for cx in (198, 402):
        s.append(oval(cx, 412, 72, 72, fill="white", sw=3.8))
        s.append(oval(cx, 412, 52, 52, fill="white", sw=2.8))
    # Iconic classic contoured Bakelite telephone handset nestled across both rubber cups!
    s.append(smooth_poly([
        (134, 392), (146, 214), (222, 168), (378, 168),
        (454, 214), (466, 392), (416, 406), (394, 256),
        (348, 226), (252, 226), (206, 256), (184, 406),
    ], fill="white", sw=4.4))
    # Sculpted grip arch details & curly coiled telephone handset cord trailing left!
    s.append(ribbon([(144, 396), (92, 444), (92, 548), (62, 588)], width=12, fill="white", sw=2.8))
    # Front control strip on modem: Carrier Detect, Power, Half/Full Duplex toggle switches!
    s.append(rrect(98, 526, 404, 68, 10, fill="white", sw=3.2))
    for i in range(3):
        sx = 128 + i * 74
        s.append(rrect(sx, 540, 44, 40, 6, fill="white", sw=2.6))
        s.append(line(sx + 22, 548, sx + 22, 572, sw=2.8))
    # Glowing indicator jewel lamps (PWR, CARRIER, TX, RX)
    for lx in (368, 408, 448, 482):
        s.append(oval(lx, 560, 11, 11, fill="white", sw=2.6))
    # Serial RS-232 data cable exiting bottom-right
    s.append(rrect(418, 674, 58, 32, 6, fill="white", sw=3.0))
    return s


# ===========================================================================
# 91–100: ROBOTICS, CODING & MAKER LABS
# ===========================================================================

def draw_91_single_board_microcontroller():
    s = page_frame("double")
    # Top-down technical studio showcase of a Raspberry-Pi-style Single-Board Computer!
    # Main rounded-corner credit-card PCB board
    s.append(rrect(76, 174, 448, 452, 22, fill="white", sw=4.4))
    # 4 corner brass PCB mounting holes
    for mx, my in ((104, 202), (496, 202), (104, 598), (496, 598)):
        s.append(oval(mx, my, 12, 12, fill="white", sw=2.6))
        s.append(oval(mx, my, 5, 5, fill="white", sw=2.0))
    # Iconic 40-pin dual-row GPIO header strip running along top edge!
    s.append(rrect(144, 192, 312, 46, 6, fill="white", sw=3.4))
    for px in range(158, 446, 22):
        s.append(oval(px, 206, 5, 5, fill="white", sw=2.0))
        s.append(oval(px, 224, 5, 5, fill="white", sw=2.0))
    # Central metallic ARM System-on-Chip (SoC) processor die + RAM package
    s.append(rrect(198, 294, 122, 122, 10, fill="white", sw=3.8))
    s.append(rrect(220, 316, 78, 78, 6, fill="white", sw=2.6))
    s.append(rrect(342, 312, 54, 86, 6, fill="white", sw=3.0))
    # Shielded Wi-Fi / Bluetooth radio metal can on left
    s.append(rrect(104, 266, 72, 108, 8, fill="white", sw=3.2))
    open_arc_curve(s, 140, 328, 16, 16, -145, -35, steps=6, sw=2.2)
    open_arc_curve(s, 140, 328, 26, 26, -145, -35, steps=8, sw=2.2)
    # Right-edge overhanging metallic Ethernet RJ45 & Dual stacked USB 3.0 cages!
    s.append(rrect(442, 256, 98, 92, 8, fill="white", sw=3.8))
    s.append(rrect(442, 368, 98, 92, 8, fill="white", sw=3.8))
    s.append(rrect(442, 480, 98, 92, 8, fill="white", sw=3.8))
    # Bottom edge USB-C power port, twin Micro-HDMI ports & 3.5mm audio jack
    s.append(rrect(134, 594, 54, 44, 6, fill="white", sw=3.2))
    s.append(rrect(214, 594, 48, 44, 6, fill="white", sw=3.2))
    s.append(rrect(286, 594, 48, 44, 6, fill="white", sw=3.2))
    s.append(rrect(362, 594, 46, 44, 6, fill="white", sw=3.2))
    # Vertical CSI Camera & DSI Display flat ribbon connectors
    s.append(rrect(126, 446, 24, 114, 4, fill="white", sw=2.8))
    s.append(rrect(362, 446, 24, 114, 4, fill="white", sw=2.8))
    # Crisp copper PCB trace bus lines linking SoC to GPIO & ports
    for tx in (224, 258, 292):
        s.append(line(tx, 238, tx, 294, sw=2.2))
        s.append(line(tx, 416, tx, 594, sw=2.2))
    return s


def draw_92_breadboard_led_circuit_lab():
    s = page_frame("clean")
    # Solderless Electronics Prototyping Breadboard wired with LEDs, Resistors & 9V Battery!
    # Main white prototyping breadboard chassis
    s.append(rrect(72, 212, 456, 326, 16, fill="white", sw=4.4))
    # Top & bottom power rail divider lines (+/- rails)
    s.append(line(92, 266, 508, 266, sw=2.6))
    s.append(line(92, 484, 508, 484, sw=2.6))
    # Center DIP IC channel trough
    s.append(rrect(92, 362, 416, 26, 6, fill="white", sw=2.6))
    # Breadboard tie-point pinhole grid (clean readable spacing)
    for col in range(12):
        hx = 112 + col * 34
        for hy in (242, 304, 336, 414, 446, 508):
            s.append(rect(hx - 4, hy - 4, 8, 8, fill="white", sw=1.8))
    # 8-pin DIP Timer Microcontroller IC straddling the center channel!
    s.append(rrect(218, 324, 128, 102, 8, fill="white", sw=3.8))
    s.append(oval(236, 375, 11, 11, fill="white", sw=2.4))
    # Two bright dome LEDs plugged into right half of breadboard with light rays!
    for lx in (402, 466):
        s.append(line(lx - 8, 304, lx - 8, 224, sw=2.6))
        s.append(line(lx + 8, 304, lx + 8, 224, sw=2.6))
        s.append(rrect(lx - 22, 164, 44, 62, 22, fill="white", sw=3.6))
        s.append(rect(lx - 26, 214, 52, 12, fill="white", sw=2.8))
        for ang in (-135, -90, -45):
            rad = math.radians(ang)
            s.append(line(lx + math.cos(rad) * 32, 174 + math.sin(rad) * 32,
                          lx + math.cos(rad) * 48, 174 + math.sin(rad) * 48, sw=2.2))
    # Striped color-band axial resistor plugged on left half
    s.append(line(112, 304, 112, 286, sw=2.4))
    s.append(line(196, 304, 196, 286, sw=2.4))
    s.append(rrect(124, 272, 60, 28, 12, fill="white", sw=3.2))
    for rx in (140, 154, 168):
        s.append(line(rx, 274, rx, 298, sw=2.2))
    # Tactile pushbutton switch plugged below left side
    s.append(rrect(118, 404, 58, 58, 8, fill="white", sw=3.2))
    s.append(oval(147, 433, 18, 18, fill="white", sw=2.8))
    # Sweeping curved jumper wire arcs connecting rails to components!
    s.append(ribbon([(146, 242), (246, 134), (366, 242)], width=10, fill="white", sw=2.6))
    s.append(ribbon([(346, 446), (402, 514), (466, 446)], width=10, fill="white", sw=2.6))
    # 9V Battery block & snap-on power leads resting neatly below breadboard!
    s.append(rrect(198, 594, 204, 108, 14, fill="white", sw=4.2))
    s.append(rect(246, 594, 6, 108, fill="white", sw=2.4))
    s.append(rrect(178, 616, 22, 64, 6, fill="white", sw=3.2))
    s.append(ribbon([(178, 634), (104, 624), (112, 508)], width=10, fill="white", sw=2.8))
    s.append(ribbon([(178, 662), (92, 668), (146, 508)], width=10, fill="white", sw=2.8))
    return s


def draw_93_desktop_robotic_gripper_arm():
    s = page_frame("corners")
    # Tabletop work surface horizon
    s.append(line(56, 686, 544, 686, sw=3.4))
    # Heavy circular motorized rotary turret base on left-center
    s.append(rrect(112, 628, 224, 56, 18, fill="white", sw=4.4))
    s.append(rrect(144, 576, 160, 54, 14, fill="white", sw=4.0))
    # Lower servo joint & sturdy dual-bar articulated lower arm segment rising up-left
    s.append(ribbon([(224, 576), (142, 344)], width=46, fill="white", sw=4.2))
    s.append(oval(224, 576, 42, 42, fill="white", sw=4.0))
    s.append(oval(224, 576, 20, 20, fill="white", sw=2.8))
    # Upper forearm arm segment sweeping cleanly right-upward from elbow to wrist!
    s.append(ribbon([(142, 344), (366, 206)], width=38, fill="white", sw=4.2))
    # Elbow servo hub housing
    s.append(oval(142, 344, 38, 38, fill="white", sw=4.0))
    s.append(oval(142, 344, 18, 18, fill="white", sw=2.8))
    # Wrist pitch actuator segment angling down to parallel mechanical claw!
    s.append(ribbon([(366, 206), (434, 346)], width=30, fill="white", sw=3.8))
    s.append(oval(366, 206, 32, 32, fill="white", sw=3.8))
    s.append(oval(366, 206, 14, 14, fill="white", sw=2.6))
    # Wrist swivel collar & articulated parallel claw gripper jaws!
    s.append(rrect(402, 338, 66, 36, 8, fill="white", sw=3.6))
    s.append(poly([(408, 374), (374, 426), (394, 496), (414, 490), (402, 428), (426, 374)], fill="white", sw=3.4))
    s.append(poly([(462, 374), (496, 426), (476, 496), (456, 490), (468, 428), (444, 374)], fill="white", sw=3.4))
    # Geometric precision cube being picked up cleanly by the robot claw!
    s.append(poly([(396, 488), (436, 466), (476, 488), (476, 542), (436, 564), (396, 542)], fill="white", sw=3.6))
    s.append(line(396, 488, 436, 510, sw=2.4))
    s.append(line(476, 488, 436, 510, sw=2.4))
    s.append(line(436, 510, 436, 564, sw=2.4))
    # Target placement pad on desk beneath cube
    s.append(oval(436, 662, 74, 22, fill="white", sw=3.0))
    return s


def draw_94_autonomous_coding_rover_bot():
    s = page_frame("double")
    # Classroom test-track horizon line
    s.append(line(56, 654, 544, 654, sw=3.2))
    # Autonomous 4-wheel programmable STEM coding rover bot in bold 3/4 side-front view!
    # Rear wheels peeking cleanly behind chassis
    s.append(oval(184, 568, 56, 56, fill="white", sw=3.8))
    s.append(oval(434, 568, 56, 56, fill="white", sw=3.8))
    # Lower aluminum chassis deck & bumper plate
    s.append(rrect(112, 464, 376, 86, 18, fill="white", sw=4.4))
    # Front rugged off-road rubber knobby wheels with spoked rims
    for wx in (164, 412):
        s.append(oval(wx, 578, 74, 74, fill="white", sw=4.4))
        s.append(oval(wx, 578, 48, 48, fill="white", sw=3.2))
        s.append(oval(wx, 578, 18, 18, fill="white", sw=2.6))
        for ang in range(0, 360, 60):
            rad = math.radians(ang)
            s.append(line(wx + math.cos(rad) * 18, 578 + math.sin(rad) * 18,
                          wx + math.cos(rad) * 48, 578 + math.sin(rad) * 48, sw=2.4))
    # Upper microcontroller electronics deck supported by 4 brass standoffs
    for sx in (152, 232, 344, 424):
        s.append(rect(sx, 388, 16, 76, fill="white", sw=2.8))
    s.append(rrect(128, 366, 320, 32, 8, fill="white", sw=3.8))
    # Mounted microcontroller board & LiPo battery pack on upper deck
    s.append(rrect(152, 316, 134, 50, 8, fill="white", sw=3.2))
    s.append(rrect(308, 328, 114, 38, 8, fill="white", sw=3.2))
    # Iconic HC-SR04 Ultrasonic dual-transducer distance sensor turret on front mast!
    s.append(rect(384, 246, 26, 82, fill="white", sw=3.2))
    s.append(rrect(336, 174, 128, 76, 14, fill="white", sw=4.0))
    for ux in (368, 432):
        s.append(oval(ux, 212, 26, 26, fill="white", sw=3.2))
        s.append(oval(ux, 212, 12, 12, fill="white", sw=2.2))
    # Ultrasonic sonar waves pulsing cleanly forward from sensor!
    for r in (26, 48, 70):
        open_arc_curve(s, 468, 212, r, r, -45, 45, steps=8, sw=2.6)
    # Rear wireless telemetry antenna
    s.append(line(174, 316, 146, 168, sw=3.2))
    s.append(oval(146, 164, 12, 12, fill="white", sw=3.0))
    return s


def draw_95_vr_headset_and_controllers():
    s = page_frame("arch")
    # Modern Standalone Virtual Reality Headset (top) + Twin Ergonomic Ring Motion Controllers (bottom)!
    # Rigid halo comfort headstrap looping smoothly behind VR visor
    s.append(smooth_poly([
        (114, 276), (126, 152), (218, 98), (382, 98),
        (474, 152), (486, 276), (446, 276), (434, 176),
        (366, 134), (234, 134), (166, 176), (154, 276),
    ], fill="white", sw=4.0))
    # Soft facial cushion foam gasket rim
    s.append(rrect(112, 232, 376, 174, 52, fill="white", sw=4.0))
    # Sculpted curved front VR visor shell with 4 corner SLAM tracking cameras!
    s.append(rrect(94, 246, 412, 192, 62, fill="white", sw=4.4))
    s.append(rrect(122, 274, 356, 136, 42, fill="white", sw=3.0))
    # Four front mixed-reality passthrough & SLAM tracking camera lenses
    for cx, cy in ((144, 294), (456, 294), (144, 390), (456, 390)):
        s.append(oval(cx, cy, 13, 13, fill="white", sw=2.8))
        s.append(oval(cx, cy, 5, 5, fill="white", sw=2.0))
    # Subtle stylized digital horizon graphic reflected on visor center
    s.append(poly([(224, 378), (276, 316), (312, 352), (344, 304), (376, 378)], fill="white", sw=2.4))
    # Twin Ergonomic VR Ring Motion Controllers displayed symmetrically below!
    for side, cx in ((-1, 186), (1, 414)):
        # Sweeping upper optical IR tracking halo ring
        s.append(oval(cx, 536, 68, 52, fill="white", sw=4.0))
        s.append(oval(cx, 536, 48, 34, fill="white", sw=3.0))
        # Contoured angled pistol-grip handle descending from ring
        s.append(poly([
            (cx - 24, 566), (cx + 24, 566),
            (cx + side * 22 + 22, 704), (cx + side * 22 - 22, 704),
        ], fill="white", sw=4.0))
        # Thumbstick & dual action buttons on top facepad
        s.append(oval(cx, 548, 22, 22, fill="white", sw=3.0))
        s.append(oval(cx, 548, 11, 11, fill="white", sw=2.2))
        s.append(oval(cx - side * 26, 566, 9, 9, fill="white", sw=2.2))
        s.append(oval(cx + side * 26, 566, 9, 9, fill="white", sw=2.2))
    return s


def draw_96_digital_oscilloscope_probes():
    s = page_frame("double")
    # Benchtop Digital Storage Oscilloscope with live dual-channel waveforms & BNC probe leads!
    # Top hinged carrying handle
    s.append(rrect(206, 108, 188, 34, 12, fill="white", sw=3.6))
    # Wide desktop benchtop oscilloscope chassis
    s.append(rrect(62, 138, 476, 384, 22, fill="white", sw=4.4))
    # Rubberized corner desk feet
    s.append(rrect(94, 522, 58, 22, 6, fill="white", sw=3.4))
    s.append(rrect(448, 522, 58, 22, 6, fill="white", sw=3.4))
    # Left large gridded waveform screen!
    s.append(rrect(88, 168, 278, 266, 12, fill="white", sw=3.6))
    # Crisp 6x4 oscilloscope graticule grid
    for gx in range(134, 340, 46):
        s.append(line(gx, 172, gx, 430, sw=1.6))
    for gy in range(212, 400, 44):
        s.append(line(92, gy, 362, gy, sw=1.6))
    # Channel 1: Smooth high-amplitude sinusoidal wave!
    sine_pts = []
    for k in range(25):
        t = k / 24.0
        sx = 96 + t * 262
        sy = 256 - math.sin(t * math.pi * 4.0) * 44
        sine_pts.append((sx, sy))
    for i in range(len(sine_pts) - 1):
        s.append(line(sine_pts[i][0], sine_pts[i][1], sine_pts[i + 1][0], sine_pts[i + 1][1], sw=3.0))
    # Channel 2: Crisp digital TTL square clock wave below sine!
    sq_pts = [
        (96, 386), (130, 386), (130, 336), (166, 336),
        (166, 386), (202, 386), (202, 336), (238, 336),
        (238, 386), (274, 386), (274, 336), (310, 336),
        (310, 386), (356, 386),
    ]
    for i in range(len(sq_pts) - 1):
        s.append(line(sq_pts[i][0], sq_pts[i][1], sq_pts[i + 1][0], sq_pts[i + 1][1], sw=3.0))
    # Soft menu keys below screen
    for mx in range(96, 344, 52):
        s.append(rrect(mx, 452, 38, 26, 5, fill="white", sw=2.4))
    # Right control section: Vertical Volts/Div, Horizontal Time/Div & Trigger rotary knobs!
    for r in range(3):
        for c in range(2):
            kx = 414 + c * 74
            ky = 204 + r * 78
            s.append(oval(kx, ky, 24, 24, fill="white", sw=3.0))
            s.append(oval(kx, ky, 12, 12, fill="white", sw=2.2))
            s.append(line(kx, ky, kx + 10, ky - 10, sw=2.2))
    # Bottom-right dual coaxial BNC probe input jacks!
    for bx in (414, 488):
        s.append(oval(bx, 456, 20, 20, fill="white", sw=3.2))
        s.append(oval(bx, 456, 8, 8, fill="white", sw=2.2))
    # Sweeping coaxial test probe lead & sharp pointed oscilloscope test stylus below!
    s.append(ribbon([(414, 476), (404, 624), (288, 672), (176, 654)], width=12, fill="white", sw=3.0))
    s.append(poly([(106, 646), (176, 636), (176, 672), (106, 662), (68, 654)], fill="white", sw=3.4))
    s.append(line(106, 646, 106, 662, sw=2.4))
    return s


def draw_97_precision_soldering_station():
    s = page_frame("corners")
    # Workbench desk baseline
    s.append(line(56, 686, 544, 686, sw=3.4))
    # LEFT UNIT: Digital Temperature-Controlled Soldering Station Power Box
    s.append(rrect(72, 376, 198, 304, 16, fill="white", sw=4.4))
    # Digital temperature LED display ("350°C" bar box)
    s.append(rrect(96, 404, 150, 74, 10, fill="white", sw=3.2))
    s.append(rrect(112, 420, 32, 42, 4, fill="white", sw=2.2))
    s.append(rrect(154, 420, 32, 42, 4, fill="white", sw=2.2))
    s.append(rrect(196, 420, 32, 42, 4, fill="white", sw=2.2))
    # Large temperature-adjustment rotary dial
    s.append(oval(171, 558, 44, 44, fill="white", sw=3.6))
    s.append(oval(171, 558, 22, 22, fill="white", sw=2.4))
    s.append(line(171, 558, 198, 536, sw=2.8))
    # Power switch & iron cord port at bottom
    s.append(rrect(96, 628, 48, 30, 6, fill="white", sw=2.6))
    s.append(oval(222, 643, 14, 14, fill="white", sw=2.8))
    # RIGHT SIDE: Soldering Iron Cradle Stand + Brass Sponge Cup + Helping-Hands PCB Vise!
    # Sweeping heat-resistant silicone cord linking station to soldering iron handle
    s.append(ribbon([(236, 643), (324, 694), (446, 636), (484, 524)], width=12, fill="white", sw=2.8))
    # Angled soldering iron resting in coiled metal spring cradle!
    s.append(rrect(368, 566, 152, 114, 14, fill="white", sw=4.0))
    # Brass tip-cleaner dome sponge cup on base
    s.append(oval(406, 566, 28, 16, fill="white", sw=3.0))
    # Angled soldering iron handle & tapered heated metallic tip
    s.append(poly([(338, 386), (376, 366), (498, 504), (464, 534)], fill="white", sw=4.0))
    s.append(poly([(338, 386), (362, 374), (294, 298), (282, 308)], fill="white", sw=3.4))
    s.append(poly([(282, 308), (294, 298), (256, 266)], fill="white", sw=3.0))
    # Helping-hands PCB Vise holding a small circuit board cleanly at upper-center!
    s.append(rrect(112, 128, 224, 156, 10, fill="white", sw=3.8))
    # Alligator clips gripping left & right edges of PCB
    s.append(poly([(76, 194), (118, 206), (76, 218)], fill="white", sw=3.0))
    s.append(poly([(372, 194), (330, 206), (372, 218)], fill="white", sw=3.0))
    # Components & solder traces on PCB
    s.append(rrect(178, 164, 88, 72, 8, fill="white", sw=3.0))
    for px in (142, 306):
        for py in (164, 206, 248):
            s.append(oval(px, py, 9, 9, fill="white", sw=2.4))
    return s


def draw_98_programmable_camera_drone():
    s = page_frame("double")
    # Top-3/4 Studio View of a Folding 4-Rotor Programmable Camera Drone + Telemetry RC Controller!
    # 4 folding diagonal carbon-fiber motor arms extending from central fuselage
    arm_ends = [(146, 174), (454, 174), (146, 396), (454, 396)]
    for ex, ey in arm_ends:
        s.append(ribbon([(300, 286), (ex, ey)], width=24, fill="white", sw=3.6))
    # 4 Protective circular propeller guards & twin swept rotor blades!
    for ex, ey in arm_ends:
        s.append(oval(ex, ey, 72, 72, fill="white", sw=3.4))
        s.append(oval(ex, ey, 58, 58, fill="white", sw=2.2))
        s.append(rot_oval(ex, ey, 52, 11, 35, fill="white", sw=2.6))
        s.append(rot_oval(ex, ey, 52, 11, -55, fill="white", sw=2.6))
        s.append(oval(ex, ey, 14, 14, fill="white", sw=2.8))
    # Central aerodynamic drone fuselage + nose 3-axis gimbal camera!
    s.append(rrect(246, 186, 108, 198, 32, fill="white", sw=4.4))
    s.append(rrect(268, 224, 64, 112, 14, fill="white", sw=2.8))
    # Gimbal camera lens nose at front center
    s.append(oval(300, 186, 24, 24, fill="white", sw=3.4))
    s.append(oval(300, 186, 12, 12, fill="white", sw=2.4))
    # Bottom section: Dual-stick RC Drone Telemetry Controller with mounted screen!
    s.append(rrect(128, 504, 344, 192, 42, fill="white", sw=4.4))
    # Dual folding telemetry antennas rising from top of RC controller
    s.append(rrect(182, 452, 18, 56, 6, fill="white", sw=3.2))
    s.append(rrect(400, 452, 18, 56, 6, fill="white", sw=3.2))
    # Central live FPV telemetry display screen
    s.append(rrect(224, 526, 152, 108, 10, fill="white", sw=3.2))
    s.append(line(234, 580, 366, 580, sw=2.2))
    s.append(oval(300, 580, 18, 18, fill="white", sw=2.2))
    # Left & Right precision gimbal control thumbsticks
    for gx in (176, 424):
        s.append(oval(gx, 608, 32, 32, fill="white", sw=3.4))
        s.append(oval(gx, 608, 16, 16, fill="white", sw=2.6))
    # Return-to-Home & Power buttons at center bottom
    s.append(oval(276, 662, 12, 12, fill="white", sw=2.4))
    s.append(oval(324, 662, 12, 12, fill="white", sw=2.4))
    return s


def draw_99_smartwatch_and_sensor_puck():
    s = page_frame("medallion")
    # LEFT SIDE: Sleek Rectangular Smartwatch with digital activity rings & woven sport band!
    # Upper & lower woven watch straps with buckle holes
    s.append(rrect(144, 114, 112, 146, 16, fill="white", sw=4.0))
    s.append(rrect(144, 514, 112, 174, 22, fill="white", sw=4.0))
    for hy in (558, 594, 630):
        s.append(oval(200, hy, 9, 9, fill="white", sw=2.4))
    for sy in (148, 184, 220):
        s.append(line(156, sy, 244, sy, sw=2.2))
    # Rounded titanium watch case + Digital Crown & side action button
    s.append(rrect(108, 246, 184, 276, 44, fill="white", sw=4.4))
    s.append(rrect(292, 304, 24, 54, 8, fill="white", sw=3.4))
    s.append(rrect(292, 386, 16, 68, 6, fill="white", sw=3.2))
    # Edge-to-edge smartwatch OLED display with triple concentric fitness rings & heart-rate graph!
    s.append(rrect(128, 268, 144, 232, 28, fill="white", sw=3.2))
    s.append(oval(200, 344, 48, 48, fill="white", sw=3.0))
    s.append(oval(200, 344, 34, 34, fill="white", sw=2.6))
    s.append(oval(200, 344, 20, 20, fill="white", sw=2.2))
    # ECG heartbeat trace across bottom of watch screen
    s.append(line(142, 452, 174, 452, sw=2.4))
    s.append(line(174, 452, 188, 418, sw=2.6))
    s.append(line(188, 418, 204, 476, sw=2.6))
    s.append(line(204, 476, 218, 444, sw=2.6))
    s.append(line(218, 444, 256, 444, sw=2.4))
    # RIGHT SIDE: Rear Optical Biometric Sensor Array Module (top) + Magnetic Charging Puck (bottom)!
    # Exploded rear optical heart-rate & SpO2 ceramic sensor crystal showcase
    s.append(oval(426, 266, 82, 82, fill="white", sw=4.2))
    s.append(oval(426, 266, 58, 58, fill="white", sw=3.0))
    for ang in range(0, 360, 45):
        rad = math.radians(ang)
        s.append(oval(426 + math.cos(rad) * 38, 266 + math.sin(rad) * 38, 9, 9, fill="white", sw=2.2))
    s.append(rrect(406, 246, 40, 40, 10, fill="white", sw=2.8))
    # Circular magnetic induction charging puck with braided USB-C cable
    s.append(oval(426, 514, 72, 72, fill="white", sw=4.2))
    s.append(oval(426, 514, 46, 46, fill="white", sw=2.8))
    s.append(poly([(428, 488), (410, 516), (428, 516), (416, 544), (446, 510), (428, 510)], fill="white", sw=2.6))
    s.append(ribbon([(426, 586), (426, 654), (336, 676)], width=12, fill="white", sw=3.0))
    return s


def draw_100_classroom_stem_robotics_table():
    s = page_frame("double")
    # GRAND FINALE: Classroom STEM Coding & Robotics Maker-Lab Workbench!
    # Background mounted wall pegboard with hanging wrenches, pliers & ruler!
    s.append(rrect(76, 92, 448, 174, 12, fill="white", sw=3.8))
    for px in range(104, 504, 34):
        for py in (118, 152, 186, 220, 246):
            s.append(oval(px, py, 3, 3, fill="white", sw=1.8))
    # Hanging wall tools on pegboard: T-square ruler, screwdriver, & open-end wrench
    s.append(rrect(112, 114, 24, 126, 4, fill="white", sw=2.8))
    s.append(rrect(176, 118, 26, 56, 8, fill="white", sw=2.8))
    s.append(rect(185, 174, 8, 66, fill="white", sw=2.4))
    s.append(rrect(246, 116, 18, 118, 6, fill="white", sw=2.8))
    s.append(oval(255, 120, 18, 18, fill="white", sw=2.8))
    # Mounted whiteboard / block-coding flowchart diagram on right half of pegboard
    s.append(rrect(312, 112, 188, 134, 8, fill="white", sw=3.0))
    for by, bw in ((128, 126), (160, 148), (192, 112)):
        s.append(rrect(330, by, bw, 22, 6, fill="white", sw=2.2))
    # Heavy oak STEM classroom workbench top & steel legs
    s.append(rect(56, 514, 488, 34, fill="white", sw=4.4))
    s.append(rect(76, 548, 28, 176, fill="white", sw=3.8))
    s.append(rect(496, 548, 28, 176, fill="white", sw=3.8))
    # Under-table maker storage bins labeled cleanly on lower shelf
    s.append(rect(104, 654, 392, 20, fill="white", sw=3.4))
    for bx in (122, 246, 370):
        s.append(rrect(bx, 576, 108, 78, 10, fill="white", sw=3.2))
        s.append(rrect(bx + 24, 594, 60, 22, 6, fill="white", sw=2.2))
    # ON BENCH LEFT: Coding Laptop displaying visual Scratch-style code blocks!
    s.append(rrect(76, 344, 152, 118, 10, fill="white", sw=3.6))
    s.append(rrect(88, 356, 128, 94, 6, fill="white", sw=2.4))
    code_lines(s, 98, 368, 106, rows=4, gap=18, sw=2.0)
    s.append(poly([(76, 462), (228, 462), (246, 512), (62, 512)], fill="white", sw=3.6))
    # ON BENCH CENTER: Mini Autonomous Coding Rover parked beside a small geometric pyramid!
    s.append(rrect(264, 434, 104, 46, 10, fill="white", sw=3.4))
    s.append(oval(286, 492, 20, 20, fill="white", sw=3.2))
    s.append(oval(346, 492, 20, 20, fill="white", sw=3.2))
    s.append(rrect(300, 396, 52, 38, 8, fill="white", sw=3.0))
    s.append(oval(316, 415, 9, 9, fill="white", sw=2.2))
    s.append(oval(338, 415, 9, 9, fill="white", sw=2.2))
    # ON BENCH RIGHT: Compact Classroom 3D Filament Printer with top spool!
    s.append(oval(464, 304, 28, 28, fill="white", sw=3.0))
    s.append(rrect(402, 336, 124, 176, 12, fill="white", sw=4.0))
    s.append(rrect(418, 354, 92, 104, 6, fill="white", sw=2.6))
    s.append(line(418, 392, 510, 392, sw=2.4))
    s.append(rrect(448, 376, 32, 34, 5, fill="white", sw=2.6))
    s.append(rrect(424, 472, 80, 26, 5, fill="white", sw=2.4))
    return s


PART_2B_ITEMS = [
    # 8. Printers, Scanners & 3D Makers (76–80)
    ("Flatbed Document & Photo Scanner", "Printers, Scanners & 3D Makers", draw_76_flatbed_document_scanner),
    ("Thermal Shipping Label Printer", "Printers, Scanners & 3D Makers", draw_77_thermal_shipping_label_printer),
    ("Handheld 3D Object Laser Scanner", "Printers, Scanners & 3D Makers", draw_78_handheld_3d_laser_scanner),
    ("CNC Desktop Wood & PCB Milling Rig", "Printers, Scanners & 3D Makers", draw_79_cnc_desktop_pcb_mill),
    ("3D Printing Pen & Filament Spool Rack", "Printers, Scanners & 3D Makers", draw_80_3d_pen_and_filament_rack),
    # 9. Retro & Historic Computers (81–90)
    ("1984 Classic All-in-One Macintosh Box", "Retro & Historic Computers", draw_81_classic_1984_all_in_one_mac),
    ("1980s Home Computer & Cassette Deck", "Retro & Historic Computers", draw_82_1980s_home_computer_cassette),
    ("1970s Mainframe Reel-to-Reel Tape Drive", "Retro & Historic Computers", draw_83_mainframe_reel_tape_drive),
    ("1990s Translucent Colored CRT Desktop", "Retro & Historic Computers", draw_84_1990s_translucent_bubble_crt),
    ("Vintage 5.25 & 3.5-Inch Floppy Disk Set", "Retro & Historic Computers", draw_85_vintage_floppy_disk_set),
    ("Retro Dual-Monitor CRT LAN Party Desk", "Retro & Historic Computers", draw_86_retro_crt_lan_party_desk),
    ("Classic Mechanical Punch-Card Reader", "Retro & Historic Computers", draw_87_mechanical_punch_card_reader),
    ("Early 2000s Flip-Top Pocket PDA", "Retro & Historic Computers", draw_88_early_2000s_pocket_pda),
    ("Classic 1980s Dot-Matrix Tractor Printer", "Retro & Historic Computers", draw_89_1980s_dot_matrix_printer),
    ("Vintage Acoustic Coupler Telephone Modem", "Retro & Historic Computers", draw_90_vintage_acoustic_coupler_modem),
    # 10. Robotics, Coding & Maker Labs (91–100)
    ("Single-Board Computer Microcontroller", "Robotics, Coding & Maker Labs", draw_91_single_board_microcontroller),
    ("Breadboard LED & Resistor Circuit Lab", "Robotics, Coding & Maker Labs", draw_92_breadboard_led_circuit_lab),
    ("Desktop 6-Axis Robotic Gripper Arm", "Robotics, Coding & Maker Labs", draw_93_desktop_robotic_gripper_arm),
    ("Autonomous Wheeled Coding Rover Bot", "Robotics, Coding & Maker Labs", draw_94_autonomous_coding_rover_bot),
    ("VR Headset & Dual Motion Controllers", "Robotics, Coding & Maker Labs", draw_95_vr_headset_and_controllers),
    ("Digital Oscilloscope & Test Probes", "Robotics, Coding & Maker Labs", draw_96_digital_oscilloscope_probes),
    ("Precision Soldering Station & PCB Vise", "Robotics, Coding & Maker Labs", draw_97_precision_soldering_station),
    ("Programmable Quadcopter Camera Drone", "Robotics, Coding & Maker Labs", draw_98_programmable_camera_drone),
    ("Smartwatch & Fitness Sensor Teardown", "Robotics, Coding & Maker Labs", draw_99_smartwatch_and_sensor_puck),
    ("Classroom STEM Coding & Robotics Table", "Robotics, Coding & Maker Labs", draw_100_classroom_stem_robotics_table),
]
