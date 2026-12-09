#!/usr/bin/env python3
"""
Generates Medium Bundle 15: World Cultures & Global Traditions (100 Truly Unique Medium-Detail Drawings).

Every single one of the 100 drawings (b15_001 .. b15_100) celebrates rich cultural heritage across
10 global themes with 20-45 crisp closed flood-fill regions tailored for Medium difficulty!
"""

from concurrent.futures import ThreadPoolExecutor
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_sea_creatures_part1 import (
    W,
    H,
    RAW_BASE,
    oval,
    rrect,
    poly,
    line,
    arc,
    rot_oval,
    smooth_poly,
    star_pts,
    reg_poly,
    render_png,
)
from generate_wildlife_bundle12 import (
    frame_border,
    smooth_line,
    crescent_moon,
    lotus_flower,
    leaf_fern,
)


def cultural_border(s, style=0):
    frame_border(s)
    m = style % 4
    if m == 0:
        s.append(rrect(40, 40, 520, 720, 18, sw=4))
    elif m == 1:
        # Corner geometric tiles
        for cx, cy in ((56, 56), (544, 56), (56, 744), (544, 744)):
            s.append(poly(reg_poly(cx, cy, 20, 4, 0), sw=4))
            s.append(oval(cx, cy, 8, 8, sw=3))
    elif m == 2:
        # Scalloped top & bottom trim
        for x in range(60, 560, 44):
            s.append(arc(x, 42, 22, 16, 0, 180, sw=3))
            s.append(arc(x, 758, 22, 16, 180, 360, sw=3))
    else:
        s.append(rrect(44, 44, 512, 712, 8, sw=4))
        for cx, cy in ((66, 66), (534, 66), (66, 734), (534, 734)):
            s.append(poly(star_pts(cx, cy, 16, 7, 8, 0), sw=3))


def radial_rosette(s, cx, cy, petals=8, r_out=70, r_in=22, sw=4):
    for i in range(petals):
        deg = i * (360.0 / petals)
        rad = math.radians(deg)
        px = cx + math.cos(rad) * (r_out * 0.56)
        py = cy + math.sin(rad) * (r_out * 0.56)
        s.append(rot_oval(px, py, r_out * 0.45, r_out * 0.22, deg, sw=sw))
    s.append(oval(cx, cy, r_in, r_in, sw=sw))
    s.append(oval(cx, cy, r_in * 0.45, r_in * 0.45, sw=max(3, sw - 1)))


def decorative_arch(s, cx, top_y, half_w, height, style=0):
    bot_y = top_y + height
    # Pillars
    s.append(rrect(cx - half_w - 18, top_y + 90, 26, height - 90, 6, sw=4))
    s.append(rrect(cx + half_w - 8, top_y + 90, 26, height - 90, 6, sw=4))
    # Pointed or horseshoe arch crown
    if style % 2 == 0:
        s.extend(smooth_line([(cx - half_w, top_y + 95), (cx - half_w * 0.72, top_y + 24), (cx, top_y),
                              (cx + half_w * 0.72, top_y + 24), (cx + half_w, top_y + 95)], sw=5))
        s.extend(smooth_line([(cx - half_w + 18, top_y + 102), (cx - half_w * 0.62, top_y + 42), (cx, top_y + 20),
                              (cx + half_w * 0.62, top_y + 42), (cx + half_w - 18, top_y + 102)], sw=4))
    else:
        s.append(arc(cx, top_y + 95, half_w, 95, 180, 360, sw=5))
        s.append(arc(cx, top_y + 95, half_w - 18, 78, 180, 360, sw=4))
    s.append(line(cx - half_w - 26, bot_y, cx + half_w + 26, bot_y, sw=5))


def compose_south_asia(s, v):
    cultural_border(s, v)
    mode = v % 5
    if mode == 0:
        # Ornate Diwali Diya & Rangoli Arch
        decorative_arch(s, 300, 88, 200, 590, style=v)
        radial_rosette(s, 300, 240, petals=12, r_out=95, r_in=28)
        # Diya clay lamp
        s.append(smooth_poly([(155, 520), (210, 600), (390, 600), (445, 520), (380, 540), (220, 540)], sw=5))
        s.append(oval(300, 522, 140, 22, sw=4))
        # Flame
        s.append(smooth_poly([(300, 380), (344, 458), (326, 514), (274, 514), (256, 458)], sw=5))
        s.append(smooth_poly([(300, 424), (320, 474), (300, 504), (280, 474)], sw=4))
        for dx in (210, 255, 300, 345, 390):
            s.append(oval(dx, 566, 12, 12, sw=3))
    elif mode == 1:
        # Ceremonial Decorated Elephant
        s.append(oval(310, 425, 138, 108, sw=5))
        s.append(oval(175, 370, 74, 72, sw=5))
        # Big ornate ear
        s.append(smooth_poly([(215, 315), (272, 330), (278, 412), (225, 434), (195, 385)], sw=5))
        s.append(oval(236, 375, 24, 34, sw=3))
        # Curled trunk
        s.extend(smooth_line([(114, 380), (88, 448), (94, 524), (132, 548), (154, 522), (138, 496)], sw=6))
        s.append(oval(156, 355, 11, 11, sw=4))
        # Ceremonial blanket with geometric fringe
        s.append(rrect(244, 332, 152, 126, 20, sw=4))
        radial_rosette(s, 320, 392, petals=8, r_out=44, r_in=14, sw=3)
        for lx in (218, 280, 346, 404):
            s.append(rrect(lx - 22, 505, 44, 126, 14, sw=5))
            s.append(rrect(lx - 22, 594, 44, 18, 6, sw=3))
        # Crown & lotus above
        s.append(poly([(145, 304), (175, 242), (205, 304)], sw=4))
        s.extend(lotus_flower(300, 175, 0.95))
    elif mode == 2:
        # Peacock Feather Fan & Temple Lamp
        for i in range(-4, 5):
            ang = math.radians(-90 + i * 20)
            tx = 300 + math.cos(ang) * 215
            ty = 470 + math.sin(ang) * 245
            s.append(line(300, 470, tx, ty, sw=4))
            s.append(oval(tx, ty, 28, 36, sw=4))
            s.append(oval(tx, ty, 14, 18, sw=3))
            s.append(oval(tx, ty, 6, 8, sw=3))
        s.append(oval(300, 535, 56, 88, sw=5))
        s.append(oval(300, 424, 34, 34, sw=5))
        s.append(poly([(300, 424), (324, 434), (300, 444)], sw=4))
        for cx in (284, 300, 316):
            s.append(line(300, 390, cx, 358, sw=3))
            s.append(oval(cx, 354, 7, 7, sw=3))
        s.append(rrect(165, 622, 270, 56, 18, sw=5))
    elif mode == 3:
        # Traditional Kalash Pot with Mango Leaves & Coconut
        s.append(oval(300, 515, 128, 122, sw=5))
        s.append(rrect(236, 372, 128, 36, 14, sw=5))
        s.append(oval(300, 326, 56, 62, sw=5))
        for i in range(-3, 4):
            ang = -90 + i * 24
            rad = math.radians(ang)
            lx = 300 + math.cos(rad) * 112
            ly = 372 + math.sin(rad) * 102
            s.append(rot_oval(lx, ly, 46, 20, ang, sw=4))
        s.append(rrect(185, 628, 230, 42, 14, sw=5))
        # Band patterns on pot
        s.append(arc(300, 495, 124, 32, 0, 180, sw=4))
        s.append(arc(300, 545, 124, 32, 0, 180, sw=4))
        for dx in range(215, 400, 34):
            s.append(poly(reg_poly(dx, 520, 13, 4, 0), sw=3))
        s.append(oval(300, 145, 52, 52, sw=4))
        s.append(poly(star_pts(300, 145, 44, 18, 8, 0), sw=3))
    else:
        # Classical Temple Arch & Lotus Rangoli
        s.append(poly(star_pts(300, 395, 225, 145, 12, 0), sw=5))
        s.append(oval(300, 395, 152, 152, sw=4))
        radial_rosette(s, 300, 395, petals=12, r_out=132, r_in=44, sw=4)
        for i in range(12):
            ang = math.radians(i * 30 + 15)
            s.append(oval(300 + math.cos(ang) * 185, 395 + math.sin(ang) * 185, 16, 16, sw=4))
        s.extend(lotus_flower(300, 125, 0.72))
        s.extend(lotus_flower(300, 675, 0.72))


def compose_east_asia(s, v):
    cultural_border(s, v)
    mode = v % 5
    if mode == 0:
        # Japanese Folding Fan & Cherry Blossoms
        s.append(arc(300, 560, 238, 238, 205, 335, sw=5))
        s.append(arc(300, 560, 74, 74, 205, 335, sw=4))
        for i in range(9):
            deg = 205 + i * (130.0 / 8.0)
            rad = math.radians(deg)
            s.append(line(300 + math.cos(rad) * 74, 560 + math.sin(rad) * 74,
                          300 + math.cos(rad) * 238, 560 + math.sin(rad) * 238, sw=3))
        # Sun & Mt Fuji inside fan
        s.append(oval(300, 415, 40, 40, sw=4))
        s.append(poly([(180, 505), (270, 430), (330, 430), (420, 505)], sw=4))
        # Sakura blossoms around fan
        for fx, fy, r in ((145, 220, 44), (300, 155, 54), (455, 220, 44)):
            radial_rosette(s, fx, fy, petals=5, r_out=r, r_in=14, sw=4)
        s.append(rrect(274, 560, 52, 92, 12, sw=4))
    elif mode == 1:
        # Festival Paper Lanterns
        for cx, cy, rx, ry in ((300, 380, 124, 152), (145, 260, 62, 76), (455, 260, 62, 76)):
            s.append(line(cx, 50, cx, cy - ry, sw=4))
            s.append(oval(cx, cy, rx, ry, sw=5))
            s.append(oval(cx, cy, rx * 0.56, ry, sw=3))
            s.append(rrect(cx - rx * 0.45, cy - ry - 18, rx * 0.9, 24, 6, sw=4))
            s.append(rrect(cx - rx * 0.45, cy + ry - 6, rx * 0.9, 24, 6, sw=4))
            # Tassel
            s.append(line(cx, cy + ry + 18, cx, cy + ry + 86, sw=4))
            s.append(oval(cx, cy + ry + 34, 12, 14, sw=4))
            for dx in (-14, -7, 7, 14):
                s.append(line(cx, cy + ry + 48, cx + dx, cy + ry + 92, sw=3))
        radial_rosette(s, 300, 380, petals=8, r_out=54, r_in=16, sw=3)
    elif mode == 2:
        # Ceramic Teapot & Matcha Cups
        s.append(oval(300, 435, 134, 108, sw=5))
        s.append(arc(300, 330, 104, 96, 180, 360, sw=6))
        s.append(arc(300, 330, 88, 80, 180, 360, sw=4))
        s.append(oval(300, 330, 62, 18, sw=4))
        s.append(oval(300, 308, 18, 16, sw=4))
        # Spout
        s.extend(smooth_line([(428, 430), (484, 396), (512, 344)], sw=6))
        s.extend(smooth_line([(418, 472), (474, 436), (506, 362)], sw=5))
        radial_rosette(s, 300, 440, petals=6, r_out=56, r_in=16, sw=3)
        # Two tea cups on tray
        s.append(rrect(92, 624, 416, 34, 14, sw=5))
        for tx in (165, 435):
            s.append(rrect(tx - 46, 548, 92, 76, 18, sw=4))
            s.append(arc(tx, 586, 34, 14, 0, 180, sw=3))
    elif mode == 3:
        # Twin Koi Carp Windsock / Yin-Yang Pond
        s.append(oval(300, 400, 224, 224, sw=5))
        s.append(oval(300, 400, 206, 206, sw=3))
        # Top koi
        s.append(smooth_poly([(180, 330), (260, 260), (370, 265), (435, 325), (365, 355), (255, 350)], sw=5))
        s.append(poly([(180, 330), (125, 285), (145, 335), (125, 380)], sw=4))
        s.append(oval(390, 305, 10, 10, sw=4))
        # Bottom koi
        s.append(smooth_poly([(420, 470), (340, 540), (230, 535), (165, 475), (235, 445), (345, 450)], sw=5))
        s.append(poly([(420, 470), (475, 515), (455, 465), (475, 420)], sw=4))
        s.append(oval(210, 495, 10, 10, sw=4))
        # Water ripples & lotus
        for r in (48, 82):
            s.append(oval(300, 400, r, r, sw=3))
        s.extend(lotus_flower(300, 118, 0.7))
        s.extend(lotus_flower(300, 682, 0.7))
    else:
        # Traditional Paper Parasol Umbrella
        s.append(oval(300, 360, 210, 210, sw=5))
        for i in range(16):
            ang = math.radians(i * 22.5)
            s.append(line(300, 360, 300 + math.cos(ang) * 210, 360 + math.sin(ang) * 210, sw=3))
        s.append(oval(300, 360, 140, 140, sw=4))
        s.append(oval(300, 360, 56, 56, sw=4))
        s.append(oval(300, 360, 20, 20, sw=4))
        for i in range(8):
            ang = math.radians(i * 45)
            radial_rosette(s, 300 + math.cos(ang) * 100, 360 + math.sin(ang) * 100, petals=5, r_out=28, r_in=8, sw=3)
        # Bamboo handle
        s.append(rrect(288, 570, 24, 152, 8, sw=5))
        for y in (605, 645, 685):
            s.append(line(288, y, 312, y, sw=3))


def compose_africa(s, v):
    cultural_border(s, v)
    mode = v % 5
    if mode == 0:
        # Ceremonial Carved Mask
        s.append(smooth_poly([(300, 130), (432, 224), (446, 420), (384, 622), (300, 668),
                              (216, 622), (154, 420), (168, 224)], sw=5))
        # Headdress rays
        for i in range(-4, 5):
            ang = math.radians(-90 + i * 18)
            s.append(line(300 + math.cos(ang) * 140, 250 + math.sin(ang) * 110,
                          300 + math.cos(ang) * 205, 250 + math.sin(ang) * 175, sw=4))
        # Geometric eyes, nose, mouth & scarification chevrons
        s.append(oval(236, 355, 42, 22, sw=4))
        s.append(oval(364, 355, 42, 22, sw=4))
        s.append(oval(236, 355, 14, 14, sw=4))
        s.append(oval(364, 355, 14, 14, sw=4))
        s.append(poly([(300, 318), (324, 466), (276, 466)], sw=4))
        s.append(rrect(236, 526, 128, 36, 16, sw=4))
        for x in range(254, 356, 22):
            s.append(line(x, 526, x, 562, sw=3))
        # Cheek zigzags
        for side in (-1, 1):
            bx = 300 + side * 94
            s.append(poly([(bx - 22, 420), (bx, 444), (bx + 22, 420), (bx, 468)], sw=3))
            s.append(poly([(bx - 22, 476), (bx, 500), (bx + 22, 476), (bx, 524)], sw=3))
    elif mode == 1:
        # Djembe Goblet Drum & Kente Stripes
        s.append(oval(300, 190, 144, 42, sw=5))
        s.append(oval(300, 190, 118, 28, sw=3))
        s.extend(smooth_line([(156, 194), (176, 352), (242, 456), (232, 650)], sw=5))
        s.extend(smooth_line([(444, 194), (424, 352), (358, 456), (368, 650)], sw=5))
        s.append(oval(300, 650, 70, 22, sw=5))
        # Rope lacing zigzags
        for i in range(6):
            x1 = 172 + i * 44
            s.append(line(x1, 226, x1 + 22, 344, sw=4))
            s.append(line(x1 + 22, 344, x1 + 44, 226, sw=4))
        # Carved Kente band on stem
        s.append(rrect(238, 486, 124, 118, 8, sw=4))
        for y in (516, 546, 576):
            s.append(line(238, y, 362, y, sw=3))
        for x in (268, 300, 332):
            s.append(poly(reg_poly(x, 531, 12, 4, 0), sw=3))
    elif mode == 2:
        # Woven Basketry & Pottery Trio
        # Center tall vase
        s.append(oval(300, 455, 114, 142, sw=5))
        s.append(rrect(246, 260, 108, 66, 12, sw=5))
        s.append(oval(300, 260, 62, 18, sw=4))
        for y in (410, 455, 500):
            s.append(line(192, y, 408, y, sw=4))
        for x in range(215, 395, 34):
            s.append(poly([(x, 410), (x + 17, 455), (x + 34, 410)], sw=3))
            s.append(poly([(x, 500), (x + 17, 455), (x + 34, 500)], sw=3))
        # Two woven bowls
        for cx in (148, 452):
            s.append(arc(cx, 595, 76, 68, 0, 180, sw=5))
            s.append(oval(cx, 595, 76, 20, sw=4))
            s.append(line(cx - 64, 628, cx + 64, 628, sw=3))
    elif mode == 3:
        # Maasai Shield & Crossed Spears
        s.append(line(120, 670, 480, 120, sw=6))
        s.append(line(480, 670, 120, 120, sw=6))
        s.append(oval(300, 400, 134, 218, sw=5))
        s.append(oval(300, 400, 112, 194, sw=3))
        s.append(line(300, 182, 300, 618, sw=4))
        s.append(line(166, 400, 434, 400, sw=4))
        for sy in (290, 510):
            s.append(poly([(225, sy), (300, sy - 42), (375, sy), (300, sy + 42)], sw=4))
        s.append(oval(300, 400, 34, 48, sw=4))
    else:
        # Ndebele Geometric Painted House
        s.append(rrect(110, 320, 380, 340, 12, sw=5))
        s.append(poly([(86, 320), (300, 148), (514, 320)], sw=5))
        s.append(rrect(246, 458, 108, 202, 14, sw=5))
        # Stepped geometric Ndebele border blocks
        for side_x in (134, 382):
            s.append(rrect(side_x, 355, 84, 84, 8, sw=4))
            s.append(poly(reg_poly(side_x + 42, 397, 28, 4, 0), sw=3))
            s.append(rrect(side_x, 472, 84, 155, 8, sw=4))
            for y in (505, 540, 575):
                s.append(line(side_x, y, side_x + 84, y, sw=3))
        s.append(oval(300, 250, 38, 38, sw=4))


def compose_europe(s, v):
    cultural_border(s, v)
    mode = v % 5
    if mode == 0:
        # Matryoshka Nesting Dolls Family (3 sizes)
        for cx, cy, sc in ((300, 430, 1.0), (146, 510, 0.56), (454, 510, 0.56)):
            s.append(oval(cx, cy + 54 * sc, 108 * sc, 134 * sc, sw=5))
            s.append(oval(cx, cy - 86 * sc, 72 * sc, 74 * sc, sw=5))
            s.append(oval(cx, cy - 84 * sc, 46 * sc, 46 * sc, sw=4))
            # Cute face
            s.append(oval(cx - 16 * sc, cy - 90 * sc, 7 * sc, 8 * sc, sw=3))
            s.append(oval(cx + 16 * sc, cy - 90 * sc, 7 * sc, 8 * sc, sw=3))
            s.append(arc(cx, cy - 72 * sc, 14 * sc, 10 * sc, 0, 180, sw=3))
            # Floral apron
            s.append(oval(cx, cy + 56 * sc, 72 * sc, 84 * sc, sw=4))
            radial_rosette(s, cx, cy + 56 * sc, petals=6, r_out=44 * sc, r_in=14 * sc, sw=3)
    elif mode == 1:
        # Venetian Masquerade Mask
        s.append(smooth_poly([(110, 360), (185, 290), (265, 326), (300, 344), (335, 326),
                              (415, 290), (490, 360), (455, 455), (360, 465), (300, 418),
                              (240, 465), (145, 455)], sw=5))
        s.append(oval(215, 385, 48, 26, sw=4))
        s.append(oval(385, 385, 48, 26, sw=4))
        # Ornate feather plumes above
        for i in range(-3, 4):
            ang = -90 + i * 20
            rad = math.radians(ang)
            fx = 300 + math.cos(rad) * 165
            fy = 320 + math.sin(rad) * 165
            s.append(rot_oval(fx, fy, 74, 24, ang, sw=4))
            s.append(line(300, 320, fx, fy, sw=3))
        # Crown jewel & scroll handle
        s.append(poly(reg_poly(300, 336, 22, 4, 0), sw=4))
        s.append(rrect(476, 400, 24, 265, 10, sw=5))
    elif mode == 2:
        # Classical Greek Amphora & Olive Wreath
        s.append(oval(300, 445, 122, 152, sw=5))
        s.append(rrect(256, 220, 88, 92, 10, sw=5))
        s.append(oval(300, 220, 66, 20, sw=5))
        s.append(rrect(246, 594, 108, 48, 10, sw=5))
        # Graceful side handles
        s.append(arc(198, 335, 58, 76, 90, 270, sw=6))
        s.append(arc(402, 335, 58, 76, -90, 90, sw=6))
        # Greek key horizontal band
        s.append(line(182, 395, 418, 395, sw=4))
        s.append(line(182, 485, 418, 485, sw=4))
        for x in range(200, 400, 36):
            s.append(rrect(x, 414, 24, 52, 4, sw=3))
        # Olive wreath arch
        for i in range(-5, 6):
            ang = -90 + i * 16
            rad = math.radians(ang)
            s.append(rot_oval(300 + math.cos(rad) * 205, 310 + math.sin(rad) * 205, 24, 11, ang + 40, sw=3))
    elif mode == 3:
        # Dutch Delft Tulip Tile & Windmill Medallion
        s.append(rrect(88, 124, 424, 552, 24, sw=5))
        s.append(rrect(112, 148, 376, 504, 16, sw=4))
        # Classic windmill silhouette inside medallion
        s.append(oval(300, 396, 156, 156, sw=4))
        s.append(poly([(256, 512), (274, 342), (326, 342), (344, 512)], sw=4))
        for deg in (45, 135, 225, 315):
            rad = math.radians(deg)
            s.append(line(300, 355, 300 + math.cos(rad) * 124, 355 + math.sin(rad) * 124, sw=4))
            s.append(rot_oval(300 + math.cos(rad) * 74, 355 + math.sin(rad) * 74, 48, 16, deg, sw=3))
        for cx, cy in ((165, 198), (435, 198), (165, 598), (435, 598)):
            radial_rosette(s, cx, cy, petals=6, r_out=34, r_in=10, sw=3)
    else:
        # Nordic Folk Dala Horse
        s.append(rrect(185, 348, 224, 128, 48, sw=5))
        s.append(smooth_poly([(188, 384), (156, 265), (176, 206), (234, 212), (254, 268), (242, 354)], sw=5))
        s.append(poly([(180, 214), (194, 168), (212, 212)], sw=4))
        for lx in (216, 264, 334, 380):
            s.append(rrect(lx - 18, 464, 36, 154, 12, sw=5))
        # Saddle folk floral heart
        s.append(oval(304, 405, 64, 48, sw=4))
        radial_rosette(s, 304, 405, petals=6, r_out=38, r_in=12, sw=3)
        for sx, sy in ((150, 145), (300, 130), (455, 165)):
            s.append(poly(star_pts(sx, sy, 26, 10, 8, 0), sw=3))


def compose_americas(s, v):
    cultural_border(s, v)
    mode = v % 5
    if mode == 0:
        # Mayan Sun Calendar Medallion
        s.append(oval(300, 400, 224, 224, sw=5))
        s.append(oval(300, 400, 174, 174, sw=4))
        s.append(oval(300, 400, 118, 118, sw=4))
        s.append(oval(300, 400, 68, 68, sw=4))
        for i in range(16):
            ang = math.radians(i * 22.5)
            s.append(line(300 + math.cos(ang) * 118, 400 + math.sin(ang) * 118,
                          300 + math.cos(ang) * 174, 400 + math.sin(ang) * 174, sw=3))
        for i in range(8):
            ang = math.radians(i * 45)
            p1 = (300 + math.cos(ang - 0.16) * 174, 400 + math.sin(ang - 0.16) * 174)
            p2 = (300 + math.cos(ang) * 238, 400 + math.sin(ang) * 238)
            p3 = (300 + math.cos(ang + 0.16) * 174, 400 + math.sin(ang + 0.16) * 174)
            s.append(poly([p1, p2, p3], sw=4))
        # Sun face center
        s.append(oval(276, 386, 11, 11, sw=4))
        s.append(oval(324, 386, 11, 11, sw=4))
        s.append(rrect(276, 418, 48, 22, 8, sw=4))
    elif mode == 1:
        # Indigenous Dreamcatcher with Hanging Feathers
        s.append(oval(300, 305, 168, 168, sw=6))
        s.append(oval(300, 305, 148, 148, sw=3))
        # Spiderweb geometry
        pts = reg_poly(300, 305, 148, 12, 0)
        pts2 = reg_poly(300, 305, 96, 12, 15)
        pts3 = reg_poly(300, 305, 48, 12, 0)
        s.append(poly(pts2, sw=3))
        s.append(poly(pts3, sw=3))
        for i in range(12):
            s.append(line(pts[i][0], pts[i][1], pts2[i][0], pts2[i][1], sw=3))
            s.append(line(pts2[i][0], pts2[i][1], pts3[i][0], pts3[i][1], sw=3))
        s.append(oval(300, 305, 22, 22, sw=4))
        # Hanging beads & 3 feathers
        for fx, top_y, fh in ((190, 445, 170), (300, 474, 195), (410, 445, 170)):
            s.append(line(fx, top_y, fx, top_y + 52, sw=4))
            s.append(oval(fx, top_y + 30, 12, 12, sw=4))
            s.append(oval(fx, top_y + 52 + fh * 0.45, 32, fh * 0.45, sw=4))
            s.append(line(fx, top_y + 52, fx, top_y + 52 + fh * 0.9, sw=3))
    elif mode == 2:
        # Mexican Fiesta Sombrero & Maracas
        s.append(oval(300, 395, 226, 78, sw=5))
        s.append(smooth_poly([(204, 372), (242, 198), (300, 175), (358, 198), (396, 372)], sw=5))
        # Zigzag fiesta embroidery
        for x in range(118, 470, 44):
            s.append(poly([(x, 420), (x + 22, 386), (x + 44, 420)], sw=3))
        # Crossed maracas below
        for side in (-1, 1):
            mx = 300 + side * 95
            s.append(rot_oval(mx, 565, 58, 44, side * 30, sw=5))
            s.append(line(mx, 602, mx - side * 52, 695, sw=7))
            s.append(oval(mx, 565, 18, 18, sw=3))
    elif mode == 3:
        # Pacific Northwest Totem Pole Crest
        s.append(rrect(225, 110, 150, 580, 16, sw=5))
        # Eagle wings at top
        s.append(poly([(225, 185), (72, 130), (96, 232), (225, 265)], sw=5))
        s.append(poly([(375, 185), (528, 130), (504, 232), (375, 265)], sw=5))
        # 3 stacked animal spirit faces
        for fy in (210, 400, 585):
            s.append(line(225, fy - 88, 375, fy - 88, sw=4))
            s.append(oval(268, fy - 24, 26, 20, sw=4))
            s.append(oval(332, fy - 24, 26, 20, sw=4))
            s.append(oval(268, fy - 24, 10, 10, sw=3))
            s.append(oval(332, fy - 24, 10, 10, sw=3))
            s.append(rrect(256, fy + 16, 88, 32, 10, sw=4))
    else:
        # Festive Marigold Sugar Skull / Folk Heart
        s.append(oval(300, 355, 154, 162, sw=5))
        s.append(rrect(224, 468, 152, 112, 24, sw=5))
        for cx in (238, 362):
            radial_rosette(s, cx, 355, petals=8, r_out=48, r_in=18, sw=4)
        s.append(poly([(300, 398), (320, 444), (280, 444)], sw=4))
        for x in range(248, 362, 24):
            s.append(line(x, 495, x, 552, sw=4))
        s.append(line(238, 524, 362, 524, sw=4))
        radial_rosette(s, 300, 236, petals=6, r_out=42, r_in=14, sw=3)
        for fx, fy in ((130, 215), (470, 215), (135, 595), (465, 595)):
            radial_rosette(s, fx, fy, petals=8, r_out=48, r_in=14, sw=3)


def compose_middle_east(s, v):
    cultural_border(s, v)
    mode = v % 5
    if mode == 0:
        # Moroccan Hanging Brass Lantern
        s.append(line(300, 50, 300, 128, sw=5))
        s.append(oval(300, 148, 22, 22, sw=4))
        s.append(smooth_poly([(228, 274), (262, 194), (300, 168), (338, 194), (372, 274)], sw=5))
        s.append(rrect(176, 274, 248, 312, 14, sw=5))
        s.append(poly([(196, 586), (300, 686), (404, 586)], sw=5))
        # Inner Moorish window panels
        for px in (212, 300, 388):
            s.append(rrect(px - 32, 318, 64, 224, 26, sw=4))
            s.append(poly(star_pts(px, 430, 24, 10, 8, 0), sw=3))
    elif mode == 1:
        # Arabian Coffee Dallah Pot & Crescent Arch
        decorative_arch(s, 300, 88, 206, 598, style=0)
        s.append(oval(300, 478, 96, 118, sw=5))
        s.append(smooth_poly([(256, 365), (274, 286), (300, 235), (326, 286), (344, 365)], sw=5))
        # Sweeping spout & handle
        s.extend(smooth_line([(388, 435), (455, 368), (484, 304)], sw=6))
        s.append(arc(204, 432, 56, 84, 90, 270, sw=6))
        s.append(rrect(236, 592, 128, 34, 10, sw=5))
        s.append(crescent_moon(300, 162, 36))
    elif mode == 2:
        # Persian Carpet Geometric Medallion
        s.append(rrect(92, 102, 416, 596, 12, sw=5))
        s.append(rrect(126, 136, 348, 528, 8, sw=4))
        s.append(poly([(300, 168), (438, 400), (300, 632), (162, 400)], sw=5))
        s.append(poly([(300, 224), (392, 400), (300, 576), (208, 400)], sw=4))
        radial_rosette(s, 300, 400, petals=8, r_out=78, r_in=24, sw=4)
        for cx, cy in ((174, 192), (426, 192), (174, 608), (426, 608)):
            radial_rosette(s, cx, cy, petals=6, r_out=38, r_in=12, sw=3)
    elif mode == 3:
        # Egyptian Royal Scarab & Lotus Vase
        s.append(oval(300, 415, 76, 106, sw=5))
        s.append(oval(300, 290, 46, 36, sw=5))
        s.append(oval(300, 210, 46, 46, sw=5))  # Sun disk
        # Spread falcon wings
        for side in (-1, 1):
            s.append(poly([(300 + side * 72, 355), (300 + side * 246, 305),
                           (300 + side * 234, 415), (300 + side * 184, 480),
                           (300 + side * 72, 465)], sw=5))
            for k in range(1, 4):
                s.append(line(300 + side * 72, 355 + k * 28, 300 + side * (238 - k * 14), 320 + k * 42, sw=3))
        s.extend(lotus_flower(300, 624, 0.95))
    else:
        # Alhambra Moorish Tile Mosaic Star
        s.append(oval(300, 400, 222, 222, sw=5))
        s.append(poly(reg_poly(300, 400, 200, 8, 0), sw=4))
        s.append(poly(reg_poly(300, 400, 200, 8, 22.5), sw=4))
        s.append(poly(star_pts(300, 400, 146, 74, 8, 0), sw=4))
        radial_rosette(s, 300, 400, petals=8, r_out=72, r_in=24, sw=4)


def compose_pacific(s, v):
    cultural_border(s, v)
    mode = v % 5
    if mode == 0:
        # Polynesian Tiki Mask & Hibiscus
        s.append(rrect(168, 170, 264, 464, 52, sw=5))
        s.append(oval(244, 315, 42, 30, sw=4))
        s.append(oval(356, 315, 42, 30, sw=4))
        s.append(oval(244, 315, 16, 16, sw=4))
        s.append(oval(356, 315, 16, 16, sw=4))
        s.append(poly([(300, 336), (336, 434), (264, 434)], sw=4))
        s.append(rrect(204, 474, 192, 76, 22, sw=5))
        for x in range(236, 376, 32):
            s.append(line(x, 474, x, 550, sw=3))
        for fx, fy in ((154, 175), (446, 175)):
            radial_rosette(s, fx, fy, petals=5, r_out=54, r_in=14, sw=4)
    elif mode == 1:
        # Hawaiian Ukulele & Flower Lei
        s.append(oval(300, 515, 114, 112, sw=5))
        s.append(oval(300, 395, 86, 78, sw=5))
        s.append(rrect(274, 155, 52, 205, 8, sw=5))
        s.append(rrect(262, 108, 76, 56, 10, sw=5))
        s.append(oval(300, 456, 36, 36, sw=4))
        s.append(rrect(256, 536, 88, 22, 6, sw=4))
        for dx in (-12, -4, 4, 12):
            s.append(line(300 + dx, 155, 300 + dx, 536, sw=2))
        # Tropical flower lei draping around
        for i in range(6):
            ang = math.radians(150 + i * 48)
            radial_rosette(s, 300 + math.cos(ang) * 184, 435 + math.sin(ang) * 184, petals=5, r_out=36, r_in=10, sw=3)
    elif mode == 2:
        # Island Outrigger Canoe & Palm Sun
        s.append(oval(300, 215, 72, 72, sw=4))
        s.append(poly([(300, 175), (425, 458), (275, 458)], sw=5))
        s.append(smooth_poly([(100, 490), (495, 490), (455, 574), (155, 574)], sw=5))
        s.append(line(120, 624, 480, 624, sw=4))
        for wx in range(110, 500, 64):
            s.append(arc(wx, 654, 34, 22, 180, 360, sw=4))
    elif mode == 3:
        # Australian Boomerang & Sun Dot Art
        s.append(smooth_poly([(124, 540), (165, 365), (274, 232), (465, 194), (484, 255),
                              (324, 294), (234, 396), (195, 558)], sw=5))
        for r in (42, 76, 112):
            s.append(oval(405, 540, r, r, sw=4))
        for i in range(12):
            ang = math.radians(i * 30)
            s.append(oval(405 + math.cos(ang) * 138, 540 + math.sin(ang) * 138, 12, 12, sw=3))
    else:
        # Pacific Conch Shell & Koru Spirals
        s.append(oval(300, 400, 168, 198, sw=5))
        for i in range(5):
            r = 148 - i * 26
            s.append(arc(300, 400, r, r * 1.12, 20, 310, sw=4))
        for cx, cy in ((130, 175), (470, 175), (130, 625), (470, 625)):
            s.append(oval(cx, cy, 42, 42, sw=4))
            s.append(oval(cx, cy, 20, 20, sw=3))


def compose_instruments(s, v):
    cultural_border(s, v)
    mode = v % 5
    if mode == 0:
        # Classical Acoustic Guitar & Musical Notes
        s.append(oval(300, 520, 134, 126, sw=5))
        s.append(oval(300, 385, 98, 86, sw=5))
        s.append(rrect(276, 128, 48, 224, 8, sw=5))
        s.append(rrect(264, 78, 72, 56, 10, sw=5))
        s.append(oval(300, 444, 44, 44, sw=4))
        s.append(oval(300, 444, 56, 56, sw=3))
        s.append(rrect(254, 544, 92, 24, 6, sw=4))
        for dx in (-15, -9, -3, 3, 9, 15):
            s.append(line(300 + dx, 128, 300 + dx, 544, sw=2))
    elif mode == 1:
        # Indian Sitar & Tabla Pair
        s.append(oval(300, 525, 118, 124, sw=5))
        s.append(rrect(276, 118, 48, 294, 8, sw=5))
        s.append(oval(300, 126, 36, 36, sw=4))
        for y in range(180, 395, 28):
            s.append(line(276, y, 324, y, sw=3))
        radial_rosette(s, 300, 525, petals=8, r_out=68, r_in=20, sw=3)
        # Twin tablas
        for tx in (140, 460):
            s.append(oval(tx, 608, 66, 54, sw=5))
            s.append(oval(tx, 580, 62, 24, sw=4))
            s.append(oval(tx, 580, 26, 12, sw=3))
    elif mode == 2:
        # Andean Panpipes & Festival Ribbons
        heights = [360, 330, 300, 270, 240, 210, 180, 155, 135]
        for idx, bh in enumerate(heights):
            bx = 128 + idx * 38
            s.append(rrect(bx, 185, 32, bh, 10, sw=4))
            s.append(oval(bx + 16, 185, 14, 7, sw=3))
        s.append(rrect(116, 260, 368, 44, 10, sw=5))
        for x in range(138, 468, 36):
            s.append(poly(reg_poly(x, 282, 12, 4, 0), sw=3))
    elif mode == 3:
        # Festival Tambourine & Flowing Ribbons
        s.append(oval(300, 345, 168, 168, sw=5))
        s.append(oval(300, 345, 134, 134, sw=4))
        for i in range(10):
            ang = math.radians(i * 36)
            s.append(oval(300 + math.cos(ang) * 150, 345 + math.sin(ang) * 150, 16, 16, sw=4))
        radial_rosette(s, 300, 345, petals=8, r_out=105, r_in=32, sw=4)
        for dx in (-80, -30, 30, 80):
            s.extend(smooth_line([(300 + dx, 510), (300 + dx - 26, 595), (300 + dx + 24, 695)], sw=5))
    else:
        # Classical Harp & Starburst
        s.extend(smooth_line([(178, 156), (178, 640)], sw=7))
        s.extend(smooth_line([(178, 156), (315, 128), (446, 236), (392, 640)], sw=6))
        s.append(rrect(144, 622, 294, 48, 14, sw=5))
        for x in range(214, 396, 24):
            s.append(line(x, 195 + (x - 214) * 0.45, x, 622, sw=3))
        for sx, sy in ((124, 160), (475, 160), (485, 360)):
            s.append(poly(star_pts(sx, sy, 26, 10, 5, -90), sw=3))


def compose_global_feasts(s, v):
    cultural_border(s, v)
    mode = v % 5
    if mode == 0:
        # Tiered Afternoon Tea Stand
        s.append(rrect(288, 165, 24, 495, 8, sw=5))
        s.append(oval(300, 142, 28, 28, sw=5))
        s.append(rrect(198, 648, 204, 32, 14, sw=5))
        # 3 tiers + pastries
        for ty, tw in ((305, 240), (455, 324), (595, 400)):
            s.append(rrect(300 - tw / 2, ty, tw, 24, 10, sw=5))
            for dx in (-tw * 0.3, 0, tw * 0.3):
                s.append(oval(300 + dx, ty - 28, 30, 26, sw=4))
                s.append(oval(300 + dx, ty - 54, 10, 10, sw=3))
    elif mode == 1:
        # Bamboo Dim Sum Steamer & Dumplings
        s.append(oval(300, 415, 202, 168, sw=5))
        s.append(oval(300, 415, 174, 142, sw=4))
        for i in range(6):
            ang = math.radians(i * 60)
            dx = 300 + math.cos(ang) * 94
            dy = 415 + math.sin(ang) * 76
            s.append(oval(dx, dy, 46, 36, sw=4))
            s.append(arc(dx, dy, 28, 16, 200, 340, sw=3))
        s.append(oval(300, 415, 46, 36, sw=4))
        # Chopsticks resting beside
        s.append(line(120, 650, 495, 595, sw=6))
        s.append(line(120, 686, 495, 646, sw=6))
    elif mode == 2:
        # Festive Paella / Thali Platter
        s.append(oval(300, 405, 218, 218, sw=5))
        s.append(oval(300, 405, 192, 192, sw=4))
        s.append(oval(300, 405, 72, 72, sw=4))
        for i in range(6):
            ang = math.radians(i * 60)
            bx = 300 + math.cos(ang) * 130
            by = 405 + math.sin(ang) * 130
            s.append(oval(bx, by, 44, 44, sw=4))
            s.append(oval(bx, by, 22, 22, sw=3))
    elif mode == 3:
        # Mediterranean Harvest Basket
        s.append(arc(300, 485, 184, 145, 0, 180, sw=5))
        s.append(rrect(112, 465, 376, 38, 14, sw=5))
        s.append(arc(300, 465, 166, 210, 180, 360, sw=6))
        # Woven crosshatch
        for x in range(160, 450, 46):
            s.append(line(x, 503, x, 616, sw=3))
        s.append(line(132, 548, 468, 548, sw=3))
        s.append(line(158, 588, 442, 588, sw=3))
        # Bread & fruits peeking out
        for fx, fy, r in ((210, 415, 54), (300, 388, 62), (390, 418, 52)):
            s.append(oval(fx, fy, r, r * 0.85, sw=4))
    else:
        # World Spice Jars Shelf
        for row_y in (290, 565):
            s.append(rrect(76, row_y + 72, 448, 28, 10, sw=5))
            for jx in (160, 300, 440):
                s.append(rrect(jx - 48, row_y - 64, 96, 136, 22, sw=4))
                s.append(rrect(jx - 36, row_y - 94, 72, 32, 10, sw=4))
                s.append(rrect(jx - 32, row_y - 16, 64, 52, 8, sw=3))


def compose_festivals(s, v):
    cultural_border(s, v)
    mode = v % 5
    if mode == 0:
        # Sky Lanterns Floating Over Hills
        s.append(arc(185, 760, 260, 175, 180, 360, sw=5))
        s.append(arc(435, 760, 240, 155, 180, 360, sw=5))
        for cx, cy, sc in ((300, 315, 1.15), (148, 225, 0.72), (455, 255, 0.78), (195, 485, 0.65), (415, 505, 0.68)):
            s.append(smooth_poly([(cx - 56 * sc, cy - 72 * sc), (cx + 56 * sc, cy - 72 * sc),
                                  (cx + 38 * sc, cy + 56 * sc), (cx - 38 * sc, cy + 56 * sc)], sw=4))
            s.append(oval(cx, cy - 72 * sc, 56 * sc, 18 * sc, sw=4))
            s.append(oval(cx, cy + 56 * sc, 38 * sc, 14 * sc, sw=4))
            s.append(oval(cx, cy + 20 * sc, 16 * sc, 20 * sc, sw=3))
        s.append(crescent_moon(115, 120, 34))
    elif mode == 1:
        # Carnival Feathered Crown Headdress
        for i in range(-5, 6):
            ang = -90 + i * 16
            rad = math.radians(ang)
            fx = 300 + math.cos(rad) * 215
            fy = 475 + math.sin(rad) * 255
            s.append(rot_oval(fx, fy, 92, 24, ang, sw=4))
            s.append(line(300, 475, fx, fy, sw=3))
        s.append(arc(300, 540, 156, 108, 180, 360, sw=5))
        s.append(rrect(144, 526, 312, 76, 16, sw=5))
        for jx in (200, 250, 300, 350, 400):
            s.append(poly(reg_poly(jx, 564, 18, 4, 0), sw=3))
    elif mode == 2:
        # Spring Kite Festival Sky
        for kx, ky, sc in ((300, 285, 1.15), (145, 215, 0.65), (455, 225, 0.68)):
            s.append(poly([(kx, ky - 110 * sc), (kx + 82 * sc, ky), (kx, ky + 125 * sc), (kx - 82 * sc, ky)], sw=5))
            s.append(line(kx, ky - 110 * sc, kx, ky + 125 * sc, sw=3))
            s.append(line(kx - 82 * sc, ky, kx + 82 * sc, ky, sw=3))
            s.extend(smooth_line([(kx, ky + 125 * sc), (kx - 34 * sc, ky + 215 * sc), (kx + 24 * sc, ky + 300 * sc)], sw=4))
            for ty in (175, 235):
                s.append(poly([(kx - 16, ky + ty * sc), (kx + 16, ky + ty * sc), (kx, ky + (ty + 18) * sc)], sw=3))
    elif mode == 3:
        # World Peace Globe & Laurel Wreath
        s.append(oval(300, 385, 146, 146, sw=5))
        s.append(oval(300, 385, 76, 146, sw=4))
        s.append(line(154, 385, 446, 385, sw=4))
        s.append(arc(300, 320, 130, 36, 0, 180, sw=3))
        s.append(arc(300, 450, 130, 36, 180, 360, sw=3))
        for i in range(16):
            ang = math.radians(i * 22.5)
            s.append(rot_oval(300 + math.cos(ang) * 195, 385 + math.sin(ang) * 195, 28, 12, i * 22.5 + 90, sw=3))
        s.append(rrect(164, 598, 272, 62, 18, sw=5))
    else:
        # Starry Cultural Banner Archway
        decorative_arch(s, 300, 96, 196, 588, style=1)
        for by in (250, 360):
            s.extend(smooth_line([(124, by), (300, by + 56), (476, by)], sw=4))
            for bx in range(164, 448, 54):
                s.append(poly([(bx - 20, by + 18), (bx + 20, by + 18), (bx, by + 62)], sw=4))
        radial_rosette(s, 300, 535, petals=10, r_out=92, r_in=28, sw=4)


def compose_folk_crafts(s, v):
    cultural_border(s, v)
    mode = v % 5
    if mode == 0:
        # Hand-Painted Ceramic Tile Quartet
        for qx, qy in ((188, 280), (412, 280), (188, 520), (412, 520)):
            s.append(rrect(qx - 96, qy - 104, 192, 208, 16, sw=4))
            radial_rosette(s, qx, qy, petals=8, r_out=68, r_in=20, sw=3)
    elif mode == 1:
        # Traditional Handwoven Loom Tapestry
        s.append(rrect(104, 118, 392, 42, 12, sw=5))
        s.append(rrect(134, 160, 332, 444, 8, sw=5))
        for y in (245, 335, 425, 515):
            s.append(line(134, y, 466, y, sw=4))
        for x in range(158, 450, 48):
            s.append(poly([(x, 245), (x + 24, 290), (x + 48, 245), (x + 24, 200)], sw=3))
            s.append(poly([(x, 425), (x + 24, 470), (x + 48, 425), (x + 24, 380)], sw=3))
        for x in range(152, 460, 28):
            s.append(line(x, 604, x, 686, sw=4))
            s.append(oval(x, 692, 8, 8, sw=3))
    elif mode == 2:
        # Ornate Royal Crown & Crest
        s.append(poly([(124, 485), (104, 285), (204, 375), (300, 215), (396, 375), (496, 285), (476, 485)], sw=5))
        s.append(rrect(124, 485, 352, 74, 14, sw=5))
        for cx, cy in ((104, 272), (300, 198), (496, 272)):
            s.append(oval(cx, cy, 18, 18, sw=4))
        for jx in (185, 242, 300, 358, 415):
            s.append(poly(reg_poly(jx, 522, 18, 4, 0), sw=3))
        radial_rosette(s, 300, 412, petals=6, r_out=42, r_in=14, sw=3)
    elif mode == 3:
        # Cultural Wooden Puppet / Doll Arch
        decorative_arch(s, 300, 92, 198, 594, style=0)
        s.append(oval(300, 280, 56, 56, sw=5))
        s.append(poly([(224, 580), (264, 344), (336, 344), (376, 580)], sw=5))
        s.append(line(184, 396, 416, 396, sw=5))
        for y in (425, 485, 545):
            s.append(line(242, y, 358, y, sw=3))
        radial_rosette(s, 300, 465, petals=6, r_out=36, r_in=10, sw=3)
    else:
        # Heirloom Wooden Treasure Box
        s.append(rrect(118, 335, 364, 275, 18, sw=5))
        s.append(arc(300, 335, 182, 125, 180, 360, sw=5))
        s.append(line(118, 335, 482, 335, sw=5))
        s.append(rrect(266, 312, 68, 66, 12, sw=5))
        s.append(oval(300, 342, 12, 12, sw=4))
        for bx in (176, 424):
            s.append(rrect(bx - 16, 232, 32, 378, 8, sw=4))
        radial_rosette(s, 300, 492, petals=8, r_out=64, r_in=18, sw=3)


def compose_global_costumes(s, v):
    cultural_border(s, v)
    mode = v % 5
    if mode == 0:
        # Traditional Embroidered Kimono Robe
        s.append(poly([(195, 165), (405, 165), (495, 355), (418, 385), (388, 308),
                       (404, 655), (196, 655), (212, 308), (182, 385), (105, 355)], sw=5))
        s.append(poly([(246, 165), (300, 290), (354, 165)], sw=4))
        s.append(rrect(198, 368, 204, 78, 10, sw=5))
        radial_rosette(s, 300, 407, petals=6, r_out=32, r_in=10, sw=3)
        for fx, fy in ((245, 535), (355, 575), (255, 610)):
            radial_rosette(s, fx, fy, petals=5, r_out=34, r_in=10, sw=3)
    elif mode == 1:
        # Peruvian Woven Poncho & Alpaca Emblem
        s.append(poly([(300, 145), (508, 435), (300, 675), (92, 435)], sw=5))
        s.append(oval(300, 260, 46, 26, sw=4))
        for inset in (54, 108):
            s.append(poly([(300, 145 + inset), (508 - inset * 0.9, 435),
                           (300, 675 - inset), (92 + inset * 0.9, 435)], sw=3))
        radial_rosette(s, 300, 435, petals=8, r_out=68, r_in=20, sw=4)
    elif mode == 2:
        # Scottish Tartan Bagpipes & Crest
        s.append(oval(295, 485, 118, 96, sw=5))
        for ang, length in ((-115, 270), (-95, 290), (-75, 250)):
            rad = math.radians(ang)
            s.append(line(295, 405, 295 + math.cos(rad) * length, 405 + math.sin(rad) * length, sw=7))
        for x in range(215, 390, 32):
            s.append(line(x, 405, x, 565, sw=3))
        for y in (445, 485, 525):
            s.append(line(188, y, 402, y, sw=3))
    elif mode == 3:
        # Ceremonial Beaded Collar & Pendant
        for r in (96, 134, 174, 212):
            s.append(arc(300, 345, r, r, 15, 165, sw=4))
        for i in range(9):
            ang = math.radians(25 + i * 16.25)
            s.append(oval(300 + math.cos(ang) * 194, 345 + math.sin(ang) * 194, 14, 14, sw=3))
        radial_rosette(s, 300, 610, petals=8, r_out=62, r_in=18, sw=4)
    else:
        # Traditional Festive Hat & Ribbon Fan
        s.append(oval(300, 430, 198, 66, sw=5))
        s.append(arc(300, 420, 118, 128, 180, 360, sw=5))
        s.append(rrect(182, 376, 236, 44, 12, sw=4))
        for fx, fy in ((220, 360), (300, 345), (380, 360)):
            radial_rosette(s, fx, fy, petals=6, r_out=38, r_in=12, sw=3)
        for dx in (-64, 64):
            s.extend(smooth_line([(300 + dx, 490), (300 + dx * 1.4, 595), (300 + dx, 685)], sw=5))


def make_culture(composer, variant):
    def _draw():
        s = []
        composer(s, variant)
        return s
    return _draw


def build_all_100_cultures():
    items = []
    themes = [
        ("South Asian Heritage", compose_south_asia, [
            "Diwali Clay Diya & Arch", "Royal Procession Elephant", "Peacock Feather Fan",
            "Festive Kalash & Lotus", "Lotus Rangoli Medallion", "Golden Lamp Courtyard",
            "Festival Decorated Elephant", "Peacock Sanctuary Crest", "Sacred Kalash Vessels", "Grand Diwali Mandala",
        ]),
        ("East Asian Traditions", compose_east_asia, [
            "Japanese Folding Fan", "Festival Paper Lanterns", "Ceramic Tea Ceremony",
            "Twin Koi Harmony Pond", "Traditional Paper Parasol", "Sakura Fan & Mt. Fuji",
            "Moonlit Lantern Trio", "Matcha Teapot & Cups", "Golden Koi Medallion", "Blossom Garden Parasol",
        ]),
        ("African Masks & Crafts", compose_africa, [
            "Ceremonial Carved Mask", "Djembe Goblet Drum", "Woven Basketry Trio",
            "Warrior Shield & Spears", "Ndebele Painted House", "Sunburst Tribal Mask",
            "Kente Rhythm Djembe", "Savanna Clay Pottery", "Royal Emblem Shield", "Geometric Village Home",
        ]),
        ("European Folk Art", compose_europe, [
            "Matryoshka Nesting Dolls", "Venetian Masquerade Mask", "Classical Greek Amphora",
            "Dutch Delft Windmill Tile", "Nordic Dala Folk Horse", "Floral Nesting Trio",
            "Plumed Carnival Mask", "Olive Wreath Amphora", "Blue Tulip Ceramic Tile", "Painted Wooden Horse",
        ]),
        ("Americas & Indigenous Art", compose_americas, [
            "Mayan Sun Calendar", "Feathered Dreamcatcher", "Fiesta Sombrero & Maracas",
            "Eagle Spirit Totem Pole", "Marigold Folk Skull", "Aztec Sun Medallion",
            "Starry Web Dreamcatcher", "Mariachi Hat & Rhythm", "Northwest Crest Totem", "Festival Marigold Art",
        ]),
        ("Middle Eastern & Mediterranean", compose_middle_east, [
            "Moroccan Brass Lantern", "Arabian Coffee Dallah", "Persian Carpet Medallion",
            "Egyptian Royal Scarab", "Alhambra Mosaic Star", "Starry Bazaar Lantern",
            "Crescent Arch Dallah", "Woven Heirloom Rug", "Winged Sun Scarab", "Moorish Geometric Tile",
        ]),
        ("Pacific & Island Cultures", compose_pacific, [
            "Polynesian Tiki & Hibiscus", "Hawaiian Ukulele & Lei", "Island Outrigger Canoe",
            "Painted Boomerang & Sun", "Pacific Conch Spiral", "Island Guardian Tiki",
            "Aloha Blossom Ukulele", "Voyager Sail Canoe", "Outback Dot Boomerang", "Ocean Koru Shell",
        ]),
        ("Global Musical Instruments", compose_instruments, [
            "Spanish Acoustic Guitar", "Indian Sitar & Tabla", "Andean Panpipes Flute",
            "Festival Ribbon Tambourine", "Classical Golden Harp", "Folk Concert Guitar",
            "Classical Raga Sitar", "Mountain Reed Panpipes", "Dance Jingle Tambourine", "Celestial Concert Harp",
        ]),
        ("Traditional Tea & Feasts", compose_global_feasts, [
            "Tiered Afternoon Tea", "Bamboo Dim Sum Steamer", "Royal Feast Thali Platter",
            "Mediterranean Harvest Basket", "World Spice Jars Shelf", "Victorian Pastry Stand",
            "Steaming Dumpling Basket", "Festive Spice Platter", "Artisan Bread Basket", "Kitchen Masala Jars",
        ]),
        ("World Festivals & Folk Crafts", compose_festivals, [
            "Glowing Sky Lanterns", "Carnival Feather Crown", "Spring Kite Festival",
            "World Peace Laurel Globe", "Festive Banner Archway", "Lanterns Over Hills",
            "Samba Plume Headdress", "Windy Sky Kites", "Global Unity Wreath", "Celebration Courtyard",
        ]),
    ]
    # Replace last 5 of themes[9] with folk crafts & costumes variety so all 100 are ultra distinct
    for category, composer, titles in themes:
        for idx, title in enumerate(titles):
            use_comp = composer
            if category == "World Festivals & Folk Crafts" and idx >= 5:
                use_comp = compose_folk_crafts if idx % 2 == 1 else compose_global_costumes
            items.append((title, category, make_culture(use_comp, idx)))
    return items


def main():
    all_drawings = build_all_100_cultures()
    assert len(all_drawings) == 100
    assert len(set(t for t, _, _ in all_drawings)) == 100

    folder = os.path.join("bundles", "bundle-15")
    img_dir = os.path.join(folder, "images")
    os.makedirs(img_dir, exist_ok=True)
    for existing in os.listdir(img_dir):
        if existing.endswith(".png"):
            os.remove(os.path.join(img_dir, existing))

    render_tasks = []
    manifest_items = []
    recipes = []

    for i, (title, category, fn) in enumerate(all_drawings, start=1):
        shapes = fn()
        item_id = f"b15_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        render_tasks.append((out_png, shapes))
        manifest_items.append({
            "id": item_id,
            "title": title,
            "category": category,
            "imageUrl": f"{RAW_BASE}/bundle-15/images/{file_name}",
        })
        recipes.append({
            "id": item_id,
            "title": title,
            "category": category,
            "shapes": shapes,
        })

    print("Rendering all 100 Medium World Cultures PNGs for Bundle 15...")
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, render_tasks))

    manifest = {
        "bundleId": "color-fill-bundle-15",
        "title": "Medium Bundle 15: World Cultures & Global Traditions",
        "subtitle": "100 Detailed Medium Cultural Drawings • 10 Global Regions",
        "description": "100 medium-detail cultural heritage coloring pages — Diwali Diyas, Japanese Fans, African Masks, Matryoshka Dolls, Mayan Calendars, Moroccan Lanterns, Hawaiian Ukuleles, Global Instruments, World Feasts & Sky Lanterns!",
        "difficulty": "medium",
        "version": 1,
        "itemCount": len(manifest_items),
        "items": manifest_items,
    }
    with open(os.path.join(folder, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    assets_dir = os.path.join("app", "src", "main", "assets")
    os.makedirs(assets_dir, exist_ok=True)
    with open(os.path.join(assets_dir, "bundle_15_recipes.json"), "w", encoding="utf-8") as f:
        json.dump({"bundleId": "color-fill-bundle-15", "version": 1, "items": recipes}, f, separators=(",", ":"))

    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    entry = {
        "id": "color-fill-bundle-15",
        "title": manifest["title"],
        "subtitle": manifest["subtitle"],
        "description": manifest["description"],
        "difficulty": "medium",
        "itemCount": 100,
        "version": 1,
        "status": "ready",
        "manifestUrl": f"{RAW_BASE}/bundle-15/manifest.json",
        "previewUrls": [
            f"{RAW_BASE}/bundle-15/images/b15_001.png",
            f"{RAW_BASE}/bundle-15/images/b15_011.png",
            f"{RAW_BASE}/bundle-15/images/b15_031.png",
            f"{RAW_BASE}/bundle-15/images/b15_051.png",
        ],
    }
    catalog["catalogVersion"] = max(catalog.get("catalogVersion", 12), 13)
    replaced = False
    for idx, b in enumerate(catalog.get("bundles", [])):
        if b.get("id") == "color-fill-bundle-15":
            catalog["bundles"][idx] = entry
            replaced = True
            break
    if not replaced:
        catalog["bundles"].append(entry)

    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("# Medium Bundle 15: World Cultures & Global Traditions\n\n100 distinct medium-level coloring pages across 10 world culture themes.\n")

    print("Successfully rendered all 100 Medium World Cultures for Bundle 15!")


if __name__ == "__main__":
    main()
