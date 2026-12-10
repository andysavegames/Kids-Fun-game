#!/usr/bin/env python3
"""
Medium Bundle 12: Wild Habitats & Wildlife Scenes — Part 2A (Drawings 51-75)
Biomes:
  51-60: Desert Canyons
  61-70: River Wetlands
  71-75: Australian Outback (first 5)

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
    arc,
    cloud_puff,
    page_frame,
)


def _saguaro_cactus(s, cx, base_y, h=220, w=32, sw=3.0):
    """Iconic ribbed desert saguaro cactus with asymmetrical lifted arms."""
    top_y = base_y - h
    s.append(rrect(cx - w * 0.5, top_y, w, h, w * 0.45, fill="white", sw=sw))
    # Left upward L-arm
    ly = base_y - h * 0.54
    s.append(rrect(cx - w * 1.9, ly, w * 1.45, w * 0.72, w * 0.34, fill="white", sw=sw - 0.2))
    s.append(rrect(cx - w * 1.9, ly - h * 0.28, w * 0.78, h * 0.32, w * 0.36, fill="white", sw=sw - 0.2))
    # Right higher L-arm
    ry = base_y - h * 0.66
    s.append(rrect(cx + w * 0.45, ry, w * 1.40, w * 0.72, w * 0.34, fill="white", sw=sw - 0.2))
    s.append(rrect(cx + w * 1.12, ry - h * 0.24, w * 0.76, h * 0.28, w * 0.36, fill="white", sw=sw - 0.2))
    # Vertical cactus ribs
    s.append(line(cx, top_y + 10, cx, base_y - 6, sw=1.8))


def _cattail(s, x, base_y, top_y, sw=2.6):
    s.append(line(x, base_y, x, top_y, sw=sw))
    s.append(rrect(x - 8, top_y + 16, 16, 48, 8, fill="white", sw=sw))
    s.extend(open_curve([(x, base_y), (x - 16, (base_y + top_y) * 0.58), (x - 28, top_y + 58)], sw=2.2))
    s.extend(open_curve([(x, base_y), (x + 16, (base_y + top_y) * 0.54), (x + 28, top_y + 44)], sw=2.2))


def _lily_pad(s, cx, cy, rx, ry, notch_deg=20, sw=2.4):
    pts = [(_clamp_pt(cx, cy))]
    start = math.radians(notch_deg + 16)
    end = math.radians(notch_deg + 344)
    for k in range(15):
        a = start + k * (end - start) / 14.0
        pts.append(_clamp_pt(cx + math.cos(a) * rx, cy + math.sin(a) * ry))
    s.append(poly(pts, fill="white", sw=sw))


# ===========================================================================
# BIOME 6: DESERT CANYONS (51 - 60)
# ===========================================================================

def draw_51_desert_camel_crossing_golden_dunes():
    """Stately dromedary desert camel with decorative caravan saddle striding across sweeping Sahara sand dunes."""
    s = page_frame("double")
    # Blazing desert sun & distant pyramids/mesas over golden dunes
    s.append(oval(146, 174, 58, 58, fill="white", sw=3.2))
    for a in range(0, 360, 45):
        r = math.radians(a)
        s.append(line(146 + math.cos(r) * 68, 174 + math.sin(r) * 68, 146 + math.cos(r) * 86, 174 + math.sin(r) * 86, sw=2.0))
    # Rolling layered desert dune ridges
    s.append(poly([(50, 566), (186, 486), (344, 544), (484, 496), (550, 536), (550, 744), (50, 744)], fill="white", sw=3.4))
    s.append(poly([(50, 654), (212, 608), (424, 646), (550, 616), (550, 744), (50, 744)], fill="white", sw=3.4))
    # Tall striding camel legs with wide padded desert feet
    for lx, rx in ((168, 194), (206, 232), (318, 344), (356, 382)):
        s.append(poly([(lx, 474), (rx, 474), (rx - 4, 654), (lx + 4, 654)], fill="white", sw=3.4))
        s.append(oval((lx + rx) * 0.5, 662, 22, 11, fill="white", sw=3.0))
    # Swishing tasseled camel tail
    s.append(ribbon([(144, 434), (108, 496), (112, 548)], [9, 7, 6], fill="white", sw=2.8))
    # Iconic humped dromedary camel body with woven desert blanket saddle!
    camel_body = [
        (144, 434), (176, 356), (244, 286), (308, 294), (356, 378),
        (386, 456), (344, 512), (212, 512), (144, 474),
    ]
    s.append(smooth_poly(camel_body, fill="white", sw=4.0))
    # Decorative tasseled Berber desert blanket draped across hump (fun color-fill pattern!)
    blanket = [(186, 366), (266, 326), (336, 366), (344, 466), (178, 466)]
    s.append(poly(blanket, fill="white", sw=3.0))
    s.append(line(184, 412, 338, 412, sw=2.2))
    for bx in (206, 244, 282, 318):
        s.append(poly([(bx, 412), (bx + 14, 438), (bx, 462), (bx - 14, 438)], fill="white", sw=2.0))
    # Deep U-dipping graceful camel neck rising to proud head on right!
    s.append(ribbon([(356, 444), (414, 456), (446, 366), (446, 276)], [42, 34, 30, 26], fill="white", sw=3.8))
    # Camel head with sleepy long eyelashes, tiny round ears & gentle snout
    hx, hy = 468, 266
    s.append(oval(hx - 24, hy - 34, 12, 12, fill="white", sw=2.8))
    s.append(rot_oval(hx + 8, hy, 54, 28, 12, fill="white", sw=3.8))
    _eye(s, hx - 2, hy - 8, r=7)
    s.append(arc(hx + 34, hy + 12, 18, 10, 15, 165, sw=2.4))
    return s


def draw_52_big_eared_fennec_fox_in_dunes():
    """Adorable tiny desert fennec fox with enormous bat-like ears sitting beneath a starry desert crescent moon."""
    s = page_frame("medallion")
    # Starlit desert night sky with crescent moon & twinkling stars
    s.append(crescent_moon_poly(434, 178, 44, sw=3.0))
    for sx, sy, sr in ((146, 178, 16), (244, 134, 14), (336, 154, 12), (476, 266, 12)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 4), fill="white", sw=2.0))
    # Soft curving golden sand dune foreground
    s.append(poly([(68, 594), (212, 558), (398, 574), (532, 594), (532, 668), (68, 668)], fill="white", sw=3.6))
    # Fluffy curled fennec tail wrapping warmly beside paws
    s.append(ribbon([(356, 566), (446, 544), (476, 456), (424, 424)], [28, 34, 30, 22], fill="white", sw=3.6))
    # Small dainty seated fennec fox body & slender forelegs
    s.append(oval(300, 496, 76, 98, fill="white", sw=4.0))
    s.append(rrect(254, 488, 24, 114, 10, fill="white", sw=3.4))
    s.append(rrect(318, 488, 24, 114, 10, fill="white", sw=3.4))
    s.append(oval(266, 604, 18, 10, fill="white", sw=2.8))
    s.append(oval(330, 604, 18, 10, fill="white", sw=2.8))
    # ICONIC GIGANTIC FLARED FENNEC FOX EARS (larger than the entire face — unmistakable!)
    hx, hy = 300, 366
    l_ear = [(hx - 34, hy - 18), (hx - 178, hy - 134), (hx - 154, hy - 34), (hx - 48, hy + 14)]
    r_ear = [(hx + 34, hy - 18), (hx + 178, hy - 134), (hx + 154, hy - 34), (hx + 48, hy + 14)]
    s.append(poly(l_ear, fill="white", sw=4.0))
    s.append(poly(r_ear, fill="white", sw=4.0))
    # Inner ear fur lines
    s.append(poly([(hx - 54, hy - 14), (hx - 144, hy - 96), (hx - 126, hy - 36), (hx - 56, hy)], fill="white", sw=2.2))
    s.append(poly([(hx + 54, hy - 14), (hx + 144, hy - 96), (hx + 126, hy - 36), (hx + 56, hy)], fill="white", sw=2.2))
    # Sweet tiny triangular fennec face with giant sparkling eyes & button nose
    s.append(poly([(hx - 58, hy - 12), (hx, hy - 46), (hx + 58, hy - 12), (hx + 36, hy + 34), (hx, hy + 52), (hx - 36, hy + 34)], fill="white", sw=4.0))
    _eye(s, hx - 22, hy - 4, r=10)
    _eye(s, hx + 22, hy - 4, r=10)
    s.append(oval(hx, hy + 42, 10, 8, fill="white", sw=2.6))
    return s


def draw_53_desert_roadrunner_by_saguaro():
    """Speedy crested desert roadrunner sprinting past towering saguaro cacti with dust clouds & motion streaks."""
    s = page_frame("double")
    # Towering saguaro cactus on left & desert red-rock mesa on far right
    s.append(poly([(50, 566), (222, 548), (386, 558), (550, 544), (550, 744), (50, 744)], fill="white", sw=3.4))
    s.append(poly([(376, 554), (414, 412), (514, 412), (550, 544)], fill="white", sw=3.0))
    _saguaro_cactus(s, 118, 594, h=294, w=38, sw=3.4)
    # Swirling desert dust cloud & speed lines trailing behind sprinting roadrunner!
    cloud_puff(s, 168, 636, 118, 52, sw=2.6)
    for wy in (344, 396):
        s.append(line(174, wy, 236, wy, sw=2.2))
    # Long straight horizontal counterbalancing roadrunner tail feathers streaming back-left!
    s.append(poly([(256, 444), (112, 366), (104, 396), (244, 466)], fill="white", sw=3.4))
    s.append(line(248, 454, 112, 382, sw=2.0))
    # Fast sprinting long roadrunner legs in full mid-air scissor stride!
    s.append(ribbon([(294, 496), (256, 578), (222, 646)], [16, 12, 9], fill="white", sw=3.2))
    s.append(ribbon([(332, 496), (384, 566), (434, 624)], [16, 12, 9], fill="white", sw=3.2))
    s.append(poly([(204, 646), (254, 646), (226, 634)], fill="white", sw=2.6))
    s.append(poly([(414, 624), (464, 632), (436, 612)], fill="white", sw=2.6))
    # Sleek forward-leaning streamlined roadrunner torso & streaked wing
    s.append(rot_oval(312, 456, 98, 46, -12, fill="white", sw=4.0))
    s.append(rot_oval(296, 452, 68, 28, -14, fill="white", sw=2.8))
    # Forward-craning neck & alert crested roadrunner head with long sharp beak!
    s.append(ribbon([(384, 434), (414, 376), (436, 336)], [28, 22, 18], fill="white", sw=3.6))
    hx, hy = 446, 316
    # Iconic shaggy spiky roadrunner head crest plumes!
    s.append(poly([(hx - 14, hy - 22), (hx - 58, hy - 58), (hx - 24, hy - 34), (hx - 48, hy - 74), (hx - 8, hy - 42), (hx - 18, hy - 72), (hx + 12, hy - 28)], fill="white", sw=3.0))
    s.append(oval(hx, hy, 34, 28, fill="white", sw=3.8))
    s.append(poly([(hx + 28, hy - 10), (hx + 94, hy + 4), (hx + 28, hy + 16)], fill="white", sw=3.4))
    _eye(s, hx + 8, hy - 4, r=7)
    return s


def draw_54_desert_tortoise_near_prickly_pear():
    """High-domed geometric desert tortoise munching a blooming prickly pear cactus blossom on a warm canyon floor."""
    s = page_frame("corners")
    # Sunlit desert canyon rocks & warm sky
    s.append(oval(146, 152, 52, 52, fill="white", sw=3.0))
    s.append(poly([(50, 566), (224, 544), (404, 558), (550, 540), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Blooming multi-pad Prickly Pear cactus on right side of page!
    px, py = 466, 566
    s.append(rot_oval(px, py - 42, 42, 58, 6, fill="white", sw=3.4))
    s.append(rot_oval(px - 44, py - 118, 36, 52, -26, fill="white", sw=3.4))
    s.append(rot_oval(px + 36, py - 128, 34, 48, 22, fill="white", sw=3.4))
    s.append(rot_oval(px - 22, py - 196, 32, 44, -8, fill="white", sw=3.2))
    # Prickly pear blossoms crowning pads
    for fx, fy in ((px - 26, py - 244), (px + 42, py - 182)):
        for k in range(6):
            a = math.radians(k * 60)
            s.append(oval(fx + math.cos(a) * 14, fy + math.sin(a) * 14, 10, 10, fill="white", sw=2.2))
        s.append(oval(fx, fy, 8, 8, fill="white", sw=2.2))
    # Sturdy elephantine scaly tortoise legs & digging claws
    for lx in (134, 198, 286, 336):
        s.append(rrect(lx, 548, 42, 92, 12, fill="white", sw=3.6))
        for cx in (lx + 10, lx + 21, lx + 32):
            s.append(oval(cx, 638, 6, 5, fill="white", sw=2.2))
    # Thick wrinkled desert tortoise neck & friendly beaked tortoise head stretching toward cactus!
    s.append(ribbon([(344, 536), (396, 502), (424, 486)], [34, 28, 26], fill="white", sw=3.6))
    s.append(oval(434, 476, 38, 30, fill="white", sw=3.8))
    _eye(s, 444, 468, r=7)
    s.append(arc(446, 486, 20, 10, 10, 160, sw=2.4))
    # HIGH-DOMED GEOMETRIC SCUTE-PATTERNED DESERT TORTOISE SHELL (super fun tessellation to color!)
    shell_pts = []
    for k in range(19):
        ang = math.pi + k * (math.pi / 18.0)
        shell_pts.append(_clamp_pt(236 + math.cos(ang) * 156, 556 + math.sin(ang) * 152))
    s.append(poly(shell_pts, fill="white", sw=4.2))
    # Rim scutes along lower edge of carapace
    s.append(rrect(76, 536, 320, 28, 12, fill="white", sw=3.6))
    for rx in range(112, 366, 36):
        s.append(line(rx, 536, rx, 564, sw=2.2))
    # Bold hexagonal geometric scutes across the tortoise dome!
    for sx, sy, sr in ((236, 466, 36), (174, 496, 32), (298, 496, 32), (236, 418, 28)):
        s.append(poly(reg_poly(sx, sy, sr, 6, 0), fill="white", sw=2.6))
        s.append(poly(reg_poly(sx, sy, sr * 0.56, 6, 0), fill="white", sw=1.8))
    return s


def draw_55_diamondback_rattlesnake_on_canyon():
    """Coiled Western diamondback rattlesnake with bold diamond scales and lifted buzzing rattle on a sunlit canyon rock."""
    s = page_frame("double")
    # Stratified canyon cliff arches & desert sun behind rock slab
    s.append(oval(436, 152, 52, 52, fill="white", sw=3.0))
    s.append(poly([(50, 396), (168, 276), (318, 276), (386, 396), (550, 396), (550, 586), (50, 586)], fill="white", sw=3.2))
    # Flat sunlit red-rock canyon slab in foreground
    s.append(poly([(56, 624), (134, 548), (466, 548), (544, 624), (544, 744), (56, 744)], fill="white", sw=4.0))
    # Concentric stacked coiled rattlesnake body loops!
    s.append(oval(300, 578, 186, 62, fill="white", sw=4.0))
    s.append(oval(300, 526, 146, 50, fill="white", sw=4.0))
    s.append(oval(292, 474, 108, 40, fill="white", sw=4.0))
    # Bold geometric DIAMONDBACK diamond markings around the coils!
    for dx, dy in ((184, 584), (242, 608), (300, 612), (358, 608), (416, 584), (218, 536), (300, 552), (382, 536), (254, 488), (336, 488)):
        s.append(poly([(dx, dy - 16), (dx + 20, dy), (dx, dy + 16), (dx - 20, dy)], fill="white", sw=2.4))
    # Iconic upright buzzing beaded rattle tail lifted high on RIGHT!
    s.append(ribbon([(446, 526), (484, 456), (476, 378)], [24, 18, 14], fill="white", sw=3.6))
    for k in range(5):
        ry = 368 - k * 22
        rw = 18 - k * 2
        s.append(oval(476, ry, rw, 13, fill="white", sw=3.0))
    # Motion buzz vibration arcs flanking the buzzing rattle!
    s.append(arc(442, 326, 16, 36, 120, 240, sw=2.2))
    s.append(arc(510, 326, 16, 36, -60, 60, sw=2.2))
    # S-curved raised rattlesnake neck & iconic triangular pit-viper head with forked tongue on LEFT!
    s.append(ribbon([(254, 456), (176, 396), (206, 316), (288, 286)], [34, 30, 26, 22], fill="white", sw=4.0))
    hx, hy = 312, 286
    head = [(hx - 48, hy - 26), (hx + 12, hy - 34), (hx + 66, hy), (hx + 12, hy + 34), (hx - 48, hy + 26)]
    s.append(poly(head, fill="white", sw=4.0))
    _eye(s, hx + 8, hy - 10, r=8)
    # Flicking forked snake tongue!
    s.append(line(hx + 64, hy + 2, hx + 104, hy + 2, sw=2.8))
    s.append(line(hx + 104, hy + 2, hx + 124, hy - 14, sw=2.6))
    s.append(line(hx + 104, hy + 2, hx + 124, hy + 18, sw=2.6))
    return s


def draw_56_gemsbok_oryx_at_desert_oasis():
    """Regal Kalahari gemsbok oryx with two ultra-long straight spear horns & bold facial mask beside a palm oasis."""
    s = page_frame("arch")
    # Desert palm tree leaning gracefully beside a shimmering oasis spring pool on right
    s.append(ribbon([(476, 566), (496, 404), (476, 244)], [24, 18, 14], fill="white", sw=3.4))
    for ang in (-165, -135, -90, -45, -15, 25):
        r = math.radians(ang)
        _leaf(s, 476 + math.cos(r) * 58, 236 + math.sin(r) * 44, 54, 16, ang, sw=2.4)
    # Desert dunes & oval blue oasis pool
    s.append(poly([(50, 558), (222, 536), (404, 548), (550, 536), (550, 744), (50, 744)], fill="white", sw=3.4))
    s.append(oval(398, 678, 134, 42, fill="white", sw=3.0))
    # Stately slender gemsbok legs with bold black knee bands
    for lx, rx in ((144, 168), (186, 210), (294, 318), (332, 356)):
        s.append(poly([(lx, 476), (rx, 476), (rx - 4, 654), (lx + 4, 654)], fill="white", sw=3.4))
        s.append(line(lx + 2, 548, rx - 2, 548, sw=2.4))
    # Long horse-like flowing gemsbok tail
    s.append(ribbon([(126, 434), (92, 514), (96, 594)], [12, 10, 8], fill="white", sw=3.0))
    # Muscular antelope body with crisp side flank stripe
    s.append(rot_oval(244, 444, 114, 62, -6, fill="white", sw=4.0))
    s.append(line(156, 476, 336, 466, sw=3.0))
    # Upright muscular neck & strikingly masked gemsbok head facing right
    s.append(ribbon([(318, 424), (344, 344), (366, 284)], [42, 34, 26], fill="white", sw=3.8))
    s.append(rot_oval(388, 294, 48, 24, 22, fill="white", sw=3.8))
    # Iconic gemsbok black-and-white geometric bridle facial stripes!
    s.append(line(364, 282, 396, 316, sw=2.8))
    s.append(line(386, 274, 424, 312, sw=2.8))
    _eye(s, 386, 286, r=6.5)
    # TWO ICONIC ULTRA-LONG STRAIGHT RAPIER SPEAR HORNS slanting diagonally up-left!
    s.append(poly([(354, 274), (370, 270), (144, 108)], fill="white", sw=3.4))
    s.append(poly([(368, 270), (384, 268), (192, 92)], fill="white", sw=3.4))
    return s


def draw_57_gila_monster_on_sunlit_mesa_stone():
    """Beaded-pattern desert Gila monster lizard sunning on a cracked flat red-rock canyon boulder."""
    s = page_frame("double")
    # Distant desert saguaro silhouette & blazing canyon sun
    s.append(oval(446, 152, 52, 52, fill="white", sw=3.0))
    _saguaro_cactus(s, 112, 434, h=198, w=26, sw=2.8)
    s.append(poly([(50, 424), (244, 396), (414, 412), (550, 396), (550, 744), (50, 744)], fill="white", sw=3.2))
    # Huge flat sunlit mesa stone pedestal across lower half
    stone = [(64, 594), (144, 526), (456, 526), (536, 594), (512, 712), (88, 712)]
    s.append(poly(stone, fill="white", sw=4.0))
    s.append(line(124, 624, 294, 616, sw=2.2))
    s.append(line(336, 654, 484, 646, sw=2.2))
    # Iconic thick plump sausage-shaped banded Gila monster tail on left!
    s.append(ribbon([(186, 486), (112, 496), (76, 548)], [34, 32, 24], fill="white", sw=3.8))
    # Four sturdy sprawling clawed lizard legs gripping the warm rock
    for lx, ly in ((186, 502), (356, 496)):
        s.append(ribbon([(lx, ly), (lx - 18, ly + 44), (lx - 32, ly + 56)], [24, 18, 14], fill="white", sw=3.4))
        s.append(ribbon([(lx + 24, ly + 6), (lx + 38, ly + 48), (lx + 52, ly + 58)], [24, 18, 14], fill="white", sw=3.4))
    # Heavy barrel-shaped Gila monster lizard body with bold coral-and-black banded mosaic rings!
    s.append(rot_oval(286, 466, 134, 64, -4, fill="white", sw=4.0))
    # Signature bold Gila monster mosaic cross-bands & beaded scale dots (awesome for orange & black!)
    for bx in (206, 254, 302, 350):
        s.append(poly([(bx - 12, 412), (bx + 12, 412), (bx + 10, 520), (bx - 10, 520)], fill="white", sw=2.6))
        for by in (436, 466, 496):
            s.append(oval(bx, by, 7, 7, fill="white", sw=2.0))
    # Thick blunt triangular beaded Gila monster head facing right
    s.append(rot_oval(436, 456, 56, 38, 8, fill="white", sw=4.0))
    _eye(s, 444, 444, r=7)
    s.append(arc(452, 472, 26, 10, 10, 160, sw=2.4))
    # Small flowering desert agave rosette on bottom right
    for a in (-135, -105, -75, -45):
        r = math.radians(a)
        _leaf(s, 496 + math.cos(r) * 34, 724 + math.sin(r) * 34, 36, 10, a, sw=2.2)
    return s


def draw_58_canyon_scorpion_under_desert_sun():
    """Bold armored desert emperor scorpion with twin giant crab-like pincers and arched segmented stinger tail."""
    s = page_frame("double")
    # Blazing geometric desert sun medallion crowning upper sky
    s.append(oval(300, 152, 64, 64, fill="white", sw=3.2))
    for a in range(0, 360, 30):
        r = math.radians(a)
        s.append(line(300 + math.cos(r) * 76, 152 + math.sin(r) * 76, 300 + math.cos(r) * 98, 152 + math.sin(r) * 98, sw=2.2))
    # Desert canyon rocks & sand ripples across bottom
    s.append(poly([(50, 624), (212, 594), (398, 608), (550, 588), (550, 744), (50, 744)], fill="white", sw=3.4))
    # Four pairs of jointed spider-like desert scorpion walking legs (4 on each side!)
    for side in (-1, 1):
        for k, (by, span, drop) in enumerate(((466, 134, 42), (496, 156, 62), (526, 162, 74), (556, 148, 78))):
            kx = 300 + side * (span * 0.62)
            ky = by - 14
            fx = 300 + side * span
            fy = by + drop
            s.append(ribbon([(300 + side * 44, by), (kx, ky), (fx, fy)], [14, 11, 8], fill="white", sw=2.8))
    # Giant twin curved crab-like scorpion pedipalp pincers raised symmetrically in front!
    for side in (-1, 1):
        s.append(ribbon([(300 + side * 44, 424), (300 + side * 124, 376), (300 + side * 154, 306)], [22, 20, 18], fill="white", sw=3.4))
        # Large curved crab-claw pincer with opening jaws
        px, py = 300 + side * 154, 266
        claw = [
            (px - side * 26, py + 44), (px - side * 44, py - 8), (px - side * 16, py - 58),
            (px - side * 4, py - 14), (px + side * 12, py - 54), (px + side * 38, py - 4), (px + side * 18, py + 44),
        ]
        s.append(poly(claw, fill="white", sw=3.6))
    # Segmented armored central scorpion body plates!
    for k, (cy, rx, ry) in enumerate(((434, 54, 38), (476, 60, 26), (512, 56, 24), (546, 48, 22), (576, 38, 18))):
        s.append(oval(300, cy, rx, ry, fill="white", sw=3.6))
    _eye(s, 282, 418, r=6)
    _eye(s, 318, 418, r=6)
    # ICONIC high-arching segmented scorpion stinger tail curving dramatically OVER the back!
    tail_nodes = [(300, 594), (300, 624), (356, 616), (398, 536), (404, 412), (376, 316), (318, 276)]
    for i in range(len(tail_nodes) - 1):
        x1, y1 = tail_nodes[i]
        x2, y2 = tail_nodes[i + 1]
        mx, my = (x1 + x2) * 0.5, (y1 + y2) * 0.5
        ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
        s.append(rot_oval(mx, my, 32, 16, ang, fill="white", sw=3.4))
    # Bulbous venom telson & curved sharp stinger barb poised right above center!
    s.append(oval(308, 274, 20, 16, fill="white", sw=3.4))
    s.append(poly([(292, 266), (254, 286), (294, 284)], fill="white", sw=3.2))
    return s


def draw_59_desert_jackrabbit_at_sunset_butte():
    """Long-eared black-tailed desert jackrabbit bounding swiftly past red-rock Monument Valley sunset buttes."""
    s = page_frame("scroll")
    # Iconic Monument Valley twin flat-topped desert sunset buttes & giant low sun!
    s.append(oval(300, 316, 134, 134, fill="white", sw=2.8))
    s.append(poly([(50, 548), (94, 366), (176, 366), (222, 548)], fill="white", sw=3.4))
    s.append(poly([(386, 548), (434, 344), (512, 344), (550, 548)], fill="white", sw=3.4))
    s.append(poly([(50, 548), (550, 548), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Sprinting agile desert jackrabbit leaping mid-air across canyon floor!
    # Powerful coiled leaping hind legs & fluffy cotton tail on left
    s.append(oval(146, 486, 22, 20, fill="white", sw=3.2))
    s.append(ribbon([(206, 496), (156, 566), (96, 616)], [34, 22, 14], fill="white", sw=3.6))
    s.append(ribbon([(236, 506), (192, 586), (144, 646)], [30, 20, 14], fill="white", sw=3.4))
    # Sleek stretched leaping hare torso
    s.append(rot_oval(276, 466, 114, 58, -18, fill="white", sw=4.0))
    # Outstretched slender front paws reaching forward
    s.append(ribbon([(356, 456), (424, 496), (476, 514)], [22, 16, 12], fill="white", sw=3.4))
    s.append(ribbon([(336, 474), (398, 526), (446, 548)], [20, 15, 11], fill="white", sw=3.2))
    # Alert jackrabbit head with HUGE signature towering black-tipped desert hare ears!
    hx, hy = 386, 384
    s.append(rot_oval(hx - 36, hy - 96, 22, 86, -24, fill="white", sw=3.8))
    s.append(rot_oval(hx - 36, hy - 96, 10, 62, -24, fill="white", sw=2.2))
    s.append(rot_oval(hx + 6, hy - 102, 22, 88, 6, fill="white", sw=3.8))
    s.append(rot_oval(hx + 6, hy - 102, 10, 64, 6, fill="white", sw=2.2))
    # Black ear tip lines
    s.append(line(hx - 78, hy - 144, hx - 46, hy - 156, sw=2.4))
    s.append(line(hx - 4, hy - 154, hx + 28, hy - 152, sw=2.4))
    s.append(rot_oval(hx + 16, hy, 48, 36, 8, fill="white", sw=4.0))
    _eye(s, hx + 22, hy - 8, r=8)
    s.append(oval(hx + 62, hy + 4, 9, 7, fill="white", sw=2.6))
    for gx in (104, 286, 476):
        _grass_tuft(s, gx, 696, h=30)
    return s


def draw_60_banded_armadillo_on_red_rock_trail():
    """Nine-banded armored desert armadillo trotting along a red-rock trail framed by desert barrel cacti."""
    s = page_frame("corners")
    # Stratified red-rock canyon trail & twin desert barrel cacti
    s.append(poly([(50, 566), (222, 544), (404, 558), (550, 540), (550, 744), (50, 744)], fill="white", sw=3.6))
    for cx, cy, r in ((108, 536, 46), (492, 536, 42)):
        s.append(oval(cx, cy, r, r * 0.92, fill="white", sw=3.2))
        for dx in (-20, 0, 20):
            s.append(arc(cx + dx, cy, 10, r * 0.85, -80, 80, sw=1.8))
    # Rising desert canyon horizon & clouds
    cloud_puff(s, 174, 166, 134, 48, sw=2.4)
    cloud_puff(s, 424, 184, 126, 46, sw=2.4)
    # Tapered scaly armored ring-tail trailing behind on left!
    s.append(ribbon([(134, 526), (86, 566), (62, 624)], [26, 16, 8], fill="white", sw=3.6))
    for k in range(4):
        tx = 118 - k * 14
        ty = 544 + k * 18
        s.append(line(tx - 10, ty - 8, tx + 10, ty + 8, sw=2.2))
    # Short strong digging clawed legs
    for lx in (164, 212, 304, 348):
        s.append(rrect(lx, 544, 32, 82, 10, fill="white", sw=3.4))
    # ICONIC DOMED NINE-BANDED ARMADILLO ARMOR CARAPACE (crisp alternating accordion bands!)
    shell = []
    for k in range(19):
        ang = math.pi + k * (math.pi / 18.0)
        shell.append(_clamp_pt(266 + math.cos(ang) * 144, 556 + math.sin(ang) * 134))
    s.append(poly(shell, fill="white", sw=4.2))
    # Front shoulder shield, 5 central accordion armor bands, and rear hip shield!
    for bx in (196, 224, 252, 280, 308, 336):
        s.append(arc(bx, 556, 26, 128, -88, 0, sw=2.6))
    # Small patterned mosaic circles on front & back armor shields
    for sx, sy in ((156, 514), (176, 486), (366, 514), (354, 482)):
        s.append(oval(sx, sy, 10, 10, fill="white", sw=2.0))
    # Elongated conical armored armadillo snout & big pointed bunny-like ears on right!
    s.append(rot_oval(404, 452, 14, 34, -22, fill="white", sw=3.2))
    s.append(rot_oval(424, 456, 14, 32, 6, fill="white", sw=3.2))
    snout = [(392, 484), (456, 496), (512, 536), (496, 558), (414, 556), (386, 536)]
    s.append(poly(snout, fill="white", sw=4.0))
    _eye(s, 434, 514, r=7)
    return s


# ===========================================================================
# BIOME 7: RIVER WETLANDS (61 - 70)
# ===========================================================================

def draw_61_marsh_alligator_among_cypress_reeds():
    """Armored American alligator gliding smoothly across a cypress swamp lined with cattails and lily pads."""
    s = page_frame("double")
    # Flared buttressed swamp cypress tree trunks draped with hanging Spanish moss!
    s.append(poly([(50, 68), (144, 68), (132, 344), (168, 466), (50, 466)], fill="white", sw=3.4))
    s.append(poly([(456, 68), (550, 68), (550, 466), (432, 466), (468, 344)], fill="white", sw=3.4))
    # Hanging Spanish moss festoons draping from upper cypress limbs
    for mx in (196, 266, 336, 404):
        s.append(ribbon([(mx, 68), (mx - 6, 146), (mx + 4, 212)], [20, 14, 6], fill="white", sw=2.4))
    # Swamp wetland water surface filling lower half
    s.append(poly([(50, 466), (550, 466), (550, 744), (50, 744)], fill="white", sw=3.4))
    # Tall cattail reeds on left & right banks
    _cattail(s, 112, 566, 336)
    _cattail(s, 494, 566, 344)
    # Long ridged sweeping alligator tail arching from left into foreground swamp!
    s.append(ribbon([(206, 536), (118, 514), (72, 566), (118, 624)], [42, 32, 22, 12], fill="white", sw=3.8))
    # Scalloped dorsal scute armor ridges running along alligator's back & tail
    for k in range(8):
        sx = 124 + k * 34
        sy = 496 - int(math.sin(k * 0.4) * 18)
        s.append(poly([(sx - 10, sy + 12), (sx, sy - 14), (sx + 12, sy + 12)], fill="white", sw=2.4))
    # Broad armored alligator body floating smoothly at water level
    s.append(rot_oval(276, 536, 124, 52, 2, fill="white", sw=4.0))
    # Armored rectangular back plate grid lines
    for gx in (216, 256, 296, 336):
        s.append(line(gx, 494, gx, 578, sw=2.2))
    # Iconic long broad grinning U-shaped alligator snout with interlocking jagged teeth!
    s.append(poly([(376, 488), (434, 484), (528, 512), (518, 548), (376, 558)], fill="white", sw=4.0))
    s.append(line(386, 536, 522, 526, sw=2.8))
    for tx in (406, 434, 462, 490):
        s.append(poly([(tx - 7, 534), (tx, 548), (tx + 7, 534)], fill="white", sw=2.2))
    # Raised periscope swamp eyes & nostril bump at snout tip
    s.append(oval(404, 476, 18, 18, fill="white", sw=3.4))
    _eye(s, 404, 476, r=7.5)
    s.append(oval(506, 508, 10, 8, fill="white", sw=2.6))
    # Floating lily pads & gentle swamp ripples
    _lily_pad(s, 174, 686, 48, 22, notch_deg=14)
    _lily_pad(s, 434, 678, 52, 24, notch_deg=195)
    for wy in (636, 718):
        s.extend(open_curve([(86, wy), (224, wy - 12), (386, wy + 12), (514, wy - 10)], sw=2.4))
    return s


def draw_62_great_blue_heron_in_cattail_marsh():
    """Tall poised Great Blue Heron with S-curved neck and long dagger bill wading calmly among wetland cattails."""
    s = page_frame("arch")
    # Marsh sunrise horizon & cattail reed clusters
    s.append(oval(156, 212, 54, 54, fill="white", sw=2.8))
    s.append(poly([(50, 566), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.4))
    _cattail(s, 96, 654, 344)
    _cattail(s, 144, 668, 396)
    _cattail(s, 486, 654, 356)
    _cattail(s, 522, 668, 412)
    # Ultra-slender stilt heron legs standing in rippling shallow marsh water (one leg lifted gracefully!)
    s.append(line(276, 476, 276, 686, sw=4.2))
    s.append(line(316, 476, 354, 566, sw=4.0))
    s.append(line(354, 566, 326, 624, sw=3.8))
    # Water ripple ring around wading ankle
    s.append(oval(276, 686, 48, 14, fill="white", sw=2.4))
    # Sleek plumed teardrop heron torso & layered scalloped wing coverts
    s.append(rot_oval(276, 412, 96, 56, -24, fill="white", sw=4.0))
    s.append(rot_oval(262, 416, 72, 34, -22, fill="white", sw=3.0))
    # Fluffy chest plume fringe feathers
    s.append(poly([(332, 376), (366, 424), (344, 444), (318, 404)], fill="white", sw=2.6))
    # Iconic graceful S-curved Great Blue Heron neck rising tall!
    s.append(ribbon([(336, 376), (376, 312), (324, 244), (336, 192)], [26, 22, 20, 18], fill="white", sw=3.8))
    # Sleek heron head with flowing trailing occipital head-plumes & long sharp fishing spear bill!
    hx, hy = 348, 178
    s.append(oval(hx, hy, 34, 24, fill="white", sw=3.8))
    # Trailing decorative blue-heron head crest ribbons streaming left
    s.extend(open_curve([(hx - 24, hy - 14), (hx - 78, hy - 34), (hx - 124, hy - 18)], sw=3.0))
    s.extend(open_curve([(hx - 20, hy - 6), (hx - 68, hy - 16), (hx - 108, hy + 2)], sw=2.6))
    # Long sharp dagger fishing bill pointing right
    s.append(poly([(hx + 28, hy - 10), (hx + 144, hy + 2), (hx + 28, hy + 14)], fill="white", sw=3.6))
    s.append(line(hx + 30, hy + 2, hx + 138, hy + 2, sw=2.0))
    _eye(s, hx + 8, hy - 4, r=7)
    _lily_pad(s, 408, 696, 54, 20, notch_deg=180)
    return s


def draw_63_playful_river_otter_on_pond_stones():
    """Joyful whiskered river otter floating on its back cracking a river clam shell surrounded by smooth pond stones."""
    s = page_frame("medallion")
    # Lush grassy pond bank & smooth rounded river stones framing upper edge
    for rx, ry, w, h in ((114, 344, 56, 32), (186, 312, 62, 34), (414, 312, 62, 34), (486, 344, 56, 32)):
        s.append(oval(rx, ry, w, h, fill="white", sw=3.2))
    # Pond lily pads & shimmering current arcs
    _lily_pad(s, 134, 586, 46, 24, notch_deg=30)
    _lily_pad(s, 466, 586, 46, 24, notch_deg=165)
    # Tapered rudder otter tail floating playfully on left!
    s.append(ribbon([(186, 476), (118, 496), (78, 444)], [30, 22, 12], fill="white", sw=3.6))
    # Cozy floating river otter body relaxing belly-up in the clear river water!
    s.append(rot_oval(300, 476, 134, 72, -4, fill="white", sw=4.0))
    s.append(oval(300, 478, 86, 44, fill="white", sw=2.4))
    # Webbed hind feet paddling happily on left
    s.append(rot_oval(196, 424, 36, 20, -34, fill="white", sw=3.2))
    s.append(rot_oval(216, 528, 36, 20, 26, fill="white", sw=3.2))
    # Cute little forepaws cradling a prized scalloped river clam shell right on its tummy!
    s.append(oval(300, 424, 34, 28, fill="white", sw=3.2))
    for ang in (-45, -22, 0, 22, 45):
        r = math.radians(ang - 90)
        s.append(line(300, 448, 300 + math.cos(r) * 32, 448 + math.sin(r) * 32, sw=1.8))
    s.append(rot_oval(266, 444, 24, 15, 22, fill="white", sw=3.2))
    s.append(rot_oval(334, 444, 24, 15, -22, fill="white", sw=3.2))
    # Adorable round smiling otter head tilting happily on right with long whiskers & tiny ears!
    hx, hy = 418, 412
    s.append(oval(hx - 34, hy - 38, 14, 14, fill="white", sw=3.0))
    s.append(oval(hx + 34, hy - 38, 14, 14, fill="white", sw=3.0))
    s.append(oval(hx, hy, 56, 48, fill="white", sw=4.0))
    s.append(oval(hx - 14, hy + 16, 18, 14, fill="white", sw=2.6))
    s.append(oval(hx + 14, hy + 16, 18, 14, fill="white", sw=2.6))
    s.append(oval(hx, hy + 4, 14, 10, fill="white", sw=2.8))
    _eye(s, hx - 20, hy - 10, r=7.5)
    _eye(s, hx + 20, hy - 10, r=7.5)
    for side in (-1, 1):
        s.append(line(hx + side * 24, hy + 16, hx + side * 62, hy + 10, sw=1.8))
        s.append(line(hx + side * 24, hy + 24, hx + side * 62, hy + 28, sw=1.8))
    # Gentle floating water ripples around otter
    for wy in (566, 616):
        s.extend(open_curve([(124, wy), (236, wy + 12), (364, wy - 12), (476, wy)], sw=2.4))
    return s


def draw_64_pink_flamingo_in_sunrise_lagoon():
    """Graceful pink flamingo balancing serenely on one slender leg inside a shimmering sunrise lagoon."""
    s = page_frame("double")
    # Giant glowing lagoon sunrise sun reflected in still water
    s.append(oval(300, 294, 134, 134, fill="white", sw=2.8))
    s.append(poly([(50, 566), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.4))
    # Tropical lagoon reeds framing corners
    _cattail(s, 96, 676, 412)
    _cattail(s, 504, 676, 412)
    # ICONIC Flamingo one-legged balance stance (straight standing leg + folded triangle tucked leg!)
    s.append(line(292, 466, 292, 686, sw=4.2))
    s.append(line(324, 466, 376, 536, sw=4.0))
    s.append(line(376, 536, 296, 566, sw=4.0))
    s.append(oval(292, 686, 54, 16, fill="white", sw=2.4))
    # Lush plumed oval flamingo body with scalloped wing feathers
    s.append(rot_oval(286, 412, 108, 66, -12, fill="white", sw=4.0))
    s.append(rot_oval(266, 412, 76, 42, -10, fill="white", sw=3.0))
    for fx in (224, 256, 288):
        s.append(arc(fx, 424, 20, 24, 10, 150, sw=2.2))
    # Flowing heart-loop S-curved flamingo neck curving up and bowing back!
    s.append(ribbon([(366, 386), (404, 312), (376, 224), (318, 178), (274, 212)], [26, 22, 20, 20, 18], fill="white", sw=3.8))
    # Delicate flamingo head & ICONIC sharply downward-bent curved filter beak!
    hx, hy = 266, 224
    s.append(oval(hx, hy, 32, 26, fill="white", sw=3.8))
    beak = [(hx - 24, hy - 12), (hx - 64, hy - 4), (hx - 74, hy + 46), (hx - 48, hy + 36), (hx - 26, hy + 12)]
    s.append(poly(beak, fill="white", sw=3.6))
    # Black tip divider line on curved flamingo bill
    s.append(line(hx - 70, hy + 22, hx - 46, hy + 16, sw=2.4))
    _eye(s, hx - 8, hy - 4, r=6.5)
    # Shimmering horizontal sunrise reflection lines in lagoon
    for wy, hw in ((608, 124), (646, 96), (686, 68)):
        s.append(line(300 - hw, wy, 300 + hw, wy, sw=2.0))
    return s


def draw_65_river_kingfisher_diving_over_pond():
    """Dynamic crested river kingfisher plunging diagonally downward with wings swept back toward a gleaming pond minnow."""
    s = page_frame("double")
    # Lush overhanging willow leaves framing upper left & pond surface across bottom third
    for lx, ly, ang in ((96, 134, 36), (168, 104, 58), (476, 128, -32)):
        _leaf(s, lx, ly, 66, 24, ang, sw=2.6)
    s.append(poly([(50, 566), (550, 566), (550, 744), (50, 744)], fill="white", sw=3.4))
    # Splash crown & concentric target ripples waiting on pond surface where fish swims!
    s.append(oval(396, 646, 118, 38, fill="white", sw=2.6))
    s.append(oval(396, 646, 72, 22, fill="white", sw=2.0))
    # Gleaming silver pond minnow swimming near surface
    s.append(rot_oval(414, 654, 42, 16, -8, fill="white", sw=3.2))
    s.append(poly([(374, 658), (348, 644), (348, 674)], fill="white", sw=2.8))
    s.append(oval(438, 648, 4.5, 4.5, fill="white", sw=2.0))
    # Dynamic darting kingfisher diving sharply downward-right (45-degree aerodynamic plunge!)
    # Swept-back pointed wings spread high behind diving body!
    l_wing = [(254, 326), (176, 178), (94, 152), (118, 246), (174, 326), (236, 366)]
    r_wing = [(294, 294), (356, 166), (434, 152), (404, 244), (344, 316)]
    s.append(poly(l_wing, fill="white", sw=3.8))
    s.append(poly(r_wing, fill="white", sw=3.8))
    for k in range(3):
        s.append(line(146 + k * 24, 198 + k * 24, 214 + k * 14, 316 + k * 12, sw=2.0))
        s.append(line(386 - k * 20, 198 + k * 22, 318 - k * 12, 298 + k * 8, sw=2.0))
    # Short stubby kingfisher tail & plump streamlined diving torpedo body
    s.append(poly([(222, 316), (174, 276), (192, 344)], fill="white", sw=3.2))
    s.append(rot_oval(286, 366, 76, 46, 42, fill="white", sw=4.0))
    # Large crested kingfisher head & LONG dagger diving bill aimed straight at the fish!
    hx, hy = 344, 424
    s.append(oval(hx, hy, 42, 36, fill="white", sw=4.0))
    # Spiky tufted kingfisher crest along nape
    s.append(poly([(hx - 32, hy - 22), (hx - 58, hy - 48), (hx - 24, hy - 34), (hx - 42, hy - 64), (hx - 4, hy - 32)], fill="white", sw=2.8))
    # Long aerodynamic spear bill pointing straight down-right
    s.append(poly([(hx + 24, hy + 10), (hx + 108, hy + 96), (hx + 8, hy + 30)], fill="white", sw=3.8))
    _eye(s, hx + 8, hy - 2, r=7)
    # Speed dive trails behind tail
    s.append(line(124, 276, 174, 326, sw=2.0))
    s.append(line(146, 254, 196, 304, sw=2.0))
    return s


def draw_66_pond_turtle_resting_on_lily_pad():
    """Top-down/three-quarter painted pond turtle basking happily atop a giant notched lily pad surrounded by lotus blooms."""
    s = page_frame("double")
    # Rippling calm pond water backdrop with concentric rings
    s.append(oval(300, 412, 232, 296, fill="white", sw=2.4))
    # Giant hero notched lily pad supporting our basking pond turtle!
    _lily_pad(s, 300, 434, 204, 178, notch_deg=132, sw=4.0)
    # Radiating lily pad veins
    for a in (-90, -45, 0, 45, 90, 180, 225):
        r = math.radians(a)
        s.append(line(300, 434, 300 + math.cos(r) * 184, 434 + math.sin(r) * 160, sw=1.6))
    # Two blooming lotus water lilies floating in upper-left & lower-right corners of pond!
    for lx, ly, lr in ((144, 174, 52), (456, 654, 54)):
        for k in range(8):
            a = math.radians(k * 45)
            s.append(rot_oval(lx + math.cos(a) * lr * 0.56, ly + math.sin(a) * lr * 0.56, lr * 0.48, lr * 0.22, k * 45, fill="white", sw=2.6))
        s.append(oval(lx, ly, lr * 0.24, lr * 0.24, fill="white", sw=2.4))
    # Cute webbed pond turtle flippers sprawling relaxedly on all four corners of shell!
    s.append(rot_oval(212, 356, 46, 24, -142, fill="white", sw=3.4))
    s.append(rot_oval(388, 356, 46, 24, -38, fill="white", sw=3.4))
    s.append(rot_oval(212, 514, 46, 24, 142, fill="white", sw=3.4))
    s.append(rot_oval(388, 514, 46, 24, 38, fill="white", sw=3.4))
    # Pointed turtle tail peeking at bottom
    s.append(poly([(286, 548), (314, 548), (300, 594)], fill="white", sw=3.0))
    # Oval geometric mosaic pond-turtle shell centered on lily pad!
    s.append(oval(300, 434, 108, 126, fill="white", sw=4.2))
    s.append(oval(300, 434, 86, 104, fill="white", sw=2.8))
    for sy in (378, 434, 490):
        s.append(poly(reg_poly(300, sy, 28, 6, 30), fill="white", sw=2.4))
    for sx in (244, 356):
        s.append(poly(reg_poly(sx, 406, 22, 6, 30), fill="white", sw=2.2))
        s.append(poly(reg_poly(sx, 462, 22, 6, 30), fill="white", sw=2.2))
    # Smiling pond turtle head stretching joyfully upward toward sunlight!
    s.append(oval(300, 276, 38, 46, fill="white", sw=4.0))
    _eye(s, 282, 266, r=7.5)
    _eye(s, 318, 266, r=7.5)
    s.append(arc(300, 246, 18, 10, 195, 345, sw=2.4))
    return s


def draw_67_pelican_gliding_across_marsh_lake():
    """Broad-winged white pelican with a giant scooping throat pouch skimming cleanly across a marsh lake."""
    s = page_frame("scroll")
    # Rolling wetland reed hills & sun in distant background
    s.append(oval(146, 168, 52, 52, fill="white", sw=2.8))
    s.append(poly([(50, 526), (222, 496), (398, 514), (550, 494), (550, 744), (50, 744)], fill="white", sw=3.4))
    # Wide sweeping marsh pelican wings arching gracefully above gliding body!
    l_wing = [(286, 344), (192, 212), (86, 196), (112, 286), (186, 356), (266, 386)]
    r_wing = [(318, 344), (404, 212), (512, 196), (484, 286), (408, 356), (336, 386)]
    s.append(poly(l_wing, fill="white", sw=3.8))
    s.append(poly(r_wing, fill="white", sw=3.8))
    # Distinct black wingtip flight feather sections (classic white pelican look!)
    s.append(line(124, 212, 178, 344, sw=2.6))
    s.append(line(476, 212, 422, 344, sw=2.6))
    # Plump floating boat-shaped pelican body skimming right above the ripples!
    s.append(rot_oval(276, 444, 118, 66, -4, fill="white", sw=4.0))
    s.append(rot_oval(256, 444, 84, 42, -6, fill="white", sw=3.0))
    # Curving tucked pelican neck & head facing right
    s.append(ribbon([(364, 424), (376, 366), (344, 326)], [34, 28, 24], fill="white", sw=3.8))
    hx, hy = 356, 316
    s.append(oval(hx, hy, 38, 34, fill="white", sw=4.0))
    _eye(s, hx + 10, hy - 6, r=7.5)
    # ICONIC GIGANTIC SCOOPING PELICAN THROAT POUCH BILL brimming with marsh water!
    s.append(poly([(hx + 28, hy - 14), (hx + 168, hy + 2), (hx + 158, hy + 20), (hx + 26, hy + 14)], fill="white", sw=3.8))
    pouch = [(hx + 26, hy + 14), (hx + 156, hy + 18), (hx + 134, hy + 92), (hx + 76, hy + 106), (hx + 26, hy + 68)]
    s.append(smooth_poly(pouch, fill="white", sw=3.8))
    # Sparkling wetland lake waves below
    for wy in (594, 654, 708):
        s.extend(open_curve([(76, wy), (196, wy - 14), (336, wy + 14), (514, wy - 12)], sw=2.6))
    return s


def draw_68_giant_dragonfly_over_wetland_reeds():
    """Intricate jewel-winged giant wetland dragonfly hovering heroically over blooming cattails and water ripples."""
    s = page_frame("double")
    # Tall wetland cattails framing lower left & right banks
    _cattail(s, 108, 728, 456)
    _cattail(s, 492, 728, 466)
    _lily_pad(s, 192, 686, 56, 22, notch_deg=18)
    _lily_pad(s, 408, 686, 56, 22, notch_deg=195)
    # FOUR HUGE LACY STAINED-GLASS DRAGONFLY WINGS fanning majestically across the whole upper canvas!
    # Upper pair of forewings (sweeping wide horizontally)
    s.append(rot_oval(166, 286, 134, 42, 16, fill="white", sw=3.8))
    s.append(rot_oval(434, 286, 134, 42, -16, fill="white", sw=3.8))
    # Lower pair of hindwings (sweeping diagonally below)
    s.append(rot_oval(176, 376, 122, 40, -14, fill="white", sw=3.8))
    s.append(rot_oval(424, 376, 122, 40, 14, fill="white", sw=3.8))
    # Crisp stained-glass wing vein panels inside all 4 wings (super rewarding to color!)
    for side in (-1, 1):
        # Upper wing veins
        s.append(line(300 + side * 34, 316, 300 + side * 246, 266, sw=2.4))
        for k in range(1, 5):
            vx = 300 + side * (56 + k * 44)
            vy = 310 - k * 10
            s.append(line(vx, vy - 26, vx, vy + 26, sw=1.8))
        # Lower wing veins
        s.append(line(300 + side * 34, 356, 300 + side * 236, 396, sw=2.4))
        for k in range(1, 5):
            vx = 300 + side * (56 + k * 40)
            vy = 362 + k * 8
            s.append(line(vx, vy - 24, vx, vy + 24, sw=1.8))
    # Segmented slender jeweled dragonfly abdomen stretching vertically down center!
    for k in range(7):
        ay = 418 + k * 34
        aw = 16 - k * 0.8
        s.append(oval(300, ay, aw, 19, fill="white", sw=3.2))
    # Forked tail claspers at abdomen tip
    s.append(line(294, 636, 282, 666, sw=2.8))
    s.append(line(306, 636, 318, 666, sw=2.8))
    # Armored jewel thorax & giant wrap-around compound dragonfly eyes!
    s.append(oval(300, 344, 36, 54, fill="white", sw=4.0))
    s.append(oval(300, 266, 32, 28, fill="white", sw=3.8))
    # Huge iconic wrap-around faceted compound eyes!
    s.append(oval(266, 256, 28, 30, fill="white", sw=3.8))
    s.append(oval(334, 256, 28, 30, fill="white", sw=3.8))
    s.append(arc(266, 256, 18, 20, 120, 260, sw=2.0))
    s.append(arc(334, 256, 18, 20, -80, 60, sw=2.0))
    return s


def draw_69_crowned_crane_at_misty_sunrise():
    """Regal golden-crowned wetland crane spreading its ruffled wings in a joyful sunrise courtship dance."""
    s = page_frame("arch")
    # Glowing sunrise disc & misty marsh horizon ribbons
    s.append(oval(300, 266, 144, 144, fill="white", sw=2.8))
    s.append(poly([(50, 594), (550, 594), (550, 744), (50, 744)], fill="white", sw=3.4))
    # Dancing crane long graceful legs stepping lightly through shallow mist
    s.append(line(276, 476, 244, 676, sw=4.0))
    s.append(line(324, 476, 366, 668, sw=4.0))
    # Outstretched ruffled courtship-dance crane wings arching grandly left & right!
    l_wing = [(266, 386), (176, 306), (76, 316), (96, 404), (168, 456), (254, 444)]
    r_wing = [(334, 386), (424, 306), (524, 316), (504, 404), (432, 456), (346, 444)]
    s.append(poly(l_wing, fill="white", sw=3.8))
    s.append(poly(r_wing, fill="white", sw=3.8))
    for k in range(3):
        s.append(line(124 + k * 34, 336, 144 + k * 32, 434, sw=2.0))
        s.append(line(476 - k * 34, 336, 456 - k * 32, 434, sw=2.0))
    # Upright sculpted crane body & slender curving neck
    s.append(oval(300, 424, 58, 72, fill="white", sw=4.0))
    s.append(ribbon([(300, 366), (318, 294), (300, 234)], [24, 20, 18], fill="white", sw=3.8))
    # Elegant crane head & ICONIC RADIANT SUNBURST GOLDEN FEATHER CROWN!
    hx, hy = 300, 212
    # Sunburst fan of golden bristles radiating out the back/top of crown!
    for a in range(-155, -20, 15):
        r = math.radians(a)
        x2, y2 = hx + math.cos(r) * 76, hy - 14 + math.sin(r) * 76
        s.append(line(hx, hy - 14, x2, y2, sw=2.4))
        s.append(oval(x2, y2, 5.5, 5.5, fill="white", sw=2.0))
    s.append(oval(hx, hy, 34, 30, fill="white", sw=4.0))
    # Cheek patch, red throat wattle & crisp crane beak
    s.append(oval(hx + 10, hy + 4, 14, 10, fill="white", sw=2.2))
    s.append(oval(hx + 12, hy + 28, 9, 12, fill="white", sw=2.4))
    s.append(poly([(hx + 28, hy - 8), (hx + 84, hy + 4), (hx + 28, hy + 14)], fill="white", sw=3.4))
    _eye(s, hx + 8, hy - 6, r=6.5)
    # Soft marsh water ripples
    for wy in (654, 706):
        s.extend(open_curve([(86, wy), (222, wy - 12), (378, wy + 12), (514, wy - 10)], sw=2.4))
    return s


def draw_70_gentle_manatee_in_seagrass_spring():
    """Sweet chubby underwater river manatee gliding calmly through swaying emerald seagrass ribbons and bubbles."""
    s = page_frame("double")
    # Flowing underwater spring sunbeams slanting from top surface ripples
    s.extend(open_curve([(56, 118), (176, 104), (300, 124), (424, 104), (544, 118)], sw=3.0))
    for rx in (144, 244, 356, 456):
        s.append(line(rx, 118, rx - 34, 276, sw=1.8))
    # Tall swaying underwater eelgrass / seagrass ribbons springing from sandy spring floor!
    s.append(poly([(50, 646), (222, 624), (404, 636), (550, 620), (550, 744), (50, 744)], fill="white", sw=3.4))
    for gx in (88, 124, 466, 504):
        s.append(ribbon([(gx, 654), (gx - 18, 536), (gx + 14, 412), (gx - 10, 306)], [16, 14, 10, 5], fill="white", sw=2.6))
    # ICONIC huge rounded flat beaver-like manatee paddle tail sweeping on left!
    s.append(rot_oval(128, 496, 78, 56, 22, fill="white", sw=4.0))
    # Plump gentle wrinkled manatee torso curving smoothly across center!
    s.append(rot_oval(286, 444, 152, 92, -12, fill="white", sw=4.0))
    # Gentle rounded paddle front flippers with tiny fingernail ridges
    s.append(rot_oval(336, 524, 58, 28, 34, fill="white", sw=3.8))
    s.append(rot_oval(266, 518, 48, 24, 52, fill="white", sw=3.4))
    # Adorable wide whiskered manatee snout with plump cheeks & peaceful smile on right!
    hx, hy = 434, 386
    s.append(rot_oval(hx, hy, 64, 54, 14, fill="white", sw=4.0))
    # Plump split manatee lip cushions munching a fresh seagrass blade!
    s.append(oval(hx + 34, hy + 18, 28, 24, fill="white", sw=3.4))
    s.append(oval(hx + 52, hy + 8, 24, 22, fill="white", sw=3.4))
    _eye(s, hx + 8, hy - 14, r=7)
    # Floating air bubbles & tiny friendly spring fish swimming alongside
    for bx, by, br in ((486, 316, 14), (466, 266, 10), (496, 224, 12), (244, 266, 10)):
        s.append(oval(bx, by, br, br, fill="white", sw=2.2))
    s.append(oval(216, 612, 28, 12, fill="white", sw=2.6))
    s.append(poly([(188, 612), (170, 598), (170, 626)], fill="white", sw=2.4))
    return s


# ===========================================================================
# BIOME 8: AUSTRALIAN OUTBACK (71 - 75, Part 2A)
# ===========================================================================

def draw_71_red_kangaroo_and_joey_at_uluru():
    """Proud Australian red kangaroo with a peeking baby joey in its pouch standing before iconic Uluru monolith."""
    s = page_frame("double")
    # Iconic flat-topped Uluru (Ayers Rock) sandstone monolith spanning distant Outback horizon!
    s.append(oval(446, 166, 56, 56, fill="white", sw=3.0))
    uluru = [(64, 548), (118, 412), (222, 396), (398, 404), (466, 444), (518, 548)]
    s.append(poly(uluru, fill="white", sw=3.4))
    # Vertical sandstone weathering gullies across Uluru face
    for ux in (164, 244, 336, 412):
        s.append(line(ux, 412, ux - 12, 534, sw=1.8))
    s.append(poly([(50, 548), (550, 548), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Huge muscular kangaroo prop-tail extending solidly behind on left!
    s.append(ribbon([(226, 558), (134, 624), (72, 668)], [42, 32, 18], fill="white", sw=3.8))
    # Powerful kangaroo hind legs, connected shin & huge long bouncing outback foot!
    s.append(rot_oval(244, 526, 62, 82, 18, fill="white", sw=3.8))
    s.append(poly([(222, 578), (264, 578), (256, 646), (222, 646)], fill="white", sw=3.8))
    s.append(rrect(218, 634, 134, 28, 12, fill="white", sw=3.8))
    # Upright pear-shaped kangaroo torso & front pouch!
    s.append(rot_oval(286, 466, 86, 122, 12, fill="white", sw=4.0))
    # Cozy kangaroo pouch pocket WITH ADORABLE BABY JOEY PEEKING OUT!
    s.append(arc(326, 514, 52, 42, 10, 175, sw=3.2))
    # Baby Joey head & big tall ears poking out of pouch!
    jx, jy = 344, 488
    s.append(rot_oval(jx - 14, jy - 34, 9, 26, -18, fill="white", sw=2.8))
    s.append(rot_oval(jx + 8, jy - 34, 9, 26, 14, fill="white", sw=2.8))
    s.append(oval(jx, jy, 24, 22, fill="white", sw=3.2))
    _eye(s, jx + 8, jy - 4, r=5)
    # Tucked little kangaroo forepaws above pouch
    s.append(rot_oval(356, 396, 34, 15, 24, fill="white", sw=3.2))
    # Slender upright kangaroo neck, big rabbit-like ears & gentle deer-like head!
    s.append(ribbon([(286, 366), (294, 304), (308, 256)], [38, 30, 26], fill="white", sw=3.8))
    hx, hy = 334, 244
    s.append(rot_oval(hx - 34, hy - 58, 16, 48, -22, fill="white", sw=3.4))
    s.append(rot_oval(hx - 8, hy - 62, 16, 48, 8, fill="white", sw=3.4))
    s.append(rot_oval(hx + 12, hy, 48, 28, 14, fill="white", sw=4.0))
    _eye(s, hx + 8, hy - 6, r=7.5)
    s.append(oval(hx + 54, hy + 8, 8, 6, fill="white", sw=2.4))
    for gx in (104, 446, 504):
        _grass_tuft(s, gx, 696, h=30)
    return s


def draw_72_sleepy_koala_in_eucalyptus_fork():
    """Cuddly round-eared koala hugging a forked silver-dollar eucalyptus gumtree branch peacefully."""
    s = page_frame("arch")
    # Sturdy forked Australian eucalyptus gumtree trunk & angled branch!
    s.append(ribbon([(174, 744), (212, 536), (176, 316), (144, 128)], [56, 48, 40, 32], fill="white", sw=4.2))
    s.append(ribbon([(204, 514), (344, 412), (484, 286)], [42, 34, 24], fill="white", sw=4.0))
    # Hanging clusters of fragrant eucalyptus leaves framing top & right
    for lx, ly, ang in ((108, 224, -46), (224, 156, 32), (398, 212, -28), (476, 206, 24), (496, 356, 54), (418, 434, 48)):
        _leaf(s, lx, ly, 48, 20, ang, sw=2.4)
    # Plump cuddly koala torso wedged snugly inside the Y-fork of the gumtree!
    s.append(rot_oval(304, 412, 86, 108, -24, fill="white", sw=4.0))
    # Furry koala legs & arms wrapping affectionately around the eucalyptus trunk!
    s.append(rot_oval(224, 376, 48, 24, -18, fill="white", sw=3.6))
    s.append(rot_oval(236, 476, 54, 26, 24, fill="white", sw=3.6))
    s.append(rot_oval(346, 476, 46, 24, -36, fill="white", sw=3.6))
    # ICONIC HUGE FLUFFY TUFTED KOALA EARS & BIG OVAL LEATHERY NOSE!
    hx, hy = 312, 274
    # Fluffy scalloped giant koala ears flanking both sides of head
    cloud_puff(s, hx - 74, hy - 14, 74, 86, sw=3.6)
    cloud_puff(s, hx + 74, hy - 14, 74, 86, sw=3.6)
    s.append(oval(hx, hy, 68, 62, fill="white", sw=4.0))
    # Big unmistakable oval koala nose right in center of face!
    s.append(oval(hx, hy + 10, 22, 30, fill="white", sw=3.6))
    # Peaceful happy closed sleepy eyes!
    s.append(arc(hx - 32, hy - 6, 14, 10, 195, 345, sw=3.0))
    s.append(arc(hx + 32, hy - 6, 14, 10, 195, 345, sw=3.0))
    s.append(arc(hx, hy + 42, 18, 8, 15, 165, sw=2.4))
    # Cute "Z" sleep bubbles floating above koala's cozy nap
    for zx, zy, zs in ((412, 144, 18), (446, 112, 24)):
        s.append(line(zx - zs * 0.5, zy - zs * 0.5, zx + zs * 0.5, zy - zs * 0.5, sw=2.4))
        s.append(line(zx + zs * 0.5, zy - zs * 0.5, zx - zs * 0.5, zy + zs * 0.5, sw=2.4))
        s.append(line(zx - zs * 0.5, zy + zs * 0.5, zx + zs * 0.5, zy + zs * 0.5, sw=2.4))
    return s


def draw_73_duck_billed_platypus_by_creek_bank():
    """Unique Australian duck-billed platypus swimming playfully beside a fern-draped Outback billabong creek."""
    s = page_frame("double")
    # Lush fern-draped overhanging creek bank & eucalyptus boughs across upper third
    s.append(poly([(50, 96), (550, 96), (550, 266), (398, 234), (212, 256), (50, 224)], fill="white", sw=3.4))
    for lx, ly, ang in ((118, 254, 48), (206, 266, 68), (386, 254, -64), (484, 244, -44)):
        _leaf(s, lx, ly, 64, 22, ang, sw=2.4)
    # Rippling billabong creek bed & smooth creek stones at bottom
    s.append(poly([(50, 624), (222, 608), (404, 620), (550, 604), (550, 744), (50, 744)], fill="white", sw=3.4))
    for rx, ry, w, h in ((118, 686, 48, 24), (300, 704, 56, 24), (476, 686, 52, 24)):
        s.append(oval(rx, ry, w, h, fill="white", sw=2.8))
    # ICONIC flat broad paddle beaver-like platypus tail sweeping left!
    s.append(rot_oval(126, 486, 86, 36, -8, fill="white", sw=3.8))
    # Streamlined otter-like diving platypus body
    s.append(rot_oval(276, 466, 128, 66, -6, fill="white", sw=4.0))
    # Four fanned webbed platypus swimming feet!
    for fx, fy, ang in ((204, 526, 24), (344, 526, -24)):
        s.append(rot_oval(fx, fy, 42, 22, ang, fill="white", sw=3.4))
        s.append(line(fx - 14, fy, fx + 14, fy, sw=1.8))
    # Smooth sleek head & UNMISTAKABLE BROAD FLAT RUBBERY DUCK BILL!
    s.append(oval(396, 444, 46, 38, fill="white", sw=4.0))
    _eye(s, 404, 434, r=7.5)
    # Big wide rounded duck bill protruding right!
    s.append(rot_oval(476, 456, 62, 24, 6, fill="white", sw=4.0))
    s.append(line(432, 462, 534, 466, sw=2.6))
    s.append(oval(498, 446, 7, 5, fill="white", sw=2.2))
    # Rising stream bubbles & gentle currents
    for bx, by, br in ((486, 366, 14), (466, 316, 10), (496, 286, 11)):
        s.append(oval(bx, by, br, br, fill="white", sw=2.2))
    for wy in (574, 602):
        s.extend(open_curve([(76, wy), (222, wy - 12), (386, wy + 12), (524, wy - 10)], sw=2.4))
    return s


def draw_74_chubby_wombat_on_gumtree_trail():
    """Adorable stout square-nosed Australian wombat waddling down a eucalyptus trail beside its burrow."""
    s = page_frame("corners")
    # Outback gumtrees & sunlit rolling red-earth bush trail
    s.append(rrect(68, 68, 46, 476, 8, fill="white", sw=3.2))
    s.append(rrect(486, 68, 46, 476, 8, fill="white", sw=3.2))
    for lx, ly, ang in ((154, 134, 28), (244, 106, -18), (356, 106, 18), (446, 134, -28)):
        _leaf(s, lx, ly, 58, 22, ang, sw=2.4)
    s.append(poly([(50, 566), (224, 544), (404, 558), (550, 540), (550, 744), (50, 744)], fill="white", sw=3.6))
    # Short stout digging wombat legs with sturdy claws
    for lx in (154, 212, 318, 368):
        s.append(rrect(lx, 526, 46, 98, 14, fill="white", sw=3.6))
        for cx in (lx + 12, lx + 23, lx + 34):
            s.append(oval(cx, 622, 6, 5, fill="white", sw=2.2))
    # Super-chunky low-slung barrel-shaped wombat body (famous furry tank silhouette!)
    s.append(rot_oval(276, 466, 148, 98, -2, fill="white", sw=4.2))
    # Broad square-cheeked adorable wombat face with tiny round ears & big square shiny nose!
    hx, hy = 414, 456
    s.append(oval(hx - 44, hy - 54, 18, 20, fill="white", sw=3.2))
    s.append(oval(hx + 34, hy - 54, 18, 20, fill="white", sw=3.2))
    s.append(oval(hx, hy, 74, 68, fill="white", sw=4.0))
    # Iconic big broad rectangular-oval wombat nose & sweet chubby smile
    s.append(rrect(hx - 18, hy + 4, 42, 30, 12, fill="white", sw=3.4))
    _eye(s, hx - 22, hy - 12, r=8)
    _eye(s, hx + 24, hy - 12, r=8)
    s.append(arc(hx + 2, hy + 42, 22, 12, 15, 165, sw=2.6))
    # Spinifex grass clumps & fallen eucalyptus leaves along red-earth trail
    for gx in (104, 244, 466):
        _grass_tuft(s, gx, 696, h=32)
    return s


def draw_75_laughing_kookaburra_in_outback():
    """Cheerful laughing Australian kookaburra with head tilted skyward singing from a crooked Outback gum branch."""
    s = page_frame("scroll")
    # Radiant golden Outback rising sun behind gumtree bough
    s.append(oval(156, 174, 58, 58, fill="white", sw=3.0))
    # Crooked Australian gumtree branch spanning lower-middle with hanging gum leaves
    s.append(ribbon([(50, 566), (244, 526), (414, 538), (550, 496)], [34, 30, 26, 22], fill="white", sw=4.0))
    for lx, ly, ang in ((104, 616, -54), (156, 624, -28), (476, 566, 48), (506, 594, 72)):
        _leaf(s, lx, ly, 56, 18, ang, sw=2.4)
    # Barred brown-and-white kookaburra tail angled down-left behind branch
    s.append(poly([(186, 486), (236, 496), (176, 686), (132, 668)], fill="white", sw=3.6))
    for k in range(4):
        ty = 544 + k * 34
        s.append(line(184 - k * 10, ty, 222 - k * 10, ty + 10, sw=2.2))
    # Plump sturdy kingfisher-family kookaburra torso & spotted wing!
    s.append(rot_oval(276, 412, 86, 114, 14, fill="white", sw=4.0))
    s.append(rot_oval(236, 424, 54, 88, 16, fill="white", sw=3.4))
    for sx, sy in ((222, 396), (244, 414), (218, 436), (242, 454)):
        s.append(oval(sx, sy, 8, 6, fill="white", sw=2.0))
    # Claws gripping branch
    for cx in (264, 306):
        s.append(oval(cx, 526, 13, 14, fill="white", sw=2.8))
    # Oversized shaggy kookaburra head tilted up joyfully laughing with WIDE OPEN BEAK!
    hx, hy = 312, 266
    s.append(oval(hx, hy, 66, 58, fill="white", sw=4.0))
    # Iconic dark cheek eye-stripe band across kookaburra face
    s.append(rot_oval(hx + 4, hy - 4, 44, 16, -12, fill="white", sw=2.4))
    # Happy squinting laughing eye!
    s.append(arc(hx + 16, hy - 8, 13, 9, 195, 345, sw=3.0))
    # Big heavy open laughing kookaburra upper & lower beak singing to the sky!
    s.append(poly([(hx + 46, hy - 22), (hx + 154, hy - 54), (hx + 54, hy + 2)], fill="white", sw=3.8))
    s.append(poly([(hx + 52, hy + 4), (hx + 146, hy + 22), (hx + 44, hy + 28)], fill="white", sw=3.6))
    # Cheerful musical sound-wave arcs radiating from its famous laugh!
    for mr in (26, 48, 70):
        s.append(arc(hx + 144, hy - 18, mr, mr, -42, 42, sw=2.4))
    return s


PART_2A_ITEMS = [
    ("Desert Camel Crossing Golden Dunes", "Desert Canyons", draw_51_desert_camel_crossing_golden_dunes),
    ("Big-Eared Fennec Fox in Dunes", "Desert Canyons", draw_52_big_eared_fennec_fox_in_dunes),
    ("Desert Roadrunner by Saguaro", "Desert Canyons", draw_53_desert_roadrunner_by_saguaro),
    ("Desert Tortoise Near Prickly Pear", "Desert Canyons", draw_54_desert_tortoise_near_prickly_pear),
    ("Diamondback Rattlesnake on Canyon", "Desert Canyons", draw_55_diamondback_rattlesnake_on_canyon),
    ("Gemsbok Oryx at Desert Oasis", "Desert Canyons", draw_56_gemsbok_oryx_at_desert_oasis),
    ("Gila Monster on Sunlit Mesa Stone", "Desert Canyons", draw_57_gila_monster_on_sunlit_mesa_stone),
    ("Canyon Scorpion Under Desert Sun", "Desert Canyons", draw_58_canyon_scorpion_under_desert_sun),
    ("Desert Jackrabbit at Sunset Butte", "Desert Canyons", draw_59_desert_jackrabbit_at_sunset_butte),
    ("Banded Armadillo on Red Rock Trail", "Desert Canyons", draw_60_banded_armadillo_on_red_rock_trail),
    ("Marsh Alligator Among Cypress Reeds", "River Wetlands", draw_61_marsh_alligator_among_cypress_reeds),
    ("Great Blue Heron in Cattail Marsh", "River Wetlands", draw_62_great_blue_heron_in_cattail_marsh),
    ("Playful River Otter on Pond Stones", "River Wetlands", draw_63_playful_river_otter_on_pond_stones),
    ("Pink Flamingo in Sunrise Lagoon", "River Wetlands", draw_64_pink_flamingo_in_sunrise_lagoon),
    ("River Kingfisher Diving Over Pond", "River Wetlands", draw_65_river_kingfisher_diving_over_pond),
    ("Pond Turtle Resting on Lily Pad", "River Wetlands", draw_66_pond_turtle_resting_on_lily_pad),
    ("Pelican Gliding Across Marsh Lake", "River Wetlands", draw_67_pelican_gliding_across_marsh_lake),
    ("Giant Dragonfly Over Wetland Reeds", "River Wetlands", draw_68_giant_dragonfly_over_wetland_reeds),
    ("Crowned Crane at Misty Sunrise", "River Wetlands", draw_69_crowned_crane_at_misty_sunrise),
    ("Gentle Manatee in Seagrass Spring", "River Wetlands", draw_70_gentle_manatee_in_seagrass_spring),
    ("Red Kangaroo & Joey at Uluru", "Australian Outback", draw_71_red_kangaroo_and_joey_at_uluru),
    ("Sleepy Koala in Eucalyptus Fork", "Australian Outback", draw_72_sleepy_koala_in_eucalyptus_fork),
    ("Duck-Billed Platypus by Creek Bank", "Australian Outback", draw_73_duck_billed_platypus_by_creek_bank),
    ("Chubby Wombat on Gumtree Trail", "Australian Outback", draw_74_chubby_wombat_on_gumtree_trail),
    ("Laughing Kookaburra in Outback", "Australian Outback", draw_75_laughing_kookaburra_in_outback),
]
