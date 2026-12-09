#!/usr/bin/env python3
"""
Medium Bundle 15: World Cultures & Global Traditions
PART 2B (Drawings 76–100 of 100):
  - 76–80: Global Musical Instruments (Remaining 5)
  - 81–90: Traditional Tea & World Feasts
  - 91–100: World Festivals & Celebrations

Bold Medium-level outlines, distinct iconic cultural silhouettes, generous flood-fillable
zones, and strictly bounded inside x=44..556, y=44..756.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
    arc,
    crescent_moon_poly,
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
from bundle15_part1a import flower_blossom, lotus_petal, page_frame, pt


# === GLOBAL MUSICAL INSTRUMENTS (76–80) ===

def draw_76_chinese_moon_lute():
    """Chinese Round Moon-Lute Pipa — circular Yueqin lute with carved headstock & silk tassel."""
    s = []
    page_frame(s, style=2)
    # Ornate carved cloud-scroll pegbox headstock with 4 wooden pegs
    s.append(smooth_poly([(262, 134), (272, 74), (328, 74), (338, 134), (324, 186), (276, 186)], fill="white", sw=4.0))
    for py in (104, 148):
        s.append(line(226, py, 272, py, sw=3.2))
        s.append(oval(218, py, 10, 10, fill="white", sw=2.6))
        s.append(line(328, py, 374, py, sw=3.2))
        s.append(oval(382, py, 10, 10, fill="white", sw=2.6))
    # Short fretted neck entering giant FULL-MOON circular soundboard!
    s.append(rrect(276, 186, 48, 118, 6, fill="white", sw=4.0))
    for fy in (214, 242, 270):
        s.append(line(276, fy, 324, fy, sw=2.4))
    # Iconic giant circular Full-Moon Yueqin body!
    s.append(oval(300, 466, 188, 188, fill="white", sw=4.8))
    s.append(oval(300, 466, 162, 162, fill="white", sw=2.6))
    # Twin crescent bat-wing sound-slits & central peony floral inlay
    flower_blossom(s, 300, 444, 46, count=6, r_center=14, sw=2.8)
    for sign in (-1, 1):
        s.append(rot_oval(300 + sign * 98, 466, 16, 46, sign * 12, fill="white", sw=2.8))
    # Carved wooden bridge, 4 strings & hanging lucky Chinese tassel below!
    s.append(rrect(236, 566, 128, 26, 8, fill="white", sw=3.6))
    for sx in (284, 294, 306, 316):
        s.append(line(sx, 186, sx, 566, sw=2.0))
    s.append(line(300, 654, 300, 686, sw=3.4))
    s.append(poly([(284, 686), (316, 686), (328, 742), (272, 742)], fill="white", sw=3.2))
    return s


def draw_77_west_african_kora():
    """West African Kora Bridge Harp — calabash gourd harp-lute with twin wooden hand-posts."""
    s = []
    page_frame(s, style=1)
    # Tall slender rosewood neck rising centrally with leather tuning rings (Konso)
    s.append(rrect(282, 76, 36, 356, 10, fill="white", sw=4.2))
    for ry in range(114, 314, 32):
        s.append(rrect(274, ry, 52, 14, 5, fill="white", sw=2.6))
    # Twin parallel carved wooden hand-grip posts flanking neck!
    for sign in (-1, 1):
        px = 300 + sign * 86
        s.append(rrect(px - 10, 296, 20, 236, 8, fill="white", sw=3.8))
        s.append(oval(px, 292, 14, 14, fill="white", sw=3.0))
    # Giant hemispherical cowhide-covered calabash gourd resonator!
    s.append(oval(300, 566, 164, 152, fill="white", sw=4.8))
    s.append(oval(300, 566, 134, 122, fill="white", sw=2.6))
    # Iconic upright notched wooden Kora bridge in center of soundboard!
    s.append(poly([(276, 548), (324, 548), (336, 608), (264, 608)], fill="white", sw=3.8))
    s.append(oval(300, 656, 32, 24, fill="white", sw=3.0))
    # Twin fanning harp-string curtains stretching from leather neck rings to center bridge!
    for i in range(6):
        ry = 122 + i * 32
        s.append(line(276, ry, 276 + i * 4, 548, sw=1.8))
        s.append(line(324, ry, 324 - i * 4, 548, sw=1.8))
    # Carved circular soundhole on upper right belly
    s.append(oval(396, 514, 24, 24, fill="white", sw=3.2))
    return s


def draw_78_swiss_alphorn():
    """Alpine Swiss Wooden Alphorn — sweeping curved mountain wooden horn & peaks."""
    s = []
    page_frame(s, style=3)
    # Majestic snow-capped Swiss Alps peaks & alpine sun behind Alphorn!
    s.append(oval(466, 134, 42, 42, fill="white", sw=3.2))
    s.append(poly([(52, 548), (156, 296), (266, 486), (376, 266), (486, 444), (548, 366), (548, 694), (52, 694)], fill="white", sw=3.4))
    # Crisp snowcaps on mountain summits
    s.append(poly([(124, 374), (156, 296), (190, 356), (170, 376), (156, 360), (138, 380)], fill="white", sw=2.6))
    s.append(poly([(338, 344), (376, 266), (416, 332), (394, 350), (376, 334), (356, 354)], fill="white", sw=2.6))
    # Sweeping giant curved Swiss spruce-wood Alphorn spanning diagonal from top-left to flared bell at bottom-right!
    s.append(smooth_poly([
        (84, 152), (108, 138), (226, 376), (326, 558), (384, 594),
        (434, 514), (476, 456), (534, 518), (476, 654), (366, 694),
        (264, 626), (176, 424)
    ], fill="white", sw=4.6))
    # Flared elliptical open wooden Alphorn bell mouth!
    s.append(rot_oval(504, 486, 48, 26, 42, fill="white", sw=4.0))
    s.append(rot_oval(504, 486, 32, 14, 42, fill="white", sw=2.4))
    # Painted folk floral Edelweiss bands & rattan birch-bark wraps along horn tube!
    for t in (0.25, 0.45, 0.65):
        x0 = 88 + (294 - 88) * t
        y0 = 148 + (604 - 148) * t
        s.append(line(x0 - 16, y0 + 10, x0 + 26, y0 - 12, sw=3.2))
    # Wooden support foot beneath horn curve & floating alpine musical notes!
    s.append(poly([(314, 668), (336, 668), (344, 718), (306, 718)], fill="white", sw=3.2))
    flower_blossom(s, 118, 636, 28, count=6, r_center=8, sw=2.6)
    return s


def draw_79_caribbean_steelpan():
    """Caribbean Steelpan Drum — Trinidad tuned steel drum showing note-dimples & mallets."""
    s = []
    page_frame(s, style=2)
    # Sturdy collapsible tripod metal stand beneath drum
    s.append(line(186, 548, 118, 724, sw=5.4))
    s.append(line(414, 548, 482, 724, sw=5.4))
    s.append(line(300, 566, 300, 728, sw=5.4))
    s.append(line(146, 656, 454, 656, sw=3.6))
    # Cylindrical chrome skirt of Trinidad Steelpan drum!
    s.append(poly([(86, 304), (514, 304), (496, 526), (414, 566), (186, 566), (104, 526)], fill="white", sw=4.6))
    # Rolled steel ribs around drum skirt
    s.extend(open_curve([(92, 404), (300, 444), (508, 404)], sw=3.2))
    s.extend(open_curve([(100, 476), (300, 514), (500, 476)], sw=3.2))
    # Iconic concave hammered Steelpan playing face (tilted wide circle showing tuned note zones!)
    cx, cy = 300, 304
    s.append(oval(cx, cy, 214, 152, fill="white", sw=4.8))
    s.append(oval(cx, cy, 192, 134, fill="white", sw=2.8))
    # Outer ring of 12 hammered tuned musical note pads (petals around rim!)
    for i in range(12):
        ang = i * 30
        nx = cx + 144 * math.cos(math.radians(ang))
        ny = cy + 98 * math.sin(math.radians(ang))
        s.append(rot_oval(nx, ny, 34, 24, ang, fill="white", sw=2.6))
    # Inner ring of 6 higher-octave tuned note dimples + center note!
    for i in range(6):
        ang = i * 60 + 15
        nx = cx + 68 * math.cos(math.radians(ang))
        ny = cy + 46 * math.sin(math.radians(ang))
        s.append(oval(nx, ny, 22, 16, fill="white", sw=2.4))
    s.append(oval(cx, cy, 22, 16, fill="white", sw=2.6))
    # Pair of rubber-tipped Caribbean steelpan drumsticks resting above drum!
    s.append(poly([(104, 108), (118, 96), (256, 236), (242, 248)], fill="white", sw=3.4))
    s.append(oval(252, 244, 16, 16, fill="white", sw=3.4))
    s.append(poly([(496, 108), (482, 96), (344, 236), (358, 248)], fill="white", sw=3.4))
    s.append(oval(348, 244, 16, 16, fill="white", sw=3.4))
    return s


def draw_80_indonesian_angklung():
    """Indonesian Bamboo Angklung Rattle — Javanese carved bamboo shaker-frame with 3 tubes."""
    s = []
    page_frame(s, style=1)
    # Horizontal bamboo resonator base tube (curved bottom cradle!)
    s.append(rrect(76, 626, 448, 66, 24, fill="white", sw=4.6))
    s.append(oval(92, 659, 14, 28, fill="white", sw=3.2))
    s.append(oval(508, 659, 14, 28, fill="white", sw=3.2))
    # 4 Tall upright bamboo support frame posts rising from base!
    for px in (118, 236, 364, 482):
        s.append(rrect(px - 10, 114, 20, 516, 8, fill="white", sw=3.8))
    # Twin horizontal bamboo frame crossbars lashed with rattan twine!
    for cy in (194, 476):
        s.append(rrect(94, cy, 412, 22, 8, fill="white", sw=3.8))
        for lx in (118, 236, 364, 482):
            s.append(rrect(lx - 14, cy - 4, 28, 30, 5, fill="white", sw=2.6))
    # 3 ICONIC CARVED SLOTTED BAMBOO RESONATOR TUBES suspended in center frame (tall, medium, short!)
    tubes = [(177, 106, 520), (300, 174, 452), (423, 244, 382)]
    for tx, y_top, h in tubes:
        # Lower solid cylindrical resonance tube
        s.append(rrect(tx - 34, 466, 68, 158, 12, fill="white", sw=4.2))
        s.append(line(tx - 34, 544, tx + 34, 544, sw=2.8))
        # Iconic carved half-cut tapered acoustic tongue rising upward!
        s.append(poly([
            (tx - 34, 466), (tx - 32, y_top + 48), (tx, y_top),
            (tx + 32, y_top + 48), (tx + 34, 466)
        ], fill="white", sw=4.0))
        s.append(line(tx, y_top + 14, tx, 466, sw=2.2))
    # Rattan handle curl & decorative Javanese batik flower accents
    flower_blossom(s, 118, 92, 22, count=5, r_center=7, sw=2.4)
    flower_blossom(s, 482, 92, 22, count=5, r_center=7, sw=2.4)
    return s


# === TRADITIONAL TEA & WORLD FEASTS (81–90) ===

def draw_81_japanese_bento_box():
    """Japanese Bento Box Lunch — lacquered bento box packed with onigiri, sushi & chopsticks."""
    s = []
    page_frame(s, style=2)
    # Pair of tapered wooden Japanese chopsticks resting horizontally across top!
    s.append(poly([(96, 104), (504, 112), (504, 126), (96, 130)], fill="white", sw=3.6))
    s.append(poly([(96, 154), (504, 146), (504, 160), (96, 174)], fill="white", sw=3.6))
    # Ceramic chopstick rest (Hashioki)
    s.append(rrect(418, 94, 36, 92, 12, fill="white", sw=3.0))
    # Main rounded lacquered square Japanese Bento Box container!
    s.append(rrect(68, 224, 464, 476, 36, fill="white", sw=4.8))
    s.append(rrect(92, 248, 416, 428, 24, fill="white", sw=3.6))
    # Interior bento compartment dividers (left half + 2 right quadrants!)
    s.append(line(306, 248, 306, 676, sw=4.0))
    s.append(line(306, 462, 508, 462, sw=4.0))
    # LEFT COMPARTMENT: 2 adorable triangular Onigiri rice balls with Nori seaweed wraps!
    for oy in (348, 566):
        s.append(smooth_poly([(198, oy - 74), (274, oy + 58), (122, oy + 58)], fill="white", sw=4.0))
        # Crisp rectangular nori seaweed wrap at bottom of onigiri
        s.append(rrect(162, oy + 8, 72, 52, 6, fill="white", sw=3.2))
        # Cute smiling kawaii bento face!
        s.append(oval(180, oy - 16, 6, 6, fill="black", sw=1.4))
        s.append(oval(216, oy - 16, 6, 6, fill="black", sw=1.4))
        s.append(arc(198, oy - 10, 12, 8, 15, 165, sw=2.4))
    # TOP-RIGHT COMPARTMENT: 4 neat circular Maki sushi rolls!
    for sx, sy in ((362, 314), (452, 314), (362, 404), (452, 404)):
        s.append(oval(sx, sy, 36, 36, fill="white", sw=3.6))
        s.append(oval(sx, sy, 22, 22, fill="white", sw=2.4))
        s.append(oval(sx, sy, 10, 10, fill="white", sw=2.0))
    # BOTTOM-RIGHT COMPARTMENT: Crisp salmon/tamago slices, cherry tomatoes & broccoli florets!
    s.append(rrect(328, 486, 84, 58, 14, fill="white", sw=3.2))
    s.append(rrect(328, 566, 84, 58, 14, fill="white", sw=3.2))
    s.append(oval(462, 524, 28, 28, fill="white", sw=3.2))
    s.append(oval(462, 608, 30, 30, fill="white", sw=3.2))
    flower_blossom(s, 462, 608, 16, count=5, r_center=5, sw=2.0)
    return s


def draw_82_chinese_dim_sum_steamer():
    """Chinese Bamboo Dim Sum Steamer — round woven steamer filled with pleated dumplings."""
    s = []
    page_frame(s, style=1)
    # Rising savory steam wisps above steamer basket!
    for sx in (186, 300, 414):
        s.extend(open_curve([(sx, 206), (sx - 20, 160), (sx + 18, 114), (sx - 8, 72)], sw=3.0))
    # Diagonal wooden chopsticks perched on rim of bamboo basket
    s.append(poly([(106, 178), (476, 266), (472, 280), (102, 192)], fill="white", sw=3.6))
    # Cylindrical stacked woven bamboo Dim Sum steamer wall!
    s.append(smooth_poly([
        (82, 414), (518, 414), (508, 626), (414, 676), (186, 676), (92, 626)
    ], fill="white", sw=4.8))
    # Woven bamboo strip seams around steamer exterior
    s.extend(open_curve([(86, 514), (300, 566), (514, 514)], sw=3.4))
    s.extend(open_curve([(90, 588), (300, 640), (510, 588)], sw=3.2))
    # Open circular top rim of bamboo steamer showing plump pleated Dim Sum Baozi dumplings!
    s.append(oval(300, 414, 218, 124, fill="white", sw=4.6))
    s.append(oval(300, 414, 194, 106, fill="white", sw=3.0))
    # 5 Plump steamed Baozi / Xiaolongbao dumplings nestled inside basket!
    dumplings = [(218, 368), (382, 368), (186, 444), (414, 444), (300, 424)]
    for dx, dy in dumplings:
        s.append(oval(dx, dy, 58, 44, fill="white", sw=3.8))
        # Iconic swirled pinched dumpling top pleats!
        s.append(oval(dx, dy - 14, 12, 8, fill="white", sw=2.6))
        for ang in (-140, -90, -40, 20, 160):
            p1 = pt(dx, dy - 14, 34, ang)
            s.append(line(dx, dy - 14, p1[0], p1[1], sw=2.2))
    # Small dipping soy-sauce dish resting in foreground
    s.append(oval(300, 706, 68, 22, fill="white", sw=3.6))
    s.append(oval(300, 706, 44, 12, fill="white", sw=2.4))
    return s


def draw_83_mexican_taco_fiesta():
    """Mexican Taco & Salsa Fiesta Plate — 3 plump folded tacos with lime & salsa bowl."""
    s = []
    page_frame(s, style=3)
    # Large festive oval ceramic serving platter
    s.append(oval(300, 486, 232, 168, fill="white", sw=4.6))
    s.append(oval(300, 486, 204, 142, fill="white", sw=2.6))
    # 3 Plump crispy U-folded Mexican street tacos standing proud side-by-side!
    tacos = [(174, 404, -14), (300, 366, 0), (426, 404, 14)]
    for tx, ty, tilt in tacos:
        # Overflowing leafy lettuce, diced tomatoes & shredded cheese peeking out top!
        for off_x, r in ((-48, 22), (-16, 26), (16, 26), (48, 22)):
            s.append(oval(tx + off_x, ty - 24, r, 18, fill="white", sw=3.0))
        for cx in (tx - 32, tx, tx + 32):
            s.append(oval(cx, ty - 42, 13, 13, fill="white", sw=2.6))
        # Half-moon golden folded corn tortilla shell!
        shell = [(tx - 84, ty + 48)] + [(tx + 84 * math.cos(math.radians(a)), ty + 48 + 94 * math.sin(math.radians(a))) for a in range(180, 361, 18)] + [(tx + 84, ty + 48)]
        s.append(poly(shell, fill="white", sw=4.4))
        # Subtle toasted corn-tortilla dimple dots
        for dx, dy in ((-42, 24), (0, 12), (42, 24), (-20, 36), (22, 36)):
            s.append(oval(tx + dx, ty + dy, 5, 5, fill="white", sw=2.0))
    # Round chunky Guacamole/Salsa Molcajete bowl & juicy lime wedge in front!
    s.append(smooth_poly([(114, 586), (264, 586), (248, 666), (130, 666)], fill="white", sw=4.0))
    s.append(oval(189, 586, 75, 22, fill="white", sw=3.6))
    # Juicy sliced wedge of lime right foreground
    lime_pts = [(336, 616)] + [(416 + 76 * math.cos(math.radians(a)), 616 + 72 * math.sin(math.radians(a))) for a in range(0, 181, 20)]
    s.append(poly(lime_pts, fill="white", sw=4.0))
    for a in (36, 72, 108, 144):
        p1 = pt(416, 616, 58, a)
        s.append(line(416, 616, p1[0], p1[1], sw=2.4))
    # Festive fiesta chili pepper floating top center
    s.append(smooth_poly([(242, 144), (314, 124), (386, 152), (344, 198), (266, 194)], fill="white", sw=3.6))
    s.extend(open_curve([(242, 162), (206, 134), (196, 108)], sw=3.6))
    return s


def draw_84_italian_margherita_pizza():
    """Italian Wood-Fired Margherita Pizza — round sliced pizza topped with basil & mozzarella."""
    s = []
    page_frame(s, style=1)
    # Wooden pizza peel paddle handle extending downward!
    s.append(rrect(264, 586, 72, 148, 22, fill="white", sw=4.4))
    s.append(oval(300, 696, 14, 14, fill="white", sw=3.0))
    # Large round wooden pizza peel & bubbly golden Neapolitan crust!
    cx, cy = 300, 368
    s.append(oval(cx, cy, 234, 234, fill="white", sw=4.8))
    s.append(oval(cx, cy, 206, 206, fill="white", sw=3.8))
    s.append(oval(cx, cy, 174, 174, fill="white", sw=3.0))
    # 8 crisp pizza slice cut lines radiating from center!
    for i in range(8):
        ang = i * 45
        p1 = pt(cx, cy, 204, ang)
        s.append(line(cx, cy, p1[0], p1[1], sw=2.8))
    # Delicious fresh mozzarella rounds, tomato slices & Italian basil leaves on every slice!
    for i in range(8):
        ang = i * 45 + 22.5
        mx, my = pt(cx, cy, 118, ang)
        s.append(oval(mx, my, 24, 24, fill="white", sw=3.0))
        bx, by = pt(cx, cy, 62, ang)
        s.append(rot_oval(bx, by, 22, 12, ang, fill="white", sw=2.6))
        # Cute cherry olive ring near crust
        ox, oy = pt(cx, cy, 154, ang + 8)
        s.append(oval(ox, oy, 11, 11, fill="white", sw=2.4))
        s.append(oval(ox, oy, 4, 4, fill="white", sw=1.8))
    # Steam wisps & small herb sprigs top corners
    for sx in (116, 484):
        s.append(rot_oval(sx, 108, 32, 14, -30 if sx < 300 else 30, fill="white", sw=2.8))
        s.append(rot_oval(sx + (18 if sx < 300 else -18), 126, 26, 12, 20 if sx < 300 else -20, fill="white", sw=2.6))
    return s


def draw_85_moroccan_mint_tea_tray():
    """Moroccan Mint Tea Tray & Glasses — silver teapot pouring into scalloped tea glasses."""
    s = []
    page_frame(s, style=2)
    # Engraved round Moroccan brass Siniya tray seen at table angle
    s.append(poly([(66, 646), (534, 646), (496, 696), (104, 696)], fill="white", sw=4.2))
    s.append(rrect(58, 630, 484, 22, 10, fill="white", sw=3.6))
    # Iconic silver Moroccan Berrad teapot tilted slightly on upper-left pouring tea!
    # Curving silver spout arching right
    s.append(smooth_poly([
        (294, 344), (366, 304), (404, 246), (382, 236), (344, 286), (276, 314)
    ], fill="white", sw=4.0))
    # Flowing graceful stream of mint tea arcing into right glass!
    s.extend(open_curve([(398, 252), (428, 354), (434, 496)], sw=3.6))
    # Ornate silver S-handle left of teapot
    s.append(smooth_poly([
        (144, 296), (76, 296), (68, 386), (126, 444), (144, 424),
        (98, 380), (104, 322), (148, 322)
    ], fill="white", sw=3.8))
    # Pedestal foot, bulbous engraved teapot body & pointed dome lid!
    s.append(poly([(164, 514), (276, 514), (256, 466), (184, 466)], fill="white", sw=3.6))
    s.append(oval(220, 386, 94, 88, fill="white", sw=4.4))
    s.append(rrect(134, 372, 172, 32, 8, fill="white", sw=2.8))
    s.append(smooth_poly([(156, 314), (186, 236), (220, 198), (254, 236), (284, 314)], fill="white", sw=4.0))
    s.append(oval(220, 184, 16, 16, fill="white", sw=3.2))
    # Two jewel-patterned Moroccan Beldi tea glasses standing on tray!
    for gx in (356, 456):
        s.append(poly([(gx - 38, 496), (gx + 38, 496), (gx + 30, 630), (gx - 30, 630)], fill="white", sw=4.0))
        s.append(rrect(gx - 34, 534, 68, 46, 6, fill="white", sw=2.8))
        for dx in (gx - 18, gx + 18):
            s.append(oval(dx, 557, 10, 10, fill="white", sw=2.2))
    # Fresh peppermint leaf sprigs resting on tray beside glasses!
    for mx, my, tilt in ((126, 594, -24), (174, 586, 18), (224, 600, -14)):
        s.append(rot_oval(mx, my, 28, 14, tilt, fill="white", sw=2.8))
    return s


def draw_86_french_patisserie_croissant():
    """French Patisserie Croissant & Teacup — flaky butter croissant, macarons & porcelain cup."""
    s = []
    page_frame(s, style=1)
    # Charming Paris cafe scalloped doily plate beneath breakfast
    s.append(line(56, 676, 544, 676, sw=3.8))
    # Rising coffee/tea steam curls above porcelain cup
    for sx in (384, 424):
        s.extend(open_curve([(sx, 276), (sx - 14, 232), (sx + 14, 188), (sx - 6, 148)], sw=2.8))
    # Dainty Parisian porcelain teacup & saucer (right side)
    s.append(oval(404, 526, 114, 24, fill="white", sw=4.0))
    # Curved loop teacup handle
    s.append(oval(492, 434, 34, 36, fill="none", sw=7.0))
    s.append(smooth_poly([(318, 368), (490, 368), (476, 486), (444, 524), (364, 524), (332, 486)], fill="white", sw=4.4))
    s.append(oval(404, 368, 86, 18, fill="white", sw=3.4))
    flower_blossom(s, 404, 444, 24, count=6, r_center=7, sw=2.4)
    # Iconic plump flaky layered French Crescent Croissant (left-center foreground!)
    s.append(smooth_poly([
        (78, 636), (92, 536), (176, 476), (284, 496), (344, 578),
        (324, 666), (264, 646), (232, 586), (168, 586), (138, 654)
    ], fill="white", sw=4.6))
    # Flaky rolled pastry segment seams across croissant!
    s.extend(open_curve([(134, 504), (168, 548), (156, 594)], sw=3.2))
    s.extend(open_curve([(198, 478), (218, 534), (206, 586)], sw=3.2))
    s.extend(open_curve([(266, 496), (264, 558), (250, 608)], sw=3.2))
    # Tower of 3 Parisian Macarons stacked charmingly on upper-left cake stand!
    for my in (356, 298, 240):
        s.append(rrect(114, my, 128, 22, 11, fill="white", sw=3.2))
        s.append(rrect(122, my + 20, 112, 14, 5, fill="white", sw=2.6))
        s.append(rrect(114, my + 32, 128, 22, 11, fill="white", sw=3.2))
    return s


def draw_87_indian_royal_thali():
    """Indian Royal Thali Feast Platter — large silver platter with Katori curry bowls & Naan."""
    s = []
    page_frame(s, style=3)
    # Giant overhead circular hammered-silver Indian Thali platter!
    cx, cy = 300, 400
    s.append(oval(cx, cy, 236, 236, fill="white", sw=4.8))
    s.append(oval(cx, cy, 212, 212, fill="white", sw=3.2))
    # 5 Round steel Katori curry bowls arranged gracefully along upper arc of platter!
    for ang in (198, 234, 270, 306, 342):
        kx, ky = pt(cx, cy, 134, ang)
        s.append(oval(kx, ky, 46, 46, fill="white", sw=3.8))
        s.append(oval(kx, ky, 34, 34, fill="white", sw=2.4))
        s.append(oval(kx, ky, 12, 12, fill="white", sw=2.0))
    # Mound of fragrant steamed basmati rice in center-right + coriander leaf!
    s.append(oval(374, 468, 72, 62, fill="white", sw=3.8))
    s.append(rot_oval(374, 468, 22, 10, -24, fill="white", sw=2.4))
    s.append(rot_oval(378, 456, 18, 9, 36, fill="white", sw=2.4))
    # Warm puffed teardrop Garlic Naan flatbread resting lower-left!
    s.append(smooth_poly([
        (134, 434), (242, 418), (288, 504), (254, 586), (168, 578), (118, 504)
    ], fill="white", sw=4.0))
    for bx, by in ((184, 476), (226, 496), (198, 536), (236, 542)):
        s.append(oval(bx, by, 14, 10, fill="white", sw=2.4))
    # Crisp folded Samosa & sweet round Gulab Jamun in lower-center!
    s.append(smooth_poly([(298, 526), (344, 594), (252, 594)], fill="white", sw=3.6))
    # Brass spoon & decorative flower corners
    s.append(rrect(288, 666, 184, 24, 10, fill="white", sw=3.4))
    s.append(oval(248, 678, 48, 26, fill="white", sw=3.6))
    flower_blossom(s, 108, 104, 28, count=6, r_center=9, sw=2.6)
    flower_blossom(s, 492, 104, 28, count=6, r_center=9, sw=2.6)
    return s


def draw_88_korean_bibimbap():
    """Korean Stone-Bowl Bibimbap — sizzling Dolsot bowl topped with egg & radial veggies."""
    s = []
    page_frame(s, style=2)
    # Overhead sizzling Korean stone Dolsot bowl with twin ear handles!
    cx, cy = 300, 386
    for sign in (-1, 1):
        s.append(rrect(cx + sign * 204 - 22, cy - 34, 44, 68, 14, fill="white", sw=4.2))
    s.append(oval(cx, cy, 206, 206, fill="white", sw=4.8))
    s.append(oval(cx, cy, 178, 178, fill="white", sw=3.6))
    # 6 Vibrant radial Bibimbap vegetable & topping wedges encircling center!
    for i in range(6):
        ang = i * 60
        p0 = pt(cx, cy, 62, ang)
        p1 = pt(cx, cy, 176, ang)
        s.append(line(p0[0], p0[1], p1[0], p1[1], sw=3.0))
        # Distinct food textures inside each wedge (carrots, spinach, shiitake, bean sprouts!)
        mid_a = ang + 30
        tx, ty = pt(cx, cy, 124, mid_a)
        if i % 3 == 0:
            s.append(rot_oval(tx, ty, 32, 14, mid_a + 90, fill="white", sw=2.4))
            s.append(rot_oval(tx, ty, 16, 8, mid_a + 90, fill="white", sw=2.0))
        elif i % 3 == 1:
            for d in (-18, 0, 18):
                px, py = pt(cx, cy, 122, mid_a + d)
                s.append(oval(px, py, 12, 12, fill="white", sw=2.4))
        else:
            for r_off in (98, 134):
                p_a = pt(cx, cy, r_off, mid_a - 16)
                p_b = pt(cx, cy, r_off, mid_a + 16)
                s.append(line(p_a[0], p_a[1], p_b[0], p_b[1], sw=3.0))
    # Iconic sunny-side-up fried egg crowned dead center!
    s.append(smooth_poly([
        (cx - 58, cy - 18), (cx - 24, cy - 64), (cx + 34, cy - 58), (cx + 66, cy - 14),
        (cx + 52, cy + 48), (cx - 12, cy + 64), (cx - 64, cy + 34)
    ], fill="white", sw=4.0))
    s.append(oval(cx, cy, 32, 32, fill="white", sw=3.6))
    # Traditional long-handled Korean metal Spoon (Sujeo) & flat Chopsticks below!
    s.append(rrect(176, 646, 266, 18, 8, fill="white", sw=3.4))
    s.append(oval(142, 655, 44, 24, fill="white", sw=3.8))
    s.append(rrect(114, 696, 372, 14, 6, fill="white", sw=3.2))
    return s


def draw_89_turkish_baklava_tea():
    """Turkish Baklava & Tulip Tea Glass — layered diamond pastry tray & hourglass tea glass."""
    s = []
    page_frame(s, style=1)
    # Rising fragrant tea wisps above tulip glass
    for sx in (408, 444):
        s.extend(open_curve([(sx, 266), (sx - 14, 224), (sx + 14, 182)], sw=2.6))
    # Iconic curved waisted Turkish Tulip Tea Glass (Ince Belli) on saucer (right side)!
    s.append(oval(426, 566, 86, 22, fill="white", sw=3.8))
    s.append(smooth_poly([
        (368, 324), (484, 324), (464, 412), (486, 496),
        (466, 558), (386, 558), (366, 496), (388, 412)
    ], fill="white", sw=4.4))
    s.append(oval(426, 324, 58, 14, fill="white", sw=3.2))
    s.append(line(384, 404, 468, 404, sw=2.6))
    # Sugar cubes on saucer
    s.append(rrect(476, 536, 24, 24, 4, fill="white", sw=2.8))
    # Rectangular Ottoman brass tray filled with diamond-cut flaky Baklava pastries (left)!
    s.append(rrect(68, 336, 264, 336, 18, fill="white", sw=4.6))
    s.append(rrect(88, 356, 224, 296, 10, fill="white", sw=3.2))
    # Crisp 2x3 grid of layered diamond Baklava squares topped with pistachios!
    for row in range(3):
        for col in range(2):
            bx = 148 + col * 104
            by = 414 + row * 92
            s.append(poly([(bx, by - 38), (bx + 46, by), (bx, by + 38), (bx - 46, by)], fill="white", sw=3.4))
            s.append(oval(bx, by, 12, 8, fill="white", sw=2.2))
    # Decorative Ottoman crescent & star banner across top!
    s.append(crescent_moon_poly(152, 164, 46, 36, 18, -8, sw=3.4))
    s.append(poly(star_pts(224, 152, 24, 10, 5), fill="white", sw=2.8))
    return s


def draw_90_german_pretzel_harvest():
    """German Pretzel & Harvest Basket — giant twisted Bavarian Brezel pretzel with wheat stalks."""
    s = []
    page_frame(s, style=3)
    # Crossed golden harvest wheat stalks framing behind Bavarian Pretzel!
    for sign in (-1, 1):
        s.extend(open_curve([(300 - sign * 116, 706), (300, 444), (300 + sign * 164, 124)], sw=3.8))
        for i in range(5):
            wx = 300 + sign * (78 + i * 20)
            wy = 286 - i * 36
            s.append(rot_oval(wx - sign * 16, wy - 8, 22, 10, sign * -40, fill="white", sw=2.6))
            s.append(rot_oval(wx + sign * 14, wy + 8, 22, 10, sign * 20, fill="white", sw=2.6))
    # ICONIC GIANT TWISTED BAVARIAN BREZEL PRETZEL!
    # Outer plump heart-shaped pretzel loop
    s.append(smooth_poly([
        (300, 214), (424, 198), (514, 294), (506, 444), (414, 566),
        (300, 594), (186, 566), (94, 444), (86, 294), (176, 198)
    ], fill="white", sw=4.8))
    # Three iconic pretzel window cutouts (left upper hole, right upper hole, lower heart hole!)
    s.append(smooth_poly([(154, 304), (214, 266), (264, 336), (232, 404), (156, 386)], fill="white", sw=4.0))
    s.append(smooth_poly([(446, 304), (386, 266), (336, 336), (368, 404), (444, 386)], fill="white", sw=4.0))
    s.append(smooth_poly([(218, 476), (300, 434), (382, 476), (356, 534), (300, 544), (244, 534)], fill="white", sw=4.0))
    # Iconic twisted dough crossover knot in center!
    s.append(rot_oval(300, 396, 54, 26, -34, fill="white", sw=3.6))
    s.append(rot_oval(300, 396, 54, 26, 34, fill="white", sw=3.6))
    # Coarse Bavarian crystal pretzel salt squares sprinkled across golden crust!
    for sx, sy in ((144, 246), (246, 232), (358, 232), (456, 246), (118, 434), (482, 434), (300, 568)):
        s.append(rrect(sx - 8, sy - 8, 16, 16, 3, fill="white", sw=2.4))
    # Festive checkered Bavarian ribbon bow at bottom!
    s.append(smooth_poly([(300, 666), (224, 626), (228, 704)], fill="white", sw=3.6))
    s.append(smooth_poly([(300, 666), (376, 626), (372, 704)], fill="white", sw=3.6))
    s.append(oval(300, 666, 18, 18, fill="white", sw=3.4))
    return s


# === WORLD FESTIVALS & CELEBRATIONS (91–100) ===

def draw_91_thai_loy_krathong():
    """Thai Floating Loy Krathong Basket — folded banana-leaf lotus float with lit candle."""
    s = []
    page_frame(s, style=2)
    # Full harvest moon & twinkling festival night stars overhead
    s.append(oval(446, 134, 46, 46, fill="white", sw=3.4))
    for sx, sy in ((118, 126), (218, 108), (344, 118)):
        s.append(poly(star_pts(sx, sy, 20, 8, 5), fill="white", sw=2.6))
    # Tall glowing yellow candle & twin slender incense sticks rising center!
    s.append(rrect(282, 266, 36, 158, 8, fill="white", sw=3.8))
    s.append(smooth_poly([(300, 262), (272, 224), (300, 154), (328, 224)], fill="white", sw=3.8))
    s.append(smooth_poly([(300, 250), (288, 224), (300, 188), (312, 224)], fill="white", sw=2.2))
    # 3 slender incense sticks fanning behind candle
    for sign in (-1, 1):
        s.append(line(300 + sign * 24, 424, 300 + sign * 68, 246, sw=2.8))
        s.append(oval(300 + sign * 68, 242, 6, 6, fill="white", sw=2.2))
    # Lush crown of folded pointed banana-leaf lotus petals (Krathong)!
    for i in range(9):
        px = 124 + i * 44
        ph = 96 + int(34 * math.sin(math.pi * i / 8.0))
        s.append(poly([(px - 28, 496), (px, 496 - ph), (px + 28, 496)], fill="white", sw=3.6))
        s.append(poly([(px - 14, 496), (px, 496 - ph + 32), (px + 14, 496)], fill="white", sw=2.4))
    # Circular banana-trunk base decorated with marigold blossoms!
    s.append(smooth_poly([
        (88, 496), (512, 496), (484, 594), (396, 626), (204, 626), (116, 594)
    ], fill="white", sw=4.6))
    for fx in (156, 228, 300, 372, 444):
        flower_blossom(s, fx, 548, 24, count=6, r_center=8, sw=2.4)
    # Calm shimmering Thai river ripples floating beneath Krathong
    for wy in (636, 678, 720):
        s.extend(open_curve([(54, wy), (144, wy - 14), (236, wy + 14), (328, wy - 14), (420, wy + 14), (546, wy)], sw=3.0))
    return s


def draw_92_chinese_dragon_boat():
    """Chinese New Year Dragon Boat — carved dragon-headed racing boat with paddles."""
    s = []
    page_frame(s, style=1)
    # Festive floating clouds & sun disk in sky
    s.append(oval(466, 144, 44, 44, fill="white", sw=3.2))
    s.append(rrect(86, 114, 134, 34, 17, fill="white", sw=2.8))
    # Curved feathered Dragon Tail rising proudly at stern (right end)!
    s.append(smooth_poly([
        (456, 466), (526, 396), (542, 314), (496, 336), (476, 404), (426, 456)
    ], fill="white", sw=4.2))
    # Long sleek Dragon-Boat racing hull!
    s.append(smooth_poly([
        (134, 444), (484, 456), (456, 558), (376, 586), (218, 586), (146, 548)
    ], fill="white", sw=4.6))
    # Bold painted dragon scales along boat side!
    for sx in range(196, 440, 40):
        s.append(arc(sx, 514, 24, 24, -65, 65, sw=2.8))
    # Ceremonial drummer's barrel drum & waving festival pennant flags atop boat!
    s.append(rrect(268, 366, 64, 86, 12, fill="white", sw=3.6))
    s.append(line(376, 456, 376, 266, sw=3.8))
    s.append(poly([(376, 266), (474, 296), (376, 336)], fill="white", sw=3.4))
    # Fierce joyful carved Wooden Dragon Head prow rising on left!
    s.append(smooth_poly([
        (176, 466), (156, 336), (186, 266), (134, 236), (76, 266),
        (68, 314), (118, 326), (76, 356), (118, 386), (134, 476)
    ], fill="white", sw=4.4))
    # Dragon horns, flowing mane & big fierce eye!
    s.append(poly([(144, 244), (176, 178), (192, 256)], fill="white", sw=3.4))
    s.append(oval(126, 286, 14, 14, fill="white", sw=3.0))
    s.append(oval(124, 286, 6, 6, fill="black", sw=1.4))
    # 5 rhythmic racing wooden paddles dipping into splashed river waves!
    for px in (218, 268, 318, 368, 418):
        s.append(poly([(px, 536), (px - 18, 636), (px + 10, 644), (px + 16, 536)], fill="white", sw=3.2))
    for wy in (626, 676, 720):
        s.extend(open_curve([(54, wy), (136, wy - 16), (218, wy + 16), (300, wy - 16), (382, wy + 16), (464, wy - 16), (546, wy)], sw=3.2))
    return s


def draw_93_taiwanese_sky_lantern():
    """Taiwanese Floating Sky Lantern — glowing Pingxi paper lantern drifting past hills."""
    s = []
    page_frame(s, style=3)
    # Twinkling night sky stars & two miniature companion lanterns floating afar!
    for sx, sy, r in ((108, 126, 22), (492, 134, 24), (114, 486, 18), (486, 444, 20)):
        s.append(poly(star_pts(sx, sy, r, r * 0.42, 5), fill="white", sw=2.4))
    for lx, ly in ((114, 266), (486, 286)):
        s.append(smooth_poly([(lx - 26, ly - 32), (lx + 26, ly - 32), (lx + 20, ly + 32), (lx - 20, ly + 32)], fill="white", sw=3.0))
        s.append(oval(lx, ly + 32, 18, 7, fill="white", sw=2.4))
    # Soft rolling Pingxi mountain silhouettes along bottom
    s.append(poly([(52, 724), (176, 618), (324, 686), (456, 608), (548, 724)], fill="white", sw=3.4))
    # GRAND HERO PINGXI PAPER SKY LANTERN floating center-high!
    s.append(smooth_poly([
        (164, 154), (300, 108), (436, 154), (464, 294),
        (414, 496), (374, 548), (226, 548), (186, 496), (136, 294)
    ], fill="white", sw=4.8))
    # Curved vertical paper seam panels creating 4-sided lantern volume!
    s.extend(open_curve([(242, 126), (224, 336), (256, 548)], sw=3.0))
    s.extend(open_curve([(358, 126), (376, 336), (344, 548)], sw=3.0))
    # Ornamental lucky wishing medallion painted on center front panel!
    s.append(poly([(300, 218), (372, 314), (300, 410), (228, 314)], fill="white", sw=3.4))
    flower_blossom(s, 300, 314, 34, count=6, r_center=11, sw=2.4)
    # Open bamboo rim ring & warm glowing burner flame at base of lantern!
    s.append(oval(300, 548, 74, 22, fill="white", sw=4.0))
    s.append(line(228, 548, 372, 548, sw=2.6))
    s.append(smooth_poly([(300, 544), (282, 514), (300, 466), (318, 514)], fill="white", sw=3.4))
    return s


def draw_94_brazilian_carnival_crown():
    """Brazilian Carnival Feather Crown — Rio sequined feathered headdress & samba tambourine."""
    s = []
    page_frame(s, style=2)
    # Spectacular dramatic fan of 11 tall Rio Carnival plumes exploding outward!
    for i in range(11):
        ang = -60 + i * 12
        r_len = 294 if i % 2 == 1 else 258
        p0 = pt(300, 434, 86, ang - 90)
        p1 = pt(300, 434, r_len * 0.68, ang - 90 - 6)
        p2 = pt(300, 434, r_len, ang - 90)
        p3 = pt(300, 434, r_len * 0.68, ang - 90 + 6)
        s.append(smooth_poly([p0, p1, p2, p3], fill="white", sw=3.4))
        pm = pt(300, 434, r_len * 0.86, ang - 90)
        s.append(line(p0[0], p0[1], pm[0], pm[1], sw=2.0))
        # Sequined peacock eye-spot near tip of alternating tall feathers
        if i % 2 == 1:
            ex, ey = pt(300, 434, r_len - 32, ang - 90)
            s.append(oval(ex, ey, 11, 14, fill="white", sw=2.4))
    # Jeweled Carnival arched diadem headpiece!
    s.append(smooth_poly([
        (144, 476), (176, 356), (300, 294), (424, 356), (456, 476),
        (414, 496), (300, 434), (186, 496)
    ], fill="white", sw=4.6))
    # Sparkling jeweled teardrops & stars along tiara
    s.append(poly(star_pts(300, 366, 36, 15, 6), fill="white", sw=3.0))
    for sign in (-1, 1):
        s.append(oval(300 + sign * 84, 404, 20, 28, fill="white", sw=2.8))
        s.append(oval(300 + sign * 126, 444, 16, 20, fill="white", sw=2.6))
    # Round Samba Pandeiro tambourine with jingles & ribbon streamers resting below!
    s.append(oval(300, 616, 108, 108, fill="white", sw=4.4))
    s.append(oval(300, 616, 82, 82, fill="white", sw=3.0))
    for i in range(8):
        jx, jy = pt(300, 616, 95, i * 45)
        s.append(oval(jx, jy, 11, 11, fill="white", sw=2.4))
    s.append(poly(star_pts(300, 616, 48, 20, 5), fill="white", sw=2.8))
    return s


def draw_95_venetian_jester_hat():
    """Venetian Carnival Jester Hat — 3-pronged curly jester cap with bells & eye-mask."""
    s = []
    page_frame(s, style=1)
    # 3 Swirly curved Carnival Jester hat horns (left, center, right) tipped with jingle bells!
    # Left sweeping curly horn
    s.append(smooth_poly([
        (232, 344), (156, 246), (86, 256), (76, 344), (116, 348),
        (134, 304), (184, 336), (204, 396)
    ], fill="white", sw=4.2))
    s.append(oval(94, 364, 22, 22, fill="white", sw=3.6))
    # Right sweeping curly horn
    s.append(smooth_poly([
        (368, 344), (444, 246), (514, 256), (524, 344), (484, 348),
        (466, 304), (416, 336), (396, 396)
    ], fill="white", sw=4.2))
    s.append(oval(506, 364, 22, 22, fill="white", sw=3.6))
    # Tall arching center horn!
    s.append(smooth_poly([
        (246, 356), (242, 212), (284, 114), (354, 134), (356, 174),
        (308, 176), (326, 256), (354, 356)
    ], fill="white", sw=4.2))
    s.append(oval(364, 166, 22, 22, fill="white", sw=3.6))
    # Scalloped harlequin headband collar with diamond patches
    s.append(rrect(176, 344, 248, 62, 16, fill="white", sw=4.2))
    for dx in (216, 272, 328, 384):
        s.append(poly([(dx - 18, 375), (dx, 352), (dx + 18, 375), (dx, 398)], fill="white", sw=2.6))
    # Elegant pointed Venetian Carnival Domino Eye-Mask held on wand below!
    s.append(rrect(444, 548, 22, 178, 8, fill="white", sw=3.6))
    s.append(smooth_poly([
        (114, 526), (196, 466), (300, 496), (404, 466), (486, 526),
        (456, 616), (356, 636), (300, 594), (244, 636), (144, 616)
    ], fill="white", sw=4.6))
    for sign in (-1, 1):
        ex = 300 + sign * 82
        s.append(smooth_poly([(ex - 44, 548), (ex, 518), (ex + 44, 548), (ex, 578)], fill="white", sw=3.6))
    s.append(poly([(300, 514), (322, 548), (300, 582), (278, 548)], fill="white", sw=2.8))
    return s


def draw_96_holi_color_bowls():
    """Holi Color Powder Bowls & Pichkari — Indian brass water-blaster & 4 gulal color bowls."""
    s = []
    page_frame(s, style=2)
    # Joyful color splash starbursts in upper sky!
    for sx, sy, r in ((114, 126, 34), (486, 126, 34), (300, 108, 42)):
        s.append(poly(star_pts(sx, sy, r, r * 0.44, 8), fill="white", sw=2.8))
    # Iconic traditional brass Indian Holi Pichkari water-blaster pump crossing horizontally!
    # Left plunger T-handle
    s.append(rrect(68, 266, 28, 126, 12, fill="white", sw=4.0))
    s.append(rrect(96, 314, 72, 30, 8, fill="white", sw=3.8))
    # Main embossed brass cylinder barrel
    s.append(rrect(164, 276, 274, 106, 20, fill="white", sw=4.6))
    s.append(rrect(198, 294, 206, 70, 12, fill="white", sw=2.8))
    for dx in (232, 300, 368):
        s.append(poly([(dx - 22, 329), (dx, 304), (dx + 22, 329), (dx, 354)], fill="white", sw=2.6))
    # Tapered nozzle cone & joyful spraying water droplets on right!
    s.append(poly([(438, 294), (496, 316), (496, 342), (438, 364)], fill="white", sw=4.0))
    for dy in (-36, 0, 36):
        s.append(rot_oval(526, 329 + dy, 16, 9, dy * 0.6, fill="white", sw=2.8))
    # 4 Heaped Festive Bowls of colorful Holi Gulal Powder arranged in 2 rows below!
    bowls = [(176, 514), (424, 514), (176, 676), (424, 676)]
    for bx, by in bowls:
        # Conical heaped mountain of vibrant Holi color powder!
        s.append(smooth_poly([(bx - 82, by - 24), (bx - 32, by - 78), (bx, by - 92), (bx + 32, by - 78), (bx + 82, by - 24)], fill="white", sw=3.8))
        # Round hammered brass bowl holding powder
        s.append(smooth_poly([(bx - 92, by - 24), (bx + 92, by - 24), (bx + 72, by + 36), (bx - 72, by + 36)], fill="white", sw=4.2))
        s.append(rrect(bx - 52, by + 36, 104, 14, 6, fill="white", sw=3.2))
        s.append(line(bx - 82, by + 4, bx + 82, by + 4, sw=2.4))
    return s


def draw_97_scandinavian_maypole():
    """Scandinavian Midsummer Maypole — leaf-wrapped Nordic pole with floral rings & ribbons."""
    s = []
    page_frame(s, style=1)
    # Rolling green Scandinavian midsummer meadow hill & wildflowers below
    s.extend(open_curve([(52, 654), (186, 616), (414, 616), (548, 654)], sw=3.6))
    # Tall vertical birch-leaf wrapped Midsommar pole + horizontal crossbar!
    s.append(rrect(280, 96, 40, 566, 10, fill="white", sw=4.2))
    s.append(rrect(118, 224, 364, 34, 12, fill="white", sw=4.2))
    # Small Nordic crown & floral top finial
    flower_blossom(s, 300, 96, 34, count=6, r_center=11, sw=3.0)
    # Leaf-garland chevron stripes wrapped along pole & crossbar
    for ly in range(156, 626, 44):
        s.append(line(280, ly, 320, ly + 22, sw=2.6))
    # Iconic TWIN HANGING FLORAL WREATH RINGS dangling from left & right ends of crossbar!
    for sign in (-1, 1):
        wx = 300 + sign * 156
        s.append(line(wx, 258, wx, 306, sw=3.4))
        s.append(oval(wx, 376, 72, 72, fill="white", sw=4.2))
        s.append(oval(wx, 376, 44, 44, fill="white", sw=3.2))
        for i in range(8):
            fx, fy = pt(wx, 376, 58, i * 45)
            s.append(oval(fx, fy, 13, 13, fill="white", sw=2.4))
    # Flowing dancing Midsummer ribbons streaming gracefully from pole!
    for sign in (-1, 1):
        s.extend(open_curve([(300 + sign * 20, 260), (300 + sign * 78, 434), (300 + sign * 196, 586)], sw=3.6))
        s.extend(open_curve([(300 + sign * 20, 304), (300 + sign * 56, 486), (300 + sign * 136, 618)], sw=3.2))
    # Meadow daisy blossoms in foreground
    for fx, fy in ((118, 686), (224, 696), (376, 696), (482, 686)):
        flower_blossom(s, fx, fy, 26, count=6, r_center=8, sw=2.6)
    return s


def draw_98_japanese_tanabata_bamboo():
    """Japanese Tanabata Wish Bamboo — bamboo branch hung with Tanzaku wish-strips & crane."""
    s = []
    page_frame(s, style=2)
    # Graceful sweeping diagonal green bamboo stalk arching across page!
    s.append(smooth_poly([(76, 694), (168, 514), (274, 344), (424, 184), (526, 114), (534, 134), (440, 206), (296, 366), (192, 536), (104, 714)], fill="white", sw=4.2))
    # Graceful bamboo leaf clusters sprouting off stalk
    for lx, ly, ang in ((476, 118, -32), (496, 152, 12), (242, 314, -142), (218, 344, -168), (118, 558, -148)):
        s.append(rot_oval(lx, ly, 42, 12, ang, fill="white", sw=2.8))
    # 4 Rectangular fluttering Tanzaku paper wish cards hanging on strings from bamboo!
    cards = [(196, 514, 108), (308, 368, 124), (414, 246, 118), (486, 206, 104)]
    for cx, y_top, h in cards:
        s.append(line(cx, y_top - 36, cx, y_top, sw=2.8))
        s.append(rrect(cx - 32, y_top, 64, h, 8, fill="white", sw=3.6))
        s.append(oval(cx, y_top + 14, 6, 6, fill="white", sw=2.2))
        # Decorative brush-stroke / star motif inside each wish card!
        s.append(line(cx, y_top + 32, cx, y_top + h - 22, sw=2.4))
        s.append(line(cx - 14, y_top + h * 0.55, cx + 14, y_top + h * 0.55, sw=2.2))
    # Iconic folded Japanese Origami Paper Crane (Orizuru) hovering top-left!
    s.append(poly([(104, 214), (192, 134), (226, 224), (164, 256)], fill="white", sw=3.8))
    s.append(poly([(164, 256), (232, 224), (274, 174), (224, 266)], fill="white", sw=3.6))
    s.append(poly([(104, 214), (72, 174), (96, 168), (134, 214)], fill="white", sw=3.4))
    # Tanabata Milky Way festival stars!
    for sx, sy, r in ((344, 118, 24), (464, 578, 30), (356, 646, 22)):
        s.append(poly(star_pts(sx, sy, r, r * 0.42, 5), fill="white", sw=2.6))
    return s


def draw_99_chinese_red_envelope_ingot():
    """Chinese New Year Red Envelope & Gold Ingot — lucky Hongbao, golden Sycee & coins."""
    s = []
    page_frame(s, style=3)
    # Upright ornate Lunar New Year Red Envelope (Hongbao) centered upper-left!
    s.append(rrect(114, 96, 256, 386, 18, fill="white", sw=4.6))
    # Scalloped decorative triangular envelope flap at top
    s.append(smooth_poly([(114, 134), (242, 232), (370, 134), (370, 104), (114, 104)], fill="white", sw=3.8))
    # Ornate circular golden seal emblem on front of Hongbao!
    s.append(oval(242, 294, 72, 72, fill="white", sw=3.8))
    s.append(oval(242, 294, 54, 54, fill="white", sw=2.6))
    flower_blossom(s, 242, 294, 34, count=8, r_center=11, sw=2.4)
    # Corner fretwork accents on envelope
    s.append(rrect(134, 412, 216, 48, 8, fill="white", sw=2.8))
    # ICONIC BOAT-SHAPED GOLDEN SYCEE INGOT (Yuanbao) gleaming in lower-right foreground!
    s.append(smooth_poly([
        (246, 526), (314, 566), (446, 566), (514, 526),
        (534, 588), (484, 676), (276, 676), (226, 588)
    ], fill="white", sw=4.6))
    # Raised rounded oval gold dome nestled in boat cradle!
    s.append(oval(380, 548, 74, 46, fill="white", sw=4.2))
    s.append(oval(380, 548, 46, 26, fill="white", sw=2.4))
    # Two traditional Chinese square-hole lucky gold coins resting beside ingot!
    for cx, cy in ((134, 616), (476, 266)):
        s.append(oval(cx, cy, 54, 54, fill="white", sw=4.0))
        s.append(oval(cx, cy, 40, 40, fill="white", sw=2.4))
        s.append(rrect(cx - 18, cy - 18, 36, 36, 4, fill="white", sw=3.2))
    return s


def draw_100_global_peace_globe():
    """Global Peace Wreath & World Globe — Earth globe ringed by olive leaves, doves & stars."""
    s = []
    page_frame(s, style=1)
    cx, cy = 300, 386
    # Festive sunburst rays & twinkling unity stars around upper sky!
    for sx, sy, r in ((108, 114, 24), (300, 82, 28), (492, 114, 24), (104, 676, 22), (496, 676, 22)):
        s.append(poly(star_pts(sx, sy, r, r * 0.42, 5), fill="white", sw=2.8))
    # Symmetrical peace olive-branch wreath embracing the entire World Globe!
    for sign in (-1, 1):
        s.extend(open_curve([
            (300 + sign * 28, 624), (300 + sign * 176, 568),
            (300 + sign * 206, 386), (300 + sign * 168, 206), (300 + sign * 80, 122)
        ], sw=4.0))
        for lx_off, ly, tilt in ((174, 526, -42), (202, 434, -18), (198, 326, 8), (168, 228, 32), (116, 152, 52)):
            lx = 300 + sign * lx_off
            s.append(rot_oval(lx - sign * 18, ly - 8, 24, 11, sign * (tilt - 18), fill="white", sw=2.6))
            s.append(rot_oval(lx + sign * 14, ly + 8, 22, 10, sign * (tilt + 26), fill="white", sw=2.6))
    # Grand stylized Earth World Globe centered in wreath!
    s.append(oval(cx, cy, 168, 168, fill="white", sw=4.8))
    # Latitude & longitude grid curves
    s.append(oval(cx, cy, 92, 168, fill="none", sw=2.4))
    s.append(line(cx, cy - 168, cx, cy + 168, sw=2.4))
    s.append(line(cx - 168, cy, cx + 168, cy, sw=2.4))
    s.extend(open_curve([(cx - 146, cy - 82), (cx, cy - 58), (cx + 146, cy - 82)], sw=2.2))
    s.extend(open_curve([(cx - 146, cy + 82), (cx, cy + 58), (cx + 146, cy + 82)], sw=2.2))
    # Bold stylized friendly continent landmasses across globe!
    s.append(smooth_poly([(188, 304), (248, 266), (274, 344), (242, 404), (266, 476), (224, 514), (178, 434)], fill="white", sw=3.2))
    s.append(smooth_poly([(324, 266), (404, 294), (434, 386), (396, 486), (336, 466), (318, 366)], fill="white", sw=3.2))
    # Festive Unity Banner Ribbon streaming below globe!
    s.append(poly([(136, 626), (464, 626), (446, 694), (154, 694)], fill="white", sw=4.0))
    s.append(poly([(136, 646), (86, 646), (108, 676), (86, 706), (154, 706)], fill="white", sw=3.4))
    s.append(poly([(464, 646), (514, 646), (492, 676), (514, 706), (446, 706)], fill="white", sw=3.4))
    for rx in (204, 252, 300, 348, 396):
        s.append(oval(rx, 660, 12, 12, fill="white", sw=2.4))
    return s


PART_2B_ITEMS = [
    # Global Musical Instruments (76–80)
    ("Chinese Round Moon-Lute Pipa", "Global Musical Instruments", draw_76_chinese_moon_lute),
    ("West African Kora Bridge Harp", "Global Musical Instruments", draw_77_west_african_kora),
    ("Alpine Swiss Wooden Alphorn", "Global Musical Instruments", draw_78_swiss_alphorn),
    ("Caribbean Steelpan Drum", "Global Musical Instruments", draw_79_caribbean_steelpan),
    ("Indonesian Bamboo Angklung Rattle", "Global Musical Instruments", draw_80_indonesian_angklung),
    # Traditional Tea & World Feasts (81–90)
    ("Japanese Bento Box Lunch", "Traditional Tea & World Feasts", draw_81_japanese_bento_box),
    ("Chinese Bamboo Dim Sum Steamer", "Traditional Tea & World Feasts", draw_82_chinese_dim_sum_steamer),
    ("Mexican Taco & Salsa Fiesta Plate", "Traditional Tea & World Feasts", draw_83_mexican_taco_fiesta),
    ("Italian Wood-Fired Margherita Pizza", "Traditional Tea & World Feasts", draw_84_italian_margherita_pizza),
    ("Moroccan Mint Tea Tray & Glasses", "Traditional Tea & World Feasts", draw_85_moroccan_mint_tea_tray),
    ("French Patisserie Croissant & Teacup", "Traditional Tea & World Feasts", draw_86_french_patisserie_croissant),
    ("Indian Royal Thali Feast Platter", "Traditional Tea & World Feasts", draw_87_indian_royal_thali),
    ("Korean Stone-Bowl Bibimbap", "Traditional Tea & World Feasts", draw_88_korean_bibimbap),
    ("Turkish Baklava & Tulip Tea Glass", "Traditional Tea & World Feasts", draw_89_turkish_baklava_tea),
    ("German Pretzel & Harvest Basket", "Traditional Tea & World Feasts", draw_90_german_pretzel_harvest),
    # World Festivals & Celebrations (91–100)
    ("Thai Floating Loy Krathong Basket", "World Festivals & Celebrations", draw_91_thai_loy_krathong),
    ("Chinese New Year Dragon Boat", "World Festivals & Celebrations", draw_92_chinese_dragon_boat),
    ("Taiwanese Floating Sky Lantern", "World Festivals & Celebrations", draw_93_taiwanese_sky_lantern),
    ("Brazilian Carnival Feather Crown", "World Festivals & Celebrations", draw_94_brazilian_carnival_crown),
    ("Venetian Carnival Jester Hat", "World Festivals & Celebrations", draw_95_venetian_jester_hat),
    ("Holi Color Powder Bowls & Pichkari", "World Festivals & Celebrations", draw_96_holi_color_bowls),
    ("Scandinavian Midsummer Maypole", "World Festivals & Celebrations", draw_97_scandinavian_maypole),
    ("Japanese Tanabata Wish Bamboo", "World Festivals & Celebrations", draw_98_japanese_tanabata_bamboo),
    ("Chinese New Year Red Envelope & Gold Ingot", "World Festivals & Celebrations", draw_99_chinese_red_envelope_ingot),
    ("Global Peace Wreath & World Globe", "World Festivals & Celebrations", draw_100_global_peace_globe),
]
