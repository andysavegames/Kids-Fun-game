#!/usr/bin/env python3
"""
Generates Color Fill Bundle 7: Sea Creatures (Part 1 — 50 Truly Unique Species).

Every single one of the 50 drawings has its own bespoke, anatomically distinct
vector composition (zero recycled templates or label-only clones), rendered as
crisp 600x800 black-and-white flood-fillable PNG line art AND bundled as
compact offline vector recipes in app/src/main/assets/bundle_7_recipes.json.
"""

import json
import math
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor

W, H = 600, 800
RAW_BASE = "https://raw.githubusercontent.com/andysavegames/Kids-Fun-game/main/bundles"


# ---------------------------------------------------------------------------
# Geometry & Smooth Curve Primitives (100% compatible with BundleOneDrawingEngine)
# ---------------------------------------------------------------------------
def oval(cx, cy, rx, ry, fill="white", sw=8):
    return {
        "t": "oval",
        "cx": round(cx, 1),
        "cy": round(cy, 1),
        "rx": round(rx, 1),
        "ry": round(ry, 1),
        "fill": fill,
        "sw": sw,
    }


def rrect(x, y, w, h, r=18, fill="white", sw=8):
    return {
        "t": "rrect",
        "x": round(x, 1),
        "y": round(y, 1),
        "w": round(w, 1),
        "h": round(h, 1),
        "r": round(r, 1),
        "fill": fill,
        "sw": sw,
    }


def poly(pts, fill="white", sw=8):
    return {
        "t": "poly",
        "pts": [[round(x, 1), round(y, 1)] for x, y in pts],
        "fill": fill,
        "sw": sw,
    }


def line(x1, y1, x2, y2, sw=8):
    return {
        "t": "line",
        "x1": round(x1, 1),
        "y1": round(y1, 1),
        "x2": round(x2, 1),
        "y2": round(y2, 1),
        "sw": sw,
    }


def arc(cx, cy, rx, ry, sa, swp, sw=8):
    return {
        "t": "arc",
        "cx": round(cx, 1),
        "cy": round(cy, 1),
        "rx": round(rx, 1),
        "ry": round(ry, 1),
        "sa": round(sa, 1),
        "swp": round(swp, 1),
        "sw": sw,
    }


def rot_oval_pts(cx, cy, rx, ry, deg=0.0, n=24):
    rad = math.radians(deg)
    ca, sa = math.cos(rad), math.sin(rad)
    pts = []
    for i in range(n):
        th = 2.0 * math.pi * i / n
        lx = rx * math.cos(th)
        ly = ry * math.sin(th)
        pts.append((cx + lx * ca - ly * sa, cy + lx * sa + ly * ca))
    return pts


def rot_oval(cx, cy, rx, ry, deg=0.0, fill="white", sw=8, n=24):
    return poly(rot_oval_pts(cx, cy, rx, ry, deg, n), fill=fill, sw=sw)


def catmull_closed(ctrl, steps=6):
    """Smooth closed Catmull-Rom spline through control points."""
    m = len(ctrl)
    out = []
    for i in range(m):
        p0 = ctrl[(i - 1) % m]
        p1 = ctrl[i]
        p2 = ctrl[(i + 1) % m]
        p3 = ctrl[(i + 2) % m]
        for s in range(steps):
            t = s / float(steps)
            t2 = t * t
            t3 = t2 * t
            x = 0.5 * (
                (2 * p1[0])
                + (-p0[0] + p2[0]) * t
                + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2
                + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3
            )
            y = 0.5 * (
                (2 * p1[1])
                + (-p0[1] + p2[1]) * t
                + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2
                + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3
            )
            out.append((x, y))
    return out


def smooth_poly(ctrl, fill="white", sw=8, steps=5):
    return poly(catmull_closed(ctrl, steps=steps), fill=fill, sw=sw)


def catmull_open(ctrl, steps=4):
    """Smooth open Catmull-Rom spline with phantom end-points."""
    if len(ctrl) < 3:
        return list(ctrl)
    ext = [
        (2 * ctrl[0][0] - ctrl[1][0], 2 * ctrl[0][1] - ctrl[1][1]),
        *ctrl,
        (2 * ctrl[-1][0] - ctrl[-2][0], 2 * ctrl[-1][1] - ctrl[-2][1]),
    ]
    out = []
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        for s in range(steps):
            t = s / float(steps)
            t2, t3 = t * t, t * t * t
            x = 0.5 * (
                (2 * p1[0])
                + (-p0[0] + p2[0]) * t
                + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2
                + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3
            )
            y = 0.5 * (
                (2 * p1[1])
                + (-p0[1] + p2[1]) * t
                + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2
                + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3
            )
            out.append((x, y))
    out.append(ctrl[-1])
    return out


def ribbon_pts(centerline, half_widths):
    """Build a smoothly curved closed tapered ribbon polygon along a centerline."""
    smooth_cl = catmull_open(centerline, steps=4)
    n_s = len(smooth_cl)
    n_w = len(half_widths)
    smooth_w = []
    for i in range(n_s):
        pos = (i / float(max(1, n_s - 1))) * (n_w - 1)
        lo = int(math.floor(pos))
        hi = min(n_w - 1, lo + 1)
        frac = pos - lo
        smooth_w.append(half_widths[lo] * (1.0 - frac) + half_widths[hi] * frac)

    left, right = [], []
    for i in range(n_s):
        x, y = smooth_cl[i]
        if i == 0:
            dx = smooth_cl[1][0] - x
            dy = smooth_cl[1][1] - y
        elif i == n_s - 1:
            dx = x - smooth_cl[i - 1][0]
            dy = y - smooth_cl[i - 1][1]
        else:
            dx = smooth_cl[i + 1][0] - smooth_cl[i - 1][0]
            dy = smooth_cl[i + 1][1] - smooth_cl[i - 1][1]
        d = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / d, dx / d
        w = smooth_w[i]
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    return left + list(reversed(right))


def eye(cx, cy, r=14, pupil_dx=2, pupil_dy=-1):
    return [
        oval(cx, cy, r, r, fill="white", sw=6),
        oval(cx + pupil_dx, cy + pupil_dy, r * 0.52, r * 0.52, fill="#111111", sw=0),
        oval(cx + pupil_dx - r * 0.18, cy + pupil_dy - r * 0.2, r * 0.2, r * 0.2, fill="white", sw=0),
    ]


def bubbles(coords):
    return [oval(x, y, r, r, fill="white", sw=6) for x, y, r in coords]


def star_pts(cx, cy, r_out, r_in, n=5, start_deg=-90):
    pts = []
    for i in range(n * 2):
        ang = math.radians(start_deg + i * 180.0 / n)
        r = r_out if i % 2 == 0 else r_in
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    return pts


def reg_poly(cx, cy, r, n, start_deg=-90):
    return [
        (cx + r * math.cos(math.radians(start_deg + i * 360.0 / n)),
         cy + r * math.sin(math.radians(start_deg + i * 360.0 / n)))
        for i in range(n)
    ]


def water_waves(y, amp=14, count=5):
    cmds = []
    step = 520.0 / count
    for i in range(count):
        cx = 40 + (i + 0.5) * step
        cmds.append(arc(cx, y, step * 0.5, amp, 180, 180, sw=7))
    return cmds


# ---------------------------------------------------------------------------
# 50 Truly Unique Sea Creature Generators
# ---------------------------------------------------------------------------

def draw_01_clownfish():
    # Plump reef clownfish with 3 distinct vertical white stripe bands & rounded ruffled fins
    s = []
    # Back tail fan
    s.append(smooth_poly([(395, 395), (495, 315), (530, 405), (495, 495), (395, 420)]))
    # Top rounded dorsal fins (two lobes)
    s.append(smooth_poly([(180, 315), (210, 235), (275, 250), (295, 305)]))
    s.append(smooth_poly([(295, 310), (335, 255), (390, 285), (395, 345)]))
    # Bottom ventral & anal fins
    s.append(smooth_poly([(205, 485), (225, 555), (280, 540), (285, 485)]))
    s.append(smooth_poly([(315, 485), (350, 545), (395, 515), (390, 465)]))
    # Plump body
    s.append(oval(265, 405, 165, 108))
    # 3 distinct vertical clownfish stripes (closed bands inside body)
    s.append(poly([(165, 322), (195, 308), (198, 502), (165, 488)]))
    s.append(poly([(250, 298), (296, 300), (296, 510), (250, 512)]))
    s.append(poly([(355, 326), (386, 342), (386, 468), (355, 484)]))
    # Side pectoral fin
    s.append(rot_oval(248, 430, 42, 26, 22))
    # Face & bubbles
    s.extend(eye(142, 385, 18, -3, -1))
    s.append(arc(122, 425, 24, 18, 10, 145, sw=7))
    s.extend(bubbles([(80, 310, 14), (62, 260, 10), (96, 222, 16)]))
    return s


def draw_02_blue_whale():
    # Massive blue whale with pleated throat belly, tiny dorsal, wide flukes & twin water spout
    s = []
    # Water spout jets & droplets
    s.append(arc(205, 275, 48, 85, 210, 85, sw=7))
    s.append(arc(255, 275, 48, 85, 245, 85, sw=7))
    s.extend(bubbles([(155, 195, 14), (295, 190, 14), (225, 165, 11)]))
    # Tail flukes
    s.append(smooth_poly([(465, 435), (535, 355), (558, 395), (508, 445), (555, 498), (528, 535), (460, 462)]))
    # Small dorsal fin
    s.append(smooth_poly([(370, 358), (402, 318), (420, 366)]))
    # Sweeping blue whale body
    s.append(smooth_poly([
        (55, 445), (75, 355), (195, 312), (345, 338), (455, 412),
        (495, 445), (445, 478), (315, 515), (165, 520), (72, 495)
    ]))
    # Pleated throat / belly region
    s.append(poly([
        (65, 465), (165, 475), (275, 475), (335, 502),
        (240, 520), (140, 520), (74, 494)
    ]))
    # Throat pleats
    for dy in (482, 496, 509):
        s.append(line(95, dy, 285 - (dy - 480) * 1.4, dy + 4, sw=5))
    # Pectoral flipper
    s.append(smooth_poly([(215, 470), (265, 570), (315, 565), (275, 472)]))
    # Eye & mouth curve
    s.extend(eye(135, 422, 14, -2, 0))
    s.append(arc(110, 452, 55, 22, 15, 130, sw=7))
    s.extend(water_waves(635, amp=16, count=5))
    return s


def draw_03_hammerhead_shark():
    # Iconic wide T-shaped hammerhead cephalofoil with eyes at far tips + swooping shark body
    s = []
    # Crescent tail fin at bottom-right
    s.append(smooth_poly([(370, 595), (495, 540), (460, 620), (515, 705), (365, 645)]))
    # Tall curved dorsal fin
    s.append(smooth_poly([(335, 355), (460, 295), (425, 425), (345, 445)]))
    # Pectoral side fins
    s.append(smooth_poly([(220, 395), (105, 465), (145, 510), (245, 455)]))
    s.append(smooth_poly([(365, 445), (485, 515), (445, 545), (350, 488)]))
    # Sweeping curved torso
    s.append(smooth_poly([
        (240, 235), (355, 235), (378, 365), (392, 515), (402, 625),
        (345, 625), (280, 515), (225, 375)
    ]))
    # White belly stripe panel
    s.append(smooth_poly([(265, 285), (332, 285), (342, 465), (315, 545), (268, 465)]))
    # Iconic wide hammer head (T-bar cephalofoil)
    s.append(rrect(72, 142, 456, 98, r=42))
    # Nose notches on hammer front
    s.append(arc(300, 148, 60, 16, 15, 150, sw=6))
    # Eyes mounted on outer tips of hammer!
    s.extend(eye(102, 190, 20, -3, 0))
    s.extend(eye(498, 190, 20, 3, 0))
    # Smiling mouth under hammer + gill slits
    s.append(arc(300, 252, 46, 22, 15, 150, sw=7))
    for gy in (310, 330, 350):
        s.append(line(240, gy, 260, gy + 5, sw=6))
        s.append(line(340, gy + 5, 360, gy, sw=6))
    return s


def draw_04_giant_octopus():
    # Bulbous head mantle + 8 radiating curling tentacles with suction cups
    s = []
    # 8 distinct curving tentacles using tapered ribbons
    tentacle_specs = [
        [(215, 385), (145, 375), (90, 410), (68, 470), (102, 495)],
        [(230, 405), (155, 455), (105, 530), (118, 605), (160, 595)],
        [(252, 420), (195, 515), (165, 615), (192, 705), (228, 682)],
        [(280, 428), (260, 535), (248, 635), (265, 725), (294, 705)],
        [(320, 428), (340, 535), (352, 635), (335, 725), (306, 705)],
        [(348, 420), (405, 515), (435, 615), (408, 705), (372, 682)],
        [(370, 405), (445, 455), (495, 530), (482, 605), (440, 595)],
        [(385, 385), (455, 375), (510, 410), (532, 470), (498, 495)],
    ]
    for pts in tentacle_specs:
        cl = catmull_open(pts, steps=4)
        ws = [24 * (1.0 - 0.72 * (i / (len(cl) - 1))) for i in range(len(cl))]
        s.append(poly(ribbon_pts(pts, [24, 20, 16, 12, 7])))
        # Suction cups along the smooth tentacle
        for idx in (4, 8, 12):
            sx, sy = cl[min(idx, len(cl) - 1)]
            s.append(oval(sx, sy, 8, 8, fill="white", sw=5))
    # Big bulbous octopus mantle head
    s.append(smooth_poly([
        (210, 390), (175, 295), (198, 175), (300, 118),
        (402, 175), (425, 295), (390, 390), (300, 425)
    ]))
    # Decorative head spots
    s.append(oval(240, 195, 22, 16))
    s.append(oval(355, 185, 26, 18))
    s.append(oval(305, 148, 18, 12))
    # Cute big eyes & smile
    s.extend(eye(252, 315, 26, 3, 1))
    s.extend(eye(348, 315, 26, -3, 1))
    s.append(arc(300, 362, 32, 20, 15, 150, sw=7))
    return s


def draw_05_green_sea_turtle():
    # Top-down swimming sea turtle with hexagonal scute shell & long paddle flippers
    s = []
    # Front long paddle flippers
    s.append(smooth_poly([(205, 325), (105, 255), (52, 310), (102, 395), (195, 405)]))
    s.append(smooth_poly([(395, 325), (495, 255), (548, 310), (498, 395), (405, 405)]))
    # Back flippers
    s.append(smooth_poly([(225, 560), (155, 645), (195, 692), (265, 615)]))
    s.append(smooth_poly([(375, 560), (445, 645), (405, 692), (335, 615)]))
    # Short tail
    s.append(poly([(285, 610), (300, 675), (315, 610)]))
    # Head & neck extending upward
    s.append(oval(300, 225, 36, 55))
    s.append(oval(300, 158, 52, 62))
    s.extend(eye(278, 142, 13, 0, -2))
    s.extend(eye(322, 142, 13, 0, -2))
    s.append(arc(300, 175, 20, 12, 20, 140, sw=6))
    # Outer carapace rim
    s.append(oval(300, 445, 142, 182))
    # Inner carapace dome
    s.append(oval(300, 445, 114, 152))
    # Hexagonal scute plates on shell
    s.append(poly(reg_poly(300, 365, 42, 6, start_deg=30)))
    s.append(poly(reg_poly(300, 445, 46, 6, start_deg=30)))
    s.append(poly(reg_poly(300, 525, 42, 6, start_deg=30)))
    # Side scute dividers
    for ly in (345, 415, 485, 545):
        s.append(line(188, ly, 260, ly, sw=7))
        s.append(line(340, ly, 412, ly, sw=7))
    return s


def draw_06_curly_seahorse():
    # Upright S-curved seahorse with trumpet snout, coronet crown, ribbed belly & spiral tail
    s = []
    # Back fluttering fin
    s.append(smooth_poly([(355, 380), (445, 345), (455, 425), (365, 450)]))
    s.append(line(372, 392, 438, 372, sw=5))
    s.append(line(375, 415, 442, 405, sw=5))
    # Spiky coronet crest behind head & neck
    s.append(poly([
        (270, 145), (295, 92), (320, 142), (355, 108), (352, 165),
        (395, 165), (368, 212), (402, 245), (362, 275), (330, 225)
    ]))
    # Long trumpet snout
    s.append(poly([(132, 215), (242, 202), (242, 248), (132, 242)]))
    s.append(oval(128, 228, 12, 22))
    # Upright S-curved body + spiral tail
    s.append(smooth_poly([
        (235, 165), (315, 142), (365, 202), (350, 295), (378, 415),
        (355, 535), (315, 635), (255, 685), (195, 668), (185, 610),
        (228, 575), (272, 595), (262, 632), (235, 628), (225, 608),
        (252, 545), (235, 465), (218, 370), (255, 290), (220, 232)
    ]))
    # Ribbed armor belly panel & horizontal ridges
    s.append(smooth_poly([(245, 315), (288, 325), (295, 495), (262, 555), (232, 465), (224, 370)]))
    for ry, x_left, x_right in [(355, 232, 286), (390, 228, 290), (425, 228, 292), (460, 234, 290), (495, 246, 282)]:
        s.append(line(x_left, ry, x_right, ry + 4, sw=6))
    s.extend(eye(278, 198, 18, -3, -1))
    s.extend(bubbles([(102, 165, 14), (82, 118, 10), (132, 110, 12)]))
    return s


def draw_07_manta_ray():
    # Wide graceful sweeping diamond wings, twin cephalic horns, whip tail
    s = []
    # Long whip tail
    s.append(poly([(285, 485), (315, 485), (308, 725), (300, 755), (292, 725)]))
    # Twin cephalic head horn fins
    s.append(smooth_poly([(225, 238), (190, 122), (242, 138), (265, 222)]))
    s.append(smooth_poly([(375, 238), (410, 122), (358, 138), (335, 222)]))
    # Giant sweeping diamond wings
    s.append(smooth_poly([
        (300, 215), (425, 265), (562, 355), (485, 445),
        (355, 495), (300, 520), (245, 495), (115, 445),
        (38, 355), (175, 265)
    ]))
    # Decorative shoulder wing patches (for two-tone coloring)
    s.append(smooth_poly([(185, 295), (255, 268), (245, 345), (125, 368)]))
    s.append(smooth_poly([(415, 295), (345, 268), (355, 345), (475, 368)]))
    # Central spine diamond
    s.append(poly([(300, 290), (338, 395), (300, 480), (262, 395)]))
    # Eyes & happy wide smile
    s.extend(eye(248, 240, 14, 0, -2))
    s.extend(eye(352, 240, 14, 0, -2))
    s.append(arc(300, 252, 32, 16, 15, 150, sw=7))
    return s


def draw_08_arctic_narwhal():
    # Chubby whale with iconic long spiraled unicorn tusk pointing diagonally up-left
    s = []
    # Long spiral tusk
    s.append(poly([(185, 345), (48, 178), (64, 164), (218, 315)]))
    # Spiral diagonal stripes along the tusk
    for k in range(1, 6):
        t = k / 6.0
        x1 = 185 + (48 - 185) * t
        y1 = 345 + (178 - 345) * t
        x2 = 218 + (64 - 218) * t
        y2 = 315 + (164 - 315) * t
        s.append(line(x1, y1, x2, y2, sw=6))
    # Tail flukes
    s.append(smooth_poly([(458, 445), (532, 368), (558, 405), (508, 458), (552, 515), (520, 548), (455, 478)]))
    # Plump whale body
    s.append(smooth_poly([
        (145, 415), (175, 325), (288, 295), (415, 345), (485, 445),
        (425, 515), (305, 535), (175, 510)
    ]))
    # Belly curve patch
    s.append(smooth_poly([(178, 470), (295, 465), (395, 488), (305, 534), (185, 510)]))
    # Dorsal dappled spots
    s.append(oval(285, 342, 20, 13))
    s.append(oval(345, 362, 18, 12))
    s.append(oval(395, 398, 15, 10))
    # Side flipper
    s.append(rot_oval(275, 495, 48, 24, 28))
    # Cute face
    s.extend(eye(215, 405, 16, -2, 0))
    s.append(arc(185, 442, 32, 18, 10, 145, sw=7))
    s.extend(bubbles([(120, 325, 12), (98, 278, 15)]))
    return s


def draw_09_moon_jellyfish():
    # Scalloped umbrella bell with 4 clover rings + waving ribbon tentacles
    s = []
    # 6 wavy ribbon tentacles
    xs = [155, 212, 270, 330, 388, 445]
    lens = [255, 315, 355, 340, 305, 245]
    for idx, (bx, ln) in enumerate(zip(xs, lens)):
        cl = []
        phase = idx * 1.1
        for k in range(11):
            t = k / 10.0
            cx = bx + 22 * math.sin(t * 2.5 * math.pi + phase)
            cy = 345 + t * ln
            cl.append((cx, cy))
        ws = [13 * (1.0 - 0.55 * (k / 10.0)) for k in range(11)]
        s.append(poly(ribbon_pts(cl, ws)))
    # Frilly scalloped skirt band under bell
    for cx in (155, 213, 271, 329, 387, 445):
        s.append(oval(cx, 355, 36, 26))
    # Main domed umbrella bell
    s.append(smooth_poly([
        (108, 345), (118, 215), (195, 135), (300, 112),
        (405, 135), (482, 215), (492, 345), (300, 362)
    ]))
    # 4 moon-jelly clover horseshoe rings inside bell
    for cx, cy in ((225, 205), (375, 205), (265, 168), (335, 168)):
        s.append(oval(cx, cy, 24, 18))
        s.append(oval(cx, cy, 10, 8))
    # Smiling face on bell
    s.extend(eye(245, 285, 17, 2, 0))
    s.extend(eye(355, 285, 17, -2, 0))
    s.append(arc(300, 312, 26, 16, 15, 150, sw=7))
    return s


def draw_10_hermit_crab():
    # Spiral snail shell house on back + peeking crab with mismatched pincers & 4 legs
    s = []
    # 4 walking legs on bottom
    s.append(poly([(155, 495), (92, 575), (118, 595), (180, 520)]))
    s.append(poly([(195, 515), (150, 615), (180, 628), (222, 535)]))
    s.append(poly([(245, 525), (225, 625), (255, 632), (272, 535)]))
    s.append(poly([(295, 520), (305, 618), (335, 615), (322, 525)]))
    # Big left crusher claw
    s.append(smooth_poly([(155, 445), (75, 415), (52, 468), (85, 525), (145, 505), (112, 472), (148, 472)]))
    # Smaller right claw
    s.append(smooth_poly([(260, 488), (205, 530), (225, 565), (275, 545), (252, 525), (278, 515)]))
    # Spiral snail shell house tilted on back (4 nested spiral whorls)
    s.append(rot_oval(355, 365, 165, 128, -24))
    s.append(rot_oval(412, 315, 108, 86, -24))
    s.append(rot_oval(462, 272, 65, 52, -24))
    s.append(rot_oval(502, 238, 34, 28, -24))
    # Shell ridge lines
    s.append(arc(340, 375, 120, 95, 225, 110, sw=7))
    s.append(arc(395, 330, 82, 66, 225, 110, sw=7))
    # Crab body peeking out of shell opening
    s.append(oval(218, 458, 82, 62))
    # Eye stalks
    s.append(line(188, 402, 175, 342, sw=8))
    s.append(line(242, 402, 255, 342, sw=8))
    s.extend(eye(175, 332, 19, 0, -2))
    s.extend(eye(255, 332, 19, 0, -2))
    s.append(arc(215, 465, 28, 16, 15, 150, sw=7))
    return s


def draw_11_red_lobster():
    # Top-down lobster: huge front claws, long antennae, 6 legs, segmented armored tail fan
    s = []
    # Long sweeping antennae
    s.append(arc(220, 215, 115, 145, 185, 85, sw=7))
    s.append(arc(380, 215, 115, 145, 270, 85, sw=7))
    # 6 walking legs (3 per side)
    for idx, ly in enumerate((385, 435, 485)):
        dx = 15 * idx
        s.append(poly([(225, ly), (125 - dx, ly + 15), (92, ly + 62), (116, ly + 72), (146 - dx, ly + 36), (228, ly + 22)]))
        s.append(poly([(375, ly), (475 + dx, ly + 15), (508, ly + 62), (484, ly + 72), (454 + dx, ly + 36), (372, ly + 22)]))
    # Massive front claw arms + pincer claws
    s.append(poly([(248, 325), (185, 265), (165, 285), (225, 345)]))
    s.append(poly([(352, 325), (415, 265), (435, 285), (375, 345)]))
    # Left crusher pincer
    s.append(smooth_poly([(175, 275), (98, 225), (92, 142), (155, 108), (185, 168), (165, 198), (205, 152), (222, 212), (195, 272)]))
    # Right ripper pincer
    s.append(smooth_poly([(425, 275), (502, 225), (508, 142), (445, 108), (415, 168), (435, 198), (395, 152), (378, 212), (405, 272)]))
    # 5-blade tail fan at bottom
    s.append(rot_oval(222, 682, 34, 58, 32))
    s.append(rot_oval(378, 682, 34, 58, -32))
    s.append(rot_oval(260, 700, 32, 60, 14))
    s.append(rot_oval(340, 700, 32, 60, -14))
    s.append(oval(300, 706, 36, 62))
    # Segmented tail rings
    for i, (ry, rw) in enumerate([(505, 68), (552, 60), (596, 52), (636, 44)]):
        s.append(rrect(300 - rw, ry, rw * 2, 46, r=20))
    # Main thorax carapace + pointed rostrum
    s.append(smooth_poly([(300, 232), (368, 305), (372, 465), (355, 510), (245, 510), (228, 465), (232, 305)]))
    s.extend(eye(272, 286, 13, 0, -2))
    s.extend(eye(328, 286, 13, 0, -2))
    return s


def draw_12_spiky_pufferfish():
    # Inflated circular balloon pufferfish with 16 spiky triangles around rim & puckered mouth
    s = []
    # Side fluttering fins
    s.append(smooth_poly([(135, 385), (65, 345), (55, 425), (135, 435)]))
    s.append(smooth_poly([(465, 385), (535, 345), (545, 425), (465, 435)]))
    # 16 spikes radiating around the circular body
    cx, cy, r_base, r_tip = 300, 405, 168, 224
    for i in range(16):
        ang = math.radians(i * 22.5)
        a1 = ang - math.radians(8.5)
        a2 = ang + math.radians(8.5)
        s.append(poly([
            (cx + r_base * math.cos(a1), cy + r_base * math.sin(a1)),
            (cx + r_tip * math.cos(ang), cy + r_tip * math.sin(ang)),
            (cx + r_base * math.cos(a2), cy + r_base * math.sin(a2)),
        ]))
    # Main inflated spherical body
    s.append(oval(cx, cy, 174, 174))
    # Lower belly semi-circle region
    s.append(smooth_poly([(145, 448), (225, 488), (300, 495), (375, 488), (455, 448), (410, 542), (300, 578), (190, 542)]))
    # Decorative top spots
    for sx, sy, sr in [(230, 285, 18), (300, 265, 22), (370, 285, 18), (185, 345, 14), (415, 345, 14)]:
        s.append(oval(sx, sy, sr, sr))
    # Bulging wide eyes + puckered kissy O-mouth
    s.extend(eye(235, 378, 28, 3, 0))
    s.extend(eye(365, 378, 28, -3, 0))
    s.append(oval(300, 438, 24, 18))
    s.append(oval(300, 438, 10, 8))
    return s


def draw_13_anglerfish():
    # Deep-sea anglerfish with huge underbite jagged teeth & glowing star lantern rod
    s = []
    # Glowing fishing rod stalk arched over head
    s.append(arc(205, 305, 125, 165, 180, 125, sw=9))
    # Glowing star lantern bulb hanging in front of mouth
    s.append(poly(star_pts(86, 308, 42, 20, n=6)))
    s.append(oval(86, 308, 14, 14))
    # Tail & top/bottom fins
    s.append(smooth_poly([(435, 425), (535, 345), (545, 445), (528, 535), (435, 472)]))
    s.append(smooth_poly([(295, 312), (355, 248), (412, 315), (392, 365)]))
    s.append(smooth_poly([(335, 535), (382, 608), (425, 565), (402, 515)]))
    # Chunky abyssal body
    s.append(smooth_poly([
        (145, 415), (175, 318), (305, 295), (425, 355),
        (465, 445), (415, 545), (275, 575), (132, 525)
    ]))
    # Wide open underbite mouth cavity
    s.append(smooth_poly([(128, 442), (248, 455), (255, 515), (142, 525)]))
    # Upper & lower sharp triangular teeth
    for tx in (152, 182, 212):
        s.append(poly([(tx - 10, 445), (tx, 475), (tx + 10, 448)]))
    for tx in (142, 172, 202, 230):
        s.append(poly([(tx - 10, 522), (tx, 488), (tx + 10, 520)]))
    # Side fin & big deep-sea eye
    s.append(rot_oval(325, 475, 46, 26, 24))
    s.extend(eye(215, 385, 26, -4, 0))
    return s


def draw_14_swordfish():
    # Streamlined torpedo body, ultra-long pointed sword bill, tall crescent sail dorsal
    s = []
    # Tall dramatic swept crescent dorsal fin
    s.append(smooth_poly([(245, 355), (288, 175), (355, 245), (345, 355)]))
    # Second mini dorsal + anal fin
    s.append(poly([(415, 375), (445, 345), (452, 385)]))
    s.append(poly([(390, 465), (425, 525), (442, 458)]))
    # Sharp sickle forked tail
    s.append(smooth_poly([(465, 415), (562, 292), (528, 420), (562, 548), (465, 442)]))
    # Ultra-long pointed sword bill extending far left
    s.append(poly([(225, 392), (38, 412), (225, 424)]))
    # Sleek torpedo body
    s.append(smooth_poly([
        (195, 408), (245, 348), (375, 362), (485, 418),
        (485, 438), (375, 478), (245, 472)
    ]))
    # Horizontal color-split dorsal/belly line
    s.append(arc(345, 435, 130, 26, 185, 170, sw=6))
    # Swept pectoral fin & eye
    s.append(smooth_poly([(278, 455), (335, 548), (362, 535), (322, 455)]))
    s.extend(eye(242, 395, 14, -2, 0))
    s.extend(line(268, 392, 274, 442, sw=6) for _ in range(1))
    return s


def draw_15_five_arm_starfish():
    # Plump rounded 5-arm sea star with central pentagon medallion & decorative arm dots
    s = []
    cx, cy = 300, 415
    # Plump smooth 5-arm outline
    ctrl = []
    for i in range(10):
        ang = math.radians(-90 + i * 36)
        r = 228 if i % 2 == 0 else 96
        ctrl.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    s.append(smooth_poly(ctrl, steps=6))
    # Central pentagon medallion
    s.append(poly(reg_poly(cx, cy, 72, 5, start_deg=-90)))
    # Decorative circles marching down each of the 5 arms
    for arm in range(5):
        ang = math.radians(-90 + arm * 72)
        for dist, rad in ((108, 16), (146, 13), (178, 10)):
            s.append(oval(cx + dist * math.cos(ang), cy + dist * math.sin(ang), rad, rad))
    # Cute face in center
    s.extend(eye(276, 405, 13, 1, 0))
    s.extend(eye(324, 405, 13, -1, 0))
    s.append(arc(300, 428, 20, 12, 15, 150, sw=6))
    return s


def draw_16_emperor_penguin():
    # Upright standing tuxedo penguin on ice floe, flippers out, pointed beak & cheek patch
    s = []
    # Ice floe base
    s.append(smooth_poly([(85, 678), (195, 650), (410, 652), (518, 682), (482, 725), (125, 725)]))
    # Webbed feet
    s.append(smooth_poly([(215, 635), (182, 682), (242, 692), (275, 675), (275, 635)]))
    s.append(smooth_poly([(385, 635), (418, 682), (358, 692), (325, 675), (325, 635)]))
    # Outstretched flipper wings
    s.append(smooth_poly([(200, 355), (92, 462), (118, 512), (210, 445)]))
    s.append(smooth_poly([(400, 355), (508, 462), (482, 512), (390, 445)]))
    # Upright tuxedo oval body
    s.append(smooth_poly([
        (300, 132), (382, 168), (402, 275), (425, 455),
        (395, 635), (300, 662), (205, 635), (175, 455),
        (198, 275), (218, 168)
    ]))
    # White belly tuxedo patch
    s.append(oval(300, 478, 92, 152))
    # Emperor cheek patches (colorable golden-yellow zones!)
    s.append(oval(238, 245, 34, 24))
    s.append(oval(362, 245, 34, 24))
    # Pointed triangular beak
    s.append(poly([(276, 222), (324, 222), (300, 272)]))
    s.append(line(282, 236, 318, 236, sw=5))
    # Eyes
    s.extend(eye(258, 198, 15, 2, 0))
    s.extend(eye(342, 198, 15, -2, 0))
    return s


def draw_17_whiskered_walrus():
    # Chubby lounging walrus with big whiskered muzzle & two long downward ivory tusks
    s = []
    # Rear split flippers
    s.append(smooth_poly([(445, 535), (542, 505), (548, 578), (455, 588)]))
    # Chubby lounging torso
    s.append(smooth_poly([
        (125, 415), (165, 265), (295, 255), (425, 365),
        (485, 515), (455, 612), (165, 615), (110, 525)
    ]))
    # Rounded head dome
    s.append(oval(215, 275, 92, 86))
    # Front folded flippers resting on ground
    s.append(smooth_poly([(155, 535), (92, 608), (168, 635), (235, 582)]))
    s.append(smooth_poly([(295, 545), (275, 628), (365, 635), (378, 572)]))
    # Two long downward ivory tusks (drawn behind muzzle pads)
    s.append(poly([(162, 342), (195, 342), (175, 488)]))
    s.append(poly([(235, 342), (268, 342), (255, 488)]))
    # Double-lobed bristled whisker pads
    s.append(oval(182, 325, 46, 36))
    s.append(oval(248, 325, 46, 36))
    # Nose & whisker bristles
    s.append(oval(215, 292, 22, 15, fill="#111111", sw=0))
    for wy in (315, 328, 341):
        s.append(line(125, wy - 4, 158, wy, sw=5))
        s.append(line(272, wy, 305, wy - 4, sw=5))
    s.extend(eye(180, 245, 14, 1, 0))
    s.extend(eye(250, 245, 14, -1, 0))
    return s


def draw_18_orca_killer_whale():
    # Sleek leaping orca with tall triangular dorsal, iconic white eye patch & saddle patch
    s = []
    # Tall unmistakable orca dorsal fin
    s.append(smooth_poly([(265, 305), (305, 142), (355, 295)]))
    # Wide tail flukes
    s.append(smooth_poly([(458, 495), (548, 435), (558, 482), (498, 522), (548, 578), (508, 605), (442, 530)]))
    # Arched leaping whale body
    s.append(smooth_poly([
        (65, 425), (105, 325), (245, 280), (395, 335),
        (488, 485), (445, 535), (325, 465), (195, 488), (82, 472)
    ]))
    # Iconic oval white eye patch
    s.append(rot_oval(168, 356, 38, 18, -15))
    # Iconic saddle patch behind dorsal
    s.append(smooth_poly([(325, 306), (382, 328), (368, 378), (318, 362)]))
    # Scalloped white belly & flank rise
    s.append(smooth_poly([
        (82, 452), (185, 442), (275, 435), (335, 412),
        (382, 435), (325, 465), (195, 488), (85, 472)
    ]))
    # Broad paddle pectoral fin
    s.append(smooth_poly([(205, 458), (242, 565), (305, 545), (262, 455)]))
    s.extend(eye(128, 392, 12, -2, 0))
    s.extend(water_waves(648, amp=16, count=5))
    return s


def draw_19_bottlenose_dolphin():
    # Gracefully arched leaping dolphin with distinct bottle beak & curved sickle dorsal
    s = []
    # Curved sickle dorsal fin
    s.append(smooth_poly([(268, 290), (328, 202), (348, 298)]))
    # Tail flukes
    s.append(smooth_poly([(452, 505), (542, 475), (538, 522), (482, 535), (528, 592), (485, 610), (438, 535)]))
    # Arched slender dolphin body + distinct rounded forehead + bottle beak
    s.append(smooth_poly([
        (58, 442), (118, 415), (125, 368), (195, 292), (315, 275),
        (422, 362), (478, 505), (435, 532), (355, 422), (245, 405),
        (145, 448), (68, 462)
    ]))
    # Lighter belly panel
    s.append(smooth_poly([(125, 432), (245, 385), (360, 402), (425, 495), (355, 424), (245, 406), (145, 448)]))
    # Sleek pectoral flipper
    s.append(smooth_poly([(218, 402), (242, 495), (282, 482), (262, 398)]))
    # Eye & cheerful bottle smile
    s.extend(eye(162, 372, 13, -2, 0))
    s.append(line(64, 446, 132, 428, sw=6))
    s.extend(water_waves(635, amp=18, count=5))
    return s


def draw_20_beluga_whale():
    # Plump rounded arctic beluga with prominent bulbous forehead (melon) & NO dorsal fin
    s = []
    # Tail flukes
    s.append(smooth_poly([(448, 445), (538, 365), (558, 412), (502, 462), (552, 515), (518, 555), (442, 482)]))
    # Plump smooth dorsal-less beluga body with prominent domed melon forehead
    s.append(smooth_poly([
        (72, 415), (78, 338), (138, 285), (218, 298), (335, 315),
        (455, 422), (472, 462), (425, 512), (288, 545), (142, 518), (68, 462)
    ]))
    # Subtle neck crease & belly contour
    s.append(arc(205, 405, 26, 75, 135, 95, sw=6))
    s.append(smooth_poly([(115, 485), (265, 495), (395, 498), (288, 544), (142, 518)]))
    # Rounded paddle flipper
    s.append(rot_oval(255, 505, 52, 30, 32))
    # Cute face with smiling beak
    s.extend(eye(148, 395, 15, -2, 0))
    s.append(arc(112, 438, 35, 20, 10, 145, sw=7))
    s.extend(bubbles([(72, 245, 15), (105, 202, 12), (62, 185, 10)]))
    return s


def draw_21_great_white_shark():
    # Classic apex shark profile: conical snout, 5 gills, jagged tooth smile, tall dorsal & asymmetric tail
    s = []
    # Tall triangular dorsal fin
    s.append(smooth_poly([(255, 335), (308, 198), (368, 338)]))
    # Second small dorsal + pelvic fins
    s.append(poly([(415, 378), (442, 345), (452, 388)]))
    s.append(poly([(385, 478), (418, 522), (432, 468)]))
    # Asymmetric caudal shark tail (upper lobe taller)
    s.append(smooth_poly([(462, 412), (558, 268), (522, 425), (548, 535), (462, 452)]))
    # Powerful shark torso
    s.append(smooth_poly([
        (55, 415), (142, 342), (285, 322), (425, 368),
        (485, 422), (485, 445), (415, 482), (255, 502), (108, 478)
    ]))
    # Lower white belly divider line
    s.append(smooth_poly([(108, 462), (255, 455), (415, 462), (468, 442), (415, 482), (255, 502), (112, 478)]))
    # Big toothy grin
    s.append(poly([(102, 438), (218, 446), (205, 484), (116, 474)]))
    for tx in (122, 146, 170, 194):
        s.append(poly([(tx - 8, 440), (tx, 462), (tx + 8, 442)]))
    for tx in (132, 156, 180):
        s.append(poly([(tx - 8, 476), (tx, 458), (tx + 8, 478)]))
    # 5 gill slits
    for gx in (238, 250, 262, 274, 286):
        s.append(line(gx, 392, gx - 4, 442, sw=5))
    # Swept pectoral fin & eye
    s.append(smooth_poly([(248, 472), (298, 588), (345, 568), (305, 470)]))
    s.extend(eye(155, 385, 14, -2, 0))
    return s


def draw_22_sawfish():
    # Top-down flattened shark-ray with ultra-long tooth-studded saw blade rostrum!
    s = []
    # Saw teeth along left & right sides of rostrum
    for ty in range(92, 268, 28):
        s.append(poly([(284, ty), (242, ty + 8), (284, ty + 16)]))
        s.append(poly([(316, ty), (358, ty + 8), (316, ty + 16)]))
    # Long flat saw blade rostrum
    s.append(rrect(282, 65, 36, 232, r=14))
    # Wide triangular pectoral fins
    s.append(smooth_poly([(245, 345), (85, 435), (105, 515), (248, 478)]))
    s.append(smooth_poly([(355, 345), (515, 435), (495, 515), (352, 478)]))
    # Pelvic fins
    s.append(smooth_poly([(260, 525), (168, 595), (195, 638), (268, 595)]))
    s.append(smooth_poly([(340, 525), (432, 595), (405, 638), (332, 595)]))
    # Tail fin
    s.append(smooth_poly([(285, 665), (235, 755), (300, 730), (365, 755), (315, 665)]))
    # Flattened body
    s.append(smooth_poly([
        (262, 288), (338, 288), (365, 395), (345, 545),
        (316, 685), (284, 685), (255, 545), (235, 395)
    ]))
    # Spine ridge & dorsal bands
    s.append(oval(300, 445, 22, 68))
    s.append(oval(300, 575, 16, 46))
    s.extend(eye(268, 335, 13, 0, -2))
    s.extend(eye(332, 335, 13, 0, -2))
    return s


def draw_23_moray_eel():
    # Sinuous S-curved moray eel emerging from a rocky coral den with ribbon crest
    s = []
    # Rocky coral cave den at bottom-right
    s.append(smooth_poly([(295, 515), (385, 465), (528, 495), (558, 695), (285, 705)]))
    s.append(oval(395, 595, 65, 72))
    # Continuous ribbon dorsal crest along spine
    s.append(smooth_poly([
        (178, 202), (295, 148), (435, 212), (432, 355),
        (278, 412), (385, 535), (332, 558), (205, 425),
        (355, 335), (355, 245), (258, 212), (175, 255)
    ]))
    # Main sinuous serpentine eel body
    cl = [
        (145, 255), (205, 215), (295, 205), (375, 248), (378, 315),
        (315, 368), (225, 405), (212, 472), (285, 535), (392, 592)
    ]
    ws = [38, 36, 36, 36, 35, 35, 36, 38, 40, 42]
    s.append(poly(ribbon_pts(cl, ws)))
    # Eel head with open jaw
    s.append(smooth_poly([(72, 232), (168, 208), (195, 265), (145, 272)]))
    s.append(smooth_poly([(85, 295), (178, 268), (192, 308), (105, 322)]))
    # Small jaw teeth
    for tx in (98, 122, 146):
        s.append(poly([(tx - 6, 250), (tx, 268), (tx + 6, 248)]))
    # Spotted body circles
    for sx, sy in [(272, 205), (352, 255), (355, 318), (275, 382), (225, 455), (295, 535)]:
        s.append(oval(sx, sy, 15, 11))
    s.extend(eye(145, 232, 14, -2, 0))
    return s


def draw_24_giant_squid():
    # Torpedo mantle crowned by diamond arrow fins, 6 curved arms + 2 extra-long clubbed tentacles
    s = []
    # Top diamond arrow fins
    s.append(smooth_poly([(300, 72), (435, 192), (375, 272), (300, 222), (225, 272), (165, 192)]))
    # 2 extra-long club-tipped feeding tentacles sweeping outward
    for side in (-1, 1):
        cl = [
            (300 + side * 42, 448), (300 + side * 95, 525), (300 + side * 165, 585),
            (300 + side * 198, 668), (300 + side * 155, 725)
        ]
        s.append(poly(ribbon_pts(cl, [13, 10, 9, 10, 18])))
        s.append(rot_oval(300 + side * 145, 728, 28, 16, side * -35))
    # 6 shorter waving arms in center
    for idx, bx in enumerate((238, 262, 286, 314, 338, 362)):
        sway = -35 + idx * 14
        cl = [(bx, 448), (bx + sway * 0.5, 545), (bx + sway, 625), (bx + sway * 0.6, 685)]
        s.append(poly(ribbon_pts(cl, [13, 11, 8, 4])))
    # Sleek torpedo mantle body
    s.append(smooth_poly([
        (300, 95), (378, 215), (372, 378), (342, 412),
        (258, 412), (228, 378), (222, 215)
    ]))
    # Decorative mantle chevron bands
    s.append(poly([(236, 265), (300, 232), (364, 265), (364, 305), (300, 272), (236, 305)]))
    # Head collar
    s.append(rrect(235, 398, 130, 62, r=24))
    s.extend(eye(268, 428, 19, -2, 0))
    s.extend(eye(332, 428, 19, 2, 0))
    return s


def draw_25_chambered_nautilus():
    # Logarithmic spiral shell divided into 12 colorable curved chambers + peeking tentacles
    s = []
    # Fan of slender tentacles peeking out left side
    for k in range(7):
        ang = math.radians(145 + k * 12)
        x1, y1 = 232, 445
        x2 = x1 + 145 * math.cos(ang)
        y2 = y1 + 145 * math.sin(ang)
        mx = (x1 + x2) / 2 - 12
        my = (y1 + y2) / 2 + 12 * math.sin(k)
        s.append(poly(ribbon_pts([(x1, y1), (mx, my), (x2, y2)], [10, 8, 4])))
    # Soft head & protective top hood
    s.append(oval(222, 428, 62, 58))
    s.append(smooth_poly([(155, 385), (218, 325), (295, 338), (275, 405), (165, 418)]))
    # Outer spiral shell silhouette
    cx, cy = 342, 382
    outer = []
    for i in range(42):
        th = math.radians(i * 360 / 42)
        r = 165 + 42 * math.sin(th - 0.6)
        outer.append((cx + r * math.cos(th), cy + r * math.sin(th)))
    s.append(poly(outer))
    # Inner spiral rings
    s.append(oval(cx - 12, cy + 12, 112, 108))
    s.append(oval(cx - 18, cy + 18, 56, 54))
    s.append(oval(cx - 20, cy + 20, 22, 22))
    # 12 radial chamber dividers (septa) clipped precisely to the outer shell rim
    for k in range(12):
        ang = math.radians(-105 + k * 23)
        r_outer = (165 + 42 * math.sin(ang - 0.6)) - 6
        x1 = (cx - 12) + 56 * math.cos(ang)
        y1 = (cy + 12) + 56 * math.sin(ang)
        x2 = cx + r_outer * math.cos(ang)
        y2 = cy + r_outer * math.sin(ang)
        s.append(line(x1, y1, x2, y2, sw=7))
    s.extend(eye(210, 422, 16, -2, 0))
    return s


def draw_26_pearl_oyster_clam():
    # Hinged fluted scallop shells opened wide with big glowing pearl nestled inside
    s = []
    # Top opened shell fan
    s.append(smooth_poly([
        (300, 455), (112, 365), (92, 235), (185, 148),
        (300, 128), (415, 148), (508, 235), (488, 365)
    ]))
    # Radiating flute ribs on top shell
    for tx, ty in [(138, 212), (205, 158), (268, 138), (332, 138), (395, 158), (462, 212)]:
        s.append(line(300, 448, tx, ty, sw=7))
    # Bottom shell cradle
    s.append(smooth_poly([
        (82, 468), (185, 422), (415, 422), (518, 468),
        (468, 618), (300, 668), (132, 618)
    ]))
    # Bottom fluted rim lines
    for bx in (165, 232, 300, 368, 435):
        s.append(line(300, 658, bx, 525, sw=6))
    # Inner ruffled velvet cushion
    s.append(oval(300, 472, 152, 62))
    # Large luminous pearl centered inside
    s.append(oval(300, 428, 72, 72))
    # Shine sparkle on pearl
    s.append(arc(285, 412, 38, 38, 200, 65, sw=6))
    s.append(poly(star_pts(155, 295, 22, 9, n=4)))
    s.append(poly(star_pts(445, 295, 22, 9, n=4)))
    return s


def draw_27_spiral_conch_shell():
    # Tall ornate turreted spiral gastropod shell with tiered spiky whorls & flared lip
    s = []
    # Spiky turret crown whorls from top down
    s.append(poly([(300, 75), (348, 165), (252, 165)]))
    s.append(smooth_poly([(225, 162), (375, 162), (412, 238), (188, 238)]))
    # Crown spikes on upper whorl
    for sx in (215, 272, 328, 385):
        s.append(poly([(sx - 18, 232), (sx, 192), (sx + 18, 232)]))
    # Middle broad whorl with spikes
    s.append(smooth_poly([(155, 238), (445, 238), (482, 345), (118, 345)]))
    for sx in (162, 232, 300, 368, 438):
        s.append(poly([(sx - 22, 340), (sx, 288), (sx + 22, 340)]))
    # Large lower tapering body whorl + flared outer lip
    s.append(smooth_poly([
        (115, 345), (485, 345), (508, 472), (435, 625),
        (300, 732), (205, 635), (125, 482)
    ]))
    # Flared smooth inner aperture lip on right side
    s.append(smooth_poly([(325, 368), (468, 385), (462, 545), (345, 685), (312, 545)]))
    # Ribbed horizontal ridges across main body
    for ry in (415, 485, 555):
        s.append(arc(235, ry, 102, 24, 15, 150, sw=7))
    return s


def draw_28_sand_dollar():
    # Circular marine skeleton disc with iconic 5-petal star flower & 5 oval keyhole slots
    s = []
    cx, cy = 300, 405
    # Outer circular disc + decorative scalloped inner border
    s.append(oval(cx, cy, 238, 238))
    s.append(oval(cx, cy, 210, 210))
    # 5 elongated keyhole slots between the petals near outer rim
    for i in range(5):
        deg = -54 + i * 72
        ang = math.radians(deg)
        sx = cx + 158 * math.cos(ang)
        sy = cy + 158 * math.sin(ang)
        s.append(rot_oval(sx, sy, 34, 13, deg))
    # 5 iconic flower petals radiating from center
    for i in range(5):
        deg = -90 + i * 72
        ang = math.radians(deg)
        px = cx + 102 * math.cos(ang)
        py = cy + 102 * math.sin(ang)
        s.append(rot_oval(px, py, 72, 28, deg))
        # Inner petal vein detail
        s.append(rot_oval(px, py, 44, 12, deg))
    # Center 5-point star hub
    s.append(oval(cx, cy, 32, 32))
    s.append(poly(star_pts(cx, cy, 22, 10, n=5)))
    return s


def draw_29_sea_urchin():
    # Round domed test shell ringed by a 360-degree sunburst of alternating long & medium spines
    s = []
    cx, cy = 300, 415
    # 24 alternating long & medium tapered needle spines
    for i in range(24):
        ang = math.radians(i * 15)
        r_tip = 258 if i % 2 == 0 else 208
        half_ang = math.radians(4.8)
        s.append(poly([
            (cx + 124 * math.cos(ang - half_ang), cy + 124 * math.sin(ang - half_ang)),
            (cx + r_tip * math.cos(ang), cy + r_tip * math.sin(ang)),
            (cx + 124 * math.cos(ang + half_ang), cy + 124 * math.sin(ang + half_ang)),
        ]))
    # Domed central test shell
    s.append(oval(cx, cy, 132, 132))
    # 5-fold ambulacral radial bands on shell
    for i in range(5):
        ang = math.radians(-90 + i * 72)
        s.append(line(cx, cy, cx + 128 * math.cos(ang), cy + 128 * math.sin(ang), sw=7))
        # Bead tubercles along each band
        for dist in (54, 92):
            s.append(oval(cx + dist * math.cos(ang + 0.36), cy + dist * math.sin(ang + 0.36), 13, 13))
    s.append(oval(cx, cy, 34, 34))
    return s


def draw_30_floating_sea_otter():
    # Adorable sea otter floating on back holding a clam shell on belly, whiskered face & tail
    s = []
    # Water ripples underneath
    s.extend(water_waves(565, amp=16, count=5))
    # Flat rudder tail on right
    s.append(smooth_poly([(455, 442), (558, 418), (555, 488), (455, 495)]))
    # Back webbed paws sticking up on right
    s.append(rot_oval(452, 405, 36, 54, 24))
    s.append(rot_oval(492, 425, 32, 48, 38))
    # Round furry floating torso
    s.append(oval(325, 465, 148, 92))
    # Belly oval patch
    s.append(oval(325, 462, 102, 62))
    # Ribbed clam shell held on tummy
    s.append(oval(325, 422, 52, 42))
    s.append(line(325, 462, 295, 392, sw=6))
    s.append(line(325, 462, 325, 384, sw=6))
    s.append(line(325, 462, 355, 392, sw=6))
    # Front cute paws hugging the clam shell
    s.append(rot_oval(272, 435, 28, 18, -22))
    s.append(rot_oval(378, 435, 28, 18, 22))
    # Round head + small ears on left
    s.append(oval(135, 338, 22, 22))
    s.append(oval(222, 338, 22, 22))
    s.append(oval(178, 402, 76, 72))
    # Cute snout, nose, whiskers, eyes
    s.append(oval(178, 422, 34, 24))
    s.append(oval(178, 412, 14, 10, fill="#111111", sw=0))
    for wy in (415, 428):
        s.append(line(108, wy - 4, 142, wy, sw=5))
        s.append(line(214, wy, 248, wy - 4, sw=5))
    s.extend(eye(148, 382, 13, 1, 0))
    s.extend(eye(208, 382, 13, -1, 0))
    return s


def draw_31_gentle_manatee():
    # Chubby sea cow with broad flat beaver-like paddle tail, chubby cheeks & stubby flippers
    s = []
    # Broad flat circular paddle tail (signature manatee feature!)
    s.append(oval(475, 445, 86, 68))
    s.append(line(425, 445, 535, 445, sw=5))
    # Plump chubby manatee body
    s.append(smooth_poly([
        (82, 412), (118, 318), (265, 295), (395, 345),
        (445, 428), (435, 475), (345, 532), (185, 532), (88, 478)
    ]))
    # Wrinkled neck folds
    s.append(arc(195, 395, 24, 62, 125, 110, sw=6))
    # Stubby rounded front flipper
    s.append(rot_oval(238, 502, 46, 28, 38))
    # Big gentle double-cheeked whiskered snout
    s.append(oval(92, 448, 38, 32))
    s.append(oval(135, 452, 38, 32))
    for wy in (442, 456):
        s.append(line(48, wy, 72, wy + 2, sw=5))
    # Gentle eye & smile
    s.extend(eye(145, 388, 13, -2, 0))
    s.append(arc(115, 468, 22, 12, 10, 155, sw=6))
    s.extend(bubbles([(78, 305, 14), (105, 255, 11), (62, 232, 16)]))
    return s


def draw_32_playful_sea_lion():
    # Upright sea lion on rock balancing a paneled beach ball on its nose!
    s = []
    # Beach ball balanced on nose tip
    s.append(oval(215, 162, 68, 68))
    s.append(arc(215, 162, 34, 68, -90, 180, sw=7))
    s.append(arc(215, 162, 34, 68, 90, 180, sw=7))
    s.append(oval(215, 162, 16, 16))
    # Coastal rock base
    s.append(smooth_poly([(125, 645), (295, 618), (485, 648), (512, 728), (98, 728)]))
    # Swept rear tail flippers
    s.append(smooth_poly([(382, 578), (508, 525), (528, 588), (415, 635)]))
    # Sleek arched upright sea lion neck & torso
    s.append(smooth_poly([
        (215, 232), (275, 255), (308, 355), (378, 485),
        (435, 615), (235, 635), (218, 495), (215, 365), (195, 285)
    ]))
    # Front upright prop flippers
    s.append(smooth_poly([(235, 535), (155, 628), (225, 648), (288, 575)]))
    s.append(smooth_poly([(315, 545), (298, 638), (375, 648), (372, 565)]))
    # Nose, ear flap, whiskers & eye
    s.append(oval(218, 236, 12, 10, fill="#111111", sw=0))
    s.extend(eye(245, 275, 12, -1, -2))
    for dy in (-6, 6, 18):
        s.append(line(162, 248 + dy, 206, 252 + dy * 0.5, sw=5))
    return s


def draw_33_swimming_polar_bear():
    # Arctic polar bear paddling through icy ocean waves with drifting icebergs
    s = []
    # Background pointed icebergs
    s.append(poly([(65, 425), (138, 225), (218, 425)]))
    s.append(poly([(415, 425), (492, 245), (558, 425)]))
    # Sturdy swimming polar bear back & rump above water
    s.append(smooth_poly([
        (195, 365), (285, 305), (425, 318), (492, 412),
        (472, 515), (175, 515)
    ]))
    # Bear head + rounded ears
    s.append(oval(158, 298, 22, 22))
    s.append(oval(232, 298, 22, 22))
    s.append(oval(182, 368, 72, 65))
    # Snout & nose
    s.append(oval(128, 385, 36, 28))
    s.append(oval(105, 375, 14, 11, fill="#111111", sw=0))
    s.extend(eye(168, 355, 12, -2, 0))
    # Big front paddling paw splashing forward
    s.append(rot_oval(165, 488, 54, 34, -18))
    s.append(rot_oval(285, 495, 52, 32, 15))
    # Foreground wavy water covering lower legs
    s.append(smooth_poly([
        (45, 512), (145, 482), (245, 518), (345, 482),
        (445, 518), (555, 488), (555, 625), (45, 625)
    ]))
    s.extend(water_waves(665, amp=16, count=5))
    return s


def draw_34_brown_pelican():
    # Plump seabird perched on wooden dock piling with massive inflatable throat pouch
    s = []
    # Wooden dock piling post
    s.append(rrect(245, 565, 110, 175, r=12))
    s.append(line(245, 615, 355, 615, sw=6))
    s.append(line(245, 675, 355, 675, sw=6))
    # Webbed feet gripping piling
    s.append(poly([(268, 535), (252, 572), (298, 572), (295, 535)]))
    s.append(poly([(308, 535), (305, 572), (352, 572), (332, 535)]))
    # Tail feathers on right
    s.append(poly([(405, 465), (502, 435), (485, 505), (392, 505)]))
    # Plump pelican body + curved S-neck
    s.append(smooth_poly([
        (232, 232), (295, 195), (335, 255), (332, 345),
        (438, 385), (445, 495), (328, 548), (218, 512),
        (215, 395), (248, 315)
    ]))
    # Layered folded wing feathers
    s.append(smooth_poly([(255, 385), (425, 392), (438, 482), (322, 502), (255, 455)]))
    s.append(arc(348, 438, 72, 24, 15, 145, sw=6))
    s.append(arc(358, 468, 58, 18, 15, 145, sw=6))
    # Massive sagging inflatable throat pouch!
    s.append(smooth_poly([(62, 265), (255, 262), (242, 378), (142, 385), (72, 312)]))
    # Long straight upper bill
    s.append(poly([(52, 255), (255, 238), (255, 268), (62, 272)]))
    # Head tuft & eye
    s.append(poly([(285, 198), (325, 168), (312, 212)]))
    s.extend(eye(262, 235, 14, -2, 0))
    return s


def draw_35_flying_fish():
    # Sleek fish soaring above curling waves with huge outstretched ribbed wing-like pectoral fins
    s = []
    # Lower ocean waves below flight path
    s.extend(water_waves(618, amp=22, count=4))
    s.extend(water_waves(675, amp=18, count=5))
    # Far back wing soaring upward
    s.append(smooth_poly([(248, 355), (345, 155), (455, 185), (365, 355)]))
    for lx, ly in [(345, 195), (382, 215), (412, 248)]:
        s.append(line(292, 342, lx, ly, sw=5))
    # Forked tail with long lower lobe
    s.append(smooth_poly([(435, 395), (528, 315), (502, 412), (558, 535), (435, 432)]))
    # Streamlined sleek torpedo body
    s.append(smooth_poly([
        (82, 412), (165, 352), (335, 355), (455, 398),
        (455, 428), (335, 462), (165, 458)
    ]))
    # Huge foreground wing-like pectoral fin sweeping down-right
    s.append(smooth_poly([(212, 415), (315, 565), (445, 515), (315, 412)]))
    for lx, ly in [(312, 532), (355, 518), (398, 498)]:
        s.append(line(245, 422, lx, ly, sw=5))
    # Eye & gill
    s.extend(eye(145, 395, 16, -2, 0))
    s.append(arc(188, 405, 16, 36, -65, 130, sw=6))
    return s


def draw_36_ornate_lionfish():
    # Zebra-striped reef fish surrounded by dramatic halo of long fanning feathery spines
    s = []
    # Dramatic fanning dorsal spine rays above
    for i in range(9):
        ang = math.radians(-140 + i * 16)
        bx = 265 + i * 18
        by = 345
        tx = bx + 175 * math.cos(ang)
        ty = by + 175 * math.sin(ang)
        s.append(poly([(bx - 10, by), (tx, ty), (bx + 12, by + 6)]))
    # Dramatic fanning ventral & pectoral spine rays below
    for i in range(7):
        ang = math.radians(135 - i * 17)
        bx = 245 + i * 24
        by = 472
        tx = bx + 158 * math.cos(ang)
        ty = by + 158 * math.sin(ang)
        s.append(poly([(bx - 10, by), (tx, ty), (bx + 12, by - 4)]))
    # Fanned spotted tail
    s.append(smooth_poly([(435, 385), (538, 325), (552, 415), (538, 505), (435, 445)]))
    # Striped oval fish body
    s.append(smooth_poly([
        (115, 415), (168, 342), (315, 328), (445, 382),
        (445, 448), (315, 495), (168, 482)
    ]))
    # Bold vertical zebra stripe bands
    for sx in (212, 268, 324, 380):
        s.append(poly([(sx, 336), (sx + 24, 338), (sx + 24, 486), (sx, 488)]))
    # Eye & ornate eyebrow horn
    s.append(poly([(168, 355), (145, 295), (188, 342)]))
    s.extend(eye(175, 392, 16, -2, 0))
    s.append(arc(138, 438, 22, 14, 10, 145, sw=6))
    return s


def draw_37_ocean_sunfish():
    # Unmistakable tall flat disc body with gigantic vertical top & bottom blade fins + stubby scalloped tail
    s = []
    # Gigantic tall vertical dorsal blade fin
    s.append(smooth_poly([(315, 242), (378, 68), (445, 215), (415, 295)]))
    # Matching gigantic vertical anal blade fin at bottom
    s.append(smooth_poly([(315, 568), (378, 742), (445, 595), (415, 515)]))
    # Scalloped wavy rudder tail (clavus) along right edge
    s.append(smooth_poly([
        (422, 275), (492, 315), (468, 355), (508, 405),
        (468, 455), (492, 495), (422, 535)
    ]))
    # Tall compressed circular-oval sunfish disc body
    s.append(oval(285, 405, 178, 165))
    # Decorative spotted panels on sunfish flank
    s.append(oval(335, 342, 26, 18))
    s.append(oval(368, 412, 32, 22))
    s.append(oval(328, 478, 24, 16))
    # Tiny fluttering side pectoral fin
    s.append(rot_oval(258, 422, 32, 22, -15))
    # Big surprised eye & tiny puckered O-mouth
    s.extend(eye(188, 368, 24, -3, 0))
    s.append(oval(118, 422, 20, 16))
    s.append(oval(118, 422, 8, 7))
    return s


def draw_38_spotted_flounder():
    # Top-down oval flatfish with frilly continuous border fin & BOTH eyes shifted onto one side!
    s = []
    # Fanned tail at bottom
    s.append(smooth_poly([(265, 622), (208, 725), (300, 705), (392, 725), (335, 622)]))
    # Outer frilly continuous fin border around entire flat oval body
    ctrl = []
    for i in range(28):
        ang = 2.0 * math.pi * i / 28.0
        bump = 1.07 if i % 2 == 0 else 0.96
        ctrl.append((300 + 215 * bump * math.cos(ang), 395 + 258 * bump * math.sin(ang)))
    s.append(smooth_poly(ctrl, steps=3))
    # Inner oval flatfish torso
    s.append(oval(300, 395, 165, 222))
    # Both eyes clustered together on the upper-left side (classic flounder anatomy!)
    s.extend(eye(228, 248, 22, 0, -3))
    s.extend(eye(278, 232, 22, 0, -3))
    # Crooked flatfish mouth at top
    s.append(arc(295, 195, 26, 14, 15, 140, sw=6))
    # Polka-dot camouflage spots across back
    for sx, sy, sr in [
        (365, 285, 22), (218, 355, 26), (328, 375, 28),
        (395, 425, 20), (242, 465, 24), (342, 505, 26), (288, 558, 18)
    ]:
        s.append(oval(sx, sy, sr, sr))
    return s


def draw_39_royal_angelfish():
    # Tall diamond-shaped tropical angelfish with sweeping long trailing top & bottom ribbon fins
    s = []
    # Ultra-long sweeping dorsal streamer fin
    s.append(smooth_poly([(185, 315), (295, 115), (495, 138), (378, 248), (398, 338)]))
    # Ultra-long sweeping ventral streamer fin
    s.append(smooth_poly([(185, 495), (295, 695), (495, 672), (378, 562), (398, 472)]))
    # Delicate forked tail
    s.append(smooth_poly([(405, 385), (508, 342), (485, 405), (508, 468), (405, 425)]))
    # Tall graceful diamond body
    s.append(smooth_poly([
        (95, 405), (195, 295), (345, 265), (425, 405),
        (345, 545), (195, 515)
    ]))
    # 3 bold curved vertical angelfish stripes
    s.append(poly([(195, 298), (228, 282), (228, 528), (195, 512)]))
    s.append(poly([(272, 272), (312, 268), (312, 542), (272, 538)]))
    s.append(poly([(355, 285), (385, 335), (385, 475), (355, 525)]))
    # Dainty eye & lips
    s.extend(eye(158, 382, 16, -2, 0))
    s.append(arc(112, 418, 16, 12, 15, 140, sw=6))
    return s


def draw_40_moorish_idol():
    # Iconic disc coral fish with pointed banded snout & sweeping whip-like dorsal streamer
    s = []
    # Long dramatic whip-like dorsal streamer curving far back
    cl = [(265, 265), (315, 145), (415, 122), (512, 178), (542, 275)]
    s.append(poly(ribbon_pts(cl, [34, 24, 16, 10, 4])))
    # Bottom sweeping anal fin
    s.append(smooth_poly([(245, 542), (345, 655), (425, 588), (375, 505)]))
    # Crescent forked tail
    s.append(smooth_poly([(408, 395), (505, 338), (475, 415), (505, 492), (408, 435)]))
    # Pointed tubular banded snout + tall disc body
    s.append(smooth_poly([
        (68, 428), (145, 385), (195, 285), (315, 255),
        (422, 412), (325, 558), (195, 525), (145, 452)
    ]))
    # Snout saddle band + 2 bold broad vertical bands
    s.append(poly([(105, 405), (138, 392), (138, 448), (105, 438)]))
    s.append(poly([(188, 295), (242, 272), (242, 540), (188, 520)]))
    s.append(poly([(308, 262), (368, 315), (368, 515), (308, 552)]))
    s.extend(eye(175, 368, 15, -2, 0))
    return s


def draw_41_jumbo_shrimp():
    # C-curved segmented prawn with overlapping shell plates, sweeping whisker antennae & fan tail
    s = []
    # Long graceful sweeping whisker antennae
    s.append(arc(265, 255, 195, 135, 175, 140, sw=6))
    s.append(arc(245, 295, 165, 115, 185, 125, sw=6))
    # Swimmeret legs tucked inside the C-curve
    for lx, ly in [(245, 415), (275, 448), (312, 478), (348, 512), (345, 558)]:
        s.append(line(lx, ly, lx - 48, ly + 42, sw=7))
    # Spread fan tail at bottom-left
    s.append(rot_oval(232, 655, 58, 24, -32))
    s.append(rot_oval(215, 615, 55, 22, -8))
    # 6 curved overlapping armored abdominal segments forming a C-shape
    segs = [
        (335, 285, 72, 52, 18),
        (415, 338, 68, 48, 48),
        (445, 422, 64, 45, 82),
        (422, 508, 58, 42, 118),
        (362, 578, 52, 38, 148),
        (288, 618, 46, 32, 172),
    ]
    for cx, cy, rx, ry, deg in segs:
        s.append(rot_oval(cx, cy, rx, ry, deg))
    # Pointed prawn head carapace on top-left
    s.append(smooth_poly([(105, 305), (232, 232), (342, 248), (328, 345), (218, 358)]))
    # Stalked eye
    s.extend(eye(195, 272, 16, -2, -1))
    return s


def draw_42_king_crab():
    # Broad spiky pentagonal carapace, fierce claws & 6 long multi-jointed angular walking legs
    s = []
    # 6 long angular multi-jointed walking legs (3 left, 3 right)
    leg_angles = [(-15, -35), (8, 12), (30, 58)]
    for idx, (y_off, drop) in enumerate([(395, 15), (445, 55), (495, 115)]):
        # Left leg (upper segment + lower segment)
        kx, ky = 102 + idx * 14, y_off - 45 + idx * 42
        fx, fy = 55 + idx * 24, y_off + 75 + drop
        s.append(poly([(215, y_off), (kx, ky), (kx + 12, ky + 28), (218, y_off + 24)]))
        s.append(poly([(kx, ky + 12), (fx, fy), (fx + 26, fy + 6), (kx + 24, ky + 26)]))
        # Right leg
        rkx, rky = 498 - idx * 14, y_off - 45 + idx * 42
        rfx, rfy = 545 - idx * 24, y_off + 75 + drop
        s.append(poly([(385, y_off), (rkx, rky), (rkx - 12, rky + 28), (382, y_off + 24)]))
        s.append(poly([(rkx, rky + 12), (rfx, rfy), (rfx - 26, rfy + 6), (rkx - 24, rky + 26)]))
    # Raised pincer arms & fierce claws
    s.append(poly([(235, 342), (175, 272), (195, 255), (255, 325)]))
    s.append(poly([(365, 342), (425, 272), (405, 255), (345, 325)]))
    s.append(smooth_poly([(185, 268), (112, 232), (108, 152), (168, 132), (185, 195), (218, 158), (228, 222)]))
    s.append(smooth_poly([(415, 268), (488, 232), (492, 152), (432, 132), (415, 195), (382, 158), (372, 222)]))
    # Broad spiky pentagonal king crab shell
    s.append(poly([
        (300, 295), (382, 325), (422, 415), (385, 515),
        (300, 542), (215, 515), (178, 415), (218, 325)
    ]))
    # Armored shell plates & spikes
    s.append(poly([(300, 345), (355, 415), (300, 495), (245, 415)]))
    s.extend(eye(262, 305, 15, 0, -2))
    s.extend(eye(338, 305, 15, 0, -2))
    return s


def draw_43_horseshoe_crab():
    # Prehistoric U-shaped smooth helmet shell, hinged side-spiked abdomen & long spear telson tail
    s = []
    # Long pointed spear-like telson tail
    s.append(poly([(284, 525), (316, 525), (300, 755)]))
    # Hinged hexagonal abdomen with marginal spines
    for sy in (418, 455, 492):
        s.append(poly([(198, sy), (162, sy + 16), (205, sy + 24)]))
        s.append(poly([(402, sy), (438, sy + 16), (395, sy + 24)]))
    s.append(poly([(195, 395), (405, 395), (368, 535), (232, 535)]))
    # Abdomen center ridge
    s.append(rrect(275, 412, 50, 108, r=18))
    # Iconic smooth U-shaped horseshoe front helmet carapace
    s.append(smooth_poly([
        (300, 112), (455, 165), (508, 315), (475, 442),
        (405, 395), (195, 395), (125, 442), (92, 315), (145, 165)
    ]))
    # Inner helmet ridge arch & compound ridge eyes
    s.append(arc(300, 325, 132, 138, 195, 150, sw=7))
    s.append(line(300, 185, 300, 392, sw=7))
    s.extend(eye(215, 275, 14, 0, -2))
    s.extend(eye(385, 275, 14, 0, -2))
    return s


def draw_44_sea_anemone():
    # Fluted cylindrical trunk on seabed boulder crowned by 14 swaying plump bulb-tip tentacles
    s = []
    # Seabed boulder base
    s.append(smooth_poly([(95, 645), (215, 588), (395, 592), (512, 648), (485, 728), (118, 728)]))
    # Back row of 7 swaying bulb-tipped tentacles
    for i in range(7):
        bx = 165 + i * 45
        sway = (i - 3) * 32
        tx = bx + sway
        ty = 168 + abs(i - 3) * 28
        cl = [(bx, 418), (bx + sway * 0.4, 305), (tx, ty)]
        s.append(poly(ribbon_pts(cl, [18, 15, 12])))
        s.append(oval(tx, ty, 16, 16))
    # Front row of 7 swaying tentacles
    for i in range(7):
        bx = 152 + i * 49
        sway = (i - 3) * 44
        tx = bx + sway
        ty = 232 + abs(i - 3) * 32
        cl = [(bx, 438), (bx + sway * 0.5, 342), (tx, ty)]
        s.append(poly(ribbon_pts(cl, [18, 15, 12])))
        s.append(oval(tx, ty, 16, 16))
    # Sturdy fluted cylindrical trunk stalk
    s.append(smooth_poly([
        (162, 418), (438, 418), (402, 545), (428, 638),
        (300, 662), (172, 638), (198, 545)
    ]))
    # Vertical flutes on anemone trunk
    for lx in (225, 275, 325, 375):
        s.append(line(lx, 432, lx + (lx - 300) * 0.08, 645, sw=6))
    return s


def draw_45_coral_reef_garden():
    # Rich reef composition: tall staghorn coral antlers, domed brain coral, lacy sea fan & pebbles
    s = []
    # Tall branching staghorn coral on left
    s.append(smooth_poly([
        (142, 625), (145, 425), (85, 305), (122, 285), (165, 375),
        (168, 175), (212, 175), (212, 335), (268, 232), (305, 255),
        (225, 425), (225, 625)
    ]))
    # Lacy sea fan coral on upper right
    s.append(smooth_poly([
        (412, 585), (368, 395), (345, 245), (425, 182),
        (518, 225), (535, 365), (468, 585)
    ]))
    for fx, fy in [(375, 265), (425, 215), (485, 248), (508, 335)]:
        s.append(line(438, 555, fx, fy, sw=6))
    # Domed brain coral centered in foreground
    s.append(oval(325, 572, 138, 108))
    # Wavy brain-coral maze bands
    s.append(arc(285, 535, 42, 24, 180, 180, sw=7))
    s.append(arc(365, 535, 42, 24, 180, 180, sw=7))
    s.append(arc(325, 578, 55, 26, 0, 180, sw=7))
    s.append(arc(265, 608, 38, 22, 180, 180, sw=7))
    s.append(arc(385, 608, 38, 22, 180, 180, sw=7))
    # Seabed ocean pebbles & bubbles
    s.append(oval(132, 668, 58, 34))
    s.append(oval(475, 665, 55, 32))
    s.extend(bubbles([(295, 145, 14), (328, 102, 11)]))
    return s


def draw_46_leafy_sea_dragon():
    # Delicate arched sea dragon covered in ornate kelp-like leaf fronds along back, belly & tail
    s = []
    # Ornate kelp leaf fronds sprouting from head, back, belly & tail
    leaf_specs = [
        (242, 178, 48, 18, -55), (312, 198, 54, 20, -25),
        (378, 265, 58, 22, -15), (442, 342, 54, 20, 12),
        (485, 445, 56, 20, 35), (465, 555, 52, 18, 65),
        (235, 432, 52, 20, 145), (308, 485, 54, 20, 118),
        (388, 548, 50, 18, 92),
    ]
    for lx, ly, rx, ry, deg in leaf_specs:
        s.append(rot_oval(lx, ly, rx, ry, deg))
    # Long slender pipe snout
    s.append(poly([(65, 295), (178, 255), (186, 282), (72, 315)]))
    # Graceful arched dragon body & long trailing tail
    cl = [
        (178, 265), (225, 245), (275, 285), (325, 355),
        (388, 398), (445, 458), (448, 545), (392, 628),
        (312, 668), (242, 645)
    ]
    ws = [28, 26, 22, 34, 36, 28, 20, 15, 11, 6]
    s.append(poly(ribbon_pts(cl, ws)))
    # Segmented body stripes across torso
    for sx, sy in [(312, 338), (348, 372), (388, 405), (425, 445)]:
        s.append(line(sx - 20, sy + 20, sx + 22, sy - 18, sw=6))
    s.extend(eye(215, 252, 15, -2, 0))
    return s


def draw_47_blue_ringed_octopus():
    # Compact crouched reef octopus adorned with signature double-concentric ring markings
    s = []
    # 6 tucked sweeping arms beneath crouched body
    arm_paths = [
        [(215, 455), (118, 458), (68, 525), (115, 588)],
        [(238, 482), (168, 545), (142, 635), (205, 678)],
        [(275, 495), (248, 588), (255, 675), (295, 695)],
        [(325, 495), (352, 588), (345, 675), (305, 695)],
        [(362, 482), (432, 545), (458, 635), (395, 678)],
        [(385, 455), (482, 458), (532, 525), (485, 588)],
    ]
    for pts in arm_paths:
        s.append(poly(ribbon_pts(pts, [28, 22, 16, 8])))
    # Swept rounded mantle dome tilted slightly back
    s.append(smooth_poly([
        (175, 445), (145, 305), (218, 172), (338, 155),
        (445, 255), (425, 445), (300, 495)
    ]))
    # Signature concentric blue-ring circles all across mantle & arms (2 rings each!)
    rings = [
        (248, 245, 24), (345, 228, 26), (388, 325, 22),
        (210, 345, 22), (305, 315, 24), (125, 515, 16),
        (182, 608, 16), (418, 608, 16), (475, 515, 16)
    ]
    for rx, ry, rad in rings:
        s.append(oval(rx, ry, rad, rad))
        s.append(oval(rx, ry, rad * 0.48, rad * 0.48))
    # Expressive wide eyes
    s.extend(eye(252, 405, 22, 2, 0))
    s.extend(eye(348, 405, 22, -2, 0))
    return s


def draw_48_scallop_fan_shell():
    # Classic symmetrical fan-shaped scallop shell with 9 radiating fluted wedges & square hinge ears
    s = []
    # Two neat square hinge ears flanking the base
    s.append(rrect(155, 565, 115, 88, r=12))
    s.append(rrect(330, 565, 115, 88, r=12))
    # Symmetrical fan shell with scalloped wavy top edge
    pts = [(232, 645), (112, 445)]
    for i in range(10):
        ang = math.radians(-162 + i * 16)
        r = 345 if i % 2 == 0 else 318
        pts.append((300 + r * math.cos(ang), 585 + r * math.sin(ang)))
    pts.extend([(488, 445), (368, 645)])
    s.append(smooth_poly(pts, steps=4))
    # 9 radiating fluted rib lines fanning cleanly from base hinge to scalloped rim
    for i in range(9):
        ang = math.radians(-154 + i * 16)
        x2 = 300 + 322 * math.cos(ang)
        y2 = 585 + 322 * math.sin(ang)
        s.append(line(300, 622, x2, y2, sw=8))
    # Curved growth rings across fan
    s.append(arc(300, 585, 215, 215, 208, 124, sw=6))
    s.append(arc(300, 585, 115, 115, 210, 120, sw=6))
    # Hinge umbo cap
    s.append(oval(300, 625, 62, 42))
    return s


def draw_49_spotted_stingray():
    # Rounded kite-shaped flat disc body viewed top-down, raised eyes, spots & barbed tail
    s = []
    # Long tapered tail with defensive barb spine
    s.append(poly([(282, 495), (318, 495), (310, 748), (300, 765), (290, 748)]))
    s.append(poly([(308, 608), (348, 638), (306, 632)]))
    # Rounded pelvic fins flanking base of tail
    s.append(rot_oval(245, 515, 48, 32, -25))
    s.append(rot_oval(355, 515, 48, 32, 25))
    # Rounded kite/heart disc body
    s.append(smooth_poly([
        (300, 122), (425, 198), (528, 338), (468, 468),
        (300, 522), (132, 468), (72, 338), (175, 198)
    ]))
    # Raised paired eyes near nose
    s.extend(eye(255, 248, 19, 0, -3))
    s.extend(eye(345, 248, 19, 0, -3))
    # Bold circular spots across stingray wings
    for sx, sy, sr in [
        (185, 315, 24), (415, 315, 24), (145, 392, 20), (455, 392, 20),
        (248, 368, 26), (352, 368, 26), (300, 442, 24), (218, 442, 18), (382, 442, 18)
    ]:
        s.append(oval(sx, sy, sr, sr))
    return s


def draw_50_arctic_puffin():
    # Chunky charming seabird perched on coastal rock with iconic tall triangular striped beak
    s = []
    # Coastal cliff rock
    s.append(smooth_poly([(105, 655), (245, 622), (415, 632), (512, 668), (485, 735), (125, 735)]))
    # Webbed orange-style feet
    s.append(poly([(245, 605), (208, 658), (275, 662), (278, 605)]))
    s.append(poly([(335, 605), (322, 662), (392, 658), (355, 605)]))
    # Tail feathers on right
    s.append(poly([(415, 515), (498, 558), (452, 598), (395, 565)]))
    # Plump seabird body + head
    s.append(smooth_poly([
        (215, 248), (255, 165), (345, 175), (375, 275),
        (438, 425), (422, 578), (305, 622), (205, 565), (198, 395)
    ]))
    # Crisp white tuxedo chest & belly
    s.append(smooth_poly([(212, 365), (318, 355), (338, 588), (265, 615), (205, 545)]))
    # Folded wing feather panel
    s.append(smooth_poly([(315, 385), (428, 412), (432, 555), (342, 562)]))
    # White cheek mask patch on face
    s.append(oval(268, 262, 54, 48))
    # Iconic large tall triangular striped parrot-like puffin beak!
    s.append(smooth_poly([(95, 285), (165, 212), (222, 222), (222, 308), (138, 318)]))
    # Vertical beak color bands (classic red/yellow/blue puffin stripes)
    s.append(line(188, 218, 188, 310, sw=7))
    s.append(line(152, 228, 152, 312, sw=7))
    # Distinctive puffin triangular eye ring
    s.extend(eye(258, 248, 16, -2, 0))
    return s


# ---------------------------------------------------------------------------
# Catalog Definition (50 Unique Species — Sea Creatures Part 1)
# ---------------------------------------------------------------------------
SEA_CREATURES_PART_1 = [
    ("Clownfish", "Coral Reef Fish", draw_01_clownfish),
    ("Blue Whale", "Ocean Giants", draw_02_blue_whale),
    ("Hammerhead Shark", "Sharks & Rays", draw_03_hammerhead_shark),
    ("Giant Octopus", "Octopus & Squid", draw_04_giant_octopus),
    ("Green Sea Turtle", "Sea Turtles & Reptiles", draw_05_green_sea_turtle),
    ("Curly Seahorse", "Coral Reef Fish", draw_06_curly_seahorse),
    ("Manta Ray", "Sharks & Rays", draw_07_manta_ray),
    ("Arctic Narwhal", "Ocean Giants", draw_08_arctic_narwhal),
    ("Moon Jellyfish", "Jellyfish & Corals", draw_09_moon_jellyfish),
    ("Hermit Crab", "Crabs & Shells", draw_10_hermit_crab),
    ("Red Lobster", "Crabs & Shells", draw_11_red_lobster),
    ("Spiky Pufferfish", "Coral Reef Fish", draw_12_spiky_pufferfish),
    ("Deep-Sea Anglerfish", "Deep Sea Wonders", draw_13_anglerfish),
    ("Swordfish", "Fast Swimmers", draw_14_swordfish),
    ("Five-Arm Starfish", "Tide Pool Friends", draw_15_five_arm_starfish),
    ("Emperor Penguin", "Polar & Sea Birds", draw_16_emperor_penguin),
    ("Whiskered Walrus", "Marine Mammals", draw_17_whiskered_walrus),
    ("Killer Whale (Orca)", "Ocean Giants", draw_18_orca_killer_whale),
    ("Bottlenose Dolphin", "Marine Mammals", draw_19_bottlenose_dolphin),
    ("Beluga Whale", "Ocean Giants", draw_20_beluga_whale),
    ("Great White Shark", "Sharks & Rays", draw_21_great_white_shark),
    ("Sawfish", "Sharks & Rays", draw_22_sawfish),
    ("Ribbon Moray Eel", "Deep Sea Wonders", draw_23_moray_eel),
    ("Giant Squid", "Octopus & Squid", draw_24_giant_squid),
    ("Chambered Nautilus", "Crabs & Shells", draw_25_chambered_nautilus),
    ("Pearl Oyster Clam", "Crabs & Shells", draw_26_pearl_oyster_clam),
    ("Spiral Conch Shell", "Crabs & Shells", draw_27_spiral_conch_shell),
    ("Sand Dollar", "Tide Pool Friends", draw_28_sand_dollar),
    ("Sea Urchin", "Tide Pool Friends", draw_29_sea_urchin),
    ("Floating Sea Otter", "Marine Mammals", draw_30_floating_sea_otter),
    ("Gentle Manatee", "Marine Mammals", draw_31_gentle_manatee),
    ("Playful Sea Lion", "Marine Mammals", draw_32_playful_sea_lion),
    ("Swimming Polar Bear", "Polar & Sea Birds", draw_33_swimming_polar_bear),
    ("Brown Pelican", "Polar & Sea Birds", draw_34_brown_pelican),
    ("Flying Fish", "Fast Swimmers", draw_35_flying_fish),
    ("Ornate Lionfish", "Coral Reef Fish", draw_36_ornate_lionfish),
    ("Ocean Sunfish (Mola Mola)", "Deep Sea Wonders", draw_37_ocean_sunfish),
    ("Spotted Flounder", "Deep Sea Wonders", draw_38_spotted_flounder),
    ("Royal Angelfish", "Coral Reef Fish", draw_39_royal_angelfish),
    ("Moorish Idol", "Coral Reef Fish", draw_40_moorish_idol),
    ("Jumbo Shrimp (Prawn)", "Crabs & Shells", draw_41_jumbo_shrimp),
    ("King Crab", "Crabs & Shells", draw_42_king_crab),
    ("Horseshoe Crab", "Tide Pool Friends", draw_43_horseshoe_crab),
    ("Sea Anemone", "Jellyfish & Corals", draw_44_sea_anemone),
    ("Coral Reef Garden", "Jellyfish & Corals", draw_45_coral_reef_garden),
    ("Leafy Sea Dragon", "Coral Reef Fish", draw_46_leafy_sea_dragon),
    ("Blue-Ringed Octopus", "Octopus & Squid", draw_47_blue_ringed_octopus),
    ("Scallop Fan Shell", "Crabs & Shells", draw_48_scallop_fan_shell),
    ("Spotted Stingray", "Sharks & Rays", draw_49_spotted_stingray),
    ("Arctic Puffin", "Polar & Sea Birds", draw_50_arctic_puffin),
]


def to_mvg(shapes):
    cmds = []
    for s in shapes:
        t = s["t"]
        sw = s.get("sw", 8)
        stroke = "#111111" if sw > 0 else "none"
        fill = s.get("fill", "white")
        if t == "oval":
            cmds.append(
                f"fill {fill} stroke {stroke} stroke-width {sw} "
                f"ellipse {s['cx']},{s['cy']} {s['rx']},{s['ry']} 0,360"
            )
        elif t == "rrect":
            x1, y1 = s["x"], s["y"]
            x2, y2 = x1 + s["w"], y1 + s["h"]
            r = min(s["r"], s["w"] / 2.0, s["h"] / 2.0)
            cmds.append(
                f"fill {fill} stroke {stroke} stroke-width {sw} "
                f"roundrectangle {x1},{y1} {x2},{y2} {r},{r}"
            )
        elif t == "poly":
            pts_str = " ".join(f"{x},{y}" for x, y in s["pts"])
            cmds.append(
                f"fill {fill} stroke {stroke} stroke-width {sw} stroke-linejoin round "
                f"polygon {pts_str}"
            )
        elif t == "line":
            cmds.append(
                f"fill none stroke {stroke} stroke-width {sw} stroke-linecap round "
                f"line {s['x1']},{s['y1']} {s['x2']},{s['y2']}"
            )
        elif t == "arc":
            sa = s["sa"]
            ea = sa + s["swp"]
            cmds.append(
                f"fill none stroke {stroke} stroke-width {sw} stroke-linecap round "
                f"ellipse {s['cx']},{s['cy']} {s['rx']},{s['ry']} {sa},{ea}"
            )
    return "\n".join(cmds)


def render_png(args):
    out_png, shapes = args
    mvg = to_mvg(shapes)
    subprocess.run(
        [
            "convert",
            "-size", f"{W}x{H}",
            "xc:white",
            "-antialias",
            "-draw", mvg,
            "-depth", "8",
            f"png:{out_png}",
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    return out_png


def main():
    assert len(SEA_CREATURES_PART_1) == 50, f"Expected 50 unique species, got {len(SEA_CREATURES_PART_1)}"
    folder = os.path.join("bundles", "bundle-7")
    img_dir = os.path.join(folder, "images")
    os.makedirs(img_dir, exist_ok=True)

    # Clear old placeholder images so only the 50 bespoke species exist in bundle-7/images
    for existing in os.listdir(img_dir):
        if existing.endswith(".png"):
            os.remove(os.path.join(img_dir, existing))

    tasks = []
    manifest_items = []
    recipes = []

    for i, (title, category, fn) in enumerate(SEA_CREATURES_PART_1, start=1):
        shapes = fn()
        item_id = f"b7_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        tasks.append((out_png, shapes))
        manifest_items.append({
            "id": item_id,
            "title": title,
            "category": category,
            "imageUrl": f"{RAW_BASE}/bundle-7/images/{file_name}",
        })
        recipes.append({
            "id": item_id,
            "title": title,
            "category": category,
            "shapes": shapes,
        })

    print(f"Rendering 50 unique Sea Creatures (Part 1) PNGs...", flush=True)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, tasks))

    bundle_title = "Color Fill Bundle 7: Sea Creatures (Part 1)"
    bundle_subtitle = "50 Unique Marine Species • Hand-Crafted Silhouettes"
    bundle_desc = (
        "50 truly unique ocean species — Clownfish, Blue Whale, Hammerhead Shark, Giant Octopus, "
        "Sea Turtle, Seahorse, Manta Ray, Narwhal, Jellyfish, Hermit Crab, Lobster, Pufferfish, "
        "Anglerfish, Swordfish, Penguin, Walrus, Orca, Dolphin, Sawfish, Nautilus, Sunfish, "
        "Sea Otter, Leafy Sea Dragon, Puffin & 26 more! (Part 1 of 2)"
    )

    manifest = {
        "bundleId": "color-fill-bundle-7",
        "title": bundle_title,
        "version": 2,
        "status": "ready",
        "itemCount": len(manifest_items),
        "description": bundle_desc,
        "items": manifest_items,
    }
    with open(os.path.join(folder, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    readme_lines = [
        f"# {bundle_title}",
        "",
        bundle_desc,
        "",
        "## Included Species (50 Unique Drawings)",
        "",
    ]
    for item in manifest_items:
        readme_lines.append(f"- `{item['id']}` — **{item['title']}** ({item['category']})")
    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines) + "\n")

    recipe_asset = os.path.join("app", "src", "main", "assets", "bundle_7_recipes.json")
    os.makedirs(os.path.dirname(recipe_asset), exist_ok=True)
    with open(recipe_asset, "w", encoding="utf-8") as f:
        json.dump({"items": recipes}, f, separators=(",", ":"))

    # Update bundles/catalog.json entry for color-fill-bundle-7 cleanly
    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    preview_urls = [
        f"{RAW_BASE}/bundle-7/images/b7_001.png",
        f"{RAW_BASE}/bundle-7/images/b7_003.png",
        f"{RAW_BASE}/bundle-7/images/b7_004.png",
        f"{RAW_BASE}/bundle-7/images/b7_006.png",
    ]
    for entry in catalog.get("bundles", []):
        if entry.get("id") == "color-fill-bundle-7":
            entry["title"] = bundle_title
            entry["subtitle"] = bundle_subtitle
            entry["description"] = bundle_desc
            entry["itemCount"] = 50
            entry["version"] = 2
            entry["status"] = "ready"
            entry["previewUrls"] = preview_urls
            break

    catalog["version"] = max(catalog.get("version", 3), 4)
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    print("Successfully rendered all 50 unique Sea Creatures (Part 1) PNGs, manifest, README, recipes & catalog!")


if __name__ == "__main__":
    main()
