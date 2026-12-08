#!/usr/bin/env python3
"""
Generates Color Fill Bundle 11: Superheroes, Sports & Music Stars (Part 2 — Drawings 51–100 + Exporter).

Combines ACTION_BUNDLE_PART_1 (b11_001..b11_050) + ACTION_BUNDLE_PART_2 (b11_051..b11_100) into
100 truly unique, crisp classroom coloring pages, renders all 100 600x800 PNGs,
writes bundle-11/manifest.json, bundle-11/README.md, app/src/main/assets/bundle_11_recipes.json,
and updates bundles/catalog.json.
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
    catmull_open,
    ribbon_pts,
    eye,
    star_pts,
    reg_poly,
    render_png,
)
from generate_action_bundle11_part1 import ACTION_BUNDLE_PART_1, bolt_pts


# ===========================================================================
# 51–60: SWIMMING & GYMNASTICS
# ===========================================================================

def draw_51_swimmer_goggles_cap():
    s = []
    # Swim racer goggles perched over a sleek striped swimming cap + splash bubbles!
    # Domed silicone swim cap
    cap = [(108, 435)]
    for i in range(19):
        a = math.radians(180 + i * 10)
        cap.append((300 + 192 * math.cos(a), 435 + 215 * math.sin(a)))
    cap.append((492, 435))
    s.append(poly(cap))
    # Racing center stripes on swim cap
    s.append(rrect(274, 222, 52, 212, 16))
    # Elastic goggle strap wrapping sides + twin oval swim goggle lenses!
    s.append(rrect(88, 392, 424, 46, 16))
    s.append(rrect(126, 345, 152, 118, 46))
    s.append(rrect(322, 345, 152, 118, 46))
    s.append(rrect(148, 366, 108, 76, 32))
    s.append(rrect(344, 366, 108, 76, 32))
    # Nose bridge connector + water wave lines below!
    s.append(rrect(274, 392, 52, 28, 10))
    for wy in (545, 608):
        pts = catmull_open([(86, wy), (188, wy - 24), (300, wy + 24), (412, wy - 24), (514, wy)])
        for i in range(len(pts) - 1):
            s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=8))
    return s


def draw_52_lifebuoy_swim_ring():
    s = []
    # Classic Red-and-White striped Pool Lifebuoy Ring with looping grab rope!
    # Outer rope loops peeking around 4 quadrants
    for a in (45, 135, 225, 315):
        rad = math.radians(a)
        s.append(oval(300 + 216 * math.cos(rad), 400 + 216 * math.sin(rad), 42, 42, fill="none", sw=9))
    # Thick inflatable ring outer & inner circles
    s.append(oval(300, 400, 226, 226))
    s.append(oval(300, 400, 118, 118))
    # 4 classic contrasting lifebuoy bands + rope straps!
    for i in range(4):
        for off in (-18, 18):
            a = math.radians(i * 90 + off)
            s.append(line(
                300 + 118 * math.cos(a), 400 + 118 * math.sin(a),
                300 + 226 * math.cos(a), 400 + 226 * math.sin(a), sw=8
            ))
    return s


def draw_53_diving_springboard_pool():
    s = []
    # Swimming pool lane water below + elevated diving platform ladder & bouncy springboard!
    # Wavy pool water at bottom
    s.append(smooth_poly([(68, 668), (68, 545), (188, 515), (300, 558), (412, 515), (532, 545), (532, 668)]))
    # Splash droplets above water
    for sx, sy in ((392, 468), (438, 426), (478, 472)):
        s.append(oval(sx, sy, 18, 22))
    # Diving tower ladder & handrail on left
    s.append(rrect(92, 245, 26, 332, 8))
    s.append(rrect(198, 245, 26, 332, 8))
    for ry in (312, 378, 444, 508):
        s.append(rrect(118, ry, 80, 20, 6))
    # Long bouncy springboard plank extending out over the pool!
    s.append(rrect(92, 278, 332, 44, 14))
    s.append(line(126, 298, 396, 298, sw=6))
    # Fulcrum wheel adjuster beneath board
    s.append(oval(268, 352, 34, 34))
    s.append(rrect(252, 352, 32, 212, 8))
    return s


def draw_54_gymnastic_ribbon_swirl():
    s = []
    # Rhythmic gymnastics baton wand twirling a giant graceful flowing S-ribbon & stars!
    # Slender baton handle at lower-left
    s.append(poly([(106, 652), (242, 478), (266, 496), (132, 668)]))
    # Flowing wide S-curve rhythmic silk ribbon dancing upward!
    cl = catmull_open([
        (254, 486), (146, 398), (182, 272), (326, 312),
        (456, 232), (432, 138), (286, 152),
    ])
    s.append(poly(ribbon_pts(cl, [14, 24, 32, 34, 30, 24, 14])))
    # Sparkling gymnastics stars dancing around ribbon!
    s.append(poly(star_pts(126, 212, 34, 15, 5, -90)))
    s.append(poly(star_pts(468, 372, 42, 18, 5, -90)))
    s.append(poly(star_pts(342, 545, 36, 16, 5, -90)))
    return s


def draw_55_balance_beam_gymnast():
    s = []
    # Joyful kid gymnast balancing gracefully with arms stretched wide on a balance beam!
    # Classic padded Balance Beam + twin metal support legs!
    s.append(rrect(68, 512, 464, 48, 16))
    s.append(poly([(142, 560), (178, 560), (156, 668), (118, 668)]))
    s.append(poly([(422, 560), (458, 560), (482, 668), (444, 668)]))
    # Gymnast balancing on one tiptoe with back leg lifted gracefully!
    s.append(rrect(282, 392, 36, 122, 14))
    s.append(poly([(315, 392), (446, 355), (456, 388), (318, 428)]))
    # Star gymnastics leotard torso + outstretched balancing arms!
    s.append(poly([(256, 268), (344, 268), (326, 405), (274, 405)]))
    s.append(poly(star_pts(300, 336, 24, 11, 5, -90)))
    s.append(poly([(256, 276), (118, 242), (126, 276), (258, 312)]))
    s.append(poly([(344, 276), (482, 242), (474, 276), (342, 312)]))
    # Smiling gymnast head + high ponytail bun!
    s.append(oval(300, 142, 32, 32))
    s.append(oval(300, 206, 56, 56))
    s.extend(eye(282, 204, 9, 0, -1))
    s.extend(eye(318, 204, 9, 0, -1))
    s.append(arc(300, 228, 18, 10, 15, 150, sw=5))
    return s


def draw_56_pommel_vault_horse():
    s = []
    # Gymnastics Pommel Horse apparatus with leather body, twin curved pommel handles & floor mat!
    # Blue safety landing mat on gym floor
    s.append(rrect(68, 608, 464, 52, 16))
    # Sturdy splayed gymnastics legs
    s.append(poly([(168, 412), (218, 412), (178, 608), (128, 608)]))
    s.append(poly([(382, 412), (432, 412), (472, 608), (422, 608)]))
    s.append(rrect(164, 512, 272, 32, 10))
    # Twin curved arched pommel grip handles mounted on top!
    s.append(arc(225, 292, 46, 58, 180, 180, sw=16))
    s.append(arc(375, 292, 46, 58, 180, 180, sw=16))
    # Padded rounded leather pommel horse barrel!
    s.append(rrect(92, 292, 416, 136, 56))
    s.append(line(96, 362, 504, 362, sw=7))
    return s


def draw_57_jump_rope_fitness():
    s = []
    # Classic Fitness Jump Rope looping in a big joyful heart/circle arc with ergonomic handles!
    # Big looping skipping rope cord forming a crisp oval loop!
    s.append(oval(300, 345, 206, 206, fill="none", sw=14))
    s.append(oval(300, 345, 184, 184, fill="none", sw=6))
    # Twin striped chunky jump-rope handles crossed at bottom!
    for side in (-1, 1):
        ang = side * 28
        rad = math.radians(ang)
        ca, sa = math.cos(rad), math.sin(rad)
        hx = 300 + side * 66
        hy = 568
        c = [(-26, -86), (26, -86), (26, 86), (-26, 86)]
        s.append(poly([(hx + x * ca - y * sa, hy + x * sa + y * ca) for x, y in c]))
    # Energetic stars inside jump rope hoop!
    s.append(poly(star_pts(300, 345, 76, 34, 5, -90)))
    return s


def draw_58_olympic_gymnastic_rings():
    s = []
    # Pair of suspended wooden Gymnastics Still Rings hanging from tall ceiling straps!
    for rx in (198, 402):
        # Ceiling suspension strap + buckle
        s.append(rrect(rx - 18, 112, 36, 276, 8))
        s.append(rrect(rx - 28, 326, 56, 34, 8))
        # Large thick wooden gymnastic ring!
        s.append(oval(rx, 478, 114, 114))
        s.append(oval(rx, 478, 76, 76))
    # Decorative championship banner bar across top
    s.append(rrect(92, 106, 416, 34, 12))
    return s


def draw_59_surfboard_ocean_wave():
    s = []
    # Tall retro striped Surfboard standing upright in front of a rolling ocean wave & sun!
    # Radiant beach sun behind surfboard
    s.append(oval(432, 232, 72, 72))
    # Rolling ocean wave at base
    s.append(smooth_poly([(68, 668), (86, 545), (195, 495), (300, 545), (415, 495), (528, 545), (532, 668)]))
    # Classic pointed almond Surfboard standing tall in center!
    s.append(smooth_poly([
        (300, 118), (392, 245), (402, 435), (368, 635),
        (300, 658), (232, 635), (198, 435), (208, 245),
    ]))
    # Center stringer stripe & cool hibiscus flower decal on surfboard!
    s.append(line(300, 126, 300, 652, sw=8))
    s.append(line(208, 315, 392, 315, sw=7))
    s.append(line(212, 495, 388, 495, sw=7))
    for i in range(5):
        a = math.radians(i * 72)
        s.append(oval(300 + 36 * math.cos(a), 405 + 36 * math.sin(a), 24, 24))
    s.append(oval(300, 405, 18, 18))
    return s


def draw_60_kayak_paddle_adventure():
    s = []
    # Sporty river Kayak floating on rapids with double-bladed paddle crossed across!
    # Rippling river water waves below kayak
    for wy in (572, 628):
        pts = catmull_open([(68, wy), (178, wy - 20), (300, wy + 20), (422, wy - 20), (532, wy)])
        for i in range(len(pts) - 1):
            s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=8))
    # Double-bladed kayak paddle angled diagonally behind cockpit!
    s.append(line(126, 178, 474, 526, sw=12))
    s.append(rot_oval(118, 172, 74, 34, 45))
    s.append(rot_oval(482, 532, 74, 34, 45))
    # Sleek double-pointed Kayak hull + oval cockpit coaming!
    s.append(smooth_poly([
        (68, 458), (186, 388), (414, 388), (532, 458),
        (456, 542), (144, 542),
    ]))
    s.append(oval(300, 432, 92, 36))
    s.append(line(112, 488, 488, 488, sw=7))
    return s


# ===========================================================================
# 61–70: GUITARS & STRINGS
# ===========================================================================

def draw_61_rock_electric_guitar():
    s = []
    # Iconic rockstar Electric Guitar with sharp twin-cutaway body, pickups & headstock!
    # Tall fretboard neck & tuning peg headstock
    s.append(rrect(274, 186, 52, 232, 8))
    s.append(poly([(256, 112), (344, 126), (332, 198), (268, 198)]))
    for py in (134, 162, 188):
        s.append(oval(246, py, 10, 10))
        s.append(oval(354, py, 10, 10))
    # Frets along neck
    for fy in (226, 268, 312, 355):
        s.append(line(274, fy, 326, fy, sw=6))
    # Sculpted rock electric guitar body with sharp horns!
    s.append(smooth_poly([
        (268, 412), (192, 352), (156, 422), (188, 502), (138, 588),
        (215, 672), (385, 672), (462, 588), (412, 502), (438, 412),
        (392, 368), (332, 412),
    ]))
    # Pickguard, humbucker pickups, bridge & volume knobs!
    s.append(rrect(246, 468, 108, 34, 10))
    s.append(rrect(246, 526, 108, 34, 10))
    s.append(rrect(246, 588, 108, 28, 8))
    s.append(oval(388, 568, 18, 18))
    s.append(oval(376, 616, 18, 18))
    return s


def draw_62_classic_acoustic_guitar():
    s = []
    # Warm figure-eight wooden Acoustic Guitar with central sound hole & 6 strings!
    # Headstock & neck
    s.append(rrect(264, 112, 72, 86, 14))
    s.append(rrect(278, 192, 44, 188, 6))
    for py in (128, 155, 182):
        s.append(oval(252, py, 10, 10))
        s.append(oval(348, py, 10, 10))
    # Classic curvy figure-8 acoustic body
    s.append(smooth_poly([
        (274, 345), (178, 362), (168, 442), (206, 495), (132, 568),
        (168, 668), (300, 682), (432, 668), (468, 568), (394, 495),
        (432, 442), (422, 362), (326, 345),
    ]))
    # Concentric rosette sound hole & wooden bridge!
    s.append(oval(300, 478, 64, 64))
    s.append(oval(300, 478, 46, 46))
    s.append(rrect(236, 578, 128, 34, 10))
    # 3 crisp center strings
    for sx in (286, 300, 314):
        s.append(line(sx, 192, sx, 578, sw=4))
    return s


def draw_63_cute_island_ukulele():
    s = []
    # Cheerful compact Hawaiian Ukulele decorated with tropical flower & music notes!
    # Headstock & short 4-peg neck
    s.append(rrect(262, 148, 76, 76, 16))
    s.append(rrect(278, 218, 44, 148, 6))
    for py in (168, 202):
        s.append(oval(248, py, 12, 12))
        s.append(oval(352, py, 12, 12))
    # Plump pear-shaped ukulele body!
    s.append(smooth_poly([
        (274, 355), (192, 385), (186, 465), (212, 505), (156, 578),
        (212, 668), (388, 668), (444, 578), (388, 505), (414, 465),
        (408, 385), (326, 355),
    ]))
    s.append(oval(300, 482, 54, 54))
    s.append(rrect(246, 572, 108, 30, 10))
    # Tropical flower tucked beside ukulele!
    for i in range(5):
        a = math.radians(i * 72)
        s.append(oval(446 + 34 * math.cos(a), 322 + 34 * math.sin(a), 24, 24))
    s.append(oval(446, 322, 18, 18))
    return s


def draw_64_concert_violin_bow():
    s = []
    # Elegant classical Violin with scroll headstock, twin f-holes, chin rest & crossed bow!
    # Violin bow angled diagonally behind violin
    s.append(line(106, 636, 488, 162, sw=9))
    s.append(line(124, 652, 502, 178, sw=5))
    # Scroll headstock & neck
    s.append(oval(300, 136, 28, 28))
    s.append(rrect(282, 158, 36, 176, 8))
    # Sculpted curved orchestral violin body with sharp C-bouts!
    s.append(smooth_poly([
        (278, 322), (178, 352), (168, 435), (222, 478), (152, 545),
        (182, 658), (300, 672), (418, 658), (448, 545), (378, 478),
        (432, 435), (422, 352), (322, 322),
    ]))
    # Tailpiece, bridge, chinrest & decorative f-hole curves!
    s.append(poly([(282, 532), (318, 532), (308, 658), (292, 658)]))
    s.append(rrect(262, 495, 76, 22, 6))
    s.append(oval(232, 622, 46, 28))
    s.append(arc(224, 488, 24, 52, -75, 150, sw=7))
    s.append(arc(376, 488, 24, 52, 105, 150, sw=7))
    return s


def draw_65_grand_upright_harp():
    s = []
    # Majestic golden Concert Pedal Harp with curved neck, carved pillar & shimmering strings!
    # Vertical ornate front pillar column on left
    s.append(rrect(128, 142, 44, 512, 16))
    s.append(oval(150, 138, 38, 32))
    # Pedestal base foot
    s.append(rrect(108, 626, 246, 48, 18))
    # Sweeping S-curved wooden harmonic neck arching right!
    neck = catmull_open([(156, 162), (288, 232), (412, 186), (488, 255)])
    s.append(poly(ribbon_pts(neck, [24, 24, 24, 20])))
    # Slanted acoustic soundbox rising from pedestal up to curved neck!
    s.append(poly([(278, 626), (452, 248), (506, 268), (348, 626)]))
    # Vertical musical harp strings spanning from curved neck to soundbox!
    for sx, top_y, bot_y in ((208, 202, 626), (252, 218, 626), (296, 222, 588), (340, 214, 502), (384, 202, 412), (428, 212, 322)):
        s.append(line(sx, top_y, sx, bot_y, sw=5))
    return s


def draw_66_banjo_country_strings():
    s = []
    # Cheerful circular-drum Country Banjo with tension brackets & long fretboard!
    # Headstock & long narrow neck
    s.append(rrect(264, 112, 72, 78, 14))
    s.append(rrect(280, 184, 40, 198, 6))
    # Giant round taut drumhead banjo resonator body!
    s.append(oval(300, 508, 168, 168))
    s.append(oval(300, 508, 134, 134))
    # Tension lugs around rim
    for i in range(12):
        a = math.radians(i * 30)
        s.append(oval(300 + 152 * math.cos(a), 508 + 152 * math.sin(a), 10, 10))
    # Bridge, tailpiece & 3 crisp strings!
    s.append(rrect(256, 542, 88, 24, 6))
    s.append(rrect(282, 622, 36, 46, 8))
    for sx in (288, 300, 312):
        s.append(line(sx, 186, sx, 622, sw=4))
    return s


def draw_67_guitar_amplifier_stack():
    s = []
    # Rock Concert Double-Stack Guitar Amplifier Cabinet with twin giant speakers & control dials!
    # Carrying handle on top
    s.append(arc(300, 148, 64, 34, 180, 180, sw=12))
    # Upper amp head unit with control knobs!
    s.append(rrect(108, 152, 384, 132, 22))
    s.append(rrect(134, 184, 332, 68, 12))
    for kx in (176, 232, 288, 344, 400):
        s.append(oval(kx, 218, 20, 20))
    # Lower big speaker cabinet with massive mesh speaker cone!
    s.append(rrect(94, 298, 412, 368, 26))
    s.append(rrect(122, 326, 356, 312, 18))
    s.append(oval(300, 482, 134, 134))
    s.append(oval(300, 482, 86, 86))
    s.append(oval(300, 482, 38, 38))
    return s


def draw_68_musical_treble_clef():
    s = []
    # Big joyful bold Treble Clef emblem surrounded by orbiting musical notes & stars!
    # Sweeping vertical S-spine of treble clef built from thick ribbon!
    cl = catmull_open([
        (268, 668), (318, 658), (312, 548), (288, 365),
        (268, 178), (326, 126), (368, 202), (242, 352),
        (192, 468), (288, 548), (392, 495), (378, 392), (288, 385), (252, 442),
    ])
    s.append(poly(ribbon_pts(cl, [18] * len(cl))))
    s.append(oval(246, 658, 28, 28))
    # Floating companion eighth notes & sparkle stars!
    for nx, ny in ((118, 232), (462, 265), (458, 568)):
        s.append(oval(nx, ny + 44, 24, 18))
        s.append(line(nx + 20, ny + 42, nx + 20, ny - 26, sw=8))
        s.append(line(nx + 20, ny - 26, nx + 54, ny - 10, sw=9))
    s.append(poly(star_pts(136, 532, 38, 16, 5, -90)))
    return s


def draw_69_electric_bass_guitar():
    s = []
    # Sleek funky 4-string Electric Bass Guitar tilted diagonally with thunderbolt strap!
    rad = math.radians(-30)
    ca, sa = math.cos(rad), math.sin(rad)

    def rpt(x, y):
        return (300 + x * ca - y * sa, 405 + x * sa + y * ca)

    # Angled fretboard neck & 4-peg bass headstock
    s.append(poly([rpt(-22, -268), rpt(22, -268), rpt(26, 22), rpt(-26, 22)]))
    s.append(poly([rpt(-38, -346), rpt(42, -326), rpt(28, -262), rpt(-26, -262)]))
    for py in (-326, -304, -282, -262):
        px, py2 = rpt(-46, py)
        s.append(oval(px, py2, 12, 12))
    # Rounded jazz bass body with offset waist!
    body_local = [
        (-28, 10), (-106, -34), (-132, 46), (-102, 118), (-148, 198),
        (-68, 272), (82, 268), (146, 178), (96, 108), (118, 22), (76, -16), (28, 16),
    ]
    s.append(smooth_poly([rpt(x, y) for x, y in body_local]))
    # Pickups & star badge on bass body
    px, py = rpt(0, 128)
    s.append(poly(star_pts(px, py, 48, 22, 5, -90)))
    return s


def draw_70_rock_pick_music_sheet():
    s = []
    # Sheet music page with bold beamed musical notes + giant decorated Guitar Pick in front!
    # Curled music sheet behind
    s.append(rrect(92, 138, 368, 432, 22))
    for sy in (212, 248, 284, 320, 356):
        s.append(line(124, sy, 428, sy, sw=5))
    # Big beamed double eighth-note pair dancing on sheet!
    s.append(oval(186, 336, 28, 22))
    s.append(oval(312, 312, 28, 22))
    s.append(line(210, 332, 210, 212, sw=8))
    s.append(line(336, 308, 336, 188, sw=8))
    s.append(poly([(206, 212), (340, 188), (340, 218), (206, 242)]))
    # Giant triangular rounded Guitar Pick overlapping lower-right!
    s.append(smooth_poly([
        (362, 362), (488, 392), (508, 512), (368, 672), (228, 512), (248, 392),
    ]))
    s.append(poly(bolt_pts(368, 502, 1.35)))
    return s


# ===========================================================================
# 71–80: DRUMS & INSTRUMENTS
# ===========================================================================

def draw_71_full_rock_drum_kit():
    s = []
    # Complete Rockstar Drum Set: Bass Kick Drum, Twin Toms, Snare & Overhead Crash Cymbals!
    # Tall cymbal stands & shimmering cymbals left & right!
    s.append(line(128, 222, 128, 658, sw=9))
    s.append(line(472, 222, 472, 658, sw=9))
    s.append(oval(128, 222, 92, 28))
    s.append(oval(472, 222, 92, 28))
    # Side floor tom & snare drum
    s.append(rrect(76, 442, 124, 152, 18))
    s.append(rrect(400, 442, 124, 152, 18))
    # Twin mounted upper rack toms
    s.append(rrect(182, 302, 108, 102, 18))
    s.append(rrect(310, 302, 108, 102, 18))
    # Massive front Bass Kick Drum with star logo!
    s.append(oval(300, 526, 146, 146))
    s.append(oval(300, 526, 116, 116))
    s.append(poly(star_pts(300, 526, 72, 32, 5, -90)))
    return s


def draw_72_marching_snare_drum():
    s = []
    # Classic Parade Marching Snare Drum with zig-zag tension ropes & crossed drumsticks!
    # Two crossed wooden drumsticks poised over top drumhead!
    s.append(poly([(106, 162), (132, 146), (402, 368), (382, 386)]))
    s.append(oval(392, 376, 22, 18))
    s.append(poly([(494, 162), (468, 146), (198, 368), (218, 386)]))
    s.append(oval(208, 376, 22, 18))
    # Cylindrical parade drum body + top/bottom rims!
    s.append(rrect(104, 345, 392, 272, 26))
    s.append(oval(300, 345, 196, 62))
    s.append(oval(300, 345, 162, 44))
    # Iconic triangular zig-zag parade drum lacing cords around shell!
    pts = [(104, 398), (156, 598), (204, 398), (252, 598), (300, 398), (348, 598), (396, 398), (444, 598), (496, 398)]
    for i in range(len(pts) - 1):
        s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=8))
    return s


def draw_73_shiny_brass_trumpet():
    s = []
    # Gleaming Jazz Brass Trumpet with flared bell, 3 piston valves & flying music notes!
    # Mouthpiece on left + main long leadpipe & looped tuning slide!
    s.append(poly([(72, 358), (118, 382), (118, 418), (72, 442)]))
    s.append(rrect(118, 386, 292, 28, 8))
    # Lower looped brass tubing loop
    s.append(rrect(192, 412, 182, 86, 38))
    s.append(rrect(222, 434, 122, 42, 18))
    # 3 vertical trumpet valve pistons + pearl buttons on top!
    for vx in (242, 282, 322):
        s.append(rrect(vx - 14, 342, 28, 152, 10))
        s.append(oval(vx, 336, 16, 12))
    # Giant flared brass trumpet bell on right!
    s.append(smooth_poly([(382, 386), (488, 286), (522, 298), (522, 502), (488, 514), (382, 414)]))
    s.append(oval(516, 400, 22, 104))
    # Musical notes bursting from trumpet bell!
    s.append(oval(478, 206, 22, 16))
    s.append(line(496, 204, 496, 138, sw=7))
    s.append(line(496, 138, 526, 152, sw=8))
    return s


def draw_74_jazz_curved_saxophone():
    s = []
    # Classic golden curved J-shaped Jazz Saxophone with flared bell & pearl keys!
    # Sweeping J-shaped brass saxophone tube built from thick ribbon!
    sax_cl = catmull_open([
        (156, 152), (242, 178), (258, 326), (262, 512),
        (322, 622), (412, 578), (438, 426),
    ])
    s.append(poly(ribbon_pts(sax_cl, [14, 22, 28, 38, 46, 52, 64])))
    # Flared bell opening oval at right!
    s.append(rot_oval(446, 392, 74, 36, 12))
    # Row of 5 shiny brass key buttons along body!
    for ky in (286, 345, 405, 465, 522):
        s.append(oval(258, ky, 18, 18))
    # Floating jazz musical notes & sparkles!
    s.append(poly(star_pts(448, 232, 38, 16, 5, -90)))
    s.append(oval(368, 255, 22, 16))
    s.append(line(386, 252, 386, 186, sw=7))
    return s


def draw_75_grand_piano_keys():
    s = []
    # Open-lid Concert Grand Piano with curved ebony body & crisp black-and-white keyboard!
    # Open angled piano lid propped up by lid stick!
    s.append(poly([(106, 312), (468, 148), (492, 182), (146, 342)]))
    s.append(line(412, 218, 412, 348, sw=8))
    # Sturdy grand piano legs + pedal lyre!
    s.append(rrect(112, 495, 42, 168, 10))
    s.append(rrect(446, 495, 42, 168, 10))
    s.append(rrect(268, 495, 64, 152, 10))
    # Piano cabinet & wide keyboard tray!
    s.append(rrect(86, 336, 428, 168, 24))
    s.append(rrect(108, 402, 384, 86, 10))
    # 8 crisp white piano keys + 5 sharp black keys!
    for i in range(1, 8):
        kx = 108 + i * 48
        s.append(line(kx, 402, kx, 488, sw=6))
    for idx in (0, 1, 3, 4, 5):
        bx = 140 + idx * 48
        s.append(rrect(bx, 402, 28, 52, 4))
    return s


def draw_76_rainbow_xylophone():
    s = []
    # Colorful 7-bar Kids' Rainbow Xylophone with wooden frame & twin round mallets!
    # Wooden trapezoid base rails underneath bars
    s.append(poly([(92, 265), (508, 326), (508, 578), (92, 638)]))
    # 7 graduated rounded xylophone tone bars (tallest left -> shortest right)!
    for i in range(7):
        bx = 104 + i * 58
        bh = 372 - i * 36
        by = 452 - bh / 2
        s.append(rrect(bx, by, 48, bh, 18))
        # Twin rivet pins on each tone bar!
        s.append(oval(bx + 24, by + 28, 8, 8))
        s.append(oval(bx + 24, by + bh - 28, 8, 8))
    # Two crossed xylophone mallets floating above!
    s.append(line(182, 198, 355, 138, sw=9))
    s.append(oval(172, 202, 26, 26))
    s.append(line(418, 198, 245, 138, sw=9))
    s.append(oval(428, 202, 26, 26))
    return s


def draw_77_handheld_tambourine():
    s = []
    # Festive wooden Handheld Tambourine ringed with 8 shiny metal jingle cymbal pairs!
    s.append(oval(300, 400, 226, 226))
    s.append(oval(300, 400, 152, 152))
    # Thumb grip cutout slot on bottom rim
    s.append(rrect(268, 568, 64, 34, 16))
    # 8 metal jingle pairs arranged evenly around wooden frame!
    for i in range(8):
        if i == 2:
            continue  # leave thumb slot clear at bottom
        a = math.radians(i * 45)
        jx, jy = 300 + 188 * math.cos(a), 400 + 188 * math.sin(a)
        s.append(oval(jx, jy, 28, 28))
        s.append(line(jx - 22, jy, jx + 22, jy, sw=5))
    # Musical rhythm star inside drumhead!
    s.append(poly(star_pts(300, 400, 86, 38, 6, -90)))
    return s


def draw_78_bongo_twin_drums():
    s = []
    # Pair of joined Latin Bongo Drums (small macho + larger hembra) with striped wood bodies!
    # Center wooden bridge joining twin bongos
    s.append(rrect(248, 412, 104, 64, 12))
    # Left smaller bongo drum
    s.append(poly([(106, 268), (274, 268), (248, 588), (132, 588)]))
    s.append(oval(190, 268, 84, 34))
    s.append(line(118, 412, 262, 412, sw=8))
    s.append(line(126, 512, 254, 512, sw=8))
    # Right larger bongo drum
    s.append(poly([(308, 232), (508, 232), (478, 618), (338, 618)]))
    s.append(oval(408, 232, 100, 40))
    s.append(line(322, 392, 494, 392, sw=8))
    s.append(line(332, 512, 484, 512, sw=8))
    return s


def draw_79_accordion_squeezebox():
    s = []
    # Cheerful Folk Accordion with pleated zig-zag bellows, piano keys & bass buttons!
    # Pleated accordion bellows in center!
    s.append(rrect(198, 212, 204, 382, 14))
    for bx in (232, 266, 300, 334, 368):
        s.append(line(bx, 212, bx, 594, sw=8))
    # Left bass-button box with circular pearl buttons!
    s.append(rrect(86, 178, 122, 448, 26))
    for row in range(4):
        for col in range(2):
            s.append(oval(124 + col * 42, 268 + row * 82, 16, 16))
    # Right treble keyboard box with vertical piano keys!
    s.append(rrect(392, 178, 122, 448, 26))
    for ky in (242, 305, 368, 431, 494, 557):
        s.append(line(426, ky, 514, ky, sw=7))
    for ky in (272, 335, 462, 525):
        s.append(rrect(426, ky - 14, 52, 28, 6))
    return s


def draw_80_concert_flute_notes():
    s = []
    # Sleek silver Concert Flute angled diagonally with round tone keys & dancing musical notes!
    rad = math.radians(-34)
    ca, sa = math.cos(rad), math.sin(rad)

    def rpt(x, y):
        return (300 + x * ca - y * sa, 412 + x * sa + y * ca)

    # Long slender cylindrical flute body
    s.append(poly([rpt(-268, -26), rpt(268, -26), rpt(268, 26), rpt(-268, 26)]))
    # Embouchure lip plate & 6 shiny tone-hole keys along flute!
    lx, ly = rpt(-192, 0)
    s.append(rot_oval(lx, ly, 34, 18, -34))
    for tx in (-92, -36, 20, 76, 132, 188):
        kx, ky = rpt(tx, 0)
        s.append(oval(kx, ky, 22, 22))
    # Dancing musical notes swirling above & below flute!
    for nx, ny in ((146, 222), (312, 178), (438, 545)):
        s.append(oval(nx, ny + 44, 24, 18))
        s.append(line(nx + 20, ny + 42, nx + 20, ny - 26, sw=8))
        s.append(line(nx + 20, ny - 26, nx + 54, ny - 10, sw=9))
    s.append(poly(star_pts(168, 568, 42, 18, 5, -90)))
    return s


# ===========================================================================
# 81–90: DANCE & STAGE STARS
# ===========================================================================

def draw_81_disco_mirror_ball():
    s = []
    # Sparkling Party Disco Mirror Ball suspended from ceiling with dazzling light stars!
    s.append(rrect(288, 92, 24, 118, 8))
    s.append(oval(300, 415, 208, 208))
    # Latitude & longitude disco mirror tile grid!
    for rx in (148, 86):
        s.append(oval(300, 415, rx, 208, fill="none", sw=7))
    s.append(line(300, 207, 300, 623, sw=7))
    for dy in (-124, -62, 0, 62, 124):
        hw = math.sqrt(max(1, 208 * 208 - dy * dy))
        s.append(line(300 - hw, 415 + dy, 300 + hw, 415 + dy, sw=7))
    # 4 huge sparkling light beams shooting off disco ball!
    for sx, sy, sr in ((102, 212, 42), (498, 212, 42), (102, 622, 38), (498, 622, 38)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 4, -90)))
    return s


def draw_82_classic_stage_microphone():
    s = []
    # Retro Chrome Rock-Star Stage Microphone with horizontal mesh grille & stand!
    # Weighted round floor stand base & tall vertical stand pole
    s.append(oval(300, 658, 128, 34))
    s.append(rrect(278, 472, 44, 182, 12))
    # U-shaped swivel cradle yoke
    s.append(arc(300, 392, 128, 112, 0, 180, sw=14))
    # Vintage capsule microphone grille head!
    s.append(rrect(206, 152, 188, 272, 92))
    # Classic horizontal chrome microphone grille vents!
    for gy in (212, 252, 292, 332, 372):
        s.append(line(208, gy, 392, gy, sw=8))
    s.append(rrect(284, 152, 32, 272, 8))
    # Musical sparkle accents!
    s.append(poly(star_pts(118, 222, 36, 15, 5, -90)))
    s.append(poly(star_pts(482, 222, 36, 15, 5, -90)))
    return s


def draw_83_spotlight_boombox_radio():
    s = []
    # Classic Retro 80s Street Boombox Stereo with carry handle, twin woofers & cassette deck!
    # Telescoping radio antenna extending diagonally
    s.append(line(446, 268, 512, 128, sw=8))
    s.append(oval(516, 122, 14, 14))
    # Sturdy top carry handle bridge
    s.append(rrect(168, 212, 264, 72, 22))
    s.append(rrect(202, 242, 196, 46, 14))
    # Giant rectangular boombox body!
    s.append(rrect(68, 278, 464, 332, 34))
    # Twin big round stereo speakers left & right
    for sx in (168, 432):
        s.append(oval(sx, 478, 86, 86))
        s.append(oval(sx, 478, 48, 48))
        s.append(oval(sx, 478, 18, 18))
    # Top frequency tuner dial window + center cassette player door!
    s.append(rrect(112, 308, 376, 56, 14))
    s.append(rrect(258, 405, 84, 146, 14))
    s.append(oval(282, 478, 16, 16))
    s.append(oval(318, 478, 16, 16))
    return s


def draw_84_studio_dj_turntable():
    s = []
    # Cool DJ Vinyl Record Turntable deck with spinning vinyl LP, tonearm & mixer sliders!
    s.append(rrect(68, 178, 464, 444, 32))
    # Giant spinning vinyl record platter on left!
    s.append(oval(252, 400, 156, 156))
    s.append(oval(252, 400, 114, 114, fill="none", sw=6))
    s.append(oval(252, 400, 62, 62))
    s.append(oval(252, 400, 16, 16, fill="#111111"))
    # Pivoting metal DJ tonearm on right!
    s.append(oval(462, 256, 36, 36))
    s.append(line(462, 256, 392, 468, sw=11))
    s.append(rrect(368, 456, 38, 52, 10))
    # Tempo slider fader & glowing start/stop buttons!
    s.append(rrect(448, 355, 34, 168, 10))
    s.append(rrect(436, 422, 58, 32, 8))
    s.append(rrect(98, 558, 72, 38, 10))
    return s


def draw_85_studio_headphones():
    s = []
    # Chunky Over-Ear DJ Studio Headphones with cushioned headband & sound wave arcs!
    # Wide cushioned curved headband arch!
    ho, hi = [], []
    for i in range(19):
        a = math.radians(180 + i * 10)
        ho.append((300 + 218 * math.cos(a), 415 + 245 * math.sin(a)))
    for i in range(18, -1, -1):
        a = math.radians(180 + i * 10)
        hi.append((300 + 166 * math.cos(a), 415 + 195 * math.sin(a)))
    s.append(poly(ho + hi))
    # Left & right thick padded oval earcups!
    for side in (-1, 1):
        ex = 300 + side * 192
        s.append(rrect(ex - 48, 378, 96, 212, 44))
        s.append(rrect(ex - 26 + side * 24, 412, 48, 144, 22))
    # Dancing music note & star centered inside headphones!
    s.append(oval(276, 512, 34, 26))
    s.append(line(306, 508, 306, 392, sw=10))
    s.append(line(306, 392, 358, 416, sw=11))
    return s


def draw_86_ballet_pointe_shoes():
    s = []
    # Pair of graceful Ballet Pointe Slippers with swirling satin ankle ribbons & bows!
    for side in (-1, 1):
        cx = 300 + side * 112
        # Swirling criss-cross satin ankle ribbons rising above shoe!
        s.append(line(cx - 42, 368, cx + 42, 212, sw=10))
        s.append(line(cx + 42, 368, cx - 42, 212, sw=10))
        s.append(rot_oval(cx - 32, 188, 42, 22, 20))
        s.append(rot_oval(cx + 32, 188, 42, 22, -20))
        s.append(oval(cx, 192, 18, 18))
        # Elegant tapered ballet pointe slipper silhouette!
        s.append(smooth_poly([
            (cx - 56, 362), (cx + 56, 362), (cx + 68, 526),
            (cx + 42, 658), (cx - 42, 658), (cx - 68, 526),
        ]))
        # Satin vamp opening oval
        s.append(oval(cx, 442, 42, 66))
    return s


def draw_87_breakdance_cap_sneakers():
    s = []
    # Hip-Hop Street Dancer Gear: Cool Flat-Brim Baseball Cap + High-Top Dance Sneaker!
    # Cool flat-brim snapback baseball cap at top!
    cap = [(136, 305)]
    for i in range(19):
        a = math.radians(180 + i * 10)
        cap.append((286 + 150 * math.cos(a), 305 + 156 * math.sin(a)))
    cap.append((436, 305))
    s.append(poly(cap))
    s.append(oval(286, 144, 18, 14))
    s.append(rrect(136, 288, 378, 42, 18))
    s.append(poly(star_pts(286, 232, 42, 18, 5, -90)))
    # Chunky high-top street-dance sneaker below!
    s.append(rrect(118, 608, 368, 48, 18))
    s.append(smooth_poly([(124, 608), (132, 408), (272, 408), (308, 486), (476, 526), (484, 608)]))
    s.append(poly(bolt_pts(238, 535, 0.72)))
    return s


def draw_88_pop_star_stage_spotlight():
    s = []
    # Grand Concert Stage framed by velvet curtains, twin overhead spotlights & giant center star!
    # Top lighting truss & twin theater spotlights
    s.append(rrect(68, 118, 464, 38, 12))
    s.append(poly([(136, 156), (186, 156), (298, 578), (82, 578)]))
    s.append(poly([(414, 156), (464, 156), (518, 578), (302, 578)]))
    # Draped stage curtains left & right
    s.append(smooth_poly([(68, 156), (172, 156), (146, 398), (112, 578), (68, 578)]))
    s.append(smooth_poly([(532, 156), (428, 156), (454, 398), (488, 578), (532, 578)]))
    # Curved wooden concert stage floor!
    s.append(oval(300, 612, 238, 68))
    # Giant radiant Pop Star emblem glowing center-stage!
    s.append(poly(star_pts(300, 398, 128, 54, 5, -90)))
    s.append(poly(star_pts(300, 398, 68, 28, 5, -90)))
    return s


def draw_89_karaoke_music_star():
    s = []
    # Wireless Handheld Karaoke Microphone shooting rainbow sound waves & stars!
    # Concentric wireless music wave arcs radiating from mic head
    s.append(arc(222, 272, 138, 138, 135, 135, sw=9))
    s.append(arc(222, 272, 178, 178, 145, 115, sw=8))
    # Tilted handheld cordless microphone!
    s.append(poly([(246, 332), (452, 608), (402, 646), (202, 368)]))
    # Power switch button on handle
    s.append(rot_oval(318, 472, 18, 34, -36))
    # Round mesh ball microphone grille at upper-left!
    s.append(oval(222, 272, 96, 96))
    s.append(line(152, 204, 292, 340, sw=12))
    # Dancing music stars around mic!
    s.append(poly(star_pts(446, 245, 52, 22, 5, -90)))
    s.append(poly(star_pts(146, 526, 44, 18, 5, -90)))
    return s


def draw_90_concert_ticket_megaphone():
    s = []
    # Cheering Stadium Megaphone bullhorn + VIP All-Access Concert Ticket below!
    # Stadium cheer Megaphone pointing right!
    s.append(rrect(162, 315, 52, 118, 18))
    s.append(poly([(106, 222), (456, 128), (456, 386), (106, 292)]))
    s.append(oval(456, 257, 28, 129))
    # Sound blast lines from megaphone
    s.append(line(496, 212, 538, 188, sw=8))
    s.append(line(498, 257, 544, 257, sw=8))
    s.append(line(496, 302, 538, 326, sw=8))
    # Scalloped VIP Concert Admission Ticket below!
    s.append(rrect(82, 472, 436, 178, 22))
    s.append(line(382, 472, 382, 650, sw=7))
    s.append(poly(star_pts(232, 562, 62, 26, 5, -90)))
    s.append(rrect(412, 512, 76, 98, 10))
    return s


# ===========================================================================
# 91–100: TROPHIES & MEDALS
# ===========================================================================

def draw_91_golden_champion_cup():
    s = []
    # Grand gleaming Champion Trophy Cup with twin scrolled handles, star emblem & marble base!
    # Twin elegant C-shaped trophy handles
    for side in (-1, 1):
        ho, hi = [], []
        for i in range(13):
            a = math.radians((-85 if side > 0 else 95) + i * 14)
            ho.append((300 + side * 142 + 96 * math.cos(a), 312 + 106 * math.sin(a)))
        for i in range(12, -1, -1):
            a = math.radians((-85 if side > 0 else 95) + i * 14)
            hi.append((300 + side * 142 + 62 * math.cos(a), 312 + 72 * math.sin(a)))
        s.append(poly(ho + hi))
    # Stepped wooden champion pedestal base + nameplate!
    s.append(rrect(162, 598, 276, 76, 14))
    s.append(rrect(206, 542, 188, 56, 12))
    s.append(rrect(218, 616, 164, 38, 8))
    # Trophy stem
    s.append(rrect(268, 452, 64, 96, 12))
    # Wide gleaming champion chalice cup bowl!
    s.append(smooth_poly([
        (146, 168), (454, 168), (432, 355), (368, 458), (232, 458), (168, 355),
    ]))
    s.append(rrect(134, 148, 332, 34, 14))
    # Giant golden star embossed on cup front!
    s.append(poly(star_pts(300, 312, 76, 34, 5, -90)))
    return s


def draw_92_first_place_star_medal():
    s = []
    # Olympic-style Championship Gold Medal hanging from a V-folded striped neck ribbon!
    # Striped V-shaped neck ribbon!
    s.append(poly([(136, 118), (232, 118), (326, 368), (242, 368)]))
    s.append(poly([(464, 118), (368, 118), (274, 368), (358, 368)]))
    # Metal ribbon clasp ring
    s.append(rrect(262, 326, 76, 36, 12))
    # Heavy circular gold winner medal with scalloped rim!
    s.append(oval(300, 508, 168, 168))
    s.append(oval(300, 508, 134, 134))
    # Giant 5-point winner star centered on medal!
    s.append(poly(star_pts(300, 508, 108, 46, 5, -90)))
    s.append(oval(300, 508, 34, 34))
    return s


def draw_93_victory_podium_123():
    s = []
    # Olympic 3-Tier Victory Podium (1st, 2nd, 3rd) crowned with giant trophy & fireworks!
    # 2nd place left block, 1st place tall center block, 3rd place right block
    s.append(rrect(76, 442, 152, 226, 14))
    s.append(rrect(224, 352, 152, 316, 14))
    s.append(rrect(372, 498, 152, 170, 14))
    # Big circular badges on each tier
    s.append(oval(152, 542, 42, 42))
    s.append(oval(300, 468, 52, 52))
    s.append(oval(448, 578, 38, 38))
    # Gleaming mini trophy resting atop 1st place podium!
    s.append(rrect(262, 315, 76, 38, 8))
    s.append(smooth_poly([(236, 192), (364, 192), (346, 286), (300, 318), (254, 286)]))
    # Confetti stars bursting above winner podium!
    s.append(poly(star_pts(152, 242, 42, 18, 5, -90)))
    s.append(poly(star_pts(448, 242, 42, 18, 5, -90)))
    s.append(poly(star_pts(300, 136, 34, 15, 5, -90)))
    return s


def draw_94_laurel_wreath_crown():
    s = []
    # Classical Olympic Victory Laurel Wreath framing a royal golden crown & star!
    # Left & right arching laurel branches with pairs of pointed olive leaves!
    for side in (-1, 1):
        for i in range(7):
            ang = math.radians((195 if side < 0 else -15) - side * i * 24)
            lx = 300 + 196 * math.cos(ang)
            ly = 415 + 196 * math.sin(ang)
            deg = math.degrees(ang)
            s.append(rot_oval(lx + 24 * math.cos(ang), ly + 24 * math.sin(ang), 42, 20, deg + side * 38))
            s.append(rot_oval(lx - 24 * math.cos(ang), ly - 24 * math.sin(ang), 38, 18, deg - side * 38))
    # Tied victory ribbon bow at bottom of wreath
    s.append(rot_oval(248, 616, 56, 28, 22))
    s.append(rot_oval(352, 616, 56, 28, -22))
    s.append(oval(300, 612, 26, 26))
    # Royal Champion Crown centered inside laurel wreath!
    s.append(poly([(192, 482), (172, 312), (242, 388), (300, 272), (358, 388), (428, 312), (408, 482)]))
    s.append(rrect(192, 472, 216, 44, 14))
    for cx, cy in ((172, 298), (300, 256), (428, 298)):
        s.append(oval(cx, cy, 18, 18))
    return s


def draw_95_superstar_award_ribbon():
    s = []
    # Classic Blue-Ribbon Prize Rosette with pleated scalloped petals & twin notched tails!
    # Twin long notched prize ribbon tails fluttering below!
    s.append(poly([(204, 442), (292, 442), (262, 678), (218, 636), (168, 678)]))
    s.append(poly([(308, 442), (396, 442), (432, 678), (382, 636), (338, 678)]))
    # 16-scallop pleated award rosette outer border!
    for i in range(16):
        a = math.radians(i * 22.5)
        s.append(oval(300 + 168 * math.cos(a), 322 + 168 * math.sin(a), 42, 42))
    s.append(oval(300, 322, 162, 162))
    s.append(oval(300, 322, 126, 126))
    s.append(poly(star_pts(300, 322, 98, 42, 5, -90)))
    return s


def draw_96_sparkling_champion_belt():
    s = []
    # Heavyweight Champion Title Belt with giant sculpted gold faceplate & side medallions!
    # Thick leather belt strap wrapping across canvas
    s.append(rrect(62, 336, 476, 138, 24))
    # Twin ornate side plates
    s.append(oval(142, 405, 58, 72))
    s.append(oval(458, 405, 58, 72))
    s.append(poly(star_pts(142, 405, 32, 14, 5, -90)))
    s.append(poly(star_pts(458, 405, 32, 14, 5, -90)))
    # Giant centerpiece diamond-crowned championship plate!
    s.append(smooth_poly([
        (300, 212), (412, 268), (432, 405), (398, 542),
        (300, 588), (202, 542), (168, 405), (188, 268),
    ]))
    s.append(oval(300, 405, 92, 92))
    s.append(poly(star_pts(300, 405, 72, 32, 5, -90)))
    return s


def draw_97_checkered_finish_flag():
    s = []
    # Pair of crossed Grand-Prix Checkered Racing Finish Flags with victory star!
    # Left pole & waving flag
    s.append(poly([(468, 658), (162, 152), (188, 138), (492, 642)]))
    s.append(poly([(176, 168), (382, 146), (428, 336), (262, 368)]))
    # Checkered grid lines on flag
    s.append(line(212, 232, 398, 208, sw=7))
    s.append(line(242, 302, 412, 276, sw=7))
    s.append(line(248, 162, 318, 356, sw=7))
    s.append(line(318, 154, 376, 346, sw=7))
    # Right pole crossing behind + victory wreath star at base!
    s.append(poly([(132, 658), (438, 152), (412, 138), (108, 642)]))
    s.append(oval(300, 558, 78, 78))
    s.append(poly(star_pts(300, 558, 54, 24, 5, -90)))
    return s


def draw_98_olympic_torch_flame():
    s = []
    # Gleaming Games Torch blazing with a dramatic multi-layered flame!
    # Tall outer golden flame & inner white-hot flame tongue!
    s.append(smooth_poly([
        (212, 378), (168, 268), (232, 212), (242, 262), (300, 118),
        (358, 258), (382, 206), (432, 278), (388, 378),
    ]))
    s.append(smooth_poly([(256, 378), (246, 286), (300, 202), (354, 286), (344, 378)]))
    # Flared ornate torch bowl + tapered handle!
    s.append(poly([(178, 368), (422, 368), (386, 442), (214, 442)]))
    s.append(rrect(218, 438, 164, 34, 12))
    s.append(poly([(242, 472), (358, 472), (326, 672), (274, 672)]))
    s.append(line(252, 542, 348, 542, sw=7))
    s.append(line(262, 608, 338, 608, sw=7))
    return s


def draw_99_school_sports_pennant():
    s = []
    # Classic triangular Varsity Sports Team Pennant Flag on wooden pole with stripes & star!
    # Wooden flagpole & finial ball on left
    s.append(rrect(104, 146, 32, 532, 12))
    s.append(oval(120, 138, 28, 28))
    # Big crisp triangular sports pennant flag!
    s.append(poly([(136, 178), (526, 342), (136, 506)]))
    # Vertical varsity trim stripe & twin stripes near hoist
    s.append(line(198, 204, 198, 480, sw=10))
    s.append(line(232, 218, 232, 466, sw=10))
    # Giant team star badge on pennant!
    s.append(poly(star_pts(326, 342, 74, 32, 5, -90)))
    # Hanging decorative tassels on pole!
    s.append(oval(118, 578, 22, 22))
    return s


def draw_100_confetti_champion_star():
    s = []
    # Grand Celebration Superstar Trophy Badge bursting with happy face, crown & party confetti!
    # Crown perched happily atop giant superstar!
    s.append(poly([(228, 198), (212, 112), (264, 152), (300, 98), (336, 152), (388, 112), (372, 198)]))
    # Giant adorable Champion Superstar!
    s.append(poly(star_pts(300, 425, 226, 108, 5, -90)))
    # Cheerful superstar smile face!
    s.extend(eye(256, 398, 22, 2, -1))
    s.extend(eye(344, 398, 22, -2, -1))
    s.append(arc(300, 442, 42, 26, 15, 150, sw=8))
    # Party confetti triangles, circles & sparkles all around!
    for cx, cy in ((108, 192), (492, 192), (96, 568), (504, 568)):
        s.append(oval(cx, cy, 24, 24))
    for rx, ry in ((146, 268), (454, 268), (156, 622), (444, 622)):
        s.append(poly(reg_poly(rx, ry, 24, 3, rx)))
    return s


ACTION_BUNDLE_PART_2 = [
    ("Swimmer Goggles & Cap", "Swimming & Gymnastics", draw_51_swimmer_goggles_cap),
    ("Pool Lifebuoy Swim Ring", "Swimming & Gymnastics", draw_52_lifebuoy_swim_ring),
    ("Diving Springboard & Pool", "Swimming & Gymnastics", draw_53_diving_springboard_pool),
    ("Gymnastic Ribbon Swirl", "Swimming & Gymnastics", draw_54_gymnastic_ribbon_swirl),
    ("Balance Beam Gymnast", "Swimming & Gymnastics", draw_55_balance_beam_gymnast),
    ("Gymnastics Pommel Horse", "Swimming & Gymnastics", draw_56_pommel_vault_horse),
    ("Fitness Skipping Jump Rope", "Swimming & Gymnastics", draw_57_jump_rope_fitness),
    ("Olympic Still Rings", "Swimming & Gymnastics", draw_58_olympic_gymnastic_rings),
    ("Tropical Wave Surfboard", "Swimming & Gymnastics", draw_59_surfboard_ocean_wave),
    ("River Kayak & Paddle", "Swimming & Gymnastics", draw_60_kayak_paddle_adventure),
    ("Rockstar Electric Guitar", "Guitars & Strings", draw_61_rock_electric_guitar),
    ("Classic Acoustic Guitar", "Guitars & Strings", draw_62_classic_acoustic_guitar),
    ("Hawaiian Island Ukulele", "Guitars & Strings", draw_63_cute_island_ukulele),
    ("Concert Violin & Bow", "Guitars & Strings", draw_64_concert_violin_bow),
    ("Grand Upright Pedal Harp", "Guitars & Strings", draw_65_grand_upright_harp),
    ("Country String Banjo", "Guitars & Strings", draw_66_banjo_country_strings),
    ("Rock Guitar Amplifier Stack", "Guitars & Strings", draw_67_guitar_amplifier_stack),
    ("Musical Treble Clef & Notes", "Guitars & Strings", draw_68_musical_treble_clef),
    ("Funky Electric Bass Guitar", "Guitars & Strings", draw_69_electric_bass_guitar),
    ("Rock Guitar Pick & Sheet", "Guitars & Strings", draw_70_rock_pick_music_sheet),
    ("Full Rockstar Drum Kit", "Drums & Instruments", draw_71_full_rock_drum_kit),
    ("Parade Marching Snare Drum", "Drums & Instruments", draw_72_marching_snare_drum),
    ("Shiny Jazz Brass Trumpet", "Drums & Instruments", draw_73_shiny_brass_trumpet),
    ("Curved Jazz Saxophone", "Drums & Instruments", draw_74_jazz_curved_saxophone),
    ("Concert Grand Piano Keys", "Drums & Instruments", draw_75_grand_piano_keys),
    ("Rainbow Kids Xylophone", "Drums & Instruments", draw_76_rainbow_xylophone),
    ("Festive Jingle Tambourine", "Drums & Instruments", draw_77_handheld_tambourine),
    ("Twin Latin Bongo Drums", "Drums & Instruments", draw_78_bongo_twin_drums),
    ("Folk Squeezebox Accordion", "Drums & Instruments", draw_79_accordion_squeezebox),
    ("Silver Concert Flute", "Drums & Instruments", draw_80_concert_flute_notes),
    ("Sparkling Disco Mirror Ball", "Dance & Stage Stars", draw_81_disco_mirror_ball),
    ("Retro Stage Microphone", "Dance & Stage Stars", draw_82_classic_stage_microphone),
    ("Retro Street Boombox Stereo", "Dance & Stage Stars", draw_83_spotlight_boombox_radio),
    ("Studio DJ Vinyl Turntable", "Dance & Stage Stars", draw_84_studio_dj_turntable),
    ("Over-Ear DJ Headphones", "Dance & Stage Stars", draw_85_studio_headphones),
    ("Ballet Pointe Slippers", "Dance & Stage Stars", draw_86_ballet_pointe_shoes),
    ("Street Dancer Cap & Sneaker", "Dance & Stage Stars", draw_87_breakdance_cap_sneakers),
    ("Concert Stage Spotlights", "Dance & Stage Stars", draw_88_pop_star_stage_spotlight),
    ("Wireless Karaoke Star Mic", "Dance & Stage Stars", draw_89_karaoke_music_star),
    ("Cheer Megaphone & VIP Ticket", "Dance & Stage Stars", draw_90_concert_ticket_megaphone),
    ("Golden Champion Trophy Cup", "Trophies & Medals", draw_91_golden_champion_cup),
    ("First-Place Star Gold Medal", "Trophies & Medals", draw_92_first_place_star_medal),
    ("Victory Podium 1-2-3", "Trophies & Medals", draw_93_victory_podium_123),
    ("Olympic Laurel Crown Wreath", "Trophies & Medals", draw_94_laurel_wreath_crown),
    ("Superstar Award Rosette", "Trophies & Medals", draw_95_superstar_award_ribbon),
    ("Champion Heavyweight Belt", "Trophies & Medals", draw_96_sparkling_champion_belt),
    ("Checkered Finish Flags", "Trophies & Medals", draw_97_checkered_finish_flag),
    ("Blazing Sports Torch", "Trophies & Medals", draw_98_olympic_torch_flame),
    ("Varsity Sports Team Pennant", "Trophies & Medals", draw_99_school_sports_pennant),
    ("Crowned Champion Superstar", "Trophies & Medals", draw_100_confetti_champion_star),
]


def main():
    all_drawings = ACTION_BUNDLE_PART_1 + ACTION_BUNDLE_PART_2
    assert len(all_drawings) == 100, f"Expected 100 unique drawings, got {len(all_drawings)}"
    titles = [t for t, _, _ in all_drawings]
    assert len(set(titles)) == 100, "Duplicate title detected in Bundle 11!"

    folder = os.path.join("bundles", "bundle-11")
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
        item_id = f"b11_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        render_tasks.append((out_png, shapes))
        manifest_items.append({
            "id": item_id,
            "title": title,
            "category": category,
            "imageUrl": f"{RAW_BASE}/bundle-11/images/{file_name}",
        })
        recipes.append({
            "id": item_id,
            "title": title,
            "category": category,
            "shapes": shapes,
        })

    print(f"Rendering all {len(render_tasks)} unique Superheroes, Sports & Music PNGs for Bundle 11...", flush=True)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, render_tasks))

    bundle_title = "Color Fill Bundle 11: Superheroes, Sports & Music Stars"
    bundle_subtitle = "100 Truly Unique Action Drawings • 10 Active Themes"
    bundle_desc = (
        "100 completely unique superhero, sports & music star coloring pages — Flying Kid Heroes, "
        "Captain Star Shield, Cricket Bats & Soccer Goals, Basketball & Tennis, Bicycles & Skates, "
        "Swimming & Gymnastics, Electric Guitars, Drum Kits, Disco & DJ Gear, and Champion Trophies! Zero repeats."
    )

    manifest = {
        "bundleId": "color-fill-bundle-11",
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
        "## Complete Superheroes, Sports & Music Collection (100 Unique Drawings)",
        "",
    ]
    for item in manifest_items:
        readme_lines.append(f"- `{item['id']}` — **{item['title']}** ({item['category']})")
    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines) + "\n")

    recipe_asset = os.path.join("app", "src", "main", "assets", "bundle_11_recipes.json")
    os.makedirs(os.path.dirname(recipe_asset), exist_ok=True)
    with open(recipe_asset, "w", encoding="utf-8") as f:
        json.dump({"items": recipes}, f, separators=(",", ":"))

    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    preview_urls = [
        f"{RAW_BASE}/bundle-11/images/b11_001.png",
        f"{RAW_BASE}/bundle-11/images/b11_021.png",
        f"{RAW_BASE}/bundle-11/images/b11_061.png",
        f"{RAW_BASE}/bundle-11/images/b11_091.png",
    ]
    for entry in catalog.get("bundles", []):
        if entry.get("id") == "color-fill-bundle-11":
            entry["title"] = bundle_title
            entry["subtitle"] = bundle_subtitle
            entry["description"] = bundle_desc
            entry["itemCount"] = 100
            entry["version"] = 2
            entry["status"] = "ready"
            entry["previewUrls"] = preview_urls
            break

    catalog["version"] = max(catalog.get("version", 8), 9)
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    print("Successfully rendered all 100 truly unique Superheroes, Sports & Music drawings in Bundle 11!")


if __name__ == "__main__":
    main()
