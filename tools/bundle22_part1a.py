#!/usr/bin/env python3
"""
Medium Bundle 22: Computer Hardware & Digital Studio — Part 1A (Drawings 1–25)

25 genuinely unique, studio-grade Medium-level computer hardware & workspace coloring pages:
  1. Desktop Workstations & Desks (1–10)
  2. PC Towers & Custom Builds (11–20)
  3. Processors, Motherboards & Core Parts (21–25)

Every non-frame shape stays cleanly inside x=44..556, y=44..756.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
    line,
    open_curve,
    oval,
    page_frame as _raw_page_frame,
    poly,
    reg_poly,
    ribbon,
    rot_oval,
    rrect,
    smooth_poly,
    star_pts,
)


def _clamp(x, y):
    return (max(44.0, min(556.0, float(x))), max(44.0, min(756.0, float(y))))


def rect(x, y, w, h, fill="white", sw=3.2):
    x1, y1 = _clamp(x, y)
    x2, y2 = _clamp(x + w, y + h)
    return poly([(x1, y1), (x2, y1), (x2, y2), (x1, y2)], fill=fill, sw=sw)


def page_frame(style="double"):
    s = []
    _raw_page_frame(
        s,
        style if style in ("clean", "double", "arch", "corners", "medallion", "scroll") else "double",
    )
    return s


def fan_wheel(s, cx, cy, r, blades=7, hub_r=None, sw=2.6):
    """Crisp closed-blade cooling fan wheel inside a circular shroud."""
    if hub_r is None:
        hub_r = max(12.0, r * 0.30)
    s.append(oval(cx, cy, r, r, fill="white", sw=sw + 0.8))
    for k in range(blades):
        a0 = math.radians(k * (360.0 / blades))
        a1 = a0 + 0.44
        a2 = a0 + 0.72
        pts = [
            (cx + math.cos(a0) * hub_r, cy + math.sin(a0) * hub_r),
            (cx + math.cos(a0 + 0.18) * (r * 0.68), cy + math.sin(a0 + 0.18) * (r * 0.68)),
            (cx + math.cos(a1) * (r * 0.94), cy + math.sin(a1) * (r * 0.94)),
            (cx + math.cos(a2) * (r * 0.90), cy + math.sin(a2) * (r * 0.90)),
            (cx + math.cos(a1 + 0.12) * (r * 0.58), cy + math.sin(a1 + 0.12) * (r * 0.58)),
            (cx + math.cos(a1 - 0.10) * hub_r, cy + math.sin(a1 - 0.10) * hub_r),
        ]
        s.append(smooth_poly(pts, fill="white", sw=max(2.0, sw - 0.3)))
    s.append(oval(cx, cy, hub_r, hub_r, fill="white", sw=sw + 0.4))
    s.append(oval(cx, cy, hub_r * 0.42, hub_r * 0.42, fill="white", sw=max(1.8, sw - 0.6)))


def code_lines(s, x, y, w, rows=6, gap=16, sw=2.2):
    """Structured syntax-block bars inside a monitor screen."""
    patterns = [(0.0, 0.48), (0.08, 0.74), (0.16, 0.60), (0.16, 0.82), (0.08, 0.54), (0.0, 0.36)]
    for i in range(rows):
        ind, frac = patterns[i % len(patterns)]
        s.append(rrect(x + ind * w, y + i * gap, w * frac, max(6.0, gap * 0.46), 3, fill="white", sw=sw))


def potted_plant(s, cx, bottom_y, scale=1.0, sw=2.6):
    """Cute realistic studio desk succulent in a geometric ceramic pot."""
    r = scale
    s.append(poly([
        (cx - 22 * r, bottom_y - 36 * r), (cx + 22 * r, bottom_y - 36 * r),
        (cx + 16 * r, bottom_y), (cx - 16 * r, bottom_y),
    ], fill="white", sw=sw))
    s.append(rrect(cx - 25 * r, bottom_y - 44 * r, 50 * r, 10 * r, 4, fill="white", sw=sw))
    for ang, rx, ry, dy in ((-40, 10, 24, -56), (40, 10, 24, -56), (-18, 11, 30, -64), (18, 11, 30, -64), (0, 11, 34, -68)):
        s.append(rot_oval(cx + math.sin(math.radians(ang)) * 18 * r, bottom_y + dy * r, rx * r, ry * r, ang, fill="white", sw=sw))


def coffee_mug(s, x, y, w=36, h=42, sw=2.6):
    """Studio desk ceramic coffee mug with rising steam curves."""
    s.append(oval(x + w, y + h * 0.5, 11, 13, fill="white", sw=sw))
    s.append(oval(x + w, y + h * 0.5, 5, 7, fill="white", sw=sw - 0.6))
    s.append(rrect(x, y, w, h, 7, fill="white", sw=sw))
    s.append(line(x + 4, y + 10, x + w - 4, y + 10, sw=2.0))
    s.extend(open_curve([(x + w * 0.35, y - 6), (x + w * 0.25, y - 20), (x + w * 0.42, y - 34)], sw=2.2))
    s.extend(open_curve([(x + w * 0.68, y - 6), (x + w * 0.78, y - 20), (x + w * 0.62, y - 34)], sw=2.2))


def desk_keyboard(s, x, y, w, h, rows=3, cols=9, sw=2.4):
    """Perspective or top-front studio keyboard with crisp tappable key rows."""
    s.append(rrect(x, y, w, h, 8, fill="white", sw=sw + 0.8))
    pad = 8
    rh = (h - pad * 2) / rows
    cw = (w - pad * 2) / cols
    for r in range(rows):
        ry = y + pad + r * rh
        if r == rows - 1:
            left_cols = max(1, cols // 4)
            right_cols = max(1, cols // 4)
            mid_cols = max(1, cols - left_cols - right_cols)
            s.append(rrect(x + pad + 2, ry + 2, cw * left_cols - 4, rh - 4, 3, fill="white", sw=max(1.8, sw - 0.5)))
            s.append(rrect(x + pad + cw * left_cols + 2, ry + 2, cw * mid_cols - 4, rh - 4, 3, fill="white", sw=max(1.8, sw - 0.5)))
            s.append(rrect(x + pad + cw * (left_cols + mid_cols) + 2, ry + 2, cw * right_cols - 4, rh - 4, 3, fill="white", sw=max(1.8, sw - 0.5)))
        else:
            for c in range(cols):
                s.append(rrect(x + pad + c * cw + 2, ry + 2, cw - 4, rh - 4, 3, fill="white", sw=max(1.8, sw - 0.5)))


def open_arc_curve(s, cx, cy, rx, ry, a_start, a_end, steps=10, sw=2.8):
    """Smooth open elliptical arc using short line segments (no PIL chord artifacts)."""
    pts = []
    for i in range(steps + 1):
        a = math.radians(a_start + (a_end - a_start) * (i / float(steps)))
        pts.append((cx + math.cos(a) * rx, cy + math.sin(a) * ry))
    for i in range(len(pts) - 1):
        s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=sw))


# ===========================================================================
# 01–10: DESKTOP WORKSTATIONS & DESKS
# ===========================================================================

def draw_01_dual_monitor_developer_desk():
    s = page_frame("double")
    # Wall floating shelf with books & small planter above monitors
    s.append(rrect(112, 114, 376, 18, 5, fill="white", sw=3.2))
    for bx, bw, bh in ((132, 22, 52), (156, 18, 44), (176, 26, 56), (204, 20, 48)):
        s.append(rect(bx, 114 - bh, bw, bh, fill="white", sw=2.6))
    potted_plant(s, 434, 114, scale=0.85)
    # Desk surface & legs
    s.append(rect(62, 514, 476, 28, fill="white", sw=4.0))
    s.append(rect(82, 542, 28, 174, fill="white", sw=3.6))
    s.append(rect(490, 542, 28, 174, fill="white", sw=3.6))
    # Under-desk drawer pedestal on right
    s.append(rrect(362, 542, 126, 152, 8, fill="white", sw=3.4))
    for dy in (558, 606, 654):
        s.append(rrect(376, dy, 98, 36, 6, fill="white", sw=2.6))
        s.append(line(412, dy + 18, 438, dy + 18, sw=2.6))
    # Dual monitor articulating arm stand
    s.append(rect(288, 412, 24, 102, fill="white", sw=3.4))
    s.append(rrect(236, 496, 128, 18, 6, fill="white", sw=3.2))
    # Left monitor (angled slightly right)
    s.append(poly([(72, 242), (288, 256), (288, 424), (72, 434)], fill="white", sw=3.8))
    s.append(poly([(86, 258), (274, 270), (274, 404), (86, 412)], fill="white", sw=2.8))
    code_lines(s, 102, 284, 150, rows=6, gap=18, sw=2.2)
    # Right monitor (angled slightly left)
    s.append(poly([(312, 256), (528, 242), (528, 434), (312, 424)], fill="white", sw=3.8))
    s.append(poly([(326, 270), (514, 258), (514, 412), (326, 404)], fill="white", sw=2.8))
    # UI flowchart / chart graphic on right screen
    s.append(rrect(344, 286, 148, 48, 8, fill="white", sw=2.4))
    for i, bh in enumerate((34, 52, 28, 62, 44)):
        s.append(rect(352 + i * 28, 396 - bh, 18, bh, fill="white", sw=2.2))
    # Desk mat, keyboard, mouse & coffee mug!
    s.append(rrect(128, 464, 296, 50, 10, fill="white", sw=2.8))
    desk_keyboard(s, 144, 472, 198, 36, rows=3, cols=8, sw=2.2)
    s.append(rrect(362, 474, 34, 32, 14, fill="white", sw=2.6))
    coffee_mug(s, 456, 470, w=34, h=42, sw=2.6)
    return s


def draw_02_cozy_window_coding_corner():
    s = page_frame("arch")
    # Sunny arched window overlooking distant hills & clouds behind desk!
    s.append(rrect(126, 98, 348, 294, 144, fill="white", sw=3.8))
    s.append(rrect(144, 116, 312, 260, 128, fill="white", sw=2.8))
    s.append(line(300, 116, 300, 376, sw=2.8))
    s.append(line(144, 256, 456, 256, sw=2.8))
    s.append(oval(222, 186, 26, 26, fill="white", sw=2.6))
    s.append(smooth_poly([(146, 374), (218, 316), (312, 342), (398, 304), (454, 374)], fill="white", sw=2.6))
    # Cozy wooden tabletop & angled legs
    s.append(rrect(62, 526, 476, 32, 8, fill="white", sw=4.0))
    s.append(poly([(96, 558), (126, 558), (102, 718), (74, 718)], fill="white", sw=3.6))
    s.append(poly([(474, 558), (504, 558), (526, 718), (498, 718)], fill="white", sw=3.6))
    # Articulated architect desk lamp on left
    s.append(rrect(86, 506, 68, 20, 8, fill="white", sw=3.0))
    s.append(ribbon([(118, 506), (86, 412), (146, 336)], [8, 7, 7], fill="white", sw=2.8))
    s.append(poly([(132, 318), (186, 356), (148, 396), (118, 358)], fill="white", sw=3.2))
    # Open sleek laptop centered on desk
    s.append(rrect(196, 348, 212, 142, 14, fill="white", sw=3.8))
    s.append(rrect(210, 362, 184, 114, 8, fill="white", sw=2.6))
    code_lines(s, 224, 378, 152, rows=5, gap=17, sw=2.0)
    s.append(poly([(196, 490), (408, 490), (434, 526), (170, 526)], fill="white", sw=3.6))
    # Potted plant & coffee cup on right side
    potted_plant(s, 488, 526, scale=1.05)
    coffee_mug(s, 424, 484, w=32, h=40, sw=2.6)
    return s


def draw_03_ultrawide_creative_studio_desk():
    s = page_frame("corners")
    # Acoustic foam sound-treatment diamond panels on studio wall!
    for ax in (136, 244, 356, 464):
        s.append(poly(reg_poly(ax, 156, 44, 4, 0), fill="white", sw=2.6))
        s.append(poly(reg_poly(ax, 156, 22, 4, 0), fill="white", sw=2.0))
    # Desk slab & steel trestle legs
    s.append(rect(56, 536, 488, 28, fill="white", sw=4.0))
    s.append(rect(76, 564, 24, 150, fill="white", sw=3.4))
    s.append(rect(500, 564, 24, 150, fill="white", sw=3.4))
    s.append(rect(100, 654, 400, 18, fill="white", sw=3.0))
    # Left & Right studio reference monitor speakers on stands
    for sx in (68, 464):
        s.append(rrect(sx, 364, 68, 134, 10, fill="white", sw=3.4))
        s.append(oval(sx + 34, 400, 16, 16, fill="white", sw=2.6))
        s.append(oval(sx + 34, 456, 24, 24, fill="white", sw=2.8))
        s.append(oval(sx + 34, 456, 9, 9, fill="white", sw=2.0))
        s.append(rect(sx + 20, 498, 28, 38, fill="white", sw=2.8))
    # Curved 34" ultrawide monitor displaying video editing timeline!
    s.append(poly([(276, 434), (324, 434), (344, 514), (256, 514)], fill="white", sw=3.4))
    s.append(rrect(218, 510, 164, 22, 8, fill="white", sw=3.4))
    s.append(smooth_poly([
        (146, 256), (300, 272), (454, 256),
        (458, 352), (454, 444),
        (300, 434), (146, 444), (142, 352),
    ], fill="white", sw=4.0))
    s.append(rrect(162, 280, 276, 136, 10, fill="white", sw=2.6))
    # Preview frame & multi-track timeline inside ultrawide screen
    s.append(rrect(176, 290, 138, 66, 6, fill="white", sw=2.2))
    s.append(rrect(324, 290, 100, 66, 6, fill="white", sw=2.2))
    for ty in (366, 384, 400):
        s.append(rrect(176, ty, 248, 11, 4, fill="white", sw=2.0))
    # Keyboard & color-grading dial on desk
    desk_keyboard(s, 178, 540, 194, 34, rows=3, cols=8, sw=2.2)
    s.append(oval(412, 556, 22, 16, fill="white", sw=2.6))
    return s


def draw_04_vertical_split_screen_coder():
    s = page_frame("double")
    # Desk slab
    s.append(rect(58, 554, 484, 28, fill="white", sw=4.0))
    s.append(rect(86, 582, 28, 136, fill="white", sw=3.6))
    s.append(rect(486, 582, 28, 136, fill="white", sw=3.6))
    # Tall vertical portrait coding monitor on left!
    s.append(rect(136, 476, 28, 78, fill="white", sw=3.2))
    s.append(rrect(104, 536, 92, 18, 6, fill="white", sw=3.0))
    s.append(rrect(76, 146, 148, 336, 16, fill="white", sw=4.0))
    s.append(rrect(92, 164, 116, 298, 10, fill="white", sw=2.8))
    code_lines(s, 104, 184, 92, rows=12, gap=21, sw=2.0)
    # Main wide horizontal monitor on right!
    s.append(rect(368, 444, 34, 110, fill="white", sw=3.4))
    s.append(rrect(318, 536, 134, 18, 6, fill="white", sw=3.2))
    s.append(rrect(246, 212, 282, 236, 18, fill="white", sw=4.0))
    s.append(rrect(264, 230, 246, 194, 10, fill="white", sw=2.8))
    # App preview dashboard blocks inside wide screen
    s.append(rrect(280, 246, 214, 34, 6, fill="white", sw=2.2))
    s.append(rrect(280, 292, 98, 114, 8, fill="white", sw=2.2))
    s.append(rrect(390, 292, 104, 52, 8, fill="white", sw=2.2))
    s.append(rrect(390, 354, 104, 52, 8, fill="white", sw=2.2))
    # Broadcast microphone on scissor boom arm coming from top-right!
    s.append(ribbon([(528, 134), (446, 112), (382, 174)], [7, 7, 6], fill="white", sw=2.6))
    s.append(rrect(354, 162, 34, 52, 14, fill="white", sw=3.0))
    # Compact 65% mechanical keyboard & mouse below
    desk_keyboard(s, 232, 588, 206, 48, rows=3, cols=8, sw=2.4)
    s.append(rrect(456, 594, 38, 42, 16, fill="white", sw=2.8))
    return s


def draw_05_standing_ergonomic_tech_desk():
    s = page_frame("clean")
    # Motorized dual-column standing desk silhouette!
    s.append(rrect(72, 396, 456, 30, 8, fill="white", sw=4.2))
    # Digital height-preset memory keypad under right front edge
    s.append(rrect(418, 426, 86, 28, 6, fill="white", sw=2.8))
    for kx in (434, 454, 474, 490):
        s.append(oval(kx, 440, 5, 5, fill="white", sw=2.0))
    # Telescoping motorized T-frame steel legs (3 nested segments!)
    for lx in (132, 426):
        s.append(rect(lx, 426, 42, 84, fill="white", sw=3.4))
        s.append(rect(lx + 5, 510, 32, 92, fill="white", sw=3.2))
        s.append(rect(lx + 9, 602, 24, 96, fill="white", sw=3.2))
        s.append(rrect(lx - 26, 696, 94, 24, 8, fill="white", sw=3.8))
    # Under-desk cable management basket + coiled power lead
    s.append(rrect(214, 434, 172, 38, 8, fill="white", sw=2.8))
    s.extend(open_curve([(300, 472), (300, 548), (274, 604), (314, 668), (294, 718)], sw=3.0))
    # Sleek center workstation monitor + laptop riser on standing desk!
    s.append(rect(282, 314, 36, 82, fill="white", sw=3.2))
    s.append(rrect(236, 382, 128, 16, 6, fill="white", sw=3.0))
    s.append(rrect(166, 134, 268, 186, 16, fill="white", sw=4.0))
    s.append(rrect(182, 150, 236, 150, 10, fill="white", sw=2.8))
    # Health/activity rings graphic on monitor
    s.append(oval(246, 224, 42, 42, fill="white", sw=2.8))
    s.append(oval(246, 224, 26, 26, fill="white", sw=2.4))
    code_lines(s, 306, 176, 96, rows=5, gap=20, sw=2.2)
    # Potted succulent & water bottle on desk corners
    potted_plant(s, 114, 396, scale=0.95)
    s.append(rrect(466, 312, 34, 84, 12, fill="white", sw=3.0))
    s.append(rrect(472, 294, 22, 18, 5, fill="white", sw=2.8))
    return s


def draw_06_triple_monitor_flight_cockpit():
    s = page_frame("double")
    # Panoramic 3-monitor curved simulator desk!
    s.append(rrect(62, 528, 476, 32, 10, fill="white", sw=4.0))
    # Center horizon display
    s.append(rrect(198, 224, 204, 198, 14, fill="white", sw=3.8))
    s.append(rrect(210, 238, 180, 168, 8, fill="white", sw=2.8))
    # Left wing angled monitor
    s.append(poly([(62, 196), (190, 228), (190, 420), (62, 444)], fill="white", sw=3.8))
    s.append(poly([(74, 214), (178, 240), (178, 404), (74, 424)], fill="white", sw=2.6))
    # Right wing angled monitor
    s.append(poly([(410, 228), (538, 196), (538, 444), (410, 420)], fill="white", sw=3.8))
    s.append(poly([(422, 240), (526, 214), (526, 424), (422, 404)], fill="white", sw=2.6))
    # Continuous sky horizon, runway & radar instruments spanning all 3 monitors!
    s.append(line(74, 316, 178, 322, sw=2.4))
    s.append(line(210, 322, 390, 322, sw=2.4))
    s.append(line(422, 322, 526, 316, sw=2.4))
    s.append(poly([(276, 322), (324, 322), (358, 406), (242, 406)], fill="white", sw=2.4))
    s.append(line(300, 328, 300, 400, sw=2.4))
    # Cockpit flight instrument dials on side screens
    for dx in (112, 148):
        s.append(oval(dx, 368, 16, 16, fill="white", sw=2.2))
    for dx in (452, 488):
        s.append(oval(dx, 368, 16, 16, fill="white", sw=2.2))
    # Heavy flight-yoke controller mounted front-center!
    s.append(rrect(246, 456, 108, 72, 12, fill="white", sw=3.4))
    s.append(rrect(282, 484, 36, 74, 8, fill="white", sw=3.2))
    s.append(smooth_poly([
        (206, 566), (206, 496), (236, 496), (242, 558),
        (358, 558), (364, 496), (394, 496), (394, 566),
        (366, 616), (234, 616),
    ], fill="white", sw=3.8))
    # Dual throttle quadrant on left & rudder pedals below!
    s.append(rrect(86, 476, 86, 52, 10, fill="white", sw=3.2))
    s.append(rect(108, 434, 14, 44, fill="white", sw=2.8))
    s.append(rect(136, 444, 14, 34, fill="white", sw=2.8))
    s.append(rrect(98, 424, 34, 14, 5, fill="white", sw=2.8))
    s.append(rrect(126, 434, 34, 14, 5, fill="white", sw=2.8))
    # Rudder foot pedals at bottom
    s.append(rrect(186, 646, 72, 68, 12, fill="white", sw=3.2))
    s.append(rrect(342, 646, 72, 68, 12, fill="white", sw=3.2))
    s.append(line(258, 680, 342, 680, sw=3.2))
    return s


def draw_07_minimalist_all_in_one_studio():
    s = page_frame("scroll")
    # Minimalist framed wall art poster above desk
    s.append(rrect(186, 88, 228, 114, 10, fill="white", sw=3.0))
    s.append(oval(252, 146, 32, 32, fill="white", sw=2.4))
    s.append(poly([(288, 184), (344, 118), (392, 184)], fill="white", sw=2.4))
    # Clean sleek All-in-One studio display with tapered aluminum stand!
    s.append(poly([(270, 466), (330, 466), (354, 558), (246, 558)], fill="white", sw=3.6))
    s.append(rrect(214, 554, 172, 18, 6, fill="white", sw=3.4))
    s.append(rrect(112, 224, 376, 250, 20, fill="white", sw=4.2))
    s.append(line(114, 426, 486, 426, sw=3.0))
    s.append(rrect(128, 240, 344, 172, 10, fill="white", sw=2.8))
    # Crisp geometric mountain wallpaper inside All-in-One screen
    s.append(oval(398, 286, 22, 22, fill="white", sw=2.4))
    s.append(poly([(130, 410), (218, 304), (306, 410)], fill="white", sw=2.6))
    s.append(poly([(246, 410), (344, 294), (470, 410)], fill="white", sw=2.6))
    # Minimalist desk line, wireless keyboard, trackpad & desk succulent
    s.append(rrect(58, 572, 484, 24, 8, fill="white", sw=3.8))
    desk_keyboard(s, 142, 622, 236, 56, rows=3, cols=9, sw=2.4)
    s.append(rrect(400, 622, 68, 56, 10, fill="white", sw=2.8))
    potted_plant(s, 104, 572, scale=0.9)
    coffee_mug(s, 476, 530, w=34, h=42, sw=2.6)
    return s


def draw_08_isometric_home_office_desk():
    s = page_frame("corners")
    # Isometric 3/4 view L-shaped workstation desk!
    # Main tabletop diamond/L slab
    s.append(poly([
        (300, 266), (528, 378), (434, 434), (300, 368),
        (166, 434), (72, 378),
    ], fill="white", sw=4.0))
    # Tabletop front thickness edges
    s.append(poly([(72, 378), (166, 434), (166, 456), (72, 400)], fill="white", sw=3.4))
    s.append(poly([(166, 434), (300, 368), (300, 390), (166, 456)], fill="white", sw=3.4))
    s.append(poly([(300, 368), (434, 434), (434, 456), (300, 390)], fill="white", sw=3.4))
    s.append(poly([(434, 434), (528, 378), (528, 400), (434, 456)], fill="white", sw=3.4))
    # Desk legs
    for lx, ly in ((88, 410), (156, 450), (438, 450), (506, 410)):
        s.append(rect(lx, ly, 16, 152, fill="white", sw=3.2))
    # Isometric PC tower standing on left wing!
    s.append(poly([(106, 212), (176, 178), (222, 202), (222, 344), (152, 378), (106, 354)], fill="white", sw=3.6))
    s.append(line(152, 236, 152, 378, sw=2.8))
    s.append(line(106, 212, 152, 236, sw=2.8))
    s.append(line(152, 236, 222, 202, sw=2.8))
    # Isometric monitor on right wing!
    s.append(poly([(314, 154), (476, 234), (476, 354), (314, 274)], fill="white", sw=3.8))
    s.append(poly([(328, 174), (462, 240), (462, 336), (328, 270)], fill="white", sw=2.6))
    s.append(poly([(386, 310), (408, 320), (408, 376), (386, 366)], fill="white", sw=3.0))
    # Rolling ergonomic chair tucked in front-center!
    s.append(rrect(244, 488, 112, 118, 26, fill="white", sw=3.8))
    s.append(rrect(226, 594, 148, 36, 16, fill="white", sw=3.6))
    s.append(rect(290, 630, 20, 56, fill="white", sw=3.2))
    s.append(line(224, 704, 376, 704, sw=3.6))
    for wx in (232, 300, 368):
        s.append(oval(wx, 712, 12, 12, fill="white", sw=2.8))
    return s


def draw_09_architect_cad_drafting_workstation():
    s = page_frame("double")
    # Tilted oversized architect drafting pen-display table!
    s.append(rect(96, 588, 28, 128, fill="white", sw=3.6))
    s.append(rect(476, 588, 28, 128, fill="white", sw=3.6))
    s.append(rect(124, 656, 352, 22, fill="white", sw=3.2))
    # Wide tilted CAD pen-display slab
    s.append(rrect(72, 174, 456, 364, 24, fill="white", sw=4.2))
    s.append(rrect(108, 206, 384, 298, 12, fill="white", sw=3.0))
    # Crisp architectural elevation wireframe blueprint on screen!
    s.append(line(124, 464, 476, 464, sw=2.4))
    s.append(rect(164, 336, 186, 128, fill="white", sw=2.6))
    s.append(poly([(152, 336), (257, 246), (362, 336)], fill="white", sw=2.6))
    s.append(rect(350, 296, 86, 168, fill="white", sw=2.6))
    for wy in (324, 372, 420):
        s.append(rect(368, wy, 50, 28, fill="white", sw=2.0))
    s.append(rect(194, 376, 48, 88, fill="white", sw=2.2))
    s.append(rect(266, 376, 56, 48, fill="white", sw=2.2))
    # Side express wheel & shortcut buttons on left bezel
    s.append(oval(90, 354, 14, 14, fill="white", sw=2.4))
    for by in (254, 288, 412, 446):
        s.append(rrect(82, by, 16, 22, 4, fill="white", sw=2.2))
    # Front stylus tray, angled digital pen & ruler T-square!
    s.append(rrect(72, 536, 456, 52, 12, fill="white", sw=3.8))
    s.append(rrect(126, 552, 198, 20, 9, fill="white", sw=2.8))
    s.append(poly([(324, 552), (324, 572), (354, 562)], fill="white", sw=2.6))
    # Circular color-picker dial puck on right tray
    s.append(oval(444, 562, 22, 16, fill="white", sw=2.8))
    # Hanging drafting lamp above
    s.append(line(300, 44, 300, 102, sw=3.0))
    s.append(poly([(226, 134), (272, 102), (328, 102), (374, 134)], fill="white", sw=3.4))
    return s


def draw_10_classroom_computer_lab_bench():
    s = page_frame("double")
    # Classroom whiteboard mounted on wall behind computer bench!
    s.append(rrect(94, 88, 412, 146, 10, fill="white", sw=3.6))
    s.append(rrect(108, 102, 384, 118, 6, fill="white", sw=2.4))
    # Simple STEM diagram on whiteboard (binary / flowchart boxes)
    s.append(rrect(136, 134, 86, 46, 8, fill="white", sw=2.2))
    s.append(line(222, 157, 258, 157, sw=2.4))
    s.append(rrect(258, 134, 86, 46, 8, fill="white", sw=2.2))
    s.append(line(344, 157, 380, 157, sw=2.4))
    s.append(rrect(380, 134, 86, 46, 8, fill="white", sw=2.2))
    # Long classroom computer lab bench!
    s.append(rect(56, 504, 488, 28, fill="white", sw=4.0))
    s.append(rect(76, 532, 24, 184, fill="white", sw=3.4))
    s.append(rect(288, 532, 24, 184, fill="white", sw=3.4))
    s.append(rect(500, 532, 24, 184, fill="white", sw=3.4))
    # Twin student workstations (Left & Right identical clean desks!)
    for bx in (78, 326):
        s.append(rect(bx + 82, 434, 28, 70, fill="white", sw=3.2))
        s.append(rrect(bx + 54, 490, 84, 14, 5, fill="white", sw=2.8))
        s.append(rrect(bx, 288, 194, 150, 14, fill="white", sw=3.8))
        s.append(rrect(bx + 14, 302, 166, 118, 8, fill="white", sw=2.6))
        code_lines(s, bx + 26, 318, 140, rows=5, gap=18, sw=2.0)
        # Student chair back peeking in front
        s.append(rrect(bx + 42, 566, 112, 92, 18, fill="white", sw=3.4))
        s.append(rect(bx + 56, 658, 16, 58, fill="white", sw=3.0))
        s.append(rect(bx + 124, 658, 16, 58, fill="white", sw=3.0))
    return s


# ===========================================================================
# 11–20: PC TOWERS & CUSTOM BUILDS
# ===========================================================================

def draw_11_tempered_glass_gaming_tower():
    s = page_frame("corners")
    # Detailed cutaway side view of a modern tempered-glass ATX gaming tower!
    s.append(rrect(94, 108, 412, 558, 22, fill="white", sw=4.4))
    # Case rubberized feet
    s.append(rrect(128, 666, 76, 32, 8, fill="white", sw=3.6))
    s.append(rrect(396, 666, 76, 32, 8, fill="white", sw=3.6))
    # Top magnetic dust mesh & front-top power buttons
    s.append(rrect(134, 96, 286, 16, 6, fill="white", sw=3.0))
    # Front intake chamber with 3 stacked 120mm cooling fans!
    s.append(rrect(418, 136, 64, 502, 12, fill="white", sw=3.2))
    for fy in (212, 366, 520):
        fan_wheel(s, 450, fy, 42, blades=6, sw=2.2)
    # Main tempered glass motherboard chamber
    s.append(rrect(122, 136, 282, 386, 14, fill="white", sw=3.4))
    # Rear exhaust fan (top-left)
    fan_wheel(s, 174, 212, 36, blades=6, sw=2.2)
    # CPU cooling block & RAM sticks
    s.append(rrect(244, 186, 68, 68, 12, fill="white", sw=3.0))
    s.append(oval(278, 220, 20, 20, fill="white", sw=2.4))
    for rx in (330, 348, 366, 384):
        s.append(rect(rx, 174, 12, 92, fill="white", sw=2.0))
    # Chunky triple-fan horizontal graphics card inside!
    s.append(rrect(136, 322, 248, 64, 10, fill="white", sw=3.4))
    s.append(rrect(164, 336, 192, 18, 5, fill="white", sw=2.2))
    # Braided GPU power cable curve
    s.extend(open_curve([(352, 386), (362, 434), (326, 476)], sw=3.4))
    # Bottom PSU shroud bay
    s.append(rrect(122, 534, 282, 104, 12, fill="white", sw=3.4))
    s.append(rrect(152, 560, 146, 52, 8, fill="white", sw=2.6))
    return s


def draw_12_open_frame_showcase_test_bench():
    s = page_frame("double")
    # Futuristic angled open-air aluminum PC showcase frame!
    # Wide tilted aluminum baseplate & rear spine support
    s.append(poly([(106, 636), (494, 636), (528, 688), (72, 688)], fill="white", sw=4.2))
    s.append(poly([(154, 142), (446, 142), (468, 636), (132, 636)], fill="white", sw=4.0))
    # Exposed motherboard backplate frame
    s.append(rrect(176, 176, 248, 316, 14, fill="white", sw=3.2))
    # Giant twin-tower air cooler mounted right on open CPU!
    s.append(rrect(212, 206, 118, 128, 12, fill="white", sw=3.4))
    for fy in range(222, 326, 16):
        s.append(line(220, fy, 322, fy, sw=2.2))
    # Exposed RAM sticks to right of cooler
    for rx in (348, 366, 384, 402):
        s.append(rect(rx, 206, 12, 114, fill="white", sw=2.2))
    # Vertically mounted triple-fan GPU showcase bracket!
    s.append(rrect(164, 424, 272, 112, 14, fill="white", sw=3.8))
    for fx in (216, 300, 384):
        fan_wheel(s, fx, 480, 36, blades=7, sw=2.2)
    # Open power supply & twin mounted SSD bays along bottom shelf
    s.append(rrect(176, 558, 148, 66, 10, fill="white", sw=3.2))
    s.append(rrect(344, 558, 84, 66, 10, fill="white", sw=3.0))
    # Top chrome stabilizer bar
    s.append(rrect(144, 114, 312, 28, 10, fill="white", sw=3.6))
    return s


def draw_13_compact_mini_itx_cube_rig():
    s = page_frame("medallion")
    # Sleek isometric small-form-factor (SFF) Mini-ITX cube PC!
    # Isometric top lid diamond
    s.append(poly([(300, 146), (488, 254), (300, 362), (112, 254)], fill="white", sw=4.2))
    # Isometric left mesh face
    s.append(poly([(112, 254), (300, 362), (300, 608), (112, 500)], fill="white", sw=4.2))
    # Isometric right brushed aluminum front face
    s.append(poly([(300, 362), (488, 254), (488, 500), (300, 608)], fill="white", sw=4.2))
    # Top circular exhaust vent fan pattern
    s.append(oval(300, 254, 88, 52, fill="white", sw=3.0))
    s.append(oval(300, 254, 34, 20, fill="white", sw=2.4))
    # Left side diagonal mesh intake slots
    for i in range(6):
        y0 = 312 + i * 32
        s.append(line(138, y0, 274, y0 + 78, sw=2.6))
    # Front-right brushed panel with vertical accent strip, power ring & USB-C ports!
    s.append(poly([(328, 378), (358, 360), (358, 548), (328, 566)], fill="white", sw=2.8))
    s.append(oval(426, 366, 20, 24, fill="white", sw=3.0))
    s.append(oval(426, 366, 8, 10, fill="white", sw=2.2))
    for py in (436, 468, 500):
        s.append(poly([(404, py), (448, py - 24), (448, py - 10), (404, py + 14)], fill="white", sw=2.4))
    # Machined isolation feet underneath
    s.append(rrect(128, 506, 36, 26, 8, fill="white", sw=3.2))
    s.append(rrect(282, 606, 36, 28, 8, fill="white", sw=3.4))
    s.append(rrect(436, 506, 36, 26, 8, fill="white", sw=3.2))
    return s


def draw_14_dual_chamber_panoramic_case():
    s = page_frame("double")
    # Wide dual-chamber panoramic "fishbowl" showcase PC tower!
    s.append(rrect(76, 152, 448, 494, 22, fill="white", sw=4.4))
    # Left rear cable/PSU chamber (solid brushed panel)
    s.append(rrect(94, 174, 106, 450, 12, fill="white", sw=3.4))
    for vy in range(214, 588, 34):
        s.append(line(114, vy, 180, vy, sw=2.4))
    # Right wide seamless glass showcase chamber!
    s.append(rrect(214, 174, 292, 450, 14, fill="white", sw=3.6))
    # 3 top exhaust fans along ceiling
    for fx in (264, 360, 456):
        s.append(rrect(fx - 36, 186, 72, 28, 6, fill="white", sw=2.6))
    # 3 bottom intake fans along floor
    for fx in (264, 360, 456):
        s.append(rrect(fx - 36, 584, 72, 28, 6, fill="white", sw=2.6))
    # Motherboard & illuminated AIO pump screen inside panoramic glass
    s.append(rrect(236, 232, 246, 336, 12, fill="white", sw=2.8))
    s.append(oval(334, 326, 44, 44, fill="white", sw=3.2))
    s.append(oval(334, 326, 24, 24, fill="white", sw=2.4))
    # Horizontal thick graphics card with geometric RGB trim
    s.append(rrect(248, 424, 224, 72, 10, fill="white", sw=3.4))
    s.append(line(264, 460, 456, 460, sw=2.6))
    # Sleek chrome case feet
    s.append(rrect(112, 646, 86, 30, 8, fill="white", sw=3.6))
    s.append(rrect(402, 646, 86, 30, 8, fill="white", sw=3.6))
    return s


def draw_15_liquid_cooled_custom_loop_tower():
    s = page_frame("corners")
    # Custom hardline liquid-cooled enthusiast PC tower!
    s.append(rrect(98, 108, 404, 566, 24, fill="white", sw=4.4))
    s.append(rrect(126, 138, 348, 496, 16, fill="white", sw=3.4))
    # Top 360mm thick liquid-cooling radiator fin block
    s.append(rrect(146, 152, 308, 52, 8, fill="white", sw=3.2))
    for rx in range(166, 446, 20):
        s.append(line(rx, 160, rx, 196, sw=2.0))
    # Tall cylindrical glass coolant reservoir & pump on right!
    s.append(rrect(376, 242, 74, 246, 28, fill="white", sw=3.6))
    s.append(line(378, 312, 448, 312, sw=2.6))
    for by in (348, 386, 424):
        s.append(oval(406 + (by % 16), by, 8, 8, fill="white", sw=2.0))
    s.append(rrect(368, 488, 90, 56, 10, fill="white", sw=3.4))
    # CPU waterblock & full-cover GPU waterblock on left!
    s.append(rrect(176, 266, 108, 98, 14, fill="white", sw=3.4))
    s.append(rrect(198, 288, 64, 54, 8, fill="white", sw=2.4))
    s.append(rrect(152, 424, 192, 72, 12, fill="white", sw=3.4))
    # Sweeping closed hardline coolant tubes connecting Radiator -> CPU -> GPU -> Reservoir!
    s.append(ribbon([(216, 204), (216, 266)], [9, 9], fill="white", sw=2.8))
    s.append(ribbon([(252, 364), (252, 424)], [9, 9], fill="white", sw=2.8))
    s.append(ribbon([(296, 496), (296, 558), (412, 558), (412, 544)], [9, 9, 9, 9], fill="white", sw=2.8))
    s.append(ribbon([(412, 242), (412, 204)], [9, 9], fill="white", sw=2.8))
    # Feet
    s.append(rrect(134, 674, 72, 28, 8, fill="white", sw=3.6))
    s.append(rrect(394, 674, 72, 28, 8, fill="white", sw=3.6))
    return s


def draw_16_retro_90s_beige_tower_and_crt():
    s = page_frame("double")
    # Classic 1990s desk pairing: chunky CRT monitor + tall beige desktop tower!
    s.append(rect(56, 616, 488, 28, fill="white", sw=4.0))
    # Right side: tall 1990s beige tower PC!
    s.append(rrect(366, 198, 158, 418, 12, fill="white", sw=4.0))
    # Twin 5.25" CD-ROM drives + 3.5" floppy drive bay!
    for dy in (224, 286):
        s.append(rrect(384, dy, 122, 48, 6, fill="white", sw=2.8))
        s.append(line(396, dy + 24, 476, dy + 24, sw=2.6))
        s.append(rect(484, dy + 18, 14, 12, fill="white", sw=2.0))
    s.append(rrect(398, 354, 94, 32, 5, fill="white", sw=2.6))
    s.append(line(412, 370, 478, 370, sw=2.4))
    # Turbo LED clock & chunky Power + Reset buttons
    s.append(rrect(396, 412, 44, 30, 5, fill="white", sw=2.6))
    s.append(oval(476, 427, 15, 15, fill="white", sw=2.6))
    for vy in range(476, 594, 18):
        s.append(line(388, vy, 502, vy, sw=2.4))
    # Left side: boxy curved 1990s CRT monitor on swivel base!
    s.append(rrect(74, 294, 272, 254, 20, fill="white", sw=4.0))
    s.append(smooth_poly([
        (106, 324), (210, 316), (314, 324),
        (322, 408), (314, 486),
        (210, 494), (106, 486), (98, 408),
    ], fill="white", sw=3.2))
    # Retro terminal prompt lines on CRT screen
    code_lines(s, 124, 350, 156, rows=5, gap=22, sw=2.2)
    # Swivel stand & classic keyboard cord
    s.append(poly([(154, 548), (266, 548), (294, 616), (126, 616)], fill="white", sw=3.6))
    s.append(rrect(112, 654, 224, 44, 8, fill="white", sw=3.4))
    return s


def draw_17_silent_workstation_aluminum_tower():
    s = page_frame("scroll")
    # Precision machined aluminum workstation tower with twin curved top & bottom roll-bar handles!
    # Outer continuous arched stainless tubular frame
    s.append(rrect(134, 98, 332, 598, 56, fill="white", sw=4.4))
    s.append(rrect(176, 128, 248, 34, 16, fill="white", sw=3.2))
    s.append(rrect(176, 632, 248, 34, 16, fill="white", sw=3.2))
    # Main central chassis block
    s.append(rrect(144, 178, 312, 438, 22, fill="white", sw=4.0))
    # Geometric circular machined intake grille lattice (4 rows x 4 cols of crisp rings!)
    for r in range(5):
        for c in range(4):
            gx = 198 + c * 68
            gy = 236 + r * 72
            s.append(oval(gx, gy, 24, 24, fill="white", sw=2.8))
            s.append(oval(gx, gy, 11, 11, fill="white", sw=2.0))
    # Machined top power button & twin USB-C ports along top rim
    s.append(oval(222, 198, 9, 9, fill="white", sw=2.2))
    s.append(rrect(268, 192, 26, 12, 5, fill="white", sw=2.2))
    s.append(rrect(310, 192, 26, 12, 5, fill="white", sw=2.2))
    return s


def draw_18_wall_mounted_showcase_pc_frame():
    s = page_frame("double")
    # Open flat wall-mounted PC display art frame with symmetry & braided cables!
    s.append(rrect(74, 124, 452, 552, 24, fill="white", sw=4.4))
    s.append(rrect(96, 146, 408, 508, 16, fill="white", sw=3.0))
    # Corner chrome glass standoffs
    for sx, sy in ((114, 164), (486, 164), (114, 636), (486, 636)):
        s.append(oval(sx, sy, 12, 12, fill="white", sw=2.8))
    # Top-left exposed motherboard
    s.append(rrect(124, 184, 192, 224, 12, fill="white", sw=3.4))
    s.append(rrect(164, 224, 72, 72, 10, fill="white", sw=2.8))
    for rx in (254, 270, 286, 300):
        s.append(rect(rx, 212, 10, 94, fill="white", sw=2.0))
    s.append(rrect(144, 336, 152, 22, 5, fill="white", sw=2.4))
    s.append(rrect(144, 370, 152, 22, 5, fill="white", sw=2.4))
    # Right side vertical 360mm triple-fan radiator strip!
    s.append(rrect(344, 184, 132, 352, 14, fill="white", sw=3.6))
    for fy in (244, 360, 476):
        fan_wheel(s, 410, fy, 46, blades=7, sw=2.4)
    # Bottom-left vertical GPU on PCIe riser cable!
    s.append(rrect(124, 444, 192, 104, 12, fill="white", sw=3.6))
    fan_wheel(s, 178, 496, 34, blades=6, sw=2.2)
    fan_wheel(s, 262, 496, 34, blades=6, sw=2.2)
    # Bottom power supply + dual mounted 2.5" SSDs!
    s.append(rrect(124, 566, 192, 62, 10, fill="white", sw=3.2))
    s.append(rrect(344, 558, 132, 70, 10, fill="white", sw=3.2))
    # Twin cooling tubes bridging CPU to right radiator!
    s.extend(open_curve([(236, 248), (294, 218), (344, 232)], sw=4.0))
    s.extend(open_curve([(236, 272), (294, 246), (344, 258)], sw=4.0))
    return s


def draw_19_portable_lan_party_carry_rig():
    s = page_frame("corners")
    # Compact rugged carry-handle LAN-party mini-PC!
    # Ergonomic top carry handle bar
    s.append(poly([
        (168, 272), (186, 186), (414, 186), (432, 272),
        (392, 272), (380, 224), (220, 224), (208, 272),
    ], fill="white", sw=4.0))
    # Main rugged horizontal chassis with chamfered armor corners!
    s.append(poly([
        (98, 272), (502, 272), (528, 314), (528, 568),
        (502, 610), (98, 610), (72, 568), (72, 314),
    ], fill="white", sw=4.4))
    # Large hexagonal mesh ventilation window on left/center!
    s.append(rrect(108, 314, 264, 254, 18, fill="white", sw=3.4))
    for r in range(3):
        for c in range(3):
            hx = 156 + c * 84
            hy = 362 + r * 78
            s.append(poly(reg_poly(hx, hy, 30, 6, 30), fill="white", sw=2.6))
    # Right side industrial I/O & toggle-switch bay!
    s.append(rrect(396, 314, 98, 254, 14, fill="white", sw=3.2))
    s.append(oval(445, 366, 24, 24, fill="white", sw=3.0))
    s.append(line(445, 350, 445, 366, sw=2.8))
    for py in (424, 464, 504):
        s.append(rrect(418, py, 54, 24, 6, fill="white", sw=2.4))
    # Heavy rubber bumper feet underneath
    s.append(rrect(124, 610, 86, 32, 10, fill="white", sw=3.6))
    s.append(rrect(390, 610, 86, 32, 10, fill="white", sw=3.6))
    return s


def draw_20_rackmount_studio_blade_chassis():
    s = page_frame("double")
    # Stack of three 2U/4U studio rackmount workstation & storage servers!
    # Left & right vertical steel rack mounting rails with screw holes
    s.append(rect(64, 114, 38, 572, fill="white", sw=3.8))
    s.append(rect(498, 114, 38, 572, fill="white", sw=3.8))
    for sy in range(144, 668, 48):
        s.append(oval(83, sy, 8, 8, fill="white", sw=2.4))
        s.append(oval(517, sy, 8, 8, fill="white", sw=2.4))
    # Top 2U Network Switch Blade (row of 10 RJ45 ports!)
    s.append(rrect(102, 126, 396, 118, 10, fill="white", sw=3.8))
    for c in range(8):
        s.append(rrect(126 + c * 38, 166, 28, 38, 4, fill="white", sw=2.4))
    s.append(oval(462, 185, 16, 16, fill="white", sw=2.6))
    # Middle 4U Hot-Swap Drive Array Blade (8 removable drive caddies!)
    s.append(rrect(102, 268, 396, 214, 10, fill="white", sw=4.0))
    for r in range(2):
        for c in range(4):
            cx = 122 + c * 92
            cy = 290 + r * 90
            s.append(rrect(cx, cy, 80, 76, 8, fill="white", sw=2.8))
            s.append(rrect(cx + 12, cy + 16, 56, 22, 4, fill="white", sw=2.2))
            s.append(oval(cx + 22, cy + 54, 6, 6, fill="white", sw=2.0))
    # Bottom 3U Compute & Audio Workstation Blade with rack handles & LCD!
    s.append(rrect(102, 506, 396, 166, 10, fill="white", sw=4.0))
    s.append(rrect(126, 536, 152, 98, 10, fill="white", sw=3.0))
    for i, bh in enumerate((26, 52, 38, 66, 44, 58)):
        s.append(rect(142 + i * 20, 620 - bh, 12, bh, fill="white", sw=2.2))
    for vy in (544, 574, 604, 634):
        s.append(rrect(302, vy, 168, 16, 5, fill="white", sw=2.4))
    return s


# ===========================================================================
# 21–25: PROCESSORS, MOTHERBOARDS & CORE PARTS (PART 1 OF 2)
# ===========================================================================

def draw_21_multicore_desktop_cpu_package():
    s = page_frame("corners")
    # Crisp hero illustration of a modern desktop CPU processor package!
    # Outer gold contact pads / pin perimeter ring
    for i in range(11):
        p = 148 + i * 30
        s.append(rect(p - 6, 168, 12, 32, fill="white", sw=2.4))
        s.append(rect(p - 6, 600, 12, 32, fill="white", sw=2.4))
        q = 248 + i * 30
        s.append(rect(68, q - 6, 32, 12, fill="white", sw=2.4))
        s.append(rect(500, q - 6, 32, 12, fill="white", sw=2.4))
    # Multi-layer green fiberglass PCB substrate square with socket notches
    s.append(rrect(98, 198, 404, 404, 24, fill="white", sw=4.4))
    # Small corner alignment arrow & tiny surface-mount capacitors around perimeter!
    s.append(poly([(116, 582), (146, 582), (116, 552)], fill="#111111", sw=0))
    for cx in (184, 242, 300, 358, 416):
        s.append(rect(cx - 10, 214, 20, 12, fill="white", sw=2.2))
        s.append(rect(cx - 10, 574, 20, 12, fill="white", sw=2.2))
    # Stepped metallic nickel-plated IHS heat-spreader lid with notched flanges!
    s.append(poly([
        (174, 250), (426, 250), (450, 274), (450, 526),
        (426, 550), (174, 550), (150, 526), (150, 274),
    ], fill="white", sw=4.2))
    s.append(rrect(186, 286, 228, 228, 18, fill="white", sw=3.2))
    # Exposed schematic multi-core silicon die window motif on top!
    for r in range(2):
        for c in range(4):
            s.append(rrect(206 + c * 48, 308 + r * 52, 40, 42, 6, fill="white", sw=2.4))
    # I/O cache controller die strip below cores
    s.append(rrect(206, 422, 188, 68, 8, fill="white", sw=2.8))
    for lx in (232, 266, 300, 334, 368):
        s.append(line(lx, 436, lx, 476, sw=2.2))
    return s


def draw_22_atx_fullsize_motherboard():
    s = page_frame("double")
    # Crisp architectural top-down layout of a full ATX motherboard!
    s.append(rrect(74, 98, 452, 604, 18, fill="white", sw=4.4))
    # Mounting screw rings around perimeter
    for sx, sy in ((96, 120), (504, 120), (96, 400), (504, 400), (96, 680), (504, 680)):
        s.append(oval(sx, sy, 10, 10, fill="white", sw=2.4))
    # Rear I/O metallic armor shroud (top-left)
    s.append(rrect(94, 134, 72, 198, 10, fill="white", sw=3.4))
    s.append(line(112, 162, 148, 162, sw=2.4))
    s.append(line(112, 198, 148, 198, sw=2.4))
    s.append(line(112, 234, 148, 234, sw=2.4))
    # Top & Left VRM aluminum finned heatsinks
    s.append(rrect(186, 118, 174, 48, 8, fill="white", sw=3.2))
    for vx in range(204, 352, 18):
        s.append(line(vx, 126, vx, 158, sw=2.0))
    # Central LGA CPU Socket with retention bracket & release lever!
    s.append(rrect(198, 192, 152, 152, 12, fill="white", sw=3.6))
    s.append(rrect(222, 216, 104, 104, 8, fill="white", sw=2.8))
    s.append(line(360, 196, 360, 344, sw=3.2))
    s.append(oval(360, 348, 8, 8, fill="white", sw=2.4))
    # 4 Vertical DDR5 RAM DIMM memory slots on top-right!
    for rx in (392, 420, 448, 476):
        s.append(rrect(rx, 138, 18, 214, 4, fill="white", sw=2.6))
    # 24-pin ATX motherboard power header tucked cleanly beside right edge
    s.append(rrect(456, 376, 30, 104, 6, fill="white", sw=2.8))
    # Two horizontal M.2 NVMe heatsink shields & three PCIe x16 expansion slots!
    s.append(rrect(114, 382, 224, 36, 8, fill="white", sw=3.0))
    for py in (442, 514, 586):
        s.append(rrect(114, py, 246, 26, 5, fill="white", sw=3.2))
        s.append(line(126, py + 13, 348, py + 13, sw=2.2))
    # Round CMOS coin cell battery & stylized geometric chipset heatsink (bottom-right)!
    s.append(oval(406, 464, 28, 28, fill="white", sw=3.0))
    s.append(line(396, 464, 416, 464, sw=2.2))
    s.append(line(406, 454, 406, 474, sw=2.2))
    s.append(rrect(384, 524, 114, 116, 14, fill="white", sw=3.6))
    s.append(line(396, 542, 486, 622, sw=2.4))
    s.append(line(418, 536, 486, 598, sw=2.4))
    # Bottom SATA & front-panel pin headers
    for hx in (128, 202, 276, 350):
        s.append(rrect(hx, 648, 56, 24, 5, fill="white", sw=2.4))
    return s


def draw_23_triple_fan_flagship_gpu():
    s = page_frame("double")
    # Hero flagship triple-fan graphics card (GPU) in bold side/front showcase!
    # Left stainless dual-slot display-port I/O bracket!
    s.append(rrect(58, 232, 34, 326, 8, fill="white", sw=4.0))
    s.append(rrect(46, 224, 56, 24, 6, fill="white", sw=3.4))
    # Bottom PCIe x16 gold edge connector fingers
    s.append(rrect(128, 504, 236, 38, 6, fill="white", sw=3.6))
    for tx in range(146, 356, 16):
        s.append(line(tx, 508, tx, 538, sw=2.2))
    # Top exposed copper heatpipe manifold & illuminated brand plate
    s.append(rrect(128, 256, 366, 28, 8, fill="white", sw=3.2))
    s.append(rrect(438, 244, 52, 24, 6, fill="white", sw=2.8))
    # Main sculpted triple-fan angular GPU cooler shroud!
    s.append(poly([
        (92, 276), (518, 276), (542, 304), (542, 482),
        (518, 508), (92, 508),
    ], fill="white", sw=4.4))
    # Angular faceted accent trim bars top & bottom
    s.append(poly([(114, 288), (222, 288), (242, 304), (114, 304)], fill="white", sw=2.4))
    s.append(poly([(392, 288), (508, 288), (508, 304), (372, 304)], fill="white", sw=2.4))
    # Three big synchronized axial cooling fans!
    for fx in (176, 316, 456):
        fan_wheel(s, fx, 392, 62, blades=7, sw=2.6)
    # Matching technical backplate detail view below (mini reference schematic!)
    s.append(rrect(92, 578, 446, 102, 14, fill="white", sw=3.6))
    s.append(rrect(122, 600, 128, 58, 8, fill="white", sw=2.6))
    for vx in range(368, 514, 20):
        s.append(line(vx, 596, vx - 14, 662, sw=2.6))
    return s


def draw_24_twin_stick_heatsink_ram():
    s = page_frame("corners")
    # Pair of angled high-performance DDR5 RGB memory modules standing heroically!
    for idx, (ox, oy) in enumerate(((124, 154), (324, 198))):
        # Tall outer brushed aluminum heatsink module
        s.append(poly([
            (ox, oy + 24), (ox + 26, oy), (ox + 126, oy), (ox + 152, oy + 24),
            (ox + 152, oy + 434), (ox, oy + 434),
        ], fill="white", sw=4.2))
        # Illuminated frosted RGB light diffuser bar along top crest!
        s.append(poly([
            (ox + 12, oy + 28), (ox + 32, oy + 10), (ox + 120, oy + 10),
            (ox + 140, oy + 28), (ox + 140, oy + 52), (ox + 12, oy + 52),
        ], fill="white", sw=3.0))
        # Geometric faceted aluminum heatspreader ribs!
        s.append(poly([
            (ox + 18, oy + 76), (ox + 134, oy + 76),
            (ox + 134, oy + 362), (ox + 18, oy + 362),
        ], fill="white", sw=3.0))
        for ry in (128, 184, 240, 296):
            s.append(poly([
                (ox + 28, ry + oy - 12), (ox + 76, ry + oy + 8),
                (ox + 124, ry + oy - 12), (ox + 124, ry + oy + 8),
                (ox + 76, ry + oy + 28), (ox + 28, ry + oy + 8),
            ], fill="white", sw=2.4))
        # Bottom gold-finger PCB edge connector with keying notch!
        s.append(rrect(ox + 14, oy + 434, 54, 48, 4, fill="white", sw=3.2))
        s.append(rrect(ox + 84, oy + 434, 54, 48, 4, fill="white", sw=3.2))
        for tx in (ox + 24, ox + 36, ox + 48, ox + 58, ox + 94, ox + 106, ox + 118, ox + 128):
            s.append(line(tx, oy + 438, tx, oy + 478, sw=2.0))
    return s


def draw_25_dual_tower_air_cpu_cooler():
    s = page_frame("double")
    # Heavy dual-tower enthusiast air CPU cooler with 6 copper U-heatpipes & front fan!
    # 6 copper heatpipe caps protruding neatly above fin array!
    for hx in (156, 208, 260, 340, 392, 444):
        s.append(rrect(hx - 14, 114, 28, 52, 12, fill="white", sw=3.2))
        s.append(oval(hx, 132, 6, 6, fill="white", sw=2.2))
    # Main stacked aluminum heatsink fin array (14 crisp layered fins!)
    s.append(rrect(112, 152, 376, 372, 14, fill="white", sw=4.2))
    for fy in range(178, 512, 24):
        s.append(line(114, fy, 486, fy, sw=2.4))
    # Front mounted 120mm high-static-pressure cooling fan clipped onto tower!
    s.append(rrect(168, 212, 264, 264, 24, fill="white", sw=4.0))
    for sx, sy in ((190, 234), (410, 234), (190, 454), (410, 454)):
        s.append(oval(sx, sy, 9, 9, fill="white", sw=2.4))
    fan_wheel(s, 300, 344, 112, blades=9, sw=2.6)
    # 6 curving lower copper heatpipes converging neatly into the nickel coldplate!
    for sx, ex in ((156, 250), (208, 270), (260, 290), (340, 310), (392, 330), (444, 350)):
        s.append(ribbon([(sx, 524), (sx * 0.65 + ex * 0.35, 588), (ex, 636)], [8, 8, 8], fill="white", sw=2.8))
    # Machined nickel CPU coldplate & spring-loaded mounting crossbar!
    s.append(rrect(198, 632, 204, 46, 10, fill="white", sw=3.8))
    s.append(rrect(128, 650, 344, 22, 6, fill="white", sw=3.2))
    s.append(rrect(144, 628, 22, 56, 5, fill="white", sw=2.6))
    s.append(rrect(434, 628, 22, 56, 5, fill="white", sw=2.6))
    return s


PART_1A_ITEMS = [
    ("Dual-Monitor Developer Desk", "Desktop Workstations & Desks", draw_01_dual_monitor_developer_desk),
    ("Cozy Window Coding Corner", "Desktop Workstations & Desks", draw_02_cozy_window_coding_corner),
    ("Ultrawide Creative Studio Desk", "Desktop Workstations & Desks", draw_03_ultrawide_creative_studio_desk),
    ("Vertical Split-Screen Coder Setup", "Desktop Workstations & Desks", draw_04_vertical_split_screen_coder),
    ("Standing Ergonomic Tech Desk", "Desktop Workstations & Desks", draw_05_standing_ergonomic_tech_desk),
    ("Triple-Monitor Flight Sim Cockpit", "Desktop Workstations & Desks", draw_06_triple_monitor_flight_cockpit),
    ("Minimalist All-in-One Studio", "Desktop Workstations & Desks", draw_07_minimalist_all_in_one_studio),
    ("Isometric L-Shaped Home Office", "Desktop Workstations & Desks", draw_08_isometric_home_office_desk),
    ("Architect CAD Drafting Desk", "Desktop Workstations & Desks", draw_09_architect_cad_drafting_workstation),
    ("Classroom Computer Lab Bench", "Desktop Workstations & Desks", draw_10_classroom_computer_lab_bench),
    ("Tempered Glass Gaming Tower", "PC Towers & Custom Builds", draw_11_tempered_glass_gaming_tower),
    ("Open-Frame Showcase Test Bench", "PC Towers & Custom Builds", draw_12_open_frame_showcase_test_bench),
    ("Compact Mini-ITX Cube Rig", "PC Towers & Custom Builds", draw_13_compact_mini_itx_cube_rig),
    ("Dual-Chamber Panoramic Case", "PC Towers & Custom Builds", draw_14_dual_chamber_panoramic_case),
    ("Liquid-Cooled Custom Loop Tower", "PC Towers & Custom Builds", draw_15_liquid_cooled_custom_loop_tower),
    ("Retro 1990s Beige Tower & CRT", "PC Towers & Custom Builds", draw_16_retro_90s_beige_tower_and_crt),
    ("Silent Workstation Aluminum Tower", "PC Towers & Custom Builds", draw_17_silent_workstation_aluminum_tower),
    ("Wall-Mounted Showcase PC Frame", "PC Towers & Custom Builds", draw_18_wall_mounted_showcase_pc_frame),
    ("Portable LAN-Party Carry Rig", "PC Towers & Custom Builds", draw_19_portable_lan_party_carry_rig),
    ("Rackmount Studio Blade Chassis", "PC Towers & Custom Builds", draw_20_rackmount_studio_blade_chassis),
    ("Multi-Core Desktop CPU Package", "Processors, Motherboards & Core Parts", draw_21_multicore_desktop_cpu_package),
    ("ATX Full-Size Motherboard Layout", "Processors, Motherboards & Core Parts", draw_22_atx_fullsize_motherboard),
    ("Triple-Fan Flagship Graphics Card", "Processors, Motherboards & Core Parts", draw_23_triple_fan_flagship_gpu),
    ("Twin-Stick Heatsink RAM Modules", "Processors, Motherboards & Core Parts", draw_24_twin_stick_heatsink_ram),
    ("Dual-Tower Air CPU Cooler", "Processors, Motherboards & Core Parts", draw_25_dual_tower_air_cpu_cooler),
]
