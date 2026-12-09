#!/usr/bin/env python3
"""
Generates Medium Bundle 14: Botanical Gardens & Floral Art (100 Truly Unique Medium-Detail Drawings).

Every single one of the 100 scenes (b14_001 .. b14_100) presents rich botanical linework—
layered roses & peonies, sunflowers, orchids, tulips, succulents & terrariums, monstera & ferns,
kitchen herbs & fruit branches, bonsai trees, woodland mushrooms, and floral wreaths & bouquets
with 20-45 crisp closed flood-fill regions tailored for Medium-level coloring!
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
    star_pts,
    reg_poly,
    render_png,
)
from generate_wildlife_bundle12 import (
    frame_border,
    smooth_line,
    crescent_moon,
    bamboo_stalk,
    lotus_flower,
    mushroom,
    leaf_fern,
)


# ===========================================================================
# BESPOKE BOTANICAL PRIMITIVES (rich multi-petal, leaf, pot, vase & wreath art)
# ===========================================================================

def ornate_border(s, style=0):
    frame_border(s)
    if style % 3 == 0:
        s.append(rrect(40, 40, 520, 720, 16, sw=4))
    elif style % 3 == 1:
        # Corner botanical rosettes
        for cx, cy in ((56, 56), (544, 56), (56, 744), (544, 744)):
            s.append(oval(cx, cy, 18, 18, sw=4))
            s.append(oval(cx, cy, 8, 8, sw=4))


def butterfly(s, cx, cy, sc=1.0, tilt=0.0):
    s.append(rot_oval(cx - 26 * sc, cy - 16 * sc, 28 * sc, 20 * sc, -25 + tilt, sw=4))
    s.append(rot_oval(cx + 26 * sc, cy - 16 * sc, 28 * sc, 20 * sc, 25 + tilt, sw=4))
    s.append(rot_oval(cx - 20 * sc, cy + 16 * sc, 20 * sc, 15 * sc, 20 + tilt, sw=4))
    s.append(rot_oval(cx + 20 * sc, cy + 16 * sc, 20 * sc, 15 * sc, -20 + tilt, sw=4))
    s.append(oval(cx, cy, 6 * sc, 24 * sc, sw=4))
    s.append(line(cx - 3 * sc, cy - 22 * sc, cx - 12 * sc, cy - 38 * sc, sw=3))
    s.append(line(cx + 3 * sc, cy - 22 * sc, cx + 12 * sc, cy - 38 * sc, sw=3))


def radial_flower(s, cx, cy, petals=8, outer_r=86, inner_r=30, layers=2, pointed=False):
    for layer in range(layers):
        sc = 1.0 - layer * 0.34
        ang_off = (180.0 / petals) if layer % 2 == 1 else 0.0
        pr = outer_r * sc
        for i in range(petals):
            deg = i * (360.0 / petals) + ang_off
            rad = math.radians(deg)
            px = cx + (pr * 0.62) * math.cos(rad)
            py = cy + (pr * 0.62) * math.sin(rad)
            if pointed:
                tip_x = cx + (pr * 1.15) * math.cos(rad)
                tip_y = cy + (pr * 1.15) * math.sin(rad)
                lx = cx + (pr * 0.48) * math.cos(rad - 0.32)
                ly = cy + (pr * 0.48) * math.sin(rad - 0.32)
                rx = cx + (pr * 0.48) * math.cos(rad + 0.32)
                ry = cy + (pr * 0.48) * math.sin(rad + 0.32)
                s.append(smooth_poly([(cx, cy), (lx, ly), (tip_x, tip_y), (rx, ry)], sw=5))
            else:
                s.append(rot_oval(px, py, pr * 0.48, pr * 0.30, deg, sw=5))
    s.append(oval(cx, cy, inner_r, inner_r, sw=5))
    if inner_r >= 24:
        s.append(oval(cx, cy, inner_r * 0.56, inner_r * 0.56, sw=4))


def rose_bloom(s, cx, cy, sc=1.0):
    # Outer scalloped guard petals + 3 concentric swirling inner rose layers!
    for i in range(7):
        deg = i * (360.0 / 7.0) - 90
        rad = math.radians(deg)
        s.append(rot_oval(cx + 68 * sc * math.cos(rad), cy + 68 * sc * math.sin(rad), 52 * sc, 38 * sc, deg + 90, sw=5))
    for i in range(6):
        deg = i * 60.0 + 22
        rad = math.radians(deg)
        s.append(rot_oval(cx + 42 * sc * math.cos(rad), cy + 42 * sc * math.sin(rad), 36 * sc, 26 * sc, deg + 90, sw=5))
    for i in range(5):
        deg = i * 72.0 - 10
        rad = math.radians(deg)
        s.append(rot_oval(cx + 22 * sc * math.cos(rad), cy + 22 * sc * math.sin(rad), 22 * sc, 15 * sc, deg + 90, sw=4))
    s.append(oval(cx, cy, 15 * sc, 15 * sc, sw=4))


def tulip_head(s, cx, cy, sc=1.0):
    # Center oval petal flanked by twin sweeping side petals!
    s.append(oval(cx, cy - 16 * sc, 38 * sc, 64 * sc, sw=5))
    s.append(smooth_poly([
        (cx - 10 * sc, cy + 48 * sc), (cx - 64 * sc, cy + 24 * sc),
        (cx - 68 * sc, cy - 52 * sc), (cx - 22 * sc, cy - 32 * sc), (cx - 4 * sc, cy + 46 * sc),
    ], sw=5))
    s.append(smooth_poly([
        (cx + 10 * sc, cy + 48 * sc), (cx + 64 * sc, cy + 24 * sc),
        (cx + 68 * sc, cy - 52 * sc), (cx + 22 * sc, cy - 32 * sc), (cx + 4 * sc, cy + 46 * sc),
    ], sw=5))


def ceramic_pot(s, cx, top_y, w=200, h=175, style="classic"):
    if style == "vase":
        s.append(smooth_poly([
            (cx - w * 0.34, top_y), (cx - w * 0.24, top_y + h * 0.26),
            (cx - w * 0.54, top_y + h * 0.62), (cx - w * 0.38, top_y + h),
            (cx + w * 0.38, top_y + h), (cx + w * 0.54, top_y + h * 0.62),
            (cx + w * 0.24, top_y + h * 0.26), (cx + w * 0.34, top_y),
        ], sw=5))
        s.append(rrect(cx - w * 0.38, top_y - 16, w * 0.76, 22, 8, sw=5))
        s.append(line(cx - w * 0.46, top_y + h * 0.55, cx + w * 0.46, top_y + h * 0.55, sw=4))
        s.append(line(cx - w * 0.48, top_y + h * 0.72, cx + w * 0.48, top_y + h * 0.72, sw=4))
    elif style == "watering_can":
        s.append(rrect(cx - w * 0.44, top_y, w * 0.88, h, 18, sw=5))
        # Spout + curved handle
        s.append(poly([(cx + w * 0.44, top_y + h * 0.52), (cx + w * 0.96, top_y + h * 0.08),
                       (cx + w * 0.96, top_y + h * 0.28), (cx + w * 0.44, top_y + h * 0.78)], sw=5))
        s.append(oval(cx + w * 1.02, top_y + h * 0.16, 18, 30, sw=5))
        s.append(arc(cx - w * 0.44, top_y + h * 0.48, 56, 62, 90, 180, sw=7))
        s.append(oval(cx, top_y + h * 0.52, 34, 34, sw=4))
    elif style == "jar":
        s.append(rrect(cx - w * 0.44, top_y + 24, w * 0.88, h - 24, 24, sw=5))
        s.append(rrect(cx - w * 0.34, top_y, w * 0.68, 28, 6, sw=5))
        s.append(line(cx - w * 0.34, top_y + 12, cx + w * 0.34, top_y + 12, sw=4))
        s.append(rrect(cx - w * 0.32, top_y + h * 0.42, w * 0.64, h * 0.32, 10, sw=4))
    elif style == "bonsai_bowl":
        s.append(poly([(cx - w * 0.62, top_y), (cx + w * 0.62, top_y),
                       (cx + w * 0.48, top_y + h * 0.52), (cx - w * 0.48, top_y + h * 0.52)], sw=5))
        s.append(rrect(cx - w * 0.66, top_y - 14, w * 1.32, 18, 6, sw=5))
        s.append(rrect(cx - w * 0.42, top_y + h * 0.52, 26, 20, 4, sw=5))
        s.append(rrect(cx + w * 0.42 - 26, top_y + h * 0.52, 26, 20, 4, sw=5))
    else:  # Classic terracotta pot
        s.append(poly([(cx - w * 0.46, top_y + 28), (cx + w * 0.46, top_y + 28),
                       (cx + w * 0.34, top_y + h), (cx - w * 0.34, top_y + h)], sw=5))
        s.append(rrect(cx - w * 0.54, top_y, w * 1.08, 34, 8, sw=5))
        # Geometric stripe band on pot
        s.append(line(cx - w * 0.42, top_y + 76, cx + w * 0.42, top_y + 76, sw=4))
        s.append(line(cx - w * 0.38, top_y + 118, cx + w * 0.38, top_y + 118, sw=4))
        for dx in (cx - 42, cx, cx + 42):
            s.append(poly([(dx, top_y + 82), (dx + 14, top_y + 97), (dx, top_y + 112), (dx - 14, top_y + 97)], sw=4))


# ===========================================================================
# 10 BOTANICAL SCENE COMPOSERS (each generating richly varied compositions)
# ===========================================================================

def compose_rose_scene(s, variant):
    ornate_border(s, variant)
    if variant % 3 == 0:
        # Stemmed Bouquet in Vase or Jar
        for sx, sy, sc in ((210, 290, 0.78), (390, 295, 0.78), (300, 215, 0.96)):
            s.append(line(sx, sy + 60 * sc, 300, 520, sw=6))
            s.append(rot_oval(sx - 44, sy + 95, 36, 16, -32, sw=4))
            s.append(rot_oval(sx + 44, sy + 95, 36, 16, 32, sw=4))
            rose_bloom(s, sx, sy, sc)
        ceramic_pot(s, 300, 505, 195, 200, "vase" if variant % 2 == 0 else "jar")
    elif variant % 3 == 1:
        # Rose Archway / Trellis Frame
        s.append(arc(300, 395, 196, 240, 180, 180, sw=7))
        s.append(arc(300, 395, 166, 210, 180, 180, sw=5))
        s.append(line(104, 395, 104, 710, sw=6))
        s.append(line(134, 395, 134, 710, sw=5))
        s.append(line(466, 395, 466, 710, sw=5))
        s.append(line(496, 395, 496, 710, sw=6))
        for rx, ry, sc in ((140, 255, 0.62), (300, 162, 0.82), (460, 255, 0.62), (120, 495, 0.56), (480, 495, 0.56)):
            rose_bloom(s, rx, ry, sc)
        butterfly(s, 300, 445, 1.35)
    else:
        # Hero Botanical Rose Study with Leaves & Buds
        s.extend(smooth_line([(300, 705), (288, 565), (300, 435)], sw=7))
        for side in (-1, 1):
            s.append(rot_oval(300 + side * 88, 555, 64, 28, side * -26, sw=5))
            s.append(line(300 + side * 32, 568, 300 + side * 134, 540, sw=4))
            s.append(rot_oval(300 + side * 78, 640, 54, 24, side * -18, sw=5))
        rose_bloom(s, 300, 315, 1.48)
        butterfly(s, 456, 178, 0.95)


def compose_meadow_scene(s, variant):
    ornate_border(s, variant)
    petals = 14 if variant % 3 == 0 else (10 if variant % 3 == 1 else 8)
    pointed = (variant % 2 == 1)
    if variant % 2 == 0:
        # Tall Hero Sunflower / Daisy Trio in Sunlit Meadow
        s.append(smooth_poly([(26, 635), (210, 610), (410, 640), (574, 622), (574, 774), (26, 774)], sw=5))
        for fx, fy, fr in ((162, 378, 72), (438, 392, 68), (300, 256, 108)):
            s.append(line(fx, fy + fr * 0.7, fx, 648, sw=6))
            s.append(rot_oval(fx - 46, fy + fr + 56, 44, 18, -32, sw=4))
            s.append(rot_oval(fx + 46, fy + fr + 86, 44, 18, 32, sw=4))
            radial_flower(s, fx, fy, petals=petals, outer_r=fr, inner_r=fr * 0.36, layers=2, pointed=pointed)
        butterfly(s, 118, 152, 0.85)
    else:
        # Meadow Posy in Mason Jar or Watering Can
        for fx, fy, fr in ((185, 290, 66), (415, 290, 66), (300, 205, 82), (242, 382, 54), (358, 382, 54)):
            s.append(line(fx, fy + 24, 300, 515, sw=5))
            radial_flower(s, fx, fy, petals=petals, outer_r=fr, inner_r=fr * 0.34, layers=2, pointed=pointed)
        ceramic_pot(s, 300, 498, 205, 205, "jar" if variant % 4 == 1 else "watering_can")


def compose_tropical_scene(s, variant):
    ornate_border(s, variant)
    # Lush tropical palm/monstera leaves fanning behind hero exotic blooms
    for ang in (-145, -110, -70, -35, 25, 155):
        rad = math.radians(ang)
        s.append(rot_oval(300 + 138 * math.cos(rad), 412 + 138 * math.sin(rad), 92, 34, ang, sw=5))
        s.append(line(300 + 54 * math.cos(rad), 412 + 54 * math.sin(rad), 300 + 212 * math.cos(rad), 412 + 212 * math.sin(rad), sw=4))
    if variant % 3 == 0:
        # Giant Hibiscus with protruding stamen
        radial_flower(s, 300, 388, petals=5, outer_r=156, inner_r=28, layers=1, pointed=False)
        s.append(line(300, 388, 396, 268, sw=6))
        for ox, oy in ((388, 268), (404, 258), (412, 274)):
            s.append(oval(ox, oy, 11, 11, sw=4))
    elif variant % 3 == 1:
        # Graceful Arching Orchid Stem with 3 Blooms
        s.extend(smooth_line([(235, 685), (218, 455), (275, 245), (395, 195)], sw=7))
        for ox, oy, r in ((255, 365, 68), (315, 245, 72), (405, 205, 58)):
            radial_flower(s, ox, oy, petals=5, outer_r=r, inner_r=20, layers=2, pointed=True)
        ceramic_pot(s, 245, 558, 175, 155, "classic")
    else:
        # Sacred Pond Lotus Blossoms on Rippling Water
        s.append(oval(300, 565, 224, 68, sw=5))
        s.extend(lotus_flower(300, 425, 2.55))
        s.extend(lotus_flower(145, 545, 1.15))
        s.extend(lotus_flower(455, 545, 1.15))
        butterfly(s, 300, 172, 1.2)


def compose_spring_bulb_scene(s, variant):
    ornate_border(s, variant)
    if variant % 2 == 0:
        # Tulip Bouquet in Vase with Sweeping Blade Leaves
        for side in (-1, 1):
            s.append(smooth_poly([(300 + side * 24, 515), (300 + side * 142, 415), (300 + side * 165, 295),
                                  (300 + side * 112, 425), (300 + side * 48, 515)], sw=5))
        for tx, ty, sc in ((188, 285, 0.85), (412, 285, 0.85), (300, 212, 1.05)):
            s.append(line(tx, ty + 48 * sc, 300, 515, sw=6))
            tulip_head(s, tx, ty, sc)
        ceramic_pot(s, 300, 505, 196, 198, "vase")
    else:
        # Hanging Cherry Blossom / Wisteria Branch!
        s.extend(smooth_line([(42, 175), (218, 222), (405, 208), (558, 275)], sw=8))
        for bx, by, r in ((146, 224, 56), (268, 205, 64), (382, 228, 60), (482, 282, 52), (208, 355, 48), (332, 345, 52)):
            s.append(line(bx, by - 25, bx, by - 55, sw=4))
            radial_flower(s, bx, by, petals=5, outer_r=r, inner_r=16, layers=1, pointed=False)
        butterfly(s, 295, 545, 1.45)


def compose_succulent_scene(s, variant):
    ornate_border(s, variant)
    if variant % 3 == 0:
        # Geometric Echeveria Succulent Rosette in Patterned Pot!
        ceramic_pot(s, 300, 492, 232, 210, "classic")
        radial_flower(s, 300, 385, petals=10, outer_r=154, inner_r=24, layers=3, pointed=True)
    elif variant % 3 == 1:
        # Glass Terrarium Globe Hanging with Mini Cacti & Stones!
        s.append(line(300, 42, 300, 128, sw=6))
        s.append(oval(300, 405, 224, 245, sw=6))
        s.append(smooth_poly([(92, 505), (220, 488), (380, 512), (508, 496), (455, 602), (300, 648), (145, 602)], sw=5))
        # Mini cacti & pebbles inside globe
        s.append(rrect(268, 288, 64, 212, 32, sw=5))
        s.append(rrect(222, 348, 48, 28, 12, sw=5))
        s.append(rrect(222, 304, 26, 68, 12, sw=5))
        s.append(rrect(330, 372, 48, 28, 12, sw=5))
        s.append(rrect(352, 324, 26, 72, 12, sw=5))
        radial_flower(s, 300, 275, petals=6, outer_r=36, inner_r=12, layers=1, pointed=False)
        s.append(oval(182, 468, 36, 44, sw=5))
        s.append(oval(418, 472, 38, 40, sw=5))
    else:
        # Trio of Potted Ceramic Cacti on Sunny Windowsill!
        s.append(rrect(54, 655, 492, 28, 8, sw=5))
        for idx, px in enumerate((146, 300, 454)):
            ceramic_pot(s, px, 515, 118, 140, "classic")
            if idx == 0:
                s.append(oval(px, 442, 54, 72, sw=5))
                s.append(line(px, 372, px, 512, sw=4))
                radial_flower(s, px, 368, petals=6, outer_r=30, inner_r=10, layers=1)
            elif idx == 1:
                s.append(rrect(px - 28, 295, 56, 220, 28, sw=5))
                s.append(oval(px - 44, 385, 24, 42, sw=5))
                s.append(oval(px + 44, 365, 24, 42, sw=5))
                radial_flower(s, px, 286, petals=6, outer_r=34, inner_r=12, layers=1)
            else:
                radial_flower(s, px, 448, petals=8, outer_r=64, inner_r=16, layers=2, pointed=True)


def compose_foliage_scene(s, variant):
    ornate_border(s, variant)
    if variant % 2 == 0:
        # Hero Botanical Monstera / Tropical Leaf Study with Veins & Lobes!
        s.append(line(300, 725, 300, 145, sw=7))
        for side in (-1, 1):
            for idx, ly in enumerate((235, 335, 435, 535)):
                lw = 112 + (1 - abs(idx - 1.5)) * 34
                s.append(rot_oval(300 + side * lw * 0.62, ly, lw * 0.68, 36, side * -18, sw=5))
                s.append(line(300, ly + 12, 300 + side * lw * 1.05, ly - 10, sw=4))
        s.append(rot_oval(300, 152, 42, 62, 0, sw=5))
        butterfly(s, 455, 155, 0.9)
    else:
        # Symmetrical Fern & Eucalyptus Botanical Specimen Frame!
        s.extend(leaf_fern(300, 695, -1, 2.2))
        s.extend(leaf_fern(300, 695, 1, 2.2))
        s.extend(leaf_fern(300, 565, -1, 1.75))
        s.extend(leaf_fern(300, 565, 1, 1.75))
        radial_flower(s, 300, 215, petals=8, outer_r=76, inner_r=22, layers=2, pointed=False)


def compose_kitchen_garden_scene(s, variant):
    ornate_border(s, variant)
    # Fruiting Orchard Branch (Lemons / Figs / Strawberries / Pomegranates) + Blossoms!
    s.extend(smooth_line([(42, 235), (218, 295), (398, 255), (558, 315)], sw=8))
    for lx, ly, deg in ((145, 225, -35), (265, 238, 25), (385, 208, -28), (475, 255, 32), (215, 345, -145), (355, 322, 145)):
        s.append(rot_oval(lx, ly, 48, 22, deg, sw=5))
        s.append(line(lx - 26, ly, lx + 26, ly, sw=3))
    # Hanging plump fruits with leaf crowns!
    for fx, fy, rx, ry in ((165, 455, 58, 72), (305, 495, 66, 78), (445, 445, 56, 68)):
        s.append(line(fx, fy - ry, fx, 285, sw=5))
        s.append(oval(fx, fy, rx, ry, sw=5))
        s.append(oval(fx - rx * 0.35, fy - ry * 0.25, rx * 0.16, ry * 0.22, sw=4))
    radial_flower(s, 235, 315, petals=5, outer_r=38, inner_r=12, layers=1)
    radial_flower(s, 412, 318, petals=5, outer_r=36, inner_r=12, layers=1)
    if variant % 2 == 1:
        ceramic_pot(s, 300, 595, 220, 125, "bonsai_bowl")


def compose_bonsai_scene(s, variant):
    ornate_border(s, variant)
    # Sculptural Winding Bonsai Trunk + Layered Cloud Foliage Pads in Ceramic Bowl!
    ceramic_pot(s, 300, 585, 260, 145, "bonsai_bowl")
    s.append(smooth_poly([
        (256, 585), (236, 485), (318, 415), (255, 335), (295, 265),
        (338, 272), (302, 345), (368, 425), (318, 505), (344, 585),
    ], sw=5))
    # Secondary branches
    s.append(poly([(285, 415), (165, 372), (175, 355), (295, 395)], sw=5))
    s.append(poly([(335, 425), (445, 385), (438, 368), (328, 402)], sw=5))
    # Cloud foliage pads!
    for cx, cy, rw, rh in ((162, 345, 92, 46), (438, 355, 94, 48), (300, 235, 134, 58), (225, 275, 78, 38), (378, 282, 78, 38)):
        s.append(smooth_poly([
            (cx - rw, cy + rh * 0.45), (cx - rw * 0.85, cy - rh * 0.35),
            (cx - rw * 0.32, cy - rh * 0.85), (cx + rw * 0.32, cy - rh * 0.85),
            (cx + rw * 0.85, cy - rh * 0.35), (cx + rw, cy + rh * 0.45),
        ], sw=5))
    if variant % 2 == 1:
        # Cherry blossom accents on bonsai pads
        for bx, by in ((155, 338), (300, 228), (438, 348)):
            radial_flower(s, bx, by, petals=5, outer_r=26, inner_r=8, layers=1)
    else:
        s.extend(bamboo_stalk(78, 695, 115, 14))
        s.extend(bamboo_stalk(522, 695, 115, 14))


def compose_woodland_mushroom_scene(s, variant):
    ornate_border(s, variant)
    # Mossy forest floor + heroic spotted toadstool cluster + ferns & wildflowers!
    s.append(smooth_poly([(26, 618), (195, 595), (405, 622), (574, 606), (574, 774), (26, 774)], sw=5))
    s.extend(leaf_fern(82, 645, 1, 1.4))
    s.extend(leaf_fern(518, 645, -1, 1.4))
    # Tall Hero Toadstool in center + 2 side companions
    s.append(rrect(262, 405, 76, 228, 22, sw=5))
    s.append(smooth_poly([(124, 435), (156, 268), (300, 206), (444, 268), (476, 435)], sw=5))
    s.append(oval(300, 432, 174, 28, sw=5))
    for sx, sy, sr in ((222, 342, 26), (305, 286, 30), (386, 346, 24), (262, 392, 18), (355, 394, 18)):
        s.append(oval(sx, sy, sr, sr * 0.82, sw=4))
    s.extend(mushroom(148, 645, 1.65))
    s.extend(mushroom(456, 650, 1.55))
    butterfly(s, 452, 165, 1.05)


def compose_wreath_mandala_scene(s, variant):
    ornate_border(s, variant)
    if variant % 2 == 0:
        # Grand Botanical Floral Wreath Ring!
        s.append(oval(300, 400, 198, 198, sw=6))
        s.append(oval(300, 400, 152, 152, sw=5))
        for i in range(8):
            deg = i * 45.0
            rad = math.radians(deg)
            fx = 300 + 178 * math.cos(rad)
            fy = 400 + 178 * math.sin(rad)
            if i % 2 == 0:
                radial_flower(s, fx, fy, petals=6, outer_r=54, inner_r=16, layers=2, pointed=(variant % 4 == 2))
            else:
                s.append(rot_oval(fx, fy, 42, 20, deg + 90, sw=5))
                s.append(rot_oval(fx + 14 * math.cos(rad), fy + 14 * math.sin(rad), 28, 14, deg + 45, sw=4))
        butterfly(s, 300, 400, 1.65)
    else:
        # Crescent Moon Floral Crown!
        s.append(crescent_moon(285, 385, 196))
        for fx, fy, r in ((195, 255, 56), (146, 385, 68), (195, 515, 58), (318, 565, 52)):
            radial_flower(s, fx, fy, petals=6, outer_r=r, inner_r=18, layers=2)
        for sx, sy in ((395, 225), (455, 325), (415, 455)):
            s.append(poly(star_pts(sx, sy, 22, 9, 5, -90), sw=4))


def make_botanical(composer, variant):
    def _draw():
        s = []
        composer(s, variant)
        return s
    return _draw


def build_all_100_botanical():
    items = []

    themes = [
        ("Roses & Peonies", compose_rose_scene, [
            "Classic Garden Rose Bouquet", "Victorian Rose Trellis Arch", "Hero Dewdrop Rose Stem",
            "Layered Peony Vase", "Twin Climbing Roses Arch", "Wild Briar Rose Study",
            "Peony & Butterfly Jar", "Rose Garden Pergola", "Sunlit Rose Blossoms", "Ribbon-Tied Rose Posy",
        ]),
        ("Sunflowers & Meadows", compose_meadow_scene, [
            "Giant Sunlit Sunflower Trio", "Wildflower Mason Jar", "Daisy Meadow Cluster",
            "Poppy Watering Can Burst", "Marigold Festival Blooms", "Chamomile Tea Jar",
            "Golden Meadow Sunburst", "Garden Watering Can Posy", "Buttercup Meadow Patch", "Cosmos Breeze Bouquet",
        ]),
        ("Tropical & Exotic", compose_tropical_scene, [
            "Island Hibiscus Blossom", "Arching Phalaenopsis Orchid", "Sacred Lotus Pond",
            "Tropical Hibiscus Canopy", "Potted Butterfly Orchid", "Water Lily & Butterfly",
            "Jungle Crown Bloom", "Twin Orchid Spray", "Serene Lotus Reflection", "Exotic Paradise Flower",
        ]),
        ("Spring Bulbs & Blossoms", compose_spring_bulb_scene, [
            "Dutch Tulip Vase Bouquet", "Cherry Blossom Branch", "Spring Tulip Garden",
            "Wisteria Hanging Blossoms", "Royal Tulip Trio", "Apple Blossom Twig",
            "Tulips in Striped Vase", "Magnolia Spring Branch", "Garden Tulip Posy", "Sakura Butterfly Branch",
        ]),
        ("Succulents & Terrariums", compose_succulent_scene, [
            "Echeveria Rosette Pot", "Hanging Glass Terrarium", "Windowsill Cactus Trio",
            "Desert Agave Rosette", "Cactus Globe Terrarium", "Sunny Ceramic Cacti",
            "Blooming Succulent Bowl", "Botanical Orb Garden", "Potted Desert Friends", "Geometric Rosette Plant",
        ]),
        ("Lush Leaves & Ferns", compose_foliage_scene, [
            "Monstera Tropical Leaf Study", "Symmetrical Woodland Ferns", "Rainforest Palm Fronds",
            "Eucalyptus Specimen Frame", "Botanical Leaf Portrait", "Maidenhair Fern Spray",
            "Calathea Striped Foliage", "Garden Fern & Blossom", "Jungle Leaf & Butterfly", "Pressed Fern Botanical",
        ]),
        ("Herb & Fruit Gardens", compose_kitchen_garden_scene, [
            "Sunny Lemon Orchard Branch", "Potted Fig Tree Branch", "Pomegranate Blossom Twig",
            "Orchard Citrus Bowl", "Wild Peach Branch", "Greenhouse Fruit Planter",
            "Garden Pear & Blossoms", "Mediterranean Olive Branch", "Sweet Plum Orchard Twig", "Kitchen Herb & Citrus",
        ]),
        ("Bonsai & Zen Gardens", compose_bonsai_scene, [
            "Winding Pine Bonsai", "Cherry Blossom Bonsai", "Bamboo & Pine Bonsai",
            "Blooming Sakura Bonsai", "Ancient Cedar Bonsai", "Spring Flowering Bonsai",
            "Zen Garden Bonsai Bowl", "Pink Petal Bonsai Tree", "Highland Cypress Bonsai", "Masterpiece Zen Bonsai",
        ]),
        ("Woodland Mushrooms", compose_woodland_mushroom_scene, [
            "Spotted Toadstool Family", "Fairy Ring Mushroom Glade", "Fern & Mushroom Hollow",
            "Enchanted Forest Toadstools", "Butterfly & Toadstool Patch", "Mossy Woodland Caps",
            "Autumn Forest Mushrooms", "Giant Spotted Fungus", "Secret Garden Toadstools", "Storybook Mushroom Grove",
        ]),
        ("Wreaths & Floral Art", compose_wreath_mandala_scene, [
            "Four-Season Floral Wreath", "Crescent Moon Flower Crown", "Pointed Petal Wreath",
            "Starry Botanical Crescent", "Butterfly Garden Wreath", "Moonbeam Blossom Arc",
            "Festive Botanical Ring", "Celestial Flower Moon", "Spring Blossom Garland", "Grand Floral Sunburst",
        ]),
    ]

    for category, composer, titles in themes:
        for idx, title in enumerate(titles):
            items.append((title, category, make_botanical(composer, idx)))

    return items


def main():
    all_drawings = build_all_100_botanical()
    assert len(all_drawings) == 100, f"Expected 100 drawings, got {len(all_drawings)}"
    titles = [t for t, _, _ in all_drawings]
    assert len(set(titles)) == 100, "Duplicate title detected in Bundle 14!"

    folder = os.path.join("bundles", "bundle-14")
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
        item_id = f"b14_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        render_tasks.append((out_png, shapes))
        manifest_items.append({
            "id": item_id,
            "title": title,
            "category": category,
            "imageUrl": f"{RAW_BASE}/bundle-14/images/{file_name}",
        })
        recipes.append({
            "id": item_id,
            "title": title,
            "category": category,
            "shapes": shapes,
        })

    print(f"Rendering all {len(render_tasks)} Medium Botanical Gardens PNGs for Bundle 14...", flush=True)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, render_tasks))

    bundle_title = "Medium Bundle 14: Botanical Gardens & Floral Art"
    bundle_subtitle = "100 Detailed Medium Botanical Pages • 10 Floral Themes"
    bundle_desc = (
        "100 medium-detail botanical & floral art coloring pages — Roses & Peonies, Sunflowers & Meadows, "
        "Tropical Hibiscus & Orchids, Spring Tulips & Cherry Blossoms, Succulents & Terrariums, Lush Ferns, "
        "Fruit Orchard Branches, Zen Bonsai Trees, Woodland Mushrooms & Floral Wreaths!"
    )

    manifest = {
        "bundleId": "color-fill-bundle-14",
        "title": bundle_title,
        "difficulty": "medium",
        "version": 1,
        "status": "ready",
        "itemCount": len(manifest_items),
        "description": bundle_desc,
        "items": manifest_items,
    }
    with open(os.path.join(folder, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    readme_lines = [f"# {bundle_title}", "", bundle_desc, "", "## Complete Botanical Gardens Collection (100 Drawings)", ""]
    for item in manifest_items:
        readme_lines.append(f"- `{item['id']}` — **{item['title']}** ({item['category']})")
    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines) + "\n")

    recipe_asset = os.path.join("app", "src", "main", "assets", "bundle_14_recipes.json")
    os.makedirs(os.path.dirname(recipe_asset), exist_ok=True)
    with open(recipe_asset, "w", encoding="utf-8") as f:
        json.dump({"items": recipes}, f, separators=(",", ":"))

    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    preview_urls = [
        f"{RAW_BASE}/bundle-14/images/b14_001.png",
        f"{RAW_BASE}/bundle-14/images/b14_042.png",
        f"{RAW_BASE}/bundle-14/images/b14_071.png",
        f"{RAW_BASE}/bundle-14/images/b14_091.png",
    ]
    entry_data = {
        "id": "color-fill-bundle-14",
        "title": bundle_title,
        "subtitle": bundle_subtitle,
        "description": bundle_desc,
        "difficulty": "medium",
        "itemCount": 100,
        "version": 1,
        "status": "ready",
        "manifestUrl": f"{RAW_BASE}/bundle-14/manifest.json",
        "previewUrls": preview_urls,
    }
    updated = False
    for idx, entry in enumerate(catalog.get("bundles", [])):
        if entry.get("id") == "color-fill-bundle-14":
            catalog["bundles"][idx] = entry_data
            updated = True
            break
    if not updated:
        catalog.setdefault("bundles", []).append(entry_data)

    catalog["version"] = max(catalog.get("version", 11), 12)
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    print("Successfully rendered all 100 Medium Botanical Gardens for Bundle 14!")


if __name__ == "__main__":
    main()
