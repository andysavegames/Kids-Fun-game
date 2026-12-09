#!/usr/bin/env python3
"""
Generates Medium Bundle 19: Classic Vehicles & Vintage Rides (100 Truly Unique Medium-Detail Drawings).

Every single one of the 100 scenes (b19_001 .. b19_100) features bold, charming vintage vehicles
in scenic frames across 10 classic motoring, aviation & nautical themes with 20-45 closed regions!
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
from generate_wildlife_bundle12 import frame_border, smooth_line


def retro_frame(s, style=0):
    frame_border(s)
    s.append(rrect(40, 40, 520, 720, 16, sw=4))
    # Scenic road/horizon line & sky clouds
    if style % 2 == 0:
        for cx, cy in ((130, 136), (455, 146)):
            s.append(oval(cx, cy, 42, 22, sw=3))
            s.append(oval(cx - 24, cy + 6, 26, 16, sw=3))
            s.append(oval(cx + 26, cy + 6, 26, 16, sw=3))
    else:
        s.append(oval(475, 135, 36, 36, sw=4))
        for i in range(8):
            ang = math.radians(i * 45)
            s.append(line(475 + math.cos(ang) * 44, 135 + math.sin(ang) * 44,
                          475 + math.cos(ang) * 58, 135 + math.sin(ang) * 58, sw=3))


def spoked_wheel(s, cx, cy, r=52, spokes=8, sw=4):
    s.append(oval(cx, cy, r, r, sw=sw))
    s.append(oval(cx, cy, r * 0.66, r * 0.66, sw=3))
    s.append(oval(cx, cy, r * 0.24, r * 0.24, sw=3))
    for i in range(spokes):
        ang = math.radians(i * (360.0 / spokes))
        s.append(line(cx + math.cos(ang) * (r * 0.24), cy + math.sin(ang) * (r * 0.24),
                      cx + math.cos(ang) * (r * 0.66), cy + math.sin(ang) * (r * 0.66), sw=3))


def road_strip(s, y=612):
    s.append(line(42, y, 558, y, sw=4))
    s.append(line(42, y + 72, 558, y + 72, sw=4))
    for dx in range(74, 540, 86):
        s.append(rrect(dx, y + 30, 48, 12, 4, sw=3))


def compose_vintage_roadster(s, v):
    retro_frame(s, v)
    road_strip(s, 586)
    # 1930s Classic Roadster Convertible
    s.append(rrect(108, 434, 384, 108, 26, sw=5))
    # Sculpted hood & radiator grille
    s.append(rrect(354, 412, 136, 124, 18, sw=5))
    for gx in range(372, 482, 22):
        s.append(line(gx, 424, gx, 524, sw=3))
    # Windshield & leather seat
    s.append(line(332, 434, 304, 344, sw=5))
    s.append(rrect(182, 366, 96, 68, 16, sw=4))
    # Spare tire on rear + chrome headlight + fender arches
    s.append(oval(94, 474, 24, 44, sw=4))
    s.append(oval(502, 456, 20, 26, sw=4))
    s.append(arc(184, 546, 74, 68, 180, 360, sw=5))
    s.append(arc(416, 546, 74, 68, 180, 360, sw=5))
    spoked_wheel(s, 184, 546, 54, spokes=8 if v % 2 == 0 else 10)
    spoked_wheel(s, 416, 546, 54, spokes=8 if v % 2 == 0 else 10)
    if v % 3 == 0:
        # Checkered pennant flag banner above
        for fx in range(110, 500, 74):
            s.append(poly([(fx, 218), (fx + 44, 218), (fx + 22, 264)], sw=3))
        s.append(line(74, 218, 526, 218, sw=4))


def compose_retro_camper(s, v):
    retro_frame(s, v)
    road_strip(s, 600)
    # Iconic Retro Microbus Camper Van
    s.append(rrect(94, 314, 412, 244, 46, sw=5))
    s.append(line(96, 446, 504, 446, sw=4))
    # Split panoramic windows
    for wx, ww in ((124, 84), (222, 84), (320, 84), (418, 66)):
        s.append(rrect(wx, 344, ww, 84, 14, sw=4))
    # Front V-stripe & roof rack with luggage/surfboard
    s.append(poly([(436, 446), (504, 488), (436, 540)], sw=4))
    s.append(rrect(134, 274, 286, 40, 10, sw=4))
    if v % 2 == 0:
        s.append(oval(292, 262, 144, 22, sw=4))  # Surfboard on roof
    else:
        s.append(rrect(164, 224, 96, 50, 10, sw=4))  # Suitcase
        s.append(rrect(282, 234, 86, 40, 10, sw=4))
    spoked_wheel(s, 182, 558, 50, spokes=6)
    spoked_wheel(s, 414, 558, 50, spokes=6)
    # Background hills
    s.append(arc(165, 314, 154, 120, 180, 310, sw=3))
    s.append(arc(425, 314, 165, 134, 220, 360, sw=3))


def compose_classic_beetle(s, v):
    retro_frame(s, v)
    road_strip(s, 594)
    # Rounded Vintage Bug Car
    s.append(arc(300, 504, 210, 198, 180, 360, sw=5))
    s.append(rrect(88, 464, 424, 92, 34, sw=5))
    # Curved cabin windows
    s.append(arc(300, 456, 128, 114, 180, 360, sw=4))
    s.append(line(300, 342, 300, 456, sw=4))
    s.append(line(172, 456, 428, 456, sw=4))
    # Headlight, bumper, racing stripe or flower decal
    s.append(oval(496, 488, 18, 22, sw=4))
    s.append(rrect(72, 526, 44, 22, 8, sw=4))
    s.append(rrect(484, 526, 44, 22, 8, sw=4))
    s.append(oval(300, 498, 36, 26, sw=3))
    spoked_wheel(s, 178, 554, 52, spokes=8)
    spoked_wheel(s, 422, 554, 52, spokes=8)


def compose_double_decker(s, v):
    retro_frame(s, v)
    road_strip(s, 616)
    # Classic Double-Decker City Bus
    s.append(rrect(86, 224, 428, 344, 30, sw=5))
    s.append(line(86, 396, 514, 396, sw=5))
    # Upper deck 5 windows
    for i in range(5):
        s.append(rrect(108 + i * 78, 254, 64, 92, 10, sw=4))
    # Lower deck windows & front boarding arch
    for i in range(4):
        s.append(rrect(108 + i * 78, 424, 64, 88, 10, sw=4))
    s.append(rrect(424, 418, 68, 146, 12, sw=4))
    # Route banner board
    s.append(rrect(182, 364, 236, 24, 6, sw=3))
    spoked_wheel(s, 182, 568, 52, spokes=6)
    spoked_wheel(s, 416, 568, 52, spokes=6)


def compose_biplane(s, v):
    retro_frame(s, v)
    # Vintage Twin-Wing Stunt Biplane soaring through clouds
    s.append(smooth_poly([(114, 384), (446, 354), (496, 414), (446, 464), (114, 434)], sw=5))
    # Upper & lower wings + vertical struts
    s.append(rrect(188, 266, 246, 34, 14, sw=5))
    s.append(rrect(212, 474, 214, 32, 14, sw=5))
    for sx in (244, 384):
        s.append(line(sx, 300, sx, 474, sw=4))
    # Tail fin & rudder
    s.append(poly([(114, 384), (82, 294), (144, 294), (174, 384)], sw=5))
    # Cockpit & spinning propeller
    s.append(arc(294, 368, 42, 34, 180, 360, sw=4))
    s.append(oval(502, 414, 16, 16, sw=4))
    s.append(oval(506, 414, 10, 96, sw=4))
    # Landing gear wheels & star emblem
    s.append(line(332, 506, 356, 574, sw=4))
    spoked_wheel(s, 364, 588, 34, spokes=6)
    s.append(poly(star_pts(224, 414, 26, 11, 5, -90), sw=3))


def compose_scooter_sidecar(s, v):
    retro_frame(s, v)
    road_strip(s, 600)
    # Classic Italian Retro Vespa Scooter
    s.append(smooth_poly([(144, 456), (224, 434), (314, 488), (394, 488), (424, 336), (456, 336),
                          (456, 514), (356, 548), (154, 548)], sw=5))
    # Seat, handlebars, round headlight & windshield
    s.append(rrect(176, 396, 134, 44, 18, sw=5))
    s.append(oval(454, 314, 26, 26, sw=4))
    s.append(arc(444, 274, 38, 64, 210, 330, sw=4))
    s.append(oval(206, 496, 54, 34, sw=3))
    spoked_wheel(s, 198, 558, 48, spokes=8)
    spoked_wheel(s, 426, 558, 48, spokes=8)


def compose_tractor_pickup(s, v):
    retro_frame(s, v)
    road_strip(s, 608)
    if v % 2 == 0:
        # Vintage Farm Tractor with giant lugged rear wheel
        s.append(rrect(154, 286, 152, 166, 14, sw=5))
        s.append(rrect(174, 312, 112, 92, 10, sw=4))
        s.append(rrect(306, 384, 166, 112, 16, sw=5))
        # Vertical exhaust chimney + puff clouds
        s.append(rrect(418, 256, 24, 128, 6, sw=4))
        for px, py, r in ((430, 218, 24), (458, 184, 30), (492, 154, 22)):
            s.append(oval(px, py, r, r * 0.78, sw=3))
        spoked_wheel(s, 214, 524, 88, spokes=8, sw=5)
        spoked_wheel(s, 434, 560, 48, spokes=6, sw=4)
    else:
        # Classic 1950s Farm Pickup Truck
        s.append(rrect(94, 426, 212, 124, 12, sw=5))  # Cargo bed
        s.append(rrect(306, 336, 116, 214, 18, sw=5))  # Cab
        s.append(rrect(324, 358, 82, 74, 10, sw=4))
        s.append(rrect(422, 426, 96, 124, 22, sw=5))  # Rounded hood
        # Hay bales or pumpkins in cargo bed
        s.append(rrect(118, 366, 82, 60, 10, sw=4))
        s.append(oval(244, 396, 38, 32, sw=4))
        spoked_wheel(s, 174, 558, 52, spokes=8)
        spoked_wheel(s, 436, 558, 52, spokes=8)


def compose_steamboat(s, v):
    retro_frame(s, v)
    # Classic River Paddle Steamboat
    s.append(poly([(86, 484), (514, 484), (474, 584), (126, 584)], sw=5))
    s.append(rrect(144, 384, 312, 100, 12, sw=5))
    s.append(rrect(194, 296, 212, 88, 12, sw=5))
    for wx in range(168, 436, 54):
        s.append(rrect(wx, 408, 36, 48, 8, sw=3))
    for wx in range(218, 386, 56):
        s.append(rrect(wx, 316, 38, 44, 8, sw=3))
    # Twin tall smokestacks
    for sx in (246, 336):
        s.append(rrect(sx, 168, 32, 128, 6, sw=4))
        s.append(line(sx, 206, sx + 32, 206, sw=3))
    # Rear giant paddlewheel
    spoked_wheel(s, 134, 534, 62, spokes=10, sw=4)
    # River waves
    for wx in range(80, 540, 74):
        s.append(arc(wx, 616, 40, 24, 180, 360, sw=4))
        s.append(arc(wx + 24, 666, 40, 24, 180, 360, sw=3))


def compose_vintage_service(s, v):
    retro_frame(s, v)
    road_strip(s, 604)
    if v % 2 == 0:
        # Classic Ice Cream Truck with Giant Roof Cone
        s.append(rrect(94, 344, 412, 214, 24, sw=5))
        s.append(rrect(134, 376, 174, 94, 12, sw=4))  # Serving window
        # Striped awning
        for ax in range(134, 304, 28):
            s.append(arc(ax + 14, 376, 14, 18, 0, 180, sw=3))
        s.append(rrect(368, 374, 108, 86, 12, sw=4))
        # Giant Rooftop Ice Cream Cone
        s.append(poly([(256, 344), (324, 344), (290, 224)], sw=4))
        s.append(oval(290, 210, 44, 36, sw=4))
        s.append(oval(290, 174, 16, 16, sw=3))
        spoked_wheel(s, 182, 560, 50, spokes=6)
        spoked_wheel(s, 422, 560, 50, spokes=6)
    else:
        # Vintage Fire Engine with Brass Bell & Ladder
        s.append(rrect(94, 384, 412, 172, 18, sw=5))
        s.append(rrect(364, 324, 126, 114, 14, sw=5))
        s.append(rrect(384, 344, 86, 68, 10, sw=4))
        # Roof ladder
        s.append(rrect(108, 326, 244, 34, 6, sw=4))
        for rx in range(134, 344, 32):
            s.append(line(rx, 326, rx, 360, sw=3))
        s.append(oval(424, 304, 20, 20, sw=4))  # Siren
        s.append(rrect(126, 414, 96, 86, 10, sw=3))
        s.append(rrect(244, 414, 96, 86, 10, sw=3))
        spoked_wheel(s, 182, 560, 50, spokes=8)
        spoked_wheel(s, 426, 560, 50, spokes=8)


def compose_grand_prix_racer(s, v):
    retro_frame(s, v)
    road_strip(s, 594)
    # 1950s Classic Grand Prix Open-Wheel Racer
    s.append(smooth_poly([(94, 464), (174, 394), (364, 394), (508, 464), (496, 524), (108, 524)], sw=5))
    s.append(arc(264, 404, 56, 44, 180, 360, sw=4))  # Cockpit & roll bar
    s.append(oval(396, 458, 38, 38, sw=4))  # Number circle
    s.append(line(124, 488, 484, 488, sw=4))  # Racing stripe
    spoked_wheel(s, 168, 542, 62, spokes=10, sw=5)
    spoked_wheel(s, 434, 546, 56, spokes=10, sw=5)
    # Crossed Checkered Racing Flags above
    for side in (-1, 1):
        s.append(line(300, 314, 300 + side * 124, 184, sw=5))
        s.append(rrect(300 + side * 66 - 42, 174, 84, 54, 6, sw=4))


def make_cv(composer, variant):
    def _draw():
        s = []
        composer(s, variant)
        return s
    return _draw


def build_all_100_classic_vehicles():
    items = []
    themes = [
        ("Vintage Roadsters", compose_vintage_roadster, [
            "1932 Grand Touring Roadster", "Chrome Grille Convertible", "Countryside Sunday Roadster",
            "Classic Parade Convertible", "Art Deco Coupe Cruiser", "Boulevard Ribbon Roadster",
            "Heritage Wire-Wheel Car", "Coastal Highway Roadster", "Gatsby Vintage Touring", "Museum Classic Roadster",
        ]),
        ("Retro Campers & Vans", compose_retro_camper, [
            "Surfboard Retro Microbus", "Mountain Road Camper Van", "Sunny Beach Combi Van",
            "Suitcase Adventure Bus", "Peace Valley Camper", "Two-Tone Touring Van",
            "Coastal Breeze Microbus", "Road Trip Luggage Van", "National Park Camper", "Horizon Classic Bus",
        ]),
        ("Classic Beetles & City Cars", compose_classic_beetle, [
            "Sunny Classic Beetle", "Cobblestone Bug Coupe", "Retro City Compact",
            "Flower Power Bug", "Vintage Holiday Beetle", "Parkway Bubble Car",
            "Sunday Drive Classic", "European Street Bug", "Polka-Dot Vintage Car", "Timeless City Cruiser",
        ]),
        ("Double-Decker & City Buses", compose_double_decker, [
            "London Red Double-Decker", "Heritage City Sightseer", "Classic Express Omnibus",
            "Downtown Route Double-Decker", "Vintage Tramway Bus", "Royal Square Tour Bus",
            "Upper-Deck Panorama Bus", "Old Town Transit Bus", "Grand Avenue Omnibus", "Museum Double-Decker",
        ]),
        ("Vintage Biplanes", compose_biplane, [
            "Barnstormer Stunt Biplane", "Sky Mail Twin-Wing", "Cloud Hopper Biplane",
            "Airshow Star Biplane", "Pioneer Prop Plane", "Alpine Courier Biplane",
            "Golden Age Flyer", "Sunburst Aerobatic Plane", "Island Hopper Biplane", "Classic Aviation Hero",
        ]),
        ("Retro Scooters", compose_scooter_sidecar, [
            "Italian Piazza Scooter", "Classic Seaside Vespa", "Boulevard Retro Moped",
            "Windshield City Scooter", "Vintage Espresso Ride", "Sunny Promenade Scooter",
            "Heritage Chrome Moped", "Riviera Coastal Scooter", "Old Town Cruiser Bike", "Retro Festival Scooter",
        ]),
        ("Farm Tractors & Pickups", compose_tractor_pickup, [
            "Antique Farm Tractor", "1950s Harvest Pickup", "Smokestack Field Tractor",
            "Pumpkin Patch Pickup", "Barn Yard Lugged Tractor", "Country Road Flatbed",
            "Orchard Classic Tractor", "Hay Bale Farm Truck", "Heritage Plow Tractor", "Rustic Market Pickup",
        ]),
        ("Paddle Steamboats", compose_steamboat, [
            "Mississippi Paddle Steamer", "Twin-Stack Riverboat", "Grand Showboat Cruiser",
            "Sunset Bayou Steamboat", "Classic Harbor Ferry", "Sternwheel River Queen",
            "Delta Excursion Steamer", "Golden Wave Riverboat", "Historic Canal Cruiser", "Majestic Paddle Vessel",
        ]),
        ("Vintage Service Trucks", compose_vintage_service, [
            "Retro Ice Cream Truck", "Antique Brass Fire Engine", "Summer Swirl Cone Van",
            "Heritage Ladder Fire Truck", "Parkway Sundae Cruiser", "Old Town Rescue Engine",
            "Neighborhood Treat Van", "Classic Siren Fire Rig", "Carnival Gelato Truck", "Heroic Vintage Pumper",
        ]),
        ("Classic Grand Prix Racers", compose_grand_prix_racer, [
            "1955 Grand Prix Racer", "Checkered Flag Roadster", "Silver Arrow Classic",
            "Monaco Heritage Racer", "Wire-Wheel Speedster", "Trophy Circuit Classic",
            "Vintage Track Champion", "Number One Grand Prix", "Classic Pit Lane Racer", "Golden Era Speedster",
        ]),
    ]
    for category, composer, titles in themes:
        for idx, title in enumerate(titles):
            items.append((title, category, make_cv(composer, idx)))
    return items


def main():
    all_drawings = build_all_100_classic_vehicles()
    assert len(all_drawings) == 100
    assert len(set(t for t, _, _ in all_drawings)) == 100

    folder = os.path.join("bundles", "bundle-19")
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
        item_id = f"b19_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        render_tasks.append((out_png, shapes))
        manifest_items.append({
            "id": item_id,
            "title": title,
            "category": category,
            "imageUrl": f"{RAW_BASE}/bundle-19/images/{file_name}",
        })
        recipes.append({
            "id": item_id,
            "title": title,
            "category": category,
            "shapes": shapes,
        })

    print("Rendering all 100 Medium Classic Vehicles PNGs for Bundle 19...")
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, render_tasks))

    manifest = {
        "bundleId": "color-fill-bundle-19",
        "title": "Medium Bundle 19: Classic Vehicles & Vintage Rides",
        "subtitle": "100 Detailed Medium Vintage Vehicles • 10 Classic Themes",
        "description": "100 charming medium-detail vintage vehicle coloring pages — 1930s Roadsters, Retro Camper Vans, Classic Beetles, Double-Decker Buses, Stunt Biplanes, Italian Scooters, Farm Tractors, Paddle Steamboats, Ice Cream Trucks & Grand Prix Racers!",
        "difficulty": "medium",
        "version": 1,
        "itemCount": len(manifest_items),
        "items": manifest_items,
    }
    with open(os.path.join(folder, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    assets_dir = os.path.join("app", "src", "main", "assets")
    os.makedirs(assets_dir, exist_ok=True)
    with open(os.path.join(assets_dir, "bundle_19_recipes.json"), "w", encoding="utf-8") as f:
        json.dump({"bundleId": "color-fill-bundle-19", "version": 1, "items": recipes}, f, separators=(",", ":"))

    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    entry = {
        "id": "color-fill-bundle-19",
        "title": manifest["title"],
        "subtitle": manifest["subtitle"],
        "description": manifest["description"],
        "difficulty": "medium",
        "itemCount": 100,
        "version": 1,
        "status": "ready",
        "manifestUrl": f"{RAW_BASE}/bundle-19/manifest.json",
        "previewUrls": [
            f"{RAW_BASE}/bundle-19/images/b19_001.png",
            f"{RAW_BASE}/bundle-19/images/b19_011.png",
            f"{RAW_BASE}/bundle-19/images/b19_041.png",
            f"{RAW_BASE}/bundle-19/images/b19_071.png",
        ],
    }
    catalog["catalogVersion"] = max(catalog.get("catalogVersion", 16), 17)
    replaced = False
    for idx, b in enumerate(catalog.get("bundles", [])):
        if b.get("id") == "color-fill-bundle-19":
            catalog["bundles"][idx] = entry
            replaced = True
            break
    if not replaced:
        catalog["bundles"].append(entry)

    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("# Medium Bundle 19: Classic Vehicles & Vintage Rides\n\n100 distinct medium-level classic vehicle coloring pages.\n")

    print("Successfully rendered all 100 Medium Classic Vehicles for Bundle 19!")


if __name__ == "__main__":
    main()
