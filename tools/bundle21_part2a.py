#!/usr/bin/env python3
"""
Color Fill Bundle 21: Cute Computers & Tech Buddies (Normal Level — Part 2A, Drawings 51–75).

Covers:
  - 51–60: Cute Desktop Towers & Cases
  - 61–70: Cute Audio, Webcams & Printers
  - 71–75: Cute Cables, Wi-Fi & Gadgets (Part 1)
Every drawing is 100% bespoke, super adorable, bold-outlined, and easy to tap-fill!
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle21_part1a import (
    oval,
    rrect,
    poly,
    line,
    arc,
    rot_oval,
    smooth_poly,
    star_pts,
    reg_poly,
    rect,
    ribbon,
    open_curve,
    kawaii_eye,
    kawaii_face,
    kawaii_heart,
    kawaii_sparkle,
    kawaii_bow,
    kawaii_crown,
    kawaii_cloud,
    kawaii_arm,
    kawaii_foot,
    kawaii_zzz,
    kawaii_music_note,
)


# ===========================================================================
# 51–60: CUTE DESKTOP TOWERS & CASES
# ===========================================================================

def draw_51_smiling_pc_tower_buddy():
    s = []
    kawaii_sparkle(s, 102, 140, 22)
    kawaii_heart(s, 498, 152, 24)
    # Waving arms tucked behind tower sides
    kawaii_arm(s, [(168, 396), (98, 356), (82, 292)], width=14, hand_r=18)
    kawaii_arm(s, [(432, 396), (502, 356), (518, 292)], width=14, hand_r=18)
    # Cute rubber case feet + sneakers
    kawaii_foot(s, 222, 676, 38, 19, sw=6.8)
    kawaii_foot(s, 378, 676, 38, 19, sw=6.8)
    # Tall classic vertical desktop PC tower chassis
    s.append(rrect(154, 128, 292, 526, 34, fill="white", sw=8.5))
    # Optical CD/DVD drive bay slot near top
    s.append(rrect(188, 166, 224, 52, 12, fill="white", sw=5.8))
    s.append(line(208, 192, 354, 192, sw=4.8))
    s.append(oval(382, 192, 10, 10, fill="white", sw=4.0))
    # Front USB ports & audio jacks strip
    s.append(rrect(188, 242, 62, 26, 6, fill="white", sw=4.5))
    s.append(rrect(264, 242, 62, 26, 6, fill="white", sw=4.5))
    s.append(oval(356, 255, 11, 11, fill="white", sw=4.2))
    s.append(oval(390, 255, 11, 11, fill="white", sw=4.2))
    # Glowing circular power button emblem!
    s.append(oval(300, 326, 26, 26, fill="white", sw=5.5))
    s.append(line(300, 310, 300, 326, sw=4.5))
    # Lower horizontal cooling vent slats
    for vy in (558, 586, 614):
        s.append(rrect(194, vy, 212, 14, 6, fill="white", sw=4.2))
    # Big adorable smiling face on front panel!
    kawaii_face(s, 300, 444, eye_dx=58, eye_r=20, left_eye="sparkle", mouth="big_smile")
    return s


def draw_52_glass_gaming_pc_case_pal():
    s = []
    kawaii_sparkle(s, 84, 146, 22)
    kawaii_sparkle(s, 516, 146, 22)
    kawaii_crown(s, 300, 118, w=116, h=54, sw=6.2)
    # Side-view tempered glass gaming PC tower showing cute components inside!
    s.append(rrect(92, 162, 416, 474, 30, fill="white", sw=8.5))
    # Front vertical glass strip with 3 cute mini RGB fans stacked!
    s.append(rrect(412, 192, 68, 396, 16, fill="white", sw=5.8))
    for fy in (254, 386, 518):
        s.append(oval(446, fy, 24, 24, fill="white", sw=4.5))
        s.append(oval(446, fy, 9, 9, fill="white", sw=3.5))
    # Big tempered glass side window!
    s.append(rrect(122, 192, 272, 328, 22, fill="white", sw=6.5))
    # Mini smiling GPU card & CPU cooler inside the window!
    s.append(rrect(144, 412, 222, 58, 12, fill="white", sw=5.0))
    s.append(oval(198, 441, 18, 18, fill="white", sw=4.0))
    s.append(oval(312, 441, 18, 18, fill="white", sw=4.0))
    # PSU shroud tunnel along bottom
    s.append(rrect(122, 536, 272, 72, 14, fill="white", sw=5.8))
    # Starry excited face right in the main glass window!
    kawaii_face(s, 258, 294, eye_dx=54, eye_r=19, left_eye="star", mouth="big_smile")
    # Chunky case feet
    s.append(rrect(134, 636, 76, 32, 10, fill="white", sw=6.5))
    s.append(rrect(390, 636, 76, 32, 10, fill="white", sw=6.5))
    return s


def draw_53_all_in_one_cozy_desktop():
    s = []
    kawaii_sparkle(s, 86, 152, 20)
    kawaii_heart(s, 504, 174, 24)
    # Sleek tapered aluminum pedestal foot behind chin
    s.append(poly([(256, 540), (344, 540), (382, 660), (218, 660)], fill="white", sw=7.5))
    s.append(rrect(176, 654, 248, 28, 12, fill="white", sw=7.2))
    # Wide All-in-One iMac-style display + colorful chin bar!
    s.append(rrect(68, 196, 464, 354, 34, fill="white", sw=8.5))
    # Screen glass upper area separated cleanly from colorful bottom chin
    s.append(line(72, 466, 528, 466, sw=6.5))
    s.append(rrect(98, 224, 404, 218, 18, fill="white", sw=5.8))
    # Cute bow perched on top-left corner of All-in-One!
    kawaii_bow(s, 134, 196, scale=0.95, sw=5.8)
    # Cute little heart emblem centered on the colorful lower chin!
    kawaii_heart(s, 300, 506, 22, sw=4.8)
    # Adorable sweet face on the wide screen
    kawaii_face(s, 300, 330, eye_dx=72, eye_r=21, left_eye="sparkle", mouth="cat")
    return s


def draw_54_mini_cube_pc_box_buddy():
    s = []
    kawaii_sparkle(s, 108, 166, 22)
    kawaii_sparkle(s, 492, 166, 22)
    kawaii_heart(s, 300, 126, 24)
    # Waving stubby arms tucked behind cube
    kawaii_arm(s, [(136, 434), (72, 396), (62, 332)], width=14, hand_r=18)
    kawaii_arm(s, [(464, 434), (528, 396), (538, 332)], width=14, hand_r=18)
    # Cute isometric top lid face of the Mini Cube PC!
    s.append(poly([(136, 254), (206, 184), (464, 184), (464, 524), (402, 586), (136, 586)], fill="white", sw=8.5))
    # Top mesh ventilation dots on cube roof
    for dx in (232, 290, 348, 406):
        s.append(oval(dx, 218, 11, 7, fill="white", sw=4.0))
    # Main front square face of the Mini Cube PC!
    s.append(rrect(128, 254, 308, 332, 34, fill="white", sw=8.5))
    # Cute big round power dial & twin USB-C pills along bottom edge
    s.append(oval(184, 534, 22, 22, fill="white", sw=5.2))
    s.append(rrect(244, 522, 46, 22, 10, fill="white", sw=4.5))
    s.append(rrect(306, 522, 46, 22, 10, fill="white", sw=4.5))
    # Big adorable smiling face on front of cube!
    kawaii_face(s, 282, 386, eye_dx=60, eye_r=21, left_eye="sparkle", mouth="big_smile")
    # Cute little feet
    kawaii_foot(s, 214, 616, 36, 18, sw=6.5)
    kawaii_foot(s, 356, 616, 36, 18, sw=6.5)
    return s


def draw_55_tall_server_rack_tower_pal():
    s = []
    kawaii_sparkle(s, 96, 134, 22)
    kawaii_sparkle(s, 504, 134, 22)
    # Waving arms behind server cabinet
    kawaii_arm(s, [(144, 412), (82, 372), (72, 310)], width=13, hand_r=17)
    kawaii_arm(s, [(456, 412), (518, 372), (528, 310)], width=13, hand_r=17)
    # Tall data-center server rack cabinet
    s.append(rrect(136, 108, 328, 554, 28, fill="white", sw=8.5))
    # Top server blade unit #1 (with blinking LEDs & vent slots)
    s.append(rrect(164, 138, 272, 74, 14, fill="white", sw=6.0))
    for lx in (196, 228, 260):
        s.append(oval(lx, 175, 10, 10, fill="white", sw=4.2))
    s.append(rrect(304, 160, 108, 30, 8, fill="white", sw=4.5))
    # Server blade unit #2
    s.append(rrect(164, 228, 272, 74, 14, fill="white", sw=6.0))
    for lx in (196, 228, 260):
        s.append(oval(lx, 265, 10, 10, fill="white", sw=4.2))
    s.append(rrect(304, 250, 108, 30, 8, fill="white", sw=4.5))
    # Big central happy server display screen!
    s.append(rrect(164, 322, 272, 198, 22, fill="white", sw=6.8))
    kawaii_face(s, 300, 418, eye_dx=58, eye_r=20, left_eye="happy", mouth="big_smile")
    # Bottom server blade unit #3
    s.append(rrect(164, 540, 272, 86, 14, fill="white", sw=6.0))
    for vx in (198, 236, 274, 312, 350, 388):
        s.append(line(vx, 560, vx, 606, sw=4.8))
    # Rolling server rack wheels
    s.append(oval(206, 688, 26, 26, fill="white", sw=6.5))
    s.append(oval(394, 688, 26, 26, fill="white", sw=6.5))
    return s


def draw_56_tiny_single_board_mini_pc():
    s = []
    # Adorable Raspberry-Pi-style credit-card single-board mini computer!
    kawaii_sparkle(s, 96, 166, 22)
    kawaii_sparkle(s, 504, 166, 22)
    # Cute little leaf + berry crown sprout on top!
    s.append(rot_oval(276, 174, 32, 16, -28, fill="white", sw=5.8))
    s.append(rot_oval(324, 174, 32, 16, 28, fill="white", sw=5.8))
    # Horizontal mini circuit board PCB
    s.append(rrect(74, 212, 434, 356, 30, fill="white", sw=8.5))
    # Top 2-row GPIO pin header bar (cute round pin holes!)
    s.append(rrect(126, 234, 286, 48, 10, fill="white", sw=5.5))
    for px in range(148, 398, 30):
        s.append(oval(px, 248, 6, 6, fill="white", sw=3.2))
        s.append(oval(px, 268, 6, 6, fill="white", sw=3.2))
    # Right overhanging metal USB & Ethernet port blocks!
    s.append(rrect(468, 246, 72, 76, 12, fill="white", sw=6.8))
    s.append(rrect(468, 344, 72, 76, 12, fill="white", sw=6.8))
    s.append(rrect(468, 444, 72, 86, 12, fill="white", sw=6.8))
    # Bottom HDMI & power micro ports
    s.append(rrect(146, 544, 58, 36, 8, fill="white", sw=5.5))
    s.append(rrect(244, 544, 58, 36, 8, fill="white", sw=5.5))
    # Corner mounting holes
    for mx, my in ((104, 242), (104, 536)):
        s.append(oval(mx, my, 14, 14, fill="white", sw=4.5))
    # Cute smiling main processor chip right in the center!
    s.append(rrect(172, 316, 224, 198, 26, fill="white", sw=6.8))
    kawaii_face(s, 284, 412, eye_dx=48, eye_r=18, left_eye="sparkle", mouth="cat")
    # Cute shoes
    kawaii_foot(s, 212, 608, 34, 18, sw=6.2)
    kawaii_foot(s, 376, 608, 34, 18, sw=6.2)
    return s


def draw_57_retro_beige_desktop_pc_stack():
    s = []
    # Vintage horizontal 1980s desktop computer box (pizza-box style!)
    kawaii_sparkle(s, 96, 196, 22)
    kawaii_sparkle(s, 504, 196, 22)
    kawaii_heart(s, 300, 166, 26)
    # Waving little arms tucked behind horizontal box
    kawaii_arm(s, [(74, 434), (44, 382), (56, 322)], width=12, hand_r=16)
    kawaii_arm(s, [(526, 434), (556, 382), (544, 322)], width=12, hand_r=16)
    # Chunky 3D retro horizontal desktop chassis
    s.append(poly([(68, 276), (118, 226), (482, 226), (532, 276)], fill="white", sw=8.0))
    s.append(rrect(68, 274, 464, 294, 24, fill="white", sw=8.5))
    # Top-right classic floppy disk drive bay & eject button
    s.append(rrect(322, 306, 178, 64, 12, fill="white", sw=5.8))
    s.append(line(344, 338, 452, 338, sw=5.5))
    s.append(rrect(462, 326, 24, 24, 5, fill="white", sw=4.2))
    # Big round Turbo switch & digital clock LED box on top-left!
    s.append(rrect(104, 308, 92, 58, 12, fill="white", sw=5.5))
    s.append(oval(234, 336, 22, 22, fill="white", sw=5.2))
    # Nostalgic horizontal grille slats along bottom
    for vy in (514, 540):
        s.append(line(108, vy, 492, vy, sw=5.0))
    # Big sweet smiling kawaii face across the front!
    kawaii_face(s, 296, 438, eye_dx=74, eye_r=21, left_eye="happy", mouth="big_smile")
    # Cute retro feet
    kawaii_foot(s, 184, 598, 40, 20, sw=6.5)
    kawaii_foot(s, 416, 598, 40, 20, sw=6.5)
    return s


def draw_58_rainbow_led_cat_tower_buddy():
    s = []
    kawaii_sparkle(s, 96, 146, 22)
    kawaii_sparkle(s, 504, 146, 22)
    # Cute cat ears perched on top of futuristic RGB tower!
    s.append(smooth_poly([(174, 198), (154, 102), (244, 166)], fill="white", sw=7.5))
    s.append(smooth_poly([(186, 184), (174, 134), (222, 168)], fill="white", sw=4.8))
    s.append(smooth_poly([(426, 198), (446, 102), (356, 166)], fill="white", sw=7.5))
    s.append(smooth_poly([(414, 184), (426, 134), (378, 168)], fill="white", sw=4.8))
    # Futuristic curved chamfered RGB PC tower
    s.append(poly([
        (162, 182), (438, 182), (464, 244), (464, 596),
        (434, 646), (166, 646), (136, 596), (136, 244),
    ], fill="white", sw=8.5))
    # Glowing diagonal rainbow light-bar strips on left & right cheeks!
    s.append(rrect(158, 256, 28, 316, 14, fill="white", sw=5.5))
    s.append(rrect(414, 256, 28, 316, 14, fill="white", sw=5.5))
    # Big curved center LED smiley panel
    s.append(rrect(206, 242, 188, 256, 28, fill="white", sw=6.5))
    kawaii_face(s, 300, 368, eye_dx=46, eye_r=18, left_eye="sparkle", mouth="cat")
    # Three glowing heart badges along bottom front!
    kawaii_heart(s, 238, 566, 20, sw=4.8)
    kawaii_heart(s, 300, 566, 24, sw=4.8)
    kawaii_heart(s, 362, 566, 20, sw=4.8)
    # Cute shoes
    kawaii_foot(s, 224, 676, 36, 18, sw=6.5)
    kawaii_foot(s, 376, 676, 36, 18, sw=6.5)
    return s


def draw_59_carry_handle_mini_lan_pc():
    s = []
    kawaii_sparkle(s, 96, 152, 22)
    kawaii_sparkle(s, 504, 152, 22)
    # Chunky arched top carry handle (like a cute lunchbox mini-PC!)
    s.append(smooth_poly([
        (194, 244), (194, 134), (406, 134), (406, 244),
        (366, 244), (366, 174), (234, 174), (234, 244),
    ], fill="white", sw=8.0))
    # Waving cute arms tucked behind
    kawaii_arm(s, [(126, 444), (66, 404), (56, 340)], width=13, hand_r=17)
    kawaii_arm(s, [(474, 444), (534, 404), (544, 340)], width=13, hand_r=17)
    # Compact rounded lunchbox-style mini-PC case
    s.append(rrect(118, 236, 364, 384, 44, fill="white", sw=8.5))
    # Inner decorative front bezel trim
    s.append(rrect(152, 272, 296, 256, 28, fill="white", sw=6.2))
    # Top status badge + cute winking face
    kawaii_face(s, 300, 396, eye_dx=60, eye_r=21, left_eye="sparkle", right_eye="wink_right", mouth="big_smile")
    # Front handle grill & power button along bottom lip
    s.append(oval(194, 572, 16, 16, fill="white", sw=4.8))
    s.append(rrect(244, 558, 176, 28, 10, fill="white", sw=4.8))
    # Cute little bouncing shoes!
    kawaii_foot(s, 214, 650, 38, 19, sw=6.5)
    kawaii_foot(s, 386, 650, 38, 19, sw=6.5)
    return s


def draw_60_workstation_twin_fan_tower():
    s = []
    kawaii_sparkle(s, 96, 134, 22)
    kawaii_sparkle(s, 504, 134, 22)
    # Sturdy aluminum workstation tower with top & bottom rounded roll-bar handles!
    s.append(rrect(134, 114, 332, 566, 48, fill="white", sw=8.5))
    s.append(rrect(176, 138, 248, 32, 14, fill="white", sw=5.5))
    s.append(rrect(176, 624, 248, 32, 14, fill="white", sw=5.5))
    # Main tower front chassis inside handles
    s.append(rrect(144, 186, 312, 422, 26, fill="white", sw=8.0))
    # Big smiling circular top fan intake!
    s.append(oval(300, 314, 104, 104, fill="white", sw=6.8))
    kawaii_face(s, 300, 310, eye_dx=42, eye_r=15, left_eye="sparkle", mouth="smile")
    # Lower circular intake fan with cute swirling blades!
    s.append(oval(300, 506, 78, 78, fill="white", sw=6.2))
    for k in range(6):
        a = math.radians(k * 60)
        s.append(line(300 + math.cos(a) * 24, 506 + math.sin(a) * 24,
                      300 + math.cos(a + 0.32) * 74, 506 + math.sin(a + 0.32) * 74, sw=4.8))
    s.append(oval(300, 506, 26, 26, fill="white", sw=5.0))
    return s


# ===========================================================================
# 61–70: CUTE AUDIO, WEBCAMS & PRINTERS
# ===========================================================================

def draw_61_cat_ear_kawaii_headphones():
    s = []
    kawaii_music_note(s, 72, 152, scale=1.05)
    kawaii_music_note(s, 514, 152, scale=1.05)
    kawaii_heart(s, 300, 112, 26)
    # Fluffy cat ears mounted atop the headphone band!
    s.append(smooth_poly([(154, 256), (118, 128), (236, 198)], fill="white", sw=7.8))
    s.append(smooth_poly([(164, 234), (144, 166), (212, 204)], fill="white", sw=5.0))
    s.append(smooth_poly([(446, 256), (482, 128), (364, 198)], fill="white", sw=7.8))
    s.append(smooth_poly([(436, 234), (456, 166), (388, 204)], fill="white", sw=5.0))
    # Thick padded overhead headband arch (outer + inner arc ribbon!)
    outer_pts = []
    inner_pts = []
    for i in range(19):
        a = math.radians(188 + i * (164.0 / 18.0))
        outer_pts.append((300 + math.cos(a) * 218, 412 + math.sin(a) * 230))
        inner_pts.append((300 + math.cos(a) * 164, 412 + math.sin(a) * 176))
    s.append(poly(outer_pts + list(reversed(inner_pts)), fill="white", sw=8.5))
    # Plush oval headphone earcups (left & right)!
    s.append(rrect(64, 372, 92, 206, 44, fill="white", sw=8.5))
    s.append(rrect(128, 392, 46, 166, 22, fill="white", sw=7.0))
    s.append(rrect(444, 372, 92, 206, 44, fill="white", sw=8.5))
    s.append(rrect(426, 392, 46, 166, 22, fill="white", sw=7.0))
    # Cute dangling mic boom curving softly from left earcup!
    s.extend(open_curve([(112, 578), (138, 636), (222, 646)], sw=6.5))
    s.append(oval(236, 646, 24, 16, fill="white", sw=6.0))
    # Adorable floating kawaii smiley cloud face framed cozily between the earcups!
    kawaii_face(s, 300, 456, eye_dx=58, eye_r=21, left_eye="happy", mouth="cat")
    return s


def draw_62_smiling_studio_podcast_mic():
    s = []
    kawaii_music_note(s, 96, 186, scale=1.15)
    kawaii_music_note(s, 494, 214, scale=1.1)
    kawaii_sparkle(s, 488, 128, 20)
    # Round desk stand base & stem
    s.append(rect(276, 514, 48, 108, fill="white", sw=7.5))
    s.append(oval(300, 642, 134, 42, fill="white", sw=8.5))
    s.append(oval(300, 634, 96, 24, fill="white", sw=5.0))
    # U-shaped yoke cradle hugging the microphone pill!
    s.append(arc(300, 378, 148, 148, 0, 180, sw=16.0))
    s.append(arc(300, 378, 148, 148, 0, 180, sw=7.5))
    # Side tightening thumb knobs on yoke
    s.append(rrect(128, 356, 38, 44, 12, fill="white", sw=6.2))
    s.append(rrect(434, 356, 38, 44, 12, fill="white", sw=6.2))
    # Big chunky pill-shaped studio condenser microphone!
    s.append(rrect(182, 126, 236, 366, 114, fill="white", sw=8.5))
    # Mesh grille divider band
    s.append(line(184, 286, 416, 286, sw=6.5))
    for gy in (176, 212, 248):
        s.append(line(212, gy, 388, gy, sw=4.8))
    # Cute singing kawaii face on the lower mic body!
    kawaii_face(s, 300, 378, eye_dx=50, eye_r=19, left_eye="sparkle", mouth="o")
    return s


def draw_63_clip_on_webcam_buddy():
    s = []
    kawaii_sparkle(s, 96, 152, 22)
    kawaii_sparkle(s, 504, 152, 22)
    kawaii_heart(s, 300, 114, 24)
    # Hinged monitor-clip stand base underneath!
    s.append(poly([(236, 488), (364, 488), (434, 628), (166, 628)], fill="white", sw=8.0))
    s.append(rrect(134, 616, 332, 42, 18, fill="white", sw=8.0))
    # Cute little arms waving from webcam sides
    kawaii_arm(s, [(136, 344), (74, 308), (62, 246)], width=13, hand_r=17)
    kawaii_arm(s, [(464, 344), (526, 308), (538, 246)], width=13, hand_r=17)
    # Big plump rounded pill/oval webcam head!
    s.append(rrect(120, 178, 360, 326, 148, fill="white", sw=8.5))
    # Outer glossy camera lens ring
    s.append(oval(300, 336, 118, 118, fill="white", sw=7.5))
    s.append(oval(300, 336, 86, 86, fill="white", sw=5.5))
    # Cute glowing recording LED dot at top-right of face
    s.append(oval(406, 232, 13, 13, fill="white", sw=4.8))
    # Adorable smiling face inside the giant glossy webcam lens!
    kawaii_face(s, 300, 332, eye_dx=36, eye_r=14, left_eye="sparkle", right_eye="wink_right", mouth="smile")
    return s


def draw_64_happy_printer_printing_heart():
    s = []
    kawaii_sparkle(s, 88, 142, 22)
    kawaii_sparkle(s, 512, 142, 22)
    # Waving little arms tucked behind printer body!
    kawaii_arm(s, [(84, 386), (44, 344), (54, 286)], width=12, hand_r=15)
    kawaii_arm(s, [(516, 386), (556, 344), (546, 286)], width=12, hand_r=15)
    # Top paper input sheet standing up behind printer!
    s.append(rrect(182, 128, 236, 164, 16, fill="white", sw=7.5))
    s.append(line(214, 172, 386, 172, sw=4.8))
    s.append(line(214, 206, 354, 206, sw=4.8))
    # Main chunky desktop inkjet printer body!
    s.append(rrect(74, 266, 452, 244, 36, fill="white", sw=8.5))
    # Top paper feed lip & status buttons on right edge
    s.append(rrect(152, 256, 296, 26, 8, fill="white", sw=5.5))
    s.append(oval(466, 314, 14, 14, fill="white", sw=4.5))
    s.append(oval(426, 314, 14, 14, fill="white", sw=4.5))
    s.append(rrect(108, 300, 56, 28, 8, fill="white", sw=4.5))
    # Cute kawaii printer face on upper front!
    kawaii_face(s, 276, 366, eye_dx=58, eye_r=19, left_eye="happy", mouth="smile")
    # Front output slot & freshly printed sheet rolling out with a BIG HEART!
    s.append(rrect(152, 464, 296, 32, 10, fill="white", sw=6.2))
    s.append(poly([(182, 480), (418, 480), (446, 672), (154, 672)], fill="white", sw=7.8))
    kawaii_heart(s, 300, 578, 52, sw=6.0)
    return s


def draw_65_cute_3d_printer_buddy():
    s = []
    kawaii_sparkle(s, 86, 134, 20)
    kawaii_sparkle(s, 514, 134, 20)
    # Top filament spool wheel sitting proudly on the 3D printer roof!
    s.append(oval(300, 144, 64, 64, fill="white", sw=7.5))
    s.append(oval(300, 144, 24, 24, fill="white", sw=5.5))
    # Open gantry frame arch (top bar + left/right Z-axis pillars)
    s.append(rrect(94, 188, 412, 46, 16, fill="white", sw=8.0))
    s.append(rrect(108, 230, 44, 336, 10, fill="white", sw=7.5))
    s.append(rrect(448, 230, 44, 336, 10, fill="white", sw=7.5))
    # Horizontal X-axis rail & smiling cute print-head extruder carriage!
    s.append(rect(152, 304, 296, 26, fill="white", sw=5.8))
    s.append(rrect(224, 264, 152, 112, 22, fill="white", sw=7.5))
    # Extruder nozzle cone pointing down
    s.append(poly([(276, 376), (324, 376), (300, 416)], fill="white", sw=6.2))
    # Cute kawaii face right on the moving print-head!
    kawaii_face(s, 300, 316, eye_dx=34, eye_r=12, left_eye="sparkle", mouth="smile", mouth_dy=12)
    # Freshly 3D-printed adorable chunky star sitting on the heated build plate!
    s.append(poly(star_pts(300, 488, 62, 30, 5, -90), fill="white", sw=6.5))
    # Heated build plate platform & chunky base with LCD knob
    s.append(rrect(176, 542, 248, 24, 8, fill="white", sw=6.0))
    s.append(rrect(74, 566, 452, 104, 28, fill="white", sw=8.5))
    s.append(rrect(118, 590, 178, 56, 12, fill="white", sw=5.5))
    s.append(oval(446, 618, 24, 24, fill="white", sw=5.5))
    return s


def draw_66_twin_desk_speaker_besties():
    s = []
    # Musical notes & heart floating above the twin desktop speakers!
    kawaii_music_note(s, 114, 152, scale=1.15)
    kawaii_music_note(s, 486, 152, scale=1.15)
    kawaii_heart(s, 300, 146, 30, sw=5.8)
    # Shared wire connecting the two speakers happily
    s.extend(open_curve([(248, 594), (300, 646), (352, 594)], sw=6.2))
    # Left & Right plump rounded desktop computer speakers!
    for idx, sx in enumerate((76, 326)):
        s.append(rrect(sx, 212, 198, 404, 42, fill="white", sw=8.5))
        # Upper tweeter dome speaker circle
        s.append(oval(sx + 99, 294, 52, 52, fill="white", sw=6.0))
        s.append(oval(sx + 99, 294, 22, 22, fill="white", sw=4.5))
        # Big lower booming woofer cone circle with cute kawaii face!
        s.append(oval(sx + 99, 476, 74, 74, fill="white", sw=6.8))
        if idx == 0:
            kawaii_face(s, sx + 99, 472, eye_dx=30, eye_r=12, left_eye="happy", mouth="big_smile")
        else:
            kawaii_face(s, sx + 99, 472, eye_dx=30, eye_r=12, left_eye="sparkle", mouth="o")
        # Little dancing feet!
        kawaii_foot(s, sx + 64, 644, 28, 15, sw=5.8)
        kawaii_foot(s, sx + 134, 644, 28, 15, sw=5.8)
    return s


def draw_67_wireless_earbuds_charging_case():
    s = []
    kawaii_music_note(s, 102, 152, scale=1.1)
    kawaii_sparkle(s, 496, 146, 22)
    # Open flipped-up rounded lid behind earbuds!
    s.append(rrect(126, 114, 348, 178, 72, fill="white", sw=8.5))
    s.append(rrect(158, 142, 284, 122, 50, fill="white", sw=5.8))
    # Left & Right adorable wireless earbuds peeking out of the open case!
    for ex, dx_stem in ((222, -26), (378, 26)):
        s.append(rrect(ex + dx_stem - 16, 286, 32, 112, 14, fill="white", sw=6.5))
        s.append(oval(ex, 274, 48, 44, fill="white", sw=7.5))
        # Cute tiny sleeping/happy eyes on each earbud!
        kawaii_face(s, ex, 272, eye_dx=17, eye_r=7, left_eye="happy", mouth="smile", blush=False, mouth_dy=8)
    # Main plump lower pebble charging case body!
    s.append(rrect(120, 344, 360, 294, 86, fill="white", sw=8.5))
    # Tiny glowing charge LED dot near top rim
    s.append(oval(300, 386, 11, 11, fill="white", sw=4.5))
    # Big sweet smiling kawaii face on front of case!
    kawaii_face(s, 300, 494, eye_dx=64, eye_r=21, left_eye="sparkle", mouth="big_smile")
    # Cute stubby shoes
    kawaii_foot(s, 224, 666, 36, 18, sw=6.5)
    kawaii_foot(s, 376, 666, 36, 18, sw=6.5)
    return s


def draw_68_kawaii_vr_headset_goggles():
    s = []
    # Floating stars & tiny ringed planet around VR headset!
    kawaii_sparkle(s, 96, 166, 22)
    kawaii_sparkle(s, 504, 166, 22)
    s.append(oval(300, 146, 34, 34, fill="white", sw=6.0))
    s.append(arc(300, 146, 66, 18, -20, 220, sw=5.0))
    # Elastic overhead strap & side straps
    s.append(rrect(254, 218, 92, 108, 24, fill="white", sw=7.5))
    s.append(rrect(44, 368, 72, 106, 24, fill="white", sw=7.5))
    s.append(rrect(484, 368, 72, 106, 24, fill="white", sw=7.5))
    # Plump curved VR headset visor with classic nose cutout at bottom!
    s.append(smooth_poly([
        (98, 294), (300, 280), (502, 294),
        (518, 424), (492, 542),
        (366, 548), (300, 498), (234, 548),
        (108, 542), (82, 424),
    ], fill="white", sw=8.5))
    # Smooth inner glossy front visor faceplate
    s.append(smooth_poly([
        (134, 324), (300, 314), (466, 324),
        (478, 418), (456, 504),
        (366, 508), (300, 466), (234, 508),
        (144, 504), (122, 418),
    ], fill="white", sw=6.2))
    # Starry amazed kawaii eyes right on the VR visor!
    kawaii_face(s, 300, 404, eye_dx=78, eye_r=22, left_eye="star", mouth="big_smile", mouth_dy=24)
    # Cute little feet floating below!
    kawaii_foot(s, 214, 608, 36, 18, sw=6.5)
    kawaii_foot(s, 386, 608, 36, 18, sw=6.5)
    return s


def draw_69_smiling_flatbed_scanner_buddy():
    s = []
    kawaii_sparkle(s, 96, 152, 22)
    kawaii_sparkle(s, 504, 198, 22)
    # Open lifted scanner lid angled gracefully upward!
    s.append(poly([(104, 414), (186, 154), (508, 212), (464, 414)], fill="white", sw=8.5))
    # Fluffy white foam backing pad inside the lifted scanner lid
    s.append(poly([(144, 396), (206, 190), (476, 238), (438, 396)], fill="white", sw=5.8))
    # Glowing scan-light rays beaming down!
    s.append(line(246, 364, 216, 434, sw=4.8))
    s.append(line(316, 364, 316, 434, sw=4.8))
    s.append(line(386, 364, 416, 434, sw=4.8))
    # Flatbed glass scanner deck + chunky front housing
    s.append(poly([(86, 414), (514, 414), (542, 496), (58, 496)], fill="white", sw=8.0))
    s.append(rrect(58, 492, 484, 134, 28, fill="white", sw=8.5))
    # Scan & Copy round buttons on front-right!
    s.append(oval(464, 558, 18, 18, fill="white", sw=4.8))
    s.append(oval(412, 558, 18, 18, fill="white", sw=4.8))
    # Adorable smiling face on the lifted scanner lid!
    kawaii_face(s, 314, 294, eye_dx=54, eye_r=18, left_eye="sparkle", mouth="big_smile")
    # Cute little shoes under scanner
    kawaii_foot(s, 184, 654, 38, 18, sw=6.5)
    kawaii_foot(s, 416, 654, 38, 18, sw=6.5)
    return s


def draw_70_classroom_projector_pal():
    s = []
    # Cute heart projection beam shining out toward the top-right!
    s.append(poly([(392, 344), (546, 154), (546, 386), (402, 404)], fill="white", sw=5.5))
    kawaii_heart(s, 492, 268, 30, sw=5.2)
    kawaii_sparkle(s, 108, 174, 22)
    # Ceiling/desk mount top stem or cute handle
    s.append(rrect(214, 216, 86, 48, 16, fill="white", sw=7.0))
    # Main boxy classroom projector body
    s.append(rrect(64, 260, 388, 256, 36, fill="white", sw=8.5))
    # Big protruding glossy projector lens barrel on right side!
    s.append(rrect(396, 302, 66, 146, 20, fill="white", sw=7.5))
    s.append(oval(456, 375, 28, 66, fill="white", sw=7.0))
    # Top control keypad dots & cooling grille slots on left
    for vy in (322, 356, 390, 424):
        s.append(line(98, vy, 148, vy, sw=5.2))
    # Cute kawaii face on the side of the projector!
    kawaii_face(s, 276, 386, eye_dx=52, eye_r=19, left_eye="happy", mouth="big_smile")
    # Adjustable rubber feet underneath
    kawaii_foot(s, 156, 544, 36, 18, sw=6.5)
    kawaii_foot(s, 362, 544, 36, 18, sw=6.5)
    return s


# ===========================================================================
# 71–75: CUTE CABLES, WI-FI & GADGETS (PART 1 OF 2)
# ===========================================================================

def draw_71_smiling_wifi_router_buddy():
    s = []
    # Big happy Wi-Fi signal rainbow waves radiating cleanly from top!
    for r in (48, 90, 132):
        pts = [(300 + math.cos(math.radians(a)) * r, 232 + math.sin(math.radians(a)) * r * 0.78) for a in (220, 245, 270, 295, 320)]
        s.extend(open_curve(pts, sw=7.5))
    s.append(oval(300, 224, 15, 15, fill="white", sw=5.5))
    kawaii_sparkle(s, 96, 156, 22)
    kawaii_sparkle(s, 504, 156, 22)
    # 3 tall cute rabbit-ear router antennas!
    s.append(rrect(116, 204, 34, 216, 17, fill="white", sw=7.5))
    s.append(rrect(283, 256, 34, 164, 17, fill="white", sw=7.5))
    s.append(rrect(450, 204, 34, 216, 17, fill="white", sw=7.5))
    # Waving little arms behind router
    kawaii_arm(s, [(90, 496), (48, 454), (56, 396)], width=12, hand_r=16)
    kawaii_arm(s, [(510, 496), (552, 454), (544, 396)], width=12, hand_r=16)
    # Plump wide router box body!
    s.append(rrect(74, 404, 452, 198, 40, fill="white", sw=8.5))
    # Row of 5 cute glowing LED indicator circles along bottom!
    for lx in (154, 226, 300, 374, 446):
        s.append(oval(lx, 560, 12, 12, fill="white", sw=4.5))
    # Big happy face on router front!
    kawaii_face(s, 300, 476, eye_dx=68, eye_r=20, left_eye="sparkle", mouth="big_smile")
    # Cute little router feet
    kawaii_foot(s, 184, 632, 36, 18, sw=6.5)
    kawaii_foot(s, 416, 632, 36, 18, sw=6.5)
    return s


def draw_72_curvy_usbc_cable_snake_pal():
    s = []
    kawaii_sparkle(s, 102, 142, 22)
    kawaii_heart(s, 494, 164, 26)
    # Long playful S-curved USB-C cord looping happily across the page!
    s.append(ribbon([
        (300, 396), (300, 488), (192, 526), (134, 608),
        (216, 686), (384, 686), (476, 606), (424, 514),
    ], [22, 22, 20, 20, 20, 20, 20, 18], fill="white", sw=7.5))
    # Tiny tail USB-C tip on far right end of cord
    s.append(rrect(396, 468, 56, 54, 14, fill="white", sw=6.5))
    # Hero big cute smiling USB-C connector head up top!
    # Shiny oval reversible metal USB-C tip
    s.append(rrect(236, 114, 128, 102, 24, fill="white", sw=8.0))
    s.append(rrect(264, 144, 72, 26, 12, fill="white", sw=5.5))
    # Strain-relief ribbed neck collar
    s.append(rrect(248, 382, 104, 56, 14, fill="white", sw=7.0))
    s.append(line(254, 404, 346, 404, sw=4.8))
    s.append(line(254, 422, 346, 422, sw=4.8))
    # Waving arms behind USB-C head
    kawaii_arm(s, [(196, 304), (132, 268), (118, 210)], width=13, hand_r=17)
    kawaii_arm(s, [(404, 304), (468, 268), (482, 210)], width=13, hand_r=17)
    # Chunky rounded USB-C plug head housing
    s.append(rrect(190, 206, 220, 190, 38, fill="white", sw=8.5))
    kawaii_face(s, 300, 296, eye_dx=48, eye_r=18, left_eye="sparkle", mouth="cat")
    return s


def draw_73_happy_surge_power_strip_family():
    s = []
    kawaii_sparkle(s, 96, 134, 22)
    kawaii_sparkle(s, 504, 134, 22)
    # Curly cord tail looping out bottom!
    s.extend(open_curve([(300, 628), (300, 686), (392, 706), (464, 654), (496, 586)], sw=7.2))
    # Tall chunky vertical surge-protector power strip body!
    s.append(rrect(152, 112, 296, 524, 40, fill="white", sw=8.5))
    # Top glowing rocker power switch button
    s.append(rrect(242, 144, 116, 56, 14, fill="white", sw=6.2))
    s.append(line(300, 156, 300, 188, sw=5.0))
    # 3 adorable smiling wall-outlet socket faces stacked down the power strip!
    for idx, oy in enumerate((276, 408, 540)):
        s.append(rrect(194, oy - 50, 212, 102, 26, fill="white", sw=6.2))
        # Outlet prongs look like cute expressive eyes & round smiling mouth!
        s.append(rrect(244, oy - 28, 18, 34, 7, fill="#111111", sw=0))
        s.append(rrect(338, oy - 28, 18, 34, 7, fill="#111111", sw=0))
        s.append(oval(222, oy + 14, 14, 8, fill="white", sw=3.2))
        s.append(oval(378, oy + 14, 14, 8, fill="white", sw=3.2))
        if idx == 1:
            s.append(arc(300, oy + 14, 24, 18, 15, 150, sw=5.0))
        else:
            s.append(oval(300, oy + 20, 16, 15, fill="white", sw=4.8))
    return s


def draw_74_smiling_hdmi_plug_pal():
    s = []
    kawaii_sparkle(s, 108, 148, 22)
    kawaii_sparkle(s, 492, 148, 22)
    # Playful cable loop curling out bottom!
    s.append(rrect(256, 526, 88, 66, 14, fill="white", sw=7.0))
    s.extend(open_curve([(300, 592), (300, 668), (206, 696), (138, 636)], sw=7.5))
    # Waving stubby arms tucked behind HDMI plug body
    kawaii_arm(s, [(168, 396), (102, 356), (86, 292)], width=14, hand_r=18)
    kawaii_arm(s, [(432, 396), (498, 356), (514, 292)], width=14, hand_r=18)
    # Iconic wide trapezoidal metal HDMI connector tip at top!
    s.append(poly([
        (206, 128), (394, 128), (416, 186), (394, 244), (206, 244), (184, 186),
    ], fill="white", sw=8.2))
    # Gold interior slot strip
    s.append(rrect(226, 166, 148, 36, 10, fill="white", sw=5.5))
    # Chunky ergonomic molded HDMI plug head!
    s.append(rrect(158, 238, 284, 298, 42, fill="white", sw=8.5))
    # Tactile grip ridges on sides of HDMI plug
    for gy in (446, 474, 502):
        s.append(line(206, gy, 394, gy, sw=4.8))
    # Super cheerful winking kawaii face!
    kawaii_face(s, 300, 344, eye_dx=58, eye_r=20, left_eye="sparkle", right_eye="happy", mouth="big_smile")
    return s


def draw_75_pocket_power_bank_buddy():
    s = []
    kawaii_sparkle(s, 96, 146, 22)
    kawaii_sparkle(s, 504, 146, 22)
    # Cute waving arms behind battery brick
    kawaii_arm(s, [(154, 412), (88, 372), (76, 308)], width=14, hand_r=18)
    kawaii_arm(s, [(446, 412), (512, 372), (524, 308)], width=14, hand_r=18)
    # Cute little shoes
    kawaii_foot(s, 224, 654, 36, 18, sw=6.5)
    kawaii_foot(s, 376, 654, 36, 18, sw=6.5)
    # Main plump rounded portable power bank body!
    s.append(rrect(146, 164, 308, 464, 48, fill="white", sw=8.5))
    # Top USB-A & USB-C charging ports peeking on roof!
    s.append(rrect(198, 134, 72, 34, 8, fill="white", sw=6.5))
    s.append(rrect(334, 134, 68, 34, 12, fill="white", sw=6.5))
    # Cute lightning-bolt energy emblem at top!
    s.append(poly([
        (306, 204), (274, 272), (304, 272), (288, 330), (344, 254), (312, 254), (332, 204),
    ], fill="white", sw=5.8))
    # 4 cute charge-indicator hearts along bottom!
    for hx in (204, 268, 332, 396):
        kawaii_heart(s, hx, 558, 18, sw=4.5)
    # Super happy smiling face in the middle!
    kawaii_face(s, 300, 424, eye_dx=60, eye_r=20, left_eye="sparkle", mouth="big_smile")
    return s


PART_2A_ITEMS = [
    ("Smiling PC Tower Buddy", "Cute Desktop Towers & Cases", draw_51_smiling_pc_tower_buddy),
    ("Glass Gaming PC Case Pal", "Cute Desktop Towers & Cases", draw_52_glass_gaming_pc_case_pal),
    ("All-in-One Cozy Desktop", "Cute Desktop Towers & Cases", draw_53_all_in_one_cozy_desktop),
    ("Mini Cube PC Box Buddy", "Cute Desktop Towers & Cases", draw_54_mini_cube_pc_box_buddy),
    ("Tall Server Rack Tower Pal", "Cute Desktop Towers & Cases", draw_55_tall_server_rack_tower_pal),
    ("Tiny Single-Board Mini PC", "Cute Desktop Towers & Cases", draw_56_tiny_single_board_mini_pc),
    ("Retro Beige Desktop PC", "Cute Desktop Towers & Cases", draw_57_retro_beige_desktop_pc_stack),
    ("Rainbow LED Cat PC Tower", "Cute Desktop Towers & Cases", draw_58_rainbow_led_cat_tower_buddy),
    ("Carry-Handle Mini LAN PC", "Cute Desktop Towers & Cases", draw_59_carry_handle_mini_lan_pc),
    ("Workstation Twin-Fan Tower", "Cute Desktop Towers & Cases", draw_60_workstation_twin_fan_tower),
    ("Cat-Ear Kawaii Headphones", "Cute Audio, Webcams & Printers", draw_61_cat_ear_kawaii_headphones),
    ("Smiling Studio Podcast Mic", "Cute Audio, Webcams & Printers", draw_62_smiling_studio_podcast_mic),
    ("Clip-On Webcam Buddy", "Cute Audio, Webcams & Printers", draw_63_clip_on_webcam_buddy),
    ("Happy Printer Printing a Heart", "Cute Audio, Webcams & Printers", draw_64_happy_printer_printing_heart),
    ("Cute 3D Printer Buddy", "Cute Audio, Webcams & Printers", draw_65_cute_3d_printer_buddy),
    ("Twin Desk Speaker Besties", "Cute Audio, Webcams & Printers", draw_66_twin_desk_speaker_besties),
    ("Wireless Earbuds Case Pal", "Cute Audio, Webcams & Printers", draw_67_wireless_earbuds_charging_case),
    ("Kawaii VR Headset Goggles", "Cute Audio, Webcams & Printers", draw_68_kawaii_vr_headset_goggles),
    ("Smiling Flatbed Scanner Buddy", "Cute Audio, Webcams & Printers", draw_69_smiling_flatbed_scanner_buddy),
    ("Classroom Projector Pal", "Cute Audio, Webcams & Printers", draw_70_classroom_projector_pal),
    ("Smiling Wi-Fi Router Buddy", "Cute Cables, Wi-Fi & Gadgets", draw_71_smiling_wifi_router_buddy),
    ("Curvy USB-C Cable Snake Pal", "Cute Cables, Wi-Fi & Gadgets", draw_72_curvy_usbc_cable_snake_pal),
    ("Happy Power Strip Family", "Cute Cables, Wi-Fi & Gadgets", draw_73_happy_surge_power_strip_family),
    ("Smiling HDMI Plug Pal", "Cute Cables, Wi-Fi & Gadgets", draw_74_smiling_hdmi_plug_pal),
    ("Pocket Power Bank Buddy", "Cute Cables, Wi-Fi & Gadgets", draw_75_pocket_power_bank_buddy),
]
