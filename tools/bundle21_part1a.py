#!/usr/bin/env python3
"""
Color Fill Bundle 21: Cute Computers & Tech Buddies (Normal Level — Part 1A, Drawings 1–25).

Adorable kawaii computer parts & tech buddies designed for kids and classroom smart-boards:
- Bold, crisp black outlines (sw = 5..8)
- Big, open, easy-to-tap flood-fill areas
- Kawaii sparkly eyes, rosy fillable blush cheeks, sweet smiles, tiny arms/feet & charms
- Zero border clipping (all shapes comfortably inside x=30..570, y=35..765)
- 100% compatible with Android's BundleOneDrawingEngine.kt
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_sea_creatures_part1 import (
    W,
    H,
    oval,
    rrect,
    poly,
    line,
    arc,
    rot_oval,
    rot_oval_pts,
    smooth_poly,
    catmull_open,
    ribbon_pts,
    star_pts,
    reg_poly,
)


# ---------------------------------------------------------------------------
# Kawaii & Geometry Helpers
# ---------------------------------------------------------------------------

def rect(x, y, w, h, fill="white", sw=6.0):
    """Sharp closed rectangle as 4-vertex polygon (PIL-safe & Android-safe)."""
    return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=fill, sw=sw)


def ribbon(centerline, half_widths, fill="white", sw=6.0):
    return poly(ribbon_pts(centerline, half_widths), fill=fill, sw=sw)


def open_curve(ctrl, sw=5.5, steps=6):
    pts = catmull_open(ctrl, steps=steps)
    return [line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=sw) for i in range(len(pts) - 1)]


def kawaii_eye(s, cx, cy, r=15, style="sparkle"):
    """Adorable kawaii eye variants."""
    if style == "sparkle":
        s.append(oval(cx, cy, r, r * 1.12, fill="#111111", sw=0))
        s.append(oval(cx - r * 0.30, cy - r * 0.32, r * 0.36, r * 0.36, fill="white", sw=0))
        s.append(oval(cx + r * 0.28, cy + r * 0.30, r * 0.17, r * 0.17, fill="white", sw=0))
    elif style == "happy":
        s.append(arc(cx, cy + r * 0.25, r * 1.05, r * 0.9, 195, 150, sw=5.5))
    elif style == "sleepy":
        s.append(arc(cx, cy - r * 0.15, r * 1.05, r * 0.72, 15, 150, sw=5.0))
        s.append(line(cx - r * 0.75, cy + r * 0.3, cx - r * 1.05, cy + r * 0.55, sw=3.5))
        s.append(line(cx + r * 0.75, cy + r * 0.3, cx + r * 1.05, cy + r * 0.55, sw=3.5))
    elif style == "wink_left":
        s.append(line(cx - r * 0.85, cy - r * 0.55, cx + r * 0.75, cy, sw=5.5))
        s.append(line(cx - r * 0.85, cy + r * 0.55, cx + r * 0.75, cy, sw=5.5))
    elif style == "wink_right":
        s.append(line(cx + r * 0.85, cy - r * 0.55, cx - r * 0.75, cy, sw=5.5))
        s.append(line(cx + r * 0.85, cy + r * 0.55, cx - r * 0.75, cy, sw=5.5))
    elif style == "star":
        s.append(poly(star_pts(cx, cy, r * 1.25, r * 0.52, 4, -90), fill="#111111", sw=0))
        s.append(oval(cx, cy, r * 0.28, r * 0.28, fill="white", sw=0))
    elif style == "glasses":
        s.append(oval(cx, cy, r * 1.55, r * 1.45, fill="white", sw=5.0))
        s.append(oval(cx, cy, r * 0.82, r * 0.9, fill="#111111", sw=0))
        s.append(oval(cx - r * 0.24, cy - r * 0.26, r * 0.28, r * 0.28, fill="white", sw=0))


def kawaii_face(s, cx, cy, eye_dx=46, eye_r=15, left_eye="sparkle", right_eye=None,
                mouth="smile", blush=True, mouth_dy=None):
    """Complete adorable kawaii face with fillable rosy blush cheeks."""
    if right_eye is None:
        right_eye = left_eye
    kawaii_eye(s, cx - eye_dx, cy, r=eye_r, style=left_eye)
    kawaii_eye(s, cx + eye_dx, cy, r=eye_r, style=right_eye)
    if blush:
        bx = eye_dx + eye_r * 1.28
        by = cy + eye_r * 1.48
        s.append(oval(cx - bx, by, eye_r * 0.82, eye_r * 0.46, fill="white", sw=3.2))
        s.append(oval(cx + bx, by, eye_r * 0.82, eye_r * 0.46, fill="white", sw=3.2))
    my = cy + (mouth_dy if mouth_dy is not None else eye_r * 0.95)
    if mouth == "smile":
        s.append(arc(cx, my - 4, eye_r * 1.15, eye_r * 0.95, 20, 140, sw=5.0))
    elif mouth == "big_smile":
        pts = [(cx - eye_r * 1.35, my - 2), (cx + eye_r * 1.35, my - 2)]
        for k in range(9):
            a = math.radians(15 + k * (150.0 / 8.0))
            pts.append((cx + math.cos(a) * eye_r * 1.35, my - 2 + math.sin(a) * eye_r * 1.35))
        s.append(poly(pts, fill="white", sw=4.8))
    elif mouth == "cat":
        s.append(arc(cx - eye_r * 0.55, my - 2, eye_r * 0.55, eye_r * 0.52, 10, 165, sw=4.6))
        s.append(arc(cx + eye_r * 0.55, my - 2, eye_r * 0.55, eye_r * 0.52, 5, 165, sw=4.6))
    elif mouth == "o":
        s.append(oval(cx, my + 4, eye_r * 0.55, eye_r * 0.65, fill="white", sw=4.5))
    elif mouth == "sleepy":
        s.append(oval(cx, my + 4, eye_r * 0.42, eye_r * 0.48, fill="white", sw=4.0))
    elif mouth == "tongue":
        s.append(arc(cx, my - 5, eye_r * 1.1, eye_r * 0.8, 20, 140, sw=4.8))
        s.append(oval(cx, my + eye_r * 0.48, eye_r * 0.48, eye_r * 0.42, fill="white", sw=4.0))


def kawaii_heart(s, cx, cy, r=20, sw=5.0):
    """Plump closed flood-fillable heart."""
    pts = []
    for k in range(28):
        t = 2.0 * math.pi * k / 28.0
        x = 16.0 * (math.sin(t) ** 3)
        y = -(13.0 * math.cos(t) - 5.0 * math.cos(2 * t) - 2.0 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((cx + x * (r / 16.0), cy + y * (r / 16.0)))
    s.append(poly(pts, fill="white", sw=sw))


def kawaii_sparkle(s, cx, cy, r=18, sw=4.8):
    """Crisp 4-point kawaii twinkle star."""
    s.append(poly(star_pts(cx, cy, r, r * 0.36, 4, -90), fill="white", sw=sw))


def kawaii_bow(s, cx, cy, scale=1.0, sw=5.0):
    """Cute puffy ribbon bow with two loops, knot & tails."""
    r = scale
    s.append(smooth_poly([
        (cx - 8 * r, cy - 4 * r), (cx - 46 * r, cy - 26 * r),
        (cx - 52 * r, cy + 4 * r), (cx - 42 * r, cy + 24 * r),
        (cx - 8 * r, cy + 8 * r),
    ], fill="white", sw=sw))
    s.append(smooth_poly([
        (cx + 8 * r, cy - 4 * r), (cx + 46 * r, cy - 26 * r),
        (cx + 52 * r, cy + 4 * r), (cx + 42 * r, cy + 24 * r),
        (cx + 8 * r, cy + 8 * r),
    ], fill="white", sw=sw))
    s.append(oval(cx, cy + 2 * r, 14 * r, 13 * r, fill="white", sw=sw))
    s.append(line(cx - 18 * r, cy + 2 * r, cx - 32 * r, cy - 2 * r, sw=max(3.0, sw - 1.5)))
    s.append(line(cx + 18 * r, cy + 2 * r, cx + 32 * r, cy - 2 * r, sw=max(3.0, sw - 1.5)))


def kawaii_crown(s, cx, cy, w=88, h=46, sw=5.5):
    """Cute tiny royal crown with round pearl tips."""
    hw = w * 0.5
    pts = [
        (cx - hw * 0.85, cy + h * 0.45),
        (cx - hw, cy - h * 0.40),
        (cx - hw * 0.42, cy + h * 0.02),
        (cx, cy - h * 0.55),
        (cx + hw * 0.42, cy + h * 0.02),
        (cx + hw, cy - h * 0.40),
        (cx + hw * 0.85, cy + h * 0.45),
    ]
    s.append(poly(pts, fill="white", sw=sw))
    s.append(rrect(cx - hw * 0.88, cy + h * 0.32, w * 0.88, h * 0.24, 6, fill="white", sw=sw))
    for px, py in ((cx - hw, cy - h * 0.44), (cx, cy - h * 0.60), (cx + hw, cy - h * 0.44)):
        s.append(oval(px, py, 8, 8, fill="white", sw=sw * 0.85))


def kawaii_cloud(s, cx, cy, scale=1.0, sw=5.5):
    """Fluffy smooth cloud puff."""
    r = scale
    pts = [
        (cx - 64 * r, cy + 20 * r),
        (cx - 72 * r, cy - 4 * r),
        (cx - 50 * r, cy - 26 * r),
        (cx - 24 * r, cy - 22 * r),
        (cx - 4 * r, cy - 42 * r),
        (cx + 26 * r, cy - 38 * r),
        (cx + 42 * r, cy - 18 * r),
        (cx + 68 * r, cy - 12 * r),
        (cx + 66 * r, cy + 20 * r),
    ]
    s.append(smooth_poly(pts, fill="white", sw=sw))


def kawaii_arm(s, pts, width=13, sw=5.5, hand_r=15):
    """Plump cartoon noodle arm ending in a round mitten hand."""
    widths = [width * (0.95 - 0.1 * i / max(1, len(pts) - 1)) for i in range(len(pts))]
    s.append(ribbon(pts, widths, fill="white", sw=sw))
    ex, ey = pts[-1]
    s.append(oval(ex, ey, hand_r, hand_r * 0.95, fill="white", sw=sw))


def kawaii_foot(s, cx, cy, rx=26, ry=15, sw=5.5):
    """Cute stubby rounded shoe/foot."""
    s.append(oval(cx, cy, rx, ry, fill="white", sw=sw))


def kawaii_zzz(s, x, y, scale=1.0, sw=4.8):
    """Floating sleepy Zzz letters."""
    for idx, (dx, dy, sz) in enumerate([(0, 0, 16), (26, -30, 22), (58, -66, 28)]):
        zx, zy, z = x + dx * scale, y + dy * scale, sz * scale
        s.append(line(zx - z * 0.5, zy - z * 0.5, zx + z * 0.5, zy - z * 0.5, sw=sw))
        s.append(line(zx + z * 0.5, zy - z * 0.5, zx - z * 0.5, zy + z * 0.5, sw=sw))
        s.append(line(zx - z * 0.5, zy + z * 0.5, zx + z * 0.5, zy + z * 0.5, sw=sw))


def kawaii_music_note(s, x, y, scale=1.0, sw=4.8):
    r = scale
    s.append(rot_oval(x, y, 13 * r, 10 * r, -20, fill="white", sw=sw))
    s.append(line(x + 11 * r, y - 2 * r, x + 11 * r, y - 42 * r, sw=sw))
    s.append(poly([
        (x + 11 * r, y - 42 * r),
        (x + 30 * r, y - 32 * r),
        (x + 28 * r, y - 20 * r),
        (x + 11 * r, y - 30 * r),
    ], fill="white", sw=sw * 0.9))


# ===========================================================================
# 01–10: CUTE MONITORS & SCREENS
# ===========================================================================

def draw_01_smiling_desktop_monitor():
    s = []
    # Background sparkles & heart
    kawaii_sparkle(s, 96, 138, 22)
    kawaii_sparkle(s, 514, 152, 18)
    kawaii_heart(s, 300, 126, 26)
    # Waving stubby arms behind monitor
    kawaii_arm(s, [(112, 396), (72, 360), (62, 304)], width=13, hand_r=17)
    kawaii_arm(s, [(488, 396), (528, 360), (538, 304)], width=13, hand_r=17)
    # Stand neck & wide curved base
    s.append(poly([(264, 520), (336, 520), (350, 628), (250, 628)], fill="white", sw=7.0))
    s.append(rrect(164, 622, 272, 38, 18, fill="white", sw=7.5))
    # Cute little shoes under stand
    kawaii_foot(s, 226, 672, 32, 16, sw=6.5)
    kawaii_foot(s, 374, 672, 32, 16, sw=6.5)
    # Main chunky monitor bezel
    s.append(rrect(94, 198, 412, 336, 34, fill="white", sw=8.0))
    # Inner screen display
    s.append(rrect(126, 228, 348, 244, 20, fill="white", sw=6.5))
    # Bottom chin power button & status dots
    s.append(oval(300, 504, 13, 13, fill="white", sw=4.8))
    s.append(oval(426, 504, 7, 7, fill="white", sw=3.8))
    s.append(oval(448, 504, 7, 7, fill="white", sw=3.8))
    # Glossy corner highlight on screen
    s.append(rot_oval(162, 260, 18, 8, -32, fill="white", sw=3.5))
    # Super cute kawaii face on screen!
    kawaii_face(s, 300, 344, eye_dx=64, eye_r=20, left_eye="sparkle", mouth="big_smile")
    return s


def draw_02_sleepy_crt_retro_monitor():
    s = []
    # Sleepy Zzz & crescent moon bubble
    kawaii_zzz(s, 424, 166, scale=1.05)
    kawaii_sparkle(s, 102, 152, 20)
    # Chunky 3D retro CRT back housing
    s.append(rrect(134, 174, 332, 86, 28, fill="white", sw=7.5))
    for vx in range(180, 425, 28):
        s.append(line(vx, 194, vx, 224, sw=4.5))
    # Swivel pedestal base
    s.append(poly([(214, 574), (386, 574), (414, 646), (186, 646)], fill="white", sw=7.5))
    s.append(rrect(152, 642, 296, 44, 16, fill="white", sw=7.5))
    # Big boxy vintage CRT front frame
    s.append(rrect(94, 224, 412, 366, 36, fill="white", sw=8.0))
    # Curved retro glass screen
    s.append(smooth_poly([
        (146, 264), (300, 254), (454, 264),
        (466, 386), (454, 502),
        (300, 512), (146, 502), (134, 386),
    ], fill="white", sw=6.8))
    # Retro rotary knobs & chunky square power switch on lower bezel
    s.append(oval(162, 548, 17, 17, fill="white", sw=5.0))
    s.append(line(162, 536, 162, 548, sw=4.0))
    s.append(oval(210, 548, 17, 17, fill="white", sw=5.0))
    s.append(line(210, 548, 220, 540, sw=4.0))
    s.append(rrect(410, 534, 44, 28, 7, fill="white", sw=5.0))
    # Sleepy cozy face
    kawaii_face(s, 300, 382, eye_dx=64, eye_r=22, left_eye="sleepy", mouth="sleepy")
    # Cute little sleeping cap on top-left corner!
    s.append(smooth_poly([
        (104, 234), (136, 146), (222, 134), (244, 206), (176, 232),
    ], fill="white", sw=6.5))
    s.append(oval(104, 236, 20, 20, fill="white", sw=5.5))
    return s


def draw_03_cat_ear_gaming_monitor():
    s = []
    kawaii_sparkle(s, 72, 148, 18)
    kawaii_sparkle(s, 528, 148, 18)
    kawaii_heart(s, 300, 126, 22)
    # Fluffy cat ears mounted on top of monitor!
    s.append(smooth_poly([(128, 234), (108, 108), (224, 190)], fill="white", sw=7.5))
    s.append(smooth_poly([(144, 214), (132, 146), (196, 192)], fill="white", sw=5.2))
    s.append(smooth_poly([(472, 234), (492, 108), (376, 190)], fill="white", sw=7.5))
    s.append(smooth_poly([(456, 214), (468, 146), (404, 192)], fill="white", sw=5.2))
    # V-shaped gaming monitor stand legs
    s.append(poly([(270, 534), (330, 534), (338, 616), (262, 616)], fill="white", sw=7.0))
    s.append(poly([(268, 600), (138, 666), (168, 688), (300, 632), (432, 688), (462, 666), (332, 600)], fill="white", sw=7.5))
    # Monitor body
    s.append(rrect(88, 214, 424, 330, 32, fill="white", sw=8.0))
    s.append(rrect(118, 244, 364, 248, 20, fill="white", sw=6.5))
    # Cute cat whiskers on sides of bezel!
    for dy in (-14, 8, 30):
        s.append(line(56, 370 + dy, 96, 376 + dy * 0.7, sw=5.5))
        s.append(line(544, 370 + dy, 504, 376 + dy * 0.7, sw=5.5))
    # Cute cat-mouth kawaii face!
    kawaii_face(s, 300, 360, eye_dx=66, eye_r=21, left_eye="sparkle", mouth="cat")
    # Cute little cat paws resting on bottom edge
    for px in (212, 388):
        s.append(oval(px, 538, 32, 22, fill="white", sw=6.0))
        s.append(line(px - 10, 524, px - 10, 542, sw=4.0))
        s.append(line(px + 10, 524, px + 10, 542, sw=4.0))
    return s


def draw_04_twin_screen_bestie_monitors():
    s = []
    # Big floating love heart between the twin monitors!
    kawaii_heart(s, 300, 174, 38, sw=6.2)
    kawaii_sparkle(s, 96, 170, 18)
    kawaii_sparkle(s, 504, 170, 18)
    # Shared wide desk stand bar
    s.append(rrect(110, 616, 380, 36, 16, fill="white", sw=7.0))
    s.append(rect(164, 526, 36, 94, fill="white", sw=6.5))
    s.append(rect(400, 526, 36, 94, fill="white", sw=6.5))
    # Left monitor slightly angled
    s.append(poly([(56, 254), (278, 274), (278, 528), (56, 544)], fill="white", sw=7.5))
    s.append(poly([(78, 280), (256, 296), (256, 496), (78, 508)], fill="white", sw=5.8))
    # Right monitor slightly angled
    s.append(poly([(322, 274), (544, 254), (544, 544), (322, 528)], fill="white", sw=7.5))
    s.append(poly([(344, 296), (522, 280), (522, 508), (344, 496)], fill="white", sw=5.8))
    # Little arms holding hands in the middle!
    s.append(ribbon([(274, 424), (300, 444), (326, 424)], [11, 11, 11], fill="white", sw=5.5))
    s.append(oval(300, 444, 16, 15, fill="white", sw=5.0))
    # Left screen happy face (winking!)
    kawaii_face(s, 168, 392, eye_dx=36, eye_r=14, left_eye="sparkle", right_eye="happy", mouth="smile")
    # Right screen happy face (bow on top!)
    kawaii_bow(s, 474, 258, scale=0.82, sw=5.0)
    kawaii_face(s, 432, 392, eye_dx=36, eye_r=14, left_eye="happy", right_eye="sparkle", mouth="cat")
    return s


def draw_05_heart_screen_vertical_monitor():
    s = []
    # Vertical portrait coding/design monitor
    kawaii_heart(s, 112, 200, 24)
    kawaii_heart(s, 492, 260, 20)
    kawaii_sparkle(s, 488, 154, 20)
    # Stand
    s.append(rect(270, 566, 60, 84, fill="white", sw=7.0))
    s.append(rrect(192, 646, 216, 38, 18, fill="white", sw=7.5))
    # Tall portrait monitor frame
    s.append(rrect(164, 128, 272, 448, 32, fill="white", sw=8.0))
    s.append(rrect(192, 158, 216, 368, 18, fill="white", sw=6.2))
    # Ribbon bow perched on top-right corner
    kawaii_bow(s, 404, 134, scale=0.95, sw=5.5)
    # Big heart banner on upper screen
    kawaii_heart(s, 300, 246, 48, sw=5.8)
    # Sweet kawaii face below heart
    kawaii_face(s, 300, 396, eye_dx=46, eye_r=16, left_eye="sparkle", mouth="smile")
    # Power heart-dot on chin
    s.append(oval(300, 550, 11, 11, fill="white", sw=4.5))
    # Little happy feet
    kawaii_foot(s, 236, 694, 28, 14, sw=5.8)
    kawaii_foot(s, 364, 694, 28, 14, sw=5.8)
    return s


def draw_06_ultrawide_curved_monitor():
    s = []
    kawaii_sparkle(s, 110, 174, 22)
    kawaii_sparkle(s, 492, 174, 22)
    kawaii_sparkle(s, 300, 142, 24)
    # Cute kicking feet & stand
    s.append(poly([(268, 504), (332, 504), (354, 602), (246, 602)], fill="white", sw=7.0))
    s.append(rrect(182, 598, 236, 36, 16, fill="white", sw=7.5))
    kawaii_foot(s, 216, 650, 30, 15, sw=6.0)
    kawaii_foot(s, 384, 650, 30, 15, sw=6.0)
    # Curved panoramic ultrawide outer shell (gentle inward curve)
    s.append(smooth_poly([
        (48, 238), (170, 260), (300, 268), (430, 260), (552, 238),
        (556, 376), (552, 514),
        (430, 496), (300, 490), (170, 496), (48, 514),
        (44, 376),
    ], fill="white", sw=8.0))
    # Curved inner display screen
    s.append(smooth_poly([
        (74, 268), (182, 284), (300, 290), (418, 284), (526, 268),
        (528, 376), (526, 480),
        (418, 468), (300, 464), (182, 468), (74, 480),
        (72, 376),
    ], fill="white", sw=6.2))
    # Side mini app cards inside ultrawide screen
    s.append(rrect(94, 316, 62, 118, 12, fill="white", sw=4.5))
    s.append(line(108, 344, 142, 344, sw=4.0))
    s.append(line(108, 368, 142, 368, sw=4.0))
    s.append(line(108, 392, 134, 392, sw=4.0))
    s.append(rrect(444, 316, 62, 118, 12, fill="white", sw=4.5))
    s.append(oval(475, 356, 16, 16, fill="white", sw=4.0))
    s.append(line(458, 396, 492, 396, sw=4.0))
    # Big joyful starry face in the center!
    kawaii_face(s, 300, 368, eye_dx=62, eye_r=19, left_eye="star", mouth="big_smile")
    return s


def draw_07_pen_display_drawing_tablet():
    s = []
    kawaii_sparkle(s, 96, 148, 20)
    kawaii_sparkle(s, 508, 162, 18)
    # Rear angled easel stand legs
    s.append(poly([(136, 520), (112, 624), (154, 624), (182, 520)], fill="white", sw=6.5))
    s.append(poly([(464, 520), (488, 624), (446, 624), (418, 520)], fill="white", sw=6.5))
    # Main artist display slab
    s.append(rrect(68, 210, 434, 326, 30, fill="white", sw=8.0))
    # Express shortcut keys & scroll wheel on left bezel!
    s.append(oval(104, 372, 22, 22, fill="white", sw=5.0))
    s.append(oval(104, 372, 9, 9, fill="white", sw=3.5))
    for ky in (254, 294, 424, 464):
        s.append(rrect(88, ky, 32, 24, 6, fill="white", sw=4.2))
    # Active drawing screen
    s.append(rrect(144, 238, 330, 268, 18, fill="white", sw=6.2))
    # Cute face on pen display
    kawaii_face(s, 308, 366, eye_dx=58, eye_r=19, left_eye="sparkle", mouth="tongue")
    # Cute smiling stylus pen leaning happily on the right!
    s.append(poly([
        (468, 594), (534, 310), (558, 316), (492, 600),
    ], fill="white", sw=6.5))
    # Stylus cone tip & eraser cap
    s.append(poly([(468, 594), (492, 600), (470, 636)], fill="white", sw=6.0))
    s.append(rot_oval(548, 308, 14, 12, 14, fill="white", sw=5.5))
    # Mini smiling face on stylus!
    s.append(oval(516, 444, 4.5, 4.5, fill="#111111", sw=0))
    s.append(oval(528, 448, 4.5, 4.5, fill="#111111", sw=0))
    # Little decorative doodle swirl drawn at bottom-left
    s.extend(open_curve([(110, 656), (170, 634), (240, 670), (318, 638), (390, 666)], sw=5.5))
    return s


def draw_08_classroom_smartboard_buddy():
    s = []
    # Top wall mount brackets
    s.append(rrect(136, 152, 42, 46, 10, fill="white", sw=6.5))
    s.append(rrect(422, 152, 42, 46, 10, fill="white", sw=6.5))
    # Giant classroom smart-board frame
    s.append(rrect(54, 186, 492, 366, 26, fill="white", sw=8.0))
    s.append(rrect(80, 212, 440, 294, 14, fill="white", sw=6.2))
    # Interactive pen tray along bottom
    s.append(rrect(108, 548, 384, 44, 14, fill="white", sw=7.0))
    # Three chunky colorful markers + eraser on tray!
    for mx in (152, 224, 296):
        s.append(rrect(mx, 534, 54, 24, 9, fill="white", sw=5.0))
        s.append(line(mx + 14, 534, mx + 14, 558, sw=4.0))
    s.append(rrect(384, 526, 76, 32, 8, fill="white", sw=5.5))
    # Cute waving teacher arms holding a pointer stick!
    kawaii_arm(s, [(62, 388), (44, 446), (72, 492)], width=12, hand_r=15)
    kawaii_arm(s, [(538, 388), (558, 446), (528, 492)], width=12, hand_r=15)
    # Little classroom doodles in corners of screen (star & tiny heart)
    kawaii_sparkle(s, 134, 264, 22, sw=4.5)
    kawaii_heart(s, 466, 268, 22, sw=4.5)
    # Joyful smiling smart-board face
    kawaii_face(s, 300, 356, eye_dx=68, eye_r=21, left_eye="happy", mouth="big_smile")
    # Cute little stand wheels underneath
    s.append(rect(164, 592, 28, 72, fill="white", sw=6.2))
    s.append(rect(408, 592, 28, 72, fill="white", sw=6.2))
    s.append(oval(178, 676, 22, 22, fill="white", sw=6.0))
    s.append(oval(422, 676, 22, 22, fill="white", sw=6.0))
    return s


def draw_09_pixel_arcade_monitor_buddy():
    s = []
    kawaii_sparkle(s, 96, 136, 20)
    kawaii_sparkle(s, 508, 136, 20)
    # Mini retro tabletop arcade monitor cabinet
    s.append(poly([
        (134, 128), (466, 128), (484, 214), (484, 468),
        (526, 534), (526, 646), (74, 646), (74, 534),
        (116, 468), (116, 214),
    ], fill="white", sw=8.0))
    # Marquee header banner with 3 little stars
    s.append(rrect(152, 148, 296, 56, 12, fill="white", sw=6.0))
    for sx in (216, 300, 384):
        s.append(poly(star_pts(sx, 176, 16, 7, 5, -90), fill="white", sw=4.2))
    # Recessed game screen
    s.append(rrect(144, 226, 312, 222, 20, fill="white", sw=6.8))
    # Cute excited gamer face!
    kawaii_face(s, 300, 336, eye_dx=58, eye_r=19, left_eye="star", mouth="big_smile")
    # Control deck shelf divider
    s.append(line(116, 468, 484, 468, sw=6.5))
    s.append(line(74, 548, 526, 548, sw=6.5))
    # Joystick on left of control deck
    s.append(oval(184, 514, 30, 14, fill="white", sw=5.0))
    s.append(rect(176, 464, 16, 50, fill="white", sw=5.0))
    s.append(oval(184, 456, 24, 24, fill="white", sw=6.0))
    # Big chunky tappable arcade buttons on right!
    s.append(oval(338, 512, 22, 15, fill="white", sw=5.5))
    s.append(oval(402, 500, 22, 15, fill="white", sw=5.5))
    s.append(oval(452, 520, 20, 14, fill="white", sw=5.5))
    # Coin slot panel on front apron
    s.append(rrect(246, 568, 108, 58, 10, fill="white", sw=5.5))
    s.append(rrect(266, 584, 26, 28, 5, fill="white", sw=4.2))
    s.append(rrect(308, 584, 26, 28, 5, fill="white", sw=4.2))
    # Little stubby feet
    kawaii_foot(s, 174, 668, 34, 16, sw=6.5)
    kawaii_foot(s, 426, 668, 34, 16, sw=6.5)
    return s


def draw_10_mini_pocket_monitor_pal():
    s = []
    # Fluffy clouds & sparkles around portable screen buddy
    kawaii_cloud(s, 148, 176, scale=0.85, sw=5.5)
    kawaii_cloud(s, 456, 198, scale=0.78, sw=5.5)
    kawaii_sparkle(s, 304, 134, 22)
    # Kickstand folded behind right side
    s.append(poly([(428, 360), (528, 558), (476, 578), (398, 434)], fill="white", sw=7.0))
    # Portable slim USB-C screen body
    s.append(rrect(118, 256, 348, 336, 36, fill="white", sw=8.0))
    s.append(rrect(144, 284, 296, 260, 22, fill="white", sw=6.2))
    # Little USB cable looping happily from left port
    s.extend(open_curve([(118, 476), (62, 496), (52, 564), (104, 608), (156, 594)], sw=6.5))
    s.append(rrect(94, 460, 26, 32, 6, fill="white", sw=5.0))
    # Tiny legs dangling cheerfully
    s.append(ribbon([(244, 592), (236, 654)], [11, 10], fill="white", sw=5.8))
    s.append(ribbon([(340, 592), (348, 654)], [11, 10], fill="white", sw=5.8))
    kawaii_foot(s, 232, 668, 28, 15, sw=5.8)
    kawaii_foot(s, 352, 668, 28, 15, sw=5.8)
    # Sweet winking face
    kawaii_face(s, 292, 412, eye_dx=54, eye_r=19, left_eye="sparkle", right_eye="wink_right", mouth="smile")
    return s


# ===========================================================================
# 11–20: CUTE LAPTOPS & TABLETS
# ===========================================================================

def draw_11_happy_open_laptop_buddy():
    s = []
    kawaii_sparkle(s, 88, 162, 22)
    kawaii_sparkle(s, 514, 162, 22)
    kawaii_heart(s, 300, 126, 24)
    # Waving little arms from laptop screen sides
    kawaii_arm(s, [(118, 332), (76, 294), (66, 238)], width=12, hand_r=16)
    kawaii_arm(s, [(482, 332), (524, 294), (534, 238)], width=12, hand_r=16)
    # Laptop upper lid / display
    s.append(rrect(112, 190, 376, 264, 28, fill="white", sw=8.0))
    s.append(rrect(138, 218, 324, 210, 16, fill="white", sw=6.2))
    # Tiny webcam dot at top center
    s.append(oval(300, 204, 6, 6, fill="#111111", sw=0))
    # Slanted trapezoid keyboard deck
    s.append(poly([(112, 454), (488, 454), (546, 594), (54, 594)], fill="white", sw=8.0))
    # Front base lip
    s.append(rrect(54, 590, 492, 34, 14, fill="white", sw=7.5))
    # Chunky tappable keyboard rows
    for row_i, (y1, y2, inset) in enumerate([(470, 494, 14), (502, 526, 26), (534, 558, 38)]):
        lx = 112 - inset
        rx = 488 + inset
        cols = 7
        cw = (rx - lx) / cols
        for c in range(cols):
            s.append(rrect(lx + c * cw + 5, y1, cw - 10, y2 - y1, 5, fill="white", sw=4.0))
    # Cute touchpad rectangle
    s.append(rrect(244, 564, 112, 22, 6, fill="white", sw=4.2))
    # Little stubby feet
    kawaii_foot(s, 214, 646, 32, 16, sw=6.2)
    kawaii_foot(s, 386, 646, 32, 16, sw=6.2)
    # Super happy kawaii face on screen
    kawaii_face(s, 300, 324, eye_dx=60, eye_r=20, left_eye="sparkle", mouth="big_smile")
    return s


def draw_12_bunny_ear_kids_laptop():
    s = []
    # Tall adorable bunny ears atop laptop lid!
    s.append(rot_oval(206, 134, 34, 96, -16, fill="white", sw=7.5))
    s.append(rot_oval(208, 138, 16, 64, -16, fill="white", sw=4.8))
    s.append(rot_oval(394, 134, 34, 96, 16, fill="white", sw=7.5))
    s.append(rot_oval(392, 138, 16, 64, 16, fill="white", sw=4.8))
    kawaii_sparkle(s, 86, 210, 20)
    kawaii_sparkle(s, 514, 210, 20)
    # Laptop screen lid
    s.append(rrect(118, 220, 364, 256, 36, fill="white", sw=8.0))
    s.append(rrect(146, 248, 308, 202, 22, fill="white", sw=6.0))
    # Chunky kid-friendly keyboard base
    s.append(poly([(118, 476), (482, 476), (532, 616), (68, 616)], fill="white", sw=8.0))
    s.append(rrect(68, 612, 464, 34, 16, fill="white", sw=7.5))
    # Big chunky round-cornered toddler keys
    for row_i, y1 in enumerate((494, 534)):
        cols = 6
        x0 = 128 - row_i * 14
        w_tot = 344 + row_i * 28
        cw = w_tot / cols
        for c in range(cols):
            s.append(rrect(x0 + c * cw + 6, y1, cw - 12, 30, 8, fill="white", sw=4.5))
    # Cute carrot sticker on trackpad!
    s.append(rrect(240, 574, 120, 32, 10, fill="white", sw=4.5))
    s.append(oval(300, 590, 24, 10, fill="white", sw=3.5))
    # Cute bunny nose + cat smile on screen!
    kawaii_face(s, 300, 344, eye_dx=58, eye_r=20, left_eye="sparkle", mouth="cat")
    s.append(oval(300, 356, 9, 6, fill="white", sw=3.8))
    return s


def draw_13_sticker_covered_school_laptop():
    s = []
    # 3/4 view showing back of a laptop lid decorated with fun classroom stickers!
    kawaii_sparkle(s, 96, 134, 22)
    kawaii_sparkle(s, 504, 148, 20)
    # Base slab below
    s.append(rrect(76, 566, 448, 52, 20, fill="white", sw=8.0))
    s.append(rrect(246, 578, 108, 16, 6, fill="white", sw=4.5))
    # Main big laptop lid backplate
    s.append(rrect(94, 178, 412, 392, 36, fill="white", sw=8.0))
    # Central smiling badge emblem
    s.append(oval(300, 372, 92, 92, fill="white", sw=6.5))
    kawaii_face(s, 300, 366, eye_dx=34, eye_r=13, left_eye="happy", mouth="smile")
    # Fun tappable stickers around the laptop lid!
    # Top-left 5-point star sticker
    s.append(poly(star_pts(166, 248, 42, 20, 5, -90), fill="white", sw=5.5))
    # Top-right heart sticker
    kawaii_heart(s, 434, 248, 34, sw=5.5)
    # Bottom-left lightning bolt sticker
    s.append(poly([
        (166, 446), (138, 496), (166, 496), (150, 542), (202, 482), (174, 482), (192, 446),
    ], fill="white", sw=5.2))
    # Bottom-right cute daisy flower sticker
    for k in range(6):
        a = math.radians(k * 60)
        s.append(oval(434 + math.cos(a) * 24, 494 + math.sin(a) * 24, 16, 16, fill="white", sw=4.8))
    s.append(oval(434, 494, 15, 15, fill="white", sw=4.8))
    # Cute little sneakers under laptop
    kawaii_foot(s, 186, 642, 36, 18, sw=6.5)
    kawaii_foot(s, 414, 642, 36, 18, sw=6.5)
    return s


def draw_14_cozy_napping_closed_laptop():
    s = []
    # Sleepy Zzz & tiny crescent moon
    kawaii_zzz(s, 416, 188, scale=1.05)
    kawaii_sparkle(s, 118, 198, 22)
    kawaii_sparkle(s, 232, 146, 16)
    # Big fluffy cloud pillow underneath
    kawaii_cloud(s, 300, 566, scale=3.3, sw=7.5)
    # Closed laptop resting snugly on cloud!
    # Bottom chassis
    s.append(rrect(112, 442, 376, 56, 22, fill="white", sw=7.8))
    # Upper closed lid slightly overhanging
    s.append(rrect(104, 386, 392, 62, 24, fill="white", sw=8.0))
    # Side USB & audio port dots on front edge
    s.append(rrect(152, 464, 34, 14, 5, fill="white", sw=4.0))
    s.append(oval(214, 471, 8, 8, fill="white", sw=3.8))
    s.append(rrect(254, 434, 92, 16, 6, fill="white", sw=4.5))
    # Sleepy cozy kawaii face on the lid!
    kawaii_face(s, 300, 412, eye_dx=54, eye_r=15, left_eye="sleepy", mouth="sleepy", blush=True, mouth_dy=12)
    # Tiny plush blanket corner tucked over right side!
    s.append(smooth_poly([
        (366, 390), (496, 392), (512, 498), (424, 520), (356, 488),
    ], fill="white", sw=6.5))
    kawaii_heart(s, 436, 456, 20, sw=4.5)
    return s


def draw_15_smiling_drawing_tablet_and_stylus():
    s = []
    kawaii_sparkle(s, 96, 146, 20)
    kawaii_sparkle(s, 506, 152, 22)
    # Horizontal portable tablet slate
    s.append(rrect(68, 228, 464, 344, 38, fill="white", sw=8.0))
    s.append(rrect(108, 258, 384, 284, 20, fill="white", sw=6.2))
    # Home button circle on right bezel & camera dot on left bezel
    s.append(oval(512, 400, 15, 15, fill="white", sw=4.8))
    s.append(oval(88, 400, 7, 7, fill="#111111", sw=0))
    # Cute kawaii tablet face
    kawaii_face(s, 300, 396, eye_dx=68, eye_r=22, left_eye="sparkle", mouth="big_smile")
    # Cute floating Apple-style stylus buddy hovering horizontally below!
    s.append(rrect(152, 624, 300, 42, 20, fill="white", sw=7.0))
    s.append(poly([(154, 625), (154, 665), (96, 645)], fill="white", sw=6.8))
    s.append(line(412, 624, 412, 666, sw=5.0))
    # Tiny happy face on the stylus!
    kawaii_face(s, 296, 642, eye_dx=26, eye_r=7, left_eye="sparkle", mouth="smile", blush=False, mouth_dy=7)
    return s


def draw_16_flip_convertible_tent_laptop():
    s = []
    kawaii_sparkle(s, 110, 166, 22)
    kawaii_sparkle(s, 492, 166, 22)
    kawaii_heart(s, 466, 286, 24)
    # Rear folded keyboard half in A-frame tent pose
    s.append(poly([(300, 172), (484, 566), (430, 588), (274, 224)], fill="white", sw=7.5))
    # Little side vents & USB port on rear folded half
    s.append(rrect(406, 464, 28, 16, 5, fill="white", sw=4.2))
    s.append(oval(432, 512, 9, 9, fill="white", sw=4.0))
    # Front screen half angled like a cozy tent!
    s.append(poly([(124, 202), (324, 174), (446, 594), (78, 564)], fill="white", sw=8.0))
    s.append(poly([(148, 232), (308, 210), (404, 554), (112, 530)], fill="white", sw=6.0))
    # Top hinge cap & cute bow
    s.append(rrect(162, 166, 156, 28, 12, fill="white", sw=6.5))
    s.append(oval(224, 208, 7, 7, fill="#111111", sw=0))
    # Cute shoes peeking out beneath the tent!
    kawaii_foot(s, 184, 616, 36, 18, sw=6.5)
    kawaii_foot(s, 356, 626, 36, 18, sw=6.5)
    # Cheerful winking face on angled tent screen
    kawaii_face(s, 258, 386, eye_dx=54, eye_r=19, left_eye="happy", right_eye="sparkle", mouth="big_smile")
    # Cute waving arms on both sides
    kawaii_arm(s, [(106, 388), (62, 344), (56, 288)], width=12, hand_r=16)
    kawaii_arm(s, [(416, 396), (476, 364), (496, 316)], width=12, hand_r=16)
    return s


def draw_17_bear_case_kids_tablet():
    s = []
    kawaii_sparkle(s, 88, 114, 20)
    kawaii_sparkle(s, 512, 114, 20)
    # Cute round teddy-bear ears on the shockproof kid bumper case!
    s.append(oval(144, 188, 58, 58, fill="white", sw=8.0))
    s.append(oval(144, 188, 30, 30, fill="white", sw=5.5))
    s.append(oval(456, 188, 58, 58, fill="white", sw=8.0))
    s.append(oval(456, 188, 30, 30, fill="white", sw=5.5))
    # Side chunky grab handles for little hands!
    s.append(rrect(44, 304, 64, 196, 30, fill="white", sw=8.0))
    s.append(rrect(62, 344, 28, 116, 14, fill="white", sw=5.5))
    s.append(rrect(492, 304, 64, 196, 30, fill="white", sw=8.0))
    s.append(rrect(510, 344, 28, 116, 14, fill="white", sw=5.5))
    # Main chunky bumper tablet body
    s.append(rrect(94, 196, 412, 418, 52, fill="white", sw=8.0))
    # Inner rounded screen
    s.append(rrect(134, 240, 332, 316, 28, fill="white", sw=6.5))
    # Cute paw-print home button at bottom
    s.append(oval(300, 584, 16, 12, fill="white", sw=4.5))
    for px, py in ((284, 570), (300, 565), (316, 570)):
        s.append(oval(px, py, 6, 6, fill="white", sw=3.5))
    # Adorable bear-snout face on screen!
    kawaii_face(s, 300, 376, eye_dx=64, eye_r=21, left_eye="sparkle", mouth="cat", mouth_dy=36)
    s.append(oval(300, 414, 48, 34, fill="white", sw=4.8))
    s.append(oval(300, 404, 14, 10, fill="#111111", sw=0))
    s.append(arc(288, 418, 12, 10, 10, 160, sw=4.2))
    s.append(arc(312, 418, 12, 10, 10, 160, sw=4.2))
    # Little bear feet at bottom
    kawaii_foot(s, 206, 636, 40, 22, sw=6.8)
    kawaii_foot(s, 394, 636, 40, 22, sw=6.8)
    return s


def draw_18_cozy_ereader_book_pal():
    s = []
    kawaii_sparkle(s, 100, 166, 20)
    kawaii_heart(s, 496, 210, 24)
    # Cute ribbon bookmark hanging down from bottom!
    s.append(poly([(364, 610), (414, 610), (414, 718), (389, 686), (364, 718)], fill="white", sw=6.5))
    # Vertical e-reader tablet body
    s.append(rrect(134, 132, 332, 494, 34, fill="white", sw=8.0))
    # Matte paper-like screen
    s.append(rrect(166, 168, 268, 372, 18, fill="white", sw=6.2))
    # Page-turn arrow buttons on bottom bezel
    s.append(rrect(188, 562, 64, 34, 12, fill="white", sw=4.8))
    s.append(rrect(348, 562, 64, 34, 12, fill="white", sw=4.8))
    # Cute book text lines at top of screen
    for ly in (206, 232):
        s.append(line(198, ly, 402, ly, sw=4.5))
    # Bookish kawaii face wearing round reading glasses!
    kawaii_face(s, 300, 356, eye_dx=58, eye_r=22, left_eye="glasses", mouth="smile", mouth_dy=42)
    # Glasses nose bridge
    s.append(line(276, 354, 324, 354, sw=5.0))
    # Little open miniature book held by stubby hands!
    kawaii_arm(s, [(134, 464), (88, 494), (110, 536)], width=12, hand_r=15)
    kawaii_arm(s, [(466, 464), (512, 494), (490, 536)], width=12, hand_r=15)
    return s


def draw_19_dj_music_laptop_buddy():
    s = []
    # Floating cute musical notes!
    kawaii_music_note(s, 84, 194, scale=1.1)
    kawaii_music_note(s, 496, 174, scale=1.15)
    kawaii_sparkle(s, 300, 96, 20)
    # Over-ear DJ headphones worn by the laptop!
    s.append(arc(300, 294, 214, 166, 180, 180, sw=16.0))
    s.append(arc(300, 294, 214, 166, 180, 180, sw=8.0))
    # Left & right cushioned headphone earcups
    s.append(rrect(68, 256, 54, 134, 24, fill="white", sw=7.5))
    s.append(rrect(478, 256, 54, 134, 24, fill="white", sw=7.5))
    # Laptop screen
    s.append(rrect(120, 212, 360, 254, 28, fill="white", sw=8.0))
    s.append(rrect(146, 238, 308, 204, 16, fill="white", sw=6.2))
    # Equalizer bars along bottom of screen
    for i, bh in enumerate((26, 44, 32, 54, 36, 48, 28)):
        bx = 172 + i * 38
        s.append(rrect(bx, 428 - bh, 24, bh, 5, fill="white", sw=4.0))
    # Happy grooving face above equalizer bars
    kawaii_face(s, 300, 316, eye_dx=56, eye_r=18, left_eye="happy", mouth="big_smile")
    # Slanted DJ keyboard base with twin mini turntable circles!
    s.append(poly([(120, 466), (480, 466), (536, 610), (64, 610)], fill="white", sw=8.0))
    s.append(rrect(64, 606, 472, 34, 14, fill="white", sw=7.5))
    s.append(oval(188, 540, 48, 36, fill="white", sw=5.5))
    s.append(oval(188, 540, 16, 12, fill="white", sw=4.0))
    s.append(oval(412, 540, 48, 36, fill="white", sw=5.5))
    s.append(oval(412, 540, 16, 12, fill="white", sw=4.0))
    s.append(rrect(268, 514, 64, 54, 10, fill="white", sw=4.8))
    return s


def draw_20_rocket_coder_laptop_buddy():
    s = []
    # Cute mini rocket popping cheerfully out the top of the coding laptop!
    s.append(smooth_poly([(268, 212), (240, 256), (268, 246)], fill="white", sw=5.5))
    s.append(smooth_poly([(332, 212), (360, 256), (332, 246)], fill="white", sw=5.5))
    s.append(smooth_poly([(300, 74), (338, 138), (340, 236), (260, 236), (262, 138)], fill="white", sw=7.0))
    s.append(oval(300, 158, 22, 22, fill="white", sw=5.0))
    s.append(line(266, 124, 334, 124, sw=5.0))
    kawaii_sparkle(s, 142, 138, 22)
    kawaii_sparkle(s, 458, 138, 22)
    # Coding laptop screen
    s.append(rrect(112, 234, 376, 252, 28, fill="white", sw=8.0))
    s.append(rrect(140, 260, 320, 200, 16, fill="white", sw=6.2))
    # Code angle brackets < /> framing cute face!
    s.append(line(196, 332, 168, 358, sw=6.0))
    s.append(line(168, 358, 196, 384, sw=6.0))
    s.append(line(404, 332, 432, 358, sw=6.0))
    s.append(line(432, 358, 404, 384, sw=6.0))
    kawaii_face(s, 300, 354, eye_dx=48, eye_r=17, left_eye="star", mouth="smile")
    # Slanted keyboard deck
    s.append(poly([(112, 486), (488, 486), (542, 620), (58, 620)], fill="white", sw=8.0))
    s.append(rrect(58, 616, 484, 32, 14, fill="white", sw=7.5))
    for r_i, y1 in enumerate((504, 540)):
        cols = 7
        x0 = 114 - r_i * 14
        cw = (372 + r_i * 28) / cols
        for c in range(cols):
            s.append(rrect(x0 + c * cw + 5, y1, cw - 10, 26, 6, fill="white", sw=4.2))
    s.append(rrect(224, 578, 152, 26, 7, fill="white", sw=4.5))
    return s


# ===========================================================================
# 21–25: CUTE MICE & KEYBOARDS (PART 1 OF 2)
# ===========================================================================

def draw_21_whiskered_computer_mouse_buddy():
    s = []
    # Curly playful USB mouse cord rising from top like a mouse tail!
    s.extend(open_curve([(300, 214), (296, 156), (344, 128), (380, 156), (348, 188), (308, 110), (354, 72)], sw=7.0))
    kawaii_sparkle(s, 98, 182, 20)
    kawaii_heart(s, 502, 174, 24)
    # Adorable round mouse ears on top corners of the computer mouse!
    s.append(oval(184, 246, 56, 56, fill="white", sw=8.0))
    s.append(oval(184, 246, 30, 30, fill="white", sw=5.5))
    s.append(oval(416, 246, 56, 56, fill="white", sw=8.0))
    s.append(oval(416, 246, 30, 30, fill="white", sw=5.5))
    # Plump rounded teardrop computer mouse body
    s.append(rrect(152, 214, 296, 444, 142, fill="white", sw=8.5))
    # Left & right click button divider line
    s.append(line(156, 378, 444, 378, sw=6.5))
    s.append(line(300, 218, 300, 378, sw=6.5))
    # Chunky scroll wheel in upper middle (looks like a cute nose bridge!)
    s.append(rrect(278, 266, 44, 86, 20, fill="white", sw=6.5))
    for wy in (288, 308, 328):
        s.append(line(284, wy, 316, wy, sw=4.2))
    # Cute whiskers sticking out of mouse sides!
    for dy in (-18, 8, 34):
        s.append(line(92, 464 + dy, 160, 474 + dy * 0.65, sw=5.5))
        s.append(line(508, 464 + dy, 440, 474 + dy * 0.65, sw=5.5))
    # Super cute kawaii mouse face on the lower palm dome!
    kawaii_face(s, 300, 488, eye_dx=58, eye_r=20, left_eye="sparkle", mouth="cat")
    # Little stubby feet peeking out bottom
    kawaii_foot(s, 232, 672, 34, 18, sw=6.5)
    kawaii_foot(s, 368, 672, 34, 18, sw=6.5)
    return s


def draw_22_wireless_pastel_mouse_pal():
    s = []
    # Cute wireless signal arcs floating above mouse back!
    for r in (40, 74, 108):
        pts = [(300 + math.cos(math.radians(a)) * r, 248 + math.sin(math.radians(a)) * r * 0.85) for a in (220, 245, 270, 295, 320)]
        s.extend(open_curve(pts, sw=6.5))
    s.append(oval(300, 240, 12, 12, fill="white", sw=5.0))
    kawaii_sparkle(s, 108, 218, 20)
    kawaii_sparkle(s, 496, 218, 20)
    # Side-profile sleek wireless mouse dome!
    s.append(smooth_poly([
        (86, 514), (108, 396), (222, 314), (366, 316),
        (488, 386), (520, 488), (506, 536), (98, 536),
    ], fill="white", sw=8.5))
    # Base skate runner stripe
    s.append(rrect(94, 514, 412, 32, 16, fill="white", sw=7.0))
    # Button seam & protruding glowing scroll wheel on front-left!
    s.append(smooth_poly([(154, 366), (176, 344), (208, 356), (196, 384)], fill="white", sw=6.0))
    s.extend(open_curve([(98, 446), (186, 434), (264, 446)], sw=5.5))
    # Cute sneakers walking happily!
    kawaii_foot(s, 216, 578, 44, 22, sw=6.8)
    kawaii_foot(s, 392, 578, 44, 22, sw=6.8)
    # Adorable smiling face on the side dome!
    kawaii_face(s, 330, 432, eye_dx=54, eye_r=19, left_eye="happy", right_eye="sparkle", mouth="big_smile")
    return s


def draw_23_rainbow_clicky_mechanical_keyboard():
    s = []
    # Floating click-clack sparkles & music note
    kawaii_sparkle(s, 96, 186, 22)
    kawaii_sparkle(s, 504, 186, 22)
    kawaii_music_note(s, 300, 174, scale=1.1)
    # Coiled aviator cable curving from top edge!
    s.extend(open_curve([(300, 260), (300, 224), (242, 224), (206, 212), (176, 228), (144, 210), (108, 228)], sw=6.5))
    # Waving little arms from keyboard sides
    kawaii_arm(s, [(62, 424), (42, 378), (52, 326)], width=11, hand_r=15)
    kawaii_arm(s, [(538, 424), (558, 378), (548, 326)], width=11, hand_r=15)
    # Chunky outer mechanical keyboard chassis (3D bevel base + top deck)
    s.append(rrect(58, 276, 484, 308, 32, fill="white", sw=8.0))
    s.append(rrect(58, 262, 484, 294, 30, fill="white", sw=8.0))
    # Row 1: 6 chunky square keycaps
    for c in range(6):
        s.append(rrect(82 + c * 74, 286, 62, 54, 12, fill="white", sw=5.0))
    # Row 2: 2 left keys + cute face screen/plate in middle + 2 right keys!
    for c in (0, 1, 4, 5):
        s.append(rrect(82 + c * 74, 354, 62, 54, 12, fill="white", sw=5.0))
    # Row 3: 6 chunky square keycaps (skipping center bottom of face)
    for c in (0, 1, 4, 5):
        s.append(rrect(82 + c * 74, 422, 62, 54, 12, fill="white", sw=5.0))
    # Cute face badge plate spanning middle 2x2 area so face is huge & adorable!
    s.append(rrect(226, 352, 148, 124, 18, fill="white", sw=6.2))
    kawaii_face(s, 300, 408, eye_dx=34, eye_r=13, left_eye="sparkle", mouth="big_smile")
    # Bottom Row: Ctrl, Alt, BIG Spacebar, Arrow keys
    s.append(rrect(82, 490, 62, 46, 10, fill="white", sw=5.0))
    s.append(rrect(156, 490, 288, 46, 12, fill="white", sw=5.5))
    s.append(rrect(456, 490, 62, 46, 10, fill="white", sw=5.0))
    # Cute stubby feet underneath
    kawaii_foot(s, 178, 608, 34, 17, sw=6.2)
    kawaii_foot(s, 422, 608, 34, 17, sw=6.2)
    return s


def draw_24_happy_keycap_character():
    s = []
    # Giant adorable 3D keycap buddy wearing a cute little crown!
    kawaii_crown(s, 300, 152, w=112, h=58, sw=6.5)
    kawaii_sparkle(s, 104, 206, 22)
    kawaii_sparkle(s, 496, 206, 22)
    kawaii_heart(s, 496, 326, 24)
    # Cheerful waving arms!
    kawaii_arm(s, [(136, 434), (82, 386), (68, 322)], width=14, hand_r=18)
    kawaii_arm(s, [(464, 434), (518, 386), (532, 322)], width=14, hand_r=18)
    # Little stubby legs & shoes
    s.append(ribbon([(236, 566), (226, 650)], [15, 13], fill="white", sw=6.5))
    s.append(ribbon([(364, 566), (374, 650)], [15, 13], fill="white", sw=6.5))
    kawaii_foot(s, 218, 668, 38, 20, sw=6.8)
    kawaii_foot(s, 382, 668, 38, 20, sw=6.8)
    # Outer tapered 3D keycap skirt (trapezoid with rounded corners)
    s.append(smooth_poly([
        (164, 212), (436, 212), (484, 544), (458, 578),
        (142, 578), (116, 544),
    ], fill="white", sw=8.5))
    # Recessed top dish surface of the keycap
    s.append(rrect(176, 242, 248, 248, 36, fill="white", sw=7.0))
    # Corner bevel lines connecting top dish to outer skirt
    s.append(line(184, 250, 158, 222, sw=5.0))
    s.append(line(416, 250, 442, 222, sw=5.0))
    s.append(line(184, 482, 132, 558, sw=5.0))
    s.append(line(416, 482, 468, 558, sw=5.0))
    # Big irresistibly cute face right on the keycap face!
    kawaii_face(s, 300, 362, eye_dx=58, eye_r=22, left_eye="sparkle", mouth="big_smile")
    return s


def draw_25_kawaii_spacebar_pillow_buddy():
    s = []
    # Floating stars & dreamy clouds around the wide stretchy spacebar!
    kawaii_cloud(s, 142, 184, scale=0.95, sw=5.5)
    kawaii_cloud(s, 458, 198, scale=0.9, sw=5.5)
    kawaii_sparkle(s, 300, 154, 24)
    kawaii_heart(s, 128, 606, 24)
    kawaii_heart(s, 472, 606, 24)
    # Cute stretching arms on far ends
    kawaii_arm(s, [(66, 404), (48, 354), (66, 306)], width=12, hand_r=15)
    kawaii_arm(s, [(534, 404), (552, 354), (534, 306)], width=12, hand_r=15)
    # Long 3D spacebar outer base skirt
    s.append(rrect(62, 308, 476, 212, 42, fill="white", sw=8.5))
    # Raised plump pillowy spacebar top surface
    s.append(rrect(88, 326, 424, 156, 32, fill="white", sw=6.8))
    # Bevel corner accents
    s.append(line(98, 476, 76, 504, sw=4.8))
    s.append(line(502, 476, 524, 504, sw=4.8))
    # Cute sleepy/relaxed happy face across the wide spacebar!
    kawaii_face(s, 300, 400, eye_dx=86, eye_r=22, left_eye="happy", mouth="cat")
    # Cute tiny dangling feet under the long spacebar
    kawaii_foot(s, 232, 542, 32, 18, sw=6.2)
    kawaii_foot(s, 368, 542, 32, 18, sw=6.2)
    return s


PART_1A_ITEMS = [
    ("Smiling Desktop Monitor Buddy", "Cute Monitors & Screens", draw_01_smiling_desktop_monitor),
    ("Sleepy CRT Retro Monitor", "Cute Monitors & Screens", draw_02_sleepy_crt_retro_monitor),
    ("Cat-Ear Kawaii Gaming Monitor", "Cute Monitors & Screens", draw_03_cat_ear_gaming_monitor),
    ("Twin-Screen Bestie Monitors", "Cute Monitors & Screens", draw_04_twin_screen_bestie_monitors),
    ("Heart-Screen Love Monitor", "Cute Monitors & Screens", draw_05_heart_screen_vertical_monitor),
    ("Ultrawide Curved Screen Buddy", "Cute Monitors & Screens", draw_06_ultrawide_curved_monitor),
    ("Drawing Tablet Pen Display", "Cute Monitors & Screens", draw_07_pen_display_drawing_tablet),
    ("Classroom Smart-Board Buddy", "Cute Monitors & Screens", draw_08_classroom_smartboard_buddy),
    ("Pixel Arcade Monitor Buddy", "Cute Monitors & Screens", draw_09_pixel_arcade_monitor_buddy),
    ("Mini Pocket Screen Pal", "Cute Monitors & Screens", draw_10_mini_pocket_monitor_pal),
    ("Happy Open Laptop Buddy", "Cute Laptops & Tablets", draw_11_happy_open_laptop_buddy),
    ("Bunny-Ear Kids Laptop", "Cute Laptops & Tablets", draw_12_bunny_ear_kids_laptop),
    ("Sticker-Covered School Laptop", "Cute Laptops & Tablets", draw_13_sticker_covered_school_laptop),
    ("Cozy Napping Closed Laptop", "Cute Laptops & Tablets", draw_14_cozy_napping_closed_laptop),
    ("Smiling Tablet & Stylus Pal", "Cute Laptops & Tablets", draw_15_smiling_drawing_tablet_and_stylus),
    ("Flip Tent Convertible Laptop", "Cute Laptops & Tablets", draw_16_flip_convertible_tent_laptop),
    ("Bear-Case Kids Tablet Buddy", "Cute Laptops & Tablets", draw_17_bear_case_kids_tablet),
    ("Cozy E-Reader Book Pal", "Cute Laptops & Tablets", draw_18_cozy_ereader_book_pal),
    ("DJ Music Laptop Buddy", "Cute Laptops & Tablets", draw_19_dj_music_laptop_buddy),
    ("Rocket-Coder Laptop Buddy", "Cute Laptops & Tablets", draw_20_rocket_coder_laptop_buddy),
    ("Whiskered Computer Mouse Buddy", "Cute Mice & Keyboards", draw_21_whiskered_computer_mouse_buddy),
    ("Wireless Pastel Mouse Pal", "Cute Mice & Keyboards", draw_22_wireless_pastel_mouse_pal),
    ("Rainbow Mechanical Keyboard", "Cute Mice & Keyboards", draw_23_rainbow_clicky_mechanical_keyboard),
    ("Happy Keycap Character", "Cute Mice & Keyboards", draw_24_happy_keycap_character),
    ("Kawaii Spacebar Pillow Buddy", "Cute Mice & Keyboards", draw_25_kawaii_spacebar_pillow_buddy),
]
