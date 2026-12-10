#!/usr/bin/env python3
"""
Color Fill Bundle 21: Cute Computers & Tech Buddies (Normal Level — Part 1B, Drawings 26–50).

Covers:
  - 26–30: Cute Mice & Keyboards (Part 2)
  - 31–40: Cute CPU & Computer Brains
  - 41–50: Cute Storage & Drives
Every single drawing has a bespoke silhouette, bold kid-friendly outlines,
big tappable flood-fill zones, and irresistible kawaii charm!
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
# 26–30: CUTE MICE & KEYBOARDS (PART 2 OF 2)
# ===========================================================================

def draw_26_gaming_mouse_glowing_wheel():
    s = []
    # Electric turbo sparkles & lightning accents
    kawaii_sparkle(s, 96, 152, 22)
    kawaii_sparkle(s, 504, 152, 22)
    s.append(poly([(486, 464), (464, 512), (492, 512), (476, 558), (524, 500), (496, 500), (512, 464)], fill="white", sw=5.0))
    # Braided gaming cord curving smoothly at top
    s.extend(open_curve([(300, 158), (300, 114), (242, 86), (176, 100)], sw=7.0))
    # Winged thumb & pinky rests on left & right sides
    s.append(poly([(168, 392), (102, 434), (108, 536), (168, 556)], fill="white", sw=7.2))
    s.append(poly([(432, 392), (498, 434), (492, 536), (432, 556)], fill="white", sw=7.2))
    # Two side macro buttons on left wing
    s.append(rrect(120, 444, 34, 24, 6, fill="white", sw=4.5))
    s.append(rrect(120, 480, 34, 24, 6, fill="white", sw=4.5))
    # Faceted angular pro gaming mouse shell
    s.append(poly([
        (216, 162), (274, 154), (278, 226), (322, 226), (326, 154), (384, 162),
        (444, 286), (446, 526), (402, 656), (300, 684), (198, 656), (154, 526), (156, 286),
    ], fill="white", sw=8.5))
    # Split click paddles & center spine
    s.append(line(156, 354, 266, 380, sw=6.0))
    s.append(line(444, 354, 334, 380, sw=6.0))
    s.append(rrect(266, 232, 68, 154, 22, fill="white", sw=6.0))
    # Glowing notched scroll wheel with little shine rays!
    s.append(rrect(280, 248, 40, 82, 16, fill="white", sw=6.0))
    for wy in (270, 290, 310):
        s.append(line(286, wy, 314, wy, sw=4.0))
    # DPI diamond button below wheel
    s.append(poly(reg_poly(300, 356, 14, 4, 0), fill="white", sw=4.5))
    # V-shaped RGB light strip along bottom tail!
    s.append(poly([(212, 608), (300, 648), (388, 608), (376, 588), (300, 622), (224, 588)], fill="white", sw=5.2))
    # Excited starry-eyed gamer face on palm shell!
    kawaii_face(s, 300, 496, eye_dx=58, eye_r=20, left_eye="star", mouth="big_smile")
    return s


def draw_27_smiling_trackpad_touch_pal():
    s = []
    kawaii_sparkle(s, 102, 150, 22)
    kawaii_heart(s, 498, 168, 26)
    # Waving cute arms
    kawaii_arm(s, [(98, 434), (56, 388), (54, 324)], width=13, hand_r=17)
    kawaii_arm(s, [(502, 434), (544, 388), (546, 324)], width=13, hand_r=17)
    # Sleek aluminum outer trackpad slab with bottom bezel shadow
    s.append(rrect(94, 228, 412, 376, 40, fill="white", sw=8.5))
    s.append(rrect(94, 212, 412, 360, 38, fill="white", sw=8.5))
    # Inner glass touch area
    s.append(rrect(126, 244, 348, 256, 24, fill="white", sw=6.2))
    # Left & right click pads along bottom edge of trackpad
    s.append(rrect(126, 514, 164, 38, 12, fill="white", sw=5.2))
    s.append(rrect(310, 514, 164, 38, 12, fill="white", sw=5.2))
    # Cute touch-ripple rings on upper-right corner!
    s.append(oval(426, 286, 24, 24, fill="none", sw=4.0))
    s.append(oval(426, 286, 12, 12, fill="white", sw=4.0))
    # Adorable kawaii face right on touch glass
    kawaii_face(s, 300, 372, eye_dx=62, eye_r=21, left_eye="sparkle", mouth="smile")
    # Cute stubby shoes under trackpad
    kawaii_foot(s, 212, 628, 36, 18, sw=6.5)
    kawaii_foot(s, 388, 628, 36, 18, sw=6.5)
    return s


def draw_28_cute_numeric_keypad_buddy():
    s = []
    # Compact tall desktop number pad wearing a cute ribbon bow!
    kawaii_sparkle(s, 96, 168, 20)
    kawaii_sparkle(s, 504, 212, 22)
    # Chunky 3D keypad body
    s.append(rrect(136, 164, 328, 488, 38, fill="white", sw=8.5))
    s.append(rrect(136, 148, 328, 472, 36, fill="white", sw=8.5))
    # Cute ribbon bow perched on top-right corner!
    kawaii_bow(s, 424, 152, scale=1.0, sw=5.8)
    # Top LCD mini calculator screen with adorable face!
    s.append(rrect(170, 184, 260, 122, 20, fill="white", sw=6.5))
    kawaii_face(s, 300, 242, eye_dx=52, eye_r=17, left_eye="happy", mouth="big_smile")
    # 3x3 chunky tappable number key grid + tall Enter key on right!
    for r in range(3):
        for c in range(3):
            kx = 172 + c * 66
            ky = 330 + r * 66
            s.append(rrect(kx, ky, 54, 54, 12, fill="white", sw=5.0))
    # Right column: '+' key and tall vertical Enter key
    s.append(rrect(370, 330, 58, 86, 12, fill="white", sw=5.2))
    s.append(rrect(370, 428, 58, 158, 12, fill="white", sw=5.2))
    # Bottom wide '0' key + '.' key
    s.append(rrect(172, 528, 120, 58, 12, fill="white", sw=5.2))
    s.append(rrect(304, 528, 54, 58, 12, fill="white", sw=5.2))
    # Cute stubby feet
    kawaii_foot(s, 224, 672, 34, 17, sw=6.5)
    kawaii_foot(s, 376, 672, 34, 17, sw=6.5)
    return s


def draw_29_ergonomic_wave_keyboard_buddy():
    s = []
    kawaii_sparkle(s, 108, 166, 20)
    kawaii_sparkle(s, 492, 166, 20)
    kawaii_heart(s, 300, 146, 26)
    # Curvy butterfly-split ergonomic wave keyboard body!
    s.append(smooth_poly([
        (56, 306), (176, 236), (300, 266), (424, 236), (544, 306),
        (554, 488), (518, 566), (384, 536), (300, 514),
        (216, 536), (82, 566), (46, 488),
    ], fill="white", sw=8.5))
    # Cushioned wave wrist rest along bottom edge
    s.append(smooth_poly([
        (68, 496), (186, 466), (300, 444), (414, 466), (532, 496),
        (518, 558), (384, 530), (300, 508), (216, 530), (82, 558),
    ], fill="white", sw=6.5))
    # Left angled key clusters (3 rows x 3 chunky keys)
    for r in range(3):
        for c in range(3):
            kx = 86 + c * 52 + r * 6
            ky = 304 + r * 48 - c * 10
            s.append(rrect(kx, ky, 42, 36, 9, fill="white", sw=4.6))
    # Right angled key clusters (3 rows x 3 chunky keys)
    for r in range(3):
        for c in range(3):
            kx = 472 - c * 52 - r * 6
            ky = 304 + r * 48 - c * 10
            s.append(rrect(kx, ky, 42, 36, 9, fill="white", sw=4.6))
    # Cute central smiling face bridge between the split keys!
    s.append(oval(300, 362, 66, 62, fill="white", sw=6.0))
    kawaii_face(s, 300, 358, eye_dx=26, eye_r=10, left_eye="sparkle", mouth="smile", mouth_dy=12)
    # Little waving arms on sides
    kawaii_arm(s, [(58, 386), (40, 336), (58, 286)], width=11, hand_r=14)
    kawaii_arm(s, [(542, 386), (560, 336), (542, 286)], width=11, hand_r=14)
    return s


def draw_30_mouse_on_cloud_mousepad():
    s = []
    # Giant fluffy cloud-shaped desk mousepad with a tiny cute mouse resting happily on it!
    kawaii_sparkle(s, 96, 174, 22)
    kawaii_sparkle(s, 504, 174, 22)
    kawaii_heart(s, 466, 266, 24)
    # Giant cloud mousepad mat (with subtle 3D bottom lip)
    kawaii_cloud(s, 300, 530, scale=3.4, sw=8.0)
    kawaii_cloud(s, 300, 514, scale=3.32, sw=7.5)
    # Cute stitched border curve inside cloud pad
    s.append(oval(300, 514, 158, 90, fill="white", sw=4.5))
    # Tiny adorable smiling computer mouse perched cozily on the cloud pad!
    # Curvy wireless glow arcs above tiny mouse
    for r in (32, 56):
        pts = [(300 + math.cos(math.radians(a)) * r, 266 + math.sin(math.radians(a)) * r * 0.8) for a in (220, 245, 270, 295, 320)]
        s.extend(open_curve(pts, sw=5.2))
    # Cute mouse body
    s.append(rrect(218, 286, 164, 232, 80, fill="white", sw=7.8))
    s.append(line(222, 372, 378, 372, sw=5.5))
    s.append(line(300, 290, 300, 372, sw=5.5))
    s.append(rrect(286, 310, 28, 48, 12, fill="white", sw=5.0))
    # Sweet cozy face on the mouse
    kawaii_face(s, 300, 438, eye_dx=34, eye_r=13, left_eye="happy", mouth="cat")
    # Cute sleeping face on the cloud mousepad front too!
    kawaii_face(s, 300, 574, eye_dx=64, eye_r=12, left_eye="sleepy", mouth="smile", blush=True, mouth_dy=10)
    return s


# ===========================================================================
# 31–40: CUTE CPU & COMPUTER BRAINS
# ===========================================================================

def draw_31_genius_cpu_microchip_buddy():
    s = []
    # Bright glowing idea lightbulb floating above CPU!
    s.append(oval(476, 152, 36, 38, fill="white", sw=6.2))
    s.append(rrect(460, 184, 32, 22, 6, fill="white", sw=5.2))
    for ang in (-140, -90, -40, 10, 170):
        rad = math.radians(ang)
        s.append(line(476 + math.cos(rad) * 46, 152 + math.sin(rad) * 46,
                      476 + math.cos(rad) * 62, 152 + math.sin(rad) * 62, sw=4.5))
    kawaii_sparkle(s, 96, 160, 22)
    # 24 cute microchip gold pins sticking out all 4 sides!
    for i in range(6):
        px = 192 + i * 43
        s.append(rrect(px - 10, 196, 20, 44, 7, fill="white", sw=5.5))
        s.append(rrect(px - 10, 560, 20, 44, 7, fill="white", sw=5.5))
        py = 292 + i * 43
        s.append(rrect(96, py - 10, 44, 20, 7, fill="white", sw=5.5))
        s.append(rrect(460, py - 10, 44, 20, 7, fill="white", sw=5.5))
    # Outer green-board CPU substrate square
    s.append(rrect(136, 236, 328, 328, 34, fill="white", sw=8.5))
    # Inner shiny silver IHS heat-spreader square
    s.append(rrect(176, 276, 248, 248, 24, fill="white", sw=6.8))
    # Corner alignment triangle dot (real CPU detail!)
    s.append(poly([(154, 544), (176, 544), (154, 522)], fill="#111111", sw=0))
    # Cute little graduation cap perched jauntily on top-left corner!
    s.append(poly([(132, 198), (222, 154), (312, 198), (222, 242)], fill="white", sw=6.8))
    s.append(rrect(176, 214, 92, 34, 8, fill="white", sw=6.0))
    s.append(line(138, 202, 128, 266, sw=4.5))
    s.append(oval(128, 274, 11, 13, fill="white", sw=4.5))
    # Smart round glasses & genius smile on CPU!
    kawaii_face(s, 300, 394, eye_dx=54, eye_r=21, left_eye="glasses", mouth="big_smile", mouth_dy=40)
    s.append(line(278, 392, 322, 392, sw=5.0))
    # Cute little shoes below pins
    kawaii_foot(s, 230, 634, 34, 17, sw=6.2)
    kawaii_foot(s, 370, 634, 34, 17, sw=6.2)
    return s


def draw_32_crowned_king_processor_chip():
    s = []
    # Royal flowing superhero/king cape behind CPU!
    s.append(smooth_poly([
        (168, 286), (92, 464), (72, 626), (206, 594),
        (300, 616), (394, 594), (528, 626), (508, 464), (432, 286),
    ], fill="white", sw=7.5))
    # Royal crown floating proudly on top!
    kawaii_crown(s, 300, 162, w=146, h=74, sw=7.0)
    kawaii_sparkle(s, 108, 174, 22)
    kawaii_sparkle(s, 492, 174, 22)
    # Chip pins on 4 sides (5 per side, bold & rounded)
    for i in range(5):
        px = 204 + i * 48
        s.append(rrect(px - 10, 216, 20, 36, 7, fill="white", sw=5.5))
        s.append(rrect(px - 10, 566, 20, 36, 7, fill="white", sw=5.5))
        py = 314 + i * 48
        s.append(rrect(118, py - 10, 36, 20, 7, fill="white", sw=5.5))
        s.append(rrect(446, py - 10, 36, 20, 7, fill="white", sw=5.5))
    # Octagon-notched royal processor body
    s.append(rrect(148, 246, 304, 326, 32, fill="white", sw=8.5))
    s.append(rrect(182, 280, 236, 258, 22, fill="white", sw=6.5))
    # Four glowing corner core squares inside the King CPU!
    for cx, cy in ((204, 302), (396, 302), (204, 516), (396, 516)):
        s.append(oval(cx, cy, 13, 13, fill="white", sw=4.2))
    # Proud cheerful king processor face
    kawaii_face(s, 300, 404, eye_dx=54, eye_r=20, left_eye="star", mouth="big_smile")
    # Cute standing boots
    kawaii_foot(s, 232, 646, 38, 20, sw=6.8)
    kawaii_foot(s, 368, 646, 38, 20, sw=6.8)
    return s


def draw_33_smiling_ram_memory_stick_twins():
    s = []
    # Floating heart & sparkles above the twin RAM buddies!
    kawaii_heart(s, 300, 118, 34, sw=6.0)
    kawaii_sparkle(s, 96, 152, 20)
    kawaii_sparkle(s, 504, 152, 20)
    # Left & Right tall vertical RAM sticks standing side-by-side!
    for side, bx in ((-1, 108), (1, 336)):
        # Main tall PCB RAM module body with side locking notches
        s.append(rrect(bx, 184, 156, 442, 24, fill="white", sw=8.0))
        # Gold contact connector edge strip along right/left inner or bottom!
        # Put classic gold finger teeth along the bottom edge so kids recognize RAM instantly
        s.append(rrect(bx + 14, 578, 56, 48, 6, fill="white", sw=5.5))
        s.append(rrect(bx + 86, 578, 56, 48, 6, fill="white", sw=5.5))
        for tx in (bx + 28, bx + 42, bx + 56, bx + 100, bx + 114, bx + 128):
            s.append(line(tx, 582, tx, 624, sw=3.8))
        # 2 upper & 2 lower black-chip memory IC blocks (white fillable!)
        s.append(rrect(bx + 24, 212, 108, 54, 10, fill="white", sw=5.2))
        s.append(rrect(bx + 24, 496, 108, 54, 10, fill="white", sw=5.2))
        # Cute little feet
        kawaii_foot(s, bx + 48, 654, 26, 15, sw=5.8)
        kawaii_foot(s, bx + 108, 654, 26, 15, sw=5.8)
    # Holding hands warmly between the twin RAM sticks!
    s.append(ribbon([(262, 412), (300, 434), (338, 412)], [11, 11, 11], fill="white", sw=5.5))
    s.append(oval(300, 434, 16, 15, fill="white", sw=5.2))
    # Outer waving arms
    kawaii_arm(s, [(108, 376), (66, 334), (58, 276)], width=12, hand_r=15)
    kawaii_arm(s, [(492, 376), (534, 334), (542, 276)], width=12, hand_r=15)
    # Two unique cute faces on left & right RAM sticks!
    kawaii_face(s, 186, 374, eye_dx=34, eye_r=14, left_eye="sparkle", mouth="big_smile")
    kawaii_face(s, 414, 374, eye_dx=34, eye_r=14, left_eye="happy", right_eye="sparkle", mouth="cat")
    # Cute bow on right RAM twin!
    kawaii_bow(s, 414, 184, scale=0.82, sw=5.0)
    return s


def draw_34_spinning_rainbow_cooling_fan_buddy():
    s = []
    # Breezy happy wind swirls floating around the cooling fan!
    s.extend(open_curve([(86, 134), (156, 106), (222, 134), (206, 158)], sw=5.5))
    s.extend(open_curve([(384, 128), (454, 102), (514, 136), (496, 160)], sw=5.5))
    kawaii_sparkle(s, 300, 108, 22)
    # Square PC case fan outer housing with 4 screw holes in corners!
    s.append(rrect(94, 194, 412, 412, 44, fill="white", sw=8.5))
    for sx, sy in ((132, 232), (468, 232), (132, 568), (468, 568)):
        s.append(oval(sx, sy, 18, 18, fill="white", sw=5.2))
        s.append(oval(sx, sy, 7, 7, fill="white", sw=3.5))
    # Big circular fan shroud opening
    s.append(oval(300, 400, 178, 178, fill="white", sw=7.0))
    # 7 sweeping curved turbine fan blades radiating cleanly from center!
    for k in range(7):
        a0 = math.radians(k * (360.0 / 7.0))
        a1 = a0 + 0.52
        a2 = a0 + 0.88
        pts = [
            (300 + math.cos(a0) * 62, 400 + math.sin(a0) * 62),
            (300 + math.cos(a0 + 0.20) * 124, 400 + math.sin(a0 + 0.20) * 124),
            (300 + math.cos(a1) * 170, 400 + math.sin(a1) * 170),
            (300 + math.cos(a2) * 162, 400 + math.sin(a2) * 162),
            (300 + math.cos(a1 + 0.14) * 108, 400 + math.sin(a1 + 0.14) * 108),
            (300 + math.cos(a1 - 0.10) * 62, 400 + math.sin(a1 - 0.10) * 62),
        ]
        s.append(smooth_poly(pts, fill="white", sw=5.5))
    # Central motor hub circle with irresistibly cute smiling face!
    s.append(oval(300, 400, 82, 82, fill="white", sw=7.2))
    kawaii_face(s, 300, 396, eye_dx=32, eye_r=12, left_eye="happy", mouth="big_smile")
    # Cute little power cable tail & feet!
    s.extend(open_curve([(478, 594), (528, 636), (512, 686), (464, 676)], sw=6.2))
    kawaii_foot(s, 212, 636, 36, 18, sw=6.5)
    kawaii_foot(s, 388, 636, 36, 18, sw=6.5)
    return s


def draw_35_cute_graphics_card_gpu_hero():
    s = []
    # Superhero cape fluttering behind the powerful GPU!
    s.append(smooth_poly([
        (114, 304), (54, 178), (218, 224), (300, 212),
        (382, 224), (546, 178), (486, 304),
    ], fill="white", sw=7.2))
    kawaii_sparkle(s, 300, 146, 26)
    kawaii_sparkle(s, 118, 134, 18)
    kawaii_sparkle(s, 482, 134, 18)
    # Left metal PCIe mounting bracket tab
    s.append(rrect(54, 276, 38, 312, 10, fill="white", sw=7.2))
    s.append(rrect(44, 270, 56, 28, 8, fill="white", sw=6.5))
    # Bottom PCIe gold connector edge finger strip
    s.append(rrect(152, 540, 236, 44, 8, fill="white", sw=6.8))
    for tx in range(174, 380, 22):
        s.append(line(tx, 546, tx, 580, sw=4.0))
    # Chunky dual-fan Graphics Card shroud body!
    s.append(rrect(88, 284, 464, 264, 28, fill="white", sw=8.5))
    # Top glowing GPU hero strip
    s.append(rrect(164, 298, 286, 34, 12, fill="white", sw=5.2))
    # Twin cooling fans — Left & Right circles with fan blades AND cute faces!
    for fcx in (206, 434):
        s.append(oval(fcx, 428, 88, 88, fill="white", sw=6.5))
        for k in range(5):
            a = math.radians(k * 72 + 18)
            s.append(line(fcx + math.cos(a) * 34, 428 + math.sin(a) * 34,
                          fcx + math.cos(a + 0.35) * 84, 428 + math.sin(a + 0.35) * 84, sw=4.8))
        s.append(oval(fcx, 428, 38, 38, fill="white", sw=5.5))
    # Cute hero eyes in the twin fan hubs & big proud smile between them!
    kawaii_eye(s, 206, 428, r=16, style="star")
    kawaii_eye(s, 434, 428, r=16, style="star")
    s.append(oval(252, 488, 15, 9, fill="white", sw=3.2))
    s.append(oval(388, 488, 15, 9, fill="white", sw=3.2))
    s.append(arc(320, 480, 28, 22, 15, 150, sw=5.8))
    # Little superhero boots!
    kawaii_foot(s, 226, 616, 36, 18, sw=6.5)
    kawaii_foot(s, 412, 616, 36, 18, sw=6.5)
    return s


def draw_36_friendly_motherboard_city_buddy():
    s = []
    kawaii_sparkle(s, 92, 132, 20)
    kawaii_sparkle(s, 508, 132, 20)
    # Waving little arms from the motherboard PCB
    kawaii_arm(s, [(94, 424), (50, 382), (48, 326)], width=12, hand_r=15)
    kawaii_arm(s, [(506, 424), (550, 382), (552, 326)], width=12, hand_r=15)
    # Main big square ATX motherboard circuit board!
    s.append(rrect(94, 158, 412, 468, 28, fill="white", sw=8.5))
    # Rear I/O port shield block (top-left)
    s.append(rrect(118, 184, 72, 142, 12, fill="white", sw=5.8))
    s.append(rrect(134, 204, 40, 26, 6, fill="white", sw=4.0))
    s.append(rrect(134, 242, 40, 26, 6, fill="white", sw=4.0))
    s.append(oval(154, 298, 14, 14, fill="white", sw=4.0))
    # Twin vertical RAM slots on right side
    s.append(rrect(418, 190, 24, 168, 6, fill="white", sw=5.0))
    s.append(rrect(456, 190, 24, 168, 6, fill="white", sw=5.0))
    # Cute circuit trace lines connecting components
    s.append(line(190, 256, 224, 256, sw=4.2))
    s.append(line(384, 256, 418, 256, sw=4.2))
    s.append(line(304, 384, 304, 444, sw=4.2))
    # Central CPU socket housing with big friendly kawaii face!
    s.append(rrect(218, 214, 174, 174, 22, fill="white", sw=6.8))
    kawaii_face(s, 305, 298, eye_dx=40, eye_r=15, left_eye="sparkle", mouth="big_smile")
    # Horizontal PCIe expansion slots at bottom-left
    s.append(rrect(128, 452, 232, 32, 8, fill="white", sw=5.5))
    s.append(rrect(128, 504, 232, 32, 8, fill="white", sw=5.5))
    s.append(rrect(128, 556, 166, 30, 8, fill="white", sw=5.2))
    # Round silver CMOS coin battery & chipset square on bottom-right!
    s.append(oval(432, 480, 36, 36, fill="white", sw=5.8))
    s.append(line(422, 480, 442, 480, sw=4.2))
    s.append(line(432, 470, 432, 490, sw=4.2))
    s.append(rrect(396, 536, 76, 62, 12, fill="white", sw=5.5))
    # Little stubby shoes
    kawaii_foot(s, 216, 654, 36, 18, sw=6.5)
    kawaii_foot(s, 384, 654, 36, 18, sw=6.5)
    return s


def draw_37_happy_power_supply_box_psu():
    s = []
    # Cute curly power cord + 3-prong wall plug waving like a friendly tail!
    s.extend(open_curve([(478, 444), (534, 412), (546, 322), (512, 246), (476, 194)], sw=7.0))
    s.append(rrect(448, 146, 54, 54, 14, fill="white", sw=6.5))
    s.append(rrect(458, 114, 12, 36, 4, fill="white", sw=5.0))
    s.append(rrect(480, 114, 12, 36, 4, fill="white", sw=5.0))
    kawaii_sparkle(s, 106, 174, 22)
    # Chunky 3D Power Supply Unit brick
    s.append(poly([(104, 256), (176, 198), (484, 198), (484, 524), (424, 586), (104, 586)], fill="white", sw=8.5))
    s.append(rrect(94, 256, 344, 332, 26, fill="white", sw=8.5))
    # Top ventilation honeycomb grille lines
    for lx in range(182, 434, 36):
        s.append(line(lx, 214, lx - 28, 242, sw=4.5))
    # Right side rocker I/O switch & socket
    s.append(rrect(444, 294, 28, 66, 6, fill="white", sw=4.8))
    # Lightning bolt power badge above cute face!
    s.append(poly([
        (266, 282), (242, 336), (268, 336), (254, 384), (304, 322), (276, 322), (294, 282),
    ], fill="white", sw=5.5))
    # Big happy energetic face on front panel!
    kawaii_face(s, 266, 466, eye_dx=60, eye_r=20, left_eye="sparkle", mouth="big_smile")
    # Modular cable port squares along lower-right
    kawaii_foot(s, 190, 616, 36, 18, sw=6.5)
    kawaii_foot(s, 356, 616, 36, 18, sw=6.5)
    return s


def draw_38_tiny_thermal_paste_tube_pal():
    s = []
    # Cute thermal paste applicator syringe leaning diagonally with a little heart dab!
    kawaii_sparkle(s, 108, 166, 22)
    kawaii_sparkle(s, 492, 196, 20)
    # Plunger thumb-push handle at top
    s.append(rrect(218, 92, 164, 38, 16, fill="white", sw=7.5))
    s.append(rect(274, 128, 52, 92, fill="white", sw=7.0))
    # Finger flange wings on top of syringe barrel
    s.append(rrect(168, 214, 264, 42, 18, fill="white", sw=7.8))
    # Main chunky cylindrical syringe tube
    s.append(rrect(204, 252, 192, 296, 24, fill="white", sw=8.5))
    # Measurement tick marks along left side of tube
    for ty in (296, 334, 372, 410, 448, 486):
        s.append(line(208, ty, 236, ty, sw=4.8))
    # Tapered applicator nozzle tip at bottom!
    s.append(poly([(256, 548), (344, 548), (318, 630), (282, 630)], fill="white", sw=7.5))
    # Adorable swirling thermal-paste heart drop squeezing out the nozzle!
    kawaii_heart(s, 300, 686, 36, sw=6.5)
    # Cute waving arms on tube sides
    kawaii_arm(s, [(204, 414), (144, 376), (124, 320)], width=13, hand_r=17)
    kawaii_arm(s, [(396, 414), (456, 376), (476, 320)], width=13, hand_r=17)
    # Sweet kawaii face on the tube!
    kawaii_face(s, 300, 396, eye_dx=46, eye_r=17, left_eye="sparkle", right_eye="happy", mouth="tongue")
    return s


def draw_39_smiling_heatsink_fin_tower():
    s = []
    # Breezy cool sparkles around the tall CPU cooler heatsink tower!
    kawaii_sparkle(s, 96, 152, 22)
    kawaii_sparkle(s, 504, 152, 22)
    # 4 cute copper heatpipe U-loops sticking up like adorable little antenna ears!
    for hx in (184, 258, 342, 416):
        s.append(rrect(hx - 18, 124, 36, 98, 18, fill="white", sw=6.8))
        s.append(oval(hx, 146, 9, 9, fill="white", sw=3.8))
    # Solid metal coldplate base at bottom
    s.append(rrect(192, 566, 216, 62, 16, fill="white", sw=8.0))
    # 4 lower heatpipe legs connecting fin stack to coldplate
    for hx in (218, 272, 328, 382):
        s.append(rect(hx - 10, 520, 20, 50, fill="white", sw=5.5))
    # Tall stacked horizontal cooling fins (alternating crisp ribs!)
    for i in range(9):
        fy = 198 + i * 36
        s.append(rrect(116, fy, 368, 26, 8, fill="white", sw=5.8))
    # Big cute smiling badge plate mounted cleanly on front of fin stack!
    s.append(rrect(176, 272, 248, 196, 30, fill="white", sw=7.5))
    kawaii_face(s, 300, 366, eye_dx=54, eye_r=19, left_eye="happy", mouth="big_smile")
    # Cute waving arms & boots
    kawaii_arm(s, [(116, 376), (68, 340), (62, 284)], width=12, hand_r=16)
    kawaii_arm(s, [(484, 376), (532, 340), (538, 284)], width=12, hand_r=16)
    kawaii_foot(s, 232, 650, 36, 18, sw=6.5)
    kawaii_foot(s, 368, 650, 36, 18, sw=6.5)
    return s


def draw_40_little_cmos_coin_battery_pal():
    s = []
    # Adorable round shiny coin-cell CMOS battery buddy!
    kawaii_sparkle(s, 96, 164, 24)
    kawaii_sparkle(s, 504, 164, 24)
    kawaii_heart(s, 300, 124, 26)
    # Cute waving arms & stubby legs!
    kawaii_arm(s, [(126, 404), (74, 356), (62, 294)], width=14, hand_r=18)
    kawaii_arm(s, [(474, 404), (526, 356), (538, 294)], width=14, hand_r=18)
    s.append(ribbon([(246, 574), (236, 654)], [15, 13], fill="white", sw=6.5))
    s.append(ribbon([(354, 574), (364, 654)], [15, 13], fill="white", sw=6.5))
    kawaii_foot(s, 224, 672, 38, 20, sw=6.8)
    kawaii_foot(s, 376, 672, 38, 20, sw=6.8)
    # 3D metallic coin rim & bright front disc face
    s.append(oval(300, 412, 188, 188, fill="white", sw=8.5))
    s.append(oval(300, 396, 188, 184, fill="white", sw=8.5))
    s.append(oval(300, 396, 152, 148, fill="white", sw=6.2))
    # Big friendly '+' plus-sign badge at top of battery!
    s.append(rrect(288, 274, 24, 64, 6, fill="white", sw=4.8))
    s.append(rrect(268, 294, 64, 24, 6, fill="white", sw=4.8))
    # Shiny gleam arc on left
    s.append(arc(300, 396, 124, 120, 150, 40, sw=5.0))
    # Adorable beaming kawaii face!
    kawaii_face(s, 300, 412, eye_dx=54, eye_r=20, left_eye="sparkle", mouth="big_smile")
    return s


# ===========================================================================
# 41–50: CUTE STORAGE & DRIVES
# ===========================================================================

def draw_41_smiling_usb_flash_drive_buddy():
    s = []
    kawaii_sparkle(s, 110, 148, 22)
    kawaii_sparkle(s, 492, 154, 22)
    kawaii_heart(s, 466, 228, 24)
    # Shiny metal USB Type-A connector head at top with classic 2 square holes!
    s.append(rrect(222, 114, 156, 136, 14, fill="white", sw=8.0))
    s.append(rrect(248, 144, 38, 42, 6, fill="white", sw=5.5))
    s.append(rrect(314, 144, 38, 42, 6, fill="white", sw=5.5))
    # Waving arms & cute stubby feet
    kawaii_arm(s, [(172, 414), (108, 372), (92, 310)], width=14, hand_r=18)
    kawaii_arm(s, [(428, 414), (492, 372), (508, 310)], width=14, hand_r=18)
    s.append(ribbon([(246, 610), (238, 666)], [14, 12], fill="white", sw=6.2))
    s.append(ribbon([(354, 610), (362, 666)], [14, 12], fill="white", sw=6.2))
    kawaii_foot(s, 226, 682, 36, 18, sw=6.5)
    kawaii_foot(s, 374, 682, 36, 18, sw=6.5)
    # Chunky rounded USB flash drive body
    s.append(rrect(168, 238, 264, 378, 52, fill="white", sw=8.5))
    # Cute decorative stripe & keychain hole at bottom!
    s.append(line(174, 528, 426, 528, sw=6.0))
    s.append(oval(300, 572, 24, 16, fill="white", sw=5.5))
    # Big adorable face in the middle!
    kawaii_face(s, 300, 382, eye_dx=56, eye_r=21, left_eye="sparkle", mouth="big_smile")
    return s


def draw_42_cap_wearing_thumb_drive_pal():
    s = []
    # Cute USB drive happily tipping its detached cap like a jaunty hat!
    kawaii_sparkle(s, 102, 152, 22)
    kawaii_sparkle(s, 502, 212, 20)
    # Tilted floating USB cap being lifted by right hand!
    s.append(poly([(338, 134), (464, 94), (502, 206), (376, 246)], fill="white", sw=7.8))
    s.append(line(354, 184, 480, 144, sw=5.0))
    # Right arm reaching up to hold the tipped cap!
    kawaii_arm(s, [(402, 384), (464, 322), (452, 228)], width=13, hand_r=17)
    # Left arm waving cheerfully on hip
    kawaii_arm(s, [(172, 412), (110, 444), (124, 504)], width=13, hand_r=17)
    # Exposed USB metal plug sticking straight up
    s.append(rrect(218, 178, 128, 106, 12, fill="white", sw=7.5))
    s.append(rrect(240, 204, 32, 34, 5, fill="white", sw=5.0))
    s.append(rrect(292, 204, 32, 34, 5, fill="white", sw=5.0))
    # Main cute USB body with angled grip stripes
    s.append(rrect(168, 276, 228, 342, 48, fill="white", sw=8.5))
    s.append(rrect(218, 536, 128, 38, 14, fill="white", sw=5.2))
    # Cute winking face!
    kawaii_face(s, 282, 410, eye_dx=48, eye_r=19, left_eye="sparkle", right_eye="wink_right", mouth="smile")
    # Cute little sneakers
    kawaii_foot(s, 226, 650, 36, 18, sw=6.5)
    kawaii_foot(s, 338, 650, 36, 18, sw=6.5)
    return s


def draw_43_cute_hard_disk_drive_hdd():
    s = []
    kawaii_sparkle(s, 92, 134, 22)
    kawaii_sparkle(s, 508, 134, 22)
    # Classic rectangular desktop Hard Disk Drive casing with corner screws!
    s.append(rrect(108, 124, 384, 526, 36, fill="white", sw=8.5))
    for sx, sy in ((140, 156), (460, 156), (140, 618), (460, 618)):
        s.append(oval(sx, sy, 14, 14, fill="white", sw=4.8))
    # Inner recessed platter bay
    s.append(rrect(136, 152, 328, 468, 24, fill="white", sw=5.8))
    # Big shiny circular spinning magnetic platter disc in upper half!
    s.append(oval(300, 326, 144, 144, fill="white", sw=7.5))
    s.append(oval(300, 326, 44, 44, fill="white", sw=5.5))
    # Shine reflection lines on platter
    s.append(arc(300, 326, 114, 114, 210, 45, sw=4.5))
    # Swinging read/write actuator arm pivoting from bottom-left!
    s.append(oval(188, 544, 36, 36, fill="white", sw=6.2))
    s.append(oval(188, 544, 15, 15, fill="white", sw=4.5))
    s.append(poly([(176, 514), (212, 526), (318, 424), (294, 404)], fill="white", sw=6.5))
    # Cute kawaii face on the lower-right control block + happy platter!
    kawaii_face(s, 300, 322, eye_dx=54, eye_r=17, left_eye="happy", mouth="big_smile", mouth_dy=54)
    # Little SATA connector teeth & feet at bottom
    s.append(rrect(256, 566, 162, 32, 8, fill="white", sw=5.0))
    kawaii_foot(s, 212, 676, 36, 18, sw=6.5)
    kawaii_foot(s, 388, 676, 36, 18, sw=6.5)
    return s


def draw_44_superfast_nvme_ssd_stick():
    s = []
    # Super-fast M.2 NVMe SSD memory stick zooming like a cute rocket!
    # Speed wind lines trailing behind left side
    s.append(line(58, 286, 152, 286, sw=5.5))
    s.append(line(46, 368, 126, 368, sw=5.5))
    s.append(line(64, 454, 152, 454, sw=5.5))
    kawaii_sparkle(s, 488, 166, 24)
    kawaii_sparkle(s, 144, 192, 20)
    # Flame turbo boost puff trailing from left edge!
    s.append(smooth_poly([
        (164, 326), (62, 310), (108, 364), (48, 406), (112, 444), (68, 492), (164, 474),
    ], fill="white", sw=7.0))
    # Sleek horizontal M.2 NVMe SSD circuit card
    s.append(rrect(152, 290, 368, 214, 24, fill="white", sw=8.5))
    # Gold M.2 connector fingers on right end with notch!
    s.append(rrect(476, 314, 62, 74, 8, fill="white", sw=6.5))
    s.append(rrect(476, 408, 62, 74, 8, fill="white", sw=6.5))
    for ty in (334, 354, 372, 428, 448, 466):
        s.append(line(482, ty, 532, ty, sw=3.8))
    # Left semicircular mounting screw notch
    s.append(oval(156, 397, 18, 18, fill="white", sw=5.5))
    # Controller chip & NAND chip label banner
    s.append(rrect(192, 318, 72, 158, 12, fill="white", sw=5.2))
    s.append(rrect(280, 318, 182, 158, 16, fill="white", sw=6.0))
    # Cute pilot/speedster goggles + big excited smile!
    kawaii_face(s, 370, 396, eye_dx=42, eye_r=17, left_eye="glasses", mouth="big_smile", mouth_dy=34)
    s.append(line(352, 394, 388, 394, sw=4.8))
    # Lightning bolt icon on left controller chip!
    s.append(poly([(228, 344), (210, 396), (230, 396), (218, 448), (252, 386), (232, 386), (246, 344)], fill="white", sw=4.2))
    return s


def draw_45_retro_floppy_disk_buddy():
    s = []
    kawaii_sparkle(s, 92, 134, 22)
    kawaii_heart(s, 504, 152, 26)
    # Cute waving arms tucked cleanly behind the floppy disk body!
    kawaii_arm(s, [(116, 412), (58, 366), (52, 306)], width=13, hand_r=17)
    kawaii_arm(s, [(486, 412), (542, 366), (548, 306)], width=13, hand_r=17)
    # Classic 3.5-inch square floppy disk with chamfered top-right corner!
    s.append(poly([
        (106, 164), (446, 164), (496, 214), (496, 594), (106, 594),
    ], fill="white", sw=8.5))
    # Sliding metal shutter at top
    s.append(rrect(190, 164, 212, 146, 12, fill="white", sw=7.0))
    s.append(rrect(322, 188, 48, 98, 8, fill="white", sw=5.5))
    # Tiny write-protect notch square in lower-left
    s.append(rrect(128, 536, 26, 26, 5, fill="white", sw=4.5))
    # Big ruled white label sticker on lower half with cute face!
    s.append(rrect(164, 342, 272, 232, 18, fill="white", sw=6.8))
    s.append(line(164, 386, 436, 386, sw=5.5))
    # Cute retro shoes
    kawaii_foot(s, 216, 624, 36, 18, sw=6.5)
    kawaii_foot(s, 384, 624, 36, 18, sw=6.5)
    # Sweet nostalgic kawaii face on the big label!
    kawaii_face(s, 300, 476, eye_dx=58, eye_r=20, left_eye="sparkle", mouth="smile")
    return s


def draw_46_tiny_sd_memory_card_pal():
    s = []
    kawaii_sparkle(s, 96, 166, 22)
    kawaii_sparkle(s, 504, 166, 22)
    # Iconic notched-corner SD memory card silhouette!
    s.append(poly([
        (146, 146), (382, 146), (464, 228), (464, 606), (146, 606),
    ], fill="white", sw=8.5))
    # Cute lock-switch slider notch on left side
    s.append(rrect(128, 256, 26, 66, 8, fill="white", sw=5.8))
    # Cute bow perched on top edge!
    kawaii_bow(s, 268, 146, scale=1.05, sw=6.0)
    # Top decorative band & big fillable sticker panel
    s.append(rrect(182, 242, 246, 326, 22, fill="white", sw=6.5))
    s.append(rrect(182, 242, 246, 68, 18, fill="white", sw=6.0))
    # Mini gold bar stripes on top band
    for gx in (212, 246, 280, 314, 348, 382):
        s.append(line(gx, 256, gx, 296, sw=4.8))
    # Little waving arms & happy shoes
    kawaii_arm(s, [(146, 434), (92, 392), (76, 334)], width=13, hand_r=17)
    kawaii_arm(s, [(464, 434), (518, 392), (534, 334)], width=13, hand_r=17)
    kawaii_foot(s, 226, 636, 36, 18, sw=6.5)
    kawaii_foot(s, 384, 636, 36, 18, sw=6.5)
    # Sweet kawaii face on SD card label!
    kawaii_face(s, 305, 436, eye_dx=54, eye_r=20, left_eye="sparkle", mouth="cat")
    return s


def draw_47_shiny_spinning_cd_dvd_disc_buddy():
    s = []
    # Musical notes & sparkles floating around shiny rainbow CD/DVD!
    kawaii_music_note(s, 96, 182, scale=1.15)
    kawaii_music_note(s, 488, 198, scale=1.1)
    kawaii_sparkle(s, 300, 118, 24)
    # Giant circular CD/DVD optical disc
    s.append(oval(300, 404, 214, 214, fill="white", sw=8.5))
    # Rainbow holographic wedge lines radiating from center ring!
    for ang in (215, 250, 35, 70):
        rad = math.radians(ang)
        s.append(line(300 + math.cos(rad) * 76, 404 + math.sin(rad) * 76,
                      300 + math.cos(rad) * 208, 404 + math.sin(rad) * 208, sw=4.8))
    # Inner plastic clamping ring & center spindle hole!
    s.append(oval(300, 404, 74, 74, fill="white", sw=6.5))
    s.append(oval(300, 404, 36, 36, fill="white", sw=6.0))
    # Adorable kawaii face straddling the shiny disc!
    kawaii_eye(s, 184, 384, r=20, style="sparkle")
    kawaii_eye(s, 416, 384, r=20, style="happy")
    s.append(oval(156, 420, 20, 12, fill="white", sw=3.5))
    s.append(oval(444, 420, 20, 12, fill="white", sw=3.5))
    s.append(arc(300, 504, 34, 26, 15, 150, sw=5.5))
    # Cute waving arms & boots
    kawaii_arm(s, [(96, 454), (54, 416), (48, 364)], width=12, hand_r=15)
    kawaii_arm(s, [(504, 454), (546, 416), (552, 364)], width=12, hand_r=15)
    kawaii_foot(s, 224, 646, 38, 19, sw=6.5)
    kawaii_foot(s, 376, 646, 38, 19, sw=6.5)
    return s


def draw_48_portable_external_drive_pal():
    s = []
    # Rugged pocket portable external drive with chunky corner bumpers & USB cable!
    kawaii_sparkle(s, 102, 146, 22)
    kawaii_heart(s, 496, 164, 24)
    # Plugged-in USB cable curving playfully from top edge!
    s.append(rrect(274, 156, 52, 46, 10, fill="white", sw=6.2))
    s.extend(open_curve([(300, 156), (300, 104), (366, 86), (432, 114), (456, 174)], sw=7.0))
    # Corner rubberized shockproof bumper guards
    for bx, by in ((118, 190), (416, 190), (118, 544), (416, 544)):
        s.append(rrect(bx, by, 66, 66, 18, fill="white", sw=7.0))
    # Main sleek rugged portable drive shell
    s.append(rrect(134, 206, 332, 388, 34, fill="white", sw=8.5))
    # Textured grip diagonal/horizontal accent panel on lower third
    s.append(rrect(164, 488, 272, 74, 16, fill="white", sw=5.8))
    for gy in (510, 536):
        s.append(line(192, gy, 408, gy, sw=4.5))
    # Tiny glowing status LED dot at top-right
    s.append(oval(420, 248, 12, 12, fill="white", sw=4.5))
    # Happy waving arms & sneakers
    kawaii_arm(s, [(134, 392), (76, 356), (64, 298)], width=13, hand_r=17)
    kawaii_arm(s, [(466, 392), (524, 356), (536, 298)], width=13, hand_r=17)
    kawaii_foot(s, 222, 628, 36, 18, sw=6.5)
    kawaii_foot(s, 378, 628, 36, 18, sw=6.5)
    # Adorable smiling face!
    kawaii_face(s, 300, 356, eye_dx=58, eye_r=21, left_eye="sparkle", mouth="big_smile")
    return s


def draw_49_smiling_cloud_storage_pal():
    s = []
    # Giant fluffy Cloud Storage buddy floating in the sky with upload arrow & stars!
    kawaii_sparkle(s, 96, 188, 24)
    kawaii_sparkle(s, 504, 178, 22)
    kawaii_sparkle(s, 146, 616, 20)
    kawaii_sparkle(s, 464, 622, 22)
    # Little hugging cloud arms tucked cleanly behind the fluffy cloud belly!
    kawaii_arm(s, [(174, 456), (196, 542), (248, 574)], width=13, hand_r=17)
    kawaii_arm(s, [(426, 456), (404, 542), (352, 574)], width=13, hand_r=17)
    # Giant fluffy hero cloud body
    kawaii_cloud(s, 300, 384, scale=3.45, sw=8.5)
    # Cute big upward upload arrow badge tucked warmly below cloud!
    s.append(poly([
        (300, 488), (366, 560), (328, 560), (328, 654),
        (272, 654), (272, 560), (234, 560),
    ], fill="white", sw=7.5))
    # Little mitten hands resting right on the upload arrow sides!
    s.append(oval(248, 574, 17, 16, fill="white", sw=5.5))
    s.append(oval(352, 574, 17, 16, fill="white", sw=5.5))
    # Super sweet beaming kawaii cloud face!
    kawaii_face(s, 300, 366, eye_dx=72, eye_r=22, left_eye="sparkle", mouth="cat")
    return s


def draw_50_cute_backup_folder_buddy():
    s = []
    # Adorable tabbed computer file folder popping open with smiling papers & hearts!
    kawaii_heart(s, 134, 166, 26)
    kawaii_sparkle(s, 488, 168, 22)
    # Back folder flap with classic top-left file tab
    s.append(smooth_poly([
        (96, 202), (266, 202), (298, 246), (504, 246),
        (504, 588), (96, 588),
    ], fill="white", sw=8.5))
    # Two crisp paper sheets peeking cheerfully out of the folder!
    s.append(rrect(144, 176, 178, 170, 14, fill="white", sw=6.2))
    s.append(line(170, 214, 294, 214, sw=4.5))
    s.append(line(170, 244, 264, 244, sw=4.5))
    s.append(rrect(288, 194, 178, 164, 14, fill="white", sw=6.2))
    s.append(poly(star_pts(376, 244, 24, 11, 5, -90), fill="white", sw=4.5))
    # Front folder pocket flap (slightly wider at top so it feels 3D & open!)
    s.append(smooth_poly([
        (78, 294), (522, 294), (504, 594), (96, 594),
    ], fill="white", sw=8.5))
    # Cute waving arms & stubby feet
    kawaii_arm(s, [(90, 444), (48, 396), (54, 340)], width=12, hand_r=16)
    kawaii_arm(s, [(510, 444), (552, 396), (546, 340)], width=12, hand_r=16)
    kawaii_foot(s, 216, 628, 36, 18, sw=6.5)
    kawaii_foot(s, 384, 628, 36, 18, sw=6.5)
    # Super happy smiling folder face!
    kawaii_face(s, 300, 442, eye_dx=68, eye_r=22, left_eye="sparkle", mouth="big_smile")
    return s


PART_1B_ITEMS = [
    ("Gaming Mouse with Glowing Wheel", "Cute Mice & Keyboards", draw_26_gaming_mouse_glowing_wheel),
    ("Smiling Trackpad Touch Pal", "Cute Mice & Keyboards", draw_27_smiling_trackpad_touch_pal),
    ("Cute Numeric Keypad Buddy", "Cute Mice & Keyboards", draw_28_cute_numeric_keypad_buddy),
    ("Ergonomic Wave Keyboard Buddy", "Cute Mice & Keyboards", draw_29_ergonomic_wave_keyboard_buddy),
    ("Mouse on Cloud Mousepad", "Cute Mice & Keyboards", draw_30_mouse_on_cloud_mousepad),
    ("Genius CPU Microchip Buddy", "Cute CPU & Computer Brains", draw_31_genius_cpu_microchip_buddy),
    ("Crowned King Processor Chip", "Cute CPU & Computer Brains", draw_32_crowned_king_processor_chip),
    ("Smiling RAM Memory Stick Twins", "Cute CPU & Computer Brains", draw_33_smiling_ram_memory_stick_twins),
    ("Spinning Rainbow Cooling Fan", "Cute CPU & Computer Brains", draw_34_spinning_rainbow_cooling_fan_buddy),
    ("Cute Graphics Card GPU Hero", "Cute CPU & Computer Brains", draw_35_cute_graphics_card_gpu_hero),
    ("Friendly Motherboard City Buddy", "Cute CPU & Computer Brains", draw_36_friendly_motherboard_city_buddy),
    ("Happy Power Supply Box PSU", "Cute CPU & Computer Brains", draw_37_happy_power_supply_box_psu),
    ("Tiny Thermal Paste Tube Pal", "Cute CPU & Computer Brains", draw_38_tiny_thermal_paste_tube_pal),
    ("Smiling Heat-Sink Fin Tower", "Cute CPU & Computer Brains", draw_39_smiling_heatsink_fin_tower),
    ("Little CMOS Coin Battery Pal", "Cute CPU & Computer Brains", draw_40_little_cmos_coin_battery_pal),
    ("Smiling USB Flash Drive Buddy", "Cute Storage & Drives", draw_41_smiling_usb_flash_drive_buddy),
    ("Cap-Wearing Thumb Drive Pal", "Cute Storage & Drives", draw_42_cap_wearing_thumb_drive_pal),
    ("Cute Hard Disk Drive HDD Buddy", "Cute Storage & Drives", draw_43_cute_hard_disk_drive_hdd),
    ("Super-Fast NVMe SSD Stick Pal", "Cute Storage & Drives", draw_44_superfast_nvme_ssd_stick),
    ("Retro Floppy Disk Buddy", "Cute Storage & Drives", draw_45_retro_floppy_disk_buddy),
    ("Tiny SD Memory Card Pal", "Cute Storage & Drives", draw_46_tiny_sd_memory_card_pal),
    ("Shiny Spinning CD/DVD Buddy", "Cute Storage & Drives", draw_47_shiny_spinning_cd_dvd_disc_buddy),
    ("Portable External Drive Pal", "Cute Storage & Drives", draw_48_portable_external_drive_pal),
    ("Smiling Cloud Storage Fluffy Pal", "Cute Storage & Drives", draw_49_smiling_cloud_storage_pal),
    ("Cute Backup Folder Buddy", "Cute Storage & Drives", draw_50_cute_backup_folder_buddy),
]
