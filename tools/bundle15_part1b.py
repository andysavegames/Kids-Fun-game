#!/usr/bin/env python3
"""
Medium Bundle 15: World Cultures & Global Traditions
PART 1B (Drawings 26–50 of 100):
  - 26–30: African Crafts & Heritage (Remaining 5)
  - 31–40: European Folk Crafts
  - 41–50: Americas & Indigenous Traditions

Bold Medium-level outlines, distinct iconic cultural silhouettes, generous flood-fillable
zones, and strictly bounded inside x=44..556, y=44..756.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
    arc,
    line,
    open_curve,
    oval,
    poly,
    reg_poly,
    rot_oval,
    rrect,
    smooth_poly,
    star_pts,
)
from bundle15_part1a import flower_blossom, page_frame, pt


# === AFRICAN CRAFTS & HERITAGE (26–30) ===

def draw_26_ashanti_kente_cloth():
    """Ashanti Royal Kente Loom Cloth — draped woven Ghanaian Kente cloth scroll."""
    s = []
    page_frame(s, style=1)
    # Carved wooden horizontal hanging loom rod with finial knobs
    s.append(rrect(76, 94, 448, 22, 8, fill="white", sw=3.8))
    for kx in (68, 532):
        s.append(oval(kx, 105, 18, 18, fill="white", sw=3.4))
    # Hanging braided cord
    s.extend(open_curve([(124, 94), (300, 52), (476, 94)], sw=3.4))
    s.append(oval(300, 56, 10, 10, fill="white", sw=2.6))
    # Main rectangular woven Kente cloth banner
    s.append(rrect(108, 116, 384, 558, 6, fill="white", sw=4.2))
    # 4 rows x 3 columns of iconic woven Kente geometric strip blocks!
    col_xs = (108, 236, 364, 492)
    row_ys = (116, 256, 396, 536, 674)
    for x in col_xs[1:-1]:
        s.append(line(x, 116, x, 674, sw=3.2))
    for y in row_ys[1:-1]:
        s.append(line(108, y, 492, y, sw=3.2))
    for r in range(4):
        for c in range(3):
            x0, x1 = col_xs[c], col_xs[c + 1]
            y0, y1 = row_ys[r], row_ys[r + 1]
            mx, my = (x0 + x1) * 0.5, (y0 + y1) * 0.5
            kind = (r + c) % 4
            if kind == 0:  # Horizontal weave stripes
                for sy in (y0 + 28, y0 + 56, y0 + 84, y0 + 112):
                    s.append(line(x0 + 6, sy, x1 - 6, sy, sw=2.6))
            elif kind == 1:  # Bold concentric Kente diamond
                s.append(poly([(mx, y0 + 16), (x1 - 16, my), (mx, y1 - 16), (x0 + 16, my)], fill="white", sw=2.8))
                s.append(poly([(mx, y0 + 42), (x1 - 40, my), (mx, y1 - 42), (x0 + 40, my)], fill="white", sw=2.4))
            elif kind == 2:  # Vertical warp bars & center check
                for sx in (x0 + 26, x0 + 52, x0 + 76, x0 + 102):
                    s.append(line(sx, y0 + 6, sx, y1 - 6, sw=2.6))
                s.append(rrect(x0 + 24, my - 18, 80, 36, 4, fill="white", sw=2.6))
            else:  # Stepped Adwinasa hourglass chevrons
                s.append(poly([(x0 + 14, y0 + 18), (x1 - 14, y0 + 18), (mx, my), (x1 - 14, y1 - 18), (x0 + 14, y1 - 18), (mx, my)], fill="white", sw=2.8))
    # Woven bottom fringe tassels
    for tx in range(120, 488, 22):
        s.append(line(tx, 674, tx, 730, sw=2.6))
        s.append(oval(tx, 734, 5, 6, fill="white", sw=2.0))
    return s


def draw_27_tuareg_silver_cross():
    """Moroccan Tuareg Silver Cross Pendant — Saharan Agadez compass-cross talisman on cord."""
    s = []
    page_frame(s, style=3)
    # Beaded leather neck cord draping from top corners to pendant bail
    s.extend(open_curve([(86, 54), (176, 152), (274, 198)], sw=4.0))
    s.extend(open_curve([(514, 54), (424, 152), (326, 198)], sw=4.0))
    for bx, by in ((144, 118), (192, 160), (242, 186), (456, 118), (408, 160), (358, 186)):
        s.append(oval(bx, by, 14, 14, fill="white", sw=2.8))
    # Iconic large circular Tuareg top ring (bail)
    s.append(oval(300, 212, 54, 54, fill="white", sw=4.2))
    s.append(oval(300, 212, 32, 32, fill="white", sw=3.2))
    # Classic Agadez Southern Cross silhouette (diamond center, 3 spiked arms, long dagger tail!)
    s.append(poly([
        (300, 260), (344, 336), (476, 368), (426, 396), (476, 424),
        (344, 456), (336, 514), (300, 706), (264, 514), (256, 456),
        (124, 424), (174, 396), (124, 368), (256, 336)
    ], fill="white", sw=4.4))
    # Central engraved lozenge shield & compass star
    s.append(poly([(300, 314), (374, 396), (300, 478), (226, 396)], fill="white", sw=3.4))
    s.append(poly(star_pts(300, 396, 42, 18, 4), fill="white", sw=2.8))
    s.append(oval(300, 396, 14, 14, fill="white", sw=2.4))
    # Engraved Saharan chevrons down vertical blade
    s.append(line(300, 478, 300, 680, sw=2.6))
    for cy in (524, 568, 612):
        s.append(line(276, cy, 300, cy + 20, sw=2.4))
        s.append(line(324, cy, 300, cy + 20, sw=2.4))
    # Desert stars flanking lower pendant
    for sx, sy in ((116, 566), (484, 566)):
        s.append(poly(star_pts(sx, sy, 28, 12, 8), fill="white", sw=2.6))
    return s


def draw_28_ethiopian_jebena_coffee():
    """Ethiopian Jebena Clay Coffee Pot — spherical long-necked clay brewer with tiny cups."""
    s = []
    page_frame(s, style=2)
    # Woven colorful grass mat table tray (Rekebot)
    s.append(rrect(66, 654, 468, 48, 14, fill="white", sw=4.0))
    for tx in range(104, 504, 44):
        s.append(poly([(tx - 16, 678), (tx, 662), (tx + 16, 678), (tx, 694)], fill="white", sw=2.2))
    # Woven circular straw coil stand (Matot) holding round bottom of Jebena!
    s.append(rrect(176, 616, 152, 42, 12, fill="white", sw=3.8))
    for sx in range(194, 316, 22):
        s.append(line(sx, 618, sx + 8, 656, sw=2.4))
    # Curving high clay handle (left side)
    s.append(smooth_poly([
        (232, 314), (112, 336), (86, 444), (144, 514), (164, 492),
        (118, 434), (138, 362), (234, 340)
    ], fill="white", sw=4.0))
    # Slender upturned clay pouring spout (right side)
    s.append(smooth_poly([
        (336, 466), (424, 394), (440, 356), (416, 348), (386, 396), (318, 434)
    ], fill="white", sw=3.8))
    # Iconic long narrow vertical neck & conical woven straw stopper lid!
    s.append(poly([(228, 166), (276, 166), (288, 386), (216, 386)], fill="white", sw=4.2))
    s.append(rrect(214, 152, 76, 24, 10, fill="white", sw=3.6))
    s.append(poly([(220, 152), (252, 92), (284, 152)], fill="white", sw=3.6))
    s.append(oval(252, 86, 10, 10, fill="white", sw=2.8))
    # Spherical black-clay Jebena belly
    s.append(oval(252, 504, 124, 122, fill="white", sw=4.4))
    # Carved decorative band around belly & neck collar
    s.append(rrect(134, 488, 236, 38, 8, fill="white", sw=3.0))
    for dx in range(162, 352, 36):
        s.append(oval(dx, 507, 10, 10, fill="white", sw=2.2))
    s.append(rrect(218, 256, 68, 22, 6, fill="white", sw=2.8))
    # Two traditional handleless Ethiopian porcelain coffee cups (Cini) & rising aroma wisps
    for cx in (418, 492):
        s.append(poly([(cx - 32, 588), (cx + 32, 588), (cx + 22, 654), (cx - 22, 654)], fill="white", sw=3.6))
        s.append(line(cx - 28, 610, cx + 28, 610, sw=2.2))
        s.extend(open_curve([(cx, 574), (cx - 12, 542), (cx + 10, 510)], sw=2.4))
    # Scattered roasted coffee beans & leaves
    for bx, by in ((98, 636), (138, 640), (356, 638)):
        s.append(rot_oval(bx, by, 14, 9, 24, fill="white", sw=2.4))
        s.append(line(bx - 10, by - 4, bx + 10, by + 4, sw=1.8))
    return s


def draw_29_african_kalimba_piano():
    """West African Kalimba Thumb Piano — carved wooden soundbox with metal tines."""
    s = []
    page_frame(s, style=1)
    # Musical notes floating playfully above top edge
    for nx, ny in ((124, 122), (464, 114)):
        s.append(oval(nx, ny + 32, 16, 12, fill="white", sw=3.0))
        s.append(line(nx + 14, ny + 30, nx + 14, ny - 18, sw=3.2))
        s.append(poly([(nx + 14, ny - 18), (nx + 42, ny - 8), (nx + 42, ny + 10), (nx + 14, ny)], fill="white", sw=2.8))
    # Carved hardwood tapered rectangular Kalimba resonator body
    s.append(smooth_poly([
        (146, 146), (454, 146), (484, 344), (468, 646),
        (414, 714), (186, 714), (132, 646), (116, 344)
    ], fill="white", sw=4.6))
    # Decorative inner wood frame inlay
    s.append(smooth_poly([
        (168, 170), (432, 170), (456, 348), (442, 630),
        (398, 688), (202, 688), (158, 630), (144, 348)
    ], fill="white", sw=2.6))
    # Large circular central acoustic sound hole with carved rosette ring!
    s.append(oval(300, 498, 92, 92, fill="white", sw=3.8))
    s.append(oval(300, 498, 64, 64, fill="white", sw=3.2))
    for i in range(12):
        ang = i * 30
        px, py = pt(300, 498, 78, ang)
        s.append(oval(px, py, 8, 8, fill="white", sw=2.0))
    # Wooden bridge bolster bar & stainless pressure bar at top
    s.append(rrect(164, 214, 272, 24, 8, fill="white", sw=3.6))
    s.append(rrect(176, 256, 248, 22, 8, fill="white", sw=3.6))
    for sx in (188, 300, 412):
        s.append(oval(sx, 226, 7, 7, fill="white", sw=2.2))
    # 9 graduated spring-steel thumb tines (longest in center, stepping shorter outward!)
    tine_lengths = (144, 176, 208, 240, 272, 240, 208, 176, 144)
    for idx, tlen in enumerate(tine_lengths):
        tx = 196 + idx * 26
        s.append(rrect(tx - 8, 198, 16, tlen, 7, fill="white", sw=2.8))
        # Curved thumb-tip highlight
        s.append(line(tx - 5, 198 + tlen - 18, tx + 5, 198 + tlen - 18, sw=2.0))
    # Carved geometric tribal band along bottom rim
    s.append(rrect(204, 622, 192, 42, 8, fill="white", sw=2.8))
    for gx in (228, 264, 300, 336, 372):
        s.append(poly([(gx - 14, 643), (gx, 626), (gx + 14, 643), (gx, 660)], fill="white", sw=2.4))
    return s


def draw_30_savanna_baobab_village():
    """Savanna Baobab Village Sunset — ancient bottle-trunked Baobab framing clay huts."""
    s = []
    page_frame(s, style=1)
    # Giant low African sunset disk behind tree
    s.append(oval(300, 424, 168, 168, fill="white", sw=3.4))
    # Rolling savanna horizon hills
    s.extend(open_curve([(50, 566), (176, 536), (300, 558), (424, 536), (550, 566)], sw=3.4))
    s.append(line(50, 694, 550, 694, sw=3.6))
    # Iconic massive bottle-shaped ancient Baobab trunk & root-like sky branches!
    s.append(smooth_poly([
        (216, 654), (242, 484), (244, 366), (156, 286), (126, 256), (156, 256),
        (254, 314), (284, 214), (316, 214), (346, 314), (444, 256), (474, 256),
        (444, 286), (356, 366), (358, 484), (384, 654)
    ], fill="white", sw=4.4))
    # Vertical bark lines & hollow knot on massive trunk
    s.extend(open_curve([(278, 396), (272, 514), (264, 634)], sw=2.4))
    s.extend(open_curve([(322, 396), (328, 514), (336, 634)], sw=2.4))
    s.append(oval(300, 504, 18, 28, fill="white", sw=2.6))
    # Clustered fluffy umbrella foliage clouds atop Baobab branches
    for fx, fy, rx, ry in ((144, 224, 78, 46), (232, 164, 86, 52), (356, 160, 88, 52), (456, 224, 78, 46), (300, 128, 82, 46)):
        s.append(oval(fx, fy, rx, ry, fill="white", sw=3.6))
    # Two charming traditional thatched village huts flanking Baobab trunk!
    for hx in (126, 474):
        s.append(rrect(hx - 48, 604, 96, 88, 6, fill="white", sw=3.6))
        s.append(poly([(hx - 64, 608), (hx, 526), (hx + 64, 608)], fill="white", sw=3.8))
        s.append(line(hx - 36, 574, hx + 36, 574, sw=2.2))
        s.append(smooth_poly([(hx - 18, 692), (hx - 18, 640), (hx, 628), (hx + 18, 640), (hx + 18, 692)], fill="white", sw=3.0))
    # Winding dirt path in foreground
    s.extend(open_curve([(266, 694), (294, 720), (260, 744)], sw=2.6))
    s.extend(open_curve([(334, 694), (356, 720), (324, 744)], sw=2.6))
    return s


# === EUROPEAN FOLK CRAFTS (31–40) ===

def draw_31_swedish_dala_horse():
    """Swedish Painted Dala Wooden Horse — charming carved folk horse with floral saddle."""
    s = []
    page_frame(s, style=2)
    # Folk wooden pedestal base with Scandinavian heart border
    s.append(rrect(88, 668, 424, 42, 12, fill="white", sw=4.0))
    for bx in range(134, 480, 56):
        s.append(oval(bx, 689, 10, 10, fill="white", sw=2.4))
    # Rear legs (behind front pair)
    s.append(poly([(186, 476), (232, 476), (222, 668), (186, 668)], fill="white", sw=3.8))
    s.append(poly([(386, 476), (432, 476), (442, 668), (402, 668)], fill="white", sw=3.8))
    # Iconic solid curved-neck Swedish Dala wooden horse silhouette!
    s.append(smooth_poly([
        (134, 212), (176, 174), (226, 206), (252, 314), (344, 336),
        (444, 344), (484, 426), (464, 514), (382, 514), (218, 514),
        (154, 476), (136, 376), (144, 276), (92, 266), (88, 224)
    ], fill="white", sw=4.4))
    # Pointed carved wooden ears on crest
    s.append(poly([(156, 186), (176, 126), (206, 186)], fill="white", sw=3.8))
    s.append(poly([(186, 188), (210, 136), (226, 198)], fill="white", sw=3.4))
    # Front stout carved wooden legs
    s.append(poly([(154, 464), (208, 464), (196, 668), (156, 668)], fill="white", sw=4.2))
    s.append(poly([(416, 464), (470, 464), (484, 668), (440, 668)], fill="white", sw=4.2))
    # Cute painted eye, bridle strap & collar harness
    s.append(oval(146, 226, 9, 10, fill="white", sw=2.8))
    s.append(oval(144, 226, 4, 5, fill="black", sw=1.4))
    s.append(line(98, 236, 138, 272, sw=3.0))
    s.extend(open_curve([(146, 346), (196, 366), (246, 336)], sw=3.6))
    # Classic Kurbits floral saddle cloth & scalloped folk scrolls on side!
    s.append(smooth_poly([(246, 338), (394, 344), (404, 476), (322, 496), (240, 476)], fill="white", sw=3.6))
    s.append(smooth_poly([(264, 356), (376, 360), (384, 456), (322, 472), (258, 456)], fill="white", sw=2.6))
    flower_blossom(s, 322, 412, 32, count=6, r_center=10, sw=2.6)
    # Scalloped folk petals along neck & flank
    for ny in (272, 304, 336):
        s.append(oval(216, ny, 14, 10, fill="white", sw=2.4))
    flower_blossom(s, 428, 422, 22, count=5, r_center=7, sw=2.4)
    # Floating Scandinavian folk stars above back
    s.append(poly(star_pts(354, 206, 28, 12, 6), fill="white", sw=2.8))
    s.append(poly(star_pts(446, 256, 22, 9, 6), fill="white", sw=2.6))
    return s


def draw_32_scottish_bagpipes():
    """Scottish Highland Bagpipes & Tartan — tartan-draped bagpipes with 3 drones & thistle."""
    s = []
    page_frame(s, style=1)
    # Three long upright turned wooden drone pipes fanning upward-right!
    drones = [
        ((232, 376), (176, 114)),  # Bass drone (tallest left)
        ((290, 366), (294, 144)),  # Tenor drone 1
        ((348, 384), (416, 184)),  # Tenor drone 2
    ]
    for (x0, y0), (x1, y1) in drones:
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy)
        nx, ny = -dy / L * 11, dx / L * 11
        s.append(poly([(x0 + nx, y0 + ny), (x0 - nx, y0 - ny), (x1 - nx, y1 - ny), (x1 + nx, y1 + ny)], fill="white", sw=3.6))
        # Flared ivory drone bell cap at top
        s.append(poly([
            (x1 + nx * 1.9, y1 + ny * 1.9), (x1 - nx * 1.9, y1 - ny * 1.9),
            (x1 - dx * 0.14 - nx * 1.1, y1 - dy * 0.14 - ny * 1.1),
            (x1 - dx * 0.14 + nx * 1.1, y1 - dy * 0.14 + ny * 1.1)
        ], fill="white", sw=3.4))
        # Decorative ivory tuning ferrule mid-pipe
        mx, my = (x0 + x1) * 0.52, (y0 + y1) * 0.52
        s.append(oval(mx, my, 16, 16, fill="white", sw=2.8))
    # Silken drone cords & tassels linking all three pipes!
    s.extend(open_curve([(202, 224), (254, 276), (292, 246), (344, 294), (386, 270)], sw=3.2))
    for tx, ty in ((254, 276), (344, 294)):
        s.append(poly([(tx - 12, ty), (tx + 12, ty), (tx + 16, ty + 42), (tx - 16, ty + 42)], fill="white", sw=2.6))
    # Blowpipe (top-left) & melody chanter pipe with finger holes (bottom-right)
    s.append(poly([(146, 396), (232, 434), (222, 456), (136, 418)], fill="white", sw=3.6))
    s.append(poly([(392, 486), (518, 668), (492, 686), (368, 504)], fill="white", sw=3.8))
    for i in range(5):
        fx = 414 + i * 19
        fy = 532 + i * 28
        s.append(oval(fx, fy, 6, 6, fill="white", sw=2.2))
    # Plump curved Highland tartan bagpipe air-bag!
    s.append(smooth_poly([
        (164, 476), (224, 386), (368, 376), (446, 444),
        (434, 558), (336, 606), (186, 594), (136, 536)
    ], fill="white", sw=4.4))
    # Bold Scottish tartan plaid weave lines across bag!
    for tx in (210, 266, 322, 378):
        s.append(line(tx, 392, tx, 592, sw=2.4))
    for ty in (444, 496, 548):
        s.append(line(156, ty, 434, ty, sw=2.4))
    # Decorative Scottish Thistle emblem bottom-left
    s.append(oval(146, 674, 32, 26, fill="white", sw=3.4))
    s.append(poly([(124, 654), (134, 622), (146, 648), (158, 622), (168, 654)], fill="white", sw=3.0))
    s.append(line(146, 700, 146, 738, sw=3.4))
    return s


def draw_33_dutch_wooden_clogs():
    """Dutch Wooden Clogs & Tulips — pair of carved Klompen clogs brimming with tulips."""
    s = []
    page_frame(s, style=2)
    # Charming cobblestone mat ground line
    s.append(line(62, 694, 538, 694, sw=3.8))
    # Blooming Dutch tulips rising out of both wooden clogs!
    tulips = [(146, 256, -12), (224, 212, 4), (302, 276, 14), (398, 224, -8), (476, 272, 16)]
    for tx, ty, tilt in tulips:
        # Stem into clogs
        base_x = 204 if tx < 320 else 418
        s.extend(open_curve([(base_x, 486), ((base_x + tx) * 0.5, 386), (tx, ty + 44)], sw=3.8))
        # Sweeping tulip leaves
        s.append(smooth_poly([(base_x, 484), (tx - 38, 404), (tx - 24, 344), (base_x + 12, 444)], fill="white", sw=3.0))
        # Iconic cup-shaped 3-petal Dutch tulip flower!
        s.append(smooth_poly([
            (tx - 36, ty - 28), (tx - 16, ty - 44), (tx, ty - 18), (tx + 16, ty - 44),
            (tx + 36, ty - 28), (tx + 34, ty + 28), (tx, ty + 48), (tx - 34, ty + 28)
        ], fill="white", sw=3.6))
        s.append(smooth_poly([(tx - 14, ty - 22), (tx, ty - 48), (tx + 14, ty - 22), (tx, ty + 32)], fill="white", sw=2.8))
    # LEFT WOODEN CLOG (pointing left, foreground left)
    s.append(smooth_poly([
        (292, 496), (298, 624), (272, 686), (112, 686),
        (68, 646), (72, 594), (138, 566), (174, 496)
    ], fill="white", sw=4.4))
    s.append(oval(232, 496, 58, 20, fill="white", sw=3.4))
    # Painted windmill/floral motif on left clog side
    s.append(rrect(152, 606, 98, 44, 10, fill="white", sw=2.6))
    flower_blossom(s, 200, 628, 16, count=6, r_center=5, sw=2.0)
    # RIGHT WOODEN CLOG (pointing right, slightly behind & angled)
    s.append(smooth_poly([
        (308, 514), (426, 514), (464, 580), (528, 604),
        (534, 654), (490, 692), (328, 692), (304, 634)
    ], fill="white", sw=4.4))
    s.append(oval(368, 514, 58, 20, fill="white", sw=3.4))
    s.append(rrect(350, 616, 98, 44, 10, fill="white", sw=2.6))
    flower_blossom(s, 398, 638, 16, count=6, r_center=5, sw=2.0)
    return s


def draw_34_black_forest_cuckoo_clock():
    """German Black Forest Cuckoo Clock — carved chalet wall clock with pinecones & bird."""
    s = []
    page_frame(s, style=1)
    # Hanging brass chains & dangling carved pinecone weights + maple-leaf pendulum!
    for cx, cy in ((204, 654), (396, 654)):
        s.append(line(cx, 504, cx, cy - 36, sw=3.2))
        s.append(smooth_poly([(cx, cy - 36), (cx - 28, cy - 6), (cx - 22, cy + 48), (cx, cy + 68), (cx + 22, cy + 48), (cx + 28, cy - 6)], fill="white", sw=3.6))
        for py in (cy - 10, cy + 14, cy + 36):
            s.append(line(cx - 20, py, cx + 20, py, sw=2.2))
    # Central swinging carved-leaf pendulum
    s.append(line(300, 504, 300, 646, sw=3.6))
    s.append(smooth_poly([(300, 636), (264, 676), (300, 728), (336, 676)], fill="white", sw=3.6))
    s.append(line(300, 648, 300, 712, sw=2.2))
    # Carved chalet house wooden body
    s.append(poly([(154, 274), (300, 126), (446, 274), (434, 514), (166, 514)], fill="white", sw=4.2))
    # Scalloped alpine timber eaves & overhanging gabled roof!
    s.append(poly([(106, 294), (300, 96), (494, 294), (470, 316), (300, 144), (130, 316)], fill="white", sw=4.4))
    # Carved deer-antler / oak-leaf crest atop roof peak
    for sign in (-1, 1):
        s.append(rot_oval(300 + sign * 38, 114, 28, 14, sign * -30, fill="white", sw=3.0))
    s.append(oval(300, 88, 16, 16, fill="white", sw=3.0))
    # Open little arched Cuckoo Doorway + cheerful wooden cuckoo bird popping out!
    s.append(smooth_poly([(264, 278), (264, 214), (300, 192), (336, 214), (336, 278)], fill="white", sw=3.4))
    # Open miniature hinged shutters flanking doorway
    s.append(rrect(226, 218, 34, 60, 4, fill="white", sw=2.8))
    s.append(rrect(340, 218, 34, 60, 4, fill="white", sw=2.8))
    # Cute popping cuckoo bird
    s.append(oval(300, 250, 22, 18, fill="white", sw=3.0))
    s.append(oval(300, 226, 15, 14, fill="white", sw=3.0))
    s.append(poly([(292, 228), (308, 228), (300, 240)], fill="white", sw=2.4))
    # Large classic circular Roman-numeral clock face!
    s.append(oval(300, 396, 98, 98, fill="white", sw=4.2))
    s.append(oval(300, 396, 78, 78, fill="white", sw=2.6))
    for i in range(12):
        ang = i * 30 - 90
        p0 = pt(300, 396, 62, ang)
        p1 = pt(300, 396, 76, ang)
        s.append(line(p0[0], p0[1], p1[0], p1[1], sw=3.0 if i % 3 == 0 else 2.2))
    # Ornate hands set to 10:10
    s.append(line(300, 396, 258, 366, sw=4.8))
    s.append(line(300, 396, 348, 356, sw=3.6))
    s.append(oval(300, 396, 10, 10, fill="white", sw=3.0))
    # Carved oak leaves adorning lower clock cheeks
    for sign in (-1, 1):
        s.append(rot_oval(300 + sign * 116, 466, 34, 18, sign * 28, fill="white", sw=3.0))
    return s


def draw_35_spanish_flamenco_fan():
    """Spanish Flamenco Fan & Castanets — lace-edged Andalusian fan, rose & castanets."""
    s = []
    page_frame(s, style=3)
    # Tilted scalloped Spanish lace Abanico fan in upper half!
    px, py = 300, 458
    outer_pts = []
    for i in range(13):
        ang = 210 + i * 10.0
        outer_pts.append(pt(px, py, 266 if i % 2 == 0 else 250, ang))
    inner_pts = [pt(px, py, 118, 210 + i * 10.0) for i in range(12, -1, -1)]
    s.append(poly(outer_pts + inner_pts, fill="white", sw=4.2))
    for i in range(13):
        ang = 210 + i * 10.0
        p0 = pt(px, py, 12, ang)
        p1 = pt(px, py, 118, ang)
        s.append(line(p0[0], p0[1], p1[0], p1[1], sw=2.6))
        if i in (0, 12):
            p2 = pt(px, py, 266, ang)
            s.append(line(p0[0], p0[1], p2[0], p2[1], sw=4.8))
    # Andalusian scalloped lace border & polka-dots across fan!
    for i in range(11):
        ang = 215 + i * 11.0
        lx, ly = pt(px, py, 222, ang)
        s.append(oval(lx, ly, 15, 15, fill="white", sw=2.4))
        dx, dy = pt(px, py, 168, ang)
        s.append(oval(dx, dy, 10, 10, fill="white", sw=2.2))
    s.append(oval(px, py, 18, 18, fill="white", sw=3.4))
    # Lush Andalusian Flamenco Rose nestled at fan pivot
    for i in range(7):
        ang = i * (360.0 / 7.0)
        rx, ry = pt(156, 524, 34, ang)
        s.append(oval(rx, ry, 24, 24, fill="white", sw=3.0))
    s.append(oval(156, 524, 24, 24, fill="white", sw=3.2))
    s.extend(open_curve([(146, 524), (156, 512), (168, 524), (156, 536)], sw=2.4))
    # Pair of ribbon-tied wooden Spanish Castanets in lower-right foreground!
    s.extend(open_curve([(296, 534), (364, 574), (424, 554), (464, 604)], sw=3.6))
    for cx, cy, tilt in ((336, 636, -18), (456, 644, 18)):
        s.append(rot_oval(cx, cy, 52, 62, tilt, fill="white", sw=4.2))
        s.append(rot_oval(cx, cy + 6, 36, 44, tilt, fill="white", sw=2.6))
        s.append(oval(cx, cy - 52, 16, 12, fill="white", sw=3.0))
    return s


def draw_36_swiss_alpine_cowbell():
    """Swiss Alpine Cowbell & Edelweiss — embroidered leather strap holding bronze bell."""
    s = []
    page_frame(s, style=1)
    # Broad ornate embroidered Swiss Alpine leather belt strap descending from top!
    s.append(rrect(214, 68, 172, 276, 16, fill="white", sw=4.4))
    s.append(rrect(232, 86, 136, 240, 10, fill="white", sw=2.8))
    # Classic Swiss cross & floral embroidery stitched on leather strap
    s.append(rrect(282, 114, 36, 86, 4, fill="white", sw=3.0))
    s.append(rrect(257, 139, 86, 36, 4, fill="white", sw=3.0))
    for by in (238, 286):
        s.append(poly([(300, by - 16), (324, by), (300, by + 16), (276, by)], fill="white", sw=2.6))
    # Heavy brass buckle clasp joining strap to bell
    s.append(rrect(194, 314, 212, 52, 14, fill="white", sw=4.2))
    s.append(rrect(216, 326, 168, 28, 8, fill="white", sw=2.6))
    # Iconic hammered bronze Swiss Alpine Cowbell (Trychel) body!
    s.append(smooth_poly([
        (174, 366), (426, 366), (464, 514), (434, 646),
        (300, 676), (166, 646), (136, 514)
    ], fill="white", sw=4.6))
    # Hanging metal clapper ball beneath bell mouth
    s.append(oval(300, 678, 32, 30, fill="white", sw=4.0))
    # Embossed mountain peaks & alpine border band across bell front
    s.append(rrect(164, 424, 272, 168, 14, fill="white", sw=3.0))
    s.append(poly([(174, 578), (242, 466), (306, 542), (366, 456), (426, 578)], fill="white", sw=3.2))
    # Iconic fuzzy white Swiss Edelweiss star flowers flanking bell!
    for ex, ey in ((104, 242), (496, 242), (102, 654), (498, 654)):
        s.append(poly(star_pts(ex, ey, 42, 15, 9), fill="white", sw=3.0))
        s.append(oval(ex, ey, 12, 12, fill="white", sw=2.4))
    return s


def draw_37_irish_celtic_harp():
    """Irish Celtic Claddagh Harp — curved wooden Gaelic pillar harp with shamrocks."""
    s = []
    page_frame(s, style=2)
    # Ornate carved wooden curved harmonic neck (top S-scroll of Gaelic harp!)
    s.append(smooth_poly([
        (132, 174), (192, 126), (274, 152), (344, 224), (446, 242),
        (466, 288), (340, 276), (262, 206), (186, 186), (156, 214)
    ], fill="white", sw=4.2))
    # Bowed carved forepillar (left curved post)
    s.append(smooth_poly([
        (134, 184), (176, 198), (146, 396), (176, 594), (244, 676),
        (194, 706), (118, 606), (98, 396)
    ], fill="white", sw=4.4))
    # Tapered soundbox body (right diagonal column)
    s.append(poly([(414, 266), (466, 278), (346, 706), (214, 706)], fill="white", sw=4.4))
    # Carved circular soundholes along soundbox
    for sx, sy, sr in ((384, 386, 16), (356, 476, 20), (324, 574, 24)):
        s.append(oval(sx, sy, sr, sr, fill="white", sw=2.8))
    # Pedestal base foot
    s.append(rrect(176, 686, 208, 34, 12, fill="white", sw=4.0))
    # 10 crisp taut golden harp strings spanning neck to soundbox!
    for i in range(10):
        t = i / 9.0
        tx = 186 + t * 224
        ty = 186 + 76 * t + 14 * math.sin(math.pi * t)
        bx = 224 + t * 184
        by = 674 - t * 384
        s.append(line(tx, ty, bx, by, sw=2.4))
        s.append(oval(tx, ty - 14, 5, 5, fill="white", sw=2.0))
    # Lucky 3-leaf Irish Shamrocks adorning corners
    for sx, sy in ((468, 126), (112, 682), (476, 654)):
        for ang in (-90, 30, 150):
            px, py = pt(sx, sy, 18, ang)
            s.append(oval(px, py, 16, 16, fill="white", sw=2.8))
        s.append(line(sx, sy + 14, sx + 8, sy + 44, sw=3.2))
    return s


def draw_38_ukrainian_pysanka_eggs():
    """Ukrainian Pysanka Painted Eggs Basket — woven basket cradling 3 geometric eggs."""
    s = []
    page_frame(s, style=3)
    # High braided willow basket handle arching over eggs
    h_out = [(300 + 228 * math.cos(math.radians(a)), 460 + 356 * math.sin(math.radians(a))) for a in range(186, 355, 8)]
    h_in = [(300 + 204 * math.cos(math.radians(a)), 460 + 332 * math.sin(math.radians(a))) for a in range(354, 185, -8)]
    s.append(poly(h_out + h_in, fill="white", sw=3.8))
    for a in range(198, 344, 14):
        p0 = (300 + 204 * math.cos(math.radians(a)), 460 + 332 * math.sin(math.radians(a)))
        p1 = (300 + 228 * math.cos(math.radians(a + 6)), 460 + 356 * math.sin(math.radians(a + 6)))
        s.append(line(p0[0], p0[1], p1[0], p1[1], sw=2.4))
    # Three giant ornate Pysanka eggs nestled inside basket!
    # Left tilted egg (star & band pattern)
    s.append(rot_oval(184, 366, 78, 114, -18, fill="white", sw=4.2))
    s.append(poly(star_pts(184, 366, 36, 14, 8), fill="white", sw=2.6))
    s.append(oval(184, 366, 12, 12, fill="white", sw=2.2))
    # Right tilted egg (chevron & diamond folk motif)
    s.append(rot_oval(416, 366, 78, 114, 18, fill="white", sw=4.2))
    for dy in (326, 376, 424):
        s.append(poly([(416, dy - 18), (444, dy), (416, dy + 18), (388, dy)], fill="white", sw=2.6))
    # Hero center upright Pysanka egg!
    s.append(oval(300, 336, 94, 134, fill="white", sw=4.6))
    s.append(rrect(210, 308, 180, 56, 6, fill="white", sw=3.0))
    for dx in (238, 280, 320, 362):
        s.append(poly([(dx - 16, 336), (dx, 314), (dx + 16, 336), (dx, 358)], fill="white", sw=2.4))
    s.append(poly(star_pts(300, 256, 30, 12, 8), fill="white", sw=2.6))
    s.append(poly(star_pts(300, 412, 30, 12, 8), fill="white", sw=2.6))
    # Woven Easter basket base & scalloped embroidered linen cloth rim!
    s.append(smooth_poly([
        (76, 466), (524, 466), (484, 654), (424, 712), (176, 712), (116, 654)
    ], fill="white", sw=4.4))
    # Woven wicker criss-cross basket bands
    for wy in (548, 608, 666):
        s.append(line(100 + (wy - 548) * 0.25, wy, 500 - (wy - 548) * 0.25, wy, sw=2.8))
    for wx in (164, 232, 300, 368, 436):
        s.append(line(wx, 514, wx, 706, sw=2.6))
    # Draped scalloped embroidered Rushnyk cloth overhanging rim
    s.append(poly([
        (68, 456), (532, 456), (532, 514), (464, 536), (382, 514),
        (300, 542), (218, 514), (136, 536), (68, 514)
    ], fill="white", sw=3.6))
    for fx in (136, 218, 300, 382, 464):
        s.append(oval(fx, 488, 12, 12, fill="white", sw=2.4))
    return s


def draw_39_italian_gondola_prow():
    """Italian Gondola Prow & Venetian Oar — iconic curved iron ferro prow & canal poles."""
    s = []
    page_frame(s, style=1)
    # Venetian striped mooring poles (Pali da Casada) rising behind canal!
    for px, top_y in ((104, 152), (486, 184)):
        s.append(rrect(px - 22, top_y, 44, 444, 8, fill="white", sw=3.6))
        s.append(oval(px, top_y, 26, 20, fill="white", sw=3.4))
        for sy in range(top_y + 38, top_y + 390, 56):
            s.append(line(px - 22, sy, px + 22, sy + 28, sw=2.8))
    # Distant Venetian arched Rialto bridge & sunset crescent
    s.append(arc(300, 386, 174, 108, 195, 345, sw=3.6))
    s.append(arc(300, 386, 134, 72, 195, 345, sw=2.8))
    s.append(oval(392, 144, 38, 38, fill="white", sw=3.0))
    # Long diagonal wooden Venetian Gondola Oar (Remo)
    s.append(poly([(86, 122), (108, 114), (376, 566), (358, 574)], fill="white", sw=3.4))
    s.append(smooth_poly([(76, 86), (112, 74), (138, 174), (102, 188)], fill="white", sw=3.6))
    # Sweeping glossy black Venetian Gondola bow hull floating across lower third!
    s.append(smooth_poly([
        (114, 526), (264, 558), (536, 556), (514, 654), (176, 654), (118, 594)
    ], fill="white", sw=4.6))
    # Cushioned velvet passenger seat deck & carved wooden horse-head trim
    s.append(rrect(324, 504, 186, 56, 14, fill="white", sw=3.6))
    s.append(rrect(356, 478, 124, 30, 10, fill="white", sw=3.0))
    # Iconic curved silver iron Venetian Ferro prow ornament (6 teeth representing Venice's 6 districts!)
    s.append(smooth_poly([
        (134, 536), (112, 424), (118, 296), (176, 212), (242, 232),
        (222, 286), (172, 292), (156, 376), (176, 524)
    ], fill="white", sw=4.4))
    # 6 iconic projecting teeth along front edge of the Ferro!
    for i in range(6):
        ty = 324 + i * 28
        s.append(rrect(164, ty, 52, 16, 4, fill="white", sw=3.0))
    # Gentle shimmering Venetian lagoon canal waves in foreground
    for wy in (654, 696, 734):
        s.extend(open_curve([
            (54, wy), (136, wy - 14), (218, wy + 14), (300, wy - 14),
            (382, wy + 14), (464, wy - 14), (546, wy)
        ], sw=3.2))
    return s


def draw_40_greek_olive_lyre():
    """Greek Olive Wreath & Lyre — classical Apollo tortoise-shell lyre framed by olive branches."""
    s = []
    page_frame(s, style=2)
    # Symmetrical Greek olive-branch wreath curving around the lyre!
    for sign in (-1, 1):
        s.extend(open_curve([
            (300 + sign * 24, 686), (300 + sign * 168, 624),
            (300 + sign * 214, 424), (300 + sign * 176, 198), (300 + sign * 74, 102)
        ], sw=3.8))
        leaf_nodes = [(192, 578, -42), (216, 466, -24), (212, 344, -8), (186, 224, 18), (124, 144, 42)]
        for lx_off, ly, tilt in leaf_nodes:
            lx = 300 + sign * lx_off
            s.append(rot_oval(lx - sign * 26, ly - 10, 28, 12, sign * (tilt - 20), fill="white", sw=2.6))
            s.append(rot_oval(lx + sign * 18, ly + 10, 26, 11, sign * (tilt + 30), fill="white", sw=2.6))
            s.append(oval(lx, ly + 22, 8, 11, fill="white", sw=2.2))
    # Classical Greek Lyre curved S-arms (horns)
    for sign in (-1, 1):
        s.append(smooth_poly([
            (300 + sign * 76, 466), (300 + sign * 136, 376), (300 + sign * 144, 246),
            (300 + sign * 102, 168), (300 + sign * 68, 192), (300 + sign * 104, 256),
            (300 + sign * 98, 366), (300 + sign * 48, 456)
        ], fill="white", sw=4.2))
    # Horizontal top crossbar (Zygon) with tuning pegs
    s.append(rrect(176, 206, 248, 28, 10, fill="white", sw=3.8))
    for sx in (224, 254, 284, 316, 346, 376):
        s.append(oval(sx, 196, 7, 10, fill="white", sw=2.4))
        s.append(line(sx, 234, sx, 514, sw=2.4))
    # Rounded classical tortoise-shell soundbox base
    s.append(smooth_poly([
        (204, 466), (396, 466), (414, 566), (366, 646),
        (234, 646), (186, 566)
    ], fill="white", sw=4.4))
    # Tailpiece bridge & classical Greek key meander band
    s.append(rrect(224, 504, 152, 26, 8, fill="white", sw=3.2))
    s.append(oval(300, 586, 48, 38, fill="white", sw=2.8))
    s.append(oval(300, 586, 22, 18, fill="white", sw=2.2))
    return s


# === AMERICAS & INDIGENOUS TRADITIONS (41–50) ===

def draw_41_woodland_dreamcatcher():
    """Feathered Woodland Dreamcatcher — woven willow hoop web hung with 5 beaded feathers."""
    s = []
    page_frame(s, style=3)
    # Hanging loop at top
    s.append(oval(300, 76, 20, 24, fill="none", sw=4.0))
    # Main willow hoop ring
    cx, cy = 300, 294
    s.append(oval(cx, cy, 184, 184, fill="white", sw=4.6))
    s.append(oval(cx, cy, 162, 162, fill="white", sw=3.6))
    # Wrapped leather lace ticks around hoop rim
    for i in range(24):
        ang = i * 15
        p0 = pt(cx, cy, 162, ang)
        p1 = pt(cx, cy, 184, ang + 4)
        s.append(line(p0[0], p0[1], p1[0], p1[1], sw=2.4))
    # Sacred concentric woven spiderweb inside hoop!
    rings = [160, 122, 86, 52, 24]
    for r_idx in range(len(rings) - 1):
        r_out, r_in = rings[r_idx], rings[r_idx + 1]
        offset = (r_idx % 2) * 15
        for i in range(12):
            a0 = i * 30 + offset
            a1 = (i + 1) * 30 + offset
            am = (a0 + a1) * 0.5
            p0 = pt(cx, cy, r_out, a0)
            pm = pt(cx, cy, r_in, am)
            p1 = pt(cx, cy, r_out, a1)
            s.append(line(p0[0], p0[1], pm[0], pm[1], sw=2.4))
            s.append(line(pm[0], pm[1], p1[0], p1[1], sw=2.4))
    # Central turquoise stone bead & 4 directional web beads
    s.append(oval(cx, cy, 22, 22, fill="white", sw=3.4))
    for ang in (0, 90, 180, 270):
        bx, by = pt(cx, cy, 102, ang)
        s.append(oval(bx, by, 10, 10, fill="white", sw=2.4))
    # 5 Hanging beaded eagle feathers dangling gracefully below hoop!
    feathers = [
        (134, 418, 566), (212, 464, 624), (300, 478, 666),
        (388, 464, 624), (466, 418, 566)
    ]
    for fx, y_top, y_mid in feathers:
        s.append(line(fx, y_top, fx, y_mid - 42, sw=3.0))
        s.append(oval(fx, y_mid - 58, 12, 14, fill="white", sw=2.8))
        s.append(oval(fx, y_mid - 34, 10, 12, fill="white", sw=2.6))
        # Plump notched eagle feather blade
        s.append(smooth_poly([
            (fx, y_mid - 22), (fx - 26, y_mid + 24), (fx - 22, y_mid + 64),
            (fx, y_mid + 84), (fx + 22, y_mid + 64), (fx + 26, y_mid + 24)
        ], fill="white", sw=3.4))
        s.append(line(fx, y_mid - 22, fx, y_mid + 80, sw=2.4))
        for fy in (y_mid + 8, y_mid + 34, y_mid + 58):
            s.append(line(fx, fy, fx - 18, fy - 10, sw=2.0))
            s.append(line(fx, fy, fx + 18, fy - 10, sw=2.0))
    return s


def draw_42_mexican_sombrero_maracas():
    """Mexican Mariachi Sombrero & Maracas — upturned embroidered sombrero & fiesta maracas."""
    s = []
    page_frame(s, style=1)
    # Playful musical fiesta stars around top sky
    for sx, sy in ((116, 124), (484, 124), (104, 566), (496, 566)):
        s.append(poly(star_pts(sx, sy, 22, 9, 5), fill="white", sw=2.6))
    # Tall tapered embroidered Mariachi Sombrero crown!
    s.append(smooth_poly([
        (204, 294), (228, 126), (300, 104), (372, 126), (396, 294)
    ], fill="white", sw=4.4))
    # Embroidered geometric band & hatband trim around crown
    s.append(rrect(206, 246, 188, 38, 8, fill="white", sw=3.2))
    for dx in (232, 266, 300, 334, 368):
        s.append(poly([(dx - 14, 265), (dx, 250), (dx + 14, 265), (dx, 280)], fill="white", sw=2.4))
    s.append(poly([(256, 198), (300, 144), (344, 198), (300, 224)], fill="white", sw=2.8))
    # Broad dramatically upturned sweeping Sombrero brim!
    s.append(smooth_poly([
        (56, 286), (144, 304), (456, 304), (544, 286),
        (518, 386), (404, 434), (196, 434), (82, 386)
    ], fill="white", sw=4.6))
    # Zigzag embroidery & dangling pompom balls along brim edge!
    zig = [(96 + i * 51, 356 if i % 2 == 0 else 396) for i in range(9)]
    for i in range(8):
        s.append(line(zig[i][0], zig[i][1], zig[i + 1][0], zig[i + 1][1], sw=3.0))
    for px, py in ((98, 412), (164, 438), (232, 448), (300, 450), (368, 448), (436, 438), (502, 412)):
        s.append(oval(px, py, 12, 12, fill="white", sw=2.6))
    # Pair of crossed painted fiesta Maracas below sombrero!
    # Left-leaning maraca handle & oval gourd
    s.append(poly([(374, 706), (398, 692), (266, 566), (242, 582)], fill="white", sw=3.6))
    s.append(rot_oval(216, 548, 56, 72, -40, fill="white", sw=4.2))
    s.append(line(174, 578, 252, 514, sw=2.6))
    s.append(line(188, 594, 264, 532, sw=2.6))
    # Right-leaning maraca handle & oval gourd
    s.append(poly([(226, 706), (202, 692), (334, 566), (358, 582)], fill="white", sw=3.6))
    s.append(rot_oval(384, 548, 56, 72, 40, fill="white", sw=4.2))
    s.append(line(348, 514, 426, 578, sw=2.6))
    s.append(line(336, 532, 412, 594, sw=2.6))
    return s


def draw_43_pacific_northwest_totem():
    """Pacific Northwest Eagle Totem Pole — stacked carved cedar Eagle, Bear & Raven."""
    s = []
    page_frame(s, style=2)
    # Wide outstretched carved Thunderbird / Eagle wings spanning top!
    for sign in (-1, 1):
        s.append(poly([
            (300 + sign * 64, 152), (300 + sign * 244, 118), (300 + sign * 236, 166),
            (300 + sign * 212, 206), (300 + sign * 184, 242), (300 + sign * 64, 256)
        ], fill="white", sw=4.2))
        # Carved feather divisions & ovoid eyes on wings
        for fy in (154, 186, 218):
            s.append(line(300 + sign * 86, fy, 300 + sign * 214, fy - 12, sw=2.6))
        s.append(oval(300 + sign * 136, 178, 24, 16, fill="white", sw=2.6))
    # Main cylindrical carved cedar totem trunk (stacked 3 spirit animals!)
    s.append(rrect(212, 114, 176, 598, 20, fill="white", sw=4.4))
    # Cedar base plinth
    s.append(rrect(164, 688, 272, 34, 10, fill="white", sw=4.0))
    # SECTION 1 (TOP): EAGLE HEAD with curved beak
    s.append(rrect(218, 126, 164, 154, 14, fill="white", sw=3.2))
    for sign in (-1, 1):
        s.append(oval(300 + sign * 44, 174, 26, 18, fill="white", sw=3.0))
        s.append(oval(300 + sign * 44, 174, 10, 10, fill="black", sw=1.4))
    s.append(smooth_poly([(274, 204), (326, 204), (300, 272)], fill="white", sw=3.6))
    # SECTION 2 (MIDDLE): BEAR SPIRIT with round ears & broad paws
    s.append(rrect(218, 294, 164, 188, 14, fill="white", sw=3.2))
    for sign in (-1, 1):
        s.append(oval(300 + sign * 58, 304, 22, 22, fill="white", sw=3.4))
        s.append(oval(300 + sign * 42, 356, 24, 20, fill="white", sw=3.0))
        s.append(oval(300 + sign * 42, 356, 9, 9, fill="black", sw=1.4))
    s.append(rrect(246, 404, 108, 46, 14, fill="white", sw=3.4))
    for tx in (268, 290, 310, 332):
        s.append(line(tx, 406, tx, 448, sw=2.4))
    # SECTION 3 (BOTTOM): RAVEN / ORCA CREST with bold Haida ovoids
    s.append(rrect(218, 496, 164, 186, 14, fill="white", sw=3.2))
    for sign in (-1, 1):
        s.append(oval(300 + sign * 44, 548, 26, 22, fill="white", sw=3.0))
        s.append(oval(300 + sign * 44, 548, 11, 11, fill="black", sw=1.4))
    s.append(poly([(256, 594), (344, 594), (300, 666)], fill="white", sw=3.6))
    return s


def draw_44_dia_de_los_muertos_skull():
    """Dia de los Muertos Sugar Skull — joyful floral Calavera crowned with marigold petals."""
    s = []
    page_frame(s, style=2)
    # Lush festive marigold flower crown curving over top of skull!
    for fx, fy, r in ((144, 198, 34), (218, 134, 38), (300, 114, 42), (382, 134, 38), (456, 198, 34)):
        flower_blossom(s, fx, fy, r, count=8, r_center=12, sw=2.8)
    # Iconic joyful Calavera Sugar Skull silhouette (domed cranium, high cheekbones, rounded jaw!)
    s.append(smooth_poly([
        (134, 344), (156, 206), (300, 164), (444, 206), (466, 344),
        (444, 456), (398, 524), (396, 624), (356, 686),
        (244, 686), (204, 624), (202, 524), (156, 456)
    ], fill="white", sw=4.6))
    # Giant scalloped flower-petal eye sockets!
    for sign in (-1, 1):
        ex = 300 + sign * 78
        for i in range(10):
            ang = i * 36
            px, py = pt(ex, 376, 54, ang)
            s.append(oval(px, py, 16, 16, fill="white", sw=2.4))
        s.append(oval(ex, 376, 44, 44, fill="white", sw=3.8))
        s.append(oval(ex, 376, 22, 22, fill="white", sw=2.8))
        s.append(oval(ex, 376, 9, 9, fill="black", sw=1.4))
        # Cheekbone swirl scrolls & leaf curls
        s.append(oval(300 + sign * 116, 476, 26, 20, fill="white", sw=2.8))
        s.append(oval(300 + sign * 116, 476, 10, 8, fill="white", sw=2.0))
    # Forehead folk heart & radiating sun-petal crest!
    s.append(smooth_poly([(300, 294), (264, 248), (274, 218), (300, 240), (326, 218), (336, 248)], fill="white", sw=3.2))
    for ang in (-55, -28, 0, 28, 55):
        p0 = pt(300, 250, 48, ang - 90)
        p1 = pt(300, 250, 74, ang - 90)
        s.append(line(p0[0], p0[1], p1[0], p1[1], sw=2.6))
    # Inverted heart-shaped Calavera nose cavity
    s.append(smooth_poly([(300, 434), (330, 484), (314, 508), (300, 492), (286, 508), (270, 484)], fill="white", sw=3.6))
    # Big joyful stitched sugar-skull smile with neat rounded teeth!
    s.append(rrect(218, 554, 164, 62, 24, fill="white", sw=3.8))
    s.append(line(218, 585, 382, 585, sw=3.0))
    for tx in (250, 276, 300, 324, 350):
        s.append(line(tx, 556, tx, 614, sw=2.8))
    # Chin floral blossom & corner leaves
    flower_blossom(s, 300, 650, 20, count=6, r_center=6, sw=2.4)
    return s


def draw_45_peruvian_alpaca():
    """Peruvian Andean Alpaca & Poncho — fluffy highland alpaca wearing tasseled blanket."""
    s = []
    page_frame(s, style=1)
    # Distant dramatic Andean mountain peaks (Machu Picchu silhouette)
    s.append(poly([(50, 676), (144, 476), (226, 574), (308, 444), (424, 586), (506, 466), (550, 676)], fill="white", sw=3.2))
    s.append(line(50, 676, 550, 676, sw=3.8))
    # 4 fluffy alpaca legs standing on mountain trail
    for lx in (204, 244, 376, 416):
        s.append(rrect(lx, 524, 32, 152, 12, fill="white", sw=3.6))
        s.append(rrect(lx + 4, 656, 24, 20, 6, fill="white", sw=2.8))
    # Fluffy wooly alpaca body & cute bob tail!
    s.append(smooth_poly([
        (184, 412), (256, 376), (414, 376), (464, 424),
        (468, 514), (414, 554), (224, 554), (176, 504)
    ], fill="white", sw=4.2))
    s.append(oval(476, 444, 26, 22, fill="white", sw=3.4))
    # Tall graceful wooly alpaca neck & adorable front-angled head!
    s.append(smooth_poly([(176, 464), (156, 314), (168, 224), (228, 224), (242, 336), (256, 412)], fill="white", sw=4.2))
    # Long iconic Peruvian alpaca ears decorated with colorful wool yarn tassels!
    for sign in (-1, 1):
        ex = 192 + sign * 38
        s.append(smooth_poly([(ex - 14, 198), (ex + sign * 8, 118), (ex + 16, 198)], fill="white", sw=3.6))
        s.append(line(ex + sign * 12, 158, ex + sign * 28, 192, sw=2.6))
        s.append(oval(ex + sign * 30, 200, 9, 11, fill="white", sw=2.4))
    # Fluffy cloud-puff wool topknot & sweet smiling alpaca face!
    s.append(oval(192, 232, 62, 54, fill="white", sw=4.2))
    for fx, fy in ((166, 184), (192, 174), (218, 184)):
        s.append(oval(fx, fy, 20, 16, fill="white", sw=3.0))
    # Big warm expressive eyes & sweet Y-shaped snout
    for ex in (168, 216):
        s.append(oval(ex, 226, 11, 13, fill="white", sw=2.8))
        s.append(oval(ex, 226, 5, 6, fill="black", sw=1.4))
    s.append(oval(192, 256, 22, 16, fill="white", sw=2.8))
    s.append(line(192, 248, 192, 262, sw=2.4))
    s.append(arc(184, 262, 8, 6, 10, 170, sw=2.4))
    s.append(arc(200, 262, 8, 6, 10, 170, sw=2.4))
    # Festive Andean woven neck-scarf with pompoms
    s.append(rrect(152, 294, 88, 28, 10, fill="white", sw=3.2))
    for px in (166, 196, 226):
        s.append(oval(px, 328, 10, 10, fill="white", sw=2.4))
    # Iconic bright woven Peruvian geometric saddle blanket (Aguayo) over back!
    s.append(poly([(256, 376), (424, 376), (434, 524), (246, 524)], fill="white", sw=3.8))
    s.append(rrect(264, 414, 152, 68, 6, fill="white", sw=2.8))
    for dx in (294, 340, 386):
        s.append(poly([(dx - 20, 448), (dx, 420), (dx + 20, 448), (dx, 476)], fill="white", sw=2.6))
    # Hanging colorful wool pompoms along blanket bottom hem
    for tx in (260, 292, 324, 356, 388, 420):
        s.append(oval(tx, 536, 11, 11, fill="white", sw=2.6))
    return s


def draw_46_mexican_papel_picado():
    """Mexican Papel Picado Banner Arch — 3 rows of scalloped cut-paper fiesta flags above cacti."""
    s = []
    page_frame(s, style=2)
    # 3 cheerful draping fiesta strings of rectangular cut-paper Papel Picado flags!
    rows = [(104, 192, 4), (272, 360, 4), (434, 514, 3)]
    for y_top, y_bot, count in rows:
        s.extend(open_curve([(56, y_top), (300, y_top + 32), (544, y_top)], sw=3.2))
        span = 440.0 / count
        for i in range(count):
            fx = 80 + span * (i + 0.5)
            dip = int(26 * math.sin(math.pi * (i + 0.5) / count))
            fw = span * 0.42
            ft = y_top + dip
            fb = y_bot + dip
            # Scalloped bottom cut-paper banner
            s.append(poly([
                (fx - fw, ft), (fx + fw, ft), (fx + fw, fb - 12),
                (fx + fw * 0.5, fb + 6), (fx, fb - 10), (fx - fw * 0.5, fb + 6), (fx - fw, fb - 12)
            ], fill="white", sw=3.4))
            # Unique folk cut-out inside each banner (sun, dove/star, flower)
            kind = (i + count) % 3
            if kind == 0:
                flower_blossom(s, fx, (ft + fb) * 0.48, 20, count=6, r_center=6, sw=2.2)
            elif kind == 1:
                s.append(poly(star_pts(fx, (ft + fb) * 0.48, 24, 10, 6), fill="white", sw=2.4))
            else:
                s.append(poly([(fx, ft + 14), (fx + 22, (ft + fb) * 0.48), (fx, fb - 20), (fx - 22, (ft + fb) * 0.48)], fill="white", sw=2.4))
                s.append(oval(fx, (ft + fb) * 0.48, 8, 8, fill="white", sw=2.0))
    # Ground adobe ledge with 3 potted desert cacti below fiesta banners!
    s.append(line(56, 706, 544, 706, sw=3.8))
    for cx, h in ((144, 82), (300, 104), (456, 82)):
        # Terracotta pot
        s.append(poly([(cx - 42, 636), (cx + 42, 636), (cx + 32, 706), (cx - 32, 706)], fill="white", sw=3.6))
        s.append(rrect(cx - 48, 622, 96, 18, 6, fill="white", sw=3.4))
        # Cute cactus + blossom
        s.append(rrect(cx - 18, 624 - h, 36, h, 18, fill="white", sw=3.4))
        s.append(rrect(cx - 42, 624 - h + 26, 26, 18, 9, fill="white", sw=3.0))
        s.append(rrect(cx + 16, 624 - h + 34, 26, 18, 9, fill="white", sw=3.0))
        flower_blossom(s, cx, 624 - h - 8, 14, count=5, r_center=5, sw=2.2)
    return s


def draw_47_plains_beadwork_moccasins():
    """Plains Beadwork Moccasin & Sun — pair of fringed leather moccasins with star beadwork."""
    s = []
    page_frame(s, style=3)
    # Radiant Plains Morning-Star geometric medallion in upper center!
    s.append(oval(300, 174, 86, 86, fill="white", sw=3.8))
    s.append(poly(star_pts(300, 174, 74, 30, 8), fill="white", sw=3.2))
    s.append(oval(300, 174, 24, 24, fill="white", sw=2.6))
    # PAIR OF DECORATED FRINGED PLAINS MOCCASINS side-by-side!
    for sign in (-1, 1):
        cx = 300 + sign * 124
        # Upper folded leather ankle cuff with dangling fringe strips
        s.append(rrect(cx - 64, 326, 128, 78, 16, fill="white", sw=4.0))
        for fx in range(int(cx - 52), int(cx + 56), 16):
            s.append(line(fx, 404, fx, 444, sw=2.6))
        # Rounded soft buckskin moccasin foot silhouette
        s.append(smooth_poly([
            (cx - 68, 404), (cx + 68, 404), (cx + 76, 566), (cx + 58, 676),
            (cx, 704), (cx - 58, 676), (cx - 76, 566)
        ], fill="white", sw=4.4))
        # Raised beaded vamp horseshoe panel on top of foot!
        s.append(smooth_poly([
            (cx - 44, 456), (cx + 44, 456), (cx + 48, 594), (cx, 646), (cx - 48, 594)
        ], fill="white", sw=3.4))
        # Stepped geometric Plains beadwork diamond star inside vamp
        s.append(poly([(cx, 484), (cx + 32, 548), (cx, 612), (cx - 32, 548)], fill="white", sw=2.8))
        s.append(poly([(cx, 512), (cx + 16, 548), (cx, 584), (cx - 16, 548)], fill="white", sw=2.4))
        # Geometric chevron border on folded cuff
        for bx in (cx - 36, cx, cx + 36):
            s.append(poly([(bx - 16, 366), (bx, 344), (bx + 16, 366), (bx, 388)], fill="white", sw=2.4))
        # Decorative ankle ties
        s.append(line(cx - 24, 404, cx - 36, 446, sw=3.0))
        s.append(line(cx + 24, 404, cx + 36, 446, sw=3.0))
        s.append(oval(cx - 36, 452, 8, 8, fill="white", sw=2.4))
        s.append(oval(cx + 36, 452, 8, 8, fill="white", sw=2.4))
    return s


def draw_48_mexican_star_pinata():
    """Mexican Star Pinata Fiesta — 7-pointed cone-spiked fiesta star pinata swinging from ribbon."""
    s = []
    page_frame(s, style=1)
    # Hanging fiesta rope & festive bow at top
    s.append(line(300, 48, 300, 152, sw=4.2))
    s.append(smooth_poly([(300, 128), (242, 98), (246, 150)], fill="white", sw=3.2))
    s.append(smooth_poly([(300, 128), (358, 98), (354, 150)], fill="white", sw=3.2))
    s.append(oval(300, 128, 14, 14, fill="white", sw=3.0))
    # 7 Iconic pointed cardboard cones + crinkly tissue paper streamers radiating from star globe!
    cx, cy = 300, 404
    for i in range(7):
        ang = i * (360.0 / 7.0) - 90
        p_left = pt(cx, cy, 108, ang - 22)
        p_right = pt(cx, cy, 108, ang + 22)
        p_tip = pt(cx, cy, 232, ang)
        s.append(poly([p_left, p_tip, p_right], fill="white", sw=4.0))
        # Striped crepe-paper bands across each cone
        for frac in (0.35, 0.65):
            a = (p_left[0] + (p_tip[0] - p_left[0]) * frac, p_left[1] + (p_tip[1] - p_left[1]) * frac)
            b = (p_right[0] + (p_tip[0] - p_right[0]) * frac, p_right[1] + (p_tip[1] - p_right[1]) * frac)
            s.append(line(a[0], a[1], b[0], b[1], sw=2.6))
        # Flowing tissue paper tassel ribbons streaming off every cone tip!
        for t_off in (-10, 0, 10):
            t_end = pt(p_tip[0], p_tip[1], 44, ang + t_off)
            if 44 < t_end[0] < 556 and 44 < t_end[1] < 756:
                s.append(line(p_tip[0], p_tip[1], t_end[0], t_end[1], sw=2.4))
    # Plump round central pinata papier-mache body!
    s.append(oval(cx, cy, 118, 118, fill="white", sw=4.4))
    # Ruffled tissue-paper scalloped horizontal bands across belly
    for ry in (348, 384, 420, 456):
        half_w = math.sqrt(max(0, 114 * 114 - (ry - cy) ** 2))
        s.append(line(cx - half_w, ry, cx + half_w, ry, sw=2.6))
    # Central festive star emblem
    s.append(poly(star_pts(cx, cy, 52, 22, 5), fill="white", sw=3.2))
    # Scattered festive candies & confetti stars drifting below!
    for kx, ky, tilt in ((126, 686, 22), (244, 706, -15), (366, 702, 18), (476, 682, -24)):
        s.append(rot_oval(kx, ky, 22, 14, tilt, fill="white", sw=2.8))
        s.append(poly([(kx - 22, ky), (kx - 36, ky - 10), (kx - 36, ky + 10)], fill="white", sw=2.2))
        s.append(poly([(kx + 22, ky), (kx + 36, ky - 10), (kx + 36, ky + 10)], fill="white", sw=2.2))
    return s


def draw_49_inca_inti_sun_mask():
    """Inca Golden Sun Mask Inti — radiant Peruvian hammered-gold Inti sun emblem."""
    s = []
    page_frame(s, style=3)
    cx, cy = 300, 396
    # 16 alternating wavy-flame & crisp straight golden Peruvian Inti sun rays!
    for i in range(16):
        ang = i * 22.5 - 90
        if i % 2 == 0:
            # Straight spear sun ray
            p0 = pt(cx, cy, 152, ang - 7)
            p1 = pt(cx, cy, 242, ang)
            p2 = pt(cx, cy, 152, ang + 7)
            s.append(poly([p0, p1, p2], fill="white", sw=3.4))
            pm = pt(cx, cy, 212, ang)
            pi = pt(cx, cy, 158, ang)
            s.append(line(pi[0], pi[1], pm[0], pm[1], sw=2.2))
        else:
            # Stepped/wavy Inca flame ray
            p0 = pt(cx, cy, 152, ang - 6)
            p1 = pt(cx, cy, 196, ang - 9)
            p2 = pt(cx, cy, 232, ang + 4)
            p3 = pt(cx, cy, 196, ang + 8)
            p4 = pt(cx, cy, 152, ang + 6)
            s.append(poly([p0, p1, p2, p3, p4], fill="white", sw=3.2))
    # Outer embossed golden ring with stepped Inca Chakana dots
    s.append(oval(cx, cy, 156, 156, fill="white", sw=4.6))
    s.append(oval(cx, cy, 128, 128, fill="white", sw=3.2))
    for i in range(16):
        bx, by = pt(cx, cy, 142, i * 22.5)
        s.append(oval(bx, by, 7, 7, fill="white", sw=2.2))
    # Sculpted noble Peruvian Inti Sun Face!
    for sign in (-1, 1):
        ex = cx + sign * 48
        # Almond embossed golden eyes & vertical cheek tear-tracks (classic Andean motif)
        s.append(smooth_poly([(ex - 28, cy - 18), (ex, cy - 34), (ex + 28, cy - 18), (ex, cy - 2)], fill="white", sw=3.4))
        s.append(oval(ex, cy - 18, 10, 10, fill="black", sw=1.4))
        s.append(rrect(ex - 12, cy + 4, 24, 48, 6, fill="white", sw=2.8))
        s.append(line(ex - 10, cy + 28, ex + 10, cy + 28, sw=2.2))
        # Sweeping brow arches
        s.extend(open_curve([(cx + sign * 12, cy - 48), (ex, cy - 58), (ex + sign * 36, cy - 42)], sw=3.6))
    # Sculpted geometric Inca nose & serene mouth
    s.append(poly([(288, cy - 42), (312, cy - 42), (322, cy + 24), (278, cy + 24)], fill="white", sw=3.4))
    s.append(rrect(256, cy + 52, 88, 28, 12, fill="white", sw=3.4))
    s.append(line(264, cy + 66, 336, cy + 66, sw=2.4))
    # Iconic stepped Andean Chakana cross pedestal emblem at bottom & top
    for cy_ch in (92, 704):
        s.append(poly([
            (284, cy_ch - 32), (316, cy_ch - 32), (316, cy_ch - 14), (336, cy_ch - 14),
            (336, cy_ch + 14), (316, cy_ch + 14), (316, cy_ch + 32), (284, cy_ch + 32),
            (284, cy_ch + 14), (264, cy_ch + 14), (264, cy_ch - 14), (284, cy_ch - 14)
        ], fill="white", sw=3.0))
        s.append(oval(300, cy_ch, 8, 8, fill="white", sw=2.2))
    return s


def draw_50_canadian_canoe_paddles():
    """Canadian Maple-Leaf Canoe Paddle — crossed birchwood voyageur paddles with maple leaves."""
    s = []
    page_frame(s, style=1)
    # Stylized northern lake ripples across lower horizon
    for wy in (664, 704):
        s.extend(open_curve([(64, wy), (156, wy - 12), (252, wy + 12), (348, wy - 12), (444, wy + 12), (536, wy)], sw=3.0))
    # Twin crossed carved birchwood voyageur canoe paddles!
    for sign in (-1, 1):
        # Diagonal paddle shaft
        p_grip = (300 + sign * 156, 114)
        p_neck = (300 - sign * 74, 466)
        dx, dy = p_neck[0] - p_grip[0], p_neck[1] - p_grip[1]
        L = math.hypot(dx, dy)
        nx, ny = -dy / L * 12, dx / L * 12
        # T-shaped top handle grip
        s.append(poly([
            (p_grip[0] + nx * 2.8, p_grip[1] + ny * 2.8),
            (p_grip[0] - nx * 2.8, p_grip[1] - ny * 2.8),
            (p_grip[0] + dx * 0.08 - nx * 2.4, p_grip[1] + dy * 0.08 - ny * 2.4),
            (p_grip[0] + dx * 0.08 + nx * 2.4, p_grip[1] + dy * 0.08 + ny * 2.4)
        ], fill="white", sw=3.8))
        # Long smooth paddle shaft
        s.append(poly([
            (p_grip[0] + nx, p_grip[1] + ny), (p_grip[0] - nx, p_grip[1] - ny),
            (p_neck[0] - nx, p_neck[1] - ny), (p_neck[0] + nx, p_neck[1] + ny)
        ], fill="white", sw=3.8))
        # Broad beaver-tail painted wooden blade extending downward!
        p_tip = (300 - sign * 194, 650)
        ux, uy = dx / L, dy / L
        s.append(smooth_poly([
            (p_neck[0] + nx, p_neck[1] + ny),
            (p_neck[0] + ux * 68 + nx * 3.8, p_neck[1] + uy * 68 + ny * 3.8),
            (p_tip[0] - ux * 28 + nx * 3.4, p_tip[1] - uy * 28 + ny * 3.4),
            p_tip,
            (p_tip[0] - ux * 28 - nx * 3.4, p_tip[1] - uy * 28 - ny * 3.4),
            (p_neck[0] + ux * 68 - nx * 3.8, p_neck[1] + uy * 68 - ny * 3.8),
            (p_neck[0] - nx, p_neck[1] - ny)
        ], fill="white", sw=4.2))
        # Classic bold painted red/navy stripe bands across blade!
        for frac in (0.35, 0.55, 0.72):
            bx = p_neck[0] + (p_tip[0] - p_neck[0]) * frac
            by = p_neck[1] + (p_tip[1] - p_neck[1]) * frac
            s.append(line(bx - nx * 3.4, by - ny * 3.4, bx + nx * 3.4, by + ny * 3.4, sw=3.4))
    # Crisp iconic Canadian Maple Leaf crest centered where the paddles cross!
    s.append(oval(300, 356, 86, 86, fill="white", sw=4.2))
    s.append(poly([
        (300, 286), (314, 326), (344, 314), (336, 344), (366, 344),
        (344, 368), (356, 386), (312, 384), (310, 418), (290, 418),
        (288, 384), (244, 386), (256, 368), (234, 344), (264, 344),
        (256, 314), (286, 326)
    ], fill="white", sw=3.4))
    # Cute pine silhouettes framing upper-center & lower-center
    for px, py, sc in ((300, 152, 0.9), (96, 384, 0.8), (504, 384, 0.8)):
        s.append(poly([(px, py - 46 * sc), (px + 34 * sc, py + 24 * sc), (px - 34 * sc, py + 24 * sc)], fill="white", sw=3.0))
        s.append(rrect(px - 8 * sc, py + 24 * sc, 16 * sc, 20 * sc, 3, fill="white", sw=2.6))
    return s


PART_1B_ITEMS = [
    # African Crafts & Heritage (26–30)
    ("Ashanti Royal Kente Loom Cloth", "African Crafts & Heritage", draw_26_ashanti_kente_cloth),
    ("Moroccan Tuareg Silver Cross Pendant", "African Crafts & Heritage", draw_27_tuareg_silver_cross),
    ("Ethiopian Jebena Clay Coffee Pot", "African Crafts & Heritage", draw_28_ethiopian_jebena_coffee),
    ("West African Kalimba Thumb Piano", "African Crafts & Heritage", draw_29_african_kalimba_piano),
    ("Savanna Baobab Village Sunset", "African Crafts & Heritage", draw_30_savanna_baobab_village),
    # European Folk Crafts (31–40)
    ("Swedish Painted Dala Wooden Horse", "European Folk Crafts", draw_31_swedish_dala_horse),
    ("Scottish Highland Bagpipes & Tartan", "European Folk Crafts", draw_32_scottish_bagpipes),
    ("Dutch Wooden Clogs & Tulips", "European Folk Crafts", draw_33_dutch_wooden_clogs),
    ("German Black Forest Cuckoo Clock", "European Folk Crafts", draw_34_black_forest_cuckoo_clock),
    ("Spanish Flamenco Fan & Castanets", "European Folk Crafts", draw_35_spanish_flamenco_fan),
    ("Swiss Alpine Cowbell & Edelweiss", "European Folk Crafts", draw_36_swiss_alpine_cowbell),
    ("Irish Celtic Claddagh Harp", "European Folk Crafts", draw_37_irish_celtic_harp),
    ("Ukrainian Pysanka Painted Eggs Basket", "European Folk Crafts", draw_38_ukrainian_pysanka_eggs),
    ("Italian Gondola Prow & Venetian Oar", "European Folk Crafts", draw_39_italian_gondola_prow),
    ("Greek Olive Wreath & Lyre", "European Folk Crafts", draw_40_greek_olive_lyre),
    # Americas & Indigenous Traditions (41–50)
    ("Feathered Woodland Dreamcatcher", "Americas & Indigenous Traditions", draw_41_woodland_dreamcatcher),
    ("Mexican Mariachi Sombrero & Maracas", "Americas & Indigenous Traditions", draw_42_mexican_sombrero_maracas),
    ("Pacific Northwest Eagle Totem Pole", "Americas & Indigenous Traditions", draw_43_pacific_northwest_totem),
    ("Dia de los Muertos Sugar Skull", "Americas & Indigenous Traditions", draw_44_dia_de_los_muertos_skull),
    ("Peruvian Andean Alpaca & Poncho", "Americas & Indigenous Traditions", draw_45_peruvian_alpaca),
    ("Mexican Papel Picado Banner Arch", "Americas & Indigenous Traditions", draw_46_mexican_papel_picado),
    ("Plains Beadwork Moccasin & Sun", "Americas & Indigenous Traditions", draw_47_plains_beadwork_moccasins),
    ("Mexican Star Pinata Fiesta", "Americas & Indigenous Traditions", draw_48_mexican_star_pinata),
    ("Inca Golden Sun Mask Inti", "Americas & Indigenous Traditions", draw_49_inca_inti_sun_mask),
    ("Canadian Maple-Leaf Canoe Paddle", "Americas & Indigenous Traditions", draw_50_canadian_canoe_paddles),
]
