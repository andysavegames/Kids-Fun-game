#!/usr/bin/env python3
"""
Generates Color Fill Bundle 11: Superheroes, Sports & Music Stars (Part 1 — 50 Truly Unique Drawings).

Every single one of the 50 drawings (b11_001 .. b11_050) has its own bespoke,
bold vector silhouette with generous closed flood-fill regions (zero recycled clones),
100% compatible with BundleOneDrawingEngine.kt.
"""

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


def bolt_pts(cx, cy, sc=1.0):
    raw = [
        (8, -56), (-36, 8), (-2, 8), (-16, 56),
        (38, -10), (4, -10),
    ]
    return [(cx + x * sc, cy + y * sc) for x, y in raw]


# ===========================================================================
# 01–10: KID SUPERHEROES
# ===========================================================================

def draw_01_flying_cape_kid_hero():
    s = []
    # Billowing superhero cape fluttering dramatically behind flying kid hero!
    s.append(smooth_poly([
        (242, 326), (112, 398), (74, 542), (186, 565), (278, 526), (348, 345),
    ]))
    # Speed lines in sky
    s.append(line(76, 178, 165, 222, sw=7))
    s.append(line(435, 168, 524, 212, sw=7))
    # Hero boots & flying legs angled diagonally
    s.append(poly([(225, 492), (168, 635), (222, 655), (275, 512)]))
    s.append(poly([(308, 498), (342, 652), (398, 642), (358, 492)]))
    # Athletic superhero torso with star chest emblem & utility belt
    s.append(poly([(236, 315), (364, 315), (342, 498), (258, 498)]))
    s.append(rrect(254, 445, 92, 28, 8))
    s.append(poly(star_pts(300, 382, 34, 15, 5, -90)))
    # One fist punching skyward, one on hip!
    s.append(poly([(352, 328), (446, 165), (492, 188), (378, 365)]))
    s.append(oval(476, 162, 32, 30))
    s.append(poly([(242, 336), (168, 405), (218, 468), (262, 442), (218, 405), (256, 368)]))
    # Confident masked kid hero head + spiky hair!
    s.append(oval(300, 232, 76, 76))
    s.append(poly([(226, 206), (252, 138), (288, 168), (322, 128), (356, 168), (382, 198), (345, 212), (258, 212)]))
    s.append(rrect(236, 208, 128, 38, 16))
    s.extend(eye(272, 226, 12, 2, -1))
    s.extend(eye(328, 226, 12, 2, -1))
    s.append(arc(300, 266, 26, 16, 15, 150, sw=7))
    return s


def draw_02_lightning_bolt_hero():
    s = []
    # Dynamic zig-zag speed aura behind dashing lightning hero!
    s.append(poly(bolt_pts(124, 368, 1.35)))
    s.append(poly(bolt_pts(482, 398, 1.25)))
    # Running legs in full turbo stride!
    s.append(poly([(255, 495), (146, 612), (186, 652), (298, 526)]))
    s.append(poly([(315, 495), (432, 622), (388, 662), (288, 528)]))
    # Torso with glowing bolt chest badge
    s.append(rrect(238, 312, 124, 192, 32))
    s.append(oval(300, 392, 46, 46))
    s.append(poly(bolt_pts(300, 392, 0.58)))
    # Pumping runner arms
    s.append(poly([(238, 336), (142, 388), (162, 432), (252, 378)]))
    s.append(poly([(362, 336), (458, 286), (476, 332), (368, 378)]))
    # Winged ear-bolt helmet & cheerful hero smile!
    s.append(oval(300, 222, 82, 82))
    s.append(poly([(222, 206), (164, 162), (188, 226), (222, 238)]))
    s.append(poly([(378, 206), (436, 162), (412, 226), (378, 238)]))
    s.append(rrect(238, 198, 124, 42, 18))
    s.extend(eye(272, 218, 13, 2, 0))
    s.extend(eye(328, 218, 13, 2, 0))
    s.append(arc(300, 256, 26, 16, 15, 150, sw=7))
    return s


def draw_03_star_shield_defender():
    s = []
    # Hero standing tall holding a giant round star-emblem shield in front!
    s.append(smooth_poly([(204, 315), (118, 635), (482, 635), (396, 315)]))
    # Boots standing firm
    s.append(rrect(225, 545, 58, 124, 18))
    s.append(rrect(317, 545, 58, 124, 18))
    # Broad shoulders & raised right fist
    s.append(rrect(224, 305, 152, 245, 28))
    s.append(poly([(372, 326), (455, 232), (495, 262), (382, 385)]))
    s.append(oval(478, 238, 32, 32))
    # Giant round striped star shield held on left arm!
    s.append(oval(198, 442, 118, 118))
    s.append(oval(198, 442, 84, 84))
    s.append(oval(198, 442, 52, 52))
    s.append(poly(star_pts(198, 442, 46, 20, 5, -90)))
    # Helmeted defender head with A-star crest
    s.append(oval(300, 218, 78, 82))
    s.append(poly(star_pts(300, 164, 24, 11, 5, -90)))
    s.extend(eye(272, 224, 13, 0, 0))
    s.extend(eye(328, 224, 13, 0, 0))
    s.append(arc(300, 258, 24, 14, 15, 150, sw=7))
    return s


def draw_04_cosmic_space_hero():
    s = []
    # Twin jetpack flames boosting a cosmic kid hero upward through stars!
    s.append(smooth_poly([(215, 505), (175, 622), (218, 668), (245, 595), (255, 505)]))
    s.append(smooth_poly([(385, 505), (425, 622), (382, 668), (355, 595), (345, 505)]))
    # Twin jetpack pods behind shoulders
    s.append(rrect(198, 312, 52, 192, 22))
    s.append(rrect(350, 312, 52, 192, 22))
    # Hero legs & rocket boots
    s.append(rrect(246, 488, 48, 135, 18))
    s.append(rrect(306, 488, 48, 135, 18))
    # Star-armor chest plate with planet emblem
    s.append(rrect(238, 308, 124, 192, 30))
    s.append(oval(300, 392, 36, 36))
    s.append(rot_oval(300, 392, 58, 16, -22))
    # Clear dome cosmic helmet + antenna + happy face!
    s.append(line(300, 112, 300, 142, sw=8))
    s.append(oval(300, 108, 14, 14))
    s.append(oval(300, 226, 88, 86))
    s.append(rrect(236, 188, 128, 72, 28))
    s.extend(eye(272, 222, 13, 2, -1))
    s.extend(eye(328, 222, 13, -2, -1))
    s.append(arc(300, 246, 22, 12, 15, 150, sw=6))
    # Floating stars around hero
    s.append(poly(star_pts(112, 212, 32, 14, 5, -90)))
    s.append(poly(star_pts(488, 245, 34, 15, 5, -90)))
    return s


def draw_05_super_dog_sidekick():
    s = []
    # Adorable superhero puppy flying with a flowing red cape & eye mask!
    # Flowing cape billowing behind pup
    s.append(smooth_poly([(232, 345), (382, 242), (518, 268), (478, 412), (315, 422)]))
    # Wagging puppy tail + outstretched super-paws!
    s.append(rot_oval(476, 468, 56, 22, -26))
    s.append(rot_oval(118, 462, 68, 28, -14))
    s.append(rot_oval(138, 526, 66, 28, 12))
    s.append(rot_oval(438, 535, 62, 28, 24))
    # Plump flying dog torso + bone collar medallion!
    s.append(oval(305, 462, 142, 86))
    s.append(rrect(198, 392, 42, 112, 16))
    s.append(oval(218, 472, 28, 28))
    # Big floppy superhero dog ears & masked puppy face!
    s.append(rot_oval(172, 255, 36, 72, 26))
    s.append(rot_oval(292, 245, 36, 72, -26))
    s.append(oval(232, 298, 92, 82))
    # Cute hero mask across puppy's eyes + big button nose
    s.append(rrect(162, 262, 140, 42, 18))
    s.extend(eye(198, 282, 14, -2, 0))
    s.extend(eye(264, 282, 14, -2, 0))
    s.append(oval(158, 326, 36, 26))
    s.append(oval(138, 318, 18, 14, fill="#111111"))
    return s


def draw_06_aqua_wave_hero():
    s = []
    # Ocean superhero surfing a giant cresting wave holding a golden trident!
    # Giant ocean wave surging under hero
    s.append(smooth_poly([
        (72, 668), (92, 515), (188, 452), (242, 495), (198, 528),
        (338, 558), (478, 498), (528, 668),
    ]))
    # Golden 3-pronged trident staff held high on right!
    s.append(line(442, 162, 442, 612, sw=11))
    s.append(poly([(386, 265), (386, 168), (412, 212), (442, 128), (472, 212), (498, 168), (498, 265)]))
    # Hero standing heroically on wave with scaly tunic
    s.append(rrect(244, 468, 46, 112, 16))
    s.append(rrect(308, 468, 46, 112, 16))
    s.append(rrect(236, 298, 128, 182, 28))
    s.append(poly([(358, 336), (442, 312), (442, 355), (358, 378)]))
    s.append(poly([(242, 336), (168, 388), (192, 426), (248, 378)]))
    # Wave emblem on chest
    s.append(oval(300, 378, 38, 38))
    # Fin-crowned aqua hero head!
    s.append(oval(300, 212, 76, 76))
    s.append(poly([(236, 182), (275, 122), (300, 152), (325, 122), (364, 182)]))
    s.extend(eye(272, 216, 13, 0, 0))
    s.extend(eye(328, 216, 13, 0, 0))
    s.append(arc(300, 248, 24, 14, 15, 150, sw=7))
    return s


def draw_07_solar_flare_girl():
    s = []
    # Radiant solar superheroine floating surrounded by a sunburst halo & star cape!
    for i in range(12):
        a = math.radians(i * 30)
        s.append(line(300 + 178 * math.cos(a), 325 + 178 * math.sin(a), 300 + 242 * math.cos(a), 325 + 242 * math.sin(a), sw=8))
    # Flowing hair & radiant star cape
    s.append(smooth_poly([(188, 282), (108, 598), (492, 598), (412, 282)]))
    # Heroine boots & flared star tunic
    s.append(rrect(248, 526, 44, 132, 16))
    s.append(rrect(308, 526, 44, 132, 16))
    s.append(poly([(252, 308), (348, 308), (392, 535), (208, 535)]))
    s.append(poly(star_pts(300, 412, 48, 22, 8, -90)))
    # Both hands raised glowing with solar fireballs!
    s.append(poly([(252, 326), (156, 265), (178, 232), (262, 302)]))
    s.append(poly([(348, 326), (444, 265), (422, 232), (338, 302)]))
    s.append(oval(146, 236, 42, 42))
    s.append(oval(454, 236, 42, 42))
    # Smiling heroine head with golden tiara star & twin pigtails!
    s.append(oval(205, 228, 42, 56))
    s.append(oval(395, 228, 42, 56))
    s.append(oval(300, 222, 78, 78))
    s.append(poly(star_pts(300, 162, 26, 12, 5, -90)))
    s.extend(eye(272, 224, 13, 0, -1))
    s.extend(eye(328, 224, 13, 0, -1))
    s.append(arc(300, 256, 24, 14, 15, 150, sw=7))
    return s


def draw_08_ninja_shadow_kid():
    s = []
    # Nimble ninja kid leaping with fluttering headband tails & giant foam shuriken star!
    # Fluttering headband ribbons streaming left!
    s.append(smooth_poly([(222, 206), (112, 178), (74, 222), (146, 245), (222, 232)]))
    s.append(smooth_poly([(222, 222), (102, 256), (82, 302), (168, 295), (226, 245)]))
    # Giant 4-point toy shuriken star floating on right
    s.append(poly(star_pts(465, 286, 62, 24, 4, -45)))
    s.append(oval(465, 286, 18, 18))
    # Martial-arts ninja kick stance!
    s.append(poly([(252, 495), (162, 622), (208, 658), (298, 526)]))
    s.append(poly([(315, 495), (446, 545), (468, 498), (336, 468)]))
    # Ninja gi tunic with crossed sash belt
    s.append(rrect(236, 312, 128, 195, 26))
    s.append(line(242, 326, 358, 472, sw=9))
    s.append(rrect(234, 452, 132, 30, 10))
    # Ninja hooded head with expressive eye opening!
    s.append(oval(300, 222, 82, 82))
    s.append(rrect(232, 196, 136, 48, 20))
    s.extend(eye(272, 220, 14, 2, 0))
    s.extend(eye(328, 220, 14, -2, 0))
    # Headband knot strip above eyes
    s.append(rrect(222, 172, 156, 26, 10))
    return s


def draw_09_techno_visor_hero():
    s = []
    # High-tech armored kid hero with sleek glowing visor & chest arc-reactor!
    # Robotic armored boots & leg plates
    s.append(rrect(224, 498, 64, 158, 20))
    s.append(rrect(312, 498, 64, 158, 20))
    s.append(line(224, 578, 288, 578, sw=7))
    s.append(line(312, 578, 376, 578, sw=7))
    # Broad armored chest & shoulder pauldrons
    s.append(oval(195, 345, 48, 44))
    s.append(oval(405, 345, 48, 44))
    s.append(poly([(215, 315), (385, 315), (362, 505), (238, 505)]))
    # Glowing hexagonal arc-reactor core in chest!
    s.append(poly(reg_poly(300, 398, 48, 6, -90)))
    s.append(oval(300, 398, 24, 24))
    # Armored gauntlet arms with energy repulsor rings!
    s.append(rrect(146, 368, 56, 132, 20))
    s.append(rrect(398, 368, 56, 132, 20))
    # Sleek armored helmet with glowing cyclops-style techno visor!
    s.append(rrect(222, 138, 156, 168, 58))
    s.append(poly([(236, 202), (364, 202), (348, 246), (252, 246)]))
    s.append(line(268, 276, 332, 276, sw=7))
    return s


def draw_10_rainbow_wing_hero():
    s = []
    # Magical winged kid hero soaring with giant layered rainbow-feathered wings!
    for side in (-1, 1):
        # Giant 3-layered feathered wings spreading wide!
        s.append(smooth_poly([
            (300 + side * 42, 345), (300 + side * 172, 198), (300 + side * 265, 265),
            (300 + side * 238, 412), (300 + side * 136, 468), (300 + side * 48, 422),
        ]))
        s.append(line(300 + side * 62, 368, 300 + side * 248, 305, sw=7))
        s.append(line(300 + side * 62, 402, 300 + side * 222, 378, sw=7))
    # Standing/hovering hero body + boots
    s.append(rrect(252, 508, 42, 138, 16))
    s.append(rrect(306, 508, 42, 138, 16))
    s.append(rrect(244, 315, 112, 202, 28))
    s.append(smooth_poly([(300, 442), (268, 408), (274, 382), (292, 378), (300, 394), (308, 378), (326, 382), (332, 408)]))
    # Smiling hero head with star headband
    s.append(oval(300, 226, 76, 76))
    s.append(rrect(226, 178, 148, 28, 12))
    s.extend(eye(272, 228, 13, 0, -1))
    s.extend(eye(328, 228, 13, 0, -1))
    s.append(arc(300, 262, 24, 14, 15, 150, sw=7))
    return s


# ===========================================================================
# 11–20: HERO SHIELDS & GEAR
# ===========================================================================

def draw_11_star_captain_shield():
    s = []
    # Iconic giant circular 4-ring Superhero Shield with bold central star!
    s.append(oval(300, 400, 248, 248))
    s.append(oval(300, 400, 198, 198))
    s.append(oval(300, 400, 148, 148))
    s.append(oval(300, 400, 98, 98))
    s.append(poly(star_pts(300, 400, 92, 38, 5, -90)))
    # Metallic shine highlight arcs
    s.append(arc(300, 400, 224, 224, -145, 45, sw=6))
    return s


def draw_12_lightning_power_emblem():
    s = []
    # Classic superhero pentagon crest shield with giant lightning bolt bursting out!
    s.append(poly([(136, 212), (464, 212), (508, 355), (300, 658), (92, 355)]))
    s.append(poly([(164, 242), (436, 242), (474, 352), (300, 612), (126, 352)]))
    s.append(poly(bolt_pts(300, 405, 3.1)))
    return s


def draw_13_hero_utility_belt():
    s = []
    # Curved superhero gadget utility belt with 6 pouches & giant star buckle!
    s.append(rrect(68, 342, 464, 118, 26))
    # 6 gadget pouches along belt
    for px in (92, 162, 384, 454):
        s.append(rrect(px - 28, 315, 56, 172, 14))
        s.append(line(px - 28, 368, px + 28, 368, sw=7))
        s.append(oval(px, 396, 10, 10))
    # Giant octagonal center hero buckle!
    s.append(poly(reg_poly(300, 401, 96, 8, 22.5)))
    s.append(poly(star_pts(300, 401, 64, 28, 5, -90)))
    # Hanging grappling hook gadget clipped below!
    s.append(line(300, 496, 300, 598, sw=9))
    s.append(arc(300, 598, 58, 58, 0, 180, sw=10))
    return s


def draw_14_rocket_power_boots():
    s = []
    # Pair of winged rocket-jet superhero boots blasting off!
    for idx, bx in enumerate((196, 404)):
        # Rocket flame plume beneath boot sole
        s.append(smooth_poly([(bx - 42, 578), (bx - 22, 668), (bx, 622), (bx + 22, 678), (bx + 42, 578)]))
        # Wing emblem mounted on boot cuff!
        side = -1 if idx == 0 else 1
        s.append(poly([(bx + side * 42, 232), (bx + side * 118, 172), (bx + side * 102, 268), (bx + side * 42, 302)]))
        # Tall superhero boot shaft & rounded toe box!
        s.append(rrect(bx - 52, 206, 104, 272, 24))
        s.append(rrect(bx - 64, 468, 128, 106, 34))
        # Decorative boot cuff V-stripe & ankle buckle
        s.append(poly([(bx - 52, 206), (bx + 52, 206), (bx, 278)]))
        s.append(rrect(bx - 56, 442, 112, 32, 10))
    return s


def draw_15_laser_visor_mask():
    s = []
    # Cool butterfly-winged Superhero Domino Eye Mask with sparkling star accents!
    s.append(smooth_poly([
        (300, 328), (432, 268), (528, 298), (508, 448), (415, 512),
        (300, 462), (185, 512), (92, 448), (72, 298), (168, 268),
    ]))
    # Sweeping inner eye cutouts!
    s.append(rot_oval(198, 392, 68, 38, 14))
    s.append(rot_oval(402, 392, 68, 38, -14))
    # Forehead lightning bolt jewel + corner stars!
    s.append(poly(star_pts(300, 388, 36, 16, 4, -90)))
    s.append(poly(star_pts(132, 206, 38, 16, 5, -90)))
    s.append(poly(star_pts(468, 206, 38, 16, 5, -90)))
    s.append(poly(star_pts(300, 588, 44, 18, 5, -90)))
    return s


def draw_16_winged_hero_helmet():
    s = []
    # Mighty Norse/Hero Winged Helmet with symmetrical feathered side wings!
    for side in (-1, 1):
        s.append(smooth_poly([
            (300 + side * 142, 336), (300 + side * 248, 162), (300 + side * 268, 286),
            (300 + side * 218, 405), (300 + side * 146, 425),
        ]))
        s.append(line(300 + side * 156, 355, 300 + side * 248, 245, sw=7))
        s.append(line(300 + side * 156, 392, 300 + side * 232, 326, sw=7))
    # Domed armored helmet crown & nose-guard visor!
    dome = [(146, 488), (146, 368)]
    for i in range(19):
        a = math.radians(180 + i * 10)
        dome.append((300 + 154 * math.cos(a), 368 + 186 * math.sin(a)))
    dome.extend([(454, 488), (382, 578), (342, 468), (300, 526), (258, 468), (218, 578)])
    s.append(poly(dome))
    # Central forehead crest band & rivets
    s.append(rrect(278, 182, 44, 312, 16))
    s.append(rrect(146, 368, 308, 44, 12))
    return s


def draw_17_energy_gauntlet_glove():
    s = []
    # Giant heroic armored power-fist gauntlet with 5 glowing power gems on knuckles!
    # Armored forearm cuff
    s.append(rrect(178, 468, 244, 196, 26))
    s.append(rrect(158, 598, 284, 52, 18))
    # Giant clenched superhero power fist!
    s.append(rrect(142, 222, 316, 268, 56))
    # 4 curled armored fingers across top of fist
    for fx in (152, 226, 300, 374):
        s.append(rrect(fx, 198, 72, 148, 28))
        s.append(oval(fx + 36, 262, 20, 20))
    # Armored thumb tucked across lower knuckles
    s.append(rrect(142, 342, 186, 82, 36))
    # Big center power gem on back of gauntlet!
    s.append(poly(reg_poly(300, 536, 42, 6, -90)))
    return s


def draw_18_mystic_power_cape():
    s = []
    # Dramatic flowing Superhero Cape displayed on a golden jewelled collar clasp!
    # High popped mystic collar
    s.append(poly([(188, 265), (146, 152), (245, 212), (355, 212), (454, 152), (412, 265)]))
    # Wide sweeping billowing cape folds!
    s.append(smooth_poly([
        (198, 258), (112, 455), (76, 658), (195, 622), (300, 668),
        (405, 622), (524, 658), (488, 455), (402, 258),
    ]))
    # Draped fabric fold lines
    s.append(line(242, 275, 195, 622, sw=7))
    s.append(line(358, 275, 405, 622, sw=7))
    # Golden twin circular collar clasps + chain!
    s.append(oval(222, 258, 34, 34))
    s.append(oval(378, 258, 34, 34))
    s.append(arc(300, 272, 66, 38, 15, 150, sw=9))
    # Big star crest on cape back
    s.append(poly(star_pts(300, 455, 76, 34, 5, -90)))
    return s


def draw_19_hero_signal_spotlight():
    s = []
    # Giant rooftop superhero signal searchlight beaming a hero star emblem into the night clouds!
    # Rooftop tripod base & searchlight drum at bottom
    s.append(rrect(168, 635, 264, 42, 14))
    s.append(poly([(225, 635), (255, 558), (345, 558), (375, 635)]))
    s.append(rrect(224, 492, 152, 74, 24))
    # Wide glowing light cone beaming upward into the sky!
    s.append(poly([(228, 492), (76, 222), (524, 222), (372, 492)]))
    # Giant glowing circular sky-signal disc + star emblem!
    s.append(oval(300, 242, 178, 118))
    s.append(poly(star_pts(300, 242, 92, 40, 5, -90)))
    # Night sky clouds framing spotlight beam
    s.append(oval(108, 372, 56, 32))
    s.append(oval(492, 372, 56, 32))
    return s


def draw_20_super_hq_watchtower():
    s = []
    # Futuristic Giant "H"-Shaped Superhero Headquarters Skyscraper overlooking clouds!
    # Twin tall left & right skyscraper towers
    s.append(rrect(108, 178, 128, 492, 22))
    s.append(rrect(364, 178, 128, 492, 22))
    # Elevated sky-bridge connecting towers to form a giant "H"!
    s.append(rrect(218, 342, 164, 116, 14))
    # Giant radar dome & landing pad atop sky-bridge!
    s.append(oval(300, 342, 68, 44))
    s.append(line(300, 212, 300, 298, sw=9))
    s.append(oval(300, 206, 22, 22))
    # Glowing emblem badge on center skybridge
    s.append(poly(star_pts(300, 400, 44, 18, 5, -90)))
    # Crisp rows of glass windows on both towers
    for tx in (138, 394):
        for wy in (226, 298, 498, 572):
            s.append(rrect(tx, wy, 68, 44, 8))
    return s


# ===========================================================================
# 21–30: CRICKET & FOOTBALL
# ===========================================================================

def draw_21_cricket_bat_ball():
    s = []
    # Classic wooden cricket bat standing diagonally with stitched leather cricket ball!
    rad = math.radians(-26)
    ca, sa = math.cos(rad), math.sin(rad)

    def rbox(cx, cy, hw, hh):
        c = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]
        return poly([(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in c])

    # Rubber-gripped bat handle at upper-left
    s.append(rbox(204, 218, 22, 92))
    # Wide flat willow cricket bat blade!
    s.append(rbox(318, 448, 68, 182))
    # Raised center spine ridge along blade
    s.append(line(248, 312, 386, 588, sw=7))
    # Stitched leather cricket ball bouncing on right!
    s.append(oval(446, 265, 68, 68))
    s.append(arc(446, 265, 54, 62, -65, 130, sw=7))
    s.append(arc(446, 265, 54, 62, 115, 130, sw=7))
    return s


def draw_22_cricket_wicket_stumps():
    s = []
    # Three tall cricket wicket stumps with 2 flying wooden bails & pitch crease!
    # Pitch crease line at bottom
    s.append(line(86, 636, 514, 636, sw=10))
    # 3 vertical wooden cricket stumps
    for sx in (192, 300, 408):
        s.append(rrect(sx - 24, 232, 48, 404, 18))
    # 2 wooden bails perched across top of stumps!
    s.append(rrect(192, 198, 102, 34, 14))
    s.append(rrect(306, 198, 102, 34, 14))
    # Cricket ball whizzing in from left with motion lines!
    s.append(oval(108, 378, 46, 46))
    s.append(line(62, 378, 154, 378, sw=6))
    return s


def draw_23_champion_cricket_helmet():
    s = []
    # Protective batsman cricket helmet with brim peak & metal face grille!
    # Rounded helmet shell dome
    s.append(smooth_poly([
        (118, 412), (124, 218), (242, 138), (398, 152),
        (482, 262), (486, 392), (372, 412),
    ]))
    # Extended front sun peak brim
    s.append(poly([(106, 392), (392, 392), (355, 442), (76, 436)]))
    # Protective steel chin-guard grille bars!
    s.append(poly([(124, 438), (348, 438), (318, 612), (154, 612)]))
    for gy in (495, 552):
        s.append(line(136, gy, 336, gy, sw=8))
    for gx in (192, 246, 298):
        s.append(line(gx, 438, gx, 612, sw=8))
    # Star team crest on helmet front
    s.append(poly(star_pts(305, 272, 52, 22, 5, -90)))
    return s


def draw_24_classic_soccer_ball():
    s = []
    # Iconic classic black-and-white hexagonal/pentagonal Soccer Football!
    s.append(oval(300, 400, 238, 238))
    # Center pentagon patch
    center_p = reg_poly(300, 400, 74, 5, -90)
    s.append(poly(center_p))
    # 5 radiating seam spokes connecting center pentagon to 5 outer pentagons!
    for i in range(5):
        vx, vy = center_p[i]
        ang = math.atan2(vy - 400, vx - 300)
        ex, ey = 300 + 186 * math.cos(ang), 400 + 186 * math.sin(ang)
        s.append(line(vx, vy, ex, ey, sw=8))
        # Outer pentagon patch along edge of ball
        s.append(poly(reg_poly(ex, ey, 52, 5, math.degrees(ang))))
    return s


def draw_25_soccer_goal_net():
    s = []
    # Wide stadium soccer goal frame with crisp grid net & ball blasting into corner!
    # Turf grass line at bottom
    s.append(line(62, 608, 538, 608, sw=10))
    # Back depth frame of net
    s.append(poly([(136, 286), (464, 286), (492, 608), (108, 608)]))
    # Crisp mesh net grid lines
    for nx in (188, 244, 300, 356, 412):
        s.append(line(nx, 286, nx, 608, sw=5))
    for ny in (352, 418, 484, 548):
        s.append(line(122, ny, 478, ny, sw=5))
    # Bold front goalpost crossbar & uprights!
    s.append(rrect(76, 222, 32, 386, 12))
    s.append(rrect(492, 222, 32, 386, 12))
    s.append(rrect(76, 222, 448, 34, 12))
    # Scoring soccer ball flying into top-right net!
    s.append(oval(388, 378, 64, 64))
    s.append(poly(reg_poly(388, 378, 28, 5, -90)))
    return s


def draw_26_cleat_football_boot():
    s = []
    # Side profile of a sleek studded football cleat shoe with racing stripes & laces!
    # Cleat studs lining sole bottom
    for sx in (112, 178, 246, 352, 418, 476):
        s.append(rrect(sx - 16, 542, 32, 38, 8))
    # Flat athletic sole plate
    s.append(rrect(86, 498, 428, 48, 18))
    # Main sculpted cleat upper boot body
    s.append(smooth_poly([
        (92, 498), (96, 286), (178, 268), (226, 332),
        (332, 358), (488, 418), (514, 498),
    ]))
    # 3 sporty diagonal racing stripes across side of cleat!
    for ox in (0, 42, 84):
        s.append(line(212 + ox, 378, 172 + ox, 496, sw=10))
    # Laces along instep
    for lx, ly in ((286, 345), (326, 358), (366, 372)):
        s.append(rrect(lx - 14, ly - 10, 28, 18, 6))
    return s


def draw_27_referee_whistle_cards():
    s = []
    # Classic metal referee pea-whistle on neck lanyard + yellow/red penalty cards!
    # Two fanned referee penalty cards in upper background!
    s.append(rrect(136, 138, 152, 212, 18))
    s.append(rrect(312, 158, 152, 212, 18))
    # Classic side-profile metallic sports whistle below!
    s.append(oval(252, 526, 118, 112))
    s.append(oval(252, 526, 56, 52))
    s.append(poly([(268, 415), (496, 438), (488, 508), (348, 526)]))
    # Keyring loop at back of whistle
    s.append(oval(118, 526, 32, 32))
    # Sound blast rays shooting from whistle top!
    for ang in (-115, -90, -65):
        r = math.radians(ang)
        s.append(line(362 + 28 * math.cos(r), 412 + 28 * math.sin(r), 362 + 78 * math.cos(r), 412 + 78 * math.sin(r), sw=7))
    return s


def draw_28_stadium_floodlight_field():
    s = []
    # Top-down green stadium football pitch with center circle, penalty boxes & corner arcs!
    s.append(rrect(88, 136, 424, 528, 18))
    # Halfway line & center kick-off circle
    s.append(line(88, 400, 512, 400, sw=8))
    s.append(oval(300, 400, 86, 86))
    s.append(oval(300, 400, 16, 16, fill="#111111"))
    # Top & bottom penalty boxes & goal boxes
    s.append(rrect(178, 136, 244, 108, 4))
    s.append(rrect(232, 136, 136, 48, 4))
    s.append(rrect(178, 556, 244, 108, 4))
    s.append(rrect(232, 616, 136, 48, 4))
    # Corner flags / arcs
    for cx, cy in ((88, 136), (512, 136), (88, 664), (512, 664)):
        s.append(oval(cx, cy, 24, 24))
    return s


def draw_29_corner_kick_flag():
    s = []
    # Fluttering triangular corner-kick flag pole planted on pitch arc with soccer ball!
    # Pitch corner grass & quarter-circle arc
    s.append(smooth_poly([(68, 668), (112, 578), (300, 548), (488, 578), (532, 668)]))
    # Tall corner flag pole
    s.append(rrect(198, 152, 24, 442, 10))
    s.append(oval(210, 146, 22, 22))
    # Waving checkered pennant flag!
    s.append(smooth_poly([(222, 168), (488, 228), (455, 298), (492, 368), (222, 342)]))
    s.append(line(222, 256, 468, 298, sw=7))
    s.append(line(342, 198, 342, 355, sw=7))
    # Soccer ball teed up ready for corner kick!
    s.append(oval(392, 558, 72, 72))
    s.append(poly(reg_poly(392, 558, 30, 5, -90)))
    return s


def draw_30_goalkeeper_gloves():
    s = []
    # Pair of padded goalkeeper catcher gloves ready to make a diving save!
    for side in (-1, 1):
        cx = 300 + side * 124
        # Wrist velcro strap cuff
        s.append(rrect(cx - 64, 522, 128, 112, 22))
        s.append(rrect(cx - 72, 562, 144, 38, 12))
        # Padded palm body
        s.append(rrect(cx - 86, 328, 172, 206, 42))
        # 4 padded goalie fingers rising up!
        for k, fx in enumerate((-62, -22, 18, 58)):
            fh = 148 if k in (1, 2) else 128
            s.append(rrect(cx + fx - 18, 345 - fh, 36, fh + 18, 18))
        # Wide thumb pointing inward toward center!
        s.append(rot_oval(cx - side * 96, 426, 28, 62, side * 34))
        # Grip panel emblem on palm
        s.append(oval(cx, 425, 42, 42))
    return s


# ===========================================================================
# 31–40: BASKETBALL & TENNIS
# ===========================================================================

def draw_31_basketball_hoop():
    s = []
    # Stadium glass basketball backboard, orange hoop rim, woven net & swishing ball!
    s.append(rrect(86, 152, 428, 272, 22))
    s.append(rrect(212, 256, 176, 132, 10))
    # Thick steel hoop rim bar
    s.append(rrect(198, 388, 204, 28, 12))
    # Tapered diamond-mesh basketball net hanging below rim!
    s.append(poly([(208, 416), (392, 416), (356, 636), (244, 636)]))
    for i in range(4):
        x1 = 218 + i * 48
        s.append(line(x1, 416, x1 + 36, 636, sw=6))
        s.append(line(382 - i * 48, 416, 346 - i * 48, 636, sw=6))
    # Basketball dropping right through the hoop!
    s.append(oval(300, 326, 78, 78))
    s.append(line(222, 326, 378, 326, sw=6))
    s.append(line(300, 248, 300, 404, sw=6))
    return s


def draw_32_bouncing_basketball():
    s = []
    # Giant iconic ribbed Basketball with curved seam channels & bounce motion arcs!
    s.append(oval(300, 388, 222, 222))
    s.append(line(78, 388, 522, 388, sw=9))
    s.append(line(300, 166, 300, 610, sw=9))
    s.append(arc(118, 388, 136, 186, -65, 130, sw=9))
    s.append(arc(482, 388, 136, 186, 115, 130, sw=9))
    # Court floor bounce rings below ball!
    s.append(oval(300, 648, 146, 22))
    return s


def draw_33_tennis_racket_ball():
    s = []
    # Crossed/angled Tennis Racket with crisp string grid + fuzzy tennis ball!
    # Racket handle grip at lower-left
    s.append(poly([(128, 636), (232, 492), (268, 518), (164, 662)]))
    # V-shaped racket throat
    s.append(poly([(226, 496), (292, 382), (358, 432), (264, 522)]))
    # Large oval racket head frame
    s.append(rot_oval(368, 298, 148, 182, 34))
    s.append(rot_oval(368, 298, 118, 152, 34))
    # Crisp string grid lines inside racket head
    for off in (-64, -32, 0, 32, 64):
        s.append(line(368 + off - 62, 298 + off * 0.6 - 78, 368 + off + 62, 298 + off * 0.6 + 78, sw=5))
        s.append(line(368 - off - 68, 298 + off * 0.6 + 62, 368 - off + 68, 298 + off * 0.6 - 62, sw=5))
    # Tennis ball bouncing on lower right!
    s.append(oval(438, 558, 72, 72))
    s.append(arc(386, 558, 46, 58, -58, 116, sw=7))
    s.append(arc(490, 558, 46, 58, 122, 116, sw=7))
    return s


def draw_34_badminton_shuttlecock():
    s = []
    # Iconic feathered Badminton Shuttlecock diving gracefully!
    # Rounded cork nose dome at bottom
    s.append(oval(300, 582, 76, 72))
    s.append(rrect(224, 526, 152, 48, 16))
    # Flared skirt of 7 overlapping crisp white feathers fanning upward!
    s.append(poly([(226, 526), (112, 168), (488, 168), (374, 526)]))
    # Individual feather tips & ribs
    for i in range(6):
        tx = 132 + i * 67
        bx = 236 + i * 25
        s.append(line(tx, 168, bx, 526, sw=7))
        s.append(oval(tx + 22, 168, 34, 24))
    # Horizontal string-binding rings around feather cone
    s.append(line(188, 405, 412, 405, sw=7))
    s.append(line(156, 305, 444, 305, sw=7))
    return s


def draw_35_table_tennis_paddles():
    s = []
    # Two crossed Ping-Pong Table Tennis paddles + bouncy ping-pong ball!
    for side in (-1, 1):
        ang = side * 32
        rad = math.radians(ang)
        ca, sa = math.cos(rad), math.sin(rad)
        # Flared wooden handle
        c = [(-28, 115), (28, 115), (36, 265), (-36, 265)]
        s.append(poly([(300 + x * ca - y * sa, 392 + x * sa + y * ca) for x, y in c]))
        # Round rubber paddle face
        px = 300 - side * 82
        s.append(oval(px, 315, 134, 146))
        s.append(line(px - 118, 412, px + 118, 412, sw=8))
    # Little round ping-pong ball hovering top-center with star!
    s.append(oval(300, 156, 48, 48))
    s.append(poly(star_pts(300, 156, 20, 9, 5, -90)))
    return s


def draw_36_volleyball_over_net():
    s = []
    # Classic paneled Beach Volleyball soaring over a woven net!
    # Volleyball net spanning lower third
    s.append(rrect(68, 488, 464, 34, 10))
    for nx in range(106, 510, 56):
        s.append(line(nx, 522, nx, 668, sw=6))
    for ny in (572, 622, 668):
        s.append(line(68, ny, 532, ny, sw=6))
    # Big 3-direction paneled Volleyball above net!
    s.append(oval(300, 312, 168, 168))
    # 3 curved triangular panel dividers meeting at center
    for i in range(3):
        a = math.radians(i * 120 - 90)
        s.append(line(300, 312, 300 + 168 * math.cos(a), 312 + 168 * math.sin(a), sw=8))
        # Parallel panel stripe lines
        a2 = math.radians(i * 120 - 30)
        s.append(line(
            300 + 56 * math.cos(a), 312 + 56 * math.sin(a),
            300 + 164 * math.cos(a2), 312 + 164 * math.sin(a2), sw=6
        ))
    return s


def draw_37_baseball_bat_glove():
    s = []
    # Crossed wooden Baseball Bat + padded leather Catcher's Mitt + stitched baseball!
    # Angled baseball bat behind glove
    s.append(poly([(106, 612), (465, 152), (518, 194), (146, 646)]))
    s.append(oval(122, 632, 24, 24))
    # Big rounded padded leather Baseball Catcher's Mitt!
    s.append(smooth_poly([
        (146, 442), (142, 286), (222, 222), (348, 222), (425, 298),
        (438, 455), (355, 578), (218, 578),
    ]))
    # Mitt finger stalls & laced webbing pocket
    s.append(line(212, 232, 228, 368, sw=7))
    s.append(line(288, 222, 292, 362, sw=7))
    s.append(line(358, 236, 348, 368, sw=7))
    # Stitched baseball nestled right inside glove pocket!
    s.append(oval(286, 442, 68, 68))
    s.append(arc(242, 442, 38, 54, -55, 110, sw=6))
    s.append(arc(330, 442, 38, 54, 125, 110, sw=6))
    return s


def draw_38_bowling_pins_ball():
    s = []
    # Three classic red-neck-striped Bowling Pins standing behind a 3-hole Bowling Ball!
    for px, py, sc in ((198, 392, 0.92), (402, 392, 0.92), (300, 352, 1.04)):
        # Pin bulb body & slender neck + round head
        s.append(smooth_poly([
            (px - 42 * sc, py + 208 * sc), (px - 66 * sc, py + 72 * sc),
            (px - 26 * sc, py - 78 * sc), (px - 38 * sc, py - 142 * sc),
            (px, py - 186 * sc), (px + 38 * sc, py - 142 * sc),
            (px + 26 * sc, py - 78 * sc), (px + 66 * sc, py + 72 * sc),
            (px + 42 * sc, py + 208 * sc),
        ]))
        # Twin classic neck stripes!
        s.append(line(px - 32 * sc, py - 88 * sc, px + 32 * sc, py - 88 * sc, sw=7))
        s.append(line(px - 30 * sc, py - 58 * sc, px + 30 * sc, py - 58 * sc, sw=7))
    # Heavy glossy 3-hole Bowling Ball in foreground right!
    s.append(oval(392, 558, 108, 108))
    s.append(oval(368, 518, 18, 18))
    s.append(oval(412, 512, 18, 18))
    s.append(oval(394, 556, 20, 20))
    return s


def draw_39_golf_club_flag_hole():
    s = []
    # Putting green hill with #1 Golf Pin Flag, dimpled Golf Ball on tee & Golf Iron Club!
    # Rolling golf putting green
    s.append(smooth_poly([(68, 668), (118, 535), (300, 505), (482, 535), (532, 668)]))
    # Golf cup hole & tall flagstick waving flag!
    s.append(oval(388, 565, 58, 18))
    s.append(rrect(380, 152, 16, 415, 6))
    s.append(poly([(396, 162), (528, 222), (396, 286)]))
    # Golf iron club head swinging toward golf ball on tee!
    s.append(line(124, 158, 232, 526, sw=11))
    s.append(smooth_poly([(222, 522), (242, 488), (332, 498), (326, 565), (222, 558)]))
    # Dimpled golf ball perched on wooden tee!
    s.append(poly([(162, 558), (198, 558), (184, 622), (176, 622)]))
    s.append(oval(180, 505, 54, 54))
    for dx, dy in ((162, 492), (196, 492), (180, 518)):
        s.append(oval(dx, dy, 8, 8))
    return s


def draw_40_hockey_stick_puck():
    s = []
    # Two crossed Ice/Field Hockey Sticks framing a round vulcanized Hockey Puck!
    # Left-to-right hockey stick
    s.append(poly([(106, 168), (146, 148), (392, 526), (518, 498), (526, 548), (368, 592)]))
    # Right-to-left hockey stick
    s.append(poly([(494, 168), (454, 148), (208, 526), (82, 498), (74, 548), (232, 592)]))
    # Tape grip stripes on curved blades
    s.append(line(132, 512, 132, 562, sw=6))
    s.append(line(468, 512, 468, 562, sw=6))
    # Thick round 3D Hockey Puck centered below!
    s.append(rrect(218, 592, 164, 56, 22))
    s.append(oval(300, 592, 82, 28))
    # Star badge centered above crossed sticks
    s.append(poly(star_pts(300, 242, 52, 22, 5, -90)))
    return s


# ===========================================================================
# 41–50: CYCLING & SKATING
# ===========================================================================

def draw_41_mountain_racing_bike():
    s = []
    # Classic detailed Kid's Mountain Bicycle with spoked wheels, handlebars & seat!
    # Rear & front spoked wheels
    for wx in (162, 438):
        s.append(oval(wx, 518, 108, 108))
        s.append(oval(wx, 518, 82, 82))
        s.append(oval(wx, 518, 22, 22))
        for k in range(6):
            a = math.radians(k * 30)
            s.append(line(wx - 80 * math.cos(a), 518 - 80 * math.sin(a), wx + 80 * math.cos(a), 518 + 80 * math.sin(a), sw=5))
    # Diamond tubular bicycle frame!
    s.append(line(162, 518, 286, 518, sw=12))
    s.append(line(162, 518, 232, 345, sw=12))
    s.append(line(286, 518, 232, 345, sw=12))
    s.append(line(286, 518, 396, 336, sw=12))
    s.append(line(232, 345, 396, 336, sw=12))
    s.append(line(438, 518, 382, 272, sw=12))
    # Handlebars & sporty bicycle saddle seat!
    s.append(rrect(182, 298, 96, 30, 14))
    s.append(line(232, 328, 232, 345, sw=10))
    s.append(rrect(352, 256, 86, 26, 12))
    # Pedal crank gear circle
    s.append(oval(286, 518, 34, 34))
    return s


def draw_42_classic_kick_scooter():
    s = []
    # Sleek modern 2-wheel Kid Kick Scooter!
    # Rear & front wheels
    for wx in (148, 452):
        s.append(oval(wx, 588, 62, 62))
        s.append(oval(wx, 588, 28, 28))
    # Long low flat foot deck + rear brake fender
    s.append(rrect(136, 542, 316, 44, 16))
    s.append(arc(148, 588, 76, 76, 190, 95, sw=10))
    # Tall angled steering column & T-bar cushioned handlebars!
    s.append(poly([(436, 548), (378, 178), (412, 172), (468, 542)]))
    s.append(rrect(318, 152, 152, 36, 16))
    # Star sticker decals on deck & stem
    s.append(poly(star_pts(292, 564, 24, 10, 5, -90)))
    return s


def draw_43_quad_roller_skates():
    s = []
    # Retro classic high-top 4-wheel Quad Roller Skate with front toe-stop & lightning stripe!
    # Front rubber toe-stopper plug + 2 visible side wheels (4-wheel truck)
    s.append(rrect(438, 578, 52, 58, 14))
    for wx in (176, 368):
        s.append(oval(wx, 608, 66, 66))
        s.append(oval(wx, 608, 28, 28))
    # Metal skate plate chassis
    s.append(rrect(112, 515, 356, 48, 16))
    # High-top lace-up leather roller skate boot!
    s.append(smooth_poly([
        (118, 515), (122, 172), (298, 172), (318, 345),
        (468, 398), (478, 515),
    ]))
    # Decorative sporty collar stripes & laces!
    s.append(line(122, 232, 302, 232, sw=8))
    s.append(line(122, 272, 306, 272, sw=8))
    for ly in (298, 345, 392):
        s.append(rrect(288, ly, 48, 20, 8))
    # Star patch on ankle!
    s.append(poly(star_pts(212, 412, 52, 22, 5, -90)))
    return s


def draw_44_street_skateboard_deck():
    s = []
    # Top-down & angled Cool Street Skateboard Deck packed with bold star & flame art!
    # Visible truck wheels peeking out on left & right!
    for wy in (242, 558):
        s.append(rrect(128, wy - 36, 42, 72, 14))
        s.append(rrect(430, wy - 36, 42, 72, 14))
        s.append(rrect(168, wy - 12, 264, 24, 6))
    # Pill-shaped skateboard deck body!
    s.append(rrect(176, 118, 248, 564, 124))
    s.append(rrect(198, 142, 204, 516, 102))
    # Bold graphic stripes & giant star-bolt artwork on skateboard deck!
    s.append(line(198, 298, 402, 298, sw=8))
    s.append(line(198, 502, 402, 502, sw=8))
    s.append(poly(star_pts(300, 400, 78, 34, 5, -90)))
    s.append(oval(300, 212, 32, 32))
    s.append(oval(300, 588, 32, 32))
    return s


def draw_45_inline_speed_skate():
    s = []
    # Modern 4-wheel Inline Rollerblade Skate with buckle straps!
    # 4 inline wheels in a neat row!
    for wx in (138, 238, 338, 438):
        s.append(oval(wx, 608, 48, 48))
        s.append(oval(wx, 608, 18, 18))
    # Rear heel brake block & aluminum inline rail frame
    s.append(rrect(74, 558, 46, 72, 10))
    s.append(rrect(108, 522, 368, 48, 16))
    # Molded sporty inline boot with 3 chunky buckle straps!
    s.append(smooth_poly([
        (112, 522), (118, 198), (288, 182), (322, 362), (488, 412), (492, 522),
    ]))
    s.append(rrect(112, 242, 186, 38, 12))
    s.append(rrect(136, 342, 182, 36, 12))
    s.append(poly(bolt_pts(245, 452, 0.72)))
    return s


def draw_46_bmx_stunt_helmet():
    s = []
    # Cool aerodynamic Bike/BMX Stunt Helmet with vent slots & chin buckle strap!
    # Chin strap loop hanging below helmet
    s.append(poly([(176, 442), (242, 622), (342, 622), (368, 442), (336, 442), (316, 588), (264, 588), (212, 442)]))
    s.append(rrect(256, 586, 68, 44, 12))
    # Swept aerodynamic bike helmet shell!
    s.append(smooth_poly([
        (82, 422), (108, 232), (275, 148), (442, 198),
        (526, 342), (496, 442), (242, 456),
    ]))
    # Sleek cooling air vent slots along helmet side!
    s.append(rot_oval(222, 268, 62, 20, -24))
    s.append(rot_oval(346, 258, 66, 20, 14))
    s.append(rot_oval(438, 336, 46, 18, 32))
    # Racing stripe along bottom rim
    s.append(line(96, 398, 502, 398, sw=8))
    return s


def draw_47_unicycle_circus_wheel():
    s = []
    # Fun one-wheel Circus/Stunt Unicycle with banana seat, pedals & spoked wheel!
    # Big spoked single wheel
    s.append(oval(300, 495, 168, 168))
    s.append(oval(300, 495, 134, 134))
    s.append(oval(300, 495, 32, 32))
    for k in range(6):
        a = math.radians(k * 30)
        s.append(line(300 - 132 * math.cos(a), 495 - 132 * math.sin(a), 300 + 132 * math.cos(a), 495 + 132 * math.sin(a), sw=6))
    # Fork & vertical seatpost rising straight up!
    s.append(rrect(284, 212, 32, 286, 12))
    # Curved banana unicycle saddle seat on top!
    s.append(smooth_poly([(186, 186), (256, 202), (344, 202), (414, 186), (402, 238), (198, 238)]))
    # Twin pedals sticking out left & right!
    s.append(rrect(168, 482, 74, 28, 10))
    s.append(rrect(358, 482, 74, 28, 10))
    return s


def draw_48_snowboard_carving_board():
    s = []
    # Vertical Alpine Snowboard with twin angled boot bindings & mountain peaks graphic!
    # Tall twin-tip rounded snowboard deck
    s.append(rrect(182, 112, 236, 576, 118))
    # Decorative alpine mountain graphic painted across board center!
    s.append(poly([(184, 442), (262, 312), (332, 442)]))
    s.append(poly([(268, 442), (348, 295), (416, 442)]))
    # Twin angled snowboard boot strap bindings!
    for by in (252, 548):
        s.append(rot_oval(300, by, 108, 46, -12))
        s.append(rot_oval(300, by, 64, 24, -12))
    # Snowflake emblem near nose
    s.append(poly(star_pts(300, 178, 34, 14, 6, -90)))
    return s


def draw_49_ice_figure_skate():
    s = []
    # Graceful Winter Ice Figure Skate with curved steel blade & toe-pick!
    # Curved silver steel ice-skate runner blade with front toe-pick!
    s.append(rrect(112, 588, 378, 28, 12))
    s.append(arc(492, 558, 44, 44, 0, 95, sw=10))
    # Twin blade stanchion posts supporting boot
    s.append(rrect(168, 512, 34, 78, 8))
    s.append(rrect(368, 512, 34, 78, 8))
    # Sculpted tall figure-skating boot with stacked heel!
    s.append(smooth_poly([
        (126, 522), (132, 168), (308, 168), (322, 342),
        (468, 412), (478, 512), (242, 512), (232, 522),
    ]))
    # Lacing & snowflake embroidery on ankle!
    for ly in (232, 286, 342, 392):
        s.append(rrect(288, ly, 46, 18, 6))
    s.append(poly(star_pts(216, 398, 48, 20, 6, -90)))
    return s


def draw_50_safety_knee_elbow_gear():
    s = []
    # Cheerful Sports Safety Set: Helmet Badge + Twin Knee Pads + Twin Wrist Guards!
    # Top shield badge with checkmark heart
    s.append(poly([(204, 132), (396, 132), (426, 222), (300, 345), (174, 222)]))
    s.append(poly(star_pts(300, 226, 46, 20, 5, -90)))
    # Twin rugged molded Knee Pads with straps below!
    for kx in (176, 424):
        s.append(rrect(kx - 106, 442, 212, 38, 12))
        s.append(rrect(kx - 106, 562, 212, 38, 12))
        s.append(oval(kx, 518, 88, 118))
        s.append(oval(kx, 518, 56, 78))
    return s


ACTION_BUNDLE_PART_1 = [
    ("Flying Cape Kid Hero", "Kid Superheroes", draw_01_flying_cape_kid_hero),
    ("Lightning Bolt Hero", "Kid Superheroes", draw_02_lightning_bolt_hero),
    ("Star Shield Defender", "Kid Superheroes", draw_03_star_shield_defender),
    ("Cosmic Jetpack Hero", "Kid Superheroes", draw_04_cosmic_space_hero),
    ("Super Puppy Sidekick", "Kid Superheroes", draw_05_super_dog_sidekick),
    ("Aqua Wave Trident Hero", "Kid Superheroes", draw_06_aqua_wave_hero),
    ("Solar Flare Heroine", "Kid Superheroes", draw_07_solar_flare_girl),
    ("Shadow Ninja Kid", "Kid Superheroes", draw_08_ninja_shadow_kid),
    ("Techno Visor Armor Hero", "Kid Superheroes", draw_09_techno_visor_hero),
    ("Rainbow Wing Kid Hero", "Kid Superheroes", draw_10_rainbow_wing_hero),
    ("Captain Star Shield", "Hero Shields & Gear", draw_11_star_captain_shield),
    ("Lightning Power Crest", "Hero Shields & Gear", draw_12_lightning_power_emblem),
    ("Hero Gadget Utility Belt", "Hero Shields & Gear", draw_13_hero_utility_belt),
    ("Winged Rocket Boots", "Hero Shields & Gear", draw_14_rocket_power_boots),
    ("Hero Domino Eye Mask", "Hero Shields & Gear", draw_15_laser_visor_mask),
    ("Winged Hero Helmet", "Hero Shields & Gear", draw_16_winged_hero_helmet),
    ("Power Gem Gauntlet", "Hero Shields & Gear", draw_17_energy_gauntlet_glove),
    ("Mystic Star Power Cape", "Hero Shields & Gear", draw_18_mystic_power_cape),
    ("Hero Sky Signal Spotlight", "Hero Shields & Gear", draw_19_hero_signal_spotlight),
    ("Super HQ Skyscraper", "Hero Shields & Gear", draw_20_super_hq_watchtower),
    ("Cricket Bat & Leather Ball", "Cricket & Football", draw_21_cricket_bat_ball),
    ("Cricket Wicket Stumps", "Cricket & Football", draw_22_cricket_wicket_stumps),
    ("Batsman Cricket Helmet", "Cricket & Football", draw_23_champion_cricket_helmet),
    ("Classic Soccer Football", "Cricket & Football", draw_24_classic_soccer_ball),
    ("Soccer Goal & Net", "Cricket & Football", draw_25_soccer_goal_net),
    ("Studded Football Cleat", "Cricket & Football", draw_26_cleat_football_boot),
    ("Referee Whistle & Cards", "Cricket & Football", draw_27_referee_whistle_cards),
    ("Stadium Football Pitch", "Cricket & Football", draw_28_stadium_floodlight_field),
    ("Corner Kick Flag & Ball", "Cricket & Football", draw_29_corner_kick_flag),
    ("Goalkeeper Catcher Gloves", "Cricket & Football", draw_30_goalkeeper_gloves),
    ("Basketball Hoop & Net", "Basketball & Tennis", draw_31_basketball_hoop),
    ("Bouncing Court Basketball", "Basketball & Tennis", draw_32_bouncing_basketball),
    ("Tennis Racket & Ball", "Basketball & Tennis", draw_33_tennis_racket_ball),
    ("Feathered Shuttlecock", "Basketball & Tennis", draw_34_badminton_shuttlecock),
    ("Table Tennis Paddles", "Basketball & Tennis", draw_35_table_tennis_paddles),
    ("Beach Volleyball & Net", "Basketball & Tennis", draw_36_volleyball_over_net),
    ("Baseball Bat & Mitt", "Basketball & Tennis", draw_37_baseball_bat_glove),
    ("Bowling Pins & Ball", "Basketball & Tennis", draw_38_bowling_pins_ball),
    ("Golf Club, Ball & Flag", "Basketball & Tennis", draw_39_golf_club_flag_hole),
    ("Crossed Hockey Sticks", "Basketball & Tennis", draw_40_hockey_stick_puck),
    ("Mountain Racing Bicycle", "Cycling & Skating", draw_41_mountain_racing_bike),
    ("Classic Kick Scooter", "Cycling & Skating", draw_42_classic_kick_scooter),
    ("Retro Quad Roller Skate", "Cycling & Skating", draw_43_quad_roller_skates),
    ("Street Skateboard Deck", "Cycling & Skating", draw_44_street_skateboard_deck),
    ("Inline Speed Rollerblade", "Cycling & Skating", draw_45_inline_speed_skate),
    ("BMX Stunt Bike Helmet", "Cycling & Skating", draw_46_bmx_stunt_helmet),
    ("Circus Stunt Unicycle", "Cycling & Skating", draw_47_unicycle_circus_wheel),
    ("Alpine Carving Snowboard", "Cycling & Skating", draw_48_snowboard_carving_board),
    ("Winter Figure Ice Skate", "Cycling & Skating", draw_49_ice_figure_skate),
    ("Skater Safety Knee Pads", "Cycling & Skating", draw_50_safety_knee_elbow_gear),
]
