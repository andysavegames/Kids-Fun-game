#!/usr/bin/env python3
"""
Medium Bundle 12: Wild Habitats & Wildlife Scenes — Part 2B (Drawings 76-100)
Biomes:
  76-80:  Australian Outback (second 5)
  81-90:  Bamboo Highlands
  91-100: Coastal Cliffs

Every drawing pairs a genuinely hand-crafted species with layered biome scenery,
bold flood-fill coloring regions, and strict frame bounds inside x=36..564, y=36..764.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
    crescent_moon_poly,
    line,
    open_curve,
    oval,
    poly,
    reg_poly,
    ribbon,
    rot_oval,
    rrect,
    smooth_poly,
    star_pts,
)
from bundle12_part1a import (
    _clamp_pt,
    _eye,
    _grass_tuft,
    _leaf,
    _pine_tree,
    arc,
    cloud_puff,
    page_frame,
)


def _bamboo_stalk(s, cx, bot_y, top_y, w=24, segments=5, sw=2.8):
    """Segmented Asian highland bamboo stalk with distinct nodal rings and sprouting lance leaves."""
    seg_h = (bot_y - top_y) / float(segments)
    for k in range(segments):
        y1 = bot_y - (k + 1) * seg_h
        s.append(rrect(cx - w * 0.5, y1, w, seg_h - 3, 4, fill="white", sw=sw))
        if k > 0 and k < segments:
            side = -1 if k % 2 == 0 else 1
            _leaf(s, cx + side * (w * 0.5 + 24), y1 + 8, 28, 8, side * 26 - 18, sw=2.0, vein=False)
            _leaf(s, cx + side * (w * 0.5 + 18), y1 - 8, 24, 7, side * 42 - 36, sw=2.0, vein=False)


def _lighthouse(s, cx, base_y, h=220, w=58, sw=2.8):
    """Striped coastal cliff lighthouse with lantern glass gallery and light beams."""
    top_y = base_y - h
    s.append(poly([
        (cx - w * 0.5, base_y), (cx - w * 0.34, top_y + 44),
        (cx + w * 0.34, top_y + 44), (cx + w * 0.5, base_y),
    ], fill="white", sw=sw))
    # Horizontal coastal lighthouse bands
    for frac in (0.35, 0.62, 0.82):
        by = top_y + 44 + (base_y - top_y - 44) * frac
        bw = w * (0.34 + 0.16 * frac)
        s.append(line(cx - bw, by, cx + bw, by, sw=2.2))
    # Lantern gallery deck & domed roof
    s.append(rrect(cx - w * 0.42, top_y + 34, w * 0.84, 12, 3, fill="white", sw=sw))
    s.append(rrect(cx - w * 0.28, top_y + 10, w * 0.56, 26, 4, fill="white", sw=sw))
    s.append(poly([(cx - w * 0.34, top_y + 10), (cx, top_y - 16), (cx + w * 0.34, top_y + 10)], fill="white", sw=sw))


# ===========================================================================
# BIOME 8: AUSTRALIAN OUTBACK (76 - 80, Part 2B)
# ===========================================================================

def draw_76_outback_emu_on_spinifex_plains():
    """Shaggy drooping-feathered Australian emu standing proudly amid spiky spinifex tussocks and windmill."""
    s = page_frame("double")
    # Classic Australian Outback windmill water pump in far background left!
    s.append(poly([(96, 566), (118, 294), (132, 294), (154, 566)], fill="white", sw=2.8))
    s.append(line(106, 444, 144, 444, sw=2.0))
    s.append(oval(125, 286, 44, 44, fill="white", sw=2.6))
    for a in range(0, 360, 45):
        r = math.radians(a)
        s.append(line(125, 286, 125 + math.cos(r) * 44, 286 + math.sin(r) * 44, sw=1.8))
    s.append(poly([(50, 566), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Spiky dome-shaped Outback spinifex grass tussocks across plains
    for sx, sy in ((118, 676), (476, 668)):
        for a in range(-170, -5, 20):
            r = math.radians(a)
            s.append(line(sx, sy, sx + math.cos(r) * 52, sy + math.sin(r) * 52, sw=2.2))
    # Tall powerful three-toed emu running legs
    s.append(ribbon([(284, 496), (266, 586), (244, 676)], [20, 14, 11], fill="white", sw=3.4))
    s.append(ribbon([(334, 496), (366, 586), (398, 668)], [20, 14, 11], fill="white", sw=3.4))
    for fx, fy in ((244, 676), (398, 668)):
        s.append(poly([(fx - 26, fy + 6), (fx, fy - 10), (fx + 32, fy + 6)], fill="white", sw=2.8))
    # Shaggy drooping hay-stack emu feather body (iconic shaggy cape silhouette — distinct from ostrich!)
    emu_body = [
        (204, 404), (274, 344), (366, 356), (406, 444), (376, 502),
        (338, 476), (304, 512), (266, 478), (226, 514), (192, 474),
    ]
    s.append(poly(emu_body, fill="white", sw=4.0))
    for wx in (236, 286, 336):
        s.extend(open_curve([(wx, 376), (wx - 8, 434), (wx + 6, 486)], sw=2.0))
    # Upright shaggy emu neck & curious alert small head facing LEFT!
    s.append(ribbon([(356, 366), (366, 266), (356, 186)], [30, 22, 18], fill="white", sw=3.8))
    hx, hy = 348, 174
    s.append(oval(hx, hy, 34, 28, fill="white", sw=3.8))
    # Fluffy punk hair crown on emu forehead
    s.append(poly([(hx - 14, hy - 26), (hx + 4, hy - 54), (hx + 16, hy - 34), (hx + 32, hy - 48), (hx + 28, hy - 20)], fill="white", sw=2.6))
    s.append(poly([(hx - 28, hy - 8), (hx - 82, hy + 4), (hx - 28, hy + 16)], fill="white", sw=3.4))
    _eye(s, hx - 8, hy - 4, r=7.5)
    return s


def draw_77_tasmanian_devil_at_rocky_den():
    """Plucky fierce-grinning Tasmanian devil with white chest chevron guarding its rocky Outback cave den."""
    s = page_frame("corners")
    # Arched rocky Tasmanian cave den opening in background right!
    s.append(poly([(164, 548), (222, 232), (356, 174), (506, 244), (550, 548)], fill="white", sw=3.6))
    s.append(oval(366, 434, 114, 152, fill="white", sw=3.4))
    s.append(poly([(50, 548), (550, 548), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Thick tapering Tasmanian devil tail sweeping right
    s.append(ribbon([(386, 514), (466, 526), (512, 486)], [24, 18, 10], fill="white", sw=3.4))
    # Low sturdy stocky marsupial carnivore body & four planted legs
    for lx in (176, 224, 318, 366):
        s.append(rrect(lx, 514, 34, 96, 10, fill="white", sw=3.4))
    s.append(rot_oval(286, 488, 122, 72, 4, fill="white", sw=4.0))
    # Signature white V-shaped chest crescent band across Tasmanian devil's chest!
    s.append(poly([(186, 466), (226, 502), (266, 466), (226, 528)], fill="white", sw=2.8))
    # Oversized boxy powerful Tasmanian devil head facing LEFT with wide toothy grin & big rounded ears!
    hx, hy = 166, 434
    s.append(oval(hx - 24, hy - 58, 22, 24, fill="white", sw=3.4))
    s.append(oval(hx + 34, hy - 56, 22, 24, fill="white", sw=3.4))
    s.append(oval(hx, hy, 68, 56, fill="white", sw=4.0))
    # Wide open snarling/grinning jaws showing sharp little carnivorous fangs!
    s.append(poly([(hx - 54, hy + 4), (hx - 98, hy + 18), (hx - 54, hy + 46)], fill="white", sw=3.4))
    s.append(poly([(hx - 62, hy + 10), (hx - 58, hy + 24), (hx - 52, hy + 12)], fill="white", sw=2.2))
    s.append(poly([(hx - 78, hy + 14), (hx - 74, hy + 28), (hx - 68, hy + 16)], fill="white", sw=2.2))
    _eye(s, hx - 20, hy - 14, r=8)
    _eye(s, hx + 22, hy - 14, r=8)
    # Outback rocks & ferns framing den entrance
    s.append(oval(104, 668, 52, 26, fill="white", sw=3.0))
    for fx, fy, ang in ((446, 686, 32), (496, 668, 54)):
        _leaf(s, fx, fy, 52, 18, ang, sw=2.4)
    return s


def draw_78_frilled_neck_lizard_on_red_earth():
    """Dramatic Australian frilled-neck lizard standing upright with its giant scalloped pleated umbrella collar flared wide!"""
    s = page_frame("double")
    # Blazing Outback desert sun & flat red-earth canyon mesa horizon
    s.append(oval(446, 152, 54, 54, fill="white", sw=3.0))
    s.append(poly([(50, 566), (222, 544), (404, 558), (550, 540), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Long whipping lizard tail curling behind on left
    s.append(ribbon([(254, 578), (156, 624), (74, 578), (104, 514)], [26, 18, 12, 7], fill="white", sw=3.4))
    # Upright sprinting hind legs & splayed front clawed arms!
    s.append(ribbon([(264, 566), (212, 624), (176, 676)], [24, 18, 12], fill="white", sw=3.4))
    s.append(ribbon([(336, 566), (388, 624), (424, 676)], [24, 18, 12], fill="white", sw=3.4))
    s.append(ribbon([(256, 466), (186, 486), (156, 536)], [18, 14, 10], fill="white", sw=3.2))
    s.append(ribbon([(344, 466), (414, 486), (444, 536)], [18, 14, 10], fill="white", sw=3.2))
    # Upright slender lizard torso
    s.append(oval(300, 504, 54, 96, fill="white", sw=4.0))
    # ICONIC GIGANTIC SCALLOPED UMBRELLA NECK FRILL FLARED WIDE LIKE A ROYAL COLLAR!
    fx, fy = 300, 316
    frill_pts = []
    for k in range(28):
        ang = k * (2 * math.pi / 28)
        rad = 166 if k % 2 == 0 else 138
        frill_pts.append(_clamp_pt(fx + math.cos(ang) * rad, fy + math.sin(ang) * (rad * 0.88)))
    s.append(poly(frill_pts, fill="white", sw=4.0))
    # Radiating pleated accordion ribs across the entire flared neck frill (incredible to color!)
    for k in range(0, 28, 2):
        ang = k * (2 * math.pi / 28)
        s.append(line(fx + math.cos(ang) * 58, fy + math.sin(ang) * 52, fx + math.cos(ang) * 158, fy + math.sin(ang) * 140, sw=2.2))
    # Fierce cute triangular lizard head centered right in middle of the giant frill!
    head = [(fx - 54, fy - 42), (fx, fy - 68), (fx + 54, fy - 42), (fx + 44, fy + 38), (fx, fy + 66), (fx - 44, fy + 38)]
    s.append(poly(head, fill="white", sw=4.0))
    _eye(s, fx - 26, fy - 18, r=10)
    _eye(s, fx + 26, fy - 18, r=10)
    # Wide dramatic open warning mouth showing tiny tongue!
    s.append(oval(fx, fy + 32, 34, 24, fill="white", sw=3.2))
    s.append(oval(fx, fy + 40, 18, 12, fill="white", sw=2.4))
    return s


def draw_79_spiky_echidna_on_outback_anthill():
    """Spiny Australian echidna with a long slender tube snout probing a domed Outback anthill."""
    s = page_frame("double")
    # Outback sun, clouds & red-earth floor
    cloud_puff(s, 174, 152, 134, 48, sw=2.4)
    s.append(poly([(50, 566), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Sculpted domed Outback anthill on RIGHT with tiny marching ants!
    anthill = [(366, 624), (398, 412), (456, 266), (506, 376), (538, 624)]
    s.append(poly(anthill, fill="white", sw=3.8))
    s.append(oval(446, 514, 16, 22, fill="white", sw=2.6))
    # Cute little ant icons marching along anthill side
    for ax, ay in ((436, 444), (466, 396), (484, 474)):
        s.append(oval(ax, ay, 6, 5, fill="white", sw=1.8))
        s.append(oval(ax + 10, ay + 2, 5, 4, fill="white", sw=1.8))
    # Four sturdy digging echidna feet with broad shovel claws
    for lx in (114, 168, 244, 294):
        s.append(rrect(lx, 566, 34, 62, 10, fill="white", sw=3.4))
    # Huge domed spiny echidna quill shield (long thick dramatic spines radiating upward!)
    ex, ey = 216, 514
    ech_pts = []
    for k in range(21):
        ang = math.radians(176 + k * (196 / 20.0))
        rad = 152 if k % 2 == 0 else 104
        ech_pts.append(_clamp_pt(ex + math.cos(ang) * rad, ey + math.sin(ang) * (rad * 0.92)))
    ech_pts.extend([(ex + 114, ey + 68), (ex - 122, ey + 68)])
    s.append(poly(ech_pts, fill="white", sw=3.8))
    # Distinct inner long echidna needle spikes
    for ang in (-145, -115, -85, -55):
        r = math.radians(ang)
        s.append(line(ex + math.cos(r) * 44, ey + math.sin(r) * 40, ex + math.cos(r) * 102, ey + math.sin(r) * 92, sw=2.4))
    # UNMISTAKABLE LONG SLENDER TUBE-SHAPED ECHIDNA BEAK SNOUT reaching straight into the anthill!
    s.append(poly([(294, 486), (344, 504), (424, 518), (422, 536), (336, 558), (284, 558)], fill="white", sw=3.8))
    # Long curling sticky ant-catching tongue peeking out tip of snout!
    s.extend(open_curve([(422, 526), (452, 534), (464, 514)], sw=2.8))
    _eye(s, 318, 514, r=7)
    for gx in (96, 266, 486):
        _grass_tuft(s, gx, 696, h=30)
    return s


def draw_80_sugar_glider_soaring_at_gumtree():
    """Big-eyed nocturnal Australian sugar glider soaring with full square gliding membrane spread between moonlit gumtrees."""
    s = page_frame("medallion")
    # Glowing nocturnal Outback crescent moon & twinkling stars!
    s.append(crescent_moon_poly(424, 178, 42, sw=3.0))
    for sx, sy, sr in ((152, 168, 14), (274, 126, 12), (476, 276, 12), (124, 294, 12)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 4), fill="white", sw=2.0))
    # Two flanking Outback eucalyptus gumtree trunks on far left & far right edges
    s.append(rrect(68, 224, 42, 444, 8, fill="white", sw=3.2))
    s.append(rrect(490, 224, 42, 444, 8, fill="white", sw=3.2))
    for lx, ly, ang in ((134, 246, 28), (466, 246, -28), (134, 594, 24), (466, 594, -24)):
        _leaf(s, lx, ly, 46, 16, ang, sw=2.2)
    # Long fluffy prehensile sugar-glider rudder tail streaming straight down!
    s.append(ribbon([(300, 488), (286, 578), (318, 668)], [24, 26, 20], fill="white", sw=3.6))
    # ICONIC FULL SQUARE PARACHUTE GLIDING PATAGIUM MEMBRANE stretched between all 4 outstretched paws!
    cape = [
        (164, 296), (244, 336), (356, 336), (436, 296),
        (414, 412), (436, 514), (344, 496), (256, 496),
        (164, 514), (186, 412),
    ]
    s.append(poly(cape, fill="white", sw=4.0))
    # Four tiny outstretched climbing paws at the 4 corners of the gliding cape!
    for px, py in ((156, 292), (444, 292), (156, 518), (444, 518)):
        s.append(oval(px, py, 16, 14, fill="white", sw=3.0))
    # Central furry glider body & signature bold dark dorsal stripe running down spine!
    s.append(oval(300, 412, 54, 92, fill="white", sw=3.4))
    s.append(rrect(290, 326, 20, 168, 8, fill="white", sw=2.4))
    # Adorable round nocturnal sugar glider head with HUGE round sparkling night-vision eyes!
    hx, hy = 300, 296
    s.append(rot_oval(hx - 48, hy - 36, 22, 32, -28, fill="white", sw=3.4))
    s.append(rot_oval(hx + 48, hy - 36, 22, 32, 28, fill="white", sw=3.4))
    s.append(oval(hx, hy, 56, 48, fill="white", sw=4.0))
    # Iconic dark forehead stripe meeting nose
    s.append(line(hx, hy - 46, hx, hy + 12, sw=3.4))
    # HUGE nocturnal eyes!
    s.append(oval(hx - 24, hy - 4, 16, 18, fill="white", sw=3.2))
    s.append(oval(hx + 24, hy - 4, 16, 18, fill="white", sw=3.2))
    s.append(oval(hx - 20, hy - 8, 6, 6, fill="white", sw=2.2))
    s.append(oval(hx + 28, hy - 8, 6, 6, fill="white", sw=2.2))
    s.append(oval(hx, hy + 18, 9, 7, fill="white", sw=2.6))
    return s


# ===========================================================================
# BIOME 9: BAMBOO HIGHLANDS (81 - 90)
# ===========================================================================

def draw_81_giant_panda_in_bamboo_grove():
    """Beloved giant panda sitting cheerfully in a misty bamboo grove munching a crisp leafy bamboo shoot."""
    s = page_frame("double")
    # Tall segmented highland bamboo stalks framing both sides!
    _bamboo_stalk(s, 88, 696, 86, w=26, segments=6)
    _bamboo_stalk(s, 134, 676, 114, w=20, segments=5)
    _bamboo_stalk(s, 466, 676, 114, w=20, segments=5)
    _bamboo_stalk(s, 512, 696, 86, w=26, segments=6)
    # Soft rolling highland meadow hill
    s.append(poly([(50, 624), (212, 594), (398, 608), (550, 624), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Plump seated giant panda torso with iconic dark shoulder-saddle band!
    s.append(oval(300, 488, 128, 134, fill="white", sw=4.2))
    # Shoulder saddle band crossing upper chest (fun black/white panda paint zone!)
    s.append(arc(300, 444, 124, 48, 18, 162, sw=3.2))
    # Seated chubby panda legs with cute paw pads facing viewer!
    for side in (-1, 1):
        s.append(rot_oval(300 + side * 86, 586, 54, 46, side * 18, fill="white", sw=3.8))
        s.append(oval(300 + side * 96, 592, 24, 18, fill="white", sw=2.4))
        for dx in (-14, 0, 14):
            s.append(oval(300 + side * 96 + dx, 566, 7, 7, fill="white", sw=2.0))
    # Panda arms holding a diagonal juicy bamboo snack right across its tummy!
    s.append(ribbon([(186, 486), (312, 412), (434, 344)], [20, 18, 16], fill="white", sw=3.4))
    _leaf(s, 446, 326, 32, 11, -36, sw=2.2)
    _leaf(s, 456, 356, 28, 10, 12, sw=2.2)
    s.append(rot_oval(236, 456, 46, 28, 28, fill="white", sw=3.6))
    s.append(rot_oval(356, 412, 46, 28, -28, fill="white", sw=3.6))
    # Iconic round giant panda head with black round ears & angled oval panda eye patches!
    hx, hy = 300, 294
    s.append(oval(hx - 68, hy - 68, 30, 30, fill="white", sw=3.8))
    s.append(oval(hx + 68, hy - 68, 30, 30, fill="white", sw=3.8))
    s.append(oval(hx, hy, 96, 82, fill="white", sw=4.2))
    # Signature angled panda eye patches!
    s.append(rot_oval(hx - 36, hy - 2, 28, 34, 24, fill="white", sw=3.2))
    s.append(rot_oval(hx + 36, hy - 2, 28, 34, -24, fill="white", sw=3.2))
    _eye(s, hx - 32, hy - 6, r=9)
    _eye(s, hx + 32, hy - 6, r=9)
    s.append(oval(hx, hy + 20, 18, 13, fill="white", sw=3.2))
    s.append(arc(hx - 14, hy + 34, 14, 12, 10, 165, sw=2.6))
    s.append(arc(hx + 14, hy + 34, 14, 12, 15, 170, sw=2.6))
    return s


def draw_82_bengal_tiger_among_banyan_roots():
    """Fierce striped royal Bengal tiger striding purposefully through giant arched banyan tree aerial roots."""
    s = page_frame("arch")
    # Towering arched sacred Banyan tree roots framing the entire highland jungle gateway!
    s.append(ribbon([(78, 144), (104, 386), (86, 654)], [24, 22, 26], fill="white", sw=3.6))
    s.append(ribbon([(522, 144), (496, 386), (514, 654)], [24, 22, 26], fill="white", sw=3.6))
    s.append(ribbon([(134, 118), (152, 296), (124, 496)], [18, 14, 16], fill="white", sw=2.8))
    s.append(ribbon([(466, 118), (448, 296), (476, 496)], [18, 14, 16], fill="white", sw=2.8))
    s.append(poly([(50, 586), (550, 586), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Ringed sweeping tiger tail curving up behind back
    s.append(ribbon([(174, 412), (108, 376), (116, 286), (168, 256)], [16, 14, 12, 10], fill="white", sw=3.4))
    # Powerful muscular striding Bengal tiger legs & big paws
    s.append(poly([(186, 466), (222, 466), (206, 616), (172, 616)], fill="white", sw=3.6))
    s.append(poly([(336, 466), (374, 466), (386, 616), (350, 616)], fill="white", sw=3.6))
    s.append(rot_oval(276, 424, 118, 66, -4, fill="white", sw=4.0))
    s.append(poly([(154, 476), (192, 476), (176, 636), (138, 636)], fill="white", sw=3.8))
    s.append(poly([(308, 476), (346, 476), (346, 636), (308, 636)], fill="white", sw=3.8))
    # Bold tapered flame-like Bengal tiger stripes across torso!
    for sx in (198, 232, 266, 300, 332):
        s.append(poly([(sx - 8, 364), (sx + 8, 364), (sx, 456)], fill="white", sw=2.4))
    # Regal broad whiskered Bengal tiger head facing viewer-right with iconic forehead stripes & ruff cheeks!
    hx, hy = 398, 356
    s.append(oval(hx - 36, hy - 54, 18, 18, fill="white", sw=3.4))
    s.append(oval(hx + 36, hy - 54, 18, 18, fill="white", sw=3.4))
    # Scalloped cheek fur ruff framing face
    s.append(poly([
        (hx - 68, hy - 8), (hx - 54, hy - 48), (hx, hy - 62), (hx + 54, hy - 48), (hx + 68, hy - 8),
        (hx + 76, hy + 22), (hx + 44, hy + 56), (hx, hy + 64), (hx - 44, hy + 56), (hx - 76, hy + 22),
    ], fill="white", sw=4.0))
    # Royal "Wang" forehead tiger stripes!
    s.append(line(hx - 18, hy - 44, hx + 18, hy - 44, sw=2.6))
    s.append(line(hx - 24, hy - 32, hx + 24, hy - 32, sw=2.6))
    s.append(line(hx, hy - 52, hx, hy - 22, sw=2.6))
    _eye(s, hx - 22, hy - 6, r=8)
    _eye(s, hx + 22, hy - 6, r=8)
    s.append(poly([(hx - 14, hy + 14), (hx + 14, hy + 14), (hx, hy + 28)], fill="white", sw=2.8))
    s.append(oval(hx - 16, hy + 34, 18, 14, fill="white", sw=2.6))
    s.append(oval(hx + 16, hy + 34, 18, 14, fill="white", sw=2.6))
    return s


def draw_83_red_panda_on_mossy_bamboo_branch():
    """Adorable fluffy ringed-tail red panda lounging lazily belly-down along a mossy highland branch."""
    s = page_frame("scroll")
    # Bamboo stalks in soft mist behind branch
    _bamboo_stalk(s, 96, 624, 96, w=20, segments=5)
    _bamboo_stalk(s, 504, 624, 96, w=20, segments=5)
    # Thick mossy horizontal highland branch spanning across center-lower third
    s.append(ribbon([(50, 526), (266, 496), (434, 512), (550, 486)], [42, 38, 34, 30], fill="white", sw=4.2))
    # ENORMOUS LUXURIOUS RINGED RED PANDA TAIL dangling dramatically down-left below branch!
    s.append(ribbon([(186, 486), (124, 558), (144, 668), (224, 706)], [40, 46, 44, 32], fill="white", sw=4.0))
    for rx, ry, ang in ((148, 544, 38), (138, 608, -12), (168, 666, -48), (206, 694, -76)):
        r = math.radians(ang)
        s.append(line(rx - math.cos(r) * 34, ry - math.sin(r) * 34, rx + math.cos(r) * 34, ry + math.sin(r) * 34, sw=3.2))
    # Cozy lounging red panda torso draped flat on branch with dangling sleepy legs!
    s.append(rot_oval(294, 444, 126, 68, -4, fill="white", sw=4.0))
    # Dangling dark furry hind leg & foreleg hanging comfortably over branch edge!
    s.append(rot_oval(218, 534, 24, 58, 12, fill="white", sw=3.6))
    s.append(rot_oval(376, 534, 24, 58, -14, fill="white", sw=3.6))
    # Sweet fox-like round Red Panda face resting chin happily toward viewer-right!
    hx, hy = 412, 376
    s.append(poly([(hx - 54, hy - 28), (hx - 68, hy - 86), (hx - 16, hy - 48)], fill="white", sw=3.6))
    s.append(poly([(hx + 16, hy - 48), (hx + 68, hy - 86), (hx + 54, hy - 28)], fill="white", sw=3.6))
    s.append(oval(hx, hy, 74, 60, fill="white", sw=4.0))
    # Iconic white tear-track cheek markings & white eyebrows!
    s.append(oval(hx - 24, hy - 26, 12, 8, fill="white", sw=2.2))
    s.append(oval(hx + 24, hy - 26, 12, 8, fill="white", sw=2.2))
    s.append(rot_oval(hx - 38, hy + 16, 22, 16, -24, fill="white", sw=2.6))
    s.append(rot_oval(hx + 38, hy + 16, 22, 16, 24, fill="white", sw=2.6))
    s.append(oval(hx, hy + 24, 30, 22, fill="white", sw=2.8))
    s.append(oval(hx, hy + 16, 12, 9, fill="white", sw=2.8))
    _eye(s, hx - 24, hy - 4, r=8)
    _eye(s, hx + 24, hy - 4, r=8)
    # Lush hanging bamboo leaves above red panda
    for lx, ly, ang in ((196, 152, 34), (274, 134, 64), (356, 144, -56), (424, 166, -28)):
        _leaf(s, lx, ly, 48, 16, ang, sw=2.2)
    return s


def draw_84_royal_peacock_in_highland_garden():
    """Spectacular royal peacock displaying its enormous full-circle jeweled eyespot tail fan inside a highland garden."""
    s = page_frame("double")
    # Carved stone garden balustrade wall across lower fifth
    s.append(rrect(50, 646, 500, 98, 6, fill="white", sw=3.6))
    for bx in range(96, 520, 58):
        s.append(rrect(bx - 12, 668, 24, 58, 6, fill="white", sw=2.6))
    # MAGNIFICENT FULL-FAN RADIATING PEACOCK PLUME TRAIN FILLING THE ENTIRE UPPER ARCH!
    cx, cy = 300, 504
    # Outer scalloped golden plume train silhouette
    fan_pts = [(cx - 196, cy + 46)]
    for k in range(19):
        ang = math.radians(188 + k * (164 / 18.0))
        rad = 248 if k % 2 == 0 else 224
        fan_pts.append(_clamp_pt(cx + math.cos(ang) * rad, cy + math.sin(ang) * (rad * 1.38)))
    fan_pts.append((cx + 196, cy + 46))
    s.append(poly(fan_pts, fill="white", sw=4.0))
    # Two concentric rows of 11 + 7 JEWELED PEACOCK EYESPOT OCELLI (absolute dream to color!!)
    for k in range(11):
        ang = math.radians(196 + k * (148 / 10.0))
        ex = cx + math.cos(ang) * 198
        ey = cy + math.sin(ang) * 268
        s.append(line(cx, cy, ex, ey, sw=1.8))
        s.append(rot_oval(ex, ey, 28, 20, math.degrees(ang), fill="white", sw=2.6))
        s.append(rot_oval(ex, ey, 16, 12, math.degrees(ang), fill="white", sw=2.2))
        s.append(oval(ex, ey, 6, 6, fill="white", sw=2.0))
    for k in range(7):
        ang = math.radians(208 + k * (124 / 6.0))
        ex = cx + math.cos(ang) * 124
        ey = cy + math.sin(ang) * 168
        s.append(rot_oval(ex, ey, 22, 16, math.degrees(ang), fill="white", sw=2.4))
        s.append(oval(ex, ey, 9, 9, fill="white", sw=2.0))
    # Proud peacock legs planted atop the garden stone parapet
    s.append(line(276, 566, 266, 646, sw=3.6))
    s.append(line(324, 566, 334, 646, sw=3.6))
    # Regal teardrop peacock body & graceful slender upright neck
    s.append(oval(300, 514, 58, 76, fill="white", sw=4.0))
    s.append(ribbon([(300, 456), (294, 386), (304, 336)], [28, 22, 20], fill="white", sw=3.8))
    # Noble peacock head with royal 3-plume beaded crown crest!
    hx, hy = 306, 316
    for da in (-28, 0, 28):
        r = math.radians(-90 + da)
        tx, ty = hx + math.cos(r) * 44, hy - 18 + math.sin(r) * 44
        s.append(line(hx, hy - 18, tx, ty, sw=2.4))
        s.append(oval(tx, ty, 6.5, 6.5, fill="white", sw=2.2))
    s.append(oval(hx, hy, 28, 26, fill="white", sw=4.0))
    s.append(poly([(hx + 22, hy - 6), (hx + 58, hy + 4), (hx + 22, hy + 12)], fill="white", sw=3.2))
    _eye(s, hx + 6, hy - 4, r=6.5)
    return s


def draw_85_clouded_leopard_in_misty_hills():
    """Rare Himalayan clouded leopard with large cloud-shaped blotches climbing headfirst down a misty highland tree trunk."""
    s = page_frame("double")
    # Layered misty Chinese highland karst hills & drifting cloud ribbons in background!
    s.append(poly([(50, 444), (124, 244), (206, 444)], fill="white", sw=2.8))
    s.append(poly([(164, 496), (266, 294), (356, 496)], fill="white", sw=2.8))
    cloud_puff(s, 174, 466, 198, 62, sw=2.4)
    cloud_puff(s, 168, 646, 206, 68, sw=2.4)
    # Thick vertical highland tree trunk hugging the right third of the page!
    s.append(poly([(386, 66), (544, 66), (544, 738), (376, 738), (404, 412)], fill="white", sw=4.0))
    s.append(ribbon([(404, 266), (266, 198), (156, 212)], [28, 22, 14], fill="white", sw=3.4))
    for lx, ly, ang in ((144, 186, -24), (224, 166, 18), (308, 174, -14)):
        _leaf(s, lx, ly, 48, 18, ang, sw=2.2)
    # UNIQUE POSE: Clouded leopard climbing HEADFIRST DOWNWARD along the vertical tree trunk!
    # Long counterbalancing ringed tail streaming straight UP above back!
    s.append(ribbon([(366, 286), (344, 174), (376, 98)], [20, 18, 14], fill="white", sw=3.6))
    # Gripping hind & front paws hugging the bark vertically
    s.append(rot_oval(406, 336, 42, 24, 18, fill="white", sw=3.6))
    s.append(rot_oval(412, 486, 42, 24, -14, fill="white", sw=3.6))
    # Elongated lithe vertical climbing clouded-leopard torso with large cloud-shaped blotch panels!
    s.append(rot_oval(346, 404, 64, 126, 8, fill="white", sw=4.0))
    for bx, by in ((334, 344), (362, 396), (336, 452)):
        cloud_puff(s, bx, by, 44, 32, sw=2.4)
    # Curious lowered clouded leopard head looking out-left from trunk!
    hx, hy = 326, 548
    s.append(oval(hx - 32, hy - 38, 15, 15, fill="white", sw=3.2))
    s.append(oval(hx + 28, hy - 38, 15, 15, fill="white", sw=3.2))
    s.append(oval(hx, hy, 54, 48, fill="white", sw=4.0))
    s.append(oval(hx - 6, hy + 20, 24, 18, fill="white", sw=2.8))
    s.append(poly([(hx - 16, hy + 8), (hx + 4, hy + 8), (hx - 6, hy + 19)], fill="white", sw=2.6))
    _eye(s, hx - 20, hy - 6, r=7.5)
    _eye(s, hx + 16, hy - 6, r=7.5)
    return s


def draw_86_snow_monkey_at_mountain_hot_spring():
    """Blissful Japanese macaque snow monkey soaking shoulder-deep in a steaming rocky highland hot spring onsen."""
    s = page_frame("medallion")
    # Rising gentle curling steam wisps floating into winter mountain sky!
    for sx in (176, 300, 424):
        s.extend(open_curve([(sx, 366), (sx - 18, 294), (sx + 18, 224), (sx - 10, 154)], sw=2.4))
    # Snow-capped jagged hot-spring boulders encircling the warm onsen pool!
    for rx, ry, w, h in ((118, 466, 68, 48), (482, 466, 68, 48), (112, 594, 72, 44), (488, 594, 72, 44), (300, 668, 198, 44)):
        s.append(oval(rx, ry, w, h, fill="white", sw=3.4))
    # Steaming hot spring water oval
    s.append(oval(300, 566, 204, 98, fill="white", sw=3.4))
    # Fluffy snow-dusted macaque shoulders submerged comfortably in warm onsen bath!
    s.append(oval(300, 514, 118, 72, fill="white", sw=4.0))
    # Cozy macaque hands resting happily on a flat warm bath rock in front!
    s.append(oval(236, 566, 30, 18, fill="white", sw=3.2))
    s.append(oval(364, 566, 30, 18, fill="white", sw=3.2))
    # Iconic thick fluffy snow-monkey head mane framing a blissful rosy heart-shaped face!
    hx, hy = 300, 396
    cloud_puff(s, hx, hy - 6, 178, 156, sw=4.0)
    # Little round snow cap resting playfully atop the monkey's head!
    cloud_puff(s, hx, hy - 84, 96, 38, sw=3.0)
    # Smooth expressive rosy macaque face oval
    s.append(oval(hx, hy + 8, 56, 54, fill="white", sw=3.4))
    # Blissful closed relaxing eyes & contented zen smile!
    s.append(arc(hx - 20, hy - 2, 13, 8, 195, 345, sw=3.0))
    s.append(arc(hx + 20, hy - 2, 13, 8, 195, 345, sw=3.0))
    s.append(oval(hx - 6, hy + 16, 4, 3, fill="white", sw=2.0))
    s.append(oval(hx + 6, hy + 16, 4, 3, fill="white", sw=2.0))
    s.append(arc(hx, hy + 28, 22, 12, 15, 165, sw=2.6))
    # Floating wooden onsen bath ladle / lotus leaf on water
    for wy in (594, 626):
        s.extend(open_curve([(156, wy), (254, wy - 10), (356, wy + 10), (446, wy - 8)], sw=2.2))
    return s


def draw_87_asian_elephant_at_lotus_terrace():
    """Festive ceremonial Asian elephant with twin-domed forehead and lotus garland standing beside a terraced lotus pond."""
    s = page_frame("corners")
    # Highland carved stone terrace balustrade & misty pagoda silhouette in background!
    s.append(poly([(50, 566), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.4))
    # Distant misty pagoda perched on right hill
    px = 476
    s.append(rrect(px - 26, 326, 52, 68, 4, fill="white", sw=2.6))
    s.append(poly([(px - 44, 328), (px, 294), (px + 44, 328)], fill="white", sw=2.8))
    s.append(rrect(px - 18, 256, 36, 42, 4, fill="white", sw=2.6))
    s.append(poly([(px - 34, 258), (px, 224), (px + 34, 258)], fill="white", sw=2.8))
    # Asian Elephant facing LEFT (distinct orientation & smaller rounded ears + twin-domed forehead vs African Elephant!)
    # Sturdy pillar legs
    for lx in (212, 266, 336, 384):
        s.append(rrect(lx, 496, 48, 126, 14, fill="white", sw=3.6))
    # Arched convex Asian elephant back wearing an ornate embroidered lotus saddle cloth!
    s.append(oval(312, 434, 122, 96, fill="white", sw=4.0))
    s.append(poly([(236, 344), (386, 344), (376, 486), (246, 486)], fill="white", sw=3.2))
    # Lotus rosette medallion embroidered on saddle cloth
    for k in range(6):
        a = math.radians(k * 60)
        s.append(rot_oval(311 + math.cos(a) * 22, 412 + math.sin(a) * 22, 18, 10, k * 60, fill="white", sw=2.2))
    s.append(oval(311, 412, 10, 10, fill="white", sw=2.2))
    # Signature twin-domed Asian elephant head & smaller rounded ear facing LEFT!
    s.append(oval(188, 366, 62, 68, fill="white", sw=4.0))
    s.append(oval(172, 306, 28, 22, fill="white", sw=3.4))
    s.append(oval(206, 308, 26, 22, fill="white", sw=3.4))
    s.append(rot_oval(236, 386, 34, 52, 8, fill="white", sw=3.4))
    # Curving trunk gently holding a blooming sacred pink lotus flower!
    s.append(ribbon([(144, 396), (104, 474), (118, 548), (164, 534)], [30, 24, 18, 14], fill="white", sw=3.8))
    _eye(s, 174, 362, r=7.5)
    # Blooming lotus held in curled trunk tip + floating lotus pond at bottom!
    for lx, ly, lr in ((166, 496, 32), (166, 694, 40), (434, 694, 40)):
        for k in range(6):
            a = math.radians(k * 60 - 90)
            s.append(rot_oval(lx + math.cos(a) * lr * 0.52, ly + math.sin(a) * lr * 0.52, lr * 0.44, lr * 0.22, k * 60 - 90, fill="white", sw=2.4))
        s.append(oval(lx, ly, lr * 0.22, lr * 0.22, fill="white", sw=2.2))
    return s


def draw_88_red_crowned_crane_in_misty_pines():
    """Pair of graceful Japanese red-crowned cranes bowing and soaring beside twisted highland bonsai pines."""
    s = page_frame("arch")
    # Classic Japanese ink-painting rising red sun disc behind misty pine cliff!
    s.append(oval(300, 234, 114, 114, fill="white", sw=2.8))
    # Twisted cliffside highland pine branch jutting from top-left
    s.append(ribbon([(50, 244), (144, 212), (218, 224)], [24, 18, 12], fill="white", sw=3.4))
    cloud_puff(s, 134, 184, 138, 62, sw=3.0)
    # Misty mountain stream shoreline at bottom
    s.append(poly([(50, 624), (212, 594), (398, 608), (550, 586), (550, 744), (50, 744)], fill="white", sw=3.4))
    # Left standing graceful Red-Crowned Crane bowing gently toward its partner!
    s.append(line(196, 514, 186, 676, sw=3.8))
    s.append(line(226, 514, 236, 676, sw=3.8))
    s.append(rot_oval(206, 466, 78, 46, -16, fill="white", sw=4.0))
    # Black bustle tail plumage (signature Japanese Tancho crane feature!)
    cloud_puff(s, 134, 496, 68, 48, sw=3.2)
    s.append(ribbon([(254, 444), (288, 366), (266, 294)], [22, 18, 16], fill="white", sw=3.6))
    s.append(oval(276, 284, 26, 20, fill="white", sw=3.6))
    # Iconic crimson red crown patch cap!
    s.append(oval(274, 266, 14, 8, fill="white", sw=2.6))
    s.append(poly([(298, 278), (348, 286), (298, 294)], fill="white", sw=3.0))
    _eye(s, 282, 282, r=5.5)
    # Right Partner Crane landing gracefully with open arching wings!
    s.append(poly([(404, 412), (344, 306), (424, 276), (484, 356), (446, 434)], fill="white", sw=3.6))
    s.append(poly([(424, 424), (496, 336), (536, 396), (486, 466)], fill="white", sw=3.4))
    s.append(rot_oval(412, 466, 68, 40, 18, fill="white", sw=3.8))
    s.append(line(396, 502, 376, 624, sw=3.6))
    s.append(line(426, 502, 446, 616, sw=3.6))
    s.append(ribbon([(376, 444), (346, 396), (348, 348)], [20, 16, 14], fill="white", sw=3.4))
    s.append(oval(338, 344, 22, 18, fill="white", sw=3.4))
    s.append(oval(338, 328, 12, 7, fill="white", sw=2.4))
    s.append(poly([(318, 340), (284, 354), (320, 354)], fill="white", sw=2.8))
    return s


def draw_89_scaly_pangolin_on_bamboo_path():
    """Armored artichoke-scaled Asian pangolin walking upright on its hind legs along a mossy bamboo forest trail."""
    s = page_frame("double")
    # Highland bamboo grove framing left & right edges
    _bamboo_stalk(s, 84, 654, 86, w=22, segments=5)
    _bamboo_stalk(s, 516, 654, 86, w=22, segments=5)
    s.append(poly([(50, 616), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Huge thick armored counterbalancing pangolin tail extending smoothly left!
    s.append(ribbon([(244, 544), (154, 586), (72, 624)], [56, 40, 18], fill="white", sw=4.0))
    # Sturdy hind legs walking upright in classic bipedal pangolin stride!
    s.append(rrect(236, 544, 42, 108, 14, fill="white", sw=3.6))
    s.append(rrect(288, 544, 42, 108, 14, fill="white", sw=3.6))
    # Hunched arched oval armored pangolin back covered in crisp OVERLAPPING PINECONE SCALES!
    s.append(rot_oval(300, 466, 114, 108, 12, fill="white", sw=4.2))
    # Overlapping scalloped diamond/pinecone armor scales across back & tail (amazing meditative coloring!)
    for row, (ry, xs) in enumerate(((396, (254, 294, 334)), (438, (234, 274, 314, 354)), (482, (224, 264, 304, 344)), (524, (244, 284, 324)))):
        for sx in xs:
            s.append(poly([(sx - 20, ry), (sx, ry - 18), (sx + 20, ry), (sx, ry + 18)], fill="white", sw=2.4))
    for tx, ty in ((184, 574), (144, 594), (108, 608)):
        s.append(poly([(tx - 16, ty), (tx, ty - 14), (tx + 16, ty), (tx, ty + 14)], fill="white", sw=2.2))
    # Cute tucked-in long-clawed front paws clasped politely together like a gentleman!
    s.append(rot_oval(376, 514, 38, 22, -26, fill="white", sw=3.4))
    s.append(rot_oval(398, 526, 26, 18, 24, fill="white", sw=3.2))
    # Sleek tapered conical pangolin head curving down-right with gentle eye!
    s.append(ribbon([(366, 404), (434, 434), (484, 476)], [42, 30, 14], fill="white", sw=4.0))
    _eye(s, 424, 436, r=7)
    for gx in (134, 366, 476):
        _grass_tuft(s, gx, 706, h=30)
    return s


def draw_90_sun_bear_by_highland_honey_tree():
    """Playful Malayan sun bear with its iconic golden U-shaped chest sun-crest reaching up for a dripping honeycomb beehive."""
    s = page_frame("corners")
    # Ancient gnarled highland honey tree rising up the right side with a dripping beehive!
    s.append(poly([(386, 68), (544, 68), (544, 668), (376, 668), (404, 376)], fill="white", sw=4.0))
    s.append(ribbon([(404, 212), (286, 186), (186, 206)], [28, 22, 16], fill="white", sw=3.6))
    # Tiered golden beehive hanging from upper branch with tiny buzzing honeybees!
    hx, hy = 304, 276
    for k, (dy, rx) in enumerate(((-28, 28), (-6, 42), (18, 46), (42, 36), (62, 22))):
        s.append(oval(hx, hy + dy, rx, 14, fill="white", sw=2.8))
    s.append(oval(hx, hy + 20, 12, 14, fill="white", sw=2.4))
    # Two cute buzzing highland honeybees
    for bx, by in ((214, 274), (366, 336)):
        s.append(oval(bx, by, 14, 10, fill="white", sw=2.2))
        s.append(oval(bx - 4, by - 12, 8, 10, fill="white", sw=2.0))
        s.append(oval(bx + 6, by - 12, 8, 10, fill="white", sw=2.0))
    s.append(poly([(50, 624), (550, 624), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Upright standing Malayan Sun Bear on left-center reaching up eagerly toward honey!
    for lx in (144, 224):
        s.append(rrect(lx, 548, 46, 108, 14, fill="white", sw=3.6))
    s.append(oval(206, 486, 86, 114, fill="white", sw=4.0))
    # ICONIC GOLDEN RISING-SUN CREST U-COLLAR ON SUN BEAR'S CHEST!
    s.append(arc(206, 434, 52, 46, 15, 165, sw=4.2))
    s.append(arc(206, 434, 34, 28, 15, 165, sw=3.2))
    # Sun bear arms reaching eagerly up toward dripping beehive!
    s.append(ribbon([(256, 434), (306, 378), (326, 348)], [30, 26, 22], fill="white", sw=3.6))
    s.append(ribbon([(144, 444), (108, 396), (116, 356)], [30, 26, 22], fill="white", sw=3.6))
    # Cute round short-eared sun bear head with long playful honey-licking tongue!
    bx, by = 212, 344
    s.append(oval(bx - 48, by - 36, 16, 16, fill="white", sw=3.2))
    s.append(oval(bx + 48, by - 36, 16, 16, fill="white", sw=3.2))
    s.append(oval(bx, by, 62, 54, fill="white", sw=4.0))
    s.append(oval(bx + 8, by + 16, 30, 22, fill="white", sw=3.0))
    s.append(oval(bx + 12, by + 6, 12, 9, fill="white", sw=2.6))
    # Long playful sun bear tongue sticking out happily!
    s.append(rot_oval(bx + 32, by + 32, 12, 24, -36, fill="white", sw=2.8))
    _eye(s, bx - 16, by - 10, r=7.5)
    _eye(s, bx + 22, by - 10, r=7.5)
    return s


# ===========================================================================
# BIOME 10: COASTAL CLIFFS (91 - 100)
# ===========================================================================

def draw_91_sea_lion_on_lighthouse_rock():
    """Proud barking California sea lion balanced atop coastal rocks beside a striped ocean cliff lighthouse."""
    s = page_frame("double")
    # Striped coastal lighthouse standing tall on left cliff headland!
    s.append(poly([(50, 486), (206, 456), (254, 566), (50, 566)], fill="white", sw=3.4))
    _lighthouse(s, 134, 466, h=266, w=68, sw=3.2)
    # Lighthouse sweeping beam rays across upper sky
    s.append(line(156, 222, 486, 118, sw=1.8))
    s.append(line(156, 232, 496, 186, sw=1.8))
    # Rolling ocean waves & large sloped coastal sea-lion haul-out boulder on right!
    s.append(poly([(50, 566), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.4))
    s.append(poly([(186, 686), (236, 548), (484, 536), (536, 686)], fill="white", sw=4.0))
    # Sleek arching California sea lion posing proudly with head lifted skyward!
    # Curled twin hind flippers on right rock slope
    s.append(rot_oval(456, 534, 48, 22, -24, fill="white", sw=3.4))
    s.append(rot_oval(436, 554, 46, 20, 12, fill="white", sw=3.4))
    # Arched sinuous sea lion torso & big wing-like foreflippers propping chest tall!
    s.append(ribbon([(436, 534), (356, 486), (312, 376), (318, 294)], [42, 62, 52, 32], fill="white", sw=4.0))
    s.append(rot_oval(318, 544, 68, 26, -16, fill="white", sw=3.8))
    s.append(rot_oval(276, 558, 62, 24, -8, fill="white", sw=3.6))
    # Proud barking whiskered sea lion head tilted up-left with tiny external ear flaps!
    hx, hy = 312, 284
    s.append(rot_oval(hx - 14, hy, 48, 30, 22, fill="white", sw=4.0))
    s.append(oval(hx - 54, hy - 14, 9, 7, fill="white", sw=2.6))
    _eye(s, hx - 12, hy - 8, r=7)
    for dy in (-4, 8):
        s.append(line(hx - 42, hy + dy, hx - 78, hy + dy * 1.6, sw=1.8))
    # Ocean wave crests along bottom
    for wy in (706, 732):
        s.extend(open_curve([(68, wy), (186, wy - 12), (336, wy + 12), (514, wy - 10)], sw=2.6))
    return s


def draw_92_coastal_pelican_at_harbor_pier():
    """Friendly brown coastal pelican perched atop a weathered wooden harbor pier piling with coiled mooring rope."""
    s = page_frame("arch")
    # Distant sailboat & sunny harbor horizon behind pier!
    s.append(oval(446, 178, 48, 48, fill="white", sw=2.8))
    s.append(poly([(50, 526), (550, 526), (550, 744), (50, 744)], fill="white", sw=3.2))
    # Tiny distant sailboat bobbing on right harbor horizon
    s.append(poly([(434, 496), (512, 496), (496, 526), (448, 526)], fill="white", sw=2.4))
    s.append(poly([(472, 494), (472, 412), (508, 488)], fill="white", sw=2.4))
    s.append(poly([(468, 494), (468, 428), (438, 488)], fill="white", sw=2.4))
    # Tall weathered harbor wooden dock piling post wrapped with thick coiled nautical rope!
    s.append(rrect(216, 486, 118, 258, 12, fill="white", sw=4.0))
    s.append(oval(275, 486, 59, 18, fill="white", sw=3.4))
    for ry in (558, 584, 610, 636):
        s.append(rrect(206, ry, 138, 22, 10, fill="white", sw=3.2))
    # Trailing pier mooring rope draping off to left pier post
    s.extend(open_curve([(206, 616), (124, 668), (56, 624)], sw=4.0))
    # Plump perched brown coastal pelican standing proudly on top of piling!
    s.append(oval(256, 476, 22, 12, fill="white", sw=3.0))
    s.append(oval(296, 476, 22, 12, fill="white", sw=3.0))
    s.append(rot_oval(256, 386, 88, 108, -10, fill="white", sw=4.0))
    s.append(rot_oval(222, 396, 54, 86, -12, fill="white", sw=3.2))
    # Curved coastal pelican neck tucked gracefully back with crested crown
    s.append(ribbon([(294, 326), (274, 266), (296, 214)], [30, 24, 22], fill="white", sw=3.8))
    hx, hy = 308, 206
    s.append(oval(hx, hy, 40, 36, fill="white", sw=4.0))
    _eye(s, hx + 10, hy - 6, r=7.5)
    # Iconic huge long coastal pelican bill with hanging throat pouch resting down against chest!
    s.append(poly([(hx + 30, hy - 14), (hx + 168, hy + 26), (hx + 154, hy + 44), (hx + 28, hy + 12)], fill="white", sw=3.8))
    s.append(smooth_poly([(hx + 28, hy + 12), (hx + 152, hy + 42), (hx + 114, hy + 102), (hx + 56, hy + 94), (hx + 24, hy + 54)], fill="white", sw=3.8))
    return s


def draw_93_sea_otter_floating_in_kelp_cove():
    """Fluffy Pacific sea otter wrapped snugly in a kelp blanket floating in a rocky coastal cove holding a starfish."""
    s = page_frame("double")
    # Dramatic towering Pacific coastal sea-stack cliffs framing left & right cove walls!
    s.append(poly([(50, 144), (144, 198), (168, 412), (50, 444)], fill="white", sw=3.4))
    s.append(poly([(550, 134), (456, 206), (434, 412), (550, 444)], fill="white", sw=3.4))
    s.append(poly([(50, 412), (550, 412), (550, 744), (50, 744)], fill="white", sw=3.2))
    # Wavy vertical giant Pacific bull-kelp ribbons anchoring the sea otter safely in the waves!
    for kx in (124, 476):
        s.extend(open_curve([(kx, 744), (kx - 20, 624), (kx + 20, 514), (kx - 14, 412)], sw=3.2))
        for ly in (466, 544, 624, 694):
            _leaf(s, kx + (26 if ly % 80 < 40 else -26), ly, 36, 12, 24, sw=2.2)
    # Fluffy floating sea otter tucked vertically/diagonally in wavy kelp sash!
    s.append(rot_oval(300, 536, 98, 126, 6, fill="white", sw=4.0))
    # Kelp ribbon sash wrapped cozy around otter's waist so it doesn't drift away!
    s.append(ribbon([(186, 544), (300, 566), (414, 534)], [24, 26, 24], fill="white", sw=3.4))
    # Fluffy webbed sea-otter flipper feet poking playfully above the water at bottom!
    s.append(rot_oval(244, 646, 36, 22, -24, fill="white", sw=3.4))
    s.append(rot_oval(356, 646, 36, 22, 24, fill="white", sw=3.4))
    # Cute sea-otter forepaws holding a joyful 5-pointed coastal sea star on chest!
    s.append(poly(star_pts(300, 496, 44, 20, 5), fill="white", sw=3.2))
    s.append(oval(246, 496, 22, 16, fill="white", sw=3.2))
    s.append(oval(354, 496, 22, 16, fill="white", sw=3.2))
    # Adorable round whiskered sea otter face resting happily at top of float!
    hx, hy = 300, 386
    s.append(oval(hx - 54, hy - 34, 15, 16, fill="white", sw=3.2))
    s.append(oval(hx + 54, hy - 34, 15, 16, fill="white", sw=3.2))
    s.append(oval(hx, hy, 68, 56, fill="white", sw=4.0))
    s.append(oval(hx - 16, hy + 18, 22, 16, fill="white", sw=2.6))
    s.append(oval(hx + 16, hy + 18, 22, 16, fill="white", sw=2.6))
    s.append(poly([(hx - 14, hy + 2), (hx + 14, hy + 2), (hx, hy + 16)], fill="white", sw=2.8))
    _eye(s, hx - 24, hy - 12, r=8)
    _eye(s, hx + 24, hy - 12, r=8)
    for wy in (694, 724):
        s.extend(open_curve([(76, wy), (222, wy - 12), (386, wy + 12), (524, wy - 10)], sw=2.4))
    return s


def draw_94_wandering_albatross_over_sea_cliff():
    """Epic Wandering Albatross with extraordinarily long narrow glider wings banking sharply above dramatic sea cliffs."""
    s = page_frame("double")
    # Steep jagged ocean cliff headland on lower-left & rolling whitecap ocean swells below
    s.append(poly([(50, 444), (154, 466), (224, 594), (186, 744), (50, 744)], fill="white", sw=3.8))
    s.append(poly([(194, 624), (550, 624), (550, 744), (186, 744)], fill="white", sw=3.4))
    for wy in (668, 708):
        s.extend(open_curve([(216, wy), (324, wy - 14), (424, wy + 14), (534, wy - 10)], sw=2.6))
    # Fluffy ocean trade-wind clouds in distant sky
    cloud_puff(s, 434, 514, 156, 56, sw=2.4)
    # ICONIC ULTRA-LONG NARROW GLIDER ALBATROSS WINGS banking diagonally corner-to-corner!
    # Sweeping upper-left razor glider wing
    u_wing = [(312, 336), (214, 212), (76, 106), (62, 128), (156, 244), (254, 366)]
    # Sweeping lower-right razor glider wing
    d_wing = [(344, 356), (446, 444), (538, 526), (522, 548), (414, 466), (312, 396)]
    s.append(poly(u_wing, fill="white", sw=4.0))
    s.append(poly(d_wing, fill="white", sw=4.0))
    # Crisp contrasting black wingtip borders & trailing primary lines
    s.append(line(124, 156, 108, 186, sw=2.4))
    s.append(line(486, 484, 466, 506, sw=2.4))
    # Sleek bullet-shaped oceanic glider torso & wedge tail
    s.append(poly([(256, 376), (212, 412), (244, 444), (294, 396)], fill="white", sw=3.4))
    s.append(rot_oval(326, 356, 86, 36, -34, fill="white", sw=4.0))
    # Long proud albatross neck, noble seabird head & signature hooked tube-nose ocean beak!
    s.append(rot_oval(404, 294, 40, 26, -24, fill="white", sw=4.0))
    s.append(poly([(434, 274), (508, 256), (502, 286), (434, 296)], fill="white", sw=3.6))
    s.append(line(438, 282, 498, 272, sw=2.2))
    _eye(s, 410, 288, r=7)
    return s


def draw_95_marine_iguana_on_volcanic_shore():
    """Spiky Galapagos marine iguana with tall dragon-like dorsal crest sunning on black volcanic basalt columns."""
    s = page_frame("corners")
    # Distant smoking volcanic Galapagos island cone & ocean waves in background!
    s.append(poly([(336, 412), (434, 212), (466, 212), (550, 412)], fill="white", sw=3.2))
    cloud_puff(s, 456, 152, 118, 48, sw=2.4)
    s.append(poly([(50, 412), (550, 412), (550, 744), (50, 744)], fill="white", sw=3.2))
    # Stepped geometric volcanic basalt lava rocks jutting out from left foreground!
    s.append(poly([(50, 566), (466, 526), (512, 624), (446, 744), (50, 744)], fill="white", sw=4.0))
    s.append(line(124, 624, 444, 594, sw=2.2))
    # Long swimming flattened rudder iguana tail sweeping left
    s.append(ribbon([(186, 502), (96, 536), (64, 594)], [30, 22, 10], fill="white", sw=3.8))
    # Sprawled muscular climbing claws gripping lava rock
    s.append(ribbon([(196, 506), (168, 566), (144, 586)], [26, 18, 14], fill="white", sw=3.6))
    s.append(ribbon([(336, 486), (366, 548), (386, 566)], [26, 18, 14], fill="white", sw=3.6))
    # Sleek scaly marine iguana torso with TALL DRAGON-LIKE SPINY DORSAL CREST!
    s.append(rot_oval(276, 476, 126, 58, -12, fill="white", sw=4.0))
    # Tall spiky dragon crest spines marching up neck & back!
    for k in range(11):
        sx = 152 + k * 25
        sy = 466 - k * 9
        sh = 28 if k > 4 else 18
        s.append(poly([(sx - 9, sy + 10), (sx, sy - sh), (sx + 10, sy + 10)], fill="white", sw=2.4))
    # Blunt bumpy-crowned Galapagos marine iguana head lifted proudly facing right!
    s.append(rot_oval(412, 396, 54, 40, -10, fill="white", sw=4.0))
    # Bumpy crown armor knobs on forehead
    for kx, ky in ((392, 356), (412, 354), (432, 360)):
        s.append(oval(kx, ky, 9, 9, fill="white", sw=2.4))
    # Dewlap chin throat pouch & alert eye
    s.append(arc(412, 434, 34, 18, 10, 165, sw=3.0))
    _eye(s, 422, 388, r=7.5)
    return s


def draw_96_giant_shore_crab_in_tide_pool():
    """Cheerful giant armored red shore crab raising two huge pincer claws inside a sparkling coastal tide pool with shells."""
    s = page_frame("double")
    # Sculpted rocky coastal tide-pool basin ring framing the entire scene!
    s.append(oval(300, 424, 232, 286, fill="white", sw=3.8))
    s.append(oval(300, 424, 206, 256, fill="white", sw=2.2))
    # Decorative coastal seashells, sea star & anemones tucked around the tide-pool edge!
    s.append(poly(star_pts(134, 654, 34, 15, 5), fill="white", sw=2.6))
    s.append(oval(466, 654, 30, 26, fill="white", sw=2.6))
    for a in (-45, -15, 15, 45):
        r = math.radians(a - 90)
        s.append(line(466, 676, 466 + math.cos(r) * 32, 676 + math.sin(r) * 32, sw=1.8))
    # Four pairs of sturdy jointed crab walking legs fanning symmetrically left & right!
    for side in (-1, 1):
        for by, span, drop in ((456, 174, -18), (488, 196, 14), (518, 188, 52), (546, 156, 86)):
            kx = 300 + side * (span * 0.64)
            ky = by + drop * 0.35 - 16
            fx = 300 + side * span
            fy = by + drop
            s.append(ribbon([(300 + side * 86, by), (kx, ky), (fx, fy)], [18, 14, 9], fill="white", sw=3.2))
    # TWO ENORMOUS LIFTED CRAB PINCER CLAWS waving boldly overhead!
    for side in (-1, 1):
        s.append(ribbon([(300 + side * 78, 396), (300 + side * 134, 326), (300 + side * 124, 256)], [28, 24, 22], fill="white", sw=3.6))
        cx, cy = 300 + side * 124, 212
        claw = [
            (cx - side * 34, cy + 48), (cx - side * 56, cy - 12), (cx - side * 24, cy - 68),
            (cx - side * 4, cy - 12), (cx + side * 18, cy - 62), (cx + side * 48, cy - 4), (cx + side * 24, cy + 48),
        ]
        s.append(poly(claw, fill="white", sw=4.0))
    # Big armored hexagonal-oval shore crab carapace shell!
    shell = [
        (186, 444), (218, 376), (300, 356), (382, 376), (414, 444),
        (386, 536), (300, 566), (214, 536),
    ]
    s.append(poly(shell, fill="white", sw=4.2))
    # Decorative shell pattern ridges
    s.append(arc(300, 444, 72, 48, 200, 340, sw=2.2))
    s.append(arc(300, 486, 56, 36, 20, 160, sw=2.2))
    # Tall cheerful periscope eyestalks & wide happy crab grin!
    for side in (-1, 1):
        s.append(line(300 + side * 36, 366, 300 + side * 48, 314, sw=3.8))
        s.append(oval(300 + side * 48, 306, 18, 18, fill="white", sw=3.4))
        _eye(s, 300 + side * 48, 306, r=7.5)
    s.append(arc(300, 412, 34, 16, 15, 165, sw=2.8))
    return s


def draw_97_sea_turtle_crawling_to_ocean_waves():
    """Sea turtle with sweeping wing-like ocean flippers crawling across patterned beach sand toward curling ocean surf."""
    s = page_frame("double")
    # Rolling foaming ocean waves & distant sea horizon across upper third!
    s.append(oval(144, 134, 46, 46, fill="white", sw=2.8))
    s.append(poly([(50, 224), (550, 224), (550, 366), (50, 366)], fill="white", sw=3.2))
    # Scalloped foaming surf shoreline lapping up onto golden beach sand!
    surf = [(50, 344)]
    for k in range(11):
        sx = 50 + k * 50
        sy = 356 + (22 if k % 2 == 1 else -10)
        surf.append((sx, sy))
    surf.extend([(550, 396), (50, 396)])
    s.append(poly(surf, fill="white", sw=3.4))
    # Distinctive parallel sea-turtle flipper sand tracks trailing behind down the beach!
    for ty in (654, 694, 728):
        s.append(line(186, ty, 224, ty - 14, sw=2.4))
        s.append(line(414, ty, 376, ty - 14, sw=2.4))
    # Sweeping long wing-like ocean sea-turtle front & rear paddle flippers (completely distinct from pond turtle!)
    s.append(poly([(236, 466), (118, 412), (82, 466), (124, 526), (218, 514)], fill="white", sw=3.8))
    s.append(poly([(364, 466), (482, 412), (518, 466), (476, 526), (382, 514)], fill="white", sw=3.8))
    s.append(poly([(246, 594), (176, 636), (206, 686), (274, 636)], fill="white", sw=3.6))
    s.append(poly([(354, 594), (424, 636), (394, 686), (326, 636)], fill="white", sw=3.6))
    # Heart-shaped streamlined ocean sea-turtle carapace shell!
    shell = [
        (300, 404), (386, 434), (412, 514), (376, 608), (300, 654),
        (224, 608), (188, 514), (214, 434),
    ]
    s.append(smooth_poly(shell, fill="white", sw=4.2))
    # Geometric sea-turtle scute tiles across shell
    for sy in (466, 526, 586):
        s.append(poly(reg_poly(300, sy, 32, 6, 30), fill="white", sw=2.6))
    for sx in (238, 362):
        s.append(poly(reg_poly(sx, 496, 26, 6, 30), fill="white", sw=2.4))
        s.append(poly(reg_poly(sx, 558, 24, 6, 30), fill="white", sw=2.4))
    # Determined smiling sea turtle head stretching up toward the ocean waves!
    s.append(oval(300, 356, 36, 48, fill="white", sw=4.0))
    _eye(s, 282, 344, r=7)
    _eye(s, 318, 344, r=7)
    return s


def draw_98_coastal_heron_by_breaking_waves():
    """White coastal egret heron taking flight gracefully off a sea-sprayed reef beside a dramatic curling ocean wave."""
    s = page_frame("scroll")
    # Dramatic Hokusai-style curling breaking ocean wave foaming on LEFT!
    wave = [
        (50, 744), (50, 444), (112, 336), (196, 294), (254, 336),
        (212, 376), (156, 396), (144, 476), (224, 558), (386, 586),
        (550, 566), (550, 744),
    ]
    s.append(poly(wave, fill="white", sw=3.8))
    cloud_puff(s, 214, 318, 98, 48, sw=2.8)
    for wy in (636, 686):
        s.extend(open_curve([(74, wy), (222, wy - 14), (378, wy + 14), (526, wy - 12)], sw=2.6))
    # Coastal reef outcrop on lower right where heron lifts off!
    s.append(poly([(336, 624), (414, 548), (550, 566), (550, 744), (318, 744)], fill="white", sw=3.8))
    # Graceful coastal egret/heron launching upward into flight on RIGHT!
    # Sweeping arched angel-like takeoff wings!
    l_wing = [(356, 344), (266, 206), (196, 144), (218, 244), (284, 336), (344, 376)]
    r_wing = [(386, 344), (476, 186), (536, 152), (518, 266), (456, 344), (398, 386)]
    s.append(poly(l_wing, fill="white", sw=3.8))
    s.append(poly(r_wing, fill="white", sw=3.8))
    for k in range(3):
        s.append(line(232 + k * 24, 186 + k * 24, 312 + k * 14, 326 + k * 12, sw=2.0))
        s.append(line(506 - k * 22, 196 + k * 24, 424 - k * 14, 336 + k * 12, sw=2.0))
    # Slender trailing legs lifting off the reef
    s.append(line(366, 444, 396, 558, sw=3.8))
    s.append(line(386, 444, 434, 548, sw=3.8))
    # Sleek airborne heron torso & graceful S-curved neck pointing left over waves!
    s.append(rot_oval(376, 396, 68, 44, -26, fill="white", sw=4.0))
    s.append(ribbon([(336, 376), (294, 316), (318, 256)], [22, 18, 16], fill="white", sw=3.8))
    s.append(oval(312, 244, 28, 22, fill="white", sw=3.8))
    s.append(poly([(288, 236), (216, 246), (288, 254)], fill="white", sw=3.4))
    _eye(s, 304, 240, r=6.5)
    return s


def draw_99_harbor_eagle_over_rocky_bay():
    """Bald coastal harbor eagle swooping low over a rocky bay clutching a gleaming fish in its mighty talons."""
    s = page_frame("double")
    # Rocky coastal bay headlands & ocean waves below
    s.append(poly([(50, 566), (168, 466), (274, 566)], fill="white", sw=3.2))
    s.append(poly([(386, 566), (484, 444), (550, 566)], fill="white", sw=3.2))
    s.append(poly([(50, 566), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.4))
    for wy in (624, 676, 718):
        s.extend(open_curve([(68, wy), (196, wy - 12), (344, wy + 12), (524, wy - 10)], sw=2.4))
    # Giant dramatic V-arched bald eagle wings banking fiercely above the bay!
    l_wing = [(286, 312), (176, 144), (72, 114), (86, 224), (164, 312), (266, 366)]
    r_wing = [(324, 312), (434, 152), (528, 134), (506, 244), (424, 326), (344, 366)]
    s.append(poly(l_wing, fill="white", sw=4.0))
    s.append(poly(r_wing, fill="white", sw=4.0))
    for k in range(4):
        s.append(line(112 + k * 34, 156 + k * 26, 178 + k * 24, 294 + k * 16, sw=2.2))
        s.append(line(488 - k * 34, 166 + k * 26, 422 - k * 24, 298 + k * 16, sw=2.2))
    # Fanned white bald-eagle tail & powerful swooping torso
    s.append(poly([(256, 386), (176, 444), (218, 486), (294, 418)], fill="white", sw=3.6))
    s.append(rot_oval(312, 356, 78, 48, -16, fill="white", sw=4.0))
    # Signature white bald-eagle head with fierce brow & hooked golden beak facing right!
    hx, hy = 386, 316
    s.append(oval(hx, hy, 42, 36, fill="white", sw=4.0))
    s.append(poly([(hx + 32, hy - 14), (hx + 84, hy - 2), (hx + 74, hy + 28), (hx + 48, hy + 12), (hx + 30, hy + 14)], fill="white", sw=3.6))
    _eye(s, hx + 14, hy - 4, r=7)
    # Mighty feathered eagle legs extended downward gripping a gleaming silver sea bass!
    s.append(ribbon([(312, 396), (318, 466), (326, 514)], [24, 18, 14], fill="white", sw=3.4))
    s.append(ribbon([(344, 396), (366, 466), (376, 514)], [24, 18, 14], fill="white", sw=3.4))
    # Gleaming caught coastal fish clutched cleanly beneath talons!
    s.append(rot_oval(356, 526, 72, 24, 6, fill="white", sw=3.6))
    s.append(poly([(284, 522), (246, 496), (246, 552)], fill="white", sw=3.2))
    s.append(oval(404, 522, 6, 6, fill="white", sw=2.2))
    return s


def draw_100_island_penguin_on_sea_cliff_ledge():
    """Jaunty golden-crested rockhopper island penguin hopping joyfully across a breezy sea-cliff ledge."""
    s = page_frame("double")
    # Sunny coastal ocean horizon, puffy seabird clouds & distant island!
    cloud_puff(s, 152, 144, 134, 48, sw=2.4)
    cloud_puff(s, 446, 152, 128, 46, sw=2.4)
    s.append(poly([(50, 526), (550, 526), (550, 744), (50, 744)], fill="white", sw=3.2))
    s.append(poly([(386, 526), (456, 444), (528, 526)], fill="white", sw=2.8))
    # Dramatic stepped rocky coastal cliff ledges jutting from left foreground!
    s.append(poly([(50, 578), (398, 558), (446, 646), (414, 744), (50, 744)], fill="white", sw=4.0))
    s.append(line(86, 646, 386, 636, sw=2.2))
    # Jaunty Rockhopper Penguin caught mid-hop with outstretched happy flipper wings!
    px, py = 256, 412
    # Outstretched joyful flapping flippers angled upward!
    s.append(rot_oval(px - 102, py - 18, 68, 22, 34, fill="white", sw=3.8))
    s.append(rot_oval(px + 102, py - 18, 68, 22, -34, fill="white", sw=3.8))
    # Bouncing webbed orange feet hovering playfully just above the sea cliff!
    s.append(poly([(px - 52, py + 126), (px - 12, py + 108), (px - 8, py + 134), (px - 56, py + 138)], fill="white", sw=3.2))
    s.append(poly([(px + 12, py + 108), (px + 54, py + 126), (px + 56, py + 138), (px + 8, py + 134)], fill="white", sw=3.2))
    # Plump tuxedo rockhopper body
    s.append(oval(px, py, 86, 118, fill="white", sw=4.2))
    s.append(oval(px, py + 16, 58, 94, fill="white", sw=2.8))
    # Round spirited penguin head with ICONIC FLARING GOLDEN ROCKHOPPER EYEBROW CREST PLUMES!
    hx, hy = px, py - 142
    # Wild flamboyant golden rockhopper eyebrow feather plumes fanning left & right!
    s.append(poly([(hx - 34, hy - 18), (hx - 118, hy - 58), (hx - 78, hy - 14), (hx - 124, hy - 18), (hx - 48, hy + 4)], fill="white", sw=3.0))
    s.append(poly([(hx + 34, hy - 18), (hx + 118, hy - 58), (hx + 78, hy - 14), (hx + 124, hy - 18), (hx + 48, hy + 4)], fill="white", sw=3.0))
    s.append(oval(hx, hy, 56, 52, fill="white", sw=4.0))
    _eye(s, hx - 22, hy - 4, r=8.5)
    _eye(s, hx + 22, hy - 4, r=8.5)
    s.append(poly([(hx - 18, hy + 10), (hx + 18, hy + 10), (hx, hy + 42)], fill="white", sw=3.4))
    # Friendly coastal grass tufts & ocean ripples
    for gx in (96, 144, 344):
        _grass_tuft(s, gx, 616, h=28)
    for wy in (686, 722):
        s.extend(open_curve([(446, wy), (488, wy - 10), (534, wy + 10)], sw=2.4))
    return s


PART_2B_ITEMS = [
    ("Outback Emu on Spinifex Plains", "Australian Outback", draw_76_outback_emu_on_spinifex_plains),
    ("Tasmanian Devil at Rocky Den", "Australian Outback", draw_77_tasmanian_devil_at_rocky_den),
    ("Frilled-Neck Lizard on Red Earth", "Australian Outback", draw_78_frilled_neck_lizard_on_red_earth),
    ("Spiky Echidna on Outback Anthill", "Australian Outback", draw_79_spiky_echidna_on_outback_anthill),
    ("Sugar Glider Soaring at Gumtree", "Australian Outback", draw_80_sugar_glider_soaring_at_gumtree),
    ("Giant Panda in Bamboo Grove", "Bamboo Highlands", draw_81_giant_panda_in_bamboo_grove),
    ("Bengal Tiger Among Banyan Roots", "Bamboo Highlands", draw_82_bengal_tiger_among_banyan_roots),
    ("Red Panda on Mossy Bamboo Branch", "Bamboo Highlands", draw_83_red_panda_on_mossy_bamboo_branch),
    ("Royal Peacock in Highland Garden", "Bamboo Highlands", draw_84_royal_peacock_in_highland_garden),
    ("Clouded Leopard in Misty Hills", "Bamboo Highlands", draw_85_clouded_leopard_in_misty_hills),
    ("Snow Monkey at Mountain Hot Spring", "Bamboo Highlands", draw_86_snow_monkey_at_mountain_hot_spring),
    ("Asian Elephant at Lotus Terrace", "Bamboo Highlands", draw_87_asian_elephant_at_lotus_terrace),
    ("Red-Crowned Crane in Misty Pines", "Bamboo Highlands", draw_88_red_crowned_crane_in_misty_pines),
    ("Scaly Pangolin on Bamboo Path", "Bamboo Highlands", draw_89_scaly_pangolin_on_bamboo_path),
    ("Sun Bear by Highland Honey Tree", "Bamboo Highlands", draw_90_sun_bear_by_highland_honey_tree),
    ("Sea Lion on Lighthouse Rock", "Coastal Cliffs", draw_91_sea_lion_on_lighthouse_rock),
    ("Coastal Pelican at Harbor Pier", "Coastal Cliffs", draw_92_coastal_pelican_at_harbor_pier),
    ("Sea Otter Floating in Kelp Cove", "Coastal Cliffs", draw_93_sea_otter_floating_in_kelp_cove),
    ("Wandering Albatross Over Sea Cliff", "Coastal Cliffs", draw_94_wandering_albatross_over_sea_cliff),
    ("Marine Iguana on Volcanic Shore", "Coastal Cliffs", draw_95_marine_iguana_on_volcanic_shore),
    ("Giant Shore Crab in Tide Pool", "Coastal Cliffs", draw_96_giant_shore_crab_in_tide_pool),
    ("Sea Turtle Crawling to Ocean Waves", "Coastal Cliffs", draw_97_sea_turtle_crawling_to_ocean_waves),
    ("Coastal Heron by Breaking Waves", "Coastal Cliffs", draw_98_coastal_heron_by_breaking_waves),
    ("Harbor Eagle Over Rocky Bay", "Coastal Cliffs", draw_99_harbor_eagle_over_rocky_bay),
    ("Island Penguin on Sea Cliff Ledge", "Coastal Cliffs", draw_100_island_penguin_on_sea_cliff_ledge),
]
