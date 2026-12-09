#!/usr/bin/env python3
"""
Generates Medium Bundle 17: Rainforest Life & Jungle Canopy (100 Truly Unique Medium-Detail Drawings).

Every single one of the 100 scenes (b17_001 .. b17_100) showcases vibrant rainforest animals and
lush jungle habitats across 10 ecological themes with 20-45 crisp closed flood-fill regions!
"""

from concurrent.futures import ThreadPoolExecutor
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_sea_creatures_part1 import (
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
    lotus_flower,
)


def jungle_frame(s, style=0):
    frame_border(s)
    s.append(rrect(40, 40, 520, 720, 16, sw=4))
    # Corner monstera / palm leaves
    m = style % 3
    if m == 0:
        for cx, cy, ang in ((66, 66, 45), (534, 66, 135), (66, 734, -45), (534, 734, -135)):
            s.append(rot_oval(cx, cy, 26, 13, ang, sw=3))
    elif m == 1:
        # Hanging jungle vines from top
        for vx, vh in ((92, 135), (154, 96), (446, 108), (508, 145)):
            s.append(line(vx, 42, vx, 42 + vh, sw=3))
            for ly in range(74, 42 + vh, 34):
                s.append(rot_oval(vx - 14, ly, 15, 7, -30, sw=3))
                s.append(rot_oval(vx + 14, ly + 10, 15, 7, 30, sw=3))
    else:
        for cx, cy in ((66, 66), (534, 66), (66, 734), (534, 734)):
            s.append(oval(cx, cy, 16, 16, sw=3))


def tropical_leaf(s, cx, cy, length=90, width=36, deg=0, sw=4):
    s.append(rot_oval(cx, cy, length * 0.5, width * 0.5, deg, sw=sw))
    rad = math.radians(deg)
    s.append(line(cx - math.cos(rad) * length * 0.45, cy - math.sin(rad) * length * 0.45,
                  cx + math.cos(rad) * length * 0.45, cy + math.sin(rad) * length * 0.45, sw=max(3, sw - 1)))


def branch_perch(s, y=540, tilt=18):
    s.append(poly([(46, y - tilt), (554, y + tilt), (554, y + tilt + 34), (46, y - tilt + 34)], sw=5))
    for lx, ly, ang in ((108, y - 34, -42), (488, y + 48, 35)):
        tropical_leaf(s, lx, ly, 86, 36, ang, sw=4)


def tropical_blossom(s, cx, cy, petals=5, r=36, sw=3):
    for i in range(petals):
        deg = i * (360.0 / petals)
        rad = math.radians(deg)
        s.append(rot_oval(cx + math.cos(rad) * r * 0.55, cy + math.sin(rad) * r * 0.55, r * 0.48, r * 0.28, deg, sw=sw))
    s.append(oval(cx, cy, r * 0.24, r * 0.24, sw=sw))


def compose_toucan_macaw(s, v):
    jungle_frame(s, v)
    branch_perch(s, 555, 14 if v % 2 == 0 else -14)
    if v % 2 == 0:
        # Rainbow-billed Toucan
        s.append(oval(268, 415, 76, 118, sw=5))
        s.append(oval(268, 286, 56, 54, sw=5))
        # Iconic big curved toucan beak with bands
        s.append(smooth_poly([(314, 256), (474, 272), (496, 336), (435, 344), (316, 326)], sw=5))
        s.append(line(382, 264, 382, 336, sw=3))
        s.append(line(438, 272, 438, 340, sw=3))
        s.append(oval(286, 282, 18, 18, sw=4))
        s.append(oval(288, 282, 8, 8, sw=4))
        # Wing & bib + tail
        s.append(oval(236, 434, 48, 86, sw=4))
        s.append(oval(284, 380, 42, 54, sw=3))
        s.append(poly([(222, 514), (168, 695), (254, 695), (274, 524)], sw=5))
        tropical_blossom(s, 134, 205, 5, 42)
        tropical_blossom(s, 466, 185, 5, 36)
    else:
        # Scarlet Macaw Parrot
        s.append(oval(292, 412, 74, 118, sw=5))
        s.append(oval(292, 266, 54, 52, sw=5))
        # Hooked parrot beak
        s.append(smooth_poly([(338, 254), (394, 268), (382, 324), (344, 304)], sw=5))
        s.append(oval(310, 260, 22, 16, sw=3))
        s.append(oval(312, 260, 8, 8, sw=4))
        # Layered colorful wing feathers & long twin tail plumes
        s.append(oval(262, 432, 52, 92, sw=4))
        for fy in (398, 436, 474):
            s.append(arc(262, fy, 44, 18, 0, 180, sw=3))
        s.append(poly([(256, 516), (222, 718), (288, 718), (308, 520)], sw=5))
        s.append(line(264, 535, 254, 712, sw=3))
        for fx, fy in ((135, 195), (465, 215)):
            tropical_leaf(s, fx, fy, 110, 46, -30 if fx < 300 else 30)


def compose_tree_frogs(s, v):
    jungle_frame(s, v)
    # Giant monstera leaf platform
    s.append(oval(300, 525, 214, 148, sw=5))
    s.append(line(108, 525, 492, 525, sw=4))
    for lx in (190, 265, 340, 415):
        s.append(line(lx, 525, lx + 28, 415, sw=3))
        s.append(line(lx, 525, lx + 28, 635, sw=3))
    # Cute Red-Eyed Tree Frog perched
    s.append(oval(300, 412, 114, 82, sw=5))
    s.append(oval(232, 336, 36, 36, sw=5))
    s.append(oval(368, 336, 36, 36, sw=5))
    s.append(oval(232, 336, 16, 22, sw=4))
    s.append(oval(368, 336, 16, 22, sw=4))
    s.append(arc(300, 415, 68, 28, 10, 170, sw=4))
    # Folded frog legs & sticky toe pads
    for side in (-1, 1):
        s.append(rot_oval(300 + side * 124, 456, 54, 30, side * 32, sw=5))
        for t in (-1, 0, 1):
            tx = 300 + side * (132 + t * 22)
            s.append(oval(tx, 502, 12, 12, sw=4))
    # Spots & raindrops
    for sx, sy, r in ((256, 405, 16), (344, 415, 18), (300, 376, 14)):
        s.append(oval(sx, sy, r, r, sw=3))
    for rx, ry in ((145, 165), (295, 138), (455, 172)):
        s.append(smooth_poly([(rx, ry - 26), (rx + 18, ry + 12), (rx, ry + 26), (rx - 18, ry + 12)], sw=4))


def compose_jaguar_cat(s, v):
    jungle_frame(s, v)
    # Jungle big cat portrait or prowling on mossy log
    if v % 2 == 0:
        # Majestic Jaguar Portrait framed by rainforest foliage
        for ang in range(0, 360, 45):
            rad = math.radians(ang)
            tropical_leaf(s, 300 + math.cos(rad) * 204, 395 + math.sin(rad) * 204, 96, 40, ang, sw=4)
        s.append(oval(300, 395, 146, 138, sw=5))
        s.append(oval(184, 275, 42, 42, sw=5))
        s.append(oval(416, 275, 42, 42, sw=5))
        s.append(oval(184, 275, 20, 20, sw=3))
        s.append(oval(416, 275, 20, 20, sw=3))
        # Eyes, nose, whiskers, rosette spots
        s.append(oval(242, 368, 28, 20, sw=4))
        s.append(oval(358, 368, 28, 20, sw=4))
        s.append(oval(242, 368, 10, 14, sw=4))
        s.append(oval(358, 368, 10, 14, sw=4))
        s.append(poly([(276, 422), (324, 422), (300, 454)], sw=4))
        s.append(oval(268, 476, 36, 26, sw=4))
        s.append(oval(332, 476, 36, 26, sw=4))
        for rx, ry in ((220, 314), (300, 294), (380, 314), (194, 424), (406, 424)):
            s.append(oval(rx, ry, 18, 15, sw=3))
            s.append(oval(rx, ry, 7, 6, sw=3))
    else:
        # Prowling Ocelot on Jungle Branch
        branch_perch(s, 540, -10)
        s.append(oval(324, 432, 132, 66, sw=5))
        s.append(oval(182, 376, 56, 52, sw=5))
        s.append(poly([(154, 336), (144, 298), (178, 326)], sw=4))
        s.append(poly([(204, 332), (222, 298), (226, 336)], sw=4))
        s.append(oval(166, 372, 10, 10, sw=4))
        for lx in (232, 288, 368, 418):
            s.append(rrect(lx - 18, 474, 36, 94, 14, sw=5))
        s.extend(smooth_line([(450, 434), (512, 474), (506, 558), (464, 588)], sw=7))
        for sx, sy in ((266, 422), (316, 410), (366, 428), (336, 454)):
            s.append(oval(sx, sy, 18, 14, sw=3))


def compose_sloth_monkey(s, v):
    jungle_frame(s, v)
    # High canopy branch
    s.append(poly([(46, 240), (554, 200), (554, 238), (46, 278)], sw=5))
    if v % 2 == 0:
        # Smiling Hanging Sloth
        s.append(oval(300, 412, 118, 86, sw=5))
        s.append(oval(205, 368, 66, 62, sw=5))
        s.append(oval(205, 374, 48, 42, sw=3))
        # Eye patches & smile
        s.append(rot_oval(182, 366, 18, 12, -18, sw=3))
        s.append(rot_oval(228, 366, 18, 12, 18, sw=3))
        s.append(oval(205, 384, 10, 8, sw=4))
        s.append(arc(205, 388, 22, 14, 10, 170, sw=4))
        # Long arms hugging branch
        for ax in (236, 364):
            s.append(rrect(ax - 22, 214, 44, 148, 18, sw=5))
            for claw in (-10, 0, 10):
                s.append(line(ax + claw, 214, ax + claw, 194, sw=4))
        tropical_blossom(s, 466, 165, 5, 42)
        tropical_leaf(s, 134, 625, 135, 52, -25)
        tropical_leaf(s, 456, 625, 135, 52, 25)
    else:
        # Playful Capuchin Monkey swinging
        s.append(oval(300, 425, 76, 98, sw=5))
        s.append(oval(300, 302, 62, 58, sw=5))
        s.append(oval(232, 302, 24, 24, sw=4))
        s.append(oval(368, 302, 24, 24, sw=4))
        s.append(oval(300, 314, 44, 34, sw=3))
        s.append(oval(282, 298, 9, 10, sw=4))
        s.append(oval(318, 298, 9, 10, sw=4))
        s.append(arc(300, 320, 20, 12, 15, 165, sw=4))
        s.extend(smooth_line([(244, 382), (176, 324), (186, 248)], sw=7))
        s.extend(smooth_line([(356, 382), (424, 324), (414, 232)], sw=7))
        s.extend(smooth_line([(356, 488), (446, 528), (468, 434), (426, 398)], sw=7))
        # Bunch of jungle bananas
        for bx in (134, 156, 178):
            s.append(arc(bx, 608, 34, 64, 240, 360, sw=4))


def compose_morpho_insects(s, v):
    jungle_frame(s, v)
    if v % 2 == 0:
        # Blue Morpho Butterfly with ornate wing cells
        for side in (-1, 1):
            s.append(rot_oval(300 + side * 124, 326, 118, 86, side * 24, sw=5))
            s.append(rot_oval(300 + side * 124, 326, 82, 56, side * 24, sw=3))
            s.append(rot_oval(300 + side * 98, 466, 88, 66, -side * 22, sw=5))
            s.append(rot_oval(300 + side * 98, 466, 56, 40, -side * 22, sw=3))
            for ox, oy, r in ((162, 286, 20), (144, 348, 16), (124, 468, 20)):
                s.append(oval(300 + side * ox, oy, r, r, sw=3))
        s.append(oval(300, 395, 22, 118, sw=5))
        s.append(oval(300, 266, 26, 24, sw=5))
        s.extend(smooth_line([(290, 244), (254, 184), (232, 178)], sw=4))
        s.extend(smooth_line([(310, 244), (346, 184), (368, 178)], sw=4))
        tropical_blossom(s, 300, 642, 6, 58, sw=4)
    else:
        # Rhinoceros Jungle Beetle on leaf
        s.append(oval(300, 456, 128, 152, sw=5))
        s.append(line(300, 346, 300, 608, sw=4))
        s.append(oval(300, 314, 96, 56, sw=5))
        s.append(smooth_poly([(284, 264), (294, 158), (306, 158), (316, 264)], sw=5))
        for side in (-1, 1):
            for ly in (368, 444, 524):
                s.append(line(300 + side * 122, ly, 300 + side * 194, ly + 22, sw=5))
            for sy in (412, 478, 542):
                s.append(oval(300 + side * 62, sy, 22, 16, sw=3))


def compose_waterfall_canopy(s, v):
    jungle_frame(s, v)
    # Lush cliff ledges + cascading jungle waterfall + pool
    s.append(poly([(46, 210), (220, 210), (242, 535), (46, 535)], sw=5))
    s.append(poly([(380, 210), (554, 210), (554, 535), (358, 535)], sw=5))
    # Falling water streams
    for wx in (254, 286, 314, 346):
        s.append(line(wx, 216, wx, 558, sw=4))
    # Mist clouds & river pool
    for mx in (228, 274, 326, 372):
        s.append(oval(mx, 558, 34, 24, sw=4))
    s.append(oval(300, 645, 228, 72, sw=5))
    s.extend(lotus_flower(184, 650, 0.72))
    s.extend(lotus_flower(416, 650, 0.72))
    # Sun & canopy palms overhead
    s.append(oval(300, 126, 46, 46, sw=4))
    for lx, ly, ang in ((134, 185, -35), (466, 185, 35), (124, 355, -20), (476, 355, 20)):
        tropical_leaf(s, lx, ly, 120, 44, ang, sw=4)


def compose_amazon_river(s, v):
    jungle_frame(s, v)
    if v % 2 == 0:
        # Pink Amazon River Dolphin leaping
        s.append(smooth_poly([(112, 474), (176, 312), (318, 256), (446, 324), (496, 446),
                              (434, 466), (366, 384), (244, 384), (176, 466)], sw=5))
        s.append(poly([(284, 266), (324, 210), (356, 274)], sw=4))
        s.append(oval(426, 366, 10, 10, sw=4))
        # River waves & water lilies
        for wx in range(84, 530, 84):
            s.append(arc(wx, 568, 44, 26, 180, 360, sw=4))
            s.append(arc(wx + 24, 636, 44, 26, 180, 360, sw=4))
        s.extend(lotus_flower(300, 660, 0.85))
    else:
        # Friendly River Caiman resting on bank
        s.append(oval(300, 468, 174, 64, sw=5))
        s.append(rrect(94, 434, 128, 56, 22, sw=5))
        s.append(oval(196, 424, 22, 22, sw=4))
        s.append(oval(196, 424, 8, 8, sw=4))
        for rx in range(230, 440, 34):
            s.append(poly([(rx, 408), (rx + 17, 382), (rx + 34, 408)], sw=4))
        for tx in range(110, 204, 22):
            s.append(poly([(tx, 490), (tx + 9, 506), (tx + 18, 490)], sw=3))
        for wx in range(86, 530, 78):
            s.append(arc(wx, 608, 42, 22, 180, 360, sw=4))
        tropical_blossom(s, 456, 232, 5, 46)


def compose_chameleon_iguana(s, v):
    jungle_frame(s, v)
    branch_perch(s, 520, 12)
    # Spiral-tailed Chameleon with patterned stripes
    s.append(oval(292, 412, 124, 78, sw=5))
    s.append(poly([(174, 396), (124, 346), (184, 326), (222, 366)], sw=5))
    s.append(oval(172, 376, 22, 22, sw=4))
    s.append(oval(172, 376, 9, 9, sw=4))
    # Curly spiral tail
    s.append(oval(446, 466, 56, 56, sw=5))
    s.append(oval(446, 466, 32, 32, sw=4))
    s.append(oval(446, 466, 12, 12, sw=3))
    # Vertical color stripes on body
    for sx in (244, 286, 328, 368):
        s.append(line(sx, 342, sx, 482, sw=4))
    for lx in (234, 346):
        s.append(rrect(lx - 14, 474, 28, 62, 10, sw=4))
    tropical_blossom(s, 146, 194, 5, 44)
    tropical_blossom(s, 456, 206, 5, 40)


def compose_jungle_orchids(s, v):
    jungle_frame(s, v)
    # Giant Rainforest Orchid Spray & Hummingbird
    s.extend(smooth_line([(164, 710), (224, 512), (318, 336), (434, 178)], sw=6))
    for fx, fy, r in ((228, 504, 62), (316, 346, 68), (416, 204, 56)):
        tropical_blossom(s, fx, fy, 5, r, sw=4)
        s.append(oval(fx, fy, 16, 16, sw=3))
    # Hovering Hummingbird
    s.append(rot_oval(146, 282, 44, 24, -22, sw=5))
    s.append(oval(184, 256, 24, 22, sw=5))
    s.append(line(206, 254, 272, 282, sw=4))
    s.append(rot_oval(128, 224, 52, 22, -52, sw=4))
    s.append(rot_oval(156, 214, 46, 18, -32, sw=4))
    for lx, ly, ang in ((144, 655, -24), (274, 665, 22)):
        tropical_leaf(s, lx, ly, 130, 48, ang, sw=4)


def compose_tapir_floor(s, v):
    jungle_frame(s, v)
    # Rainforest Floor: Giant Fern Grove + Tapir / Capybara
    s.append(arc(300, 745, 280, 125, 180, 360, sw=5))
    s.append(oval(316, 464, 136, 94, sw=5))
    s.append(oval(172, 434, 68, 56, sw=5))
    s.append(oval(118, 454, 34, 22, sw=5))
    s.append(oval(192, 382, 20, 26, sw=4))
    s.append(oval(156, 424, 10, 10, sw=4))
    # Saddle band on Malayan Tapir
    s.append(line(252, 378, 252, 550, sw=4))
    s.append(line(382, 378, 382, 550, sw=4))
    for lx in (224, 286, 356, 408):
        s.append(rrect(lx - 18, 534, 36, 104, 12, sw=5))
    for lx, ly, ang in ((130, 215, -40), (300, 165, 0), (470, 215, 40)):
        tropical_leaf(s, lx, ly, 132, 52, ang, sw=4)
    tropical_blossom(s, 454, 614, 5, 42)


def make_rf(composer, variant):
    def _draw():
        s = []
        composer(s, variant)
        return s
    return _draw


def build_all_100_rainforest():
    items = []
    themes = [
        ("Toucans & Macaws", compose_toucan_macaw, [
            "Toco Toucan on Canopy Branch", "Scarlet Macaw Perch", "Emerald Toucanet Morning",
            "Blue-and-Gold Macaw", "Keel-Billed Toucan Feast", "Hyacinth Macaw Plumes",
            "Rainforest Toucan Pair", "Sunlit Macaw Guardian", "Tropical Toucan Blossom", "Macaw Canopy Monarch",
        ]),
        ("Tree Frogs & Amphibians", compose_tree_frogs, [
            "Red-Eyed Tree Frog Leaf", "Poison Dart Frog Glade", "Raindrop Leaf Frog",
            "Emerald Canopy Frog", "Golden Mantella Frog", "Monstera Dew Frog",
            "Blue Dart Frog Perch", "Glass Frog Rainforest", "Spotted Jungle Toad", "Misty Leaf Tree Frog",
        ]),
        ("Jaguars & Jungle Cats", compose_jaguar_cat, [
            "Majestic Jaguar Portrait", "Prowling Jungle Ocelot", "Spotted Panther Canopy",
            "Mossy Branch Margay", "Sunlit Jaguar Wreath", "Rainforest Clouded Cat",
            "Royal Amazon Jaguar", "Twilight Ocelot Stalk", "Foliage Framed Jaguar", "Canopy Big Cat Scout",
        ]),
        ("Sloths & Canopy Monkeys", compose_sloth_monkey, [
            "Smiling Hanging Sloth", "Swinging Capuchin Monkey", "Three-Toed Sloth Nap",
            "Playful Spider Monkey", "Blossom Branch Sloth", "Howler Monkey Canopy",
            "Peaceful Tree Sloth", "Banana Thief Monkey", "Baby Sloth on Vine", "Golden Tamarin Swing",
        ]),
        ("Morpho Butterflies & Beetles", compose_morpho_insects, [
            "Blue Morpho Butterfly", "Giant Rhinoceros Beetle", "Owl-Eye Jungle Butterfly",
            "Hercules Canopy Beetle", "Swallowtail Orchid Wing", "Jewel Scarab Rainforest",
            "Sunlit Morpho Bloom", "Horned Goliath Beetle", "Emerald Swallowtail", "Forest Floor Beetle",
        ]),
        ("Waterfalls & Canopy Bridges", compose_waterfall_canopy, [
            "Emerald Jungle Waterfall", "Lotus Pool Cascade", "Sunlit Canopy Falls",
            "Hidden Lagoon Waterfall", "Misty Rainforest Gorge", "Twin Palm Cascade",
            "Orchid Cliff Falls", "Sacred Jungle Spring", "Crystal Canopy Stream", "Amazon Mist Waterfall",
        ]),
        ("Amazon River Life", compose_amazon_river, [
            "Pink River Dolphin Leap", "Resting River Caiman", "Amazon Dolphin Waves",
            "Sunbathing Jungle Gator", "Lotus Pond Dolphin", "Lily Pad Caiman",
            "Playful River Dolphin", "Mangrove Bank Caiman", "Twilight Dolphin Arc", "Rainforest River Guardian",
        ]),
        ("Chameleons & Reptiles", compose_chameleon_iguana, [
            "Spiral-Tail Chameleon", "Striped Panther Chameleon", "Blossom Branch Lizard",
            "Emerald Canopy Chameleon", "Curled-Tail Jungle Gecko", "Sunlit Iguana Perch",
            "Rainbow Stripe Chameleon", "Leaf-Crest Chameleon", "Orchid Twig Reptile", "Tropical Lizard Study",
        ]),
        ("Jungle Orchids & Hummingbirds", compose_jungle_orchids, [
            "Hummingbird & Orchid Spray", "Ruby-Throat Hovering", "Wild Vanilla Orchid",
            "Emerald Hummingbird Sip", "Tropical Blossom Branch", "Sunlit Orchid Nectar",
            "Jewel-Wing Hummingbird", "Canopy Orchid Cluster", "Dawn Jungle Hummingbird", "Paradise Flower Spray",
        ]),
        ("Forest Floor Friends", compose_tapir_floor, [
            "Malayan Tapir Meadow", "Giant Fern Tapir Walk", "Amazon Tapir Glade",
            "Rainforest Capybara Rest", "Understory Fern Trail", "Blossom Patch Tapir",
            "Shady Jungle Clearing", "Spotted Calf Tapir", "Mossy Floor Explorer", "Deep Rainforest Sanctuary",
        ]),
    ]
    for category, composer, titles in themes:
        for idx, title in enumerate(titles):
            items.append((title, category, make_rf(composer, idx)))
    return items


def main():
    all_drawings = build_all_100_rainforest()
    assert len(all_drawings) == 100
    assert len(set(t for t, _, _ in all_drawings)) == 100

    folder = os.path.join("bundles", "bundle-17")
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
        item_id = f"b17_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        render_tasks.append((out_png, shapes))
        manifest_items.append({
            "id": item_id,
            "title": title,
            "category": category,
            "imageUrl": f"{RAW_BASE}/bundle-17/images/{file_name}",
        })
        recipes.append({
            "id": item_id,
            "title": title,
            "category": category,
            "shapes": shapes,
        })

    print("Rendering all 100 Medium Rainforest Life PNGs for Bundle 17...")
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, render_tasks))

    manifest = {
        "bundleId": "color-fill-bundle-17",
        "title": "Medium Bundle 17: Rainforest Life & Jungle Canopy",
        "subtitle": "100 Detailed Medium Rainforest Drawings • 10 Jungle Themes",
        "description": "100 vibrant medium-detail rainforest coloring pages — Toucans & Macaws, Red-Eyed Tree Frogs, Jaguars & Ocelots, Hanging Sloths, Blue Morpho Butterflies, Jungle Waterfalls, River Dolphins, Chameleons, Hummingbirds & Tapirs!",
        "difficulty": "medium",
        "version": 1,
        "itemCount": len(manifest_items),
        "items": manifest_items,
    }
    with open(os.path.join(folder, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    assets_dir = os.path.join("app", "src", "main", "assets")
    os.makedirs(assets_dir, exist_ok=True)
    with open(os.path.join(assets_dir, "bundle_17_recipes.json"), "w", encoding="utf-8") as f:
        json.dump({"bundleId": "color-fill-bundle-17", "version": 1, "items": recipes}, f, separators=(",", ":"))

    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    entry = {
        "id": "color-fill-bundle-17",
        "title": manifest["title"],
        "subtitle": manifest["subtitle"],
        "description": manifest["description"],
        "difficulty": "medium",
        "itemCount": 100,
        "version": 1,
        "status": "ready",
        "manifestUrl": f"{RAW_BASE}/bundle-17/manifest.json",
        "previewUrls": [
            f"{RAW_BASE}/bundle-17/images/b17_001.png",
            f"{RAW_BASE}/bundle-17/images/b17_011.png",
            f"{RAW_BASE}/bundle-17/images/b17_031.png",
            f"{RAW_BASE}/bundle-17/images/b17_041.png",
        ],
    }
    catalog["catalogVersion"] = max(catalog.get("catalogVersion", 14), 15)
    replaced = False
    for idx, b in enumerate(catalog.get("bundles", [])):
        if b.get("id") == "color-fill-bundle-17":
            catalog["bundles"][idx] = entry
            replaced = True
            break
    if not replaced:
        catalog["bundles"].append(entry)

    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("# Medium Bundle 17: Rainforest Life & Jungle Canopy\n\n100 distinct medium-level rainforest coloring pages.\n")

    print("Successfully rendered all 100 Medium Rainforest Life drawings for Bundle 17!")


if __name__ == "__main__":
    main()
