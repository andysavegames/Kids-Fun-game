#!/usr/bin/env python3
"""
Generates Jigsaw Bundle 1: Mixed Kids Pack (50 Full-Color 600x600 Illustrated Scenes)
Themes (10 each): Animals, Space, Ocean, Vehicles, Castles.

Outputs:
  - bundles/jigsaw-bundle-1/images/j1_001.png .. j1_050.png
  - bundles/jigsaw-bundle-1/manifest.json
  - app/src/main/assets/jigsaw_bundle_1_recipes.json
  - Updates bundles/catalog.json with jigsaw-bundle-1 (gameType = "jigsaw")
"""

from concurrent.futures import ThreadPoolExecutor
import json
import math
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent.parent
BUNDLE_ID = "jigsaw-bundle-1"
BUNDLE_FOLDER = "jigsaw-bundle-1"
RAW_BASE = "https://raw.githubusercontent.com/andysavegames/Kids-Fun-game/main/bundles"
OUT_DIR = ROOT / "bundles" / BUNDLE_FOLDER
IMG_DIR = OUT_DIR / "images"
ASSET_FILE = ROOT / "app" / "src" / "main" / "assets" / "jigsaw_bundle_1_recipes.json"
CATALOG_FILE = ROOT / "bundles" / "catalog.json"

W = 600
H = 600
INK = "#1E293B"


class SceneBuilder:
    def __init__(self):
        self.shapes = []

    def grad(self, x, y, w, h, c1, c2):
        self.shapes.append({
            "t": "grad", "x": round(x, 1), "y": round(y, 1),
            "w": round(w, 1), "h": round(h, 1), "c1": c1, "c2": c2
        })

    def oval(self, cx, cy, rx, ry, fill, sw=0, stroke=INK):
        d = {
            "t": "oval", "cx": round(cx, 1), "cy": round(cy, 1),
            "rx": round(rx, 1), "ry": round(ry, 1), "fill": fill, "sw": round(sw, 1)
        }
        if sw > 0 and stroke != INK:
            d["stroke"] = stroke
        elif sw > 0:
            d["stroke"] = INK
        self.shapes.append(d)

    def circle(self, cx, cy, r, fill, sw=0, stroke=INK):
        self.oval(cx, cy, r, r, fill, sw, stroke)

    def rrect(self, x, y, w, h, r, fill, sw=0, stroke=INK):
        d = {
            "t": "rrect", "x": round(x, 1), "y": round(y, 1),
            "w": round(w, 1), "h": round(h, 1), "r": round(r, 1),
            "fill": fill, "sw": round(sw, 1)
        }
        if sw > 0:
            d["stroke"] = stroke
        self.shapes.append(d)

    def poly(self, pts, fill, sw=0, stroke=INK):
        d = {
            "t": "poly",
            "pts": [[round(px, 1), round(py, 1)] for px, py in pts],
            "fill": fill, "sw": round(sw, 1)
        }
        if sw > 0:
            d["stroke"] = stroke
        self.shapes.append(d)

    def line(self, x1, y1, x2, y2, sw=4, stroke=INK):
        self.shapes.append({
            "t": "line", "x1": round(x1, 1), "y1": round(y1, 1),
            "x2": round(x2, 1), "y2": round(y2, 1),
            "sw": round(sw, 1), "stroke": stroke
        })

    def arc(self, cx, cy, rx, ry, sa, swp, sw=4, stroke=INK):
        self.shapes.append({
            "t": "arc", "cx": round(cx, 1), "cy": round(cy, 1),
            "rx": round(rx, 1), "ry": round(ry, 1),
            "sa": round(sa, 1), "swp": round(swp, 1),
            "sw": round(sw, 1), "stroke": stroke
        })

    # --- Reusable rich storybook helpers ---
    def cloud(self, cx, cy, scale=1.0, color="#FFFFFF"):
        s = scale
        self.oval(cx - 32 * s, cy + 4 * s, 26 * s, 18 * s, color)
        self.oval(cx + 30 * s, cy + 4 * s, 26 * s, 18 * s, color)
        self.oval(cx, cy - 8 * s, 34 * s, 24 * s, color)
        self.rrect(cx - 34 * s, cy + 2 * s, 68 * s, 20 * s, 10 * s, color)

    def sun(self, cx, cy, r=44, core="#FDE047", glow="#FEF08A", rays=True):
        self.circle(cx, cy, r * 1.32, glow)
        if rays:
            for i in range(12):
                ang = i * math.pi / 6
                x1 = cx + math.cos(ang) * (r * 1.15)
                y1 = cy + math.sin(ang) * (r * 1.15)
                x2 = cx + math.cos(ang) * (r * 1.52)
                y2 = cy + math.sin(ang) * (r * 1.52)
                self.line(x1, y1, x2, y2, sw=5, stroke=core)
        self.circle(cx, cy, r, core, sw=3, stroke="#F59E0B")

    def star(self, cx, cy, r=12, fill="#FDE047"):
        pts = []
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5
            rad = r if i % 2 == 0 else r * 0.44
            pts.append((cx + math.cos(ang) * rad, cy + math.sin(ang) * rad))
        self.poly(pts, fill)

    def stars_field(self, coords):
        for cx, cy, r in coords:
            if r >= 9:
                self.star(cx, cy, r, "#FEF08A")
            else:
                self.circle(cx, cy, r, "#FFFFFF")

    def cute_face(self, cx, cy, eye_dx=22, eye_r=8, mouth_y=16, blush="#FDA4AF", eye_color="#0F172A"):
        for side in (-1, 1):
            ex = cx + side * eye_dx
            self.circle(ex, cy, eye_r, eye_color)
            self.circle(ex - eye_r * 0.28, cy - eye_r * 0.3, eye_r * 0.32, "#FFFFFF")
            if blush:
                self.oval(ex + side * 6, cy + eye_r + 6, 9, 5, blush)
        self.arc(cx, cy + mouth_y - 6, 12, 9, 15, 150, sw=3.5, stroke="#0F172A")

    def pine_tree(self, cx, base_y, w=90, h=150, c1="#15803D", c2="#166534"):
        self.rrect(cx - w * 0.12, base_y - h * 0.22, w * 0.24, h * 0.25, 4, "#78350F", sw=2.5)
        self.poly([(cx, base_y - h), (cx - w * 0.42, base_y - h * 0.45), (cx + w * 0.42, base_y - h * 0.45)], c1, sw=2.5)
        self.poly([(cx, base_y - h * 0.72), (cx - w * 0.52, base_y - h * 0.18), (cx + w * 0.52, base_y - h * 0.18)], c2, sw=2.5)

    def palm_tree(self, base_x, base_y, lean=45, height=200):
        top_x = base_x + lean
        top_y = base_y - height
        self.poly([
            (base_x - 14, base_y), (base_x + 14, base_y),
            (top_x + 7, top_y), (top_x - 7, top_y)
        ], "#92400E", sw=3)
        for ang, length in [(-155, 78), (-120, 70), (-45, 72), (-15, 80), (18, 62), (162, 62)]:
            rad = math.radians(ang)
            ex = top_x + math.cos(rad) * length
            ey = top_y + math.sin(rad) * length
            mx = top_x + math.cos(rad - 0.35) * (length * 0.52)
            my = top_y + math.sin(rad - 0.35) * (length * 0.52)
            self.poly([(top_x, top_y), (mx, my), (ex, ey)], "#16A34A", sw=2.5)
        self.circle(top_x - 8, top_y + 10, 9, "#78350F", sw=2)
        self.circle(top_x + 8, top_y + 10, 9, "#78350F", sw=2)

    def flower(self, cx, cy, petal_color="#F472B6", center="#FACC15", r=9):
        for i in range(5):
            ang = i * 2 * math.pi / 5
            self.circle(cx + math.cos(ang) * r, cy + math.sin(ang) * r, r * 0.68, petal_color)
        self.circle(cx, cy, r * 0.58, center)

    def bubbles(self, items):
        for cx, cy, r in items:
            self.circle(cx, cy, r, "#E0F2FE", sw=2, stroke="#7DD3FC")
            self.circle(cx - r * 0.32, cy - r * 0.32, max(2, r * 0.25), "#FFFFFF")

    def castle_tower(self, x, y, w, h, wall="#F8FAFC", roof="#EC4899", flag="#FACC15"):
        self.rrect(x, y, w, h, 4, wall, sw=3)
        # Battlements
        bw = w / 3.0
        for i in range(3):
            if i % 2 == 0:
                self.rrect(x + i * bw, y - 14, bw, 16, 2, wall, sw=2.5)
        # Roof
        self.poly([(x - 8, y), (x + w / 2, y - w * 0.95), (x + w + 8, y)], roof, sw=3)
        # Flag
        fx = x + w / 2
        fy = y - w * 0.95
        self.line(fx, fy, fx, fy - 28, sw=3, stroke=INK)
        self.poly([(fx, fy - 28), (fx + 26, fy - 20), (fx, fy - 12)], flag, sw=2)
        # Window
        self.rrect(x + w * 0.34, y + h * 0.24, w * 0.32, w * 0.44, w * 0.16, "#38BDF8", sw=2.5)

    def frame_border(self):
        # Clean subtle white border so jigsaw edge pieces are clear
        self.line(6, 6, W - 6, 6, sw=10, stroke="#FFFFFF")
        self.line(6, H - 6, W - 6, H - 6, sw=10, stroke="#FFFFFF")
        self.line(6, 6, 6, H - 6, sw=10, stroke="#FFFFFF")
        self.line(W - 6, 6, W - 6, H - 6, sw=10, stroke="#FFFFFF")


# ============================================================================
# THEME 1: ANIMALS (j1_001 - j1_010)
# ============================================================================

def scene_savanna_lion(s: SceneBuilder):
    s.grad(0, 0, W, 390, "#FB923C", "#FEF08A")
    s.sun(130, 130, 52, "#FDE047", "#FED7AA")
    s.oval(140, 390, 260, 80, "#D97706")
    s.oval(470, 395, 250, 85, "#B45309")
    s.grad(0, 385, W, 215, "#F59E0B", "#CA8A04")
    # Acacia tree right
    s.poly([(485, 395), (505, 395), (512, 230), (492, 230)], "#78350F", sw=3)
    s.oval(500, 215, 95, 28, "#15803D", sw=3)
    s.oval(460, 230, 55, 18, "#16A34A", sw=2.5)
    # Lion body + tail
    s.arc(170, 405, 55, 45, 120, 150, sw=8, stroke="#D97706")
    s.oval(122, 378, 18, 13, "#92400E", sw=2.5)
    s.oval(285, 420, 96, 68, "#FBBF24", sw=3.5)
    for lx in (225, 268, 316, 354):
        s.rrect(lx - 16, 452, 32, 74, 14, "#F59E0B", sw=3)
        s.oval(lx, 524, 20, 11, "#FEF3C7", sw=2.5)
    # Fluffy Mane petals
    cx, cy = 285, 305
    for i in range(14):
        ang = i * 2 * math.pi / 14
        s.circle(cx + math.cos(ang) * 78, cy + math.sin(ang) * 78, 28, "#B45309", sw=2.5)
    s.circle(cx, cy, 74, "#D97706")
    # Ears & Face
    s.circle(cx - 52, cy - 52, 20, "#FBBF24", sw=3)
    s.circle(cx + 52, cy - 52, 20, "#FBBF24", sw=3)
    s.circle(cx, cy, 62, "#FCD34D", sw=3.5)
    s.oval(cx, cy + 20, 28, 20, "#FEF3C7")
    s.poly([(cx - 14, cy + 6), (cx + 14, cy + 6), (cx, cy + 20)], "#78350F", sw=2)
    s.cute_face(cx, cy - 10, eye_dx=22, eye_r=8, mouth_y=36)
    # Grass tufts
    for gx in (70, 150, 440, 535):
        s.poly([(gx - 14, 540), (gx - 4, 505), (gx + 4, 540)], "#65A30D")
        s.poly([(gx, 540), (gx + 10, 500), (gx + 18, 540)], "#4D7C0F")

def scene_bamboo_panda(s: SceneBuilder):
    s.grad(0, 0, W, 420, "#BAE6FD", "#ECFCCB")
    s.cloud(130, 95, 0.9)
    s.cloud(455, 80, 0.8)
    s.grad(0, 390, W, 210, "#86EFAC", "#4ADE80")
    # Bamboo stalks
    for bx, bw in [(65, 22), (118, 18), (475, 20), (528, 24)]:
        s.rrect(bx, 20, bw, 480, 6, "#22C55E", sw=3)
        for seg_y in range(80, 470, 75):
            s.line(bx, seg_y, bx + bw, seg_y, sw=3.5, stroke="#15803D")
            s.oval(bx + bw + 20, seg_y - 12, 24, 9, "#16A34A", sw=2)
            s.oval(bx - 18, seg_y + 12, 22, 8, "#4ADE80", sw=2)
    # Panda body
    s.oval(300, 430, 108, 92, "#FFFFFF", sw=4)
    s.oval(300, 370, 102, 38, "#1E293B")
    # Legs
    s.oval(222, 495, 42, 32, "#1E293B", sw=3)
    s.oval(378, 495, 42, 32, "#1E293B", sw=3)
    s.oval(222, 495, 18, 14, "#FDA4AF")
    s.oval(378, 495, 18, 14, "#FDA4AF")
    # Arms holding bamboo snack
    s.oval(215, 408, 34, 48, "#1E293B", sw=3)
    s.oval(385, 408, 34, 48, "#1E293B", sw=3)
    s.rrect(240, 412, 125, 18, 8, "#4ADE80", sw=3)
    # Head & ears
    s.circle(226, 206, 30, "#1E293B", sw=3)
    s.circle(374, 206, 30, "#1E293B", sw=3)
    s.oval(300, 278, 92, 80, "#FFFFFF", sw=4)
    s.oval(262, 272, 24, 30, "#1E293B")
    s.oval(338, 272, 24, 30, "#1E293B")
    s.circle(264, 268, 8, "#FFFFFF")
    s.circle(336, 268, 8, "#FFFFFF")
    s.circle(265, 268, 4, "#0F172A")
    s.circle(335, 268, 4, "#0F172A")
    s.oval(300, 296, 14, 10, "#1E293B")
    s.arc(300, 308, 16, 12, 15, 150, sw=3.5)
    s.oval(240, 304, 14, 8, "#FDA4AF")
    s.oval(360, 304, 14, 8, "#FDA4AF")
    for fx, fy, col in [(155, 535, "#F472B6"), (455, 540, "#FACC15")]:
        s.flower(fx, fy, col)

def scene_arctic_penguin(s: SceneBuilder):
    s.grad(0, 0, W, 380, "#1E3A8A", "#38BDF8")
    # Aurora ribbons
    s.arc(280, 165, 280, 90, 190, 160, sw=24, stroke="#34D399")
    s.arc(320, 140, 250, 75, 200, 140, sw=16, stroke="#A78BFA")
    s.stars_field([(85, 65, 9), (195, 52, 5), (420, 64, 10), (520, 95, 6)])
    # Icebergs & snow ground
    s.poly([(20, 390), (140, 210), (270, 390)], "#E0F2FE", sw=3)
    s.poly([(360, 390), (485, 240), (595, 390)], "#BAE6FD", sw=3)
    s.grad(0, 380, W, 220, "#F0F9FF", "#BAE6FD")
    # Igloo on right
    s.oval(465, 420, 92, 74, "#FFFFFF", sw=3.5)
    s.rrect(365, 420, 200, 95, 6, "#F0F9FF")
    s.oval(418, 420, 34, 42, "#0284C7", sw=3)
    s.line(375, 420, 555, 420, sw=3, stroke="#94A3B8")
    # Penguin left-center
    px, py = 235, 390
    s.oval(px - 42, py + 115, 30, 14, "#F97316", sw=3)
    s.oval(px + 42, py + 115, 30, 14, "#F97316", sw=3)
    s.oval(px - 88, py + 10, 26, 62, "#1E293B", sw=3)
    s.oval(px + 88, py + 10, 26, 62, "#1E293B", sw=3)
    s.oval(px, py, 86, 118, "#1E293B", sw=3.5)
    s.oval(px, py + 14, 58, 86, "#FFFFFF")
    s.circle(px, py - 95, 64, "#1E293B", sw=3.5)
    s.oval(px - 22, py - 96, 22, 26, "#FFFFFF")
    s.oval(px + 22, py - 96, 22, 26, "#FFFFFF")
    s.circle(px - 18, py - 98, 8, "#0F172A")
    s.circle(px + 18, py - 98, 8, "#0F172A")
    s.circle(px - 20, py - 101, 3, "#FFFFFF")
    s.circle(px + 16, py - 101, 3, "#FFFFFF")
    s.poly([(px - 18, py - 74), (px + 18, py - 74), (px, py - 52)], "#F97316", sw=2.5)
    # Cozy red scarf
    s.rrect(px - 56, py - 44, 112, 24, 12, "#EF4444", sw=3)
    s.rrect(px + 26, py - 30, 22, 64, 8, "#EF4444", sw=3)
    s.line(px - 45, py - 32, px + 45, py - 32, sw=4, stroke="#FDE047")

def scene_meadow_cow(s: SceneBuilder):
    s.grad(0, 0, W, 370, "#38BDF8", "#E0F2FE")
    s.sun(92, 92, 38)
    s.cloud(260, 88, 0.95)
    s.cloud(480, 108, 0.8)
    s.grad(0, 350, W, 250, "#4ADE80", "#16A34A")
    # Red Barn background right
    s.rrect(365, 230, 180, 138, 6, "#DC2626", sw=3.5)
    s.poly([(348, 232), (455, 148), (562, 232)], "#7F1D1D", sw=3.5)
    s.rrect(425, 290, 60, 78, 4, "#991B1B", sw=3)
    s.line(425, 290, 485, 368, sw=3, stroke="#FFFFFF")
    s.line(485, 290, 425, 368, sw=3, stroke="#FFFFFF")
    # Fence
    for fx in range(28, 355, 48):
        s.rrect(fx, 330, 12, 46, 3, "#FEF3C7", sw=2)
    s.rrect(20, 344, 340, 10, 3, "#FEF3C7", sw=2)
    # Cute Spotted Cow
    s.oval(245, 425, 105, 66, "#FFFFFF", sw=3.5)
    s.oval(220, 405, 34, 24, "#1E293B")
    s.oval(298, 435, 28, 20, "#1E293B")
    for lx in (176, 214, 276, 314):
        s.rrect(lx - 13, 468, 26, 68, 8, "#FFFFFF", sw=3)
        s.rrect(lx - 13, 518, 26, 18, 5, "#1E293B", sw=2.5)
    # Head
    hx, hy = 152, 338
    s.oval(hx - 48, hy - 34, 22, 11, "#FFFFFF", sw=3)
    s.oval(hx + 48, hy - 34, 22, 11, "#FFFFFF", sw=3)
    s.poly([(hx - 32, hy - 54), (hx - 20, hy - 78), (hx - 10, hy - 50)], "#FDE68A", sw=2.5)
    s.poly([(hx + 32, hy - 54), (hx + 20, hy - 78), (hx + 10, hy - 50)], "#FDE68A", sw=2.5)
    s.oval(hx, hy, 56, 52, "#FFFFFF", sw=3.5)
    s.oval(hx + 22, hy - 18, 22, 20, "#1E293B")
    s.oval(hx, hy + 26, 46, 26, "#FBCFE8", sw=3)
    s.circle(hx - 14, hy + 24, 5, "#9D174D")
    s.circle(hx + 14, hy + 24, 5, "#9D174D")
    s.cute_face(hx, hy - 6, eye_dx=20, eye_r=7, mouth_y=42, blush=None)
    for fx, fy, col in [(65, 535, "#FFFFFF"), (420, 525, "#FACC15"), (515, 495, "#F472B6")]:
        s.flower(fx, fy, col)

def scene_jungle_parrot(s: SceneBuilder):
    s.grad(0, 0, W, H, "#065F46", "#34D399")
    # Lush leaves framing
    for lx, ly, rx, ry, col in [
        (70, 90, 90, 42, "#15803D"), (520, 100, 95, 44, "#166534"),
        (90, 520, 110, 50, "#15803D"), (500, 525, 110, 52, "#166534"),
        (510, 290, 82, 34, "#22C55E")
    ]:
        s.oval(lx, ly, rx, ry, col, sw=3)
    # Branch
    s.poly([(30, 415), (570, 385), (570, 415), (30, 448)], "#78350F", sw=3.5)
    # Long tail feathers
    s.poly([(270, 420), (225, 565), (260, 565), (300, 425)], "#EF4444", sw=3)
    s.poly([(295, 420), (275, 575), (312, 575), (328, 422)], "#3B82F6", sw=3)
    s.poly([(320, 418), (332, 558), (362, 558), (344, 415)], "#FACC15", sw=3)
    # Parrot body
    s.oval(300, 315, 76, 112, "#EF4444", sw=3.5)
    s.oval(338, 326, 48, 86, "#FACC15", sw=3)
    s.oval(352, 348, 36, 72, "#2563EB", sw=3)
    # Head & crest
    s.oval(274, 146, 18, 28, "#EF4444", sw=2.5)
    s.oval(298, 138, 18, 30, "#FACC15", sw=2.5)
    s.circle(286, 206, 56, "#EF4444", sw=3.5)
    s.oval(266, 208, 34, 28, "#FFFFFF", sw=2)
    s.circle(262, 204, 9, "#0F172A")
    s.circle(259, 201, 3, "#FFFFFF")
    # Curved beak
    s.poly([(235, 198), (195, 224), (218, 250), (242, 228)], "#FDE047", sw=3)
    s.poly([(234, 226), (214, 246), (240, 244)], "#F59E0B", sw=2.5)
    # Tropical flowers
    s.flower(110, 465, "#EC4899", "#FDE047", 18)
    s.flower(495, 455, "#F97316", "#FEF08A", 18)
    s.flower(465, 155, "#F43F5E", "#FDE047", 15)

def scene_autumn_fox(s: SceneBuilder):
    s.grad(0, 0, W, 385, "#FDE68A", "#FDBA74")
    s.sun(475, 112, 42, "#FEF08A", "#FED7AA")
    # Autumn trees
    for tx, col in [(90, "#EA580C"), (210, "#DC2626"), (510, "#D97706")]:
        s.rrect(tx - 14, 220, 28, 185, 6, "#78350F", sw=3)
        s.circle(tx, 195, 68, col, sw=3)
        s.circle(tx - 38, 222, 44, "#F59E0B", sw=2.5)
    s.grad(0, 375, W, 225, "#D97706", "#92400E")
    # Fallen log
    s.rrect(365, 445, 190, 56, 26, "#78350F", sw=3.5)
    s.oval(376, 473, 18, 28, "#D6D3D1", sw=3)
    # Fox fluffy tail
    s.oval(372, 435, 86, 44, "#EA580C", sw=3.5)
    s.poly([(430, 405), (475, 435), (430, 465)], "#FFFFFF", sw=3)
    # Fox body
    s.oval(258, 432, 74, 82, "#F97316", sw=3.5)
    s.oval(258, 448, 44, 62, "#FFFFFF")
    s.rrect(218, 488, 26, 44, 10, "#1E293B", sw=2.5)
    s.rrect(274, 488, 26, 44, 10, "#1E293B", sw=2.5)
    # Fox Head
    fx, fy = 258, 308
    s.poly([(fx - 64, fy - 24), (fx - 54, fy - 102), (fx - 14, fy - 52)], "#F97316", sw=3.5)
    s.poly([(fx + 64, fy - 24), (fx + 54, fy - 102), (fx + 14, fy - 52)], "#F97316", sw=3.5)
    s.poly([(fx - 54, fy - 34), (fx - 48, fy - 80), (fx - 24, fy - 48)], "#1E293B")
    s.poly([(fx + 54, fy - 34), (fx + 48, fy - 80), (fx + 24, fy - 48)], "#1E293B")
    s.oval(fx, fy, 74, 56, "#F97316", sw=3.5)
    s.poly([(fx - 72, fy + 8), (fx, fy + 56), (fx + 72, fy + 8), (fx, fy + 22)], "#FFFFFF", sw=2.5)
    s.circle(fx, fy + 48, 10, "#0F172A")
    s.cute_face(fx, fy - 2, eye_dx=26, eye_r=8, mouth_y=30)
    # Falling leaves
    for lx, ly, col in [(155, 160, "#EF4444"), (355, 140, "#F59E0B"), (410, 255, "#EA580C"), (115, 485, "#FACC15")]:
        s.oval(lx, ly, 16, 8, col, sw=2)

def scene_safari_giraffe(s: SceneBuilder):
    s.grad(0, 0, W, 390, "#FDE68A", "#FED7AA")
    s.sun(485, 105, 46, "#FACC15", "#FEF08A")
    s.cloud(145, 95, 0.85, "#FFFBEB")
    s.grad(0, 380, W, 220, "#EAB308", "#CA8A04")
    # Oasis pond & palm
    s.oval(465, 488, 125, 44, "#38BDF8", sw=3, stroke="#0284C7")
    s.palm_tree(505, 435, lean=-38, height=220)
    # Giraffe
    s.oval(225, 412, 86, 52, "#FACC15", sw=3.5)
    for lx in (165, 198, 252, 285):
        s.rrect(lx - 10, 442, 20, 102, 7, "#FACC15", sw=3)
        s.rrect(lx - 10, 530, 20, 14, 4, "#78350F", sw=2)
    # Long neck
    s.poly([(245, 388), (288, 398), (336, 178), (298, 170)], "#FACC15", sw=3.5)
    # Spots
    for sx, sy, sr in [(198, 408, 15), (242, 422, 16), (275, 345, 12), (292, 295, 11), (308, 245, 11)]:
        s.circle(sx, sy, sr, "#B45309")
    # Head & ossicones
    hx, hy = 332, 165
    s.line(hx - 14, hy - 34, hx - 18, hy - 66, sw=6, stroke="#B45309")
    s.line(hx + 14, hy - 34, hx + 18, hy - 66, sw=6, stroke="#B45309")
    s.circle(hx - 18, hy - 68, 9, "#78350F")
    s.circle(hx + 18, hy - 68, 9, "#78350F")
    s.oval(hx - 40, hy - 22, 18, 9, "#FACC15", sw=2.5)
    s.oval(hx + 40, hy - 22, 18, 9, "#FACC15", sw=2.5)
    s.oval(hx, hy, 44, 36, "#FACC15", sw=3.5)
    s.oval(hx + 22, hy + 16, 26, 20, "#FEF3C7", sw=2.5)
    s.cute_face(hx + 4, hy - 6, eye_dx=16, eye_r=6, mouth_y=26)

def scene_pond_frog(s: SceneBuilder):
    s.grad(0, 0, W, 250, "#93C5FD", "#E0F2FE")
    s.sun(105, 86, 36)
    s.cloud(430, 82, 0.9)
    s.grad(0, 240, W, 360, "#38BDF8", "#0284C7")
    # Reeds
    for rx in (52, 84, 515, 548):
        s.line(rx, 310, rx, 130, sw=6, stroke="#15803D")
        s.rrect(rx - 7, 145, 14, 42, 7, "#78350F", sw=2)
    # Big lily pads
    s.oval(300, 442, 180, 74, "#22C55E", sw=3.5)
    s.poly([(300, 442), (465, 420), (475, 455)], "#0284C7")
    s.oval(115, 365, 68, 28, "#4ADE80", sw=3)
    s.oval(495, 365, 68, 28, "#4ADE80", sw=3)
    s.flower(115, 352, "#F472B6", "#FDE047", 15)
    s.flower(495, 352, "#FB7185", "#FDE047", 15)
    # Cute Frog
    s.oval(300, 385, 88, 66, "#4ADE80", sw=3.5)
    s.oval(300, 400, 56, 42, "#DCFCE7")
    s.oval(222, 428, 36, 20, "#22C55E", sw=3)
    s.oval(378, 428, 36, 20, "#22C55E", sw=3)
    s.oval(300, 295, 84, 56, "#4ADE80", sw=3.5)
    # Big frog eyes
    for side in (-1, 1):
        s.circle(300 + side * 46, 245, 30, "#4ADE80", sw=3.5)
        s.circle(300 + side * 46, 245, 20, "#FFFFFF", sw=2.5)
        s.circle(300 + side * 46, 245, 10, "#0F172A")
        s.circle(300 + side * 46 - 4, 241, 4, "#FFFFFF")
    # Tiny golden crown
    s.poly([(276, 242), (282, 212), (294, 228), (300, 206), (306, 228), (318, 212), (324, 242)], "#FACC15", sw=2.5)
    s.arc(300, 302, 42, 22, 15, 150, sw=4)
    s.oval(246, 310, 14, 8, "#FDA4AF")
    s.oval(354, 310, 14, 8, "#FDA4AF")
    # Dragonfly top right
    s.oval(435, 192, 28, 8, "#38BDF8", sw=2)
    s.oval(435, 180, 18, 7, "#BAE6FD", sw=2)
    s.rrect(418, 188, 44, 8, 4, "#6366F1", sw=2)

def scene_moonlight_owl(s: SceneBuilder):
    s.grad(0, 0, W, H, "#0F172A", "#312E81")
    s.stars_field([(85, 80, 11), (190, 58, 6), (330, 75, 10), (495, 72, 12), (535, 155, 6), (95, 210, 7)])
    # Crescent Moon
    s.circle(475, 130, 52, "#FEF08A")
    s.circle(495, 118, 46, "#1E1B4B")
    # Branch & leaves
    s.poly([(15, 442), (585, 422), (585, 456), (15, 480)], "#78350F", sw=3.5)
    for lx, ly in [(85, 412), (132, 478), (475, 398), (528, 468)]:
        s.oval(lx, ly, 34, 16, "#15803D", sw=2.5)
    # Owl
    ox, oy = 300, 315
    s.oval(ox - 78, oy + 20, 32, 74, "#92400E", sw=3.5)
    s.oval(ox + 78, oy + 20, 32, 74, "#92400E", sw=3.5)
    s.oval(ox, oy + 12, 88, 118, "#B45309", sw=3.5)
    s.oval(ox, oy + 40, 62, 74, "#FEF3C7")
    for fy in (325, 355, 385):
        for fx in (ox - 24, ox, ox + 24):
            s.arc(fx, fy, 10, 7, 15, 150, sw=3, stroke="#B45309")
    # Ear tufts
    s.poly([(ox - 68, oy - 74), (ox - 54, oy - 134), (ox - 20, oy - 96)], "#92400E", sw=3)
    s.poly([(ox + 68, oy - 74), (ox + 54, oy - 134), (ox + 20, oy - 96)], "#92400E", sw=3)
    # Big Golden Eyes
    for side in (-1, 1):
        s.circle(ox + side * 34, oy - 48, 34, "#FEF3C7", sw=3)
        s.circle(ox + side * 34, oy - 48, 22, "#FACC15", sw=2.5)
        s.circle(ox + side * 34, oy - 48, 11, "#0F172A")
        s.circle(ox + side * 34 - 4, oy - 52, 4, "#FFFFFF")
    s.poly([(ox - 14, oy - 22), (ox + 14, oy - 22), (ox, oy + 4)], "#F97316", sw=2.5)
    # Claws on branch
    for fx in (ox - 28, ox + 28):
        s.oval(fx, 434, 18, 10, "#F97316", sw=2.5)

def scene_splash_elephant(s: SceneBuilder):
    s.grad(0, 0, W, 360, "#7DD3FC", "#E0F2FE")
    s.sun(490, 92, 40)
    s.cloud(140, 82, 0.9)
    # Waterfall & bushes
    s.rrect(390, 175, 195, 220, 22, "#64748B", sw=3)
    s.grad(435, 185, 95, 210, "#38BDF8", "#E0F2FE")
    s.grad(0, 360, W, 240, "#0EA5E9", "#0284C7")
    s.oval(140, 385, 220, 54, "#4ADE80", sw=3)
    # Elephant body
    s.oval(248, 372, 106, 82, "#94A3B8", sw=3.5)
    for lx in (176, 222, 276, 316):
        s.rrect(lx - 18, 424, 36, 82, 12, "#94A3B8", sw=3)
        s.oval(lx, 502, 20, 10, "#CBD5E1", sw=2)
    # Big floppy ear
    s.oval(238, 294, 52, 68, "#94A3B8", sw=3.5)
    s.oval(238, 298, 34, 48, "#FBCFE8")
    # Head & curved trunk spraying water
    s.circle(312, 286, 62, "#94A3B8", sw=3.5)
    s.arc(380, 275, 48, 56, 340, 140, sw=24, stroke="#94A3B8")
    s.circle(328, 274, 8, "#0F172A")
    s.circle(325, 271, 3, "#FFFFFF")
    s.oval(346, 294, 12, 7, "#FDA4AF")
    # Water spray fountain
    s.arc(405, 195, 58, 46, 190, 160, sw=7, stroke="#38BDF8")
    s.arc(415, 208, 34, 32, 195, 150, sw=6, stroke="#E0F2FE")
    s.bubbles([(372, 158, 9), (425, 148, 11), (455, 178, 8)])


# ============================================================================
# THEME 2: SPACE (j1_011 - j1_020)
# ============================================================================

def scene_saturn_explorer(s: SceneBuilder):
    s.grad(0, 0, W, H, "#0F172A", "#4C1D95")
    s.stars_field([(70, 75, 11), (185, 55, 6), (480, 68, 12), (535, 210, 6), (85, 485, 10), (495, 515, 11), (265, 535, 6)])
    # Back ring
    s.arc(300, 305, 230, 64, 180, 180, sw=26, stroke="#FDE047")
    # Saturn planet
    s.circle(300, 305, 128, "#F97316", sw=4)
    s.oval(300, 265, 120, 22, "#FDBA74")
    s.oval(300, 338, 118, 24, "#EA580C")
    # Front ring
    s.arc(300, 305, 230, 64, 0, 180, sw=26, stroke="#FACC15")
    s.arc(300, 305, 205, 54, 0, 180, sw=10, stroke="#FEF08A")
    # Cute probe satellite top-left
    s.rrect(95, 132, 46, 46, 10, "#E2E8F0", sw=3)
    s.rrect(36, 142, 56, 26, 4, "#38BDF8", sw=2.5)
    s.rrect(144, 142, 56, 26, 4, "#38BDF8", sw=2.5)
    s.circle(118, 155, 11, "#EF4444", sw=2)
    # Shooting star bottom-right
    s.line(395, 485, 485, 440, sw=6, stroke="#38BDF8")
    s.star(495, 435, 18, "#FEF08A")

def scene_lunar_astronaut(s: SceneBuilder):
    s.grad(0, 0, W, 420, "#020617", "#1E1B4B")
    s.stars_field([(72, 72, 10), (195, 110, 6), (310, 62, 11), (515, 180, 7), (110, 245, 5)])
    # Earth rising top right
    s.circle(475, 125, 68, "#0EA5E9", sw=3, stroke="#7DD3FC")
    s.oval(455, 112, 26, 18, "#22C55E")
    s.oval(496, 142, 22, 16, "#22C55E")
    s.oval(482, 94, 24, 9, "#FFFFFF")
    # Cratered Moon surface
    s.oval(300, 560, 420, 190, "#CBD5E1", sw=4, stroke="#94A3B8")
    for cx, cy, rx, ry in [(110, 480, 42, 18), (475, 495, 52, 22), (335, 535, 36, 14)]:
        s.oval(cx, cy, rx, ry, "#94A3B8", sw=2)
    # Flag on right
    s.line(425, 452, 425, 295, sw=6, stroke="#E2E8F0")
    s.rrect(425, 295, 96, 56, 6, "#F97316", sw=3)
    s.star(472, 323, 18, "#FEF08A")
    # Astronaut
    ax, ay = 235, 355
    s.rrect(ax - 58, ay - 35, 116, 95, 20, "#94A3B8", sw=3)
    s.rrect(ax - 44, ay - 26, 88, 96, 24, "#FFFFFF", sw=3.5)
    s.rrect(ax - 22, ay - 4, 44, 34, 8, "#38BDF8", sw=2.5)
    s.rrect(ax - 38, ay + 64, 30, 58, 12, "#FFFFFF", sw=3)
    s.rrect(ax + 8, ay + 64, 30, 58, 12, "#FFFFFF", sw=3)
    s.oval(ax - 23, ay + 122, 22, 11, "#EF4444", sw=2.5)
    s.oval(ax + 23, ay + 122, 22, 11, "#EF4444", sw=2.5)
    s.rrect(ax - 76, ay - 16, 36, 24, 12, "#FFFFFF", sw=3)
    s.rrect(ax + 40, ay - 22, 44, 24, 12, "#FFFFFF", sw=3)
    s.circle(ax, ay - 76, 54, "#FFFFFF", sw=3.5)
    s.oval(ax, ay - 74, 38, 30, "#1E293B", sw=3)
    s.oval(ax - 12, ay - 84, 10, 6, "#7DD3FC")

def scene_mars_rover(s: SceneBuilder):
    s.grad(0, 0, W, 360, "#7C2D12", "#FB923C")
    s.circle(485, 108, 36, "#FEF08A")
    s.circle(135, 92, 18, "#FDBA74")
    # Red Mesas
    s.poly([(0, 370), (85, 235), (210, 235), (295, 370)], "#B45309", sw=3)
    s.poly([(355, 370), (435, 250), (545, 250), (600, 370)], "#9A3412", sw=3)
    s.grad(0, 360, W, 240, "#EA580C", "#9A3412")
    # Rocks
    s.oval(88, 515, 36, 20, "#7C2D12", sw=2.5)
    s.oval(515, 505, 44, 22, "#7C2D12", sw=2.5)
    # Mars Rover
    s.rrect(175, 342, 215, 76, 16, "#F8FAFC", sw=3.5)
    s.rrect(195, 358, 175, 24, 6, "#FACC15", sw=2.5)
    # Solar wings
    s.poly([(115, 326), (225, 342), (215, 362), (105, 346)], "#1D4ED8", sw=3)
    # Camera mast
    s.rrect(318, 232, 18, 114, 6, "#CBD5E1", sw=3)
    s.rrect(288, 202, 78, 42, 10, "#FFFFFF", sw=3.5)
    s.circle(344, 223, 14, "#38BDF8", sw=3)
    s.circle(344, 223, 6, "#0F172A")
    # 3 big rover wheels
    for wx in (198, 282, 366):
        s.line(wx, 418, wx, 466, sw=8, stroke="#475569")
        s.circle(wx, 474, 34, "#1E293B", sw=3.5)
        s.circle(wx, 474, 16, "#F97316", sw=2.5)

def scene_alien_ufo(s: SceneBuilder):
    s.grad(0, 0, W, 430, "#0F172A", "#0D9488")
    s.stars_field([(82, 74, 10), (495, 82, 11), (535, 195, 6), (112, 195, 6)])
    s.oval(160, 480, 260, 120, "#15803D", sw=3)
    s.oval(465, 495, 250, 120, "#16A34A", sw=3)
    # Glowing tractor beam
    s.poly([(245, 310), (355, 310), (435, 540), (165, 540)], "#99F6E4")
    # Glass Dome & cute Alien inside
    s.oval(300, 218, 86, 72, "#BAE6FD", sw=3.5, stroke="#38BDF8")
    # Alien
    s.line(276, 178, 264, 152, sw=4, stroke="#22C55E")
    s.line(324, 178, 336, 152, sw=4, stroke="#22C55E")
    s.circle(264, 150, 8, "#86EFAC", sw=2)
    s.circle(336, 150, 8, "#86EFAC", sw=2)
    s.oval(300, 214, 46, 38, "#4ADE80", sw=3)
    s.cute_face(300, 208, eye_dx=18, eye_r=8, mouth_y=18)
    # UFO Metallic Saucer
    s.oval(300, 278, 178, 52, "#94A3B8", sw=4)
    s.oval(300, 262, 146, 30, "#E2E8F0", sw=3)
    for lx, col in [(178, "#EF4444"), (238, "#FACC15"), (300, "#38BDF8"), (362, "#FACC15"), (422, "#EF4444")]:
        s.circle(lx, 282, 14, col, sw=2.5)
    # Cute waving cow/flower below
    s.flower(245, 500, "#F472B6", "#FEF08A", 14)
    s.flower(355, 512, "#FACC15", "#F97316", 14)

def scene_solar_system(s: SceneBuilder):
    s.grad(0, 0, W, H, "#020617", "#1E1B4B")
    s.stars_field([(240, 72, 10), (420, 62, 11), (535, 115, 7), (310, 530, 10), (520, 495, 11), (190, 495, 6)])
    # Orbit arcs
    for r in (160, 225, 295, 375, 465):
        s.arc(40, 300, r, r * 0.72, -75, 150, sw=2.5, stroke="#475569")
    # Blazing Sun on left
    s.circle(25, 300, 118, "#F97316")
    s.circle(25, 300, 96, "#FACC15")
    # Planets along arc
    s.circle(185, 252, 22, "#94A3B8", sw=2.5)  # Mercury
    s.circle(245, 365, 30, "#FDBA74", sw=3)    # Venus
    # Earth
    s.circle(315, 212, 36, "#0EA5E9", sw=3)
    s.oval(306, 206, 14, 11, "#22C55E")
    s.oval(328, 222, 12, 9, "#22C55E")
    # Mars
    s.circle(375, 385, 28, "#EF4444", sw=3)
    # Jupiter
    s.circle(455, 245, 56, "#FB923C", sw=3.5)
    s.oval(455, 232, 52, 10, "#FED7AA")
    s.oval(455, 260, 50, 10, "#C2410C")
    # Ringed Saturn bottom right
    s.arc(495, 428, 76, 22, 180, 180, sw=10, stroke="#FDE047")
    s.circle(495, 428, 38, "#EAB308", sw=3)
    s.arc(495, 428, 76, 22, 0, 180, sw=10, stroke="#FACC15")

def scene_space_station(s: SceneBuilder):
    s.grad(0, 0, W, H, "#020617", "#0F172A")
    s.stars_field([(72, 65, 10), (210, 52, 6), (485, 65, 11), (540, 175, 6), (88, 250, 7)])
    # Curved glowing Earth bottom
    s.circle(300, 740, 390, "#0284C7", sw=12, stroke="#7DD3FC")
    s.oval(170, 470, 110, 52, "#22C55E")
    s.oval(435, 495, 120, 56, "#16A34A")
    s.cloud(260, 445, 0.9, "#F8FAFC")
    s.cloud(485, 455, 0.75, "#F8FAFC")
    # Central truss
    s.rrect(85, 238, 430, 18, 6, "#94A3B8", sw=3)
    # Solar panels (4 big blue arrays)
    for sx in (95, 165, 380, 450):
        s.rrect(sx, 118, 52, 116, 4, "#2563EB", sw=3)
        s.rrect(sx, 262, 52, 116, 4, "#2563EB", sw=3)
        for gy in (148, 178, 206, 292, 322, 350):
            s.line(sx, gy, sx + 52, gy, sw=2, stroke="#93C5FD")
    # Pressurized white modules center
    s.rrect(256, 175, 88, 146, 24, "#F8FAFC", sw=3.5)
    s.rrect(232, 224, 136, 46, 16, "#E2E8F0", sw=3)
    s.circle(300, 247, 16, "#38BDF8", sw=3)
    s.circle(300, 198, 11, "#FACC15", sw=2.5)

def scene_comet_galaxy(s: SceneBuilder):
    s.grad(0, 0, W, H, "#1E1B4B", "#581C87")
    # Nebula clouds
    s.oval(190, 210, 165, 95, "#7C3AED")
    s.oval(425, 395, 175, 105, "#DB2777")
    s.oval(310, 305, 135, 78, "#2563EB")
    s.stars_field([
        (75, 88, 12), (245, 68, 7), (475, 78, 11), (535, 225, 8),
        (95, 465, 11), (265, 520, 7), (485, 510, 12), (145, 315, 6)
    ])
    # Blazing Comet streaking diagonally
    s.poly([(145, 425), (520, 108), (545, 148), (195, 455)], "#38BDF8")
    s.poly([(155, 428), (475, 152), (495, 178), (185, 448)], "#FEF08A")
    s.circle(168, 438, 52, "#BAE6FD", sw=4, stroke="#38BDF8")
    s.circle(168, 438, 34, "#FFFFFF")
    s.circle(156, 426, 9, "#7DD3FC")
    s.circle(184, 448, 7, "#93C5FD")
    # Little crescent planet top-left
    s.circle(122, 148, 34, "#F472B6", sw=3)

def scene_moon_base(s: SceneBuilder):
    s.grad(0, 0, W, 395, "#0F172A", "#1E3A8A")
    s.stars_field([(80, 70, 10), (220, 58, 6), (480, 65, 11), (535, 155, 6)])
    s.circle(105, 135, 44, "#38BDF8", sw=2.5)
    s.oval(98, 128, 18, 12, "#22C55E")
    s.grad(0, 385, W, 215, "#CBD5E1", "#94A3B8")
    # Communication tower left
    s.rrect(88, 255, 24, 150, 6, "#E2E8F0", sw=3)
    s.arc(100, 242, 42, 24, 180, 180, sw=6, stroke="#F97316")
    s.circle(100, 222, 10, "#EF4444")
    # Giant Glass Bio-Dome center
    s.oval(325, 395, 165, 145, "#BAE6FD", sw=4, stroke="#38BDF8")
    s.rrect(155, 395, 340, 160, 8, "#CBD5E1")
    s.rrect(168, 386, 314, 24, 10, "#475569", sw=3)
    # Trees & tiny house inside dome
    s.pine_tree(255, 386, 62, 102)
    s.pine_tree(398, 386, 56, 92, "#22C55E", "#15803D")
    s.rrect(300, 336, 52, 50, 6, "#F8FAFC", sw=2.5)
    s.poly([(292, 336), (326, 305), (360, 336)], "#EF4444", sw=2.5)
    # Landing pad foreground
    s.oval(300, 498, 118, 32, "#64748B", sw=3.5)
    s.oval(300, 498, 72, 18, "#FACC15", sw=3)

def scene_space_dog_rocket(s: SceneBuilder):
    s.grad(0, 0, W, H, "#0F172A", "#1D4ED8")
    s.stars_field([(80, 80, 11), (510, 75, 12), (95, 455, 10), (505, 475, 11), (485, 245, 7)])
    s.circle(105, 210, 34, "#F59E0B", sw=3)
    # Rocket exhaust flame
    s.poly([(256, 435), (344, 435), (300, 562)], "#F97316", sw=3)
    s.poly([(274, 435), (326, 435), (300, 522)], "#FEF08A")
    # Fins
    s.poly([(215, 345), (155, 445), (235, 425)], "#EF4444", sw=3.5)
    s.poly([(385, 345), (445, 445), (365, 425)], "#EF4444", sw=3.5)
    # Rocket body
    s.oval(300, 265, 92, 195, "#F8FAFC", sw=4)
    # Nose cone
    s.poly([(236, 148), (300, 52), (364, 148)], "#EF4444", sw=3.5)
    s.rrect(225, 412, 150, 28, 10, "#475569", sw=3)
    # Porthole with cute Space Puppy!
    s.circle(300, 265, 62, "#38BDF8", sw=8, stroke="#94A3B8")
    s.oval(266, 258, 16, 28, "#92400E", sw=2.5)
    s.oval(334, 258, 16, 28, "#92400E", sw=2.5)
    s.circle(300, 266, 36, "#FDE68A", sw=3)
    s.oval(300, 276, 12, 8, "#0F172A")
    s.cute_face(300, 256, eye_dx=14, eye_r=6, mouth_y=26)

def scene_observatory_moons(s: SceneBuilder):
    s.grad(0, 0, W, 420, "#312E81", "#C084FC")
    s.stars_field([(72, 68, 10), (225, 58, 8), (355, 86, 6), (520, 72, 11)])
    # Twin Moons
    s.circle(155, 138, 52, "#FEF08A", sw=3, stroke="#FACC15")
    s.circle(445, 165, 36, "#BAE6FD", sw=3, stroke="#38BDF8")
    # Mountain Ridge
    s.poly([(0, 445), (145, 295), (305, 445)], "#4338CA", sw=3)
    s.poly([(245, 455), (430, 275), (600, 445)], "#3730A3", sw=3)
    s.oval(300, 560, 420, 175, "#1E1B4B", sw=3.5)
    # Observatory Dome center
    s.rrect(202, 355, 196, 125, 10, "#F8FAFC", sw=3.5)
    s.oval(300, 355, 98, 92, "#E2E8F0", sw=3.5)
    s.rrect(200, 355, 200, 125, 6, "#F8FAFC", sw=3.5)
    # Telescope sticking out
    s.poly([(315, 315), (402, 232), (424, 254), (336, 336)], "#64748B", sw=3)
    s.rrect(275, 412, 50, 68, 22, "#F59E0B", sw=3)
    s.pine_tree(92, 495, 72, 120, "#1E3A8A", "#172554")
    s.pine_tree(512, 495, 72, 120, "#1E3A8A", "#172554")


# ============================================================================
# THEME 3: OCEAN (j1_021 - j1_030)
# ============================================================================

def scene_coral_clownfish(s: SceneBuilder):
    s.grad(0, 0, W, 460, "#38BDF8", "#0369A1")
    s.grad(0, 450, W, 150, "#FDE68A", "#F59E0B")
    # Coral branches
    for cx, cy, col in [(92, 435, "#EC4899"), (140, 460, "#F43F5E"), (492, 435, "#A855F7"), (532, 465, "#EC4899")]:
        s.rrect(cx - 16, cy - 85, 32, 105, 16, col, sw=3)
        s.circle(cx - 20, cy - 55, 22, col, sw=2.5)
        s.circle(cx + 22, cy - 42, 20, col, sw=2.5)
    # Big Clownfish
    s.poly([(145, 285), (92, 218), (92, 352)], "#F97316", sw=3.5)
    s.oval(295, 285, 148, 88, "#F97316", sw=4)
    # White stripes
    s.rrect(218, 206, 32, 158, 12, "#FFFFFF", sw=3)
    s.rrect(318, 204, 34, 162, 12, "#FFFFFF", sw=3)
    # Top & bottom fins
    s.oval(285, 190, 56, 22, "#FB923C", sw=3)
    s.oval(275, 380, 44, 18, "#FB923C", sw=3)
    # Eye & smile
    s.circle(395, 268, 16, "#FFFFFF", sw=2.5)
    s.circle(398, 268, 9, "#0F172A")
    s.circle(395, 264, 3, "#FFFFFF")
    s.arc(412, 302, 20, 14, 25, 140, sw=3.5)
    s.bubbles([(458, 210, 12), (482, 156, 16), (442, 108, 10), (195, 130, 11)])

def scene_blue_whale(s: SceneBuilder):
    s.grad(0, 0, W, H, "#0EA5E9", "#1E3A8A")
    # Sunbeams
    s.poly([(80, 0), (165, 0), (265, 360), (125, 360)], "#38BDF8")
    s.poly([(360, 0), (445, 0), (545, 360), (405, 360)], "#38BDF8")
    # Whale tail
    s.poly([(445, 315), (555, 245), (535, 325), (562, 395), (445, 345)], "#2563EB", sw=3.5)
    # Giant Whale body
    s.oval(275, 325, 198, 118, "#2563EB", sw=4)
    s.oval(255, 392, 162, 50, "#BAE6FD", sw=3)
    for gx in range(135, 355, 28):
        s.line(gx, 365, gx, 430, sw=2.5, stroke="#0284C7")
    s.oval(285, 412, 54, 24, "#1D4ED8", sw=3)
    # Eye & happy smile
    s.circle(155, 308, 14, "#FFFFFF", sw=2.5)
    s.circle(152, 308, 8, "#0F172A")
    s.arc(140, 348, 42, 20, 10, 140, sw=4)
    # Tiny yellow pilot fish
    s.poly([(455, 152), (482, 136), (482, 168)], "#FACC15", sw=2)
    s.oval(425, 152, 32, 18, "#FACC15", sw=2.5)
    s.circle(408, 148, 5, "#0F172A")
    s.bubbles([(110, 190, 12), (145, 132, 16), (265, 120, 10)])

def scene_treasure_chest(s: SceneBuilder):
    s.grad(0, 0, W, 430, "#0284C7", "#0F766E")
    s.grad(0, 420, W, 180, "#FDE68A", "#D97706")
    # Kelp
    for kx in (65, 525):
        s.rrect(kx, 185, 22, 260, 11, "#16A34A", sw=3)
    # Open Chest lid
    s.rrect(145, 215, 290, 92, 28, "#92400E", sw=4)
    s.rrect(168, 228, 244, 66, 16, "#78350F")
    # Overflowing Gold Coins & Gems
    for gx, gy in [(215, 315), (255, 296), (295, 288), (335, 298), (375, 315), (240, 325), (345, 325)]:
        s.circle(gx, gy, 24, "#FACC15", sw=2.5, stroke="#B45309")
    s.poly([(295, 262), (322, 294), (295, 322), (268, 294)], "#EF4444", sw=3)
    s.poly([(228, 288), (246, 308), (228, 326), (210, 308)], "#38BDF8", sw=2.5)
    # Chest base
    s.rrect(145, 315, 290, 156, 12, "#B45309", sw=4)
    s.rrect(145, 315, 290, 26, 6, "#F59E0B", sw=3)
    s.rrect(272, 312, 36, 52, 8, "#FDE047", sw=3)
    # Curious red crab foreground right
    s.oval(482, 495, 42, 26, "#EF4444", sw=3)
    s.circle(464, 464, 10, "#FFFFFF", sw=2)
    s.circle(500, 464, 10, "#FFFFFF", sw=2)
    s.circle(464, 464, 5, "#0F172A")
    s.circle(500, 464, 5, "#0F172A")
    s.bubbles([(210, 145, 13), (385, 130, 15), (305, 92, 10)])

def scene_purple_octopus(s: SceneBuilder):
    s.grad(0, 0, W, 460, "#22D3EE", "#0284C7")
    s.grad(0, 455, W, 145, "#FDE68A", "#F59E0B")
    # Tentacles radiating
    for tx, ty in [(135, 395), (175, 468), (242, 495), (358, 495), (425, 468), (465, 395)]:
        s.line(300, 330, tx, ty, sw=30, stroke="#9333EA")
        s.circle(tx, ty, 18, "#A855F7", sw=3)
    # Octopus Head
    s.oval(300, 255, 106, 98, "#A855F7", sw=4)
    s.oval(255, 202, 24, 14, "#D8B4FE")
    s.cute_face(300, 262, eye_dx=34, eye_r=12, mouth_y=28)
    # Starfish & seashells held
    s.star(132, 352, 28, "#F97316")
    s.star(468, 352, 28, "#FACC15")
    s.bubbles([(130, 128, 12), (468, 122, 14), (495, 185, 9)])

def scene_sea_turtle(s: SceneBuilder):
    s.grad(0, 0, W, H, "#2DD4BF", "#0369A1")
    s.grad(0, 470, W, 130, "#FDE68A", "#F59E0B")
    # Pink anemones bottom
    for ax in (95, 495):
        s.oval(ax, 478, 56, 32, "#F472B6", sw=3)
        for dx in (-26, 0, 26):
            s.circle(ax + dx, 452, 14, "#FB7185", sw=2)
    # Flippers
    s.oval(215, 215, 34, 72, "#22C55E", sw=3.5)
    s.oval(235, 388, 38, 66, "#22C55E", sw=3.5)
    s.oval(418, 252, 26, 48, "#16A34A", sw=3)
    s.oval(412, 355, 26, 48, "#16A34A", sw=3)
    # Shell
    s.oval(305, 300, 132, 98, "#15803D", sw=4)
    s.oval(305, 300, 96, 68, "#4ADE80", sw=3)
    s.oval(305, 300, 54, 38, "#16A34A", sw=2.5)
    # Turtle Head left
    s.oval(142, 298, 54, 42, "#4ADE80", sw=3.5)
    s.circle(124, 288, 11, "#FFFFFF", sw=2)
    s.circle(121, 288, 6, "#0F172A")
    s.arc(120, 312, 18, 10, 15, 145, sw=3)
    s.bubbles([(95, 200, 11), (125, 140, 15), (465, 128, 13)])

def scene_tropical_island(s: SceneBuilder):
    s.grad(0, 0, W, 370, "#FB7185", "#FEF08A")
    s.sun(300, 305, 76, "#FDE047", "#FED7AA", rays=False)
    s.grad(0, 355, W, 245, "#0EA5E9", "#0284C7")
    # Waves
    for wy in (415, 475, 535):
        for wx in range(60, 560, 110):
            s.arc(wx, wy, 44, 14, 200, 140, sw=4, stroke="#BAE6FD")
    # Golden Sand Island
    s.oval(300, 415, 205, 72, "#FDE68A", sw=3.5, stroke="#D97706")
    # Twin Palm Trees
    s.palm_tree(215, 385, lean=-48, height=195)
    s.palm_tree(390, 385, lean=44, height=185)
    # Hammock between palms
    s.arc(302, 315, 86, 46, 10, 160, sw=12, stroke="#EF4444")
    # Beach umbrella & starfish
    s.star(295, 435, 18, "#F97316")

def scene_jumping_dolphins(s: SceneBuilder):
    s.grad(0, 0, W, 380, "#38BDF8", "#E0F2FE")
    s.sun(102, 92, 42)
    s.cloud(455, 88, 0.95)
    # Rainbow behind dolphins
    for idx, col in enumerate(["#EF4444", "#F97316", "#FACC15", "#22C55E", "#3B82F6"]):
        s.arc(300, 385, 250 - idx * 14, 210 - idx * 12, 185, 170, sw=12, stroke=col)
    s.grad(0, 380, W, 220, "#0284C7", "#1D4ED8")
    # Dolphin 1 (left-center leaping up-right)
    s.oval(248, 285, 96, 44, "#60A5FA", sw=3.5)
    s.oval(255, 304, 68, 22, "#E0F2FE")
    s.poly([(225, 245), (255, 205), (275, 245)], "#3B82F6", sw=3)
    s.poly([(165, 295), (125, 265), (132, 325)], "#3B82F6", sw=3)
    s.oval(346, 282, 28, 12, "#60A5FA", sw=3)
    s.circle(315, 276, 6, "#0F172A")
    # Dolphin 2 (right leaping)
    s.oval(405, 345, 82, 36, "#38BDF8", sw=3.5)
    s.oval(410, 360, 56, 18, "#E0F2FE")
    s.poly([(386, 312), (410, 278), (426, 312)], "#0284C7", sw=3)
    s.oval(488, 342, 24, 10, "#38BDF8", sw=3)
    s.circle(462, 338, 5, "#0F172A")
    # Water splashes
    s.bubbles([(155, 392, 11), (350, 392, 13), (510, 405, 10)])

def scene_glowing_jellyfish(s: SceneBuilder):
    s.grad(0, 0, W, H, "#1E1B4B", "#0F172A")
    s.oval(145, 535, 165, 72, "#312E81")
    s.oval(465, 535, 175, 78, "#4C1D95")
    for jx, jy, sc, main, glow in [
        (300, 225, 1.15, "#F472B6", "#FBCFE8"),
        (135, 340, 0.85, "#22D3EE", "#CFFAFE"),
        (468, 325, 0.85, "#FACC15", "#FEF9C3")
    ]:
        # Glowing tentacles
        for dx in (-36, -12, 12, 36):
            s.line(jx + dx * sc, jy + 18 * sc, jx + (dx + 8) * sc, jy + 135 * sc, sw=6 * sc, stroke=glow)
        # Dome bell
        s.oval(jx, jy, 64 * sc, 52 * sc, main, sw=3.5, stroke=glow)
        s.rrect(jx - 66 * sc, jy + 6 * sc, 132 * sc, 22 * sc, 11 * sc, glow)
        s.cute_face(jx, jy - 8 * sc, eye_dx=20 * sc, eye_r=6 * sc, mouth_y=12 * sc, blush=None)
    s.bubbles([(215, 120, 10), (395, 115, 12), (295, 455, 9), (90, 185, 8)])

def scene_narwhal_bay(s: SceneBuilder):
    s.grad(0, 0, W, 355, "#BAE6FD", "#F0F9FF")
    s.sun(490, 92, 38)
    s.poly([(20, 355), (120, 185), (245, 355)], "#E0F2FE", sw=3)
    s.poly([(395, 355), (495, 205), (590, 355)], "#FFFFFF", sw=3)
    s.grad(0, 355, W, 245, "#0284C7", "#1E40AF")
    # Ice floe
    s.oval(475, 485, 105, 34, "#FFFFFF", sw=3)
    # Narwhal breaching
    s.poly([(145, 375), (88, 325), (105, 412)], "#60A5FA", sw=3)
    s.oval(278, 358, 132, 76, "#60A5FA", sw=3.5)
    s.oval(278, 396, 98, 32, "#E0F2FE")
    # Golden spiral horn!
    s.poly([(395, 326), (528, 245), (404, 346)], "#FACC15", sw=3)
    s.cute_face(345, 344, eye_dx=18, eye_r=7, mouth_y=18)
    s.bubbles([(412, 415, 10), (195, 445, 12)])

def scene_pirate_ship(s: SceneBuilder):
    s.grad(0, 0, W, 390, "#F97316", "#FEF08A")
    s.sun(130, 290, 62, "#FDE047", "#FED7AA", rays=False)
    s.grad(0, 380, W, 220, "#0284C7", "#1E3A8A")
    # Ship Hull
    s.poly([(125, 355), (485, 355), (435, 445), (175, 445)], "#78350F", sw=4)
    s.rrect(152, 375, 306, 18, 6, "#F59E0B", sw=2.5)
    for px in (215, 300, 385):
        s.circle(px, 412, 14, "#FEF08A", sw=3)
    # Mast & striped sails
    s.rrect(294, 105, 14, 255, 4, "#92400E", sw=3)
    s.rrect(185, 165, 230, 145, 14, "#FFFFFF", sw=3.5)
    for sy in (195, 245, 290):
        s.rrect(188, sy, 224, 22, 4, "#EF4444")
    # Pirate flag top
    s.rrect(308, 105, 76, 44, 6, "#1E293B", sw=3)
    s.circle(346, 127, 11, "#FFFFFF")
    # Waves foreground
    for wx in range(55, 560, 105):
        s.arc(wx, 485, 46, 15, 200, 140, sw=5, stroke="#7DD3FC")


# ============================================================================
# THEME 4: VEHICLES (j1_031 - j1_040)
# ============================================================================

def scene_steam_train(s: SceneBuilder):
    s.grad(0, 0, W, 360, "#38BDF8", "#E0F2FE")
    s.sun(495, 92, 38)
    # Alpine peaks
    s.poly([(0, 370), (145, 155), (305, 370)], "#64748B", sw=3)
    s.poly([(112, 204), (145, 155), (182, 204)], "#FFFFFF")
    s.poly([(245, 370), (425, 175), (600, 370)], "#475569", sw=3)
    s.poly([(386, 220), (425, 175), (464, 220)], "#FFFFFF")
    # Viaduct stone bridge
    s.rrect(0, 415, W, 185, 0, "#CBD5E1", sw=3)
    for ax in (95, 300, 505):
        s.oval(ax, 535, 68, 72, "#15803D", sw=3)
    # Steam puffs
    for cx, cy, r in [(155, 195, 26), (195, 155, 32), (255, 125, 36)]:
        s.circle(cx, cy, r, "#FFFFFF", sw=2.5, stroke="#CBD5E1")
    # Locomotive
    s.rrect(115, 295, 225, 96, 14, "#EF4444", sw=3.5)
    s.rrect(132, 232, 36, 70, 6, "#1E293B", sw=3)
    s.rrect(325, 245, 118, 146, 12, "#DC2626", sw=3.5)
    s.rrect(315, 232, 138, 22, 8, "#FACC15", sw=3)
    s.rrect(348, 268, 72, 54, 8, "#BAE6FD", sw=3)
    s.poly([(75, 392), (118, 345), (118, 392)], "#F59E0B", sw=3)
    # Wheels
    for wx, wr in [(158, 30), (235, 30), (318, 38), (402, 38)]:
        s.circle(wx, 398, wr, "#1E293B", sw=3.5)
        s.circle(wx, 398, wr * 0.45, "#FACC15", sw=2.5)

def scene_fire_truck(s: SceneBuilder):
    s.grad(0, 0, W, 380, "#7DD3FC", "#E0F2FE")
    s.cloud(135, 86, 0.9)
    # City buildings background
    for bx, bw, bh, col in [(35, 95, 235, "#CBD5E1"), (145, 110, 275, "#94A3B8"), (455, 115, 250, "#CBD5E1")]:
        s.rrect(bx, 390 - bh, bw, bh, 6, col, sw=3)
        for wy in range(390 - bh + 24, 345, 42):
            s.rrect(bx + 18, wy, 24, 24, 4, "#FEF08A", sw=2)
            s.rrect(bx + bw - 42, wy, 24, 24, 4, "#FEF08A", sw=2)
    # Road
    s.rrect(0, 385, W, 215, 0, "#475569")
    for dx in range(35, 580, 95):
        s.rrect(dx, 495, 52, 12, 4, "#FACC15")
    # Ladder extended
    s.poly([(165, 295), (485, 175), (498, 205), (178, 325)], "#E2E8F0", sw=3)
    # Fire Truck Body
    s.rrect(95, 305, 355, 128, 16, "#EF4444", sw=4)
    s.rrect(335, 305, 115, 128, 16, "#DC2626", sw=4)
    s.rrect(352, 322, 82, 52, 10, "#BAE6FD", sw=3)
    s.rrect(118, 348, 195, 22, 6, "#FACC15", sw=2.5)
    # Siren
    s.rrect(375, 282, 36, 24, 10, "#38BDF8", sw=3)
    # Wheels
    for wx in (175, 385):
        s.circle(wx, 435, 42, "#1E293B", sw=4)
        s.circle(wx, 435, 18, "#E2E8F0", sw=3)
    # Hydrant right
    s.rrect(515, 392, 34, 62, 10, "#EF4444", sw=3)
    s.circle(532, 388, 16, "#DC2626", sw=2.5)

def scene_school_bus(s: SceneBuilder):
    s.grad(0, 0, W, 370, "#38BDF8", "#E0F2FE")
    s.sun(95, 92, 38)
    s.cloud(425, 86, 0.9)
    # Green lawn + Schoolhouse
    s.rrect(0, 340, W, 90, 0, "#4ADE80")
    s.rrect(385, 195, 175, 160, 8, "#F87171", sw=3.5)
    s.poly([(368, 195), (472, 125), (576, 195)], "#991B1B", sw=3.5)
    s.rrect(448, 285, 48, 70, 6, "#78350F", sw=3)
    s.circle(472, 165, 16, "#FEF08A", sw=2.5)
    # Road
    s.rrect(0, 415, W, 185, 0, "#475569")
    for dx in range(40, 560, 100):
        s.rrect(dx, 515, 56, 12, 4, "#FFFFFF")
    # Big Yellow School Bus
    s.rrect(75, 265, 365, 172, 22, "#FACC15", sw=4)
    s.rrect(75, 365, 365, 24, 4, "#1E293B")
    for wx in (102, 175, 248, 322):
        s.rrect(wx, 288, 56, 56, 8, "#BAE6FD", sw=3)
    s.rrect(390, 290, 42, 62, 8, "#BAE6FD", sw=3)
    s.circle(428, 398, 12, "#FEF08A", sw=2)
    for wx in (155, 355):
        s.circle(wx, 442, 42, "#1E293B", sw=4)
        s.circle(wx, 442, 18, "#CBD5E1", sw=3)

def scene_sunset_biplane(s: SceneBuilder):
    s.grad(0, 0, W, H, "#F97316", "#FDE68A")
    s.sun(475, 135, 54, "#FEF08A", "#FED7AA")
    s.cloud(135, 145, 1.1, "#FFF7ED")
    s.cloud(465, 455, 1.25, "#FFEDD5")
    s.cloud(145, 475, 1.0, "#FFF7ED")
    # Sky trail
    s.arc(155, 345, 175, 52, 10, 150, sw=12, stroke="#FFFFFF")
    # Biplane body
    s.poly([(145, 290), (415, 265), (435, 325), (155, 325)], "#EF4444", sw=4)
    s.poly([(132, 232), (185, 290), (145, 305)], "#DC2626", sw=3.5)
    # Double Wings
    s.rrect(245, 198, 145, 26, 12, "#FACC15", sw=3.5)
    s.rrect(245, 322, 145, 26, 12, "#FACC15", sw=3.5)
    s.line(275, 224, 275, 322, sw=6, stroke="#78350F")
    s.line(362, 224, 362, 322, sw=6, stroke="#78350F")
    # Pilot cockpit
    s.circle(285, 268, 22, "#78350F", sw=3)
    s.oval(292, 265, 14, 8, "#38BDF8", sw=2)
    # Propeller
    s.oval(438, 295, 12, 68, "#CBD5E1", sw=3)
    s.circle(438, 295, 16, "#1E293B")
    # Landing wheels
    s.line(355, 348, 372, 395, sw=6, stroke="#1E293B")
    s.circle(372, 398, 22, "#1E293B", sw=3)

def scene_excavator(s: SceneBuilder):
    s.grad(0, 0, W, 385, "#38BDF8", "#E0F2FE")
    s.sun(92, 88, 38)
    s.cloud(385, 86, 0.95)
    s.grad(0, 380, W, 220, "#D97706", "#92400E")
    # Dirt mound right
    s.oval(495, 455, 115, 72, "#78350F", sw=3.5)
    # Boom arm + bucket
    s.poly([(285, 285), (412, 178), (432, 205), (305, 315)], "#FACC15", sw=4)
    s.poly([(410, 192), (485, 328), (458, 342), (388, 208)], "#F59E0B", sw=4)
    s.poly([(452, 325), (535, 355), (508, 422), (435, 382)], "#475569", sw=4)
    # Cab & Body
    s.rrect(115, 275, 195, 128, 18, "#FACC15", sw=4)
    s.rrect(215, 288, 78, 66, 10, "#BAE6FD", sw=3)
    s.rrect(128, 302, 72, 52, 8, "#1E293B", sw=2.5)
    # Heavy Treads
    s.rrect(92, 408, 245, 68, 34, "#1E293B", sw=4)
    for wx in (132, 214, 296):
        s.circle(wx, 442, 22, "#94A3B8", sw=3)
    # Traffic cone
    s.poly([(72, 525), (92, 465), (112, 525)], "#F97316", sw=3)
    s.line(82, 495, 102, 495, sw=7, stroke="#FFFFFF")

def scene_farm_tractor(s: SceneBuilder):
    s.grad(0, 0, W, 355, "#7DD3FC", "#FEF9C3")
    s.sun(485, 92, 42)
    s.cloud(145, 86, 0.9)
    # Rolling wheat fields
    s.oval(180, 425, 290, 110, "#FACC15", sw=3)
    s.oval(465, 435, 270, 110, "#EAB308", sw=3)
    s.grad(0, 425, W, 175, "#84CC16", "#4D7C0F")
    # Hay wagon behind tractor (left)
    s.rrect(68, 335, 155, 76, 10, "#B45309", sw=3.5)
    s.oval(145, 326, 72, 34, "#FDE047", sw=3)
    s.circle(115, 428, 30, "#1E293B", sw=3.5)
    s.circle(185, 428, 30, "#1E293B", sw=3.5)
    # Hitch
    s.line(223, 392, 275, 392, sw=8, stroke="#475569")
    # Green Farm Tractor
    s.rrect(275, 255, 118, 138, 14, "#16A34A", sw=4)
    s.rrect(292, 272, 82, 58, 8, "#BAE6FD", sw=3)
    s.rrect(385, 308, 122, 86, 14, "#22C55E", sw=4)
    s.rrect(472, 245, 16, 68, 6, "#475569", sw=3)
    # Huge rear wheel + front wheel
    s.circle(325, 418, 62, "#1E293B", sw=4)
    s.circle(325, 418, 28, "#FACC15", sw=3)
    s.circle(475, 442, 36, "#1E293B", sw=4)
    s.circle(475, 442, 16, "#FACC15", sw=3)

def scene_rescue_helicopter(s: SceneBuilder):
    s.grad(0, 0, W, 420, "#38BDF8", "#BAE6FD")
    s.sun(95, 86, 38)
    s.cloud(485, 92, 0.95)
    # Mountains below
    s.poly([(0, 595), (155, 375), (335, 595)], "#059669", sw=3)
    s.poly([(255, 595), (445, 355), (600, 595)], "#047857", sw=3)
    # Top Rotor
    s.rrect(292, 168, 16, 48, 4, "#475569", sw=3)
    s.rrect(95, 155, 410, 18, 9, "#1E293B", sw=3)
    # Tail boom & rotor
    s.poly([(365, 252), (518, 232), (518, 268), (365, 292)], "#F97316", sw=3.5)
    s.circle(518, 248, 32, "#CBD5E1", sw=3)
    # Helicopter Fuselage
    s.oval(285, 272, 128, 72, "#F97316", sw=4)
    s.rrect(235, 265, 145, 22, 6, "#FFFFFF")
    s.oval(215, 258, 56, 44, "#BAE6FD", sw=3)
    # Landing Skids
    s.line(235, 342, 235, 378, sw=7, stroke="#475569")
    s.line(335, 342, 335, 378, sw=7, stroke="#475569")
    s.rrect(175, 372, 215, 14, 7, "#1E293B")

def scene_racing_car(s: SceneBuilder):
    s.grad(0, 0, W, 285, "#60A5FA", "#DBEAFE")
    s.cloud(145, 86, 0.9)
    # Grandstand + Flags
    s.rrect(45, 185, 510, 105, 8, "#E2E8F0", sw=3)
    for gy in (212, 242, 270):
        s.line(55, gy, 545, gy, sw=4, stroke="#94A3B8")
    # Checkered Finish Banner
    s.rrect(455, 135, 86, 52, 6, "#FFFFFF", sw=3)
    for r in range(2):
        for c in range(4):
            if (r + c) % 2 == 0:
                s.rrect(458 + c * 20, 138 + r * 24, 20, 24, 0, "#0F172A")
    # Track
    s.rrect(0, 285, W, 315, 0, "#334155")
    s.rrect(0, 285, W, 18, 0, "#EF4444")
    s.rrect(0, 555, W, 45, 0, "#22C55E")
    # Sleek Red Race Car
    s.poly([(95, 355), (145, 355), (155, 412), (105, 412)], "#FACC15", sw=3)  # Rear Spoiler
    s.poly([(115, 415), (215, 355), (385, 355), (515, 428), (515, 468), (115, 468)], "#EF4444", sw=4)
    s.rrect(165, 415, 310, 18, 6, "#FACC15")
    s.oval(295, 376, 56, 26, "#1E293B", sw=3)
    s.circle(295, 368, 16, "#FFFFFF", sw=2.5)  # Helmet
    s.circle(215, 468, 48, "#0F172A", sw=4)
    s.circle(215, 468, 22, "#FACC15", sw=3)
    s.circle(435, 468, 48, "#0F172A", sw=4)
    s.circle(435, 468, 22, "#FACC15", sw=3)

def scene_harbor_ferry(s: SceneBuilder):
    s.grad(0, 0, W, 375, "#38BDF8", "#FEF3C7")
    s.sun(495, 95, 40)
    s.cloud(145, 86, 0.9)
    # Distant Harbor Skyline
    for bx, bw, bh in [(35, 58, 125), (105, 65, 165), (455, 68, 145), (530, 55, 115)]:
        s.rrect(bx, 375 - bh, bw, bh, 4, "#94A3B8", sw=2.5)
    s.grad(0, 375, W, 225, "#0284C7", "#1D4ED8")
    # Ferry Chimneys
    s.rrect(255, 175, 36, 72, 6, "#F97316", sw=3)
    s.rrect(315, 175, 36, 72, 6, "#F97316", sw=3)
    # Upper & Lower Decks
    s.rrect(175, 232, 250, 62, 10, "#FFFFFF", sw=3.5)
    s.rrect(135, 290, 330, 68, 10, "#F8FAFC", sw=3.5)
    for wx in range(160, 435, 46):
        s.rrect(wx, 306, 30, 32, 6, "#38BDF8", sw=2.5)
    for wx in range(198, 400, 48):
        s.rrect(wx, 246, 32, 30, 6, "#38BDF8", sw=2.5)
    # Red & Blue Hull
    s.poly([(88, 355), (512, 355), (468, 442), (132, 442)], "#EF4444", sw=4)
    s.rrect(112, 382, 376, 18, 6, "#1D4ED8")
    for wx in range(60, 560, 100):
        s.arc(wx, 488, 44, 14, 200, 140, sw=4, stroke="#BAE6FD")

def scene_icecream_truck(s: SceneBuilder):
    s.grad(0, 0, W, 385, "#93C5FD", "#FDF2F8")
    s.sun(95, 88, 38)
    # Park trees & balloons
    s.rrect(68, 285, 22, 115, 6, "#78350F", sw=3)
    s.circle(79, 245, 58, "#22C55E", sw=3)
    s.rrect(510, 285, 22, 115, 6, "#78350F", sw=3)
    s.circle(521, 245, 58, "#4ADE80", sw=3)
    s.rrect(0, 385, W, 215, 0, "#64748B")
    # Giant Ice Cream Cone on Roof!
    s.poly([(245, 232), (305, 232), (275, 145)], "#F59E0B", sw=3)
    s.circle(275, 138, 34, "#F472B6", sw=3)
    s.circle(275, 102, 12, "#EF4444", sw=2)
    # Pastel Ice Cream Van
    s.rrect(125, 232, 335, 205, 24, "#FBCFE8", sw=4)
    s.rrect(125, 348, 335, 88, 12, "#99F6E4", sw=3.5)
    # Serving window + awning
    s.rrect(155, 265, 165, 88, 10, "#FFFFFF", sw=3)
    for i in range(6):
        col = "#EC4899" if i % 2 == 0 else "#FFFFFF"
        s.rrect(152 + i * 28, 255, 28, 24, 6, col, sw=2)
    s.rrect(352, 268, 86, 68, 10, "#BAE6FD", sw=3)
    # Wheels
    for wx in (202, 395):
        s.circle(wx, 442, 42, "#1E293B", sw=4)
        s.circle(wx, 442, 18, "#F472B6", sw=3)


# ============================================================================
# THEME 5: CASTLES (j1_041 - j1_050)
# ============================================================================

def scene_royal_fortress(s: SceneBuilder):
    s.grad(0, 0, W, 415, "#FB7185", "#FEF08A")
    s.sun(112, 118, 44, "#FEF08A", "#FED7AA")
    s.cloud(465, 92, 0.9)
    s.grad(0, 405, W, 195, "#4ADE80", "#15803D")
    # Blue Moat
    s.oval(300, 525, 255, 58, "#0EA5E9", sw=3.5, stroke="#0284C7")
    # Castle Central Keep & Side Towers
    s.rrect(175, 255, 250, 215, 8, "#F8FAFC", sw=4)
    s.castle_tower(260, 175, 80, 120, "#F8FAFC", "#2563EB", "#FACC15")
    s.castle_tower(115, 235, 76, 235, "#E2E8F0", "#3B82F6", "#EF4444")
    s.castle_tower(409, 235, 76, 235, "#E2E8F0", "#3B82F6", "#EF4444")
    # Wooden Drawbridge Gate
    s.rrect(252, 355, 96, 115, 42, "#78350F", sw=4)
    s.poly([(245, 468), (355, 468), (382, 548), (218, 548)], "#B45309", sw=3.5)

def scene_cloud_palace(s: SceneBuilder):
    s.grad(0, 0, W, H, "#93C5FD", "#FCE7F3")
    s.sun(495, 95, 42)
    # Rainbow bridge leading up
    for idx, col in enumerate(["#EF4444", "#F97316", "#FACC15", "#22C55E", "#3B82F6"]):
        s.arc(175, 565, 240 - idx * 12, 180 - idx * 10, 190, 160, sw=11, stroke=col)
    # Castle Towers floating on clouds
    s.rrect(185, 255, 230, 165, 12, "#FFFBEB", sw=3.5)
    s.castle_tower(262, 165, 76, 115, "#FFFBEB", "#F59E0B", "#EC4899")
    s.castle_tower(132, 225, 68, 195, "#FEF3C7", "#EC4899", "#FACC15")
    s.castle_tower(400, 225, 68, 195, "#FEF3C7", "#EC4899", "#FACC15")
    s.rrect(268, 332, 64, 88, 30, "#F59E0B", sw=3)
    # Big Fluffy Cloud Base
    for cx, cy, sc in [(165, 435, 1.45), (300, 445, 1.75), (438, 435, 1.45)]:
        s.cloud(cx, cy, sc, "#FFFFFF")

def scene_dragon_keep(s: SceneBuilder):
    s.grad(0, 0, W, 425, "#312E81", "#A855F7")
    s.circle(115, 112, 46, "#FEF08A")
    s.stars_field([(235, 68, 8), (485, 78, 10), (535, 165, 6)])
    # Craggy purple mountain
    s.poly([(0, 600), (145, 375), (455, 375), (600, 600)], "#334155", sw=4)
    # Dark Stone Castle
    s.rrect(195, 255, 210, 195, 8, "#64748B", sw=4)
    s.castle_tower(138, 225, 72, 225, "#475569", "#7C3AED", "#FACC15")
    s.castle_tower(390, 225, 72, 225, "#475569", "#7C3AED", "#FACC15")
    s.rrect(265, 355, 70, 95, 34, "#F59E0B", sw=3.5)
    # Friendly Emerald Dragon flying above!
    s.poly([(295, 175), (225, 115), (275, 195)], "#10B981", sw=3)
    s.poly([(325, 175), (402, 118), (345, 195)], "#10B981", sw=3)
    s.oval(310, 195, 58, 34, "#22C55E", sw=3.5)
    s.circle(252, 182, 28, "#22C55E", sw=3.5)
    s.circle(244, 176, 6, "#0F172A")
    s.poly([(225, 185), (185, 175), (195, 202)], "#F97316", sw=2)  # Cute fire puff

def scene_ice_palace(s: SceneBuilder):
    s.grad(0, 0, W, 425, "#0F172A", "#0284C7")
    s.arc(300, 155, 285, 85, 190, 160, sw=20, stroke="#2DD4BF")
    s.stars_field([(85, 72, 10), (220, 58, 7), (495, 75, 11), (530, 165, 6)])
    s.grad(0, 415, W, 185, "#E0F2FE", "#7DD3FC")
    # Frozen lake
    s.oval(300, 525, 225, 48, "#38BDF8", sw=3, stroke="#FFFFFF")
    # Crystal Palace
    s.rrect(195, 255, 210, 195, 10, "#E0F2FE", sw=3.5, stroke="#0284C7")
    s.castle_tower(264, 145, 72, 130, "#BAE6FD", "#38BDF8", "#FFFFFF")
    s.castle_tower(135, 215, 68, 235, "#E0F2FE", "#0EA5E9", "#FFFFFF")
    s.castle_tower(397, 215, 68, 235, "#E0F2FE", "#0EA5E9", "#FFFFFF")
    s.rrect(265, 355, 70, 95, 34, "#0284C7", sw=3)
    # Snowy pines
    s.pine_tree(72, 465, 74, 125, "#0EA5E9", "#0369A1")
    s.pine_tree(528, 465, 74, 125, "#0EA5E9", "#0369A1")

def scene_candy_castle(s: SceneBuilder):
    s.grad(0, 0, W, 415, "#FBCFE8", "#FEF9C3")
    s.cloud(120, 88, 0.9, "#FFFFFF")
    s.cloud(485, 92, 0.9, "#FFFFFF")
    s.grad(0, 405, W, 195, "#86EFAC", "#F9A8D4")
    # Gumdrop path
    s.poly([(248, 455), (352, 455), (415, 595), (185, 595)], "#FEF3C7", sw=3)
    # Gingerbread Castle
    s.rrect(185, 255, 230, 205, 16, "#D97706", sw=4)
    s.castle_tower(262, 168, 76, 115, "#F59E0B", "#EC4899", "#38BDF8")
    s.castle_tower(128, 228, 68, 232, "#D97706", "#A855F7", "#FACC15")
    s.castle_tower(404, 228, 68, 232, "#D97706", "#A855F7", "#FACC15")
    # Icing scallops & candy door
    for ix in range(195, 415, 34):
        s.circle(ix, 260, 16, "#FFFFFF")
    s.rrect(262, 348, 76, 112, 38, "#EC4899", sw=3.5)
    # Giant Lollipops
    for lx, col in [(75, "#EF4444"), (525, "#38BDF8")]:
        s.line(lx, 465, lx, 345, sw=8, stroke="#FFFFFF")
        s.circle(lx, 325, 36, col, sw=3.5)
        s.circle(lx, 325, 18, "#FFFFFF", sw=3)

def scene_forest_treehouse(s: SceneBuilder):
    s.grad(0, 0, W, 420, "#BAE6FD", "#DCFCE7")
    s.sun(495, 92, 38)
    s.grad(0, 415, W, 185, "#4ADE80", "#15803D")
    # Giant Oak Trunk
    s.poly([(215, 485), (385, 485), (345, 215), (255, 215)], "#92400E", sw=4)
    # Lush Canopy
    for cx, cy, r, col in [
        (300, 165, 125, "#15803D"), (175, 225, 98, "#16A34A"),
        (425, 225, 98, "#16A34A"), (300, 235, 108, "#22C55E")
    ]:
        s.circle(cx, cy, r, col, sw=3)
    # Fairy Treehouse Castle Towers nestled in branches
    s.rrect(225, 225, 150, 108, 12, "#FEF3C7", sw=3.5)
    s.castle_tower(265, 155, 70, 88, "#FFFBEB", "#EF4444", "#FACC15")
    s.castle_tower(165, 215, 58, 112, "#FEF3C7", "#EC4899", "#38BDF8")
    s.castle_tower(377, 215, 58, 112, "#FEF3C7", "#EC4899", "#38BDF8")
    # Rope ladder & bottom door
    s.rrect(272, 395, 56, 90, 28, "#F59E0B", sw=3)
    s.flower(115, 510, "#F472B6", "#FDE047", 15)
    s.flower(485, 515, "#FACC15", "#F97316", 15)

def scene_mermaid_castle(s: SceneBuilder):
    s.grad(0, 0, W, 455, "#22D3EE", "#1D4ED8")
    s.grad(0, 445, W, 155, "#FDE68A", "#F59E0B")
    # Sunbeams
    s.poly([(115, 0), (195, 0), (265, 315), (155, 315)], "#67E8F9")
    # Pearlescent Underwater Shell Palace
    s.rrect(185, 275, 230, 195, 14, "#F5D0FE", sw=3.5)
    s.castle_tower(258, 175, 84, 118, "#FAE8FF", "#EC4899", "#FDE047")
    s.castle_tower(128, 245, 68, 225, "#E0F2FE", "#A855F7", "#22D3EE")
    s.castle_tower(404, 245, 68, 225, "#E0F2FE", "#A855F7", "#22D3EE")
    # Giant Scallop Arch Gate + Glowing Pearl
    s.rrect(258, 362, 84, 108, 42, "#0284C7", sw=3.5)
    s.circle(300, 315, 24, "#FFFFFF", sw=3, stroke="#F472B6")
    # Coral & Bubbles
    s.star(110, 505, 22, "#F97316")
    s.star(492, 505, 22, "#EC4899")
    s.bubbles([(105, 155, 12), (495, 145, 14), (455, 215, 9)])

def scene_sandcastle_beach(s: SceneBuilder):
    s.grad(0, 0, W, 325, "#38BDF8", "#E0F2FE")
    s.sun(485, 92, 42)
    s.cloud(135, 86, 0.9)
    s.rrect(0, 315, W, 95, 0, "#0284C7")
    s.grad(0, 395, W, 205, "#FEF08A", "#F59E0B")
    # Grand Golden Sandcastle
    s.rrect(175, 275, 250, 205, 10, "#FCD34D", sw=3.5, stroke="#B45309")
    s.castle_tower(260, 185, 80, 115, "#FDE68A", "#F59E0B", "#EF4444")
    s.castle_tower(115, 248, 74, 232, "#FCD34D", "#D97706", "#3B82F6")
    s.castle_tower(411, 248, 74, 232, "#FCD34D", "#D97706", "#3B82F6")
    s.rrect(262, 375, 76, 105, 38, "#92400E", sw=3)
    # Beach bucket & starfish
    s.poly([(58, 468), (118, 468), (108, 528), (68, 528)], "#EF4444", sw=3)
    s.star(492, 508, 24, "#EC4899")

def scene_wizard_tower(s: SceneBuilder):
    s.grad(0, 0, W, 445, "#0F172A", "#4C1D95")
    s.circle(115, 115, 48, "#FEF08A")
    s.stars_field([(235, 68, 10), (485, 75, 12), (535, 185, 7), (95, 245, 7)])
    s.oval(300, 565, 395, 175, "#1E293B", sw=3.5)
    # Tall Wizard Tower
    s.poly([(225, 475), (375, 475), (355, 215), (245, 215)], "#3B82F6", sw=4)
    s.rrect(218, 195, 164, 34, 8, "#60A5FA", sw=3.5)
    # Tall Pointed Starry Hat Roof
    s.poly([(195, 202), (300, 48), (405, 202)], "#1D4ED8", sw=4)
    s.star(300, 125, 22, "#FACC15")
    s.star(265, 172, 12, "#FEF08A")
    s.star(338, 168, 12, "#FEF08A")
    # Glowing Golden Windows & Arch Door
    s.rrect(274, 255, 52, 62, 24, "#FEF08A", sw=3)
    s.rrect(264, 375, 72, 100, 34, "#F59E0B", sw=3.5)
    # Magic sparkles around tower
    s.star(165, 315, 16, "#38BDF8")
    s.star(445, 295, 18, "#F472B6")

def scene_blossom_pagoda(s: SceneBuilder):
    s.grad(0, 0, W, 415, "#FBCFE8", "#FEF3C7")
    s.sun(115, 115, 44, "#FDE047", "#FED7AA", rays=False)
    s.grad(0, 415, W, 185, "#38BDF8", "#0284C7")
    # Cherry blossom trees on sides
    for tx in (75, 525):
        s.rrect(tx - 12, 315, 24, 125, 6, "#78350F", sw=3)
        s.circle(tx, 275, 58, "#F472B6", sw=3)
        s.circle(tx + (24 if tx < 300 else -24), 245, 42, "#FBCFE8", sw=2.5)
    # Tiered Crimson & Gold Pagoda Castle
    s.rrect(175, 355, 250, 95, 8, "#FEF3C7", sw=3.5)
    s.poly([(135, 362), (300, 315), (465, 362)], "#DC2626", sw=3.5)
    s.rrect(205, 265, 190, 62, 6, "#FEF3C7", sw=3.5)
    s.poly([(165, 272), (300, 225), (435, 272)], "#DC2626", sw=3.5)
    s.rrect(235, 185, 130, 52, 6, "#FEF3C7", sw=3.5)
    s.poly([(205, 192), (300, 125), (395, 192)], "#EF4444", sw=3.5)
    s.line(300, 125, 300, 88, sw=6, stroke="#FACC15")
    s.circle(300, 86, 10, "#FACC15", sw=2)
    s.rrect(272, 385, 56, 65, 24, "#991B1B", sw=3)
    # Arched wooden bridge over pond
    s.arc(300, 525, 145, 55, 195, 150, sw=18, stroke="#B45309")
    s.arc(300, 512, 145, 55, 195, 150, sw=5, stroke="#FACC15")


SCENES = [
    # Animals (10)
    ("j1_001", "Sunny Savanna Lion", "Animals", scene_savanna_lion),
    ("j1_002", "Bamboo Forest Panda", "Animals", scene_bamboo_panda),
    ("j1_003", "Arctic Igloo Penguin", "Animals", scene_arctic_penguin),
    ("j1_004", "Meadow Barn Cow", "Animals", scene_meadow_cow),
    ("j1_005", "Rainbow Jungle Parrot", "Animals", scene_jungle_parrot),
    ("j1_006", "Autumn Forest Fox", "Animals", scene_autumn_fox),
    ("j1_007", "Oasis Safari Giraffe", "Animals", scene_safari_giraffe),
    ("j1_008", "Cozy Pond Frog", "Animals", scene_pond_frog),
    ("j1_009", "Moonlight Forest Owl", "Animals", scene_moonlight_owl),
    ("j1_010", "River Splash Elephant", "Animals", scene_splash_elephant),
    # Space (10)
    ("j1_011", "Saturn Ring Explorer", "Space", scene_saturn_explorer),
    ("j1_012", "Lunar Astronaut Walk", "Space", scene_lunar_astronaut),
    ("j1_013", "Mars Rover Canyon", "Space", scene_mars_rover),
    ("j1_014", "Friendly Alien UFO", "Space", scene_alien_ufo),
    ("j1_015", "Solar System Parade", "Space", scene_solar_system),
    ("j1_016", "Space Station Orbit", "Space", scene_space_station),
    ("j1_017", "Comet Tail Galaxy", "Space", scene_comet_galaxy),
    ("j1_018", "Moon Base Greenhouse", "Space", scene_moon_base),
    ("j1_019", "Space Dog Rocket", "Space", scene_space_dog_rocket),
    ("j1_020", "Twin Moons Observatory", "Space", scene_observatory_moons),
    # Ocean (10)
    ("j1_021", "Coral Reef Clownfish", "Ocean", scene_coral_clownfish),
    ("j1_022", "Gentle Blue Whale", "Ocean", scene_blue_whale),
    ("j1_023", "Sunken Treasure Chest", "Ocean", scene_treasure_chest),
    ("j1_024", "Dancing Purple Octopus", "Ocean", scene_purple_octopus),
    ("j1_025", "Sea Turtle Lagoon", "Ocean", scene_sea_turtle),
    ("j1_026", "Tropical Island Palms", "Ocean", scene_tropical_island),
    ("j1_027", "Jumping Ocean Dolphins", "Ocean", scene_jumping_dolphins),
    ("j1_028", "Glowing Jellyfish Reef", "Ocean", scene_glowing_jellyfish),
    ("j1_029", "Narwhal Iceberg Bay", "Ocean", scene_narwhal_bay),
    ("j1_030", "Pirate Ship Cove", "Ocean", scene_pirate_ship),
    # Vehicles (10)
    ("j1_031", "Mountain Steam Train", "Vehicles", scene_steam_train),
    ("j1_032", "City Fire Truck", "Vehicles", scene_fire_truck),
    ("j1_033", "Yellow School Bus", "Vehicles", scene_school_bus),
    ("j1_034", "Sunset Biplane Flight", "Vehicles", scene_sunset_biplane),
    ("j1_035", "Construction Excavator", "Vehicles", scene_excavator),
    ("j1_036", "Farm Harvest Tractor", "Vehicles", scene_farm_tractor),
    ("j1_037", "Rescue Helicopter Flight", "Vehicles", scene_rescue_helicopter),
    ("j1_038", "Speed Racing Car", "Vehicles", scene_racing_car),
    ("j1_039", "Harbor Cruise Ferry", "Vehicles", scene_harbor_ferry),
    ("j1_040", "Ice Cream Truck Park", "Vehicles", scene_icecream_truck),
    # Castles (10)
    ("j1_041", "Royal Sunset Fortress", "Castles", scene_royal_fortress),
    ("j1_042", "Cloud Kingdom Palace", "Castles", scene_cloud_palace),
    ("j1_043", "Dragon Keep Mountain", "Castles", scene_dragon_keep),
    ("j1_044", "Winter Ice Palace", "Castles", scene_ice_palace),
    ("j1_045", "Candy Gingerbread Castle", "Castles", scene_candy_castle),
    ("j1_046", "Enchanted Treehouse Castle", "Castles", scene_forest_treehouse),
    ("j1_047", "Underwater Mermaid Castle", "Castles", scene_mermaid_castle),
    ("j1_048", "Desert Sandcastle Palace", "Castles", scene_sandcastle_beach),
    ("j1_049", "Wizard Star Tower", "Castles", scene_wizard_tower),
    ("j1_050", "Spring Blossom Pagoda", "Castles", scene_blossom_pagoda),
]


def hex_to_rgb(h: str):
    h = h.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def to_mvg(shapes) -> str:
    cmds = []
    for s in shapes:
        t = s["t"]
        if t == "grad":
            x0, y0 = float(s["x"]), float(s["y"])
            w, h = float(s["w"]), float(s["h"])
            c1 = hex_to_rgb(s["c1"])
            c2 = hex_to_rgb(s["c2"])
            bands = 24
            band_h = h / bands
            for i in range(bands):
                ratio = i / max(1, bands - 1)
                r = int(c1[0] + (c2[0] - c1[0]) * ratio)
                g = int(c1[1] + (c2[1] - c1[1]) * ratio)
                b = int(c1[2] + (c2[2] - c1[2]) * ratio)
                col = f"#{r:02X}{g:02X}{b:02X}"
                ya = y0 + i * band_h
                yb = y0 + (i + 1) * band_h + 1.0
                cmds.append(f"fill {col} stroke none rectangle {x0:.1f},{ya:.1f} {x0 + w:.1f},{yb:.1f}")
        elif t == "oval":
            sw = float(s.get("sw", 0))
            stroke = s.get("stroke", INK) if sw > 0 else "none"
            fill = s.get("fill", "none")
            cmds.append(
                f"fill {fill} stroke {stroke} stroke-width {sw} "
                f"ellipse {s['cx']},{s['cy']} {s['rx']},{s['ry']} 0,360"
            )
        elif t == "rrect":
            sw = float(s.get("sw", 0))
            stroke = s.get("stroke", INK) if sw > 0 else "none"
            fill = s.get("fill", "none")
            x1, y1 = float(s["x"]), float(s["y"])
            x2, y2 = x1 + float(s["w"]), y1 + float(s["h"])
            r = min(float(s.get("r", 0)), float(s["w"]) / 2.0, float(s["h"]) / 2.0)
            cmds.append(
                f"fill {fill} stroke {stroke} stroke-width {sw} "
                f"roundrectangle {x1},{y1} {x2},{y2} {r},{r}"
            )
        elif t == "poly":
            sw = float(s.get("sw", 0))
            stroke = s.get("stroke", INK) if sw > 0 else "none"
            fill = s.get("fill", "none")
            pts_str = " ".join(f"{pt[0]},{pt[1]}" for pt in s["pts"])
            cmds.append(
                f"fill {fill} stroke {stroke} stroke-width {sw} stroke-linejoin round "
                f"polygon {pts_str}"
            )
        elif t == "line":
            sw = float(s.get("sw", 4))
            if sw > 0:
                stroke = s.get("stroke", INK)
                cmds.append(
                    f"fill none stroke {stroke} stroke-width {sw} stroke-linecap round "
                    f"line {s['x1']},{s['y1']} {s['x2']},{s['y2']}"
                )
        elif t == "arc":
            sw = float(s.get("sw", 4))
            if sw > 0:
                stroke = s.get("stroke", INK)
                sa = float(s["sa"])
                ea = sa + float(s["swp"])
                cmds.append(
                    f"fill none stroke {stroke} stroke-width {sw} stroke-linecap round "
                    f"ellipse {s['cx']},{s['cy']} {s['rx']},{s['ry']} {sa},{ea}"
                )
    return "\n".join(cmds)


def render_png(task):
    shapes, out_path = task
    mvg = to_mvg(shapes)
    subprocess.run(
        [
            "convert",
            "-size", f"{W}x{H}",
            "xc:white",
            "-antialias",
            "-draw", mvg,
            "-depth", "8",
            f"png:{out_path}",
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    return out_path


def main():
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    ASSET_FILE.parent.mkdir(parents=True, exist_ok=True)

    recipe_items = []
    manifest_items = []
    tasks = []

    for item_id, title, category, fn in SCENES:
        sb = SceneBuilder()
        fn(sb)
        sb.frame_border()
        png_path = IMG_DIR / f"{item_id}.png"
        tasks.append((sb.shapes, png_path))

        recipe_items.append({
            "id": item_id,
            "title": title,
            "category": category,
            "shapes": sb.shapes
        })
        manifest_items.append({
            "id": item_id,
            "title": title,
            "category": category,
            "imageUrl": f"{RAW_BASE}/{BUNDLE_FOLDER}/images/{item_id}.png"
        })

    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, tasks))

    # Write compact offline JSON recipes asset
    asset_payload = {
        "bundleId": BUNDLE_ID,
        "gameType": "jigsaw",
        "width": W,
        "height": H,
        "version": 1,
        "items": recipe_items
    }
    ASSET_FILE.write_text(json.dumps(asset_payload, separators=(",", ":")), encoding="utf-8")

    # Write manifest.json
    manifest_payload = {
        "id": BUNDLE_ID,
        "title": "Jigsaw Bundle 1: Mixed Kids Pack",
        "gameType": "jigsaw",
        "version": 1,
        "itemCount": len(manifest_items),
        "items": manifest_items
    }
    (OUT_DIR / "manifest.json").write_text(json.dumps(manifest_payload, indent=2), encoding="utf-8")

    # Update bundles/catalog.json cleanly (idempotent upsert)
    catalog = json.loads(CATALOG_FILE.read_text(encoding="utf-8"))
    bundles = [b for b in catalog.get("bundles", []) if b.get("id") != BUNDLE_ID]
    bundles.append({
        "id": BUNDLE_ID,
        "title": "Jigsaw Bundle 1: Mixed Kids Pack",
        "subtitle": "50 Full-Color Jigsaw Scenes \u2022 5 Themes",
        "description": "50 vibrant full-color square Jigsaw Puzzle scenes across Animals, Space, Ocean, Vehicles & Castles (10 unique scenes per theme). Built specifically for 3\u00d73 and 4\u00d74 split-screen Jigsaw races!",
        "gameType": "jigsaw",
        "difficulty": "normal",
        "itemCount": len(manifest_items),
        "version": 1,
        "status": "ready",
        "manifestUrl": f"{RAW_BASE}/{BUNDLE_FOLDER}/manifest.json",
        "previewUrls": [
            f"{RAW_BASE}/{BUNDLE_FOLDER}/images/j1_001.png",
            f"{RAW_BASE}/{BUNDLE_FOLDER}/images/j1_011.png",
            f"{RAW_BASE}/{BUNDLE_FOLDER}/images/j1_021.png",
            f"{RAW_BASE}/{BUNDLE_FOLDER}/images/j1_041.png"
        ]
    })
    catalog["bundles"] = bundles
    catalog["catalogVersion"] = int(catalog.get("catalogVersion", 45)) + 1
    CATALOG_FILE.write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")

    print(f"Generated {len(recipe_items)} Jigsaw scenes -> {IMG_DIR}")
    print(f"Offline asset size: {ASSET_FILE.stat().st_size:,} bytes")
    print(f"Updated catalog.json -> catalogVersion {catalog['catalogVersion']}")


if __name__ == "__main__":
    main()
