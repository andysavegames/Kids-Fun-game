#!/usr/bin/env python3
"""
Color Fill Bundle 21: Cute Computers & Tech Buddies (Normal Level — Part 2B, Drawings 76–100).

Covers:
  - 76–80: Cute Cables, Wi-Fi & Gadgets (Part 2)
  - 81–90: Cute Coding & Pixel Friends
  - 91–100: Cute Desk & Classroom Tech (ending with #100 Golden Coding Champion PC!)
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
# 76–80: CUTE CABLES, WI-FI & GADGETS (PART 2 OF 2)
# ===========================================================================

def draw_76_kawaii_game_controller_buddy():
    s = []
    kawaii_sparkle(s, 96, 174, 22)
    kawaii_sparkle(s, 504, 174, 22)
    kawaii_heart(s, 300, 148, 28)
    # Shoulder bumper buttons (L1 / R1) peeking on top!
    s.append(rrect(112, 246, 114, 46, 20, fill="white", sw=7.5))
    s.append(rrect(374, 246, 114, 46, 20, fill="white", sw=7.5))
    # Plump ergonomic twin-grip gamepad silhouette!
    s.append(smooth_poly([
        (134, 268), (300, 260), (466, 268),
        (534, 344), (546, 488), (506, 588), (434, 594),
        (376, 496), (300, 488), (224, 496),
        (166, 594), (94, 588), (54, 488), (66, 344),
    ], fill="white", sw=8.5))
    # Classic left D-Pad cross!
    s.append(rrect(144, 326, 34, 98, 8, fill="white", sw=5.5))
    s.append(rrect(112, 358, 98, 34, 8, fill="white", sw=5.5))
    # 4 cute round A/B/X/Y action buttons on right!
    for bx, by in ((438, 336), (438, 412), (400, 374), (476, 374)):
        s.append(oval(bx, by, 18, 18, fill="white", sw=5.0))
    # Twin thumbstick circles below
    s.append(oval(216, 456, 30, 30, fill="white", sw=5.8))
    s.append(oval(384, 456, 30, 30, fill="white", sw=5.8))
    # Super joyful starry gamer face in center!
    kawaii_face(s, 300, 356, eye_dx=46, eye_r=17, left_eye="star", mouth="big_smile")
    return s


def draw_77_smiling_smartwatch_tech_pal():
    s = []
    kawaii_sparkle(s, 96, 166, 22)
    kawaii_heart(s, 496, 184, 26)
    # Upper & lower watchband silicone straps with cute buckle holes!
    s.append(rrect(212, 82, 176, 176, 28, fill="white", sw=8.0))
    s.append(rrect(212, 542, 176, 176, 28, fill="white", sw=8.0))
    for hy in (128, 168, 632, 672):
        s.append(oval(300, hy, 12, 12, fill="white", sw=4.5))
    # Digital crown dial & side button on right bezel!
    s.append(rrect(448, 322, 36, 74, 12, fill="white", sw=6.8))
    s.append(rrect(450, 424, 24, 58, 10, fill="white", sw=6.0))
    # Cute waving arms behind watch case
    kawaii_arm(s, [(154, 412), (92, 372), (76, 310)], width=13, hand_r=17)
    kawaii_arm(s, [(446, 412), (512, 372), (528, 310)], width=13, hand_r=17)
    # Chunky rounded square smartwatch casing & glossy screen!
    s.append(rrect(144, 232, 312, 336, 62, fill="white", sw=8.5))
    s.append(rrect(178, 266, 244, 268, 42, fill="white", sw=6.5))
    # Cute fitness heart icon & activity arc at top of watch face
    kawaii_heart(s, 300, 316, 22, sw=4.5)
    # Sweet kawaii face on watch screen!
    kawaii_face(s, 300, 422, eye_dx=52, eye_r=19, left_eye="sparkle", mouth="big_smile")
    return s


def draw_78_cute_ethernet_plug_pal():
    s = []
    kawaii_sparkle(s, 96, 146, 22)
    kawaii_sparkle(s, 504, 146, 22)
    # Curvy network cable trailing out bottom!
    s.append(rrect(254, 526, 92, 72, 16, fill="white", sw=7.0))
    s.extend(open_curve([(300, 598), (300, 674), (398, 696), (476, 636)], sw=7.8))
    # Waving cute arms tucked behind plug
    kawaii_arm(s, [(174, 412), (108, 372), (92, 310)], width=14, hand_r=18)
    kawaii_arm(s, [(426, 412), (492, 372), (508, 310)], width=14, hand_r=18)
    # Iconic clear-plastic RJ45 Ethernet click-tab clip on top!
    s.append(rrect(246, 96, 108, 66, 12, fill="white", sw=7.5))
    # Upper narrow RJ45 crystal plug tip with 8 gold pins!
    s.append(rrect(198, 152, 204, 148, 20, fill="white", sw=8.2))
    for px in range(222, 384, 22):
        s.append(line(px, 164, px, 232, sw=4.8))
    # Main chunky Ethernet plug grip boot!
    s.append(rrect(164, 286, 272, 248, 36, fill="white", sw=8.5))
    # Adorable beaming face on Ethernet boot!
    kawaii_face(s, 300, 404, eye_dx=56, eye_r=20, left_eye="happy", mouth="big_smile")
    return s


def draw_79_happy_bluetooth_dongle_buddy():
    s = []
    # Musical & wireless waves radiating cheerfully around Bluetooth buddy!
    kawaii_music_note(s, 96, 186, scale=1.15)
    kawaii_music_note(s, 488, 186, scale=1.15)
    for r in (46, 82):
        pts = [(300 + math.cos(math.radians(a)) * r, 198 + math.sin(math.radians(a)) * r * 0.74) for a in (220, 245, 270, 295, 320)]
        s.extend(open_curve(pts, sw=6.0))
    # Cute waving arms & boots
    kawaii_arm(s, [(178, 434), (112, 396), (96, 332)], width=13, hand_r=17)
    kawaii_arm(s, [(422, 434), (488, 396), (504, 332)], width=13, hand_r=17)
    kawaii_foot(s, 236, 654, 34, 17, sw=6.2)
    kawaii_foot(s, 364, 654, 34, 17, sw=6.2)
    # Metal USB plug connector sticking out the bottom!
    s.append(rrect(236, 524, 128, 108, 12, fill="white", sw=7.8))
    s.append(rrect(258, 554, 30, 34, 5, fill="white", sw=5.0))
    s.append(rrect(312, 554, 30, 34, 5, fill="white", sw=5.0))
    # Plump oval-pill Bluetooth nano-dongle head!
    s.append(rrect(172, 232, 256, 304, 72, fill="white", sw=8.5))
    # Classic Bluetooth rune badge at top!
    s.append(line(300, 260, 300, 344, sw=5.8))
    s.append(poly([(300, 260), (334, 286), (300, 302), (334, 320), (300, 344)], fill="none", sw=5.5))
    s.append(line(272, 280, 300, 302, sw=5.5))
    s.append(line(272, 324, 300, 302, sw=5.5))
    # Cute kawaii smiling face on lower half!
    kawaii_face(s, 300, 424, eye_dx=50, eye_r=18, left_eye="sparkle", mouth="cat")
    return s


def draw_80_handheld_barcode_scanner_pal():
    s = []
    # Cute barcode stripes on far right being scanned by a heart laser beam!
    s.append(rrect(448, 224, 102, 168, 14, fill="white", sw=6.5))
    for bx in (468, 484, 502, 514, 530):
        s.append(line(bx, 248, bx, 366, sw=4.8))
    # Zigzag laser ray beaming from scanner head to barcode!
    s.append(line(348, 288, 444, 268, sw=4.8))
    s.append(line(348, 314, 444, 314, sw=4.8))
    s.append(line(348, 340, 444, 358, sw=4.8))
    kawaii_heart(s, 396, 226, 22, sw=4.8)
    kawaii_sparkle(s, 112, 146, 22)
    # Curvy desk cord trailing from bottom of scanner handle
    s.extend(open_curve([(226, 636), (254, 694), (366, 694), (426, 636)], sw=7.0))
    # Ergonomic curved barcode scanner pistol/handle body!
    s.append(smooth_poly([
        (92, 212), (242, 184), (356, 212), (366, 366),
        (264, 386), (254, 628), (168, 636), (144, 412), (82, 356),
    ], fill="white", sw=8.5))
    # Cute trigger button tucked under scanner chin
    s.append(rrect(256, 396, 34, 64, 12, fill="white", sw=6.0))
    # Glowing front laser window bezel
    s.append(rrect(322, 228, 38, 126, 12, fill="white", sw=6.0))
    # Adorable cheerful kawaii face on the scanner head!
    kawaii_face(s, 206, 288, eye_dx=46, eye_r=17, left_eye="sparkle", right_eye="happy", mouth="big_smile")
    return s


# ===========================================================================
# 81–90: CUTE CODING & PIXEL FRIENDS
# ===========================================================================

def draw_81_happy_code_window_buddy():
    s = []
    kawaii_sparkle(s, 88, 142, 22)
    kawaii_sparkle(s, 512, 142, 22)
    # Waving arms behind browser/code window
    kawaii_arm(s, [(90, 424), (46, 380), (54, 320)], width=13, hand_r=16)
    kawaii_arm(s, [(510, 424), (554, 380), (546, 320)], width=13, hand_r=16)
    # Main rounded desktop app / code editor window!
    s.append(rrect(82, 186, 436, 404, 34, fill="white", sw=8.5))
    # Title bar header divider & 3 cute traffic-light window dots!
    s.append(line(84, 258, 516, 258, sw=6.5))
    for dx in (128, 168, 208):
        s.append(oval(dx, 222, 13, 13, fill="white", sw=4.8))
    # Cute code lines at top & bottom of window
    s.append(rrect(122, 290, 148, 22, 8, fill="white", sw=4.5))
    s.append(rrect(288, 290, 96, 22, 8, fill="white", sw=4.5))
    s.append(rrect(122, 526, 112, 22, 8, fill="white", sw=4.5))
    s.append(rrect(252, 526, 196, 22, 8, fill="white", sw=4.5))
    # Big happy face framed by coding angle brackets < > !
    s.append(line(174, 382, 134, 418, sw=7.0))
    s.append(line(134, 418, 174, 454, sw=7.0))
    s.append(line(426, 382, 466, 418, sw=7.0))
    s.append(line(466, 418, 426, 454, sw=7.0))
    kawaii_face(s, 300, 412, eye_dx=54, eye_r=20, left_eye="sparkle", mouth="big_smile")
    # Cute shoes
    kawaii_foot(s, 214, 622, 36, 18, sw=6.5)
    kawaii_foot(s, 386, 622, 36, 18, sw=6.5)
    return s


def draw_82_cute_computer_bug_ladybug():
    s = []
    # Adorable "computer bug" — cute spotted cartoon ladybug with pixel antenna hearts!
    kawaii_heart(s, 300, 108, 26)
    kawaii_sparkle(s, 96, 152, 22)
    kawaii_sparkle(s, 504, 152, 22)
    # 6 cute stubby little bug legs sticking out sides
    for ly in (386, 466, 546):
        s.append(ribbon([(144, ly), (78, ly - 18)], [11, 9], fill="white", sw=6.0))
        s.append(oval(74, ly - 20, 14, 14, fill="white", sw=5.5))
        s.append(ribbon([(456, ly), (522, ly - 18)], [11, 9], fill="white", sw=6.0))
        s.append(oval(526, ly - 20, 14, 14, fill="white", sw=5.5))
    # Cute antennae curving up with glowing round tips!
    s.extend(open_curve([(248, 224), (212, 156), (176, 146)], sw=6.5))
    s.append(oval(170, 146, 18, 18, fill="white", sw=5.8))
    s.extend(open_curve([(352, 224), (388, 156), (424, 146)], sw=6.5))
    s.append(oval(430, 146, 18, 18, fill="white", sw=5.8))
    # Plump round ladybug shell body with split wing seam!
    s.append(oval(300, 466, 186, 188, fill="white", sw=8.5))
    s.append(line(300, 326, 300, 652, sw=6.8))
    # Cute big tappable polka-dot spots (and little pixel squares!) on shell wings!
    for sx, sy, sr in ((206, 412, 34), (394, 412, 34), (192, 524, 28), (408, 524, 28), (244, 588, 22), (356, 588, 22)):
        s.append(oval(sx, sy, sr, sr, fill="white", sw=5.8))
    # Cute smiling ladybug head dome on top!
    s.append(oval(300, 286, 118, 92, fill="white", sw=8.5))
    kawaii_face(s, 300, 276, eye_dx=46, eye_r=17, left_eye="sparkle", mouth="cat")
    return s


def draw_83_smiling_mouse_cursor_arrow():
    s = []
    # Giant plump classic pointer arrow buddy with waving arms & sneakers!
    kawaii_sparkle(s, 98, 134, 24)
    kawaii_sparkle(s, 486, 212, 22)
    kawaii_heart(s, 468, 496, 26)
    # Waving little arms tucked behind arrow
    kawaii_arm(s, [(164, 396), (96, 366), (76, 304)], width=13, hand_r=17)
    kawaii_arm(s, [(396, 376), (464, 344), (484, 286)], width=13, hand_r=17)
    # Cute shoes under arrow tail!
    kawaii_foot(s, 294, 686, 36, 18, sw=6.5)
    kawaii_foot(s, 418, 668, 36, 18, sw=6.5)
    # Giant chunky classic computer cursor arrow silhouette!
    s.append(poly([
        (164, 114), (484, 414), (344, 434), (416, 598),
        (328, 636), (256, 472), (164, 566),
    ], fill="white", sw=8.5))
    # Adorable beaming kawaii face right inside the big arrow!
    kawaii_face(s, 258, 354, eye_dx=44, eye_r=17, left_eye="sparkle", mouth="big_smile")
    return s


def draw_84_cozy_hourglass_loading_pal():
    s = []
    kawaii_sparkle(s, 102, 166, 22)
    kawaii_sparkle(s, 498, 166, 22)
    # Cute waving arms behind hourglass frame
    kawaii_arm(s, [(176, 396), (108, 366), (92, 304)], width=13, hand_r=17)
    kawaii_arm(s, [(424, 396), (492, 366), (508, 304)], width=13, hand_r=17)
    # Curved glass hourglass bulb (pinched waist in center!)
    s.append(smooth_poly([
        (158, 174), (442, 174), (434, 296), (344, 396),
        (434, 496), (442, 616), (158, 616), (166, 496),
        (256, 396), (166, 296),
    ], fill="white", sw=8.5))
    # Top & bottom chunky wooden/rounded hourglass caps!
    s.append(rrect(124, 126, 352, 52, 22, fill="white", sw=8.5))
    s.append(rrect(124, 612, 352, 52, 22, fill="white", sw=8.5))
    # Cute sand mounds inside top & bottom glass bulbs!
    s.append(smooth_poly([(188, 256), (300, 266), (412, 256), (316, 372), (284, 372)], fill="white", sw=5.5))
    s.append(smooth_poly([(184, 608), (222, 524), (300, 496), (378, 524), (416, 608)], fill="white", sw=5.5))
    # Falling sparkly sand droplets in waist!
    s.append(oval(300, 418, 7, 10, fill="white", sw=3.8))
    s.append(oval(300, 452, 7, 10, fill="white", sw=3.8))
    # Sweet cheerful face on upper glass bulb!
    kawaii_face(s, 300, 286, eye_dx=48, eye_r=16, left_eye="happy", mouth="smile")
    # Little boots
    kawaii_foot(s, 222, 692, 36, 18, sw=6.5)
    kawaii_foot(s, 378, 692, 36, 18, sw=6.5)
    return s


def draw_85_rainbow_wifi_signal_buddy():
    s = []
    kawaii_sparkle(s, 96, 152, 22)
    kawaii_sparkle(s, 504, 152, 22)
    kawaii_heart(s, 300, 114, 24)
    # Giant chunky 3-band Wi-Fi fan arcs (closed flood-fillable ribbons!)
    for r_out, r_in, half_deg in ((348, 286, 48), (250, 190, 46), (154, 98, 44)):
        outer = []
        inner = []
        for k in range(17):
            a = math.radians(-90 - half_deg + k * (2 * half_deg / 16.0))
            outer.append((300 + math.cos(a) * r_out, 536 + math.sin(a) * r_out))
            inner.append((300 + math.cos(a) * r_in, 536 + math.sin(a) * r_in))
        s.append(poly(outer + list(reversed(inner)), fill="white", sw=8.0))
    # Cute waving arms behind the plump bottom Wi-Fi hub circle!
    kawaii_arm(s, [(232, 548), (156, 514), (138, 454)], width=13, hand_r=17)
    kawaii_arm(s, [(368, 548), (444, 514), (462, 454)], width=13, hand_r=17)
    # Big adorable smiling Wi-Fi base dot!
    s.append(oval(300, 548, 86, 86, fill="white", sw=8.5))
    kawaii_face(s, 300, 544, eye_dx=34, eye_r=13, left_eye="sparkle", mouth="big_smile")
    # Cute sneakers!
    kawaii_foot(s, 242, 658, 34, 17, sw=6.2)
    kawaii_foot(s, 358, 658, 34, 17, sw=6.2)
    return s


def draw_86_detective_search_magnifier_pal():
    s = []
    kawaii_sparkle(s, 96, 152, 22)
    kawaii_sparkle(s, 504, 174, 22)
    # Chunky angled magnifying glass handle!
    s.append(poly([
        (366, 444), (416, 404), (528, 558), (468, 608),
    ], fill="white", sw=8.5))
    s.append(rot_oval(498, 584, 38, 20, -38, fill="white", sw=7.0))
    # Cute waving arms tucked behind lens rim
    kawaii_arm(s, [(118, 344), (62, 308), (54, 246)], width=13, hand_r=16)
    # Giant circular search magnifying glass frame & clear lens!
    s.append(oval(266, 336, 176, 176, fill="white", sw=8.5))
    s.append(oval(266, 336, 134, 134, fill="white", sw=6.8))
    # Cute detective deerstalker hat perched jauntily on top of magnifier!
    s.append(smooth_poly([
        (164, 198), (204, 128), (328, 128), (368, 198),
    ], fill="white", sw=7.5))
    s.append(oval(266, 198, 124, 22, fill="white", sw=7.0))
    s.append(oval(266, 122, 16, 16, fill="white", sw=5.5))
    # Glossy lens gleam arc
    s.append(arc(266, 336, 108, 108, 200, 45, sw=4.8))
    # Adorable curious kawaii face inside lens!
    kawaii_face(s, 266, 342, eye_dx=50, eye_r=19, left_eye="sparkle", mouth="smile")
    return s


def draw_87_guardian_padlock_security_pal():
    s = []
    kawaii_sparkle(s, 96, 152, 22)
    kawaii_sparkle(s, 504, 152, 22)
    # Thick arched metal padlock shackle loop on top!
    outer = []
    inner = []
    for k in range(19):
        a = math.radians(180 + k * 10.0)
        outer.append((300 + math.cos(a) * 144, 314 + math.sin(a) * 184))
        inner.append((300 + math.cos(a) * 86, 314 + math.sin(a) * 126))
    s.append(poly(outer + list(reversed(inner)), fill="white", sw=8.5))
    # Waving guardian arms behind padlock body
    kawaii_arm(s, [(126, 464), (66, 424), (56, 360)], width=13, hand_r=17)
    kawaii_arm(s, [(474, 464), (534, 424), (544, 360)], width=13, hand_r=17)
    # Cute standing boots
    kawaii_foot(s, 218, 654, 38, 19, sw=6.5)
    kawaii_foot(s, 382, 654, 38, 19, sw=6.5)
    # Plump rounded cybersecurity padlock body!
    s.append(rrect(114, 304, 372, 326, 56, fill="white", sw=8.5))
    # Decorative heart keyhole emblem at bottom center!
    kawaii_heart(s, 300, 548, 28, sw=5.5)
    # Proud cheerful security guardian face!
    kawaii_face(s, 300, 424, eye_dx=68, eye_r=22, left_eye="sparkle", mouth="big_smile")
    return s


def draw_88_super_charged_battery_buddy():
    s = []
    kawaii_sparkle(s, 98, 146, 22)
    kawaii_sparkle(s, 502, 146, 22)
    # Cute waving arms behind battery
    kawaii_arm(s, [(164, 424), (98, 382), (82, 318)], width=14, hand_r=18)
    kawaii_arm(s, [(436, 424), (502, 382), (518, 318)], width=14, hand_r=18)
    # Cute bouncy sneakers
    kawaii_foot(s, 224, 672, 38, 19, sw=6.5)
    kawaii_foot(s, 376, 672, 38, 19, sw=6.5)
    # Positive battery terminal cap on top!
    s.append(rrect(236, 114, 128, 56, 16, fill="white", sw=8.0))
    # Tall plump vertical battery body!
    s.append(rrect(158, 164, 284, 478, 44, fill="white", sw=8.5))
    # 3 big tappable energy charge bars stacked inside!
    s.append(rrect(194, 200, 212, 76, 16, fill="white", sw=5.8))
    s.append(rrect(194, 526, 212, 76, 16, fill="white", sw=5.8))
    # Big glowing lightning bolt + happy energetic face in the middle!
    s.append(rrect(194, 294, 212, 214, 20, fill="white", sw=6.0))
    kawaii_face(s, 300, 396, eye_dx=52, eye_r=19, left_eye="star", mouth="big_smile")
    # Cute lightning icon on top bar
    s.append(poly([(304, 212), (284, 240), (302, 240), (294, 266), (324, 234), (306, 234), (316, 212)], fill="white", sw=4.0))
    return s


def draw_89_happy_music_app_note_buddy():
    s = []
    kawaii_sparkle(s, 96, 146, 22)
    kawaii_sparkle(s, 504, 146, 22)
    kawaii_music_note(s, 494, 256, scale=1.05)
    # Waving arms tucked behind rounded app icon tile!
    kawaii_arm(s, [(112, 412), (62, 372), (56, 310)], width=13, hand_r=17)
    kawaii_arm(s, [(488, 412), (538, 372), (544, 310)], width=13, hand_r=17)
    # Cute dancing shoes
    kawaii_foot(s, 216, 636, 36, 18, sw=6.5)
    kawaii_foot(s, 384, 636, 36, 18, sw=6.5)
    # Rounded squircle desktop/tablet app icon tile!
    s.append(rrect(108, 198, 384, 404, 86, fill="white", sw=8.5))
    # Big bold beamed eighth-note symbol inside the app icon!
    s.append(poly([(228, 274), (398, 248), (398, 302), (228, 328)], fill="white", sw=7.0))
    s.append(rect(228, 308, 26, 152, fill="white", sw=6.5))
    s.append(rect(372, 284, 26, 152, fill="white", sw=6.5))
    s.append(rot_oval(212, 466, 46, 34, -18, fill="white", sw=7.5))
    s.append(rot_oval(356, 442, 46, 34, -18, fill="white", sw=7.5))
    # Cute singing face right on the lower app space / beamed notes!
    kawaii_face(s, 300, 534, eye_dx=54, eye_r=17, left_eye="happy", mouth="o")
    return s


def draw_90_kawaii_paint_palette_and_brush():
    s = []
    kawaii_sparkle(s, 98, 146, 22)
    kawaii_heart(s, 496, 166, 26)
    # Giant curved artist's paint palette (digital art app icon!)
    s.append(smooth_poly([
        (296, 174), (434, 194), (514, 304), (506, 444),
        (434, 524), (344, 514), (326, 578), (224, 594),
        (114, 534), (74, 412), (96, 276), (186, 192),
    ], fill="white", sw=8.5))
    # Thumb hole oval in lower-left of palette
    s.append(oval(184, 496, 38, 30, fill="white", sw=6.5))
    # 5 big tappable colorful paint blobs arching around the top!
    for px, py in ((152, 336), (206, 254), (298, 226), (392, 254), (446, 336)):
        s.append(oval(px, py, 32, 30, fill="white", sw=5.8))
    # Cute smiling face in the center of the palette!
    kawaii_face(s, 300, 396, eye_dx=58, eye_r=20, left_eye="sparkle", mouth="tongue")
    # Cute smiling paintbrush crossing happily below-right!
    s.append(poly([(288, 636), (484, 534), (504, 566), (308, 668)], fill="white", sw=7.0))
    s.append(smooth_poly([(288, 636), (308, 668), (242, 686), (226, 658), (254, 626)], fill="white", sw=6.8))
    return s


# ===========================================================================
# 91–100: CUTE DESK & CLASSROOM TECH
# ===========================================================================

def draw_91_cozy_desk_lamp_and_mini_laptop():
    s = []
    # Friendly curved Pixar-style desk lamp shining warm light onto a tiny smiling mini laptop!
    kawaii_sparkle(s, 114, 134, 22)
    kawaii_heart(s, 344, 166, 24)
    # Warm dotted light beam rays from lamp shade toward mini laptop!
    s.append(line(268, 334, 346, 444, sw=4.5))
    s.append(line(298, 314, 412, 412, sw=4.5))
    # Lamp weighted dome base & hinged articulated neck arm
    s.append(smooth_poly([(86, 616), (114, 558), (244, 558), (272, 616)], fill="white", sw=8.0))
    s.append(rrect(76, 612, 206, 28, 12, fill="white", sw=7.5))
    s.append(ribbon([(174, 558), (112, 384), (218, 232)], [16, 15, 14], fill="white", sw=7.5))
    s.append(oval(112, 384, 22, 22, fill="white", sw=6.2))
    # Bell-shaped smiling lamp head!
    s.append(smooth_poly([
        (182, 224), (242, 168), (344, 256), (264, 356), (178, 284),
    ], fill="white", sw=8.5))
    s.append(oval(298, 304, 24, 24, fill="white", sw=5.8))
    kawaii_face(s, 238, 252, eye_dx=26, eye_r=10, left_eye="happy", mouth="smile", blush=False, mouth_dy=12)
    # Tiny adorable happy mini-laptop sitting under the cozy lamp light!
    s.append(rrect(334, 444, 196, 134, 18, fill="white", sw=7.5))
    s.append(rrect(352, 462, 160, 98, 10, fill="white", sw=5.5))
    s.append(poly([(334, 578), (530, 578), (552, 634), (312, 634)], fill="white", sw=7.5))
    kawaii_face(s, 432, 510, eye_dx=32, eye_r=12, left_eye="sparkle", mouth="big_smile")
    return s


def draw_92_rolling_swivel_chair_buddy():
    s = []
    kawaii_sparkle(s, 102, 146, 22)
    kawaii_sparkle(s, 498, 146, 22)
    # 5-star rolling swivel chair wheelbase & cute round casters!
    s.append(rect(276, 504, 48, 114, fill="white", sw=7.5))
    s.append(poly([(276, 594), (124, 646), (138, 672), (300, 624), (462, 672), (476, 646), (324, 594)], fill="white", sw=7.5))
    for wx in (144, 300, 456):
        s.append(oval(wx, 684, 24, 24, fill="white", sw=6.2))
    # Cushioned armrests on left & right!
    s.append(rrect(92, 356, 48, 152, 20, fill="white", sw=7.5))
    s.append(rrect(460, 356, 48, 152, 20, fill="white", sw=7.5))
    # Tall plump cushioned gaming/computer chair backrest!
    s.append(rrect(152, 118, 296, 344, 64, fill="white", sw=8.5))
    # Cute neck headrest pillow strapped near top!
    s.append(rrect(206, 156, 188, 72, 32, fill="white", sw=6.2))
    # Plump horizontal seat cushion!
    s.append(rrect(126, 444, 348, 78, 32, fill="white", sw=8.5))
    # Super happy smiling face right on the cozy backrest!
    kawaii_face(s, 300, 336, eye_dx=60, eye_r=21, left_eye="sparkle", mouth="big_smile")
    return s


def draw_93_octopus_multi_port_usb_hub():
    s = []
    kawaii_sparkle(s, 96, 134, 22)
    kawaii_sparkle(s, 504, 134, 22)
    # Top main USB upstream cord plugging upward!
    s.extend(open_curve([(300, 214), (300, 146), (354, 108)], sw=7.5))
    s.append(rrect(342, 74, 62, 54, 12, fill="white", sw=6.5))
    # 4 playful curvy octopus USB-port tentacles fanning out cleanly!
    tentacles = [
        ([(164, 412), (98, 466), (78, 566)], (52, 566)),
        ([(224, 464), (192, 558), (184, 646)], (158, 646)),
        ([(376, 464), (408, 558), (416, 646)], (390, 646)),
        ([(436, 412), (502, 466), (522, 566)], (496, 566)),
    ]
    for pts, (px, py) in tentacles:
        s.append(ribbon(pts, [16, 14, 13], fill="white", sw=6.8))
        s.append(rrect(px, py, 54, 62, 12, fill="white", sw=6.2))
        s.append(rrect(px + 12, py + 16, 30, 16, 4, fill="white", sw=4.0))
    # Plump round octopus hub dome head!
    s.append(oval(300, 344, 158, 142, fill="white", sw=8.5))
    # 4 tiny glowing LED dots arching across forehead
    for lx in (232, 276, 324, 368):
        s.append(oval(lx, 246, 10, 10, fill="white", sw=4.2))
    # Adorable kawaii octopus-hub face!
    kawaii_face(s, 300, 348, eye_dx=58, eye_r=20, left_eye="sparkle", mouth="cat")
    return s


def draw_94_sticky_note_screen_pal():
    s = []
    kawaii_sparkle(s, 96, 142, 22)
    kawaii_heart(s, 502, 164, 24)
    # Waving little arms tucked behind sticky note
    kawaii_arm(s, [(112, 424), (56, 382), (48, 320)], width=13, hand_r=16)
    kawaii_arm(s, [(488, 424), (544, 382), (552, 320)], width=13, hand_r=16)
    # Cute bouncing shoes
    kawaii_foot(s, 214, 646, 36, 18, sw=6.5)
    kawaii_foot(s, 386, 646, 36, 18, sw=6.5)
    # Square sticky-note paper with folded curled bottom-right corner!
    s.append(poly([
        (108, 198), (492, 198), (492, 502), (386, 608), (108, 608),
    ], fill="white", sw=8.5))
    # Folded curled corner flap triangle
    s.append(poly([(386, 608), (386, 502), (492, 502)], fill="white", sw=7.2))
    # Cute round pushpin tack holding top center!
    s.append(oval(300, 188, 34, 28, fill="white", sw=7.0))
    s.append(oval(300, 144, 48, 32, fill="white", sw=7.5))
    # Soft notebook header stripe & joyful face!
    s.append(line(146, 266, 454, 266, sw=4.8))
    kawaii_face(s, 300, 404, eye_dx=68, eye_r=22, left_eye="sparkle", mouth="big_smile")
    return s


def draw_95_cozy_cloud_wrist_rest_pal():
    s = []
    # Sleepy Zzz & starry sparkles above cozy plush cloud wrist-rest pillow!
    kawaii_zzz(s, 412, 196, scale=1.05)
    kawaii_sparkle(s, 114, 196, 22)
    kawaii_sparkle(s, 254, 146, 18)
    kawaii_heart(s, 300, 622, 26)
    # Long wide scalloped squishy ergonomic cloud keyboard wrist-rest!
    s.append(smooth_poly([
        (56, 466), (48, 392), (96, 336), (168, 356), (222, 314),
        (300, 336), (378, 314), (432, 356), (504, 336), (552, 392),
        (544, 466), (504, 524), (396, 504), (300, 528), (204, 504), (96, 524),
    ], fill="white", sw=8.5))
    # Soft inner stitched cushion line
    s.append(line(126, 486, 474, 486, sw=4.5))
    # Peaceful napping sleepy kawaii face!
    kawaii_face(s, 300, 412, eye_dx=78, eye_r=21, left_eye="sleepy", mouth="sleepy")
    return s


def draw_96_classroom_coding_robot_car():
    s = []
    # Adorable wheeled STEM Bee-Bot / programmable coding robot car!
    kawaii_sparkle(s, 96, 152, 22)
    kawaii_sparkle(s, 504, 152, 22)
    # Cute springy dual antennas on roof!
    s.append(line(226, 224, 196, 142, sw=6.5))
    s.append(oval(192, 134, 22, 22, fill="white", sw=6.2))
    s.append(line(374, 224, 404, 142, sw=6.5))
    s.append(oval(408, 134, 22, 22, fill="white", sw=6.2))
    # Chunky side rubber robot wheels!
    s.append(rrect(56, 376, 62, 178, 26, fill="white", sw=8.0))
    s.append(rrect(482, 376, 62, 178, 26, fill="white", sw=8.0))
    for ty in (414, 464, 514):
        s.append(line(62, ty, 114, ty, sw=4.8))
        s.append(line(486, ty, 538, ty, sw=4.8))
    # Plump dome robot car chassis!
    s.append(rrect(112, 212, 376, 368, 92, fill="white", sw=8.5))
    # Top directional coding arrow button panel (Up / Left / Go / Right)!
    s.append(rrect(182, 246, 236, 118, 24, fill="white", sw=6.0))
    s.append(oval(300, 305, 24, 24, fill="white", sw=5.0))
    s.append(poly([(222, 305), (254, 286), (254, 324)], fill="white", sw=4.5))
    s.append(poly([(378, 305), (346, 286), (346, 324)], fill="white", sw=4.5))
    # Front smiling robot visor screen!
    s.append(rrect(164, 396, 272, 146, 34, fill="white", sw=6.8))
    kawaii_face(s, 300, 464, eye_dx=58, eye_r=20, left_eye="sparkle", mouth="big_smile")
    return s


def draw_97_smartphone_video_call_pal():
    s = []
    # Cute floating chat heart speech bubble beside smartphone!
    s.append(smooth_poly([
        (398, 114), (534, 114), (546, 214), (446, 224), (404, 256), (412, 214), (386, 198),
    ], fill="white", sw=6.8))
    kawaii_heart(s, 468, 166, 26, sw=5.0)
    kawaii_sparkle(s, 96, 152, 22)
    # Waving cute arms tucked behind smartphone
    kawaii_arm(s, [(154, 412), (92, 372), (76, 310)], width=13, hand_r=17)
    kawaii_arm(s, [(446, 412), (512, 372), (528, 310)], width=13, hand_r=17)
    # Cute sneakers
    kawaii_foot(s, 232, 676, 34, 17, sw=6.5)
    kawaii_foot(s, 368, 676, 34, 17, sw=6.5)
    # Tall sleek rounded smartphone chassis
    s.append(rrect(152, 128, 296, 522, 46, fill="white", sw=8.5))
    s.append(rrect(176, 164, 248, 434, 28, fill="white", sw=6.2))
    # Top speaker notch pill & bottom home pill bar!
    s.append(rrect(254, 144, 92, 14, 7, fill="white", sw=4.2))
    s.append(rrect(246, 616, 108, 16, 8, fill="white", sw=4.8))
    # Cute call-accept green/heart button circle at bottom of screen
    s.append(oval(300, 536, 32, 32, fill="white", sw=5.5))
    kawaii_heart(s, 300, 536, 15, sw=4.0)
    # Adorable waving video-call kawaii face!
    kawaii_face(s, 300, 344, eye_dx=54, eye_r=20, left_eye="sparkle", mouth="big_smile")
    return s


def draw_98_computer_lab_charging_cart():
    s = []
    # Cute school classroom rolling laptop & tablet charging cart!
    kawaii_sparkle(s, 96, 134, 22)
    kawaii_sparkle(s, 504, 134, 22)
    # Push-bar side handles on top-left & top-right!
    s.append(rrect(46, 186, 52, 128, 22, fill="white", sw=7.5))
    s.append(rrect(502, 186, 52, 128, 22, fill="white", sw=7.5))
    # Main classroom tech cart cabinet!
    s.append(rrect(94, 164, 412, 444, 34, fill="white", sw=8.5))
    # Top smiling cart header badge!
    s.append(rrect(134, 194, 332, 134, 22, fill="white", sw=6.5))
    kawaii_face(s, 300, 258, eye_dx=60, eye_r=19, left_eye="happy", mouth="big_smile")
    # Middle open shelf showing 4 cute mini laptops/tablets lined up charging!
    s.append(rrect(134, 352, 332, 118, 16, fill="white", sw=6.2))
    for tx in (156, 232, 308, 384):
        s.append(rrect(tx, 372, 56, 84, 10, fill="white", sw=5.2))
        s.append(oval(tx + 28, 404, 7, 7, fill="white", sw=3.5))
    # Lower storage drawer with cute lightning charge emblem!
    s.append(rrect(134, 492, 332, 86, 16, fill="white", sw=6.2))
    s.append(rrect(244, 522, 112, 26, 10, fill="white", sw=5.0))
    # 4 chunky caster wheels underneath!
    for wx in (164, 436):
        s.append(oval(wx, 646, 36, 36, fill="white", sw=7.2))
        s.append(oval(wx, 646, 14, 14, fill="white", sw=4.5))
    return s


def draw_99_cozy_cocoa_mug_and_mini_keyboard():
    s = []
    # Cozy programmer desk scene: steaming kawaii cocoa mug sitting beside a cute mini keyboard!
    kawaii_sparkle(s, 96, 146, 22)
    kawaii_sparkle(s, 504, 146, 22)
    # Floating heart-shaped steam puff rising warmly from the mug!
    kawaii_heart(s, 300, 146, 36, sw=6.2)
    s.extend(open_curve([(232, 246), (218, 206), (242, 174)], sw=5.5))
    s.extend(open_curve([(368, 246), (382, 206), (358, 174)], sw=5.5))
    # Cute mug C-handle on right!
    s.append(oval(426, 366, 56, 66, fill="white", sw=8.5))
    s.append(oval(426, 366, 28, 38, fill="white", sw=6.2))
    # Plump cozy desk cocoa mug sitting above mini keyboard!
    s.append(rrect(172, 262, 256, 212, 42, fill="white", sw=8.5))
    s.append(oval(300, 272, 122, 26, fill="white", sw=6.5))
    # Adorable happy face on the cozy mug!
    kawaii_face(s, 300, 372, eye_dx=54, eye_r=19, left_eye="happy", mouth="cat")
    # Cute mini desk keyboard resting cleanly in front!
    s.append(rrect(74, 514, 452, 148, 26, fill="white", sw=8.5))
    for c in range(6):
        s.append(rrect(98 + c * 68, 536, 56, 44, 10, fill="white", sw=4.8))
    s.append(rrect(98, 594, 56, 44, 10, fill="white", sw=4.8))
    s.append(rrect(166, 594, 268, 44, 10, fill="white", sw=5.2))
    s.append(rrect(446, 594, 56, 44, 10, fill="white", sw=4.8))
    return s


def draw_100_golden_coding_champion_pc():
    s = []
    # GRAND 100TH FINALE: Crowned Super-Happy Computer Champion with Star Pedestal & Hearts!
    kawaii_crown(s, 300, 124, w=146, h=70, sw=7.0)
    kawaii_sparkle(s, 84, 148, 24)
    kawaii_sparkle(s, 516, 148, 24)
    kawaii_heart(s, 164, 124, 24)
    kawaii_heart(s, 436, 124, 24)
    # Celebratory raised waving arms!
    kawaii_arm(s, [(118, 376), (64, 336), (56, 276)], width=14, hand_r=18)
    kawaii_arm(s, [(482, 376), (536, 336), (544, 276)], width=14, hand_r=18)
    # Trophy pedestal base under computer!
    s.append(poly([(264, 488), (336, 488), (354, 584), (246, 584)], fill="white", sw=7.5))
    s.append(rrect(152, 578, 296, 54, 18, fill="white", sw=8.0))
    # Big 5-point Champion Star emblem on the pedestal!
    s.append(poly(star_pts(300, 605, 22, 10, 5, -90), fill="white", sw=4.5))
    # Cute celebration boots!
    kawaii_foot(s, 214, 662, 38, 19, sw=6.8)
    kawaii_foot(s, 386, 662, 38, 19, sw=6.8)
    # Grand gleaming Champion Monitor Body!
    s.append(rrect(104, 186, 392, 314, 38, fill="white", sw=8.5))
    s.append(rrect(136, 218, 328, 236, 22, fill="white", sw=6.5))
    # Overjoyed Starry-Eyed Champion Kawaii Face!
    kawaii_face(s, 300, 332, eye_dx=66, eye_r=22, left_eye="star", mouth="big_smile")
    return s


PART_2B_ITEMS = [
    ("Kawaii Game Controller Buddy", "Cute Cables, Wi-Fi & Gadgets", draw_76_kawaii_game_controller_buddy),
    ("Smiling Smartwatch Tech Pal", "Cute Cables, Wi-Fi & Gadgets", draw_77_smiling_smartwatch_tech_pal),
    ("Cute Ethernet Plug Pal", "Cute Cables, Wi-Fi & Gadgets", draw_78_cute_ethernet_plug_pal),
    ("Happy Bluetooth Dongle Buddy", "Cute Cables, Wi-Fi & Gadgets", draw_79_happy_bluetooth_dongle_buddy),
    ("Handheld Barcode Scanner Pal", "Cute Cables, Wi-Fi & Gadgets", draw_80_handheld_barcode_scanner_pal),
    ("Happy Code Window Buddy", "Cute Coding & Pixel Friends", draw_81_happy_code_window_buddy),
    ("Cute Computer Bug Ladybug", "Cute Coding & Pixel Friends", draw_82_cute_computer_bug_ladybug),
    ("Smiling Mouse Cursor Arrow", "Cute Coding & Pixel Friends", draw_83_smiling_mouse_cursor_arrow),
    ("Cozy Hourglass Loading Pal", "Cute Coding & Pixel Friends", draw_84_cozy_hourglass_loading_pal),
    ("Rainbow Wi-Fi Signal Buddy", "Cute Coding & Pixel Friends", draw_85_rainbow_wifi_signal_buddy),
    ("Detective Search Magnifier", "Cute Coding & Pixel Friends", draw_86_detective_search_magnifier_pal),
    ("Guardian Padlock Security Pal", "Cute Coding & Pixel Friends", draw_87_guardian_padlock_security_pal),
    ("Super-Charged Battery Buddy", "Cute Coding & Pixel Friends", draw_88_super_charged_battery_buddy),
    ("Happy Music App Note Buddy", "Cute Coding & Pixel Friends", draw_89_happy_music_app_note_buddy),
    ("Kawaii Paint Palette & Brush", "Cute Coding & Pixel Friends", draw_90_kawaii_paint_palette_and_brush),
    ("Cozy Desk Lamp & Mini Laptop", "Cute Desk & Classroom Tech", draw_91_cozy_desk_lamp_and_mini_laptop),
    ("Rolling Swivel Chair Buddy", "Cute Desk & Classroom Tech", draw_92_rolling_swivel_chair_buddy),
    ("Octopus Multi-Port USB Hub", "Cute Desk & Classroom Tech", draw_93_octopus_multi_port_usb_hub),
    ("Sticky Note Screen Pal", "Cute Desk & Classroom Tech", draw_94_sticky_note_screen_pal),
    ("Cozy Cloud Wrist Rest Pal", "Cute Desk & Classroom Tech", draw_95_cozy_cloud_wrist_rest_pal),
    ("Classroom Coding Robot Car", "Cute Desk & Classroom Tech", draw_96_classroom_coding_robot_car),
    ("Smartphone Video-Call Pal", "Cute Desk & Classroom Tech", draw_97_smartphone_video_call_pal),
    ("Computer Lab Charging Cart", "Cute Desk & Classroom Tech", draw_98_computer_lab_charging_cart),
    ("Cozy Cocoa Mug & Keyboard", "Cute Desk & Classroom Tech", draw_99_cozy_cocoa_mug_and_mini_keyboard),
    ("Golden Coding Champion PC", "Cute Desk & Classroom Tech", draw_100_golden_coding_champion_pc),
]
