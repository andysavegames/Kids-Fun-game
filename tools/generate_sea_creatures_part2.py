#!/usr/bin/env python3
"""
Generates Sea Creatures Part 2 (50 more truly unique marine species, #51-#100)
and merges them with Part 1 (#1-#50) so Color Fill Bundle 7: Sea Creatures
contains 100 completely distinct, hand-crafted 600x800 ocean species!
"""

import json
import math
import os
from concurrent.futures import ThreadPoolExecutor

from generate_sea_creatures_part1 import (
    RAW_BASE,
    SEA_CREATURES_PART_1,
    arc,
    bubbles,
    catmull_open,
    eye,
    line,
    oval,
    poly,
    reg_poly,
    render_png,
    ribbon_pts,
    rot_oval,
    rrect,
    smooth_poly,
    star_pts,
    water_waves,
)


# ---------------------------------------------------------------------------
# 50 Brand-New Unique Sea Creature Generators (#51 - #100)
# ---------------------------------------------------------------------------

def draw_51_humpback_whale():
    # Breaching vertically out of waves with extra-long scalloped knobbly flippers & pleated belly
    s = []
    # Huge splash waves at bottom
    s.append(smooth_poly([(55, 655), (145, 575), (218, 635), (300, 588), (382, 635), (455, 575), (545, 655), (545, 735), (55, 735)]))
    # Extra-long wing-like scalloped pectoral flippers sweeping out left & right
    s.append(smooth_poly([(205, 365), (95, 315), (48, 368), (82, 418), (195, 445)]))
    s.append(smooth_poly([(395, 365), (505, 315), (552, 368), (518, 418), (405, 445)]))
    # Breaching arched vertical humpback torso
    s.append(smooth_poly([
        (205, 195), (300, 108), (395, 195), (415, 395),
        (368, 615), (232, 615), (185, 395)
    ]))
    # Pleated throat groove panel on chest
    s.append(smooth_poly([(228, 225), (372, 225), (368, 495), (300, 538), (232, 495)]))
    for lx in (256, 285, 315, 344):
        s.append(line(lx, 245, lx, 505, sw=5))
    # Knobbly bumps on snout + joyful breaching eyes
    for kx in (252, 300, 348):
        s.append(oval(kx, 148, 12, 9))
    s.extend(eye(232, 215, 13, -1, -1))
    s.extend(eye(368, 215, 13, 1, -1))
    s.extend(bubbles([(102, 225, 14), (498, 225, 14), (155, 165, 10), (445, 165, 10)]))
    return s


def draw_52_sperm_whale():
    # Unmistakable massive square blocky head, slender toothed lower jaw & ridged back
    s = []
    # Tall diagonal spout from front-left blowhole
    s.append(arc(118, 225, 45, 75, 195, 95, sw=7))
    s.extend(bubbles([(78, 162, 13), (125, 142, 11)]))
    # Wide triangular tail flukes
    s.append(smooth_poly([(462, 422), (552, 338), (558, 398), (508, 445), (558, 498), (538, 545), (455, 465)]))
    # Massive square-block head tapering sharply into slender ridged tail stock
    s.append(smooth_poly([
        (58, 325), (72, 278), (255, 275), (375, 325), (478, 422),
        (478, 455), (355, 495), (255, 505), (92, 478), (55, 425)
    ]))
    # Distinct narrow underslung lower jaw + small tooth pegs
    s.append(poly([(105, 475), (242, 482), (235, 515), (112, 498)]))
    for tx in (132, 158, 184, 210):
        s.append(poly([(tx - 5, 488), (tx, 472), (tx + 5, 488)]))
    # Back dorsal hump ridges
    for rx in (335, 368, 398):
        s.append(oval(rx, 342 + (rx - 335) * 0.65, 14, 10))
    # Stubby paddle flipper & small eye
    s.append(rot_oval(275, 505, 42, 24, 24))
    s.extend(eye(215, 412, 14, -2, 0))
    return s


def draw_53_whale_shark():
    # Giant flat-nosed filter feeder covered in signature checkerboard grid & polka dots!
    s = []
    # Tall shark dorsal + sweeping tail
    s.append(smooth_poly([(278, 325), (325, 222), (372, 335)]))
    s.append(smooth_poly([(458, 412), (558, 285), (528, 428), (548, 535), (458, 455)]))
    # Huge wide flat-front filter-feeder body
    s.append(smooth_poly([
        (52, 412), (78, 345), (265, 318), (435, 368), (482, 425),
        (482, 452), (415, 495), (245, 512), (72, 482)
    ]))
    # Wide front mouth opening & 5 gill slits
    s.append(arc(92, 442, 42, 22, -20, 140, sw=7))
    for gx in (198, 210, 222, 234, 246):
        s.append(line(gx, 415, gx, 468, sw=5))
    # Signature whale-shark vertical light stripes + constellation polka dots!
    for sx in (265, 312, 358, 402):
        s.append(line(sx, 336, sx, 445, sw=5))
    for dx, dy in [
        (165, 362), (218, 352), (288, 355), (335, 362), (382, 378),
        (288, 405), (335, 412), (382, 422), (425, 415)
    ]:
        s.append(oval(dx, dy, 10, 10))
    # Broad pectoral fin & eye near front corner
    s.append(smooth_poly([(215, 478), (275, 588), (332, 568), (282, 475)]))
    s.extend(eye(118, 392, 13, -2, 0))
    return s


def draw_54_tiger_shark():
    # Sleek blunt-nosed reef shark with bold vertical tiger stripes marching down its upper back
    s = []
    # Dorsal & asymmetric tail
    s.append(smooth_poly([(245, 335), (298, 215), (355, 342)]))
    s.append(smooth_poly([(458, 408), (558, 275), (522, 422), (542, 525), (455, 452)]))
    # Sleek shark body with blunt rounded snout
    s.append(smooth_poly([
        (62, 402), (105, 342), (275, 325), (425, 368),
        (478, 422), (478, 445), (398, 488), (232, 502), (88, 465)
    ]))
    # Bold vertical tiger stripes along upper back (closed colorable bands!)
    stripe_xs = [205, 245, 285, 325, 365, 402]
    for idx, sx in enumerate(stripe_xs):
        h = 92 - idx * 7
        s.append(poly([(sx, 336 + idx * 5), (sx + 18, 336 + idx * 5), (sx + 12, 336 + idx * 5 + h), (sx + 4, 336 + idx * 5 + h)]))
    # Pectoral fin, gills, grin & eye
    s.append(smooth_poly([(225, 468), (278, 575), (322, 558), (285, 468)]))
    for gx in (185, 196, 207):
        s.append(line(gx, 412, gx - 4, 452, sw=5))
    s.append(arc(115, 442, 38, 18, 10, 145, sw=7))
    s.extend(eye(128, 385, 14, -2, 0))
    return s


def draw_55_thresher_shark():
    # Iconic shark with extraordinarily long scythe-shaped whip upper tail fin arching overhead!
    s = []
    # Ultra-long sweeping whip-like scythe upper tail arching back over the whole body!
    cl = [(445, 445), (522, 385), (548, 285), (495, 182), (378, 138), (242, 148), (142, 185)]
    s.append(poly(ribbon_pts(cl, [24, 22, 19, 16, 13, 9, 4])))
    # Small lower tail lobe
    s.append(poly([(445, 465), (495, 535), (458, 542), (425, 482)]))
    # Dorsal fin
    s.append(smooth_poly([(245, 378), (282, 288), (325, 385)]))
    # Compact sleek shark torso
    s.append(smooth_poly([
        (68, 442), (125, 382), (275, 372), (415, 412),
        (458, 448), (445, 478), (345, 515), (188, 522), (82, 482)
    ]))
    # Long graceful pectoral fin & big round pelagic eye
    s.append(smooth_poly([(198, 492), (245, 612), (295, 598), (255, 492)]))
    s.extend(eye(135, 425, 18, -2, 0))
    s.append(arc(105, 468, 28, 14, 15, 140, sw=6))
    return s


def draw_56_goblin_shark():
    # Deep-sea oddity with long protruding trowel nose blade above a jutting fang jaw
    s = []
    # Long flat protruding trowel-blade snout sticking far forward
    s.append(poly([(198, 355), (38, 372), (48, 398), (195, 398)]))
    # Jutting extendable upper & lower toothy jaws tucked underneath the long nose
    s.append(smooth_poly([(115, 412), (225, 405), (225, 498), (122, 488), (175, 452)]))
    for tx in (135, 158, 180):
        s.append(poly([(tx - 5, 412), (tx, 438), (tx + 5, 412)]))
        s.append(poly([(tx - 5, 488), (tx, 462), (tx + 5, 488)]))
    # Two rounded dorsal fins + long horizontal shark tail
    s.append(rot_oval(305, 325, 34, 24, -18))
    s.append(rot_oval(388, 348, 28, 20, -12))
    s.append(smooth_poly([(452, 415), (562, 345), (548, 438), (452, 468)]))
    # Deep-sea shark torso
    s.append(smooth_poly([
        (175, 365), (295, 338), (435, 385), (475, 428),
        (465, 465), (355, 512), (215, 515), (175, 445)
    ]))
    # Pectoral fin, gills & small deep-sea eye
    s.append(rot_oval(278, 518, 48, 26, 28))
    for gx in (225, 236, 247, 258):
        s.append(line(gx, 412, gx - 3, 458, sw=5))
    s.extend(eye(192, 385, 12, -2, 0))
    return s


def draw_57_vampire_squid():
    # Domed deep-sea cephalopod with cute ear fins & dramatic scalloped webbed umbrella cloak!
    s = []
    # Cute rounded ear-like mantle fins on top sides
    s.append(rot_oval(172, 232, 58, 28, -28))
    s.append(rot_oval(428, 232, 58, 28, 28))
    # Dramatic scalloped webbed cloak connecting all 8 arms like a vampire cape!
    s.append(smooth_poly([
        (185, 385), (72, 545), (128, 615), (185, 565), (238, 655),
        (300, 602), (362, 655), (415, 565), (472, 615), (528, 545), (415, 385)
    ]))
    # 6 distinct arm ribs radiating down the webbed cloak
    for tx, ty in [(128, 608), (185, 562), (238, 648), (362, 648), (415, 562), (472, 608)]:
        s.append(line(300, 415, tx, ty, sw=7))
    # Bulbous deep-sea mantle head
    s.append(smooth_poly([
        (185, 388), (178, 245), (235, 148), (300, 128),
        (365, 148), (422, 245), (415, 388), (300, 428)
    ]))
    # Glowing photophore spots on mantle & big expressive deep-sea eyes
    for px, py in [(245, 212), (300, 185), (355, 212)]:
        s.append(oval(px, py, 14, 14))
    s.extend(eye(245, 325, 28, 2, 0))
    s.extend(eye(355, 325, 28, -2, 0))
    return s


def draw_58_cuttlefish():
    # Plump oval camouflager with wavy ruffled border skirt fin, zebra waves & bunched arms
    s = []
    # Wavy ruffled continuous side skirt fin around mantle
    ctrl = []
    for i in range(26):
        ang = 2.0 * math.pi * i / 26.0
        wob = 1.08 if i % 2 == 0 else 0.94
        ctrl.append((300 + 188 * wob * math.cos(ang), 342 + 215 * wob * math.sin(ang)))
    s.append(smooth_poly(ctrl, steps=3))
    # Compact bunched tentacles sweeping downward
    for idx, bx in enumerate((228, 256, 285, 315, 344, 372)):
        sway = (idx - 2.5) * 18
        s.append(poly(ribbon_pts([(bx, 545), (bx + sway * 0.6, 635), (bx + sway, 712)], [14, 11, 5])))
    # Main plump cuttlefish mantle
    s.append(oval(300, 338, 148, 182))
    # Zebra camouflage wave bands across mantle
    for wy in (245, 308, 372, 432):
        s.append(arc(255, wy, 48, 20, 180, 180, sw=7))
        s.append(arc(345, wy, 48, 20, 0, 180, sw=7))
    # Head base + signature W-shaped eyes!
    s.append(oval(300, 522, 108, 62))
    s.append(oval(245, 518, 26, 22))
    s.append(oval(355, 518, 26, 22))
    s.append(poly([(228, 515), (238, 526), (245, 516), (252, 526), (262, 515)], fill="none", sw=6))
    s.append(poly([(338, 515), (348, 526), (355, 516), (362, 526), (372, 515)], fill="none", sw=6))
    return s


def draw_59_dumbo_octopus():
    # Adorable chubby deep-sea octopus with big flapping elephant-ear fins on head & stubby webbed skirt
    s = []
    # Huge flapping Dumbo elephant-ear fins on both sides of head!
    s.append(smooth_poly([(205, 255), (72, 178), (52, 275), (125, 342), (205, 325)]))
    s.append(smooth_poly([(395, 255), (528, 178), (548, 275), (475, 342), (395, 325)]))
    # Inner ear ovals for extra colorability
    s.append(rot_oval(128, 268, 48, 26, -15))
    s.append(rot_oval(472, 268, 48, 26, 15))
    # Chubby domed bell body flaring into cute scalloped webbed skirt of stubby arms
    s.append(smooth_poly([
        (185, 345), (195, 205), (300, 152), (405, 205), (415, 345),
        (488, 535), (432, 595), (375, 558), (332, 615), (300, 575),
        (268, 615), (225, 558), (168, 595), (112, 535)
    ]))
    # Cute blush cheeks, wide eyes & tiny happy smile
    s.append(oval(218, 425, 22, 14))
    s.append(oval(382, 425, 22, 14))
    s.extend(eye(252, 382, 24, 2, 0))
    s.extend(eye(348, 382, 24, -2, 0))
    s.append(arc(300, 412, 22, 14, 15, 150, sw=7))
    s.extend(bubbles([(135, 122, 14), (465, 122, 14), (300, 92, 11)]))
    return s


def draw_60_portuguese_man_o_war():
    # Floating sailboat gas bladder crest riding on waves with ruffled ridge sail & tangled tentacles
    s = []
    # Long trailing stinging tentacles streaming below waterline
    xs = [155, 205, 258, 312, 368, 422]
    for idx, bx in enumerate(xs):
        ln = 245 + (idx % 3) * 58
        pts = [(bx, 395), (bx + 26 * (-1 if idx % 2 else 1), 395 + ln * 0.35),
               (bx - 24 * (-1 if idx % 2 else 1), 395 + ln * 0.7), (bx + 15, 395 + ln)]
        s.append(poly(ribbon_pts(pts, [10, 8, 6, 3])))
    # Waterline surface waves
    s.extend(water_waves(395, amp=15, count=5))
    # Tall ruffled translucent crest sail on top of bladder
    s.append(smooth_poly([
        (145, 285), (178, 145), (242, 178), (300, 118),
        (362, 178), (425, 145), (458, 285)
    ]))
    # Sail crest vertical pleats
    for sx in (215, 265, 315, 365, 412):
        s.append(line(sx, 175, sx - 8, 285, sw=6))
    # Floating banana/boat-shaped pneumatophore gas float
    s.append(smooth_poly([
        (82, 345), (155, 268), (300, 258), (455, 272),
        (522, 345), (465, 398), (300, 408), (135, 398)
    ]))
    s.append(arc(300, 348, 165, 32, 185, 170, sw=6))
    return s


def draw_61_box_jellyfish():
    # Tall cube/box-shaped translucent bell (distinctly square!) with 4 corner tentacle clusters
    s = []
    # 4 corner pedalia clusters of long streaming tentacles
    for cx in (165, 215, 385, 435):
        for off in (-12, 0, 12):
            bx = cx + off
            pts = [(bx, 412), (bx + off * 1.4, 525), (bx - off * 1.2, 635), (bx + off, 738)]
            s.append(poly(ribbon_pts(pts, [7, 5, 4, 2])))
    # 4 corner muscular pedalia bases
    for px in (165, 215, 385, 435):
        s.append(oval(px, 412, 22, 28))
    # Distinctly SQUARE / CUBE rounded box bell
    s.append(rrect(135, 112, 330, 295, r=42))
    # 3D inner cube translucent facets so it clearly reads as a BOX jellyfish
    s.append(rrect(175, 148, 250, 218, r=24))
    s.append(line(145, 125, 182, 155, sw=6))
    s.append(line(455, 125, 418, 155, sw=6))
    s.append(line(145, 392, 182, 362, sw=6))
    s.append(line(455, 392, 418, 362, sw=6))
    # Inner glowing cross-canal & cute eyes
    s.extend(eye(252, 268, 16, 2, 0))
    s.extend(eye(348, 268, 16, -2, 0))
    s.append(arc(300, 298, 24, 14, 15, 150, sw=6))
    return s


def draw_62_sea_slug_nudibranch():
    # Ornate ruffled-skirt nudibranch crawling on rock with twin horned antennae & gill flower plume!
    s = []
    # Reef rock base
    s.append(smooth_poly([(65, 588), (205, 545), (415, 548), (542, 595), (518, 675), (85, 675)]))
    # Feathery blooming gill flower plume on rear back!
    for i in range(7):
        ang = math.radians(-155 + i * 22)
        px = 415 + 78 * math.cos(ang)
        py = 385 + 78 * math.sin(ang)
        s.append(rot_oval(415 + 48 * math.cos(ang), 385 + 48 * math.sin(ang), 42, 16, math.degrees(ang)))
    # Twin horned rhinophore antennae on front head
    s.append(poly(ribbon_pts([(155, 385), (125, 315), (92, 265)], [14, 11, 7])))
    s.append(poly(ribbon_pts([(192, 378), (185, 305), (168, 252)], [14, 11, 7])))
    # Ruffled wavy mantle skirt along lower body
    s.append(smooth_poly([
        (72, 535), (125, 505), (178, 545), (235, 502), (295, 548),
        (355, 502), (415, 548), (475, 505), (528, 542), (485, 588), (115, 588)
    ]))
    # Smooth arched slug torso
    s.append(smooth_poly([
        (95, 515), (125, 385), (255, 338), (405, 358),
        (495, 458), (485, 535), (112, 535)
    ]))
    # Bold nudibranch decorative ovals & spots
    for sx, sy, rx, ry in [(232, 415, 34, 22), (328, 405, 38, 24), (285, 472, 28, 18), (392, 468, 26, 18)]:
        s.append(oval(sx, sy, rx, ry))
    s.extend(eye(145, 452, 13, -2, 0))
    return s


def draw_63_giant_clam():
    # Massive zigzag-fluted heavy bivalve shell with thick wavy ruffled mantle peeking between teeth!
    s = []
    # Heavy sculpted bottom fluted shell with bold vertical ribs
    s.append(smooth_poly([
        (78, 415), (145, 595), (300, 655), (455, 595), (522, 415),
        (468, 445), (415, 402), (358, 448), (300, 398), (242, 448), (185, 402), (132, 445)
    ]))
    for rx in (155, 225, 300, 375, 445):
        s.append(line(rx, 438, 300 + (rx - 300) * 0.55, 632, sw=7))
    # Upper interlocking zigzag shell lid slightly opened
    s.append(smooth_poly([
        (82, 345), (165, 212), (300, 178), (435, 212), (518, 345),
        (468, 378), (415, 332), (358, 382), (300, 328), (242, 382), (185, 332), (132, 378)
    ]))
    for rx in (165, 232, 300, 368, 435):
        s.append(line(rx, 342, 300 + (rx - 300) * 0.55, 198, sw=7))
    # Thick wavy ruffled iridescent mantle lip peeking out across the zigzag mouth!
    s.append(smooth_poly([
        (95, 385), (155, 355), (218, 395), (285, 352), (352, 395),
        (418, 352), (485, 392), (508, 418), (445, 438), (378, 415),
        (300, 442), (222, 415), (155, 438), (92, 415)
    ]))
    # Decorative mantle spots
    for mx in (165, 245, 325, 405):
        s.append(oval(mx, 395, 16, 10))
    return s


def draw_64_sea_cucumber():
    # Plump cylindrical seabed cucumber studded with blunt papillae bumps & feathery feeding crown
    s = []
    # Seabed sand line
    s.extend(water_waves(568, amp=12, count=5))
    # Feathery feeding tentacle crown blooming at front-left mouth!
    for i in range(7):
        ang = math.radians(115 + i * 22)
        cx = 115 + 68 * math.cos(ang)
        cy = 445 + 68 * math.sin(ang)
        s.append(rot_oval(cx, cy, 36, 13, math.degrees(ang)))
    # Top row of blunt cone papillae bumps along spine
    for px, py in [(185, 368), (248, 348), (315, 345), (382, 355), (445, 375)]:
        s.append(poly([(px - 18, py + 28), (px, py - 22), (px + 18, py + 28)]))
    # Plump gently curved sausage-like cucumber torso
    s.append(smooth_poly([
        (115, 418), (185, 362), (335, 355), (485, 388),
        (528, 458), (492, 535), (335, 552), (165, 538), (112, 482)
    ]))
    # Rows of soft rounded body bumps (great to color in bright contrasting dots!)
    for bx, by in [
        (205, 425), (278, 412), (355, 415), (432, 432),
        (235, 488), (315, 492), (395, 492), (465, 482)
    ]:
        s.append(oval(bx, by, 18, 14))
    return s


def draw_65_brittle_star():
    # Small crisp circular disc radiating 5 ultra-slender long sinuous whip-like fringed arms!
    s = []
    cx, cy = 300, 405
    # 5 ultra-slender curving whip arms with tiny side fringe spines
    for arm in range(5):
        base_ang = math.radians(-90 + arm * 72)
        perp = base_ang + math.pi / 2.0
        pts = []
        for k in range(6):
            r = 52 + k * 42
            wiggle = 26 * math.sin(k * 1.15)
            x = cx + r * math.cos(base_ang) + wiggle * math.cos(perp)
            y = cy + r * math.sin(base_ang) + wiggle * math.sin(perp)
            pts.append((x, y))
        s.append(poly(ribbon_pts(pts, [13, 10, 8, 6, 4, 2])))
        # Tiny fringe tick lines along arm
        for k in (1, 2, 3, 4):
            px, py = pts[k]
            s.append(line(px - 16 * math.cos(perp), py - 16 * math.sin(perp),
                          px + 16 * math.cos(perp), py + 16 * math.sin(perp), sw=4))
    # Small crisp circular central disc + inner pentagon
    s.append(oval(cx, cy, 62, 62))
    s.append(poly(reg_poly(cx, cy, 38, 5, start_deg=-90)))
    return s


def draw_66_feather_star():
    # Graceful marine crinoid lily: 9 arching fern-like feathered plume arms fanning from clawed base
    s = []
    # Clawed cirri anchoring legs on reef rock
    s.append(smooth_poly([(155, 655), (300, 625), (445, 655), (465, 725), (135, 725)]))
    for lx in (215, 255, 345, 385):
        s.append(poly([(300, 565), (lx, 625), (lx - 12 if lx < 300 else lx + 12, 668), (300, 592)]))
    # 9 graceful arching fern-like feathered plume arms fanning up like a peacock fountain!
    for i in range(9):
        spread = (i - 4) * 52
        top_x = 300 + spread * 1.15
        top_y = 148 + abs(i - 4) * 34
        mid_x = 300 + spread * 0.55
        mid_y = 355 + abs(i - 4) * 14
        pts = [(300, 545), (mid_x, mid_y), (top_x, top_y)]
        s.append(poly(ribbon_pts(pts, [12, 10, 5])))
        # Feathery pinnule leaf pairs along each arm
        cl = catmull_open(pts, steps=3)
        for k in (2, 4, 6):
            px, py = cl[min(k, len(cl) - 1)]
            s.append(rot_oval(px - 16, py, 16, 7, -30))
            s.append(rot_oval(px + 16, py, 16, 7, 30))
    # Central flower calyx cup
    s.append(smooth_poly([(242, 515), (358, 515), (338, 588), (262, 588)]))
    return s


def draw_67_brain_coral():
    # Close-up giant spherical brain coral boulder covered in bold maze-like winding channels
    s = []
    # Seabed stones flanking base
    s.append(oval(115, 608, 62, 34))
    s.append(oval(485, 608, 62, 34))
    # Giant spherical coral dome
    s.append(oval(300, 425, 222, 208))
    # Interconnected looping maze channels (closed plump pill ribbons for joyful coloring!)
    s.append(rrect(175, 285, 118, 44, r=22))
    s.append(rrect(318, 285, 112, 44, r=22))
    s.append(rrect(128, 355, 138, 46, r=23))
    s.append(rrect(288, 355, 178, 46, r=23))
    s.append(rrect(118, 425, 185, 46, r=23))
    s.append(rrect(325, 425, 155, 46, r=23))
    s.append(rrect(155, 495, 145, 44, r=22))
    s.append(rrect(322, 495, 128, 44, r=22))
    s.append(rrect(225, 558, 152, 40, r=20))
    s.extend(bubbles([(112, 188, 16), (488, 192, 14), (455, 142, 10)]))
    return s


def draw_68_tube_sponge_colony():
    # Organ-pipe cluster of 6 tall vertical hollow sea sponges with round crater rims at top
    s = []
    # Coral rock anchor base
    s.append(smooth_poly([(85, 625), (245, 578), (385, 585), (518, 632), (495, 718), (105, 718)]))
    # 6 tubes of varying heights & widths (back row first, front row after)
    tubes = [
        (165, 255, 74, 375),
        (300, 152, 88, 465),
        (435, 225, 78, 405),
        (115, 365, 66, 275),
        (235, 308, 76, 325),
        (375, 328, 74, 305),
    ]
    for cx, top_y, w, h in tubes:
        # Hollow cylinder body
        s.append(rrect(cx - w / 2, top_y, w, h, r=w * 0.42))
        # Wide elliptical crater opening at top
        s.append(oval(cx, top_y + 16, w * 0.46, 18))
        s.append(oval(cx, top_y + 16, w * 0.25, 9))
        # Sponge texture pores along side
        s.append(oval(cx - w * 0.14, top_y + h * 0.35, 8, 12))
        s.append(oval(cx + w * 0.15, top_y + h * 0.62, 9, 13))
    s.extend(bubbles([(298, 102, 14), (432, 168, 12), (168, 198, 11)]))
    return s


def draw_69_giant_kelp_forest():
    # Swaying underwater kelp stalks lined with round gas floats & ruffled leaf blades
    s = []
    # Seabed sand mounds
    s.append(smooth_poly([(45, 675), (195, 628), (385, 645), (555, 625), (555, 735), (45, 735)]))
    # 3 tall swaying kelp stems
    stalks = [
        [(155, 665), (128, 505), (178, 345), (145, 165)],
        [(305, 665), (338, 495), (278, 325), (318, 125)],
        [(448, 665), (422, 515), (472, 355), (438, 185)],
    ]
    for idx, pts in enumerate(stalks):
        s.append(poly(ribbon_pts(pts, [12, 10, 8, 6])))
        cl = catmull_open(pts, steps=3)
        for k, side in [(2, -1), (4, 1), (6, -1), (8, 1)]:
            px, py = cl[min(k, len(cl) - 1)]
            # Round gas-bladder pneumatocyst float at base of each leaf!
            s.append(oval(px + side * 18, py, 14, 14))
            # Long graceful ruffled kelp blade leaf
            s.append(rot_oval(px + side * 66, py - 12, 48, 18, side * -18))
    s.extend(bubbles([(225, 225, 14), (385, 255, 12), (248, 145, 10)]))
    return s


def draw_70_blue_tang():
    # Classic oval surgeonfish with signature palette-shaped shoulder swoosh & sharp tail spine
    s = []
    # Bright triangular wedge tail
    s.append(poly([(428, 385), (542, 315), (542, 495), (428, 425)]))
    # Continuous arched dorsal & anal fin bands
    s.append(smooth_poly([(155, 318), (288, 255), (415, 322), (402, 365), (175, 355)]))
    s.append(smooth_poly([(175, 492), (295, 555), (415, 488), (402, 452), (185, 458)]))
    # Oval streamlined body
    s.append(oval(278, 405, 178, 112))
    # Signature artist-palette swoosh marking across upper back & eye!
    s.append(smooth_poly([
        (142, 378), (218, 322), (345, 325), (418, 388),
        (365, 412), (268, 368), (195, 415)
    ]))
    # Oval accent spot inside palette ring
    s.append(oval(285, 412, 44, 28))
    # Sharp scalpel tail spine + side fin + eye
    s.append(oval(432, 405, 20, 8))
    s.append(rot_oval(228, 452, 42, 22, 24))
    s.extend(eye(158, 378, 16, -2, 0))
    s.append(arc(118, 418, 20, 14, 10, 145, sw=6))
    return s


def draw_71_yellow_butterflyfish():
    # Disc-shaped coral fish with pointed tweezer snout, vertical eye-mask bar & big tail false-eye spot
    s = []
    # Delicate fan tail
    s.append(smooth_poly([(425, 382), (528, 322), (538, 408), (528, 492), (425, 432)]))
    # Rounded tall dorsal & anal fins
    s.append(smooth_poly([(188, 295), (315, 225), (432, 315), (415, 378)]))
    s.append(smooth_poly([(205, 515), (325, 578), (432, 495), (415, 438)]))
    # Rounded disc body + pointed tweezer snout sticking left
    s.append(smooth_poly([
        (65, 405), (142, 372), (215, 278), (355, 272),
        (438, 405), (355, 538), (215, 532), (142, 438)
    ]))
    # Vertical bandit eye-mask band across face
    s.append(poly([(165, 315), (205, 292), (205, 518), (165, 495)]))
    # Diagonal decorative butterfly stripes
    for dy in (-45, 0, 45):
        s.append(line(225, 345 + dy, 355, 315 + dy, sw=6))
    # Iconic large bullseye false-eye ocellus spot near rear dorsal!
    s.append(oval(362, 338, 34, 34))
    s.append(oval(362, 338, 16, 16))
    s.extend(eye(185, 385, 16, -2, 0))
    return s


def draw_72_rainbow_parrotfish():
    # Stout reef fish with fused parrot-like curved beak, big scalloped scale arcs & squared tail
    s = []
    # Squared-off wide paddle tail
    s.append(poly([(435, 375), (545, 318), (532, 408), (545, 498), (435, 442)]))
    # Long continuous dorsal & anal fins
    s.append(rrect(195, 268, 225, 55, r=24))
    s.append(rrect(258, 488, 162, 52, r=24))
    # Stout oval parrotfish body
    s.append(oval(285, 405, 175, 108))
    # Distinct fused curved parrot-like beak mouth at nose!
    s.append(smooth_poly([(85, 385), (128, 365), (138, 405), (92, 408)]))
    s.append(smooth_poly([(92, 412), (138, 408), (132, 442), (96, 432)]))
    # Big overlapping decorative rainbow scale arcs
    for col in (235, 285, 335, 385):
        for row in (358, 405, 452):
            s.append(arc(col, row, 22, 22, -75, 150, sw=6))
    # Side fin & eye
    s.append(rot_oval(222, 435, 44, 24, 18))
    s.extend(eye(168, 372, 16, -2, 0))
    return s


def draw_73_regal_triggerfish():
    # Diamond-shaped fish with upright trigger dorsal spine on crown & geometric belly stripes
    s = []
    # Upright iconic trigger spine locked on top of forehead!
    s.append(poly([(235, 295), (275, 175), (305, 285)]))
    s.append(poly([(302, 288), (398, 245), (428, 345), (345, 355)]))
    # Rear ventral fin + fan tail
    s.append(poly([(302, 522), (398, 565), (428, 465), (345, 455)]))
    s.append(smooth_poly([(435, 385), (538, 332), (542, 408), (538, 482), (435, 432)]))
    # Angular diamond triggerfish body
    s.append(smooth_poly([
        (78, 412), (185, 295), (315, 278), (448, 388),
        (448, 425), (315, 535), (185, 515)
    ]))
    # Bold geometric Picasso-style diagonal belly stripes
    for sx in (195, 242, 288, 335):
        s.append(line(sx, 415, sx + 38, 515, sw=8))
    # High-set eye with bridle bar & plump lips
    s.append(poly([(188, 315), (225, 305), (225, 395), (188, 395)]))
    s.extend(eye(208, 348, 17, -2, 0))
    s.append(oval(92, 412, 18, 12))
    return s


def draw_74_horned_boxfish():
    # Quirky rectangular armored cowfish with twin cute horns on forehead & hexagonal plates!
    s = []
    # Two adorable cow-like horns sticking forward from top of forehead!
    s.append(poly([(135, 322), (55, 272), (138, 352)]))
    s.append(poly([(155, 308), (85, 248), (168, 335)]))
    # Long rectangular broom-like tail
    s.append(rrect(448, 368, 92, 74, r=18))
    # Tiny dorsal & anal fins
    s.append(rot_oval(372, 292, 28, 18, -30))
    s.append(rot_oval(372, 518, 28, 18, 30))
    # Distinctly BOXY rectangular armored carapace torso!
    s.append(rrect(128, 312, 328, 188, r=42))
    # Honeycomb hexagonal armor plates on boxfish side
    for hx, hy in [(258, 378), (322, 378), (386, 378), (290, 434), (354, 434)]:
        s.append(poly(reg_poly(hx, hy, 32, 6, start_deg=30)))
    # Side fin, puckered mouth & big curious eye
    s.append(rot_oval(205, 435, 34, 22, 15))
    s.extend(eye(175, 365, 20, -3, 0))
    s.append(oval(124, 442, 16, 12))
    return s


def draw_75_porcupinefish():
    # Wide-eyed oval puffer cousin covered in extra-long swept-back needle quills & big cheeky smile
    s = []
    # Swept-back long needle quills radiating backward from top, back & bottom
    for i in range(11):
        ang = math.radians(-125 + i * 25)
        bx = 300 + 165 * math.cos(ang)
        by = 415 + 125 * math.sin(ang)
        # Sweep tips slightly right/backward like porcupine quills!
        tx = bx + 68 * math.cos(ang * 0.7) + 22
        ty = by + 68 * math.sin(ang * 0.7)
        s.append(poly([(bx - 9, by - 9), (tx, ty), (bx + 9, by + 9)]))
    # Tail fin
    s.append(smooth_poly([(455, 392), (545, 345), (552, 415), (545, 485), (455, 438)]))
    # Oval plump porcupinefish body
    s.append(oval(292, 415, 175, 132))
    # Belly curve & spotted back
    s.append(arc(292, 455, 145, 65, 10, 160, sw=7))
    for sx, sy in [(255, 335), (328, 328), (395, 355), (365, 405)]:
        s.append(oval(sx, sy, 18, 13))
    # Extra-large expressive eyes & wide cheeky grin
    s.extend(eye(178, 378, 28, -3, 0))
    s.append(arc(158, 442, 38, 22, 5, 145, sw=7))
    s.append(rot_oval(252, 445, 42, 24, 20))
    return s


def draw_76_barracuda():
    # Ultra-long slender silver pike torpedo predator with jutting fang lower jaw & rear twin fins
    s = []
    # Twin far-back triangular fins (classic pike/barracuda layout!)
    s.append(poly([(335, 362), (378, 288), (402, 368)]))
    s.append(poly([(345, 452), (388, 522), (408, 448)]))
    # Sharp deeply forked V-tail
    s.append(poly([(468, 395), (558, 315), (518, 412), (558, 505), (468, 428)]))
    # Ultra-long narrow torpedo body with sharp pointed snout
    s.append(smooth_poly([
        (45, 405), (145, 365), (365, 358), (485, 398),
        (485, 425), (365, 458), (145, 455), (52, 432)
    ]))
    # Jutting lower fang jaw & jagged teeth
    s.append(line(52, 418, 162, 424, sw=7))
    for tx in (76, 98, 120, 142):
        s.append(poly([(tx - 5, 418), (tx, 436), (tx + 5, 418)]))
    # Vertical dark chevron bars along slender flank
    for bx in (205, 242, 278, 315, 352, 388, 425):
        s.append(line(bx, 368, bx - 8, 408, sw=6))
    s.extend(eye(148, 392, 14, -2, 0))
    return s


def draw_77_sailfish():
    # Ocean speedster crowned by a towering billowing ribbed dorsal sail spanning its entire back!
    s = []
    # ENORMOUS towering ribbed sail dorsal fin (the defining sailfish feature!)
    s.append(smooth_poly([
        (215, 398), (205, 165), (305, 118), (415, 175), (445, 398)
    ]))
    # Sail fin ribs & decorative spots
    for rx in (255, 305, 355, 402):
        s.append(line(rx, 155 + abs(rx - 305) * 0.25, rx, 398, sw=6))
    for sx, sy in [(278, 225), (332, 205), (382, 238), (282, 295), (338, 285), (382, 315)]:
        s.append(oval(sx, sy, 12, 12))
    # Long pointed spear bill
    s.append(poly([(205, 425), (42, 438), (205, 452)]))
    # Deeply forked sickle tail
    s.append(smooth_poly([(465, 435), (558, 338), (522, 448), (558, 558), (465, 462)]))
    # Sleek hydrodynamic body
    s.append(smooth_poly([
        (185, 438), (235, 392), (385, 398), (482, 438),
        (482, 458), (385, 495), (235, 492)
    ]))
    # Swept pectoral & pelvic streamer fins + eye
    s.append(smooth_poly([(245, 485), (295, 592), (328, 578), (285, 482)]))
    s.extend(eye(232, 432, 14, -2, 0))
    return s


def draw_78_bluefin_tuna():
    # Muscular football-shaped ocean cruiser with row of tiny sawtooth tail finlets & crescent tail
    s = []
    # Row of 5 tiny sawtooth finlets above & below tail peduncle (signature tuna anatomy!)
    for fx in (368, 390, 412, 434, 454):
        s.append(poly([(fx - 8, 358 + (fx - 368) * 0.35), (fx, 336 + (fx - 368) * 0.35), (fx + 8, 362 + (fx - 368) * 0.35)]))
        s.append(poly([(fx - 8, 468 - (fx - 368) * 0.35), (fx, 492 - (fx - 368) * 0.35), (fx + 8, 464 - (fx - 368) * 0.35)]))
    # Tall swept first & second dorsal fins + anal fin
    s.append(poly([(215, 318), (255, 248), (305, 315)]))
    s.append(poly([(315, 318), (345, 265), (365, 332)]))
    s.append(poly([(325, 502), (355, 562), (372, 492)]))
    # Crisp crescent moon tail
    s.append(smooth_poly([(468, 395), (558, 285), (528, 415), (558, 545), (468, 435)]))
    # Thick muscular football-shaped torpedo body
    s.append(smooth_poly([
        (58, 415), (145, 325), (285, 305), (405, 358),
        (482, 405), (482, 425), (405, 472), (285, 522), (145, 502)
    ]))
    # Curved flank sheen band + curved pectoral fin + eye
    s.append(arc(265, 425, 155, 42, 185, 170, sw=6))
    s.append(smooth_poly([(212, 435), (312, 468), (302, 495), (208, 468)]))
    s.extend(eye(135, 392, 15, -2, 0))
    return s


def draw_79_leaping_salmon():
    # Classic leaping salmon arcing gracefully above a waterfall splash with spotted back & kype jaw
    s = []
    # Waterfall splash waves below
    s.extend(water_waves(612, amp=22, count=4))
    s.extend(bubbles([(145, 558, 12), (285, 545, 15), (438, 565, 13)]))
    # Dorsal, small adipose fin, and fan tail
    s.append(smooth_poly([(268, 275), (318, 212), (355, 285)]))
    s.append(oval(402, 322, 16, 12))
    s.append(smooth_poly([(448, 395), (542, 345), (522, 435), (548, 512), (432, 445)]))
    # Arched leaping salmon body curving up and over
    s.append(smooth_poly([
        (72, 445), (125, 335), (245, 268), (378, 295),
        (468, 405), (435, 445), (345, 385), (225, 385), (128, 475)
    ]))
    # Salmon back spots + gill plate + hooked spawning jaw
    for sx, sy in [(215, 305), (268, 295), (322, 312), (368, 342)]:
        s.append(oval(sx, sy, 10, 8))
    s.append(arc(165, 395, 24, 48, -65, 130, sw=6))
    s.append(rot_oval(222, 425, 42, 20, 42))
    s.extend(eye(128, 395, 14, -2, 0))
    s.append(line(75, 448, 122, 442, sw=6))
    return s


def draw_80_sea_bream():
    # High-arched oval reef fish with spiky crown dorsal fin & neat crisscross scale diamond pattern
    s = []
    # Spiky serrated crown dorsal fin running along upper arch
    s.append(poly([
        (185, 318), (205, 255), (228, 288), (255, 238), (282, 278),
        (312, 238), (338, 282), (368, 255), (398, 332)
    ]))
    # Lower anal fin & forked tail
    s.append(smooth_poly([(278, 502), (345, 565), (412, 488)]))
    s.append(smooth_poly([(438, 388), (542, 318), (508, 408), (542, 498), (438, 428)]))
    # High-arched oval body
    s.append(oval(275, 408, 178, 118))
    # Crisp gill cover curve + neat diamond scale lattice on flank
    s.append(arc(185, 408, 34, 78, -65, 130, sw=7))
    for d in (-35, 0, 35):
        s.append(line(245 + d, 335, 335 + d, 475, sw=5))
        s.append(line(335 + d, 335, 245 + d, 475, sw=5))
    s.append(rot_oval(215, 455, 42, 20, 22))
    s.extend(eye(148, 378, 16, -2, 0))
    s.append(arc(112, 422, 20, 14, 10, 145, sw=6))
    return s


def draw_81_electric_eel():
    # Long undulating serpentine eel surrounded by dramatic crackling zigzag lightning bolts!
    s = []
    # 4 crisp zigzag lightning bolt icons crackling around the eel!
    bolts = [
        [(135, 155), (178, 155), (155, 205), (195, 205), (138, 278), (155, 225), (122, 225)],
        [(425, 145), (468, 145), (445, 195), (485, 195), (428, 268), (445, 215), (412, 215)],
        [(95, 515), (138, 515), (115, 565), (155, 565), (98, 638), (115, 585), (82, 585)],
        [(435, 525), (478, 525), (455, 575), (495, 575), (438, 648), (455, 595), (422, 595)],
    ]
    for b in bolts:
        s.append(poly(b))
    # Long thick undulating S-wave eel body
    cl = [
        (108, 368), (185, 315), (278, 325), (345, 405),
        (295, 488), (218, 515), (265, 595), (378, 622), (488, 588)
    ]
    s.append(poly(ribbon_pts(cl, [34, 34, 32, 30, 28, 26, 22, 16, 8])))
    # Rounded head + bright cheek glow + smile
    s.append(oval(105, 368, 48, 38))
    s.extend(eye(92, 355, 13, -2, 0))
    s.append(arc(88, 382, 22, 12, 10, 145, sw=6))
    return s


def draw_82_garden_eel_trio():
    # Three whimsical slender spotted garden eels poking upright out of sandy ocean-floor burrows!
    s = []
    # Sandy seabed floor
    s.append(smooth_poly([(45, 625), (205, 595), (405, 602), (555, 628), (555, 735), (45, 735)]))
    # 3 burrows + 3 swaying upright spotted eels of different heights & tilts!
    eel_specs = [
        ([(145, 638), (138, 525), (168, 415), (138, 305)], (135, 298), -1),
        ([(302, 628), (288, 475), (322, 325), (295, 185)], (292, 178), 1),
        ([(455, 638), (468, 535), (432, 435), (462, 338)], (465, 332), 1),
    ]
    for pts, (hx, hy), dir_x in eel_specs:
        # Burrow hole ring
        s.append(oval(pts[0][0], pts[0][1], 42, 16))
        # Slender swaying eel body
        s.append(poly(ribbon_pts(pts, [20, 19, 18, 17])))
        # Cute spotted bands along body
        cl = catmull_open(pts, steps=3)
        for k in (3, 6, 8):
            px, py = cl[min(k, len(cl) - 1)]
            s.append(oval(px, py, 9, 7))
        # Cute eel head & wide eye
        s.append(oval(hx + dir_x * 12, hy, 28, 22))
        s.extend(eye(hx + dir_x * 16, hy - 4, 10, dir_x * 2, 0))
        s.append(arc(hx + dir_x * 22, hy + 8, 12, 8, 15, 140, sw=5))
    s.extend(bubbles([(212, 232, 13), (385, 245, 15)]))
    return s


def draw_83_spotted_eagle_ray():
    # Sleek sharp-angled delta-winged eagle ray with protruding duck-bill snout & ringed snow spots
    s = []
    # Ultra-long needle tail + small dorsal fin at tail root
    s.append(poly([(288, 472), (312, 472), (305, 755), (300, 772), (295, 755)]))
    s.append(oval(300, 502, 16, 22))
    # Protruding rounded duck-bill snout head (classic eagle ray silhouette!)
    s.append(oval(300, 182, 46, 68))
    # Sharp pointed angular delta wings sweeping dramatically outward
    s.append(poly([
        (300, 195), (425, 255), (562, 345), (445, 455),
        (300, 495), (155, 455), (38, 345), (175, 255)
    ]))
    # Snow-like ocelli rings & spots scattered across both delta wings
    for sx, sy, sr in [
        (175, 338, 18), (242, 315, 20), (358, 315, 20), (425, 338, 18),
        (125, 355, 14), (475, 355, 14), (215, 398, 18), (385, 398, 18),
        (300, 368, 22), (300, 435, 18)
    ]:
        s.append(oval(sx, sy, sr, sr))
    s.extend(eye(268, 188, 14, -2, -2))
    s.extend(eye(332, 188, 14, 2, -2))
    return s


def draw_84_guitarfish():
    # Unmistakable banjo/guitar-shaped flat ray with wide violin front body & thick shark-finned tail!
    s = []
    # Pelvic fins midway down tail
    s.append(smooth_poly([(245, 488), (155, 535), (185, 582), (258, 558)]))
    s.append(smooth_poly([(355, 488), (445, 535), (415, 582), (342, 558)]))
    # Shark-like caudal tail at bottom
    s.append(smooth_poly([(282, 678), (225, 755), (300, 728), (375, 755), (318, 678)]))
    # Iconic guitar/banjo-shaped silhouette: pointed nose + broad rounded wings + thick tapered tail
    s.append(smooth_poly([
        (300, 78), (415, 205), (482, 335), (435, 448), (348, 492),
        (325, 695), (275, 695), (252, 492), (165, 448), (118, 335), (185, 205)
    ]))
    # Two dorsal fin ovals along centerline + spine ridge
    s.append(line(300, 175, 300, 685, sw=7))
    s.append(oval(300, 542, 18, 32))
    s.append(oval(300, 622, 15, 26))
    # Wing markings & paired top eyes
    s.append(oval(218, 355, 36, 48))
    s.append(oval(382, 355, 36, 48))
    s.extend(eye(262, 232, 15, 0, -2))
    s.extend(eye(338, 232, 15, 0, -2))
    return s


def draw_85_leatherback_turtle():
    # Giant streamlined teardrop-shell turtle with 5 raised longitudinal ridges (no hex scutes!) & huge wings
    s = []
    # Extra-long sweeping wing-like front flippers
    s.append(smooth_poly([(205, 305), (65, 212), (45, 285), (115, 385), (195, 392)]))
    s.append(smooth_poly([(395, 305), (535, 212), (555, 285), (485, 385), (405, 392)]))
    # Swept rear flippers
    s.append(smooth_poly([(245, 578), (175, 688), (235, 708), (282, 612)]))
    s.append(smooth_poly([(355, 578), (425, 688), (365, 708), (318, 612)]))
    # Sturdy head
    s.append(oval(300, 175, 54, 65))
    s.extend(eye(274, 158, 13, 0, -2))
    s.extend(eye(326, 158, 13, 0, -2))
    # Streamlined teardrop-shaped leathery shell tapering to a rear point!
    s.append(smooth_poly([
        (300, 228), (432, 288), (442, 445), (368, 595),
        (300, 675), (232, 595), (158, 445), (168, 288)
    ]))
    # 5 iconic longitudinal raised keel ridges running top-to-bottom!
    s.append(line(300, 238, 300, 662, sw=8))
    s.append(arc(248, 445, 32, 178, 100, 160, sw=7))
    s.append(arc(352, 445, 32, 178, -80, 160, sw=7))
    s.append(arc(198, 435, 28, 145, 100, 160, sw=6))
    s.append(arc(402, 435, 28, 145, -80, 160, sw=6))
    return s


def draw_86_marine_iguana():
    # Swimming Galapagos sea lizard with spiky crest running down head & back + long flat swimming tail
    s = []
    # Spiky dinosaur-like dorsal crest spines from head all down back!
    for sx, sy in [(148, 295), (188, 285), (232, 295), (275, 315), (318, 338), (358, 368), (395, 405)]:
        s.append(poly([(sx - 12, sy + 28), (sx, sy - 24), (sx + 14, sy + 28)]))
    # Long flattened sinusoidal swimming tail sweeping right
    cl = [(375, 445), (448, 475), (518, 442), (558, 488)]
    s.append(poly(ribbon_pts(cl, [28, 22, 15, 7])))
    # Paddling clawed legs
    s.append(smooth_poly([(188, 425), (138, 515), (178, 535), (225, 455)]))
    s.append(smooth_poly([(315, 455), (295, 558), (345, 565), (355, 475)]))
    # Sturdy marine lizard torso & blunt snub head
    s.append(smooth_poly([
        (78, 355), (145, 305), (285, 328), (412, 422),
        (385, 478), (242, 475), (125, 425)
    ]))
    # Throat dewlap & eye
    s.append(oval(135, 412, 34, 22))
    s.extend(eye(128, 348, 15, -2, 0))
    s.append(line(82, 378, 142, 382, sw=6))
    s.extend(water_waves(618, amp=16, count=5))
    return s


def draw_87_banded_sea_snake():
    # Graceful coiled sea serpent with bold alternating bands all along its body & flat paddle tail!
    s = []
    # Flattened oar-like sea snake paddle tail on right
    s.append(rot_oval(495, 525, 58, 28, 25))
    # Graceful figure-S swimming sea snake body
    cl = [
        (115, 255), (195, 208), (305, 232), (355, 315),
        (268, 385), (158, 425), (148, 515), (255, 565),
        (378, 535), (465, 515)
    ]
    s.append(poly(ribbon_pts(cl, [28, 28, 28, 27, 27, 27, 26, 25, 22, 18])))
    # Alternating crisp vertical/cross band stripes along entire length!
    smooth_cl = catmull_open(cl, steps=4)
    for k in range(3, len(smooth_cl) - 3, 4):
        x, y = smooth_cl[k]
        dx = smooth_cl[k + 1][0] - smooth_cl[k - 1][0]
        dy = smooth_cl[k + 1][1] - smooth_cl[k - 1][1]
        d = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / d, dx / d
        s.append(line(x - nx * 24, y - ny * 24, x + nx * 24, y + ny * 24, sw=9))
    # Smooth tapered snake head + flicking forked tongue
    s.append(rot_oval(105, 262, 42, 26, -15))
    s.append(line(65, 272, 38, 282, sw=5))
    s.append(line(38, 282, 26, 268, sw=5))
    s.append(line(38, 282, 26, 298, sw=5))
    s.extend(eye(102, 252, 11, -2, 0))
    return s


def draw_88_harp_seal_pup():
    # Super cute chubby fluffy white baby harp seal lying on snowdrift with big round soulful eyes
    s = []
    # Soft snowdrift mound underneath
    s.append(smooth_poly([(55, 595), (215, 558), (415, 565), (545, 598), (528, 685), (72, 685)]))
    # Rear flippers tucked on right
    s.append(rot_oval(485, 522, 54, 28, -22))
    s.append(rot_oval(502, 562, 52, 26, 12))
    # Fluffy chubby baby seal loaf body
    s.append(smooth_poly([
        (115, 455), (145, 315), (285, 295), (435, 388),
        (492, 525), (435, 598), (175, 598), (112, 535)
    ]))
    # Cute stubby front flippers resting out
    s.append(rot_oval(172, 568, 48, 26, -18))
    s.append(rot_oval(325, 568, 48, 26, 18))
    # Big adorable round baby seal head
    s.append(oval(215, 368, 98, 92))
    # Heart-shaped black button nose, cute whiskers & huge soulful eyes!
    s.append(oval(215, 392, 20, 15, fill="#111111", sw=0))
    s.append(arc(198, 412, 18, 12, 10, 150, sw=6))
    s.append(arc(232, 412, 18, 12, 20, 150, sw=6))
    for wy in (392, 405):
        s.append(line(122, wy - 4, 168, wy, sw=5))
        s.append(line(262, wy, 308, wy - 4, sw=5))
    s.extend(eye(172, 348, 22, 2, 0))
    s.extend(eye(258, 348, 22, -2, 0))
    return s


def draw_89_leopard_seal():
    # Sleek elongated spotted polar predator with big reptile-like head & wide smile gliding by ice
    s = []
    # Iceberg background
    s.append(poly([(385, 385), (468, 185), (545, 385)]))
    # Rear forked flippers
    s.append(smooth_poly([(458, 482), (552, 435), (545, 515), (458, 528)]))
    # Long slender muscular leopard seal torso
    s.append(smooth_poly([
        (65, 405), (145, 355), (315, 368), (475, 472),
        (465, 522), (315, 535), (155, 495), (68, 455)
    ]))
    # Sleek swept front flipper
    s.append(smooth_poly([(225, 482), (265, 598), (315, 582), (282, 482)]))
    # Distinctive leopard spots scattered across flank!
    for sx, sy, sr in [
        (235, 412, 16), (295, 402, 18), (352, 425, 16),
        (405, 465, 14), (275, 458, 14), (335, 478, 16)
    ]:
        s.append(oval(sx, sy, sr, sr))
    # Big wide grinning mouth & sleek eye
    s.append(line(68, 438, 168, 438, sw=7))
    s.extend(eye(135, 392, 13, -2, 0))
    s.extend(water_waves(632, amp=15, count=5))
    return s


def draw_90_dugong():
    # Gentle sea cow cousin with broad downturned vacuum snout & notched V-shaped dolphin tail!
    s = []
    # Signature V-notched dolphin/whale tail fluke (clearly distinct from manatee's round tail!)
    s.append(smooth_poly([(455, 435), (545, 345), (558, 395), (505, 452), (555, 512), (528, 548), (452, 472)]))
    # Plump sleek dugong body with broad downturned grazing snout!
    s.append(smooth_poly([
        (68, 462), (78, 378), (155, 315), (315, 308), (455, 425),
        (455, 468), (345, 522), (185, 528), (105, 512)
    ]))
    # Wide downturned horse-shoe grazing muzzle
    s.append(rot_oval(96, 468, 42, 52, -18))
    s.append(arc(95, 482, 24, 14, 15, 150, sw=6))
    # Rounded front paddle flipper & gentle eye
    s.append(rot_oval(238, 502, 48, 26, 32))
    s.extend(eye(155, 392, 13, -2, 0))
    s.extend(bubbles([(72, 312, 14), (98, 262, 11)]))
    return s


def draw_91_pacific_albatross():
    # Majestic ocean glider soaring high with extraordinarily long narrow wings spanning edge-to-edge!
    s = []
    # Ocean waves far below
    s.extend(water_waves(635, amp=18, count=5))
    s.extend(water_waves(685, amp=15, count=5))
    # Extraordinarily long narrow outstretched glider wings spanning left-to-right!
    s.append(smooth_poly([(268, 378), (155, 265), (38, 225), (72, 305), (175, 385), (262, 428)]))
    s.append(smooth_poly([(332, 378), (445, 265), (562, 225), (528, 305), (425, 385), (338, 428)]))
    # Wing feather tip divisions
    for lx, ly in [(112, 278), (168, 325), (218, 365)]:
        s.append(line(lx, ly, lx - 28, ly + 28, sw=5))
    for rx, ry in [(488, 278), (432, 325), (382, 365)]:
        s.append(line(rx, ry, rx + 28, ry + 28, sw=5))
    # Sleek white gliding seabird body & fan tail
    s.append(smooth_poly([(272, 465), (242, 545), (300, 528), (358, 545), (328, 465)]))
    s.append(oval(300, 405, 48, 92))
    # Head & hooked tube-nose bill
    s.append(oval(300, 298, 36, 38))
    s.append(poly([(285, 272), (315, 272), (300, 212)]))
    s.extend(eye(282, 292, 10, 0, -2))
    s.extend(eye(318, 292, 10, 0, -2))
    return s


def draw_92_coastal_seagull():
    # Classic plump shorebird standing proudly on beach with folded layered wings & webbed feet
    s = []
    # Sandy beach mound
    s.append(smooth_poly([(75, 655), (245, 622), (415, 628), (535, 658), (515, 725), (95, 725)]))
    # Slender legs & webbed feet
    s.append(line(268, 525, 268, 635, sw=8))
    s.append(line(332, 525, 332, 635, sw=8))
    s.append(poly([(232, 642), (268, 625), (298, 642)]))
    s.append(poly([(302, 642), (332, 625), (368, 642)]))
    # Pointed tail feathers on right
    s.append(poly([(415, 435), (528, 422), (508, 488), (402, 482)]))
    # Plump proud seagull body + neck + round head
    s.append(smooth_poly([
        (178, 265), (225, 205), (288, 232), (295, 325),
        (438, 375), (445, 495), (315, 542), (188, 495), (185, 365)
    ]))
    # Layered folded grey-style wing with dark wingtip band
    s.append(smooth_poly([(245, 378), (432, 385), (492, 468), (335, 492), (245, 452)]))
    s.append(line(412, 395, 412, 478, sw=7))
    # Straight hooked seagull beak with red-spot detail
    s.append(poly([(88, 272), (188, 248), (188, 285), (98, 292)]))
    s.append(oval(122, 282, 9, 7))
    s.extend(eye(215, 252, 14, -2, 0))
    return s


def draw_93_fiddler_crab():
    # Comical shore crab with ONE gigantic oversized fiddle claw (bigger than its body!) & one tiny claw
    s = []
    # 6 curved shore crab legs (3 left, 3 right)
    for idx, ly in enumerate((465, 505, 545)):
        s.append(poly([(235, ly), (148, ly + 22), (118, ly + 78), (142, ly + 82), (168, ly + 42), (242, ly + 22)]))
        s.append(poly([(385, ly), (472, ly + 22), (502, ly + 78), (478, ly + 82), (452, ly + 42), (378, ly + 22)]))
    # Tiny right feeding claw
    s.append(smooth_poly([(405, 435), (468, 385), (495, 418), (445, 455)]))
    # GIGANTIC oversized left fiddle claw (signature fiddler crab comedy!)
    s.append(smooth_poly([
        (242, 435), (145, 375), (58, 275), (78, 178), (195, 152),
        (258, 228), (185, 255), (275, 278), (272, 355), (225, 425)
    ]))
    # Trapezoidal fiddler crab carapace shell
    s.append(poly([(222, 392), (418, 392), (398, 535), (242, 535)]))
    # Tall periscope eye stalks!
    s.append(line(278, 392, 272, 315, sw=8))
    s.append(line(362, 392, 368, 315, sw=8))
    s.extend(eye(272, 302, 18, 0, -2))
    s.extend(eye(368, 302, 18, 0, -2))
    s.append(arc(320, 468, 28, 16, 15, 150, sw=6))
    return s


def draw_94_japanese_spider_crab():
    # Small teardrop armored body perched super high on 8 extraordinarily tall spindly stilt legs!
    s = []
    # 8 extraordinarily long tall arched stilt legs (4 left, 4 right)
    left_legs = [
        [(242, 285), (112, 175), (48, 355)],
        [(238, 315), (92, 295), (52, 525)],
        [(245, 345), (118, 425), (95, 675)],
        [(262, 372), (175, 525), (172, 745)],
    ]
    right_legs = [
        [(358, 285), (488, 175), (552, 355)],
        [(362, 315), (508, 295), (548, 525)],
        [(355, 345), (482, 425), (505, 675)],
        [(338, 372), (425, 525), (428, 745)],
    ]
    for pts in left_legs + right_legs:
        s.append(poly(ribbon_pts(pts, [13, 10, 6])))
    # Two slender front pincer arms reaching down-center
    s.append(poly(ribbon_pts([(268, 232), (218, 128), (255, 85)], [12, 9, 6])))
    s.append(poly(ribbon_pts([(332, 232), (382, 128), (345, 85)], [12, 9, 6])))
    # Compact teardrop spider-crab carapace perched high in center
    s.append(smooth_poly([
        (300, 195), (368, 268), (378, 358), (300, 412),
        (222, 358), (232, 268)
    ]))
    s.append(oval(300, 315, 38, 48))
    s.extend(eye(278, 228, 13, 0, -2))
    s.extend(eye(322, 228, 13, 0, -2))
    return s


def draw_95_blue_swimmer_crab():
    # Wide diamond-spiked shell with sharp lateral horns & distinctive flat paddle rear swimming legs!
    s = []
    # Distinctive FLAT OVAL PADDLE rear swimming legs (signature blue swimmer crab feature!)
    s.append(poly([(235, 495), (165, 558), (185, 578), (255, 515)]))
    s.append(rot_oval(142, 588, 48, 28, -28))
    s.append(poly([(365, 495), (435, 558), (415, 578), (345, 515)]))
    s.append(rot_oval(458, 588, 48, 28, 28))
    # 4 mid walking legs (2 per side)
    for ly in (432, 468):
        s.append(poly([(188, ly), (88, ly + 15), (68, ly + 52), (92, ly + 56), (112, ly + 32), (195, ly + 22)]))
        s.append(poly([(412, ly), (512, ly + 15), (532, ly + 52), (508, ly + 56), (488, ly + 32), (405, ly + 22)]))
    # Long slender front swimming-crab claws
    s.append(smooth_poly([(225, 345), (125, 265), (115, 195), (185, 185), (172, 238), (222, 222), (242, 325)]))
    s.append(smooth_poly([(375, 345), (475, 265), (485, 195), (415, 185), (428, 238), (378, 222), (358, 325)]))
    # Wide diamond shell with sharp lateral side spikes!
    s.append(poly([
        (300, 315), (425, 345), (518, 398), (415, 495),
        (300, 522), (185, 495), (82, 398), (175, 345)
    ]))
    # Decorative spotted carapace pattern
    s.append(oval(300, 415, 72, 48))
    s.extend(eye(258, 328, 14, 0, -2))
    s.extend(eye(342, 328, 14, 0, -2))
    return s


def draw_96_mantis_shrimp():
    # Armored peacock crustacean with bulging compound eyes on stalks, folded boxer clubs & colorful tail fan!
    s = []
    # Sweeping antennae whiskers
    s.append(arc(225, 175, 125, 115, 185, 95, sw=6))
    s.append(arc(375, 175, 125, 115, 260, 95, sw=6))
    # Folded spring-loaded mantis boxer raptorial clubs flanking head!
    s.append(smooth_poly([(225, 295), (125, 255), (105, 345), (178, 395), (218, 345)]))
    s.append(smooth_poly([(375, 295), (475, 255), (495, 345), (422, 395), (382, 345)]))
    # Broad ornate peacock tail fan at bottom
    s.append(rot_oval(205, 675, 48, 68, 35))
    s.append(rot_oval(395, 675, 48, 68, -35))
    s.append(oval(300, 695, 62, 68))
    s.append(oval(300, 695, 26, 28))
    # 6 bold overlapping armored rainbow body segments!
    for i, ry in enumerate((338, 392, 446, 500, 554, 608)):
        w = 152 - i * 6
        s.append(rrect(300 - w / 2, ry, w, 56, r=24))
    # Head shield + twin bulging stalked compound eyes on top!
    s.append(rrect(228, 255, 144, 88, r=32))
    s.append(line(268, 255, 248, 198, sw=8))
    s.append(line(332, 255, 352, 198, sw=8))
    s.append(rot_oval(242, 185, 34, 24, -18))
    s.append(rot_oval(358, 185, 34, 24, 18))
    s.append(oval(242, 185, 12, 12, fill="#111111", sw=0))
    s.append(oval(358, 185, 12, 12, fill="#111111", sw=0))
    return s


def draw_97_krill_swarm():
    # Close-up detailed Antarctic krill with feathery basket legs + 2 cute mini companion krill!
    s = []
    # Main close-up krill horizontal curve
    # Long sweeping antennae
    s.append(arc(235, 325, 195, 95, 185, 140, sw=6))
    s.append(arc(215, 365, 165, 85, 190, 125, sw=6))
    # Feathery filter-feeding basket legs underneath thorax
    for lx in (172, 198, 224, 250, 276):
        s.append(line(lx, 445, lx - 28, 525, sw=6))
    # Fan tail
    s.append(rot_oval(515, 438, 48, 22, 18))
    s.append(rot_oval(505, 472, 44, 20, 42))
    # Segmented translucent krill carapace & 5 abdomen plates
    for cx, cy, rx, ry, deg in [
        (315, 408, 44, 38, 8), (372, 412, 40, 34, 14),
        (422, 422, 36, 30, 22), (465, 438, 32, 26, 30)
    ]:
        s.append(rot_oval(cx, cy, rx, ry, deg))
    s.append(smooth_poly([(105, 412), (195, 365), (295, 372), (288, 448), (155, 452)]))
    s.extend(eye(158, 398, 18, -2, 0))
    # Two mini companion krill swimming above & below to show the swarm!
    for mx, my in [(245, 205), (365, 615)]:
        s.append(oval(mx, my, 68, 22))
        s.append(poly([(mx + 62, my), (mx + 95, my - 18), (mx + 95, my + 18)]))
        s.append(oval(mx - 42, my - 4, 8, 8, fill="#111111", sw=0))
    return s


def draw_98_barnacle_cluster():
    # Jagged volcano-shaped armored limestone cones clustered on tidal rock with feathery cirri kicking out!
    s = []
    # Tidal shoreline boulder
    s.append(smooth_poly([(65, 595), (225, 545), (395, 552), (538, 602), (512, 718), (88, 718)]))
    # 5 volcano-shaped armored barnacle cones (back + front)
    cones = [
        (295, 355, 118, 225),
        (165, 415, 92, 185),
        (428, 405, 96, 195),
        (232, 472, 82, 155),
        (368, 468, 84, 158),
    ]
    for cx, top_y, rw, h in cones:
        # Feathery curved feeding legs (cirri) waving out of volcano crater!
        for k in (-1, 0, 1):
            s.append(arc(cx + k * 14, top_y - 25, 28, 52, 205 + k * 18, 105, sw=6))
        # Armored tapered volcano cone with vertical shell plate lines
        s.append(poly([
            (cx - rw * 0.45, top_y), (cx + rw * 0.45, top_y),
            (cx + rw * 0.85, top_y + h), (cx - rw * 0.85, top_y + h)
        ]))
        s.append(line(cx - rw * 0.16, top_y + 12, cx - rw * 0.34, top_y + h - 8, sw=6))
        s.append(line(cx + rw * 0.16, top_y + 12, cx + rw * 0.34, top_y + h - 8, sw=6))
        s.append(oval(cx, top_y, rw * 0.45, 16))
    return s


def draw_99_sea_snail_whelk():
    # Cheerful sea snail gliding along ocean floor carrying a tall ribbed helical spiral shell!
    s = []
    # Seabed floor line
    s.extend(water_waves(628, amp=12, count=5))
    # Soft gliding snail foot body
    s.append(smooth_poly([
        (78, 565), (145, 465), (245, 488), (478, 525),
        (535, 588), (475, 622), (108, 622)
    ]))
    # Tall ribbed helical spiral whelk shell perched diagonally on back!
    s.append(rot_oval(318, 425, 142, 112, -28))
    s.append(rot_oval(382, 355, 104, 82, -28))
    s.append(rot_oval(438, 292, 68, 54, -28))
    s.append(rot_oval(482, 242, 38, 30, -28))
    s.append(poly([(495, 212), (535, 178), (518, 232)]))
    # Two expressive waving eye tentacles on head
    s.append(line(125, 488, 88, 378, sw=8))
    s.append(line(175, 485, 165, 368, sw=8))
    s.extend(eye(88, 368, 20, -2, -1))
    s.extend(eye(165, 358, 20, 2, -1))
    s.append(arc(138, 558, 26, 15, 15, 150, sw=6))
    return s


def draw_100_yeti_crab():
    # Quirky deep-sea hydrothermal-vent crab famous for extra-long FLUFFY FURRY hairy claws!
    s = []
    # 6 sturdy crab legs on sides
    for idx, ly in enumerate((455, 495, 535)):
        s.append(poly([(225, ly), (128, ly + 22), (98, ly + 78), (124, ly + 82), (152, ly + 42), (228, ly + 24)]))
        s.append(poly([(375, ly), (472, ly + 22), (502, ly + 78), (476, ly + 82), (448, ly + 42), (372, ly + 24)]))
    # Extra-long iconic FLUFFY FURRY arms extending up-left & up-right!
    # Cloud-like fluffy scalloped fur sleeves wrapping both arms!
    for side in (-1, 1):
        # Outer fluffy fur puffs along the long yeti arms
        for k, (ax, ay, rad) in enumerate([
            (300 + side * 88, 365, 36),
            (300 + side * 128, 298, 40),
            (300 + side * 142, 222, 42),
            (300 + side * 118, 152, 36),
        ]):
            s.append(oval(ax, ay, rad, rad * 0.85))
        # Cute pincer tips poking out of the fluffy yeti sleeves!
        tx, ty = 300 + side * 95, 108
        s.append(smooth_poly([
            (tx, ty + 28), (tx - side * 26, ty - 28), (tx - side * 4, ty - 8),
            (tx + side * 18, ty - 32), (tx + side * 24, ty + 28)
        ]))
    # Oval armored yeti-crab carapace body with cute fluffy collar
    s.append(oval(300, 478, 108, 118))
    s.append(oval(300, 492, 68, 72))
    # Expressive face on shell front
    s.extend(eye(268, 412, 16, 1, 0))
    s.extend(eye(332, 412, 16, -1, 0))
    s.append(arc(300, 442, 24, 14, 15, 150, sw=6))
    return s


# ---------------------------------------------------------------------------
# Part 2 Catalog (50 Brand-New Unique Species, #51 - #100)
# ---------------------------------------------------------------------------
SEA_CREATURES_PART_2 = [
    ("Humpback Whale", "Ocean Giants", draw_51_humpback_whale),
    ("Sperm Whale", "Ocean Giants", draw_52_sperm_whale),
    ("Whale Shark", "Sharks & Rays", draw_53_whale_shark),
    ("Tiger Shark", "Sharks & Rays", draw_54_tiger_shark),
    ("Thresher Shark", "Sharks & Rays", draw_55_thresher_shark),
    ("Goblin Shark", "Deep Sea Wonders", draw_56_goblin_shark),
    ("Vampire Squid", "Octopus & Squid", draw_57_vampire_squid),
    ("Cuttlefish", "Octopus & Squid", draw_58_cuttlefish),
    ("Dumbo Octopus", "Octopus & Squid", draw_59_dumbo_octopus),
    ("Portuguese Man o' War", "Jellyfish & Corals", draw_60_portuguese_man_o_war),
    ("Box Jellyfish", "Jellyfish & Corals", draw_61_box_jellyfish),
    ("Sea Slug (Nudibranch)", "Tide Pool Friends", draw_62_sea_slug_nudibranch),
    ("Giant Clam (Tridacna)", "Crabs & Shells", draw_63_giant_clam),
    ("Spiny Sea Cucumber", "Tide Pool Friends", draw_64_sea_cucumber),
    ("Brittle Star", "Tide Pool Friends", draw_65_brittle_star),
    ("Feather Star (Crinoid)", "Jellyfish & Corals", draw_66_feather_star),
    ("Brain Coral", "Jellyfish & Corals", draw_67_brain_coral),
    ("Tube Sponge Colony", "Jellyfish & Corals", draw_68_tube_sponge_colony),
    ("Giant Kelp Forest", "Jellyfish & Corals", draw_69_giant_kelp_forest),
    ("Blue Tang (Surgeonfish)", "Coral Reef Fish", draw_70_blue_tang),
    ("Yellow Butterflyfish", "Coral Reef Fish", draw_71_yellow_butterflyfish),
    ("Rainbow Parrotfish", "Coral Reef Fish", draw_72_rainbow_parrotfish),
    ("Regal Triggerfish", "Coral Reef Fish", draw_73_regal_triggerfish),
    ("Horned Boxfish (Cowfish)", "Coral Reef Fish", draw_74_horned_boxfish),
    ("Porcupinefish", "Coral Reef Fish", draw_75_porcupinefish),
    ("Great Barracuda", "Fast Swimmers", draw_76_barracuda),
    ("Sailfish", "Fast Swimmers", draw_77_sailfish),
    ("Bluefin Tuna", "Fast Swimmers", draw_78_bluefin_tuna),
    ("Leaping Salmon", "Fast Swimmers", draw_79_leaping_salmon),
    ("Sea Bream (Snapper)", "Coral Reef Fish", draw_80_sea_bream),
    ("Electric Eel", "Deep Sea Wonders", draw_81_electric_eel),
    ("Garden Eel Trio", "Coral Reef Fish", draw_82_garden_eel_trio),
    ("Spotted Eagle Ray", "Sharks & Rays", draw_83_spotted_eagle_ray),
    ("Guitarfish", "Sharks & Rays", draw_84_guitarfish),
    ("Leatherback Sea Turtle", "Sea Turtles & Reptiles", draw_85_leatherback_turtle),
    ("Marine Iguana", "Sea Turtles & Reptiles", draw_86_marine_iguana),
    ("Banded Sea Snake", "Sea Turtles & Reptiles", draw_87_banded_sea_snake),
    ("Harp Seal Pup", "Marine Mammals", draw_88_harp_seal_pup),
    ("Leopard Seal", "Marine Mammals", draw_89_leopard_seal),
    ("Dugong", "Marine Mammals", draw_90_dugong),
    ("Pacific Albatross", "Polar & Sea Birds", draw_91_pacific_albatross),
    ("Coastal Seagull", "Polar & Sea Birds", draw_92_coastal_seagull),
    ("Fiddler Crab", "Crabs & Shells", draw_93_fiddler_crab),
    ("Japanese Spider Crab", "Crabs & Shells", draw_94_japanese_spider_crab),
    ("Blue Swimmer Crab", "Crabs & Shells", draw_95_blue_swimmer_crab),
    ("Peacock Mantis Shrimp", "Crabs & Shells", draw_96_mantis_shrimp),
    ("Antarctic Krill Swarm", "Deep Sea Wonders", draw_97_krill_swarm),
    ("Barnacle Cluster", "Tide Pool Friends", draw_98_barnacle_cluster),
    ("Sea Snail (Whelk)", "Crabs & Shells", draw_99_sea_snail_whelk),
    ("Deep-Sea Yeti Crab", "Deep Sea Wonders", draw_100_yeti_crab),
]


def main():
    all_species = SEA_CREATURES_PART_1 + SEA_CREATURES_PART_2
    assert len(all_species) == 100, f"Expected 100 unique species, got {len(all_species)}"
    # Verify 100% unique titles
    titles = [t for t, _, _ in all_species]
    assert len(set(titles)) == 100, "Duplicate species title detected!"

    folder = os.path.join("bundles", "bundle-7")
    img_dir = os.path.join(folder, "images")
    os.makedirs(img_dir, exist_ok=True)

    render_tasks = []
    manifest_items = []
    recipes = []

    for i, (title, category, fn) in enumerate(all_species, start=1):
        shapes = fn()
        item_id = f"b7_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        # Render Part 2 (#51..#100) + any missing Part 1 file
        if i > 50 or not os.path.exists(out_png):
            render_tasks.append((out_png, shapes))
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

    print(f"Rendering {len(render_tasks)} Sea Creatures Part 2 PNGs (total 100 unique species)...", flush=True)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, render_tasks))

    bundle_title = "Color Fill Bundle 7: Sea Creatures (100 Species)"
    bundle_subtitle = "100 Truly Unique Marine Species • Complete Ocean Collection"
    bundle_desc = (
        "Complete 100-species ocean encyclopedia — Clownfish, Blue Whale, Hammerhead Shark, Octopus, "
        "Sea Turtle, Seahorse, Manta Ray, Narwhal, Jellyfish, Lobster, Pufferfish, Anglerfish, "
        "Humpback & Sperm Whales, Whale Shark, Thresher & Goblin Sharks, Dumbo Octopus, Cuttlefish, "
        "Sailfish, Electric Eel, Fiddler & Yeti Crabs, Mantis Shrimp, Albatross & 75 more!"
    )

    manifest = {
        "bundleId": "color-fill-bundle-7",
        "title": bundle_title,
        "version": 3,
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
        "## Complete Species List (100 Unique Drawings)",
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

    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    preview_urls = [
        f"{RAW_BASE}/bundle-7/images/b7_001.png",
        f"{RAW_BASE}/bundle-7/images/b7_003.png",
        f"{RAW_BASE}/bundle-7/images/b7_059.png",
        f"{RAW_BASE}/bundle-7/images/b7_077.png",
    ]
    for entry in catalog.get("bundles", []):
        if entry.get("id") == "color-fill-bundle-7":
            entry["title"] = bundle_title
            entry["subtitle"] = bundle_subtitle
            entry["description"] = bundle_desc
            entry["itemCount"] = 100
            entry["version"] = 3
            entry["status"] = "ready"
            entry["previewUrls"] = preview_urls
            break

    catalog["version"] = max(catalog.get("version", 4), 5)
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    print("Successfully rendered Sea Creatures Part 2 and finalized all 100 unique marine species in Bundle 7!")


if __name__ == "__main__":
    main()
