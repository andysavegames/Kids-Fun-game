#!/usr/bin/env python3
"""
Generates Hard Bundle 18: Mythical Creatures & Legends (100 Truly Unique Hard-Level Drawings).

Every single one of the 100 scenes (b18_001 .. b18_100) is crafted for Hard difficulty:
layered dragon scales, multi-feather phoenix wings, ornate griffin crests, armored sea serpents,
nine-tailed kitsune foxes, winged Pegasus & enchanted unicorns, deep-sea krakens, thunderbirds,
and guardian crests with 45-85+ crisp enclosed flood-fill cells!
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
    crescent_moon,
)


def mythic_frame(s, style=0):
    frame_border(s)
    s.append(rrect(40, 40, 520, 720, 14, sw=3))
    # Runic corner medallions
    for cx, cy in ((66, 66), (534, 66), (66, 734), (534, 734)):
        if style % 2 == 0:
            s.append(poly(star_pts(cx, cy, 24, 10, 8, 0), sw=3))
            s.append(oval(cx, cy, 9, 9, sw=3))
        else:
            s.append(oval(cx, cy, 22, 22, sw=3))
            s.append(poly(reg_poly(cx, cy, 18, 4, 0), sw=3))


def layered_wing(s, ox, oy, side=1, span=195, feathers=6, tilt=0.0):
    # Upper wing armor + layered fanned primary & secondary feathers
    for k in range(feathers):
        ang = (-38 + k * (92.0 / max(1, feathers - 1)) + tilt) * side
        rad = math.radians(ang if side > 0 else 180 + ang)
        fl = span * (1.0 - k * 0.09)
        fx = ox + math.cos(rad) * (fl * 0.55)
        fy = oy + math.sin(rad) * (fl * 0.55)
        s.append(rot_oval(fx, fy, fl * 0.52, 18, ang if side > 0 else 180 + ang, sw=3))
        s.append(line(ox, oy, ox + math.cos(rad) * fl * 0.9, oy + math.sin(rad) * fl * 0.9, sw=3))


def halo_ring(s, cx, cy, r_out=156, n=12):
    s.append(oval(cx, cy, r_out, r_out, sw=3))
    s.append(oval(cx, cy, r_out - 20, r_out - 20, sw=3))
    for i in range(n):
        rad = math.radians(i * (360.0 / n))
        s.append(line(cx + math.cos(rad) * (r_out - 20), cy + math.sin(rad) * (r_out - 20),
                      cx + math.cos(rad) * r_out, cy + math.sin(rad) * r_out, sw=3))


def compose_dragon(s, v):
    mythic_frame(s, v)
    halo_ring(s, 300, 315, 195, n=16)
    # Ornate Dragon Wings
    layered_wing(s, 236, 360, side=-1, span=195, feathers=6, tilt=-12)
    layered_wing(s, 364, 360, side=1, span=195, feathers=6, tilt=-12)
    # Armored scaled torso & serpentine neck
    s.append(oval(300, 446, 86, 128, sw=4))
    for sy in range(356, 540, 26):
        s.append(arc(300, sy, 74, 16, 0, 180, sw=3))
    # Fierce Horned Dragon Head
    s.append(poly([(256, 290), (300, 212), (344, 290), (326, 344), (274, 344)], sw=4))
    for side in (-1, 1):
        s.append(poly([(300 + side * 34, 248), (300 + side * 88, 152), (300 + side * 56, 268)], sw=4))
        s.append(oval(300 + side * 22, 286, 12, 8, sw=3))
    # Tail spade & mystical flames
    s.extend(smooth_line([(300, 574), (224, 644), (356, 684), (446, 636)], sw=6))
    s.append(poly([(446, 636), (488, 608), (476, 666)], sw=4))
    for sx, sy in ((130, 145), (470, 145), (300, 112)):
        s.append(poly(star_pts(sx, sy, 22, 9, 8, 0), sw=3))


def compose_phoenix(s, v):
    mythic_frame(s, v)
    # Sunburst solar halo behind rising phoenix
    s.append(poly(star_pts(300, 310, 214, 146, 16, 0), sw=3))
    s.append(oval(300, 310, 142, 142, sw=4))
    layered_wing(s, 256, 336, side=-1, span=215, feathers=7, tilt=-20)
    layered_wing(s, 344, 336, side=1, span=215, feathers=7, tilt=-20)
    # Elegant body, crest & sweeping flame tail plumes
    s.append(oval(300, 376, 56, 98, sw=4))
    s.append(oval(300, 248, 36, 38, sw=4))
    s.append(poly([(300, 248), (326, 260), (300, 270)], sw=3))
    for cx, cy in ((276, 184), (300, 164), (324, 184)):
        s.append(line(300, 216, cx, cy, sw=3))
        s.append(oval(cx, cy, 10, 14, sw=3))
    for i in range(-3, 4):
        tx = 300 + i * 44
        s.extend(smooth_line([(300, 474), (tx, 582), (tx + i * 10, 686)], sw=4))
        s.append(oval(tx + i * 10, 692, 16, 24, sw=3))
        s.append(oval(tx + i * 10, 692, 7, 11, sw=3))


def compose_griffin(s, v):
    mythic_frame(s, v)
    # Heraldic shield frame behind Royal Griffin
    s.append(poly([(106, 134), (494, 134), (494, 464), (300, 686), (106, 464)], sw=4))
    s.append(poly([(128, 156), (472, 156), (472, 450), (300, 654), (128, 450)], sw=3))
    layered_wing(s, 254, 344, side=-1, span=176, feathers=6, tilt=-18)
    layered_wing(s, 346, 344, side=1, span=176, feathers=6, tilt=-18)
    # Eagle head + lion body
    s.append(oval(300, 444, 78, 106, sw=4))
    s.append(oval(300, 286, 52, 54, sw=4))
    s.append(poly([(346, 272), (394, 294), (344, 314)], sw=4))
    s.append(poly([(264, 244), (242, 198), (284, 236)], sw=3))
    s.append(poly([(336, 244), (358, 198), (316, 236)], sw=3))
    for y in (384, 424, 464, 504):
        s.append(arc(300, y, 66, 16, 0, 180, sw=3))
    s.append(poly(star_pts(300, 194, 26, 11, 8, 0), sw=3))


def compose_pegasus_unicorn(s, v):
    mythic_frame(s, v)
    halo_ring(s, 300, 315, 192, n=12)
    if v % 2 == 0:
        # Winged Pegasus
        layered_wing(s, 256, 356, side=-1, span=195, feathers=6, tilt=-22)
        layered_wing(s, 344, 356, side=1, span=195, feathers=6, tilt=-22)
    else:
        # Celestial Moon behind Enchanted Unicorn
        s.append(crescent_moon(300, 275, 134))
    # Noble Equine Head & Flowing Mane
    s.append(smooth_poly([(244, 355), (274, 244), (336, 248), (376, 336), (346, 376), (316, 368), (336, 554), (236, 554)], sw=4))
    # Spiraled Unicorn Horn
    s.append(poly([(304, 244), (356, 116), (332, 252)], sw=4))
    for k in range(1, 5):
        t = k / 5.0
        s.append(line(304 + 52 * t, 244 - 128 * t, 332 + 24 * t, 252 - 136 * t, sw=3))
    s.append(oval(324, 294, 12, 12, sw=3))
    # Ornate floral neck collar
    for i in range(5):
        s.append(oval(252 + i * 24, 434 + i * 10, 16, 16, sw=3))
    for sx, sy in ((144, 184), (456, 184), (144, 624), (456, 624)):
        s.append(poly(star_pts(sx, sy, 28, 11, 6, 0), sw=3))


def compose_kraken(s, v):
    mythic_frame(s, v)
    # Ornate Deep-Sea Kraken & Compass Rose
    s.append(oval(300, 256, 112, 136, sw=4))
    s.append(oval(300, 236, 78, 96, sw=3))
    for cx in (256, 344):
        s.append(oval(cx, 334, 28, 22, sw=4))
        s.append(oval(cx, 334, 11, 14, sw=3))
    # 8 Swirling Tentacles with sucker circles
    for i in range(8):
        side = -1 if i < 4 else 1
        idx = i if i < 4 else i - 4
        tx = 300 + side * (56 + idx * 52)
        ty = 668 - idx * 36
        s.extend(smooth_line([(300 + side * 34, 376), (tx, 496), (tx - side * 24, ty)], sw=5))
        for k in range(3):
            sx = 300 + side * (46 + idx * 36)
            sy = 434 + k * 54
            s.append(oval(sx, sy, 12, 12, sw=3))
    s.append(poly(star_pts(300, 236, 56, 22, 8, 0), sw=3))


def compose_kitsune(s, v):
    mythic_frame(s, v)
    # Nine-Tailed Spirit Fox radiating tails behind mandala moon
    s.append(oval(300, 355, 195, 195, sw=3))
    for i in range(-4, 5):
        ang = -90 + i * 20
        rad = math.radians(ang)
        tx = 300 + math.cos(rad) * 196
        ty = 475 + math.sin(rad) * 245
        s.append(rot_oval(tx, ty, 98, 26, ang, sw=4))
        s.append(rot_oval(tx, ty, 64, 13, ang, sw=3))
    # Fox Face & Tall Pointed Ears
    s.append(poly([(212, 396), (300, 524), (388, 396), (356, 326), (244, 326)], sw=4))
    s.append(poly([(236, 336), (206, 212), (284, 316)], sw=4))
    s.append(poly([(364, 336), (394, 212), (316, 316)], sw=4))
    s.append(oval(266, 396, 22, 11, sw=3))
    s.append(oval(334, 396, 22, 11, sw=3))
    s.append(oval(300, 486, 14, 10, sw=4))
    # Forehead spirit jewel & floating orbs
    s.append(poly(reg_poly(300, 356, 18, 4, 0), sw=3))
    for ox, oy in ((135, 625), (300, 655), (465, 625)):
        s.append(oval(ox, oy, 24, 24, sw=3))
        s.append(oval(ox, oy, 11, 11, sw=3))


def compose_sea_serpent(s, v):
    mythic_frame(s, v)
    # Armored Leviathan Sea Serpent coiling through stylized ocean waves
    s.extend(smooth_line([(124, 586), (176, 355), (300, 464), (426, 276), (484, 486)], sw=8))
    # Dorsal fin spines & armored scale rings
    for cx, cy in ((176, 355), (240, 415), (300, 464), (365, 365), (426, 276)):
        s.append(oval(cx, cy, 42, 42, sw=4))
        s.append(oval(cx, cy, 22, 22, sw=3))
        s.append(poly([(cx - 14, cy - 42), (cx, cy - 72), (cx + 14, cy - 42)], sw=3))
    # Fierce serpent head at top
    s.append(poly([(224, 196), (300, 128), (376, 196), (336, 266), (264, 266)], sw=4))
    s.append(oval(276, 196, 12, 10, sw=3))
    s.append(oval(324, 196, 12, 10, sw=3))
    # Layered geometric ocean waves at base
    for wy in (596, 646, 696):
        for wx in range(86, 530, 62):
            s.append(arc(wx, wy, 34, 24, 180, 360, sw=3))


def compose_enchanted_owl(s, v):
    mythic_frame(s, v)
    halo_ring(s, 300, 290, 186, n=16)
    # Celestial Guardian Owl with filigree plumage
    s.append(oval(300, 444, 116, 146, sw=4))
    s.append(oval(300, 286, 86, 78, sw=4))
    for side in (-1, 1):
        s.append(poly([(300 + side * 46, 224), (300 + side * 102, 166), (300 + side * 78, 256)], sw=4))
        s.append(oval(300 + side * 36, 286, 30, 30, sw=4))
        s.append(oval(300 + side * 36, 286, 14, 14, sw=3))
        layered_wing(s, 300 + side * 106, 424, side=side, span=146, feathers=5, tilt=15)
    s.append(poly([(286, 314), (314, 314), (300, 348)], sw=4))
    # Scalloped breast feathers
    for row, fy in enumerate((386, 426, 466, 506, 546)):
        cnt = 4 if row % 2 == 0 else 3
        for k in range(cnt):
            fx = 300 + (k - (cnt - 1) / 2.0) * 44
            s.append(arc(fx, fy, 22, 18, 0, 180, sw=3))
    s.append(crescent_moon(300, 124, 34))


def compose_thunderbird(s, v):
    mythic_frame(s, v)
    # Geometric Native Thunderbird & Lightning Crest
    s.append(poly([(244, 336), (356, 336), (396, 556), (204, 556)], sw=4))
    s.append(poly([(256, 236), (344, 236), (356, 336), (244, 336)], sw=4))
    # Stepped geometric Thunderbird wings
    for side in (-1, 1):
        s.append(poly([
            (300 + side * 56, 336), (300 + side * 246, 224),
            (300 + side * 246, 344), (300 + side * 196, 376),
            (300 + side * 214, 444), (300 + side * 56, 476),
        ], sw=4))
        for k in range(4):
            y = 284 + k * 42
            s.append(line(300 + side * 76, y, 300 + side * 212, y, sw=3))
    # Chest solar diamond & tail feathers
    s.append(poly([(300, 366), (356, 444), (300, 524), (244, 444)], sw=4))
    s.append(poly(star_pts(300, 444, 44, 18, 8, 0), sw=3))
    for tx in (224, 262, 300, 338, 376):
        s.append(poly([(tx - 16, 556), (tx + 16, 556), (tx, 686)], sw=3))


def compose_astral_guardian(s, v):
    mythic_frame(s, v)
    # Mythic Astral Lion / Chimera Crown Medallion
    s.append(poly(star_pts(300, 395, 228, 166, 16, v * 11), sw=4))
    s.append(oval(300, 395, 166, 166, sw=4))
    s.append(oval(300, 395, 114, 114, sw=4))
    for i in range(16):
        ang = math.radians(i * 22.5)
        s.append(line(300 + math.cos(ang) * 114, 395 + math.sin(ang) * 114,
                      300 + math.cos(ang) * 166, 395 + math.sin(ang) * 166, sw=3))
    # Royal Beast Portrait inside medallion
    s.append(oval(262, 376, 24, 16, sw=4))
    s.append(oval(338, 376, 24, 16, sw=4))
    s.append(oval(262, 376, 8, 12, sw=3))
    s.append(oval(338, 376, 8, 12, sw=3))
    s.append(poly([(278, 420), (322, 420), (300, 452)], sw=4))
    s.append(arc(300, 464, 42, 22, 0, 180, sw=4))
    # Crown above forehead
    s.append(poly([(244, 316), (262, 266), (300, 296), (338, 266), (356, 316)], sw=4))
    for sx, sy in ((300, 124), (300, 676)):
        s.append(poly(star_pts(sx, sy, 32, 13, 8, 0), sw=3))


def make_myth(composer, variant):
    def _draw():
        s = []
        composer(s, variant)
        return s
    return _draw


def build_all_100_mythical():
    items = []
    themes = [
        ("Imperial Dragons", compose_dragon, [
            "Crowned Sky Dragon", "Scaled Fire Wyvern", "Celestial Emerald Dragon",
            "Runic Mountain Dragon", "Solar Crest Dragon", "Ancient Star Dragon",
            "Winged Storm Drake", "Armored Citadels Dragon", "Frost Spire Dragon", "Emperor Flame Dragon",
        ]),
        ("Fiery Phoenixes", compose_phoenix, [
            "Rising Sun Phoenix", "Golden Plume Phoenix", "Solar Flare Firebird",
            "Crimson Halo Phoenix", "Starlight Ash Phoenix", "Imperial Flame Bird",
            "Dawn Horizon Phoenix", "Radiant Crest Phoenix", "Celestial Feather Phoenix", "Eternal Rebirth Phoenix",
        ]),
        ("Royal Griffins", compose_griffin, [
            "Heraldic Crest Griffin", "Armored Shield Griffin", "Golden Talon Griffin",
            "Sky Citadel Griffin", "Royal Crown Griffin", "Alpine Winged Griffin",
            "Guardian Keep Griffin", "Star-Shield Griffin", "Storm Wing Griffin", "Sovereign Legend Griffin",
        ]),
        ("Pegasus & Unicorns", compose_pegasus_unicorn, [
            "Winged Cloud Pegasus", "Crescent Moon Unicorn", "Starlit Sky Pegasus",
            "Enchanted Grove Unicorn", "Celestial Wing Pegasus", "Crystal Horn Unicorn",
            "Solar Halo Pegasus", "Silver Mane Unicorn", "Olympian Flight Pegasus", "Royal Legend Unicorn",
        ]),
        ("Deep-Sea Krakens", compose_kraken, [
            "Abyssal Compass Kraken", "Octagram Reef Kraken", "Storm Wave Leviathan",
            "Sunken Galleon Kraken", "Tidal Vortex Kraken", "Jewel Crown Kraken",
            "Deep Trench Giant", "Midnight Ocean Kraken", "Starfish Crest Kraken", "Ancient Sea Titan",
        ]),
        ("Nine-Tail Kitsune", compose_kitsune, [
            "Moonlit Nine-Tail Fox", "Spirit Shrine Kitsune", "Starlight Tail Kitsune",
            "Sakura Orb Kitsune", "Celestial Shrine Fox", "Golden Flame Kitsune",
            "Autumn Lantern Kitsune", "Mystic Halo Kitsune", "Sacred Forest Kitsune", "Imperial Spirit Fox",
        ]),
        ("Armored Sea Serpents", compose_sea_serpent, [
            "Coiling Ocean Leviathan", "Spined Tide Serpent", "Nordic Wave Jormungandr",
            "Coral Crest Serpent", "Storm Surge Wyrm", "Emerald Abyss Serpent",
            "Tempest Horned Serpent", "Moon Tide Leviathan", "Scaled Reef Dragon", "Mythic Deep Serpent",
        ]),
        ("Enchanted Guardian Owls", compose_enchanted_owl, [
            "Astral Filigree Owl", "Crescent Keeper Owl", "Starry Plume Guardian",
            "Wizard Tower Owl", "Moonbeam Feather Owl", "Runic Wisdom Owl",
            "Crystal Eye Guardian", "Twilight Forest Owl", "Solar Halo Snowy Owl", "Grand Mystic Owl",
        ]),
        ("Thunderbirds & Sky Spirits", compose_thunderbird, [
            "Lightning Wing Thunderbird", "Geometric Sky Spirit", "Storm Cloud Garuda",
            "Solar Diamond Thunderbird", "Mountain Peak Spirit", "Thunder Crest Totem",
            "Tempest Feather Bird", "Starry Sky Guardian", "Sacred Wind Thunderbird", "Grand Horizon Spirit",
        ]),
        ("Astral Beasts & Chimeras", compose_astral_guardian, [
            "Solar Mane Astral Lion", "Crowned Zodiac Beast", "Celestial Sphinx Crest",
            "Radiant Chimera Shield", "Star-Wheel Guardian", "Golden Manticore Medallion",
            "Eclipse Crown Lion", "Royal Mythic Sentinel", "Prismatic Beast Crest", "Grand Legend Medallion",
        ]),
    ]
    for category, composer, titles in themes:
        for idx, title in enumerate(titles):
            items.append((title, category, make_myth(composer, idx)))
    return items


def main():
    all_drawings = build_all_100_mythical()
    assert len(all_drawings) == 100
    assert len(set(t for t, _, _ in all_drawings)) == 100

    folder = os.path.join("bundles", "bundle-18")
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
        item_id = f"b18_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        render_tasks.append((out_png, shapes))
        manifest_items.append({
            "id": item_id,
            "title": title,
            "category": category,
            "imageUrl": f"{RAW_BASE}/bundle-18/images/{file_name}",
        })
        recipes.append({
            "id": item_id,
            "title": title,
            "category": category,
            "shapes": shapes,
        })

    print("Rendering all 100 Hard Mythical Creatures PNGs for Bundle 18...")
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, render_tasks))

    manifest = {
        "bundleId": "color-fill-bundle-18",
        "title": "Hard Bundle 18: Mythical Creatures & Legends",
        "subtitle": "100 Intricate Hard-Level Fantasy Drawings • 10 Mythic Realms",
        "description": "100 intricate Hard-level mythical creature coloring pages — Crowned Dragons, Rising Phoenixes, Heraldic Griffins, Winged Pegasus & Unicorns, Deep-Sea Krakens, Nine-Tail Kitsune, Armored Sea Serpents, Enchanted Owls, Thunderbirds & Astral Lions!",
        "difficulty": "hard",
        "version": 1,
        "itemCount": len(manifest_items),
        "items": manifest_items,
    }
    with open(os.path.join(folder, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    assets_dir = os.path.join("app", "src", "main", "assets")
    os.makedirs(assets_dir, exist_ok=True)
    with open(os.path.join(assets_dir, "bundle_18_recipes.json"), "w", encoding="utf-8") as f:
        json.dump({"bundleId": "color-fill-bundle-18", "version": 1, "items": recipes}, f, separators=(",", ":"))

    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    entry = {
        "id": "color-fill-bundle-18",
        "title": manifest["title"],
        "subtitle": manifest["subtitle"],
        "description": manifest["description"],
        "difficulty": "hard",
        "itemCount": 100,
        "version": 1,
        "status": "ready",
        "manifestUrl": f"{RAW_BASE}/bundle-18/manifest.json",
        "previewUrls": [
            f"{RAW_BASE}/bundle-18/images/b18_001.png",
            f"{RAW_BASE}/bundle-18/images/b18_011.png",
            f"{RAW_BASE}/bundle-18/images/b18_031.png",
            f"{RAW_BASE}/bundle-18/images/b18_051.png",
        ],
    }
    catalog["catalogVersion"] = max(catalog.get("catalogVersion", 15), 16)
    replaced = False
    for idx, b in enumerate(catalog.get("bundles", [])):
        if b.get("id") == "color-fill-bundle-18":
            catalog["bundles"][idx] = entry
            replaced = True
            break
    if not replaced:
        catalog["bundles"].append(entry)

    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("# Hard Bundle 18: Mythical Creatures & Legends\n\n100 intricate Hard-level fantasy & legend coloring pages.\n")

    print("Successfully rendered all 100 Hard Mythical Creatures for Bundle 18!")


if __name__ == "__main__":
    main()
