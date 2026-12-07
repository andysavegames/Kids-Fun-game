#!/usr/bin/env python3
"""
Generates 100 crisp 600x800 black-and-white children's coloring pages for
Drawable's Color Fill Bundle 1:
  - bundles/catalog.json
  - bundles/bundle-1/manifest.json
  - bundles/bundle-1/images/b1_001.png .. b1_100.png
  - app/src/main/assets/bundle_1_recipes.json (compact offline fallback vector specs)

Every primitive uses clean closed shapes (oval, rrect, poly, star, arc, line)
so both SVG->PNG (for GitHub) and Android Canvas (offline fallback) render
crisp, watertight, flood-fillable outlines.
"""
import json
import math
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor

W, H = 600, 800
RAW_BASE = "https://raw.githubusercontent.com/andysavegames/Kids-Fun-game/main/bundles"


def oval(cx, cy, rx, ry, fill="white", sw=9):
    return {"t": "oval", "cx": round(cx, 1), "cy": round(cy, 1), "rx": round(rx, 1), "ry": round(ry, 1), "fill": fill, "sw": sw}


def rrect(x, y, w, h, r=18, fill="white", sw=9):
    return {"t": "rrect", "x": round(x, 1), "y": round(y, 1), "w": round(w, 1), "h": round(h, 1), "r": round(r, 1), "fill": fill, "sw": sw}


def poly(pts, fill="white", sw=9):
    return {"t": "poly", "pts": [[round(x, 1), round(y, 1)] for x, y in pts], "fill": fill, "sw": sw}


def line(x1, y1, x2, y2, sw=9):
    return {"t": "line", "x1": round(x1, 1), "y1": round(y1, 1), "x2": round(x2, 1), "y2": round(y2, 1), "sw": sw}


def arc(cx, cy, rx, ry, start_deg, sweep_deg, sw=8):
    return {"t": "arc", "cx": round(cx, 1), "cy": round(cy, 1), "rx": round(rx, 1), "ry": round(ry, 1), "sa": start_deg, "swp": sweep_deg, "sw": sw}


def star_pts(cx, cy, r_out, r_in, n=5, offset_deg=-90):
    pts = []
    for i in range(n * 2):
        ang = math.radians(offset_deg + i * (180.0 / n))
        r = r_out if i % 2 == 0 else r_in
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    return pts


def reg_poly(cx, cy, r, sides, offset_deg=-90):
    return [(cx + r * math.cos(math.radians(offset_deg + i * 360.0 / sides)),
             cy + r * math.sin(math.radians(offset_deg + i * 360.0 / sides))) for i in range(sides)]


def cute_face(cx, cy, eye_dx=34, eye_y=-10, eye_r=11, smile_y=22, smile_w=34):
    return [
        oval(cx - eye_dx, cy + eye_y, eye_r, eye_r, "black", 4),
        oval(cx + eye_dx, cy + eye_y, eye_r, eye_r, "black", 4),
        oval(cx - eye_dx - 3, cy + eye_y - 3, 3.5, 3.5, "white", 0),
        oval(cx + eye_dx - 3, cy + eye_y - 3, 3.5, 3.5, "white", 0),
        arc(cx, cy + smile_y, smile_w, smile_w * 0.55, 20, 140, 7),
    ]


# ---------------- 10 THEMED DRAWING GENERATORS (100 UNIQUE DRAWINGS) ----------------

def build_animals():
    items = []
    # 1. Happy Cat
    s = [
        poly([(175, 230), (205, 115), (265, 205)]),
        poly([(425, 230), (395, 115), (335, 205)]),
        oval(300, 520, 125, 155),
        oval(300, 535, 68, 95),
        oval(215, 655, 42, 30), oval(385, 655, 42, 30),
        oval(455, 560, 48, 28), oval(490, 495, 32, 50),
        oval(300, 275, 130, 115),
        poly([(285, 290), (315, 290), (300, 308)]),
        line(185, 285, 120, 270, 7), line(185, 305, 120, 315, 7),
        line(415, 285, 480, 270, 7), line(415, 305, 480, 315, 7),
    ] + cute_face(300, 265, 44, -12, 13, 36, 30)
    items.append(("Happy Cat", "Animals", s))

    # 2. Playful Puppy
    s = [
        oval(160, 295, 46, 95), oval(440, 295, 46, 95),
        oval(300, 525, 130, 145),
        oval(300, 540, 68, 82),
        oval(220, 655, 42, 28), oval(380, 655, 42, 28),
        oval(300, 275, 125, 110),
        oval(255, 255, 36, 34),
        oval(300, 302, 26, 18, "black", 4),
        oval(300, 345, 22, 26),
        rrect(220, 382, 160, 32, 14),
        oval(300, 422, 20, 20),
    ] + cute_face(300, 265, 42, -14, 12, 42, 34)
    items.append(("Playful Puppy", "Animals", s))

    # 3. Cute Bunny
    s = [
        oval(235, 145, 36, 115), oval(235, 155, 18, 72),
        oval(365, 145, 36, 115), oval(365, 155, 18, 72),
        oval(300, 545, 125, 140),
        oval(300, 560, 65, 85),
        oval(215, 670, 46, 28), oval(385, 670, 46, 28),
        oval(435, 590, 34, 34),
        oval(300, 320, 120, 108),
        oval(300, 338, 18, 14),
        rrect(282, 362, 18, 22, 4), rrect(300, 362, 18, 22, 4),
    ] + cute_face(300, 310, 40, -10, 12, 38, 28)
    items.append(("Cute Bunny", "Animals", s))

    # 4. Friendly Elephant
    s = [
        oval(140, 315, 92, 118), oval(145, 320, 54, 72),
        oval(460, 315, 92, 118), oval(455, 320, 54, 72),
        oval(300, 540, 148, 138),
        rrect(190, 610, 62, 95, 20), rrect(348, 610, 62, 95, 20),
        oval(300, 310, 128, 116),
        rrect(274, 345, 52, 165, 24),
        oval(325, 495, 38, 26),
        oval(255, 285, 12, 12, "black", 4), oval(345, 285, 12, 12, "black", 4),
        oval(300, 545, 68, 72),
    ]
    items.append(("Friendly Elephant", "Animals", s))

    # 5. Smiling Bear
    s = [
        oval(190, 185, 44, 44), oval(190, 185, 22, 22),
        oval(410, 185, 44, 44), oval(410, 185, 22, 22),
        oval(300, 535, 142, 155),
        oval(300, 550, 78, 92),
        oval(175, 475, 45, 72), oval(425, 475, 45, 72),
        oval(220, 675, 48, 36), oval(380, 675, 48, 36),
        oval(300, 290, 130, 118),
        oval(300, 330, 52, 40),
        oval(300, 312, 22, 15, "black", 4),
    ] + cute_face(300, 280, 44, -18, 12, 56, 30)
    items.append(("Smiling Bear", "Animals", s))

    # 6. Gentle Giraffe
    s = [
        line(265, 135, 255, 85, 9), oval(252, 78, 16, 16),
        line(335, 135, 345, 85, 9), oval(348, 78, 16, 16),
        oval(205, 175, 36, 20), oval(395, 175, 36, 20),
        rrect(260, 265, 80, 220, 22),
        oval(300, 545, 125, 105),
        rrect(210, 610, 40, 110, 14), rrect(350, 610, 40, 110, 14),
        oval(300, 205, 86, 76),
        oval(300, 240, 48, 30),
        oval(286, 330, 22, 20), oval(316, 395, 20, 22),
        oval(250, 530, 28, 24), oval(340, 550, 30, 24), oval(295, 590, 24, 20),
    ] + cute_face(300, 198, 34, -10, 10, 42, 24)
    items.append(("Gentle Giraffe", "Animals", s))

    # 7. Baby Panda
    s = [
        oval(190, 185, 44, 44), oval(410, 185, 44, 44),
        oval(300, 530, 138, 148),
        oval(175, 465, 42, 75), oval(425, 465, 42, 75),
        oval(220, 665, 46, 34), oval(380, 665, 46, 34),
        oval(300, 285, 132, 116),
        oval(248, 275, 34, 42), oval(352, 275, 34, 42),
        oval(252, 275, 12, 12, "black", 4), oval(348, 275, 12, 12, "black", 4),
        oval(300, 315, 22, 14, "black", 4),
        arc(300, 340, 32, 20, 15, 150, 7),
        rrect(445, 320, 26, 370, 8),
        oval(485, 410, 34, 16), oval(485, 520, 34, 16),
    ]
    items.append(("Baby Panda", "Animals", s))

    # 8. Little Lion
    s = [poly(star_pts(300, 290, 178, 136, 14))] + [
        oval(300, 555, 125, 135),
        oval(300, 565, 65, 82),
        oval(220, 675, 42, 28), oval(380, 675, 42, 28),
        oval(215, 195, 32, 32), oval(385, 195, 32, 32),
        oval(300, 290, 116, 108),
        poly([(282, 305), (318, 305), (300, 326)]),
    ] + cute_face(300, 280, 40, -10, 12, 46, 32)
    items.append(("Little Lion", "Animals", s))

    # 9. Fluffy Sheep
    s = [
        oval(220, 410, 78, 72), oval(380, 410, 78, 72),
        oval(195, 515, 78, 74), oval(405, 515, 78, 74),
        oval(300, 560, 118, 86), oval(300, 455, 132, 95),
        rrect(210, 615, 38, 95, 12), rrect(352, 615, 38, 95, 12),
        oval(195, 290, 44, 24), oval(405, 290, 44, 24),
        oval(300, 315, 92, 86),
        oval(268, 228, 38, 32), oval(304, 218, 40, 34), oval(338, 232, 36, 30),
    ] + cute_face(300, 315, 34, -6, 11, 32, 26)
    items.append(("Fluffy Sheep", "Animals", s))

    # 10. Clever Fox
    s = [
        poly([(175, 260), (190, 115), (275, 205)]),
        poly([(425, 260), (410, 115), (325, 205)]),
        poly([(200, 235), (206, 155), (252, 208)]),
        poly([(400, 235), (394, 155), (348, 208)]),
        oval(455, 565, 78, 52),
        poly([(485, 535), (550, 565), (485, 595)]),
        oval(300, 535, 115, 145),
        oval(300, 555, 62, 95),
        oval(225, 665, 38, 26), oval(375, 665, 38, 26),
        poly([(165, 285), (300, 195), (435, 285), (300, 388)]),
        oval(300, 368, 18, 14, "black", 4),
    ] + cute_face(300, 285, 46, -8, 11, 46, 26)
    items.append(("Clever Fox", "Animals", s))
    return items


def build_dinosaurs():
    items = []
    variants = [
        ("Friendly T-Rex", 0), ("Long-Neck Dino", 1), ("Spiky Stego", 2),
        ("Horned Triceratops", 3), ("Flying Pterodactyl", 4), ("Baby Dino Egg", 5),
        ("Swimming Plesiosaur", 6), ("Armored Ankylo", 7), ("Crest Parasaur", 8),
        ("Jungle Bronto", 9)
    ]
    for title, idx in variants:
        if idx == 5:  # Baby Dino Egg
            s = [
                oval(300, 485, 175, 215),
                poly([(132, 460), (195, 420), (250, 470), (305, 415), (365, 470), (425, 422), (468, 462),
                      (468, 520), (132, 520)]),
                oval(300, 275, 112, 98),
                poly([(260, 185), (278, 138), (300, 180)]),
                poly([(302, 180), (324, 138), (344, 188)]),
                oval(220, 580, 36, 32), oval(360, 565, 42, 36), oval(290, 635, 32, 28),
            ] + cute_face(300, 275, 38, -8, 12, 32, 28)
        elif idx == 4:  # Flying Pterodactyl
            s = [
                poly([(300, 380), (50, 230), (105, 435), (265, 445)]),
                poly([(300, 380), (550, 230), (495, 435), (335, 445)]),
                oval(300, 445, 78, 125),
                poly([(300, 240), (385, 175), (345, 315)]),
                poly([(300, 285), (175, 330), (300, 345)]),
                oval(300, 295, 62, 56),
                oval(285, 285, 11, 11, "black", 4),
                oval(260, 585, 26, 42), oval(340, 585, 26, 42),
                oval(160, 640, 65, 26), oval(440, 145, 72, 28),
            ]
        elif idx == 2:  # Spiky Stego
            s = [
                poly([(195, 390), (225, 290), (260, 385)]),
                poly([(265, 375), (305, 265), (345, 375)]),
                poly([(350, 385), (395, 285), (425, 400)]),
                poly([(430, 455), (535, 480), (445, 525)]),
                oval(315, 485, 165, 118),
                oval(145, 450, 74, 58),
                rrect(195, 575, 52, 115, 16), rrect(365, 575, 52, 115, 16),
                oval(260, 470, 34, 28), oval(360, 485, 38, 30), oval(310, 535, 30, 24),
                oval(122, 438, 10, 10, "black", 4),
                arc(132, 468, 26, 16, 15, 140, 7),
            ]
        elif idx == 3:  # Horned Triceratops
            s = [
                poly(star_pts(210, 355, 128, 104, 9)),
                oval(355, 495, 155, 118),
                poly([(485, 475), (565, 525), (475, 545)]),
                rrect(245, 580, 52, 112, 16), rrect(400, 580, 52, 112, 16),
                oval(195, 385, 92, 74),
                poly([(155, 340), (92, 272), (178, 315)]),
                poly([(198, 322), (145, 245), (222, 308)]),
                poly([(118, 398), (78, 365), (125, 372)]),
                oval(162, 378, 11, 11, "black", 4),
                oval(335, 475, 38, 32), oval(415, 505, 34, 28),
            ]
        else:  # Friendly varied dinos (T-Rex, Long-Neck, Plesiosaur, Ankylo, Parasaur, Bronto)
            neck_h = 195 if idx in (1, 6, 9) else 105
            head_y = 210 if idx in (1, 6, 9) else 285
            s = [
                poly([(415, 505), (545, 535), (425, 585)]),
                rrect(245, head_y + 45, 76, neck_h, 24),
                oval(310, 515, 148, 122),
                oval(305, 535, 76, 78),
                rrect(210, 605, 54, 105, 18), rrect(345, 605, 54, 105, 18),
                oval(265, head_y, 98, 72),
                oval(232, head_y - 12, 11, 11, "black", 4),
                arc(238, head_y + 22, 34, 18, 10, 145, 7),
                oval(265, 500, 28, 24), oval(365, 495, 32, 26), oval(330, 565, 24, 22),
            ]
            if idx == 0:  # T-Rex tiny arms & back triangles
                s += [oval(195, 465, 34, 18), poly([(315, 375), (345, 335), (365, 385)])]
            elif idx == 7:  # Ankylo club tail & shell bands
                s += [oval(545, 535, 34, 28), oval(310, 440, 105, 35)]
            elif idx == 8:  # Parasaur crest
                s += [poly([(315, head_y - 45), (415, head_y - 95), (355, head_y - 10)])]
            elif idx == 6:  # Water waves for Plesiosaur
                s += [oval(170, 665, 55, 24), oval(435, 665, 55, 24)]
        items.append((title, "Dinosaurs", s))
    return items


def build_vehicles():
    items = []
    # 21. City Car
    items.append(("City Car", "Vehicles", [
        poly([(145, 420), (205, 300), (395, 300), (455, 420)]),
        poly([(215, 322), (290, 322), (290, 405), (175, 405)]),
        poly([(310, 322), (385, 322), (425, 405), (310, 405)]),
        rrect(78, 415, 444, 128, 32),
        oval(180, 545, 62, 62), oval(180, 545, 28, 28),
        oval(420, 545, 62, 62), oval(420, 545, 28, 28),
        oval(105, 465, 22, 18), oval(495, 465, 22, 18),
        oval(145, 170, 62, 32), oval(445, 195, 68, 34),
    ]))
    # 22. School Bus
    items.append(("School Bus", "Vehicles", [
        rrect(75, 265, 450, 275, 32),
        rrect(105, 305, 85, 95, 12), rrect(205, 305, 85, 95, 12),
        rrect(305, 305, 85, 95, 12), rrect(405, 305, 90, 95, 12),
        rrect(75, 430, 450, 36, 6),
        oval(185, 545, 60, 60), oval(185, 545, 26, 26),
        oval(420, 545, 60, 60), oval(420, 545, 26, 26),
        rrect(250, 235, 100, 32, 10),
    ]))
    # 23. Steam Train
    items.append(("Steam Train", "Vehicles", [
        oval(155, 165, 42, 34), oval(215, 130, 52, 38), oval(290, 118, 56, 40),
        rrect(135, 230, 54, 120, 12),
        rrect(355, 230, 165, 285, 18),
        rrect(385, 265, 105, 95, 12),
        rrect(95, 340, 270, 175, 22),
        poly([(95, 515), (52, 565), (125, 565)]),
        oval(175, 545, 54, 54), oval(175, 545, 22, 22),
        oval(300, 545, 54, 54), oval(300, 545, 22, 22),
        oval(440, 535, 68, 68), oval(440, 535, 28, 28),
    ]))
    # 24. Fire Truck
    items.append(("Fire Truck", "Vehicles", [
        rrect(85, 330, 295, 200, 18),
        rrect(380, 290, 145, 240, 22),
        rrect(410, 325, 88, 86, 12),
        rrect(115, 275, 265, 44, 10),
        line(165, 275, 165, 319, 8), line(220, 275, 220, 319, 8), line(275, 275, 275, 319, 8), line(330, 275, 330, 319, 8),
        rrect(425, 255, 44, 36, 12),
        rrect(125, 385, 110, 95, 12), rrect(250, 385, 100, 95, 12),
        oval(175, 545, 58, 58), oval(175, 545, 24, 24),
        oval(435, 545, 58, 58), oval(435, 545, 24, 24),
    ]))
    # 25. Sailboat
    items.append(("Sailboat", "Vehicles", [
        rrect(288, 145, 22, 350, 8),
        poly([(285, 165), (115, 465), (285, 465)]),
        poly([(315, 195), (475, 465), (315, 465)]),
        poly([(310, 145), (385, 168), (310, 190)]),
        poly([(95, 495), (505, 495), (445, 610), (155, 610)]),
        oval(220, 550, 22, 22), oval(300, 550, 22, 22), oval(380, 550, 22, 22),
        oval(140, 175, 45, 45),
        oval(170, 650, 95, 24), oval(360, 655, 105, 24),
    ]))
    # 26. Propeller Plane
    items.append(("Propeller Plane", "Vehicles", [
        poly([(255, 350), (115, 215), (195, 200), (345, 350)]),
        poly([(255, 435), (115, 585), (195, 600), (345, 435)]),
        oval(310, 395, 188, 72),
        poly([(465, 365), (535, 275), (535, 415)]),
        oval(115, 395, 22, 72),
        oval(255, 385, 28, 28), oval(330, 385, 28, 28), oval(400, 385, 26, 26),
        oval(150, 150, 62, 28), oval(460, 150, 68, 30),
    ]))
    # 27. Helicopter
    items.append(("Helicopter", "Vehicles", [
        rrect(110, 205, 380, 24, 12),
        rrect(284, 225, 32, 65, 8),
        rrect(365, 365, 160, 44, 16),
        oval(525, 385, 22, 58),
        oval(255, 395, 155, 112),
        poly([(125, 385), (245, 305), (245, 415), (118, 415)]),
        rrect(155, 540, 210, 24, 10),
        line(205, 500, 205, 540, 9), line(315, 500, 315, 540, 9),
        oval(310, 365, 32, 32),
    ]))
    # 28. Dump Truck
    items.append(("Dump Truck", "Vehicles", [
        poly([(85, 285), (345, 285), (370, 445), (115, 445)]),
        rrect(370, 335, 145, 175, 20),
        rrect(400, 365, 88, 74, 10),
        rrect(95, 445, 420, 75, 16),
        oval(185, 545, 64, 64), oval(185, 545, 28, 28),
        oval(425, 545, 64, 64), oval(425, 545, 28, 28),
        oval(180, 260, 45, 30), oval(255, 250, 52, 34),
    ]))
    # 29. Racing Car
    items.append(("Racing Car", "Vehicles", [
        poly([(75, 395), (135, 365), (135, 435), (75, 435)]),
        poly([(125, 435), (235, 345), (410, 355), (535, 445), (535, 525), (105, 525)]),
        oval(295, 365, 52, 36),
        oval(295, 358, 26, 22),
        rrect(210, 440, 175, 42, 12),
        oval(185, 535, 64, 64), oval(185, 535, 28, 28),
        oval(435, 535, 64, 64), oval(435, 535, 28, 28),
    ]))
    # 30. Submarine
    items.append(("Submarine", "Vehicles", [
        rrect(275, 195, 52, 95, 14),
        rrect(275, 185, 92, 26, 10),
        rrect(215, 285, 170, 76, 22),
        oval(300, 455, 205, 118),
        poly([(485, 455), (548, 395), (548, 515)]),
        oval(205, 455, 34, 34), oval(300, 455, 34, 34), oval(395, 455, 34, 34),
        oval(120, 210, 24, 24), oval(160, 155, 18, 18), oval(460, 230, 26, 26),
    ]))
    return items


def build_space():
    items = []
    # 31. Moon Rocket
    items.append(("Moon Rocket", "Space", [
        poly([(300, 95), (205, 265), (395, 265)]),
        poly([(205, 470), (115, 610), (215, 575)]),
        poly([(395, 470), (485, 610), (385, 575)]),
        rrect(205, 260, 190, 315, 36),
        oval(300, 365, 54, 54), oval(300, 365, 32, 32),
        rrect(235, 575, 130, 38, 12),
        poly([(255, 615), (300, 730), (345, 615)]),
        poly(star_pts(115, 175, 38, 18, 5)),
        poly(star_pts(485, 215, 36, 16, 5)),
    ]))
    # 32. Ringed Planet
    items.append(("Ringed Planet", "Space", [
        oval(300, 415, 250, 78),
        oval(300, 405, 155, 155),
        oval(255, 355, 34, 28), oval(355, 435, 40, 32), oval(250, 465, 26, 22),
        poly(star_pts(115, 165, 44, 20, 5)),
        poly(star_pts(485, 185, 38, 17, 5)),
        poly(star_pts(465, 635, 42, 19, 5)),
        oval(135, 625, 38, 38),
    ]))
    # 33. Smiling Sun
    items.append(("Smiling Sun", "Space", [
        poly(star_pts(300, 400, 255, 168, 12)),
        oval(300, 400, 148, 148),
    ] + cute_face(300, 400, 48, -16, 14, 34, 42)))
    # 34. Crescent Moon
    items.append(("Crescent Moon", "Space", [
        poly([
            (375, 145), (265, 175), (175, 275), (155, 410), (195, 545), (295, 635), (415, 655),
            (335, 580), (285, 485), (278, 375), (315, 255)
        ]),
        poly(star_pts(425, 275, 55, 24, 5)),
        poly(star_pts(465, 455, 42, 19, 5)),
        poly(star_pts(365, 435, 32, 14, 5)),
        oval(170, 690, 90, 36), oval(445, 690, 88, 34),
    ]))
    # 35. Shooting Star
    items.append(("Shooting Star", "Space", [
        poly([(120, 560), (275, 430), (320, 485), (165, 640)]),
        poly([(165, 640), (320, 485), (365, 535), (215, 695)]),
        poly(star_pts(365, 325, 168, 76, 5)),
        oval(365, 330, 62, 62),
    ] + cute_face(365, 330, 24, -8, 8, 18, 22)))
    # 36. Friendly Alien
    items.append(("Friendly Alien", "Space", [
        line(245, 195, 210, 115, 9), oval(205, 102, 22, 22),
        line(355, 195, 390, 115, 9), oval(395, 102, 22, 22),
        oval(300, 520, 118, 138),
        rrect(145, 455, 62, 34, 16), rrect(393, 455, 62, 34, 16),
        rrect(225, 625, 48, 85, 16), rrect(327, 625, 48, 85, 16),
        oval(300, 290, 136, 106),
        oval(240, 275, 26, 26), oval(300, 255, 26, 26), oval(360, 275, 26, 26),
        oval(240, 275, 10, 10, "black", 4), oval(300, 255, 10, 10, "black", 4), oval(360, 275, 10, 10, "black", 4),
        arc(300, 335, 44, 24, 15, 150, 7),
        oval(300, 525, 58, 58),
    ]))
    # 37. UFO Saucer
    items.append(("UFO Saucer", "Space", [
        poly([(215, 485), (145, 695), (455, 695), (385, 485)]),
        oval(300, 335, 118, 104),
        oval(300, 425, 232, 76),
        oval(175, 425, 26, 22), oval(258, 438, 26, 22), oval(342, 438, 26, 22), oval(425, 425, 26, 22),
        poly(star_pts(115, 165, 36, 16, 5)), poly(star_pts(485, 185, 36, 16, 5)),
    ] + cute_face(300, 320, 34, -8, 10, 22, 26)))
    # 38. Astronaut Helmet
    items.append(("Astronaut Helmet", "Space", [
        oval(135, 395, 34, 62), oval(465, 395, 34, 62),
        oval(300, 395, 175, 178),
        rrect(175, 285, 250, 185, 68),
        rrect(210, 565, 180, 62, 22),
        oval(255, 595, 16, 16), oval(300, 595, 16, 16), oval(345, 595, 16, 16),
        poly(star_pts(120, 165, 36, 16, 5)), poly(star_pts(485, 170, 36, 16, 5)),
    ] + cute_face(300, 378, 46, -12, 13, 32, 34)))
    # 39. Space Satellite
    items.append(("Space Satellite", "Space", [
        rrect(55, 315, 165, 165, 12),
        line(110, 315, 110, 480, 7), line(165, 315, 165, 480, 7), line(55, 398, 220, 398, 7),
        rrect(380, 315, 165, 165, 12),
        line(435, 315, 435, 480, 7), line(490, 315, 490, 480, 7), line(380, 398, 545, 398, 7),
        rrect(230, 285, 140, 225, 24),
        oval(300, 395, 42, 42),
        poly([(245, 285), (300, 195), (355, 285)]),
        oval(300, 180, 22, 22),
        poly([(250, 510), (300, 610), (350, 510)]),
    ]))
    # 40. Space Shuttle
    items.append(("Space Shuttle", "Space", [
        poly([(215, 340), (75, 575), (225, 555)]),
        poly([(385, 340), (525, 575), (375, 555)]),
        poly([(300, 105), (225, 275), (375, 275)]),
        rrect(225, 265, 150, 305, 28),
        poly([(260, 235), (340, 235), (355, 285), (245, 285)]),
        rrect(255, 330, 90, 140, 16),
        rrect(240, 570, 44, 48, 12), rrect(316, 570, 44, 48, 12),
        poly([(245, 620), (300, 725), (355, 620)]),
    ]))
    return items


def build_ocean():
    items = []
    # 41. Happy Whale
    items.append(("Happy Whale", "Ocean", [
        oval(245, 185, 36, 56), oval(325, 185, 36, 56),
        poly([(425, 455), (535, 365), (515, 465), (545, 535), (415, 495)]),
        oval(275, 455, 185, 138),
        oval(255, 535, 148, 56),
        oval(175, 425, 14, 14, "black", 4),
        arc(185, 475, 48, 26, 10, 155, 8),
        oval(175, 645, 95, 26), oval(385, 650, 105, 26),
    ]))
    # 42. Sea Turtle
    items.append(("Sea Turtle", "Ocean", [
        oval(155, 325, 84, 42), oval(445, 325, 84, 42),
        oval(195, 585, 54, 40), oval(405, 585, 54, 40),
        oval(300, 200, 62, 74),
        oval(300, 445, 148, 178),
        poly(reg_poly(300, 445, 76, 6)),
        oval(300, 325, 34, 28), oval(300, 565, 34, 28),
        oval(205, 445, 28, 42), oval(395, 445, 28, 42),
    ] + cute_face(300, 192, 24, -10, 9, 20, 22)))
    # 43. Cute Octopus
    items.append(("Cute Octopus", "Ocean", [
        oval(135, 575, 34, 95), oval(205, 605, 34, 95),
        oval(275, 615, 32, 95), oval(345, 615, 32, 95),
        oval(415, 605, 34, 95), oval(475, 575, 34, 95),
        oval(300, 355, 156, 152),
        oval(215, 265, 28, 26), oval(385, 265, 28, 26), oval(300, 235, 26, 22),
    ] + cute_face(300, 365, 48, -12, 14, 34, 36)))
    # 44. Clown Fish
    items.append(("Clown Fish", "Ocean", [
        poly([(425, 400), (545, 290), (545, 510)]),
        poly([(255, 275), (345, 195), (385, 295)]),
        poly([(265, 525), (345, 605), (385, 505)]),
        oval(285, 400, 175, 128),
        rrect(210, 285, 48, 230, 18),
        rrect(325, 292, 48, 216, 18),
        oval(162, 372, 14, 14, "black", 4),
        arc(165, 422, 36, 20, 10, 155, 7),
        oval(115, 225, 24, 24), oval(148, 165, 18, 18),
    ]))
    # 45. Smiling Dolphin
    items.append(("Smiling Dolphin", "Ocean", [
        poly([(270, 265), (345, 185), (365, 290)]),
        poly([(435, 475), (545, 415), (515, 500), (545, 565), (425, 515)]),
        oval(285, 425, 175, 122),
        oval(105, 435, 54, 26),
        oval(285, 535, 52, 34),
        oval(182, 392, 13, 13, "black", 4),
        arc(178, 442, 44, 20, 10, 150, 7),
        oval(175, 640, 95, 26), oval(395, 645, 105, 26),
    ]))
    # 46. Starfish
    items.append(("Starfish", "Ocean", [
        poly(star_pts(300, 410, 245, 108, 5)),
        oval(300, 245, 18, 18), oval(445, 355, 18, 18),
        oval(385, 535, 18, 18), oval(215, 535, 18, 18), oval(155, 355, 18, 18),
    ] + cute_face(300, 410, 34, -10, 11, 24, 28)))
    # 47. Sea Crab
    items.append(("Sea Crab", "Ocean", [
        line(245, 330, 225, 245, 10), oval(225, 232, 26, 26),
        line(355, 330, 375, 245, 10), oval(375, 232, 26, 26),
        oval(225, 232, 10, 10, "black", 4), oval(375, 232, 10, 10, "black", 4),
        oval(125, 255, 58, 52), oval(475, 255, 58, 52),
        rrect(95, 465, 78, 28, 12), rrect(427, 465, 78, 28, 12),
        rrect(110, 525, 78, 28, 12), rrect(412, 525, 78, 28, 12),
        oval(300, 455, 165, 118),
        arc(300, 470, 52, 28, 15, 150, 8),
    ]))
    # 48. Jellyfish
    items.append(("Jellyfish", "Ocean", [
        rrect(165, 425, 34, 215, 16), rrect(235, 435, 34, 240, 16),
        rrect(305, 435, 34, 240, 16), rrect(375, 425, 34, 215, 16),
        oval(300, 335, 175, 138),
        rrect(125, 365, 350, 72, 28),
        oval(210, 270, 26, 22), oval(390, 270, 26, 22), oval(300, 235, 24, 20),
    ] + cute_face(300, 345, 46, -8, 12, 26, 32)))
    # 49. Seahorse
    items.append(("Seahorse", "Ocean", [
        poly([(365, 375), (455, 335), (445, 455), (365, 445)]),
        oval(300, 425, 92, 132),
        oval(290, 615, 78, 78), oval(290, 615, 34, 34),
        oval(285, 235, 86, 78),
        rrect(145, 225, 82, 34, 14),
        poly([(270, 160), (295, 115), (325, 160)]),
        oval(255, 225, 12, 12, "black", 4),
        oval(260, 425, 42, 86),
    ]))
    # 50. Treasure Chest
    items.append(("Treasure Chest", "Ocean", [
        rrect(105, 240, 390, 145, 44),
        rrect(95, 365, 410, 245, 18),
        rrect(155, 240, 44, 370, 6), rrect(401, 240, 44, 370, 6),
        rrect(95, 355, 410, 42, 8),
        rrect(265, 345, 70, 88, 14),
        oval(300, 385, 14, 14),
        oval(175, 665, 48, 22), oval(425, 665, 52, 22),
    ]))
    return items


def build_nature():
    items = []
    # 51. Big Sunflower
    s = [rrect(284, 465, 32, 245, 12), oval(220, 585, 62, 28), oval(380, 585, 62, 28)]
    for i in range(12):
        a = math.radians(i * 30)
        s.append(oval(300 + 148 * math.cos(a), 325 + 148 * math.sin(a), 44, 44))
    s += [oval(300, 325, 108, 108)] + cute_face(300, 325, 36, -12, 11, 26, 30)
    items.append(("Big Sunflower", "Nature", s))

    # 52. Pretty Tulip
    items.append(("Pretty Tulip", "Nature", [
        rrect(286, 445, 28, 245, 10),
        poly([(285, 620), (145, 485), (210, 650)]),
        poly([(315, 620), (455, 485), (390, 650)]),
        poly([(165, 205), (235, 275), (300, 165), (365, 275), (435, 205), (425, 435), (300, 475), (175, 435)]),
        rrect(205, 665, 190, 58, 16),
    ]))
    # 53. Happy Daisy
    s = [rrect(286, 465, 28, 240, 10), oval(225, 595, 56, 26), oval(375, 595, 56, 26)]
    for i in range(8):
        a = math.radians(i * 45)
        s.append(oval(300 + 132 * math.cos(a), 325 + 132 * math.sin(a), 54, 54))
    s += [oval(300, 325, 86, 86)] + cute_face(300, 325, 28, -8, 10, 22, 24)
    items.append(("Happy Daisy", "Nature", s))

    # 54. Oak Tree
    items.append(("Oak Tree", "Nature", [
        rrect(245, 445, 110, 260, 18),
        oval(300, 555, 24, 34),
        oval(190, 345, 105, 95), oval(410, 345, 105, 95),
        oval(220, 235, 105, 95), oval(380, 235, 105, 95),
        oval(300, 290, 138, 125),
        oval(225, 285, 24, 24), oval(365, 255, 24, 24), oval(310, 355, 24, 24),
    ]))
    # 55. Pine Tree
    items.append(("Pine Tree", "Nature", [
        rrect(255, 575, 90, 135, 12),
        poly([(300, 325), (105, 590), (495, 590)]),
        poly([(300, 215), (145, 455), (455, 455)]),
        poly([(300, 120), (195, 315), (405, 315)]),
        poly(star_pts(300, 105, 42, 18, 5)),
        oval(245, 385, 22, 22), oval(355, 415, 22, 22), oval(215, 525, 24, 24), oval(365, 535, 24, 24),
    ]))
    # 56. Cute Mushroom
    items.append(("Cute Mushroom", "Nature", [
        rrect(225, 415, 150, 255, 38),
        oval(300, 345, 220, 155),
        rrect(95, 385, 410, 62, 26),
        oval(195, 295, 38, 34), oval(310, 248, 42, 36), oval(415, 305, 36, 32),
        oval(175, 655, 78, 34), oval(425, 655, 78, 34),
    ] + cute_face(300, 525, 36, -10, 11, 24, 26)))
    # 57. Rainbow & Clouds
    items.append(("Rainbow & Clouds", "Nature", [
        oval(300, 495, 245, 225),
        oval(300, 495, 195, 178),
        oval(300, 495, 145, 132),
        oval(300, 495, 95, 86),
        rrect(40, 495, 520, 245, 0, "white", 0),
        oval(145, 525, 82, 58), oval(205, 495, 62, 50), oval(95, 535, 54, 44),
        oval(455, 525, 82, 58), oval(395, 495, 62, 50), oval(505, 535, 54, 44),
        poly(star_pts(155, 185, 38, 17, 5)), poly(star_pts(445, 185, 38, 17, 5)),
    ]))
    # 58. Fluttering Butterfly
    items.append(("Fluttering Butterfly", "Nature", [
        line(285, 245, 245, 155, 8), oval(240, 148, 18, 18),
        line(315, 245, 355, 155, 8), oval(360, 148, 18, 18),
        oval(165, 335, 118, 108), oval(435, 335, 118, 108),
        oval(190, 515, 95, 88), oval(410, 515, 95, 88),
        oval(165, 335, 48, 44), oval(435, 335, 48, 44),
        oval(190, 515, 36, 36), oval(410, 515, 36, 36),
        oval(300, 445, 42, 165),
        oval(300, 265, 46, 44),
    ]))
    # 59. Busy Bee
    items.append(("Busy Bee", "Nature", [
        oval(255, 235, 68, 92), oval(345, 235, 68, 92),
        oval(300, 435, 168, 126),
        rrect(225, 315, 48, 240, 12), rrect(325, 315, 48, 240, 12),
        poly([(465, 415), (528, 435), (465, 455)]),
        oval(182, 415, 13, 13, "black", 4),
        arc(178, 462, 34, 18, 10, 155, 7),
        line(185, 335, 150, 265, 8), oval(145, 255, 16, 16),
    ]))
    # 60. Spotted Ladybug
    items.append(("Spotted Ladybug", "Nature", [
        line(265, 205, 230, 135, 8), oval(225, 128, 16, 16),
        line(335, 205, 370, 135, 8), oval(375, 128, 16, 16),
        oval(300, 255, 95, 76),
        oval(300, 475, 178, 195),
        line(300, 285, 300, 670, 10),
        oval(215, 395, 34, 34), oval(385, 395, 34, 34),
        oval(205, 515, 38, 38), oval(395, 515, 38, 38),
        oval(235, 605, 28, 28), oval(365, 605, 28, 28),
    ] + cute_face(300, 250, 32, -8, 10, 22, 24)))
    return items


def build_castles():
    items = []
    # 61. Fairy Castle
    items.append(("Fairy Castle", "Castles", [
        rrect(110, 280, 90, 395, 8), rrect(400, 280, 90, 395, 8),
        poly([(95, 285), (155, 150), (215, 285)]),
        poly([(385, 285), (445, 150), (505, 285)]),
        rrect(240, 210, 120, 465, 8),
        poly([(225, 215), (300, 90), (375, 215)]),
        rrect(195, 390, 210, 285, 8),
        rrect(250, 515, 100, 160, 46),
        oval(155, 355, 22, 32), oval(445, 355, 22, 32), oval(300, 295, 28, 38),
    ]))
    # 62. Cozy Cottage
    items.append(("Cozy Cottage", "Castles", [
        rrect(375, 165, 62, 135, 8),
        oval(425, 120, 32, 24), oval(465, 95, 38, 28),
        rrect(125, 360, 350, 315, 16),
        poly([(85, 375), (300, 165), (515, 375)]),
        rrect(250, 495, 100, 180, 16),
        rrect(155, 425, 72, 72, 10), rrect(373, 425, 72, 72, 10),
        oval(300, 295, 34, 34),
    ]))
    # 63. Royal Crown
    items.append(("Royal Crown", "Castles", [
        poly([(100, 560), (85, 265), (200, 390), (300, 200), (400, 390), (515, 265), (500, 560)]),
        rrect(95, 520, 410, 72, 18),
        oval(85, 245, 26, 26), oval(300, 180, 32, 32), oval(515, 245, 26, 26),
        oval(300, 445, 38, 48), oval(190, 465, 28, 34), oval(410, 465, 28, 34),
        oval(170, 556, 18, 18), oval(300, 556, 22, 22), oval(430, 556, 18, 18),
    ]))
    # 64. Magic Wand
    items.append(("Magic Wand", "Castles", [
        rrect(282, 340, 36, 375, 14),
        poly(star_pts(300, 265, 155, 68, 5)),
        poly(star_pts(300, 265, 78, 34, 5)),
        poly(star_pts(130, 435, 36, 16, 5)),
        poly(star_pts(475, 415, 40, 18, 5)),
        poly(star_pts(165, 575, 28, 12, 5)),
        poly(star_pts(445, 565, 30, 14, 5)),
    ]))
    # 65. Treasure Key
    items.append(("Treasure Key", "Castles", [
        oval(300, 235, 125, 125),
        oval(300, 235, 62, 62),
        rrect(274, 345, 52, 345, 18),
        rrect(320, 520, 88, 42, 10),
        rrect(320, 600, 112, 46, 10),
        oval(300, 145, 20, 20),
    ]))
    # 66. Friendly Dragon
    items.append(("Friendly Dragon", "Castles", [
        poly([(180, 425), (65, 285), (145, 515)]),
        poly([(420, 425), (535, 285), (455, 515)]),
        oval(300, 515, 128, 148),
        oval(300, 535, 68, 92),
        oval(215, 655, 46, 32), oval(385, 655, 46, 32),
        poly([(245, 185), (225, 115), (275, 175)]),
        poly([(355, 185), (375, 115), (325, 175)]),
        oval(300, 275, 115, 98),
        oval(268, 312, 12, 10), oval(332, 312, 12, 10),
    ] + cute_face(300, 265, 40, -14, 12, 34, 30)))
    # 67. Magic Unicorn
    items.append(("Magic Unicorn", "Castles", [
        poly([(270, 185), (300, 65), (330, 185)]),
        poly([(205, 235), (185, 145), (255, 205)]),
        poly([(395, 235), (415, 145), (345, 205)]),
        oval(300, 540, 128, 138),
        oval(300, 555, 68, 84),
        oval(220, 665, 42, 28), oval(380, 665, 42, 28),
        oval(300, 295, 118, 108),
        oval(300, 345, 68, 46),
        poly(star_pts(120, 365, 34, 15, 5)), poly(star_pts(480, 365, 34, 15, 5)),
    ] + cute_face(300, 280, 42, -10, 12, 48, 28)))
    # 68. Wizard Hat
    items.append(("Wizard Hat", "Castles", [
        poly([(115, 540), (315, 125), (485, 540)]),
        oval(300, 560, 245, 72),
        rrect(165, 475, 270, 54, 16),
        poly(star_pts(295, 325, 52, 22, 5)),
        poly(star_pts(235, 425, 34, 15, 5)),
        poly(star_pts(375, 415, 36, 16, 5)),
        oval(300, 502, 22, 22),
    ]))
    # 69. Knight Shield
    items.append(("Knight Shield", "Castles", [
        poly([(120, 165), (480, 165), (465, 485), (300, 685), (135, 485)]),
        poly([(165, 210), (435, 210), (422, 465), (300, 625), (178, 465)]),
        rrect(278, 210, 44, 410, 6),
        rrect(175, 355, 250, 44, 6),
        poly(star_pts(300, 378, 56, 26, 5)),
    ]))
    # 70. Hot Air Balloon
    items.append(("Hot Air Balloon", "Castles", [
        line(225, 475, 245, 575, 8), line(375, 475, 355, 575, 8),
        rrect(230, 570, 140, 115, 18),
        rrect(220, 560, 160, 32, 10),
        oval(300, 310, 185, 200),
        oval(300, 310, 118, 198),
        oval(300, 310, 52, 196),
        rrect(125, 285, 350, 50, 12),
    ]))
    return items


def build_food():
    items = []
    # 71. Juicy Apple
    items.append(("Juicy Apple", "Food", [
        rrect(284, 135, 32, 95, 12),
        oval(365, 175, 62, 30),
        oval(240, 455, 135, 188), oval(360, 455, 135, 188),
        oval(300, 465, 165, 175),
        oval(220, 380, 28, 52),
    ] + cute_face(300, 465, 44, -10, 13, 30, 32)))
    # 72. Sweet Cupcake
    items.append(("Sweet Cupcake", "Food", [
        poly([(155, 455), (445, 455), (395, 680), (205, 680)]),
        line(235, 455, 255, 680, 8), line(300, 455, 300, 680, 8), line(365, 455, 345, 680, 8),
        oval(300, 375, 175, 95),
        oval(300, 290, 135, 82),
        oval(300, 220, 86, 56),
        oval(300, 145, 38, 38),
        rrect(294, 92, 12, 34, 4),
    ]))
    # 73. Ice Cream Cone
    items.append(("Ice Cream Cone", "Food", [
        poly([(185, 435), (415, 435), (300, 720)]),
        line(225, 495, 375, 495, 7), line(252, 565, 348, 565, 7), line(276, 635, 324, 635, 7),
        oval(225, 385, 78, 74), oval(375, 385, 78, 74),
        oval(300, 355, 108, 92),
        oval(300, 240, 96, 86),
        oval(300, 142, 34, 34),
    ]))
    # 74. Pizza Slice
    items.append(("Pizza Slice", "Food", [
        rrect(115, 165, 370, 72, 34),
        poly([(130, 230), (470, 230), (300, 690)]),
        oval(245, 315, 38, 38), oval(355, 325, 38, 38),
        oval(295, 445, 40, 40), oval(255, 535, 30, 30), oval(338, 520, 32, 32),
    ]))
    # 75. Birthday Cake
    items.append(("Birthday Cake", "Food", [
        rrect(210, 185, 26, 95, 8), oval(223, 152, 18, 28),
        rrect(287, 175, 26, 105, 8), oval(300, 142, 18, 28),
        rrect(364, 185, 26, 95, 8), oval(377, 152, 18, 28),
        rrect(165, 280, 270, 145, 22),
        rrect(105, 425, 390, 215, 24),
        rrect(105, 495, 390, 44, 6),
        rrect(80, 640, 440, 36, 16),
        oval(205, 355, 22, 22), oval(300, 355, 22, 22), oval(395, 355, 22, 22),
    ]))
    # 76. Cute Donut
    items.append(("Cute Donut", "Food", [
        oval(300, 405, 215, 215),
        oval(300, 405, 168, 168),
        oval(300, 405, 76, 76),
        rrect(185, 280, 44, 18, 8), rrect(360, 275, 44, 18, 8),
        rrect(160, 415, 44, 18, 8), rrect(400, 415, 44, 18, 8),
        rrect(235, 525, 44, 18, 8), rrect(340, 520, 44, 18, 8),
    ]))
    # 77. Fresh Strawberry
    items.append(("Fresh Strawberry", "Food", [
        poly([(155, 245), (235, 205), (300, 145), (365, 205), (445, 245), (300, 315)]),
        poly([(145, 275), (455, 275), (435, 515), (300, 695), (165, 515)]),
        oval(235, 375, 16, 24), oval(365, 375, 16, 24), oval(300, 445, 16, 24),
        oval(225, 505, 16, 24), oval(375, 505, 16, 24), oval(300, 585, 16, 24),
    ]))
    # 78. Watermelon Slice
    items.append(("Watermelon Slice", "Food", [
        poly([(85, 315), (515, 315), (475, 515), (385, 610), (300, 645), (215, 610), (125, 515)]),
        poly([(125, 345), (475, 345), (442, 488), (365, 565), (300, 592), (235, 565), (158, 488)]),
        oval(225, 415, 16, 24), oval(300, 425, 16, 24), oval(375, 415, 16, 24),
        oval(265, 505, 16, 24), oval(335, 505, 16, 24),
    ]))
    # 79. Smiling Pineapple
    items.append(("Smiling Pineapple", "Food", [
        poly([(225, 275), (165, 135), (275, 235)]),
        poly([(375, 275), (435, 135), (325, 235)]),
        poly([(255, 265), (300, 105), (345, 265)]),
        oval(300, 485, 158, 198),
        line(185, 385, 415, 585, 7), line(185, 585, 415, 385, 7),
        line(155, 485, 445, 485, 7),
    ] + cute_face(300, 465, 44, -12, 13, 28, 32)))
    # 80. Teacup & Saucer
    items.append(("Teacup & Saucer", "Food", [
        oval(455, 425, 68, 76), oval(455, 425, 34, 42),
        rrect(135, 305, 310, 245, 65),
        oval(290, 575, 215, 46),
        rrect(135, 305, 310, 48, 18),
        oval(245, 205, 22, 46), oval(325, 185, 22, 48),
        poly(star_pts(290, 445, 46, 20, 5)),
    ]))
    return items


def build_robots_toys():
    items = []
    # 81. Friendly Robot
    items.append(("Friendly Robot", "Robots & Toys", [
        line(300, 175, 300, 105, 10), oval(300, 92, 24, 24),
        rrect(175, 175, 250, 165, 28),
        rrect(155, 355, 290, 235, 28),
        rrect(75, 380, 72, 155, 22), rrect(453, 380, 72, 155, 22),
        rrect(195, 595, 72, 115, 18), rrect(333, 595, 72, 115, 18),
        rrect(210, 405, 180, 115, 16),
        oval(255, 462, 24, 24), oval(345, 462, 24, 24),
        rrect(215, 215, 54, 44, 10), rrect(331, 215, 54, 44, 10),
        rrect(235, 285, 130, 28, 10),
    ]))
    # 82. Teddy Bear
    items.append(("Teddy Bear", "Robots & Toys", [
        oval(195, 185, 48, 48), oval(195, 185, 24, 24),
        oval(405, 185, 48, 48), oval(405, 185, 24, 24),
        oval(300, 520, 135, 148), oval(300, 535, 76, 86),
        oval(155, 465, 52, 76), oval(445, 465, 52, 76),
        oval(210, 665, 54, 44), oval(390, 665, 54, 44),
        oval(300, 285, 126, 112),
        oval(300, 325, 52, 38), oval(300, 310, 18, 12, "black", 4),
        poly([(255, 415), (300, 440), (255, 465)]),
        poly([(345, 415), (300, 440), (345, 465)]),
    ] + cute_face(300, 275, 42, -16, 12, 54, 28)))
    # 83. Flying Kite
    items.append(("Flying Kite", "Robots & Toys", [
        poly([(300, 105), (485, 345), (300, 585), (115, 345)]),
        line(300, 105, 300, 585, 9), line(115, 345, 485, 345, 9),
        line(300, 585, 300, 725, 8),
        poly([(255, 625), (300, 645), (255, 665)]), poly([(345, 625), (300, 645), (345, 665)]),
        poly([(255, 685), (300, 705), (255, 725)]), poly([(345, 685), (300, 705), (345, 725)]),
        oval(245, 295, 28, 28), oval(355, 395, 28, 28),
    ]))
    # 84. Spinning Top
    items.append(("Spinning Top", "Robots & Toys", [
        rrect(274, 145, 52, 115, 16),
        oval(300, 345, 215, 95),
        poly([(105, 375), (495, 375), (300, 675)]),
        rrect(155, 445, 290, 44, 12),
        rrect(210, 525, 180, 38, 12),
        oval(300, 685, 20, 20),
    ]))
    # 85. Toy Blocks
    items.append(("Toy Blocks", "Robots & Toys", [
        rrect(210, 145, 180, 180, 20),
        rrect(110, 335, 180, 180, 20),
        rrect(310, 335, 180, 180, 20),
        rrect(210, 525, 180, 180, 20),
        poly(star_pts(300, 235, 54, 24, 5)),
        oval(200, 425, 52, 52),
        poly([(400, 375), (350, 475), (450, 475)]),
        rrect(255, 570, 90, 90, 14),
    ]))
    # 86. Pinwheel
    items.append(("Pinwheel", "Robots & Toys", [
        rrect(284, 385, 32, 325, 12),
        poly([(300, 365), (300, 145), (445, 235)]),
        poly([(300, 365), (515, 365), (425, 505)]),
        poly([(300, 365), (300, 585), (155, 495)]),
        poly([(300, 365), (85, 365), (175, 225)]),
        oval(300, 365, 42, 42),
    ]))
    # 87. Jack-in-the-Box
    items.append(("Jack-in-the-Box", "Robots & Toys", [
        rrect(150, 435, 300, 245, 22),
        poly(star_pts(300, 558, 62, 28, 5)),
        rrect(274, 340, 52, 95, 14),
        poly([(215, 215), (300, 95), (385, 215)]),
        oval(300, 95, 26, 26),
        oval(300, 275, 92, 86),
        rrect(450, 535, 62, 24, 10), oval(515, 547, 22, 22),
    ] + cute_face(300, 275, 32, -8, 10, 24, 26)))
    # 88. Plush Owl
    items.append(("Plush Owl", "Robots & Toys", [
        poly([(175, 235), (195, 145), (255, 205)]),
        poly([(425, 235), (405, 145), (345, 205)]),
        oval(145, 465, 58, 122), oval(455, 465, 58, 122),
        oval(300, 435, 165, 215),
        oval(300, 515, 98, 112),
        oval(242, 315, 54, 54), oval(358, 315, 54, 54),
        oval(242, 315, 22, 22, "black", 4), oval(358, 315, 22, 22, "black", 4),
        poly([(278, 355), (322, 355), (300, 395)]),
        oval(240, 655, 36, 24), oval(360, 655, 36, 24),
    ]))
    # 89. Toy Drum
    items.append(("Toy Drum", "Robots & Toys", [
        line(145, 165, 265, 295, 10), oval(140, 160, 22, 22),
        line(455, 165, 335, 295, 10), oval(460, 160, 22, 22),
        rrect(115, 325, 370, 275, 24),
        oval(300, 325, 185, 52),
        oval(300, 600, 185, 46),
        poly([(135, 375), (215, 565), (300, 375), (385, 565), (465, 375), (465, 565), (135, 565)]),
    ]))
    # 90. Toy Car Track
    items.append(("Toy Duck", "Robots & Toys", [
        oval(315, 485, 168, 126),
        oval(335, 485, 86, 56),
        oval(225, 285, 95, 92),
        poly([(138, 280), (75, 305), (145, 328)]),
        oval(205, 265, 14, 14, "black", 4),
        poly([(465, 455), (535, 415), (485, 515)]),
        oval(245, 635, 110, 26), oval(395, 640, 98, 26),
    ]))
    return items


def build_sports_music():
    items = []
    # 91. Soccer Ball
    items.append(("Soccer Ball", "Sports & Music", [
        oval(300, 400, 215, 215),
        poly(reg_poly(300, 400, 68, 5)),
        poly(reg_poly(300, 228, 46, 5)),
        poly(reg_poly(460, 345, 46, 5)),
        poly(reg_poly(400, 538, 46, 5)),
        poly(reg_poly(200, 538, 46, 5)),
        poly(reg_poly(140, 345, 46, 5)),
        line(300, 332, 300, 274, 8),
        line(365, 378, 415, 355, 8),
        line(235, 378, 185, 355, 8),
        line(340, 455, 375, 498, 8),
        line(260, 455, 225, 498, 8),
    ]))
    # 92. Trophy Cup
    items.append(("Trophy Cup", "Sports & Music", [
        oval(145, 285, 68, 76), oval(145, 285, 36, 44),
        oval(455, 285, 68, 76), oval(455, 285, 36, 44),
        poly([(165, 175), (435, 175), (395, 455), (205, 455)]),
        rrect(268, 455, 64, 115, 12),
        rrect(195, 565, 210, 52, 14),
        rrect(155, 615, 290, 62, 16),
        poly(star_pts(300, 310, 64, 28, 5)),
    ]))
    # 93. Acoustic Guitar
    items.append(("Acoustic Guitar", "Sports & Music", [
        rrect(268, 120, 64, 240, 12),
        rrect(250, 85, 100, 68, 16),
        oval(300, 405, 125, 108),
        oval(300, 555, 165, 145),
        oval(300, 455, 54, 54),
        rrect(245, 565, 110, 34, 10),
        line(286, 150, 286, 565, 5), line(314, 150, 314, 565, 5),
    ]))
    # 94. Musical Note
    items.append(("Musical Note", "Sports & Music", [
        rrect(175, 165, 275, 64, 16),
        rrect(175, 225, 42, 340, 12),
        rrect(408, 225, 42, 300, 12),
        oval(155, 575, 76, 58),
        oval(388, 535, 76, 58),
        poly(star_pts(300, 355, 48, 22, 5)),
    ]))
    # 95. Basketball
    items.append(("Basketball", "Sports & Music", [
        oval(300, 400, 215, 215),
        line(300, 185, 300, 615, 10),
        line(85, 400, 515, 400, 10),
        oval(145, 400, 75, 165),
        oval(455, 400, 75, 165),
    ]))
    # 96. Piano Keyboard
    items.append(("Piano Keyboard", "Sports & Music", [
        rrect(75, 225, 450, 345, 24),
        rrect(95, 295, 82, 250, 8), rrect(177, 295, 82, 250, 8),
        rrect(259, 295, 82, 250, 8), rrect(341, 295, 82, 250, 8),
        rrect(423, 295, 82, 250, 8),
        rrect(152, 295, 48, 145, 8), rrect(234, 295, 48, 145, 8),
        rrect(316, 295, 48, 145, 8), rrect(398, 295, 48, 145, 8),
        poly(star_pts(300, 258, 26, 12, 5)),
    ]))
    # 97. Golden Trumpet
    items.append(("Golden Trumpet", "Sports & Music", [
        rrect(85, 375, 295, 50, 14),
        poly([(365, 375), (515, 265), (515, 535), (365, 425)]),
        rrect(175, 425, 165, 86, 32),
        rrect(205, 315, 28, 65, 8), rrect(245, 315, 28, 65, 8), rrect(285, 315, 28, 65, 8),
        rrect(65, 360, 28, 80, 10),
        poly(star_pts(445, 195, 36, 16, 5)),
    ]))
    # 98. Baseball Cap
    items.append(("Baseball Cap", "Sports & Music", [
        oval(300, 375, 185, 155),
        rrect(115, 435, 370, 56, 16),
        oval(365, 495, 175, 48),
        oval(300, 215, 26, 20),
        poly(star_pts(265, 345, 54, 24, 5)),
    ]))
    # 99. Skateboard
    items.append(("Skateboard", "Sports & Music", [
        rrect(145, 115, 310, 575, 145),
        rrect(185, 165, 230, 475, 105),
        rrect(155, 265, 290, 46, 10),
        rrect(155, 495, 290, 46, 10),
        poly(star_pts(300, 400, 74, 34, 5)),
    ]))
    # 100. Award Ribbon
    items.append(("Award Ribbon", "Sports & Music", [
        poly([(205, 435), (165, 705), (245, 645), (295, 705), (295, 435)]),
        poly([(305, 435), (305, 705), (355, 645), (435, 705), (395, 435)]),
        poly(star_pts(300, 315, 195, 155, 16)),
        oval(300, 315, 125, 125),
        poly(star_pts(300, 315, 74, 32, 5)),
    ]))
    return items


def to_mvg(shapes):
    cmds = []
    for s in shapes:
        t = s["t"]
        sw = s.get("sw", 9)
        stroke = "#111111" if sw > 0 else "none"
        fill = s.get("fill", "white")
        if t == "oval":
            cmds.append(
                f"fill {fill} stroke {stroke} stroke-width {sw} "
                f"ellipse {s['cx']},{s['cy']} {s['rx']},{s['ry']} 0,360"
            )
        elif t == "rrect":
            x1, y1 = s["x"], s["y"]
            x2, y2 = x1 + s["w"], y1 + s["h"]
            r = min(s["r"], s["w"] / 2.0, s["h"] / 2.0)
            cmds.append(
                f"fill {fill} stroke {stroke} stroke-width {sw} "
                f"roundrectangle {x1},{y1} {x2},{y2} {r},{r}"
            )
        elif t == "poly":
            pts_str = " ".join(f"{x},{y}" for x, y in s["pts"])
            cmds.append(
                f"fill {fill} stroke {stroke} stroke-width {sw} stroke-linejoin round "
                f"polygon {pts_str}"
            )
        elif t == "line":
            cmds.append(
                f"fill none stroke {stroke} stroke-width {sw} stroke-linecap round "
                f"line {s['x1']},{s['y1']} {s['x2']},{s['y2']}"
            )
        elif t == "arc":
            sa = s["sa"]
            ea = sa + s["swp"]
            cmds.append(
                f"fill none stroke {stroke} stroke-width {sw} stroke-linecap round "
                f"ellipse {s['cx']},{s['cy']} {s['rx']},{s['ry']} {sa},{ea}"
            )
    return "\n".join(cmds)


def render_png(args):
    idx, title, category, shapes, out_png = args
    mvg = to_mvg(shapes)
    subprocess.run(
        [
            "convert",
            "-size", f"{W}x{H}",
            "xc:white",
            "-antialias",
            "-draw", mvg,
            "-depth", "8",
            f"png:{out_png}"
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True
    )
    return idx


def main():
    all_drawings = (
        build_animals()
        + build_dinosaurs()
        + build_vehicles()
        + build_space()
        + build_ocean()
        + build_nature()
        + build_castles()
        + build_food()
        + build_robots_toys()
        + build_sports_music()
    )
    assert len(all_drawings) == 100, f"Expected 100 drawings, got {len(all_drawings)}"

    os.makedirs("bundles/bundle-1/images", exist_ok=True)
    os.makedirs("app/src/main/assets", exist_ok=True)

    tasks = []
    manifest_items = []
    recipes = []

    for i, (title, category, shapes) in enumerate(all_drawings, start=1):
        item_id = f"b1_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join("bundles/bundle-1/images", file_name)
        tasks.append((i, title, category, shapes, out_png))
        manifest_items.append({
            "id": item_id,
            "title": title,
            "category": category,
            "imageUrl": f"{RAW_BASE}/bundle-1/images/{file_name}"
        })
        recipes.append({
            "id": item_id,
            "title": title,
            "category": category,
            "shapes": shapes
        })

    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, tasks))

    manifest = {
        "bundleId": "color-fill-bundle-1",
        "title": "Color Fill Bundle 1",
        "version": 1,
        "itemCount": len(manifest_items),
        "description": "100 crisp black-and-white drawings across 10 kid-friendly classroom themes (Animals, Dinosaurs, Vehicles, Space, Ocean, Nature, Castles, Food, Robots & Toys, Sports & Music). Works in Fill the Color, Color by Number, Speed Color & Trace Shapes!",
        "items": manifest_items
    }
    with open("bundles/bundle-1/manifest.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    catalog = {
        "version": 1,
        "bundles": [
            {
                "id": "color-fill-bundle-1",
                "title": "Color Fill Bundle 1",
                "subtitle": "100 Classroom Drawings • 10 Themes",
                "description": "Animals, Dinosaurs, Vehicles, Space, Ocean, Nature, Castles, Food, Robots & Toys, Sports & Music. Usable across Fill the Color, Color by Number, Speed Color & Trace!",
                "itemCount": 100,
                "version": 1,
                "manifestUrl": f"{RAW_BASE}/bundle-1/manifest.json",
                "previewUrls": [
                    f"{RAW_BASE}/bundle-1/images/b1_001.png",
                    f"{RAW_BASE}/bundle-1/images/b1_011.png",
                    f"{RAW_BASE}/bundle-1/images/b1_031.png",
                    f"{RAW_BASE}/bundle-1/images/b1_061.png"
                ]
            }
        ]
    }
    with open("bundles/catalog.json", "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    with open("app/src/main/assets/bundle_1_recipes.json", "w", encoding="utf-8") as f:
        json.dump({"items": recipes}, f, separators=(",", ":"))

    print("Successfully generated 100 Bundle 1 PNGs, GitHub catalog/manifest, and offline recipes!")


if __name__ == "__main__":
    main()
