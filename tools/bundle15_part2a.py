#!/usr/bin/env python3
"""
Medium Bundle 15: World Cultures & Global Traditions
PART 2A (Drawings 51–75 of 100):
  - 51–60: Middle Eastern & Mediterranean
  - 61–70: Pacific & Island Cultures
  - 71–75: Global Musical Instruments (First 5)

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


# === MIDDLE EASTERN & MEDITERRANEAN (51–60) ===

def draw_51_turkish_nazar_talisman():
    """Turkish Nazar Evil-Eye Talisman — hanging glass eye medallion with beaded tassel."""
    s = []
    page_frame(s, style=3)
    # Braided hanging loop & ceramic top beads
    s.append(oval(300, 92, 22, 34, fill="none", sw=4.0))
    s.append(oval(300, 142, 20, 20, fill="white", sw=3.4))
    s.append(oval(300, 178, 16, 16, fill="white", sw=3.2))
    # Ornate scalloped sunburst brass bezel surrounding giant Nazar disk
    for i in range(16):
        ang = i * 22.5
        px, py = pt(300, 368, 174, ang)
        s.append(oval(px, py, 20, 20, fill="white", sw=2.8))
    # Iconic concentric Turkish Nazar glass eye rings!
    s.append(oval(300, 368, 164, 164, fill="white", sw=4.6))
    s.append(oval(300, 368, 122, 122, fill="white", sw=3.8))
    s.append(oval(300, 368, 76, 76, fill="white", sw=3.6))
    s.append(oval(300, 368, 38, 38, fill="black", sw=2.0))
    s.append(oval(286, 354, 11, 11, fill="white", sw=1.2))
    # Hanging miniature side Nazar charms & lush center silk tassel below!
    for sign in (-1, 1):
        cx = 300 + sign * 116
        s.append(line(300 + sign * 92, 514, cx, 578, sw=3.0))
        s.append(oval(cx, 608, 30, 30, fill="white", sw=3.4))
        s.append(oval(cx, 608, 16, 16, fill="white", sw=2.4))
        s.append(oval(cx, 608, 7, 7, fill="black", sw=1.4))
    s.append(line(300, 534, 300, 588, sw=3.4))
    s.append(oval(300, 578, 18, 18, fill="white", sw=3.2))
    s.append(rrect(274, 596, 52, 22, 8, fill="white", sw=3.2))
    s.append(poly([(276, 618), (324, 618), (344, 736), (256, 736)], fill="white", sw=3.8))
    for tx in (276, 292, 308, 324):
        s.append(line(tx, 622, tx, 734, sw=2.2))
    return s


def draw_52_arabian_dallah_pot():
    """Arabian Brass Dallah Coffee Pot — curved long-beaked Bedouin brass coffee pot."""
    s = []
    page_frame(s, style=1)
    # Ornate scalloped brass serving platter
    s.append(poly([(78, 654), (522, 654), (484, 704), (116, 704)], fill="white", sw=4.2))
    s.append(rrect(68, 636, 464, 22, 10, fill="white", sw=3.6))
    # Tall swooping Arabian crescent-beak pouring spout (left side!)
    s.append(smooth_poly([
        (218, 434), (156, 366), (116, 266), (78, 224),
        (114, 214), (176, 266), (232, 366)
    ], fill="white", sw=4.2))
    # Grand scrolling brass handle (right side)
    s.append(smooth_poly([
        (366, 296), (476, 276), (514, 386), (446, 514), (376, 544),
        (366, 518), (424, 492), (482, 392), (452, 308), (366, 324)
    ], fill="white", sw=4.0))
    # Pedestal foot of Dallah
    s.append(poly([(218, 636), (382, 636), (354, 578), (246, 578)], fill="white", sw=4.0))
    # Iconic hourglass Bedouin Dallah body (wide belly tapering to narrow waist & flared collar!)
    s.append(smooth_poly([
        (224, 286), (376, 286), (344, 376), (404, 466),
        (386, 578), (214, 578), (196, 466), (256, 376)
    ], fill="white", sw=4.4))
    # Pointed spire-topped hinged dome lid!
    s.append(smooth_poly([(222, 286), (256, 198), (300, 146), (344, 198), (378, 286)], fill="white", sw=4.2))
    s.append(oval(300, 126, 18, 18, fill="white", sw=3.4))
    s.append(poly([(290, 108), (310, 108), (300, 74)], fill="white", sw=3.2))
    # Embossed arabesque bands across belly & collar
    s.append(rrect(210, 466, 180, 48, 8, fill="white", sw=3.0))
    for dx in (238, 278, 322, 362):
        s.append(poly([(dx - 16, 490), (dx, 472), (dx + 16, 490), (dx, 508)], fill="white", sw=2.4))
    s.append(rrect(248, 356, 104, 26, 6, fill="white", sw=2.8))
    # Small Arabian Finjan coffee cup resting beside Dallah
    s.append(poly([(436, 574), (508, 574), (496, 636), (448, 636)], fill="white", sw=3.4))
    s.append(line(442, 598, 502, 598, sw=2.2))
    return s


def draw_53_moroccan_tagine_dish():
    """Moroccan Clay Tagine Dish — tall conical glazed ceramic cooking tagine on mosaic plate."""
    s = []
    page_frame(s, style=2)
    # Floating steam curls & mosaic tile medallions in upper corners
    for sx in (266, 334):
        s.extend(open_curve([(sx, 148), (sx - 16, 114), (sx + 14, 80)], sw=2.8))
    for cx, cy in ((108, 134), (492, 134)):
        s.append(poly(star_pts(cx, cy, 34, 18, 8), fill="white", sw=2.6))
        s.append(oval(cx, cy, 12, 12, fill="white", sw=2.2))
    # Wide glazed ceramic base dish (bottom half of Tagine)
    s.append(smooth_poly([
        (74, 526), (526, 526), (484, 628), (414, 676), (186, 676), (116, 628)
    ], fill="white", sw=4.6))
    s.append(rrect(176, 676, 248, 24, 10, fill="white", sw=3.8))
    # Painted Moroccan geometric rim band around base bowl
    s.append(rrect(94, 548, 412, 48, 12, fill="white", sw=3.0))
    for mx in range(134, 476, 48):
        s.append(poly([(mx - 18, 572), (mx, 554), (mx + 18, 572), (mx, 590)], fill="white", sw=2.4))
        s.append(oval(mx, 572, 6, 6, fill="white", sw=1.8))
    # Iconic tall conical Moroccan Tagine dome lid with flared steam-knob finial!
    s.append(smooth_poly([
        (98, 526), (168, 366), (264, 214), (336, 214), (432, 366), (502, 526)
    ], fill="white", sw=4.6))
    # Flared hollow knob top finial
    s.append(poly([(264, 214), (336, 214), (354, 166), (246, 166)], fill="white", sw=3.8))
    s.append(oval(300, 166, 54, 14, fill="white", sw=3.2))
    # Hand-painted Moroccan horseshoe arches & teardrops wrapping around cone lid!
    s.append(line(166, 376, 434, 376, sw=3.0))
    s.append(line(126, 466, 474, 466, sw=3.0))
    for ax in (184, 262, 338, 416):
        arch = [(ax - 26, 466)] + [(ax + 26 * math.cos(math.radians(a)), 418 + 28 * math.sin(math.radians(a))) for a in range(180, 361, 20)] + [(ax + 26, 466)]
        s.append(poly(arch, fill="white", sw=2.6))
    for tx in (224, 300, 376):
        s.append(oval(tx, 326, 20, 26, fill="white", sw=2.6))
        s.append(oval(tx, 326, 8, 11, fill="white", sw=2.0))
    return s


def draw_54_persian_flying_carpet():
    """Persian Woven Flying Carpet — fringed ornamental medallion rug over desert sky."""
    s = []
    page_frame(s, style=3)
    # Magical desert crescent moon & starry night sky around floating carpet!
    s.append(crescent_moon_poly(112, 134, 44, 34, 18, -8, sw=3.4))
    for sx, sy, r in ((478, 126, 28), (488, 636, 24), (104, 626, 22), (300, 96, 20)):
        s.append(poly(star_pts(sx, sy, r, r * 0.42, 5), fill="white", sw=2.6))
    # Fluffy stylized clouds below floating carpet
    s.append(rrect(76, 654, 144, 36, 18, fill="white", sw=3.0))
    s.append(rrect(368, 668, 152, 36, 18, fill="white", sw=3.0))
    # Graceful billowing 3D perspective Persian carpet polygon!
    rug_pts = [
        (134, 214), (476, 184), (496, 366), (464, 594),
        (114, 624), (104, 414)
    ]
    s.append(poly(rug_pts, fill="white", sw=4.6))
    # Outer ornamental carpet border frame
    s.append(poly([(158, 238), (452, 212), (468, 366), (440, 568), (138, 594), (128, 414)], fill="white", sw=3.2))
    # Inner carpet field panel
    s.append(poly([(188, 268), (422, 246), (436, 368), (410, 538), (168, 562), (160, 412)], fill="white", sw=2.8))
    # Grand Persian scalloped diamond medallion centered on carpet!
    s.append(poly([(300, 294), (394, 404), (300, 514), (206, 404)], fill="white", sw=3.6))
    s.append(poly([(300, 326), (362, 404), (300, 482), (238, 404)], fill="white", sw=2.6))
    flower_blossom(s, 300, 404, 34, count=8, r_center=11, sw=2.4)
    # 4 corner floral spandrel medallions inside field
    for cx, cy in ((208, 298), (398, 282), (202, 522), (390, 504)):
        s.append(oval(cx, cy, 20, 20, fill="white", sw=2.4))
    # Corner fluttering silk tassels & woven fringes along top & bottom carpet hems!
    for i in range(9):
        t = i / 8.0
        tx = 144 + (464 - 144) * t
        ty = 212 + (184 - 212) * t
        s.append(line(tx, ty, tx - 6, ty - 28, sw=2.4))
        bx = 124 + (454 - 124) * t
        by = 622 + (594 - 622) * t
        s.append(line(bx, by, bx - 6, by + 28, sw=2.4))
    for tx, ty in ((128, 214), (482, 184), (108, 624), (470, 594)):
        s.append(oval(tx, ty, 14, 14, fill="white", sw=3.0))
    return s


def draw_55_egyptian_nile_felucca():
    """Egyptian Papyrus Reed Felucca Boat — Nile lateen-sail boat drifting past pyramids."""
    s = []
    page_frame(s, style=1)
    # Radiant Egyptian sun & twin Great Pyramids of Giza on distant desert bank!
    s.append(oval(144, 152, 46, 46, fill="white", sw=3.4))
    s.append(poly([(52, 526), (176, 336), (306, 526)], fill="white", sw=3.4))
    s.append(line(176, 336, 212, 526, sw=2.4))
    s.append(poly([(244, 526), (344, 396), (446, 526)], fill="white", sw=3.2))
    s.append(line(344, 396, 368, 526, sw=2.2))
    # Nile riverbank palm tree (far right)
    s.append(poly([(468, 526), (476, 376), (492, 376), (488, 526)], fill="white", sw=3.0))
    for ang in (-145, -105, -55, -15, 25):
        px, py = pt(484, 376, 36, ang)
        s.append(rot_oval(px, py, 28, 11, ang, fill="white", sw=2.4))
    # Sweeping tall triangular Egyptian Lateen sail billowing across sky!
    # Diagonal wooden yardarm mast
    s.append(line(276, 546, 286, 206, sw=4.6))
    s.append(line(118, 444, 486, 114, sw=5.0))
    s.append(smooth_poly([
        (476, 126), (456, 326), (404, 466), (256, 496), (132, 444), (276, 304)
    ], fill="white", sw=4.2))
    # Decorative horizontal sail-cloth stitch seams & Eye of Horus stripe
    for sy in (266, 344, 418):
        s.append(line(250 + (418 - sy) * 0.45, sy, 446 - (sy - 266) * 0.2, sy, sw=2.4))
    # Graceful upturned crescent wooden Felucca hull floating on Nile!
    s.append(smooth_poly([
        (78, 504), (176, 548), (414, 548), (524, 504),
        (484, 626), (384, 654), (216, 654), (116, 626)
    ], fill="white", sw=4.6))
    # Painted lotus frieze stripe along hull
    s.extend(open_curve([(112, 578), (300, 606), (488, 578)], sw=3.0))
    for hx in (186, 244, 300, 356, 414):
        s.append(oval(hx, 616, 11, 11, fill="white", sw=2.4))
    # Shimmering Nile river ripples across foreground
    for wy in (664, 704, 738):
        s.extend(open_curve([(54, wy), (144, wy - 14), (236, wy + 14), (328, wy - 14), (420, wy + 14), (546, wy)], sw=3.0))
    return s


def draw_56_turkish_iznik_vase():
    """Turkish Ceramic Tulip Iznik Vase — Ottoman pottery vase painted with stylized tulips."""
    s = []
    page_frame(s, style=2)
    # Ornate carved wooden pedestal stand
    s.append(poly([(164, 676), (436, 676), (456, 718), (144, 718)], fill="white", sw=3.8))
    # Classic bulbous Ottoman Iznik ceramic vase silhouette (flared rim, narrow neck, plump body!)
    s.append(smooth_poly([
        (204, 114), (396, 114), (362, 186), (354, 276), (456, 384),
        (466, 514), (404, 636), (374, 676), (226, 676), (196, 636),
        (134, 514), (144, 384), (246, 276), (238, 186)
    ], fill="white", sw=4.6))
    # Flared ceramic mouth rim oval
    s.append(oval(300, 114, 96, 18, fill="white", sw=3.6))
    # Decorative neck collar geometric petals
    s.append(rrect(240, 236, 120, 38, 8, fill="white", sw=3.0))
    for nx in (264, 300, 336):
        s.append(oval(nx, 255, 11, 11, fill="white", sw=2.2))
    # Lower scalloped Ottoman lappet band around foot
    s.append(line(196, 608, 404, 608, sw=3.0))
    for lx in (224, 262, 300, 338, 376):
        s.append(poly([(lx - 18, 674), (lx, 622), (lx + 18, 674)], fill="white", sw=2.4))
    # Iconic bold painted Iznik Tulips & sweeping Saz leaves filling the plump belly!
    # Center hero Turkish tulip
    s.append(line(300, 586, 300, 444, sw=3.6))
    s.append(smooth_poly([(256, 404), (274, 344), (300, 392), (326, 344), (344, 404), (332, 456), (300, 474), (268, 456)], fill="white", sw=3.6))
    s.append(smooth_poly([(284, 396), (300, 334), (316, 396), (300, 454)], fill="white", sw=2.8))
    # Flanking curved Turkish tulips (left & right)
    for sign in (-1, 1):
        tx = 300 + sign * 96
        s.extend(open_curve([(300, 578), (300 + sign * 64, 526), (tx, 466)], sw=3.2))
        s.append(smooth_poly([(tx - 24, 434), (tx, 392), (tx + 24, 434), (tx + 18, 474), (tx - 18, 474)], fill="white", sw=3.2))
        # Sweeping serrated Saz leaf
        s.append(smooth_poly([(300 + sign * 18, 580), (300 + sign * 86, 558), (300 + sign * 124, 514), (300 + sign * 64, 526)], fill="white", sw=2.8))
    return s


def draw_57_arabian_oud_lute():
    """Arabian Desert Oud & Crescent — pear-shaped Middle Eastern Oud lute & arched palm."""
    s = []
    page_frame(s, style=1)
    # Desert crescent moon & star in upper-right sky
    s.append(crescent_moon_poly(466, 134, 42, 32, 16, -8, sw=3.2))
    s.append(poly(star_pts(402, 114, 18, 8, 5), fill="white", sw=2.4))
    # Bent pegbox headstock (iconic sharply angled Oud tuning pegbox at top-left!)
    s.append(poly([(256, 114), (344, 114), (328, 224), (272, 224)], fill="white", sw=3.8))
    for py in (134, 164, 194):
        s.append(line(232, py, 266, py, sw=3.2))
        s.append(oval(226, py, 8, 8, fill="white", sw=2.4))
        s.append(line(334, py, 368, py, sw=3.2))
        s.append(oval(374, py, 8, 8, fill="white", sw=2.4))
    # Fretless wooden neck extending into grand pear-shaped Oud soundboard!
    s.append(poly([(274, 224), (326, 224), (336, 366), (264, 366)], fill="white", sw=4.0))
    # Deep pear-shaped striped Oud resonator body!
    s.append(smooth_poly([
        (264, 344), (336, 344), (446, 434), (464, 566),
        (414, 686), (300, 724), (186, 686), (136, 566), (154, 434)
    ], fill="white", sw=4.6))
    # Three iconic circular geometric carved Oud sound-hole rosettes (1 large + 2 small!)
    s.append(oval(300, 486, 58, 58, fill="white", sw=3.6))
    s.append(poly(star_pts(300, 486, 46, 20, 8), fill="white", sw=2.6))
    s.append(oval(300, 486, 14, 14, fill="white", sw=2.2))
    for sx in (212, 388):
        s.append(oval(sx, 544, 26, 26, fill="white", sw=3.0))
        s.append(oval(sx, 544, 12, 12, fill="white", sw=2.0))
    # Tailpiece wooden bridge & 6 crisp strings running from pegbox to bridge!
    s.append(rrect(218, 636, 164, 26, 8, fill="white", sw=3.6))
    for i in range(6):
        tx = 282 + i * 7.2
        bx = 248 + i * 20.8
        s.append(line(tx, 224, bx, 636, sw=2.0))
    return s


def draw_58_lebanese_cedar_mosaic():
    """Lebanese Cedar & Sun Mosaic — bold mountain cedar framed inside octagonal tile arch."""
    s = []
    page_frame(s, style=3)
    # Grand octagonal Levantine ceramic mosaic tile frame!
    oct_out = reg_poly(300, 400, 246, 8, 22.5)
    oct_in = reg_poly(300, 400, 212, 8, 22.5)
    s.append(poly(oct_out, fill="white", sw=4.6))
    s.append(poly(oct_in, fill="white", sw=3.4))
    # Corner geometric mosaic diamonds outside octagon
    for cx, cy in ((96, 108), (504, 108), (96, 692), (504, 692)):
        s.append(poly(star_pts(cx, cy, 34, 15, 8), fill="white", sw=2.6))
    # Radiant rising sun & mountain horizon inside tile
    s.append(oval(300, 294, 68, 68, fill="white", sw=3.0))
    s.append(poly([(124, 548), (218, 476), (300, 514), (386, 476), (476, 548)], fill="white", sw=3.0))
    # Iconic tiered flat-bough Lebanese Cedar tree standing proud center!
    # Sturdy tapering cedar trunk & roots
    s.append(poly([(278, 486), (322, 486), (344, 586), (256, 586)], fill="white", sw=4.0))
    # 5 bold tiered horizontal evergreen cedar bough layers!
    tiers = [
        (492, 168, 44),
        (434, 148, 42),
        (378, 122, 40),
        (324, 92, 38),
        (272, 58, 40),
    ]
    for ty, hw, h in tiers:
        s.append(poly([
            (300 - hw, ty), (300 - hw * 0.65, ty - h), (300, ty - h * 1.15),
            (300 + hw * 0.65, ty - h), (300 + hw, ty), (300 + hw * 0.45, ty + 12),
            (300, ty + 6), (300 - hw * 0.45, ty + 12)
        ], fill="white", sw=3.6))
    # Geometric ribbon banner below octagon
    s.append(rrect(152, 668, 296, 46, 12, fill="white", sw=3.4))
    for bx in (204, 252, 300, 348, 396):
        s.append(poly([(bx - 14, 691), (bx, 676), (bx + 14, 691), (bx, 706)], fill="white", sw=2.2))
    return s


def draw_59_moroccan_babouche_slippers():
    """Moroccan Pointed Babouche Slippers — embroidered leather slippers on arched cushion."""
    s = []
    page_frame(s, style=2)
    # Ornate arched Moroccan keyhole window frame behind slippers
    s.append(rrect(68, 72, 464, 656, 20, fill="white", sw=3.2))
    s.append(oval(300, 212, 118, 118, fill="white", sw=3.0))
    flower_blossom(s, 300, 212, 52, count=8, r_center=16, sw=2.6)
    # Plump embroidered leather floor pouf cushion below
    s.append(smooth_poly([
        (96, 586), (176, 548), (424, 548), (504, 586),
        (514, 666), (434, 704), (166, 704), (86, 666)
    ], fill="white", sw=4.2))
    for px in (156, 228, 300, 372, 444):
        s.append(poly([(px - 22, 628), (px, 594), (px + 22, 628), (px, 662)], fill="white", sw=2.6))
    # UPPER SLIPPER (pointing right with upturned genie toe!)
    s.append(smooth_poly([
        (114, 384), (242, 366), (366, 396), (464, 384), (508, 336),
        (494, 434), (414, 476), (156, 476), (104, 436)
    ], fill="white", sw=4.4))
    s.append(oval(184, 386, 58, 18, fill="white", sw=3.2))
    # Embroidered Moroccan filigree diamond on vamp
    s.append(poly([(336, 404), (394, 434), (336, 462), (278, 434)], fill="white", sw=2.8))
    s.append(oval(336, 434, 12, 12, fill="white", sw=2.2))
    # LOWER SLIPPER (pointing left, foreground!)
    s.append(smooth_poly([
        (486, 476), (358, 458), (234, 488), (136, 476), (92, 428),
        (106, 526), (186, 568), (444, 568), (496, 528)
    ], fill="white", sw=4.4))
    s.append(oval(416, 478, 58, 18, fill="white", sw=3.2))
    s.append(poly([(264, 496), (322, 526), (264, 554), (206, 526)], fill="white", sw=2.8))
    s.append(oval(264, 526, 12, 12, fill="white", sw=2.2))
    return s


def draw_60_mediterranean_olive_jug():
    """Mediterranean Terracotta Olive Jug — rustic twin-handled olive-oil jug & lemon sprigs."""
    s = []
    page_frame(s, style=1)
    # Stone Mediterranean table ledge
    s.append(rrect(64, 676, 472, 36, 10, fill="white", sw=3.8))
    # Twin curved pottery ear handles left & right
    for sign in (-1, 1):
        s.append(smooth_poly([
            (300 + sign * 58, 196), (300 + sign * 156, 206), (300 + sign * 174, 314),
            (300 + sign * 134, 394), (300 + sign * 106, 376), (300 + sign * 138, 308),
            (300 + sign * 124, 232), (300 + sign * 54, 224)
        ], fill="white", sw=4.0))
    # Tall terracotta olive-oil jug body
    s.append(smooth_poly([
        (228, 144), (372, 144), (344, 212), (356, 286), (444, 404),
        (434, 558), (374, 676), (226, 676), (166, 558), (156, 404),
        (244, 286), (256, 212)
    ], fill="white", sw=4.6))
    # Rolled lip & cork stopper at top
    s.append(rrect(220, 126, 160, 26, 10, fill="white", sw=3.8))
    s.append(poly([(256, 126), (268, 86), (332, 86), (344, 126)], fill="white", sw=3.4))
    # Rustic wavy Mediterranean bands & painted olive sprig on belly!
    s.append(line(164, 418, 436, 418, sw=3.0))
    s.append(line(184, 578, 416, 578, sw=3.0))
    s.extend(open_curve([(226, 548), (284, 496), (366, 444)], sw=3.4))
    for lx, ly, tilt in ((256, 494, -36), (314, 456, -24), (324, 514, 24), (274, 542, 34)):
        s.append(rot_oval(lx, ly, 26, 11, tilt, fill="white", sw=2.6))
    for ox, oy in ((286, 486), (344, 476), (256, 526)):
        s.append(oval(ox, oy, 12, 15, fill="white", sw=2.6))
    # Fresh Mediterranean lemons & leaves resting beside jug on stone table!
    for lx, tilt in ((118, -18), (482, 18)):
        s.append(rot_oval(lx, 636, 48, 34, tilt, fill="white", sw=3.6))
        s.append(oval(lx - 44 if lx < 300 else lx + 44, 628, 10, 10, fill="white", sw=2.6))
        s.append(rot_oval(lx, 594, 26, 12, -tilt, fill="white", sw=2.6))
    return s


# === PACIFIC & ISLAND CULTURES (61–70) ===

def draw_61_hawaiian_ukulele_hibiscus():
    """Hawaiian Ukulele & Hibiscus — 4-string island ukulele wreathed with hibiscus blossoms."""
    s = []
    page_frame(s, style=2)
    # Tilted island Ukulele headstock & tuning pegs (upper-right)
    # Wait: upright clean centerpiece ukulele is even crisper & super iconic!
    # Headstock & 4 tuning pegs
    s.append(rrect(256, 86, 88, 92, 14, fill="white", sw=4.0))
    for py in (114, 152):
        s.append(line(226, py, 256, py, sw=3.4))
        s.append(oval(218, py, 10, 10, fill="white", sw=2.8))
        s.append(line(344, py, 374, py, sw=3.4))
        s.append(oval(382, py, 10, 10, fill="white", sw=2.8))
    # Fretted ukulele neck
    s.append(poly([(274, 178), (326, 178), (334, 376), (266, 376)], fill="white", sw=4.0))
    for fy in (212, 246, 280, 314, 348):
        s.append(line(272, fy, 328, fy, sw=2.2))
    # Classic figure-8 warm mahogany ukulele body!
    s.append(smooth_poly([
        (264, 366), (336, 366), (414, 396), (434, 466), (384, 518),
        (448, 578), (446, 676), (376, 728), (224, 728), (154, 676),
        (152, 578), (216, 518), (166, 466), (186, 396)
    ], fill="white", sw=4.6))
    # Soundhole with tropical patterned rosette ring & bridge
    s.append(oval(300, 486, 54, 54, fill="white", sw=3.8))
    s.append(oval(300, 486, 40, 40, fill="white", sw=2.6))
    s.append(rrect(236, 616, 128, 28, 8, fill="white", sw=3.6))
    # 4 ukulele strings
    for i in range(4):
        sx = 282 + i * 12
        s.append(line(sx, 178, sx, 616, sw=2.0))
    # Lush tropical Hawaiian Hibiscus blossoms & palm fronds framing ukulele!
    for hx, hy, r in ((134, 314, 44), (466, 326, 44), (126, 676, 36), (474, 676, 36)):
        flower_blossom(s, hx, hy, r, count=5, r_center=11, sw=3.0)
        # Signature hibiscus stamen pistil
        s.append(line(hx, hy, hx + 18, hy - 22, sw=2.8))
        s.append(oval(hx + 20, hy - 24, 6, 6, fill="white", sw=2.2))
    return s


def draw_62_polynesian_outrigger_canoe():
    """Polynesian Outrigger Canoe — carved wooden voyaging canoe with crab-claw sail."""
    s = []
    page_frame(s, style=1)
    # Tropical island sun & distant volcanic island peak
    s.append(oval(446, 154, 46, 46, fill="white", sw=3.4))
    s.append(poly([(56, 566), (144, 466), (236, 566)], fill="white", sw=3.0))
    # Iconic Polynesian inverted-teardrop woven pandanus crab-claw sail!
    s.append(smooth_poly([
        (264, 514), (214, 344), (192, 134), (284, 214),
        (366, 126), (396, 314), (356, 466)
    ], fill="white", sw=4.4))
    # Wooden sail booms & woven chevron sail bands
    s.append(line(264, 514, 192, 134, sw=4.2))
    s.append(line(264, 514, 366, 126, sw=4.2))
    s.extend(open_curve([(218, 286), (296, 314), (376, 286)], sw=2.6))
    s.extend(open_curve([(238, 376), (304, 404), (366, 376)], sw=2.6))
    # Long carved wooden canoe hull with high carved stern & bow prows!
    s.append(smooth_poly([
        (68, 486), (136, 536), (456, 536), (534, 476),
        (496, 594), (396, 626), (204, 626), (104, 594)
    ], fill="white", sw=4.6))
    # Carved Polynesian triangle band along canoe hull
    for tx in range(156, 456, 36):
        s.append(poly([(tx - 16, 588), (tx, 552), (tx + 16, 588)], fill="white", sw=2.4))
    # Wooden cross-booms (Iako) & parallel floating wooden Outrigger log (Ama) in foreground!
    for bx in (218, 382):
        s.append(line(bx, 586, bx - 18, 654, sw=4.6))
    s.append(smooth_poly([(124, 654), (446, 654), (476, 676), (434, 694), (136, 694), (96, 676)], fill="white", sw=4.2))
    # Rolling Pacific ocean waves across bottom
    for wy in (694, 734):
        s.extend(open_curve([(54, wy), (136, wy - 14), (218, wy + 14), (300, wy - 14), (382, wy + 14), (464, wy - 14), (546, wy)], sw=3.2))
    return s


def draw_63_easter_island_moai():
    """Easter Island Moai Stone Statue — monumental carved Rapa Nui Moai with topknot."""
    s = []
    page_frame(s, style=3)
    # Rolling grassy Rapa Nui volcanic hillside & ocean horizon
    s.extend(open_curve([(50, 566), (168, 534), (432, 534), (550, 566)], sw=3.4))
    s.append(oval(126, 152, 42, 42, fill="white", sw=3.2))
    s.append(rrect(424, 152, 104, 28, 14, fill="white", sw=2.8))
    # Ceremonial stone platform (Ahu) supporting the Moai
    s.append(rrect(96, 654, 408, 66, 8, fill="white", sw=4.2))
    for sx in (186, 276, 366, 444):
        s.append(line(sx, 654, sx, 720, sw=2.6))
    s.append(line(96, 688, 504, 688, sw=2.4))
    # Iconic red scoria cylindrical Pukao stone topknot balanced atop Moai head!
    s.append(rrect(210, 96, 180, 92, 22, fill="white", sw=4.4))
    s.append(rrect(264, 70, 72, 30, 10, fill="white", sw=3.6))
    # Monumental angular carved stone Moai head, long ears & heavy brow!
    s.append(poly([
        (216, 188), (384, 188), (414, 466), (394, 526),
        (366, 548), (426, 578), (446, 654), (154, 654),
        (174, 578), (234, 548), (206, 526), (186, 466)
    ], fill="white", sw=4.6))
    # Long carved rectangular Moai ears left & right
    s.append(rrect(164, 314, 34, 138, 10, fill="white", sw=3.8))
    s.append(rrect(402, 314, 34, 138, 10, fill="white", sw=3.8))
    # Heavy overhanging carved brow ridge & deep-set coral eyes!
    s.append(poly([(196, 256), (404, 256), (394, 294), (206, 294)], fill="white", sw=3.8))
    for sign in (-1, 1):
        ex = 300 + sign * 52
        s.append(oval(ex, 326, 28, 20, fill="white", sw=3.4))
        s.append(oval(ex, 326, 11, 11, fill="black", sw=1.5))
    # Iconic long straight flared volcanic stone nose!
    s.append(poly([(276, 294), (324, 294), (344, 444), (256, 444)], fill="white", sw=4.0))
    # Sculpted pursed stone lips & prominent chin
    s.append(rrect(246, 476, 108, 28, 12, fill="white", sw=3.6))
    s.append(line(252, 490, 348, 490, sw=2.4))
    # Carved collarbone & folded stone hands across chest
    s.append(line(212, 588, 388, 588, sw=3.0))
    s.append(rrect(198, 614, 92, 26, 8, fill="white", sw=2.8))
    s.append(rrect(310, 614, 92, 26, 8, fill="white", sw=2.8))
    return s


def draw_64_maori_koru_hook():
    """Maori Carved Koru Fern Spiral — New Zealand greenstone Hei-Matau fishhook & fern."""
    s = []
    page_frame(s, style=1)
    # Braided flax lashing cord at top of pendant
    s.extend(open_curve([(210, 56), (264, 126), (300, 148)], sw=4.0))
    s.extend(open_curve([(390, 56), (336, 126), (300, 148)], sw=4.0))
    s.append(rrect(268, 134, 64, 52, 10, fill="white", sw=3.8))
    for ly in (148, 162, 174):
        s.append(line(270, ly, 330, ly, sw=2.4))
    # Iconic sweeping curved Maori Hei-Matau carved jade fishhook amulet!
    s.append(smooth_poly([
        (274, 186), (330, 186), (334, 344), (356, 514), (424, 548),
        (466, 476), (434, 412), (484, 386), (522, 476), (484, 614),
        (366, 694), (224, 686), (136, 594), (118, 456), (168, 326),
        (254, 246)
    ], fill="white", sw=4.8))
    # Inner negative-space teardrop carving inside hook curve!
    s.append(smooth_poly([
        (256, 336), (284, 476), (326, 594), (242, 608), (186, 526), (194, 412)
    ], fill="white", sw=3.8))
    # Carved Maori Koru unfurling silver-fern spirals decorating the greenstone blade!
    for cx, cy, r in ((214, 314, 32), (244, 646, 30), (424, 618, 34)):
        s.append(oval(cx, cy, r, r, fill="white", sw=2.8))
        s.append(oval(cx, cy, r * 0.48, r * 0.48, fill="white", sw=2.2))
    # Twin symmetrical unfurling Koru fern fronds flanking upper sides!
    for sign in (-1, 1):
        s.extend(open_curve([(300 + sign * 86, 198), (300 + sign * 156, 136), (300 + sign * 184, 214), (300 + sign * 144, 236)], sw=3.6))
        s.append(oval(300 + sign * 144, 218, 16, 16, fill="white", sw=2.8))
    return s


def draw_65_hawaiian_plumeria_lei():
    """Hawaiian Plumeria Flower Lei — circular tropical garland necklace of blossoms & leaves."""
    s = []
    page_frame(s, style=2)
    cx, cy = 300, 400
    # Lush tropical monstera & ti leaves radiating behind garland ring!
    for i in range(12):
        ang = i * 30 + 15
        lx, ly = pt(cx, cy, 204, ang)
        s.append(rot_oval(lx, ly, 42, 20, ang, fill="white", sw=3.0))
        lx2, ly2 = pt(cx, cy, 134, ang)
        s.append(rot_oval(lx2, ly2, 32, 16, ang + 180, fill="white", sw=2.6))
    # 12 plump overlapping 5-petal Hawaiian Plumeria flowers forming the circular Lei!
    for i in range(12):
        ang = i * 30 - 90
        fx, fy = pt(cx, cy, 168, ang)
        flower_blossom(s, fx, fy, 42, count=5, r_center=12, sw=3.0)
    # Festive silk ribbon bow & central tropical shell charm hanging inside ring!
    s.append(smooth_poly([(300, 396), (232, 356), (236, 428)], fill="white", sw=3.4))
    s.append(smooth_poly([(300, 396), (368, 356), (364, 428)], fill="white", sw=3.4))
    s.append(oval(300, 396, 18, 18, fill="white", sw=3.4))
    s.extend(open_curve([(292, 412), (274, 476), (254, 514)], sw=3.2))
    s.extend(open_curve([(308, 412), (326, 476), (346, 514)], sw=3.2))
    # Small starfish/shell accents in corners
    for sx, sy in ((104, 114), (496, 114), (104, 686), (496, 686)):
        s.append(poly(star_pts(sx, sy, 28, 11, 5), fill="white", sw=2.6))
    return s


def draw_66_fijian_kava_bowl():
    """Fijian Carved Wooden Kava Bowl — multi-legged Tanoa bowl with coconut cup & cord."""
    s = []
    page_frame(s, style=3)
    # Woven Fijian pandanus floor mat beneath bowl
    s.append(rrect(64, 594, 472, 126, 16, fill="white", sw=3.8))
    for mx in range(114, 500, 52):
        s.append(line(mx, 596, mx, 718, sw=2.0))
    for my in (636, 678):
        s.append(line(66, my, 534, my, sw=2.0))
    # Four sturdy carved round wooden legs of the ceremonial Tanoa bowl!
    for lx in (144, 242, 358, 456):
        s.append(rrect(lx - 18, 456, 36, 178, 10, fill="white", sw=4.0))
    # Wide shallow carved hardwood circular Kava bowl (Tanoa)
    s.append(smooth_poly([
        (76, 336), (524, 336), (494, 444), (414, 504), (186, 504), (106, 444)
    ], fill="white", sw=4.6))
    # Wide elliptical top rim showing calm ceremonial liquid ripples inside!
    s.append(oval(300, 336, 224, 62, fill="white", sw=4.2))
    s.append(oval(300, 336, 194, 46, fill="white", sw=2.8))
    s.append(oval(300, 336, 94, 20, fill="none", sw=2.2))
    # Ceremonial braided coconut-fiber cord (Magimagi) with white cowrie shells hanging front!
    s.extend(open_curve([(300, 504), (274, 566), (326, 616), (300, 668)], sw=4.0))
    for cx, cy in ((284, 558), (316, 608), (300, 672)):
        s.append(oval(cx, cy, 16, 12, fill="white", sw=2.8))
        s.append(line(cx - 10, cy, cx + 10, cy, sw=2.0))
    # Half-coconut Bilo drinking cup resting beside Tanoa + hibiscus flowers above!
    s.append(smooth_poly([(374, 588), (496, 588), (484, 646), (435, 666), (386, 646)], fill="white", sw=3.8))
    s.append(oval(435, 588, 61, 16, fill="white", sw=3.2))
    flower_blossom(s, 144, 174, 38, count=5, r_center=11, sw=2.8)
    flower_blossom(s, 456, 174, 38, count=5, r_center=11, sw=2.8)
    flower_blossom(s, 300, 144, 44, count=5, r_center=13, sw=3.0)
    return s


def draw_67_australian_didgeridoo_boomerang():
    """Australian Painted Didgeridoo & Boomerang — curved boomerang crossed with didgeridoo."""
    s = []
    page_frame(s, style=1)
    # Long diagonal eucalyptus Didgeridoo tube (flaring toward lower-right!)
    s.append(poly([
        (114, 114), (168, 86), (496, 646), (414, 706)
    ], fill="white", sw=4.6))
    # Flared open bottom bell rim & mouthpiece ring
    s.append(rot_oval(141, 100, 32, 16, -28, fill="white", sw=3.6))
    s.append(rot_oval(455, 676, 52, 24, -34, fill="white", sw=3.8))
    # Traditional geometric ochre rings & dot-art bands painted along didgeridoo!
    for t in (0.24, 0.42, 0.62, 0.80):
        lx = 114 + (414 - 114) * t
        ly = 114 + (706 - 114) * t
        rx = 168 + (496 - 168) * t
        ry = 86 + (646 - 86) * t
        s.append(line(lx, ly, rx, ry, sw=3.2))
        mx, my = (lx + rx) * 0.5, (ly + ry) * 0.5
        s.append(oval(mx, my, 12, 12, fill="white", sw=2.4))
    # Classic sweeping V-curved Australian wooden Boomerang crossing in front!
    s.append(smooth_poly([
        (86, 548), (194, 386), (344, 246), (496, 198), (514, 254),
        (376, 314), (242, 434), (138, 594)
    ], fill="white", sw=4.6))
    # Ceremonial dot-painting circles & sun rings along boomerang curve!
    for bx, by, r in ((156, 514, 16), (224, 418, 18), (308, 336, 20), (394, 274, 18), (464, 236, 14)):
        s.append(oval(bx, by, r, r, fill="white", sw=2.6))
        s.append(oval(bx, by, r * 0.42, r * 0.42, fill="white", sw=2.0))
    # Stylized desert sun & tracks in opposite corners
    s.append(oval(464, 486, 44, 44, fill="white", sw=3.2))
    s.append(oval(464, 486, 24, 24, fill="white", sw=2.4))
    s.append(oval(134, 304, 34, 34, fill="white", sw=3.0))
    s.append(oval(134, 304, 16, 16, fill="white", sw=2.2))
    return s


def draw_68_samoan_tapa_cloth():
    """Samoan Tapa Bark-Cloth Banner — geometric Siapo bark-cloth panels of stars & waves."""
    s = []
    page_frame(s, style=3)
    # Main fringed square-ish Samoan Siapo Tapa bark-cloth tapestry!
    s.append(rrect(74, 86, 452, 628, 10, fill="white", sw=4.6))
    # Bold 3-row x 2-column grid of classic Samoan Siapo geometric blocks
    s.append(line(300, 86, 300, 714, sw=4.0))
    for y in (294, 504):
        s.append(line(74, y, 526, y, sw=4.0))
    # Panel (0,0): Pacific 8-point compass star
    s.append(poly(star_pts(187, 190, 82, 34, 8), fill="white", sw=3.2))
    s.append(oval(187, 190, 22, 22, fill="white", sw=2.6))
    # Panel (0,1): Stacked ocean wave chevrons
    for wy in (134, 184, 234):
        s.append(poly([(96, wy + 26), (144 + 226, wy - 14), (190 + 226, wy + 26), (236 + 226, wy - 14), (504, wy + 26)], fill="none", sw=3.2))
    # Panel (1,0): Iconic Tapa hourglass fish-tail triangles
    s.append(poly([(98, 318), (276, 318), (187, 399), (276, 480), (98, 480), (187, 399)], fill="white", sw=3.4))
    s.append(oval(187, 399, 22, 22, fill="white", sw=2.6))
    # Panel (1,1): Bold Pandanus floral rosette
    flower_blossom(s, 413, 399, 64, count=6, r_center=20, sw=3.2)
    # Panel (2,0): Concentric diamond lozenges
    s.append(poly([(187, 526), (274, 609), (187, 692), (100, 609)], fill="white", sw=3.4))
    s.append(poly([(187, 558), (240, 609), (187, 660), (134, 609)], fill="white", sw=2.6))
    # Panel (2,1): Bold sun-burst cross & cowrie dots
    s.append(oval(413, 609, 72, 72, fill="white", sw=3.4))
    for i in range(8):
        p0 = pt(413, 609, 24, i * 45)
        p1 = pt(413, 609, 72, i * 45)
        s.append(line(p0[0], p0[1], p1[0], p1[1], sw=2.8))
    s.append(oval(413, 609, 24, 24, fill="white", sw=2.8))
    return s


def draw_69_balinese_temple_parasol():
    """Balinese Temple Stone Parasol — 3-tiered fringed ceremonial Tedung umbrella."""
    s = []
    page_frame(s, style=1)
    # Carved Balinese stone temple plinth base
    s.append(poly([(164, 718), (436, 718), (404, 666), (196, 666)], fill="white", sw=4.0))
    s.append(rrect(218, 636, 164, 34, 8, fill="white", sw=3.6))
    # Tall vertical gilded wooden Tedung pole
    s.append(rrect(288, 126, 24, 514, 6, fill="white", sw=3.8))
    # Ornate lotus-bud golden spire finial at very top
    s.append(smooth_poly([(300, 68), (274, 114), (300, 144), (326, 114)], fill="white", sw=3.4))
    # THREE TIERED BALINESE CEREMONIAL TEDUNG UMBRELLA CANOPIES! (small top, medium mid, wide bottom!)
    tiers = [
        (174, 108, 48),   # Top tier
        (294, 164, 64),   # Middle tier
        (444, 224, 78),   # Grand bottom tier
    ]
    for y_base, half_w, h in tiers:
        # Domed tiered umbrella roof
        s.append(smooth_poly([
            (300 - half_w, y_base), (300 - half_w * 0.65, y_base - h * 0.72),
            (300, y_base - h), (300 + half_w * 0.65, y_base - h * 0.72),
            (300 + half_w, y_base)
        ], fill="white", sw=4.2))
        # Hanging decorative gilded fringe valance border below each canopy!
        s.append(rrect(300 - half_w, y_base, half_w * 2, 34, 6, fill="white", sw=3.4))
        steps = max(4, int(half_w / 24))
        for i in range(steps):
            fx = (300 - half_w) + (i + 0.5) * (half_w * 2 / steps)
            s.append(oval(fx, y_base + 17, 10, 10, fill="white", sw=2.2))
            s.append(line(fx, y_base + 34, fx, y_base + 54, sw=2.4))
    # Tropical Frangipani blossoms framing temple plinth
    flower_blossom(s, 118, 654, 34, count=5, r_center=10, sw=2.8)
    flower_blossom(s, 482, 654, 34, count=5, r_center=10, sw=2.8)
    return s


def draw_70_tahitian_shell_crown():
    """Tahitian Mother-of-Pearl Shell Crown — Polynesian dance headdress with shells & plumes."""
    s = []
    page_frame(s, style=2)
    # Spectacular fan of tall island dance plumes radiating above headband!
    for i in range(9):
        ang = -56 + i * 14
        p0 = pt(300, 424, 96, ang - 90)
        p1 = pt(300, 424, 214, ang - 90 - 6)
        p2 = pt(300, 424, 282, ang - 90)
        p3 = pt(300, 424, 214, ang - 90 + 6)
        s.append(smooth_poly([p0, p1, p2, p3], fill="white", sw=3.4))
        pm = pt(300, 424, 254, ang - 90)
        s.append(line(p0[0], p0[1], pm[0], pm[1], sw=2.0))
    # Broad curved woven pandanus & mother-of-pearl crown headband!
    s.append(smooth_poly([
        (92, 434), (196, 376), (404, 376), (508, 434),
        (494, 526), (396, 486), (204, 486), (106, 526)
    ], fill="white", sw=4.6))
    # Row of lustrous carved oval cowrie shells & scalloped pearl disks across brow band!
    for sx, sy in ((152, 462), (218, 434), (300, 424), (382, 434), (448, 462)):
        s.append(oval(sx, sy, 24, 30, fill="white", sw=3.2))
        s.append(line(sx, sy - 20, sx, sy + 20, sw=2.2))
    # Grand central shimmering scallop shell centerpiece crest!
    s.append(oval(300, 344, 54, 46, fill="white", sw=4.0))
    for i in range(5):
        ang = -50 + i * 25
        p1 = pt(300, 384, 72, ang - 90)
        s.append(line(300, 384, p1[0], p1[1], sw=2.4))
    # Dangling raffia ear-tassels & shell strands hanging left & right!
    for sign in (-1, 1):
        for off in (0, 26):
            tx = 300 + sign * (174 + off)
            s.append(line(tx, 504, tx, 666, sw=3.0))
            for by in (548, 596, 644):
                s.append(oval(tx, by, 10, 12, fill="white", sw=2.4))
    # Tropical hibiscus flowers crowning temples
    flower_blossom(s, 114, 424, 32, count=5, r_center=9, sw=2.8)
    flower_blossom(s, 486, 424, 32, count=5, r_center=9, sw=2.8)
    return s


# === GLOBAL MUSICAL INSTRUMENTS (71–75 in Part 2A) ===

def draw_71_indian_sitar():
    """Indian Sitar & Lotus Strings — tall gourd-resonator sitar with tuning pegs & lotus."""
    s = []
    page_frame(s, style=1)
    # Upper secondary pumpkin gourd resonator (Tumba) near top of neck!
    s.append(oval(224, 212, 54, 54, fill="white", sw=3.8))
    s.append(oval(224, 212, 34, 34, fill="white", sw=2.4))
    # Tall carved teakwood Sitar fretboard neck rising upright!
    s.append(poly([(272, 92), (328, 92), (344, 466), (256, 466)], fill="white", sw=4.2))
    # Graceful curved peacock-head top scroll finial
    s.append(smooth_poly([(270, 96), (288, 62), (336, 74), (328, 106)], fill="white", sw=3.6))
    # Iconic long wooden tuning pegs jutting symmetrically from sides of neck!
    for py in (144, 198, 256, 314, 372):
        s.append(line(208, py, 268, py + 10, sw=3.4))
        s.append(oval(200, py, 11, 11, fill="white", sw=2.8))
        s.append(line(332, py + 10, 392, py, sw=3.4))
        s.append(oval(400, py, 11, 11, fill="white", sw=2.8))
    # Curved arched brass frets along fingerboard
    for fy in range(154, 444, 34):
        s.extend(open_curve([(266, fy), (300, fy + 8), (334, fy)], sw=2.4))
    # Grand round seasoned pumpkin gourd soundbox (Kaddu) at bottom!
    s.append(oval(300, 588, 146, 134, fill="white", sw=4.6))
    # Decorative carved ivory floral inlay & lotus medallion across gourd!
    s.append(oval(300, 588, 114, 102, fill="white", sw=2.6))
    flower_blossom(s, 300, 626, 36, count=8, r_center=11, sw=2.6)
    # Bone bridge (Jawari) & 5 shimmering sitar strings
    s.append(rrect(256, 526, 88, 24, 6, fill="white", sw=3.4))
    for i in range(5):
        sx = 282 + i * 9
        s.append(line(sx, 114, sx, 526, sw=1.8))
    return s


def draw_72_andean_panpipe_zampona():
    """Andean Bamboo Panpipe Zampona — double-row graduated reed panpipes with woven sash."""
    s = []
    page_frame(s, style=3)
    # Radiant Andean sun & mountain zigzag peeking in upper-right corner!
    s.append(oval(456, 144, 44, 44, fill="white", sw=3.4))
    for i in range(8):
        p0 = pt(456, 144, 52, i * 45)
        p1 = pt(456, 144, 70, i * 45)
        s.append(line(p0[0], p0[1], p1[0], p1[1], sw=2.8))
    # 9 Graduated upright bamboo Zampona reed pipes (tallest on left, stepping down gracefully to right!)
    n_pipes = 9
    for i in range(n_pipes):
        px = 104 + i * 48
        pipe_h = 548 - i * 42
        y_top = 136
        s.append(rrect(px - 20, y_top, 40, pipe_h, 12, fill="white", sw=4.0))
        # Open dark-rimmed bamboo mouthpiece oval at top
        s.append(oval(px, y_top + 10, 16, 8, fill="white", sw=2.6))
        # Natural bamboo node joint bands
        if pipe_h > 280:
            s.append(line(px - 20, y_top + 220, px + 20, y_top + 220, sw=2.6))
        if pipe_h > 420:
            s.append(line(px - 20, y_top + 380, px + 20, y_top + 380, sw=2.6))
    # Twin horizontal woven Peruvian rainbow textile lashing straps binding all pipes!
    for by in (218, 314):
        s.append(rrect(76, by, 448, 48, 12, fill="white", sw=4.0))
        for dx in range(114, 500, 46):
            s.append(poly([(dx - 16, by + 24), (dx, by + 8), (dx + 16, by + 24), (dx, by + 40)], fill="white", sw=2.4))
    # Flowing braided wool neck-cord & colorful Andean pompoms dangling below right side!
    s.extend(open_curve([(84, 242), (76, 514), (242, 694), (476, 586), (514, 242)], sw=3.6))
    for px, py in ((444, 544), (476, 586), (502, 548)):
        s.append(oval(px, py, 16, 16, fill="white", sw=3.0))
    return s


def draw_73_japanese_shamisen():
    """Japanese Shamisen & Plectrum — square-bodied three-string lute & fan-shaped Bachi pick."""
    s = []
    page_frame(s, style=2)
    # Iconic long curved Shamisen headstock & 3 oversized wooden tuning pegs (Itomaki)
    s.append(smooth_poly([(268, 72), (332, 72), (324, 168), (276, 168)], fill="white", sw=4.0))
    for py, sign in ((98, -1), (126, 1), (150, -1)):
        s.append(poly([
            (300 + sign * 24, py - 8), (300 + sign * 96, py - 14),
            (300 + sign * 96, py + 14), (300 + sign * 24, py + 8)
        ], fill="white", sw=3.4))
    # Slender upright Japanese fretless Shamisen neck (Sao)
    s.append(rrect(280, 168, 40, 298, 6, fill="white", sw=4.0))
    # Iconic square rounded-corner drum resonator box (Dou)!
    s.append(rrect(164, 466, 272, 236, 28, fill="white", sw=4.6))
    # Decorative crescent leather pick-guard patch (Bachikawa) & silk cords
    s.append(smooth_poly([(188, 524), (300, 488), (412, 524), (412, 628), (188, 628)], fill="white", sw=2.8))
    # Wooden bridge (Koma) & 3 taut silk strings
    s.append(rrect(256, 616, 88, 22, 6, fill="white", sw=3.4))
    for sx in (288, 300, 312):
        s.append(line(sx, 168, sx, 686, sw=2.2))
    # Iconic wide fan-shaped ivory Bachi plectrum resting diagonally on right!
    s.append(poly([(386, 296), (518, 256), (484, 412), (434, 424)], fill="white", sw=4.0))
    s.append(line(434, 344, 476, 332, sw=2.4))
    # Delicate drifting sakura blossoms balancing left side
    flower_blossom(s, 134, 286, 32, count=5, r_center=10, sw=2.8)
    flower_blossom(s, 118, 386, 24, count=5, r_center=7, sw=2.6)
    return s


def draw_74_spanish_classical_guitar():
    """Spanish Acoustic Classical Guitar — rosette-inlaid flamenco guitar with notes."""
    s = []
    page_frame(s, style=1)
    # Floating joyful musical notes around neck
    for nx, ny in ((116, 174), (476, 152)):
        s.append(oval(nx, ny + 34, 16, 12, fill="white", sw=3.0))
        s.append(line(nx + 14, ny + 32, nx + 14, ny - 18, sw=3.2))
        s.append(poly([(nx + 14, ny - 18), (nx + 42, ny - 8), (nx + 42, ny + 10), (nx + 14, ny)], fill="white", sw=2.6))
    # Slotted classical Spanish guitar headstock & 6 tuning keys
    s.append(rrect(252, 72, 96, 106, 12, fill="white", sw=4.0))
    for py in (96, 126, 156):
        s.append(oval(232, py, 10, 10, fill="white", sw=2.8))
        s.append(oval(368, py, 10, 10, fill="white", sw=2.8))
    # Broad classical cedar fretboard neck
    s.append(poly([(272, 178), (328, 178), (338, 366), (262, 366)], fill="white", sw=4.0))
    for fy in (208, 238, 268, 298, 328):
        s.append(line(268, fy, 332, fy, sw=2.2))
    # Grand shapely hourglass classical acoustic guitar body!
    s.append(smooth_poly([
        (262, 344), (338, 344), (434, 376), (448, 456), (392, 514),
        (468, 578), (474, 676), (396, 734), (204, 734), (126, 676),
        (132, 578), (208, 514), (152, 456), (166, 376)
    ], fill="white", sw=4.6))
    # Ornate mosaic wooden rosette around round soundhole!
    s.append(oval(300, 476, 66, 66, fill="white", sw=3.6))
    s.append(oval(300, 476, 48, 48, fill="white", sw=3.2))
    for i in range(12):
        px, py = pt(300, 476, 57, i * 30)
        s.append(oval(px, py, 6, 6, fill="white", sw=1.8))
    # Rectangular rosewood bridge & 6 nylon strings
    s.append(rrect(218, 616, 164, 34, 8, fill="white", sw=3.8))
    for i in range(6):
        sx = 278 + i * 8.8
        s.append(line(sx, 178, sx, 616, sw=1.8))
    return s


def draw_75_russian_balalaika():
    """Russian Triangular Balalaika — iconic wide triangular folk lute with folk berries."""
    s = []
    page_frame(s, style=3)
    # Tapered headstock with 3 tuning pegs
    s.append(poly([(264, 74), (336, 74), (324, 152), (276, 152)], fill="white", sw=4.0))
    for py in (96, 126):
        s.append(oval(246, py, 10, 10, fill="white", sw=2.8))
    s.append(oval(354, 112, 10, 10, fill="white", sw=2.8))
    # Slender upright fretted neck
    s.append(rrect(278, 152, 44, 206, 6, fill="white", sw=4.0))
    for fy in (188, 224, 260, 296, 332):
        s.append(line(278, fy, 322, fy, sw=2.2))
    # ICONIC GIANT EQUILATERAL TRIANGULAR BALALAIKA BODY!!
    s.append(poly([(300, 314), (522, 686), (78, 686)], fill="white", sw=4.8))
    s.append(poly([(300, 354), (484, 662), (116, 662)], fill="white", sw=2.8))
    # Triangular folk pickguard & round soundhole!
    s.append(oval(300, 526, 44, 44, fill="white", sw=3.6))
    s.append(oval(300, 526, 28, 28, fill="white", sw=2.4))
    # Floating wooden bridge & 3 crisp Balalaika strings
    s.append(rrect(246, 614, 108, 22, 6, fill="white", sw=3.4))
    for sx in (286, 300, 314):
        s.append(line(sx, 152, sx, 662, sw=2.2))
    # Khokhloma folk berries & curled leaves adorning lower triangle corners!
    for sign in (-1, 1):
        cx = 300 + sign * 112
        flower_blossom(s, cx, 618, 24, count=5, r_center=8, sw=2.4)
        s.append(rot_oval(300 + sign * 118, 224, 34, 16, sign * -28, fill="white", sw=2.8))
    return s


PART_2A_ITEMS = [
    # Middle Eastern & Mediterranean (51–60)
    ("Turkish Nazar Evil-Eye Talisman", "Middle Eastern & Mediterranean", draw_51_turkish_nazar_talisman),
    ("Arabian Brass Dallah Coffee Pot", "Middle Eastern & Mediterranean", draw_52_arabian_dallah_pot),
    ("Moroccan Clay Tagine Dish", "Middle Eastern & Mediterranean", draw_53_moroccan_tagine_dish),
    ("Persian Woven Flying Carpet", "Middle Eastern & Mediterranean", draw_54_persian_flying_carpet),
    ("Egyptian Papyrus Reed Felucca Boat", "Middle Eastern & Mediterranean", draw_55_egyptian_nile_felucca),
    ("Turkish Ceramic Tulip Iznik Vase", "Middle Eastern & Mediterranean", draw_56_turkish_iznik_vase),
    ("Arabian Desert Oud & Crescent", "Middle Eastern & Mediterranean", draw_57_arabian_oud_lute),
    ("Lebanese Cedar & Sun Mosaic", "Middle Eastern & Mediterranean", draw_58_lebanese_cedar_mosaic),
    ("Moroccan Pointed Babouche Slippers", "Middle Eastern & Mediterranean", draw_59_moroccan_babouche_slippers),
    ("Mediterranean Terracotta Olive Jug", "Middle Eastern & Mediterranean", draw_60_mediterranean_olive_jug),
    # Pacific & Island Cultures (61–70)
    ("Hawaiian Ukulele & Hibiscus", "Pacific & Island Cultures", draw_61_hawaiian_ukulele_hibiscus),
    ("Polynesian Outrigger Canoe", "Pacific & Island Cultures", draw_62_polynesian_outrigger_canoe),
    ("Easter Island Moai Stone Statue", "Pacific & Island Cultures", draw_63_easter_island_moai),
    ("Maori Carved Koru Fern Spiral", "Pacific & Island Cultures", draw_64_maori_koru_hook),
    ("Hawaiian Plumeria Flower Lei", "Pacific & Island Cultures", draw_65_hawaiian_plumeria_lei),
    ("Fijian Carved Wooden Kava Bowl", "Pacific & Island Cultures", draw_66_fijian_kava_bowl),
    ("Australian Painted Didgeridoo & Boomerang", "Pacific & Island Cultures", draw_67_australian_didgeridoo_boomerang),
    ("Samoan Tapa Bark-Cloth Banner", "Pacific & Island Cultures", draw_68_samoan_tapa_cloth),
    ("Balinese Temple Stone Parasol", "Pacific & Island Cultures", draw_69_balinese_temple_parasol),
    ("Tahitian Mother-of-Pearl Shell Crown", "Pacific & Island Cultures", draw_70_tahitian_shell_crown),
    # Global Musical Instruments (71–75)
    ("Indian Sitar & Lotus Strings", "Global Musical Instruments", draw_71_indian_sitar),
    ("Andean Bamboo Panpipe Zampona", "Global Musical Instruments", draw_72_andean_panpipe_zampona),
    ("Japanese Shamisen & Plectrum", "Global Musical Instruments", draw_73_japanese_shamisen),
    ("Spanish Acoustic Classical Guitar", "Global Musical Instruments", draw_74_spanish_classical_guitar),
    ("Russian Triangular Balalaika", "Global Musical Instruments", draw_75_russian_balalaika),
]
