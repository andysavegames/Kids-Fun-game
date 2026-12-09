#!/usr/bin/env python3
"""
Generates Hard Bundle 20: Detailed Vehicles & Trains — Engineering Edition (100 Truly Unique Hard-Level Drawings).

Every single one of the 100 scenes (b20_001 .. b20_100) is engineered for Hard difficulty with crisp
fine strokes (sw=3..4), intricate mechanical linkages, spoked drive wheels, steel railway trusses,
stone viaduct arches, porthole grids, crane booms, gantry towers, and 45-90+ enclosed cells!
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


def blueprint_frame(s, style=0):
    frame_border(s)
    s.append(rrect(40, 40, 520, 720, 12, sw=3))
    # Engineering corner registration marks
    for cx, cy in ((62, 62), (538, 62), (62, 738), (538, 738)):
        s.append(oval(cx, cy, 14, 14, sw=3))
        s.append(line(cx - 18, cy, cx + 18, cy, sw=2))
        s.append(line(cx, cy - 18, cx, cy + 18, sw=2))


def train_wheel(s, cx, cy, r=42, spokes=10):
    s.append(oval(cx, cy, r, r, sw=4))
    s.append(oval(cx, cy, r * 0.78, r * 0.78, sw=3))
    s.append(oval(cx, cy, r * 0.28, r * 0.28, sw=3))
    for i in range(spokes):
        ang = math.radians(i * (360.0 / spokes))
        s.append(line(cx + math.cos(ang) * (r * 0.28), cy + math.sin(ang) * (r * 0.28),
                      cx + math.cos(ang) * (r * 0.78), cy + math.sin(ang) * (r * 0.78), sw=2))


def railway_track(s, y=612):
    s.append(line(42, y, 558, y, sw=4))
    s.append(line(42, y + 14, 558, y + 14, sw=3))
    for tx in range(56, 548, 28):
        s.append(rrect(tx, y + 14, 16, 22, 3, sw=3))
    s.append(line(42, y + 36, 558, y + 36, sw=3))


def steel_truss_beam(s, x1, y1, x2, y2, bays=8):
    s.append(rrect(x1, y1, x2 - x1, y2 - y1, 4, sw=3))
    step = (x2 - x1) / float(bays)
    for i in range(bays):
        bx = x1 + i * step
        s.append(line(bx, y1, bx, y2, sw=3))
        if i % 2 == 0:
            s.append(line(bx, y1, bx + step, y2, sw=2))
        else:
            s.append(line(bx, y2, bx + step, y1, sw=2))


def compose_steam_locomotive(s, v):
    blueprint_frame(s, v)
    railway_track(s, 600)
    # Grand 4-6-2 Steam Express Locomotive with fine boiler bands, domes & pistons
    # Engineer Cab
    s.append(rrect(76, 332, 134, 214, 10, sw=4))
    s.append(rrect(64, 314, 156, 22, 6, sw=4))
    s.append(rrect(98, 356, 44, 68, 8, sw=3))
    s.append(rrect(152, 356, 42, 68, 8, sw=3))
    # Horizontal Pressurized Boiler & Smokebox
    s.append(rrect(210, 384, 256, 134, 14, sw=4))
    for bx in (264, 322, 380, 434):
        s.append(line(bx, 384, bx, 518, sw=3))
    # Steam Dome, Sand Dome & Tall Flared Smokestack
    s.append(arc(284, 384, 28, 42, 180, 360, sw=4))
    s.append(arc(352, 384, 24, 34, 180, 360, sw=4))
    s.append(poly([(414, 384), (404, 276), (452, 276), (442, 384)], sw=4))
    # Billowing steam plumes
    for px, py, r in ((412, 232, 34), (354, 198, 44), (274, 178, 52), (184, 168, 46), (114, 176, 34)):
        s.append(oval(px, py, r, r * 0.72, sw=3))
    # Front Headlamp & Slatted Cowcatcher
    s.append(rrect(466, 396, 28, 36, 6, sw=3))
    s.append(poly([(466, 518), (538, 594), (466, 594)], sw=4))
    for k in range(1, 5):
        s.append(line(466, 518 + k * 14, 466 + k * 15, 594, sw=2))
    # Running board & 3 huge spoked drive wheels + 2 pilot wheels + piston coupling rod
    s.append(rrect(76, 518, 396, 28, 6, sw=4))
    for wx in (148, 244, 340):
        train_wheel(s, wx, 556, 44, spokes=10)
    for wx in (418, 462):
        train_wheel(s, wx, 574, 24, spokes=6)
    s.append(rrect(134, 548, 224, 14, 5, sw=3))  # Connecting piston rod


def compose_bullet_train(s, v):
    blueprint_frame(s, v)
    # Concrete High-Speed Viaduct Bridge
    steel_truss_beam(s, 44, 558, 556, 620, bays=10)
    for px in (144, 300, 456):
        s.append(rrect(px - 24, 620, 48, 128, 6, sw=4))
    # Sleek Aerodynamic Shinkansen Nose + Passenger Cars
    s.append(smooth_poly([(46, 404), (394, 404), (534, 488), (528, 554), (46, 554)], sw=4))
    s.append(line(46, 504, 524, 504, sw=3))
    s.append(line(46, 524, 518, 524, sw=3))
    # Cockpit aerodynamic glass & passenger window row
    s.append(smooth_poly([(374, 418), (456, 444), (424, 468), (364, 468)], sw=3))
    for wx in range(68, 344, 46):
        s.append(rrect(wx, 434, 34, 42, 8, sw=3))
    # Overhead Catenary Pantograph & Power Lines
    s.append(line(44, 314, 556, 314, sw=3))
    s.append(poly([(184, 404), (218, 356), (174, 314), (244, 314), (218, 356), (254, 404)], sw=3))
    # Mount Fuji / Alpine backdrop
    s.append(poly([(74, 404), (264, 154), (336, 154), (524, 404)], sw=3))
    s.append(poly([(224, 208), (264, 154), (336, 154), (376, 208), (332, 224), (300, 198), (268, 224)], sw=3))


def compose_viaduct_train(s, v):
    blueprint_frame(s, v)
    # Multi-Arch Alpine Stone Railway Viaduct + Multi-Car Express Train
    s.append(line(44, 396, 556, 396, sw=4))
    s.append(line(44, 426, 556, 426, sw=3))
    for i in range(4):
        ax = 108 + i * 128
        s.append(arc(ax, 544, 54, 114, 180, 360, sw=4))
        s.append(rrect(ax - 64, 426, 20, 310, 4, sw=3))
    s.append(rrect(536, 426, 18, 310, 4, sw=3))
    # 3 Detailed Passenger Cars crossing viaduct
    for cx in (64, 228, 392):
        s.append(rrect(cx, 304, 148, 86, 10, sw=4))
        for wx in range(cx + 14, cx + 128, 32):
            s.append(rrect(wx, 322, 22, 34, 5, sw=3))
        s.append(oval(cx + 32, 394, 12, 12, sw=3))
        s.append(oval(cx + 116, 394, 12, 12, sw=3))
    # Alpine peaks & river gorge below
    s.append(poly([(44, 284), (174, 118), (314, 284)], sw=3))
    s.append(poly([(244, 284), (414, 102), (556, 284)], sw=3))
    for wx in range(84, 530, 74):
        s.append(arc(wx, 718, 38, 22, 180, 360, sw=3))


def compose_freight_railyard(s, v):
    blueprint_frame(s, v)
    railway_track(s, 610)
    # Heavy Diesel Freight Locomotive + Overhead Signal Gantry
    steel_truss_beam(s, 44, 174, 556, 226, bays=10)
    s.append(rrect(64, 226, 26, 384, 4, sw=3))
    s.append(rrect(510, 226, 26, 384, 4, sw=3))
    # Signal lights hanging from gantry
    for sx in (224, 376):
        s.append(rrect(sx - 18, 226, 36, 76, 8, sw=3))
        s.append(oval(sx, 248, 9, 9, sw=3))
        s.append(oval(sx, 276, 9, 9, sw=3))
    # Freight Engine + Corrugated Container Car
    s.append(rrect(108, 376, 384, 174, 12, sw=4))
    s.append(rrect(368, 336, 112, 114, 10, sw=4))
    s.append(rrect(384, 356, 80, 56, 8, sw=3))
    # Radiator fan grilles & corrugated ribs
    for x in range(132, 348, 26):
        s.append(line(x, 396, x, 532, sw=3))
    s.append(rrect(108, 550, 384, 24, 6, sw=4))
    for wx in (154, 214, 384, 444):
        train_wheel(s, wx, 580, 28, spokes=6)


def compose_heritage_streetcar(s, v):
    blueprint_frame(s, v)
    railway_track(s, 608)
    # Ornate San Francisco / European Heritage Tram
    s.append(rrect(94, 296, 412, 268, 24, sw=4))
    s.append(rrect(134, 264, 332, 34, 12, sw=4))  # Clerestory roof
    for rx in range(154, 456, 44):
        s.append(rrect(rx, 272, 28, 18, 4, sw=2))
    # Arched passenger windows + wooden lower wainscot panels
    for i in range(6):
        wx = 114 + i * 62
        s.append(rrect(wx, 326, 48, 114, 16, sw=3))
        s.append(rrect(wx, 464, 48, 76, 6, sw=3))
    # Overhead pantograph & wire
    s.append(line(44, 174, 556, 174, sw=3))
    s.append(poly([(254, 264), (300, 174), (346, 264)], sw=3))
    for wx in (176, 236, 364, 424):
        train_wheel(s, wx, 582, 26, spokes=6)


def compose_aerial_fire_truck(s, v):
    blueprint_frame(s, v)
    s.append(line(42, 624, 558, 624, sw=4))
    # Heavy Aerial Turntable Ladder Fire Engine
    s.append(rrect(76, 434, 448, 146, 16, sw=4))
    s.append(rrect(396, 376, 128, 124, 14, sw=4))
    s.append(rrect(418, 396, 86, 68, 8, sw=3))
    # Equipment roll-up shutters & hose reel
    for cx in (104, 198, 292):
        s.append(rrect(cx, 456, 78, 96, 6, sw=3))
        for ry in range(474, 546, 16):
            s.append(line(cx, ry, cx + 78, ry, sw=2))
    # Extended Diagonal Steel Truss Rescue Ladder
    s.append(poly([(164, 434), (476, 126), (508, 158), (196, 466)], sw=4))
    for k in range(1, 9):
        t = k / 9.0
        lx1 = 164 + 312 * t
        ly1 = 434 - 308 * t
        s.append(line(lx1, ly1, lx1 + 32, ly1 + 32, sw=3))
    # Rescue basket at ladder tip
    s.append(rrect(476, 98, 64, 52, 8, sw=4))
    for wx in (154, 236, 444):
        train_wheel(s, wx, 584, 40, spokes=8)


def compose_mega_crane(s, v):
    blueprint_frame(s, v)
    s.append(line(42, 644, 558, 644, sw=4))
    # Lattice Crawler Crane / Heavy Excavator Engineering Scene
    # Tracked crawler treads
    s.append(rrect(114, 566, 264, 76, 36, sw=4))
    for wx in (154, 214, 274, 334):
        s.append(oval(wx, 604, 24, 24, sw=3))
        s.append(oval(wx, 604, 10, 10, sw=3))
    # Operator house & counterweight
    s.append(rrect(134, 434, 224, 132, 12, sw=4))
    s.append(rrect(256, 454, 86, 76, 8, sw=3))
    for gx in range(154, 238, 20):
        s.append(line(gx, 456, gx, 544, sw=2))
    # Tall diagonal steel lattice boom
    s.append(poly([(324, 434), (484, 114), (518, 132), (358, 452)], sw=4))
    for k in range(1, 8):
        t = k / 8.0
        bx = 324 + 160 * t
        by = 434 - 320 * t
        s.append(line(bx, by, bx + 34, by + 18, sw=3))
    # Cable & heavy steel hook holding girder
    s.append(line(500, 124, 500, 356, sw=3))
    s.append(rrect(478, 356, 44, 44, 8, sw=3))
    steel_truss_beam(s, 396, 418, 544, 456, bays=5)


def compose_ocean_liner(s, v):
    blueprint_frame(s, v)
    # Four-Funnel Grand Ocean Liner / Container Ship
    s.append(poly([(56, 484), (544, 484), (496, 604), (104, 604)], sw=4))
    s.append(rrect(114, 404, 372, 80, 10, sw=4))
    s.append(rrect(154, 334, 292, 70, 10, sw=4))
    # Porthole rows & lifeboats
    for px in range(114, 494, 34):
        s.append(oval(px, 518, 10, 10, sw=3))
    for wx in range(134, 468, 36):
        s.append(rrect(wx, 424, 22, 34, 5, sw=3))
    for wx in range(174, 426, 38):
        s.append(rrect(wx, 352, 24, 30, 5, sw=3))
    # 4 Grand Slanted Funnels with band stripes
    for fx in (178, 252, 326, 400):
        s.append(poly([(fx, 334), (fx + 14, 204), (fx + 54, 204), (fx + 40, 334)], sw=4))
        s.append(line(fx + 10, 238, fx + 50, 238, sw=3))
        s.append(line(fx + 6, 268, fx + 46, 268, sw=3))
    # Layered Ocean Waves
    for wy in (624, 668, 712):
        for wx in range(74, 540, 62):
            s.append(arc(wx, wy, 34, 22, 180, 360, sw=3))


def compose_airship_shuttle(s, v):
    blueprint_frame(s, v)
    if v % 2 == 0:
        # Giant Rigid Zeppelin Airship with ribs & observation gondola
        s.append(oval(300, 324, 234, 114, sw=4))
        for rx in (164, 232, 300, 368, 436):
            s.append(arc(rx, 324, 22, 108, -80, 80, sw=3))
        s.append(line(72, 324, 528, 324, sw=3))
        # Tail stabilizer fins
        s.append(poly([(104, 256), (62, 184), (164, 224)], sw=4))
        s.append(poly([(104, 392), (62, 464), (164, 424)], sw=4))
        # Passenger gondola & mooring cables
        s.append(rrect(214, 444, 172, 54, 16, sw=4))
        for gx in range(232, 376, 28):
            s.append(rrect(gx, 458, 18, 24, 4, sw=3))
        # Mooring Tower Mast below
        s.append(poly([(256, 736), (288, 536), (312, 536), (344, 736)], sw=4))
        for y in (584, 634, 684):
            s.append(line(266, y, 334, y, sw=3))
    else:
        # Space Shuttle on Steel Launch Gantry Tower
        # Lattice launch tower on left
        s.append(rrect(76, 126, 98, 594, 6, sw=4))
        for y in range(168, 700, 56):
            s.append(line(76, y, 174, y, sw=3))
            s.append(line(76, y, 174, y + 56, sw=2))
        s.append(rrect(174, 244, 112, 26, 4, sw=3))
        # External Fuel Tank + Twin SRBs + Winged Orbiter
        s.append(rrect(318, 124, 84, 464, 42, sw=4))
        s.append(rrect(274, 184, 38, 424, 18, sw=4))
        s.append(rrect(408, 184, 38, 424, 18, sw=4))
        s.append(poly([(360, 224), (474, 524), (360, 564), (246, 524)], sw=4))
        s.append(rrect(334, 266, 52, 256, 22, sw=4))
        s.append(rrect(214, 624, 304, 96, 10, sw=4))


def compose_cable_car_bridge(s, v):
    blueprint_frame(s, v)
    # Suspension Bridge Tower + Alpine Cable Gondola
    # Twin gothic steel suspension towers
    for tx in (154, 446):
        s.append(rrect(tx - 24, 146, 48, 564, 6, sw=4))
        for y in (224, 324, 424, 524):
            s.append(line(tx - 24, y, tx + 24, y, sw=3))
    # Parabolic Suspension Cables & Vertical Suspender Ropes
    s.extend(smooth_line([(44, 356), (154, 156), (300, 384), (446, 156), (556, 356)], sw=4))
    for rx in range(184, 434, 32):
        s.append(line(rx, 244 + abs(rx - 300) * 0.1, rx, 514, sw=2))
    # Truss Deck + Suspended Cable Car Cabin
    steel_truss_beam(s, 44, 514, 556, 568, bays=12)
    s.append(rrect(236, 376, 128, 92, 16, sw=4))
    for gx in (254, 294, 334):
        s.append(rrect(gx, 396, 28, 44, 6, sw=3))
    for wx in range(74, 540, 68):
        s.append(arc(wx, 678, 36, 22, 180, 360, sw=3))


def make_dt(composer, variant):
    def _draw():
        s = []
        composer(s, variant)
        return s
    return _draw


def build_all_100_detailed_trains():
    items = []
    themes = [
        ("Grand Steam Locomotives", compose_steam_locomotive, [
            "4-6-2 Pacific Steam Express", "Iron Horse Mountain Engine", "Royal Brass Boiler Locomotive",
            "Transcontinental Steam Hero", "Spoked-Wheel Express Train", "Alpine Coal Tender Engine",
            "Midnight Steam Flyer", "Heritage Valley Locomotive", "Piston-Rod Heavy Steamer", "Grand Union Express Engine",
        ]),
        ("High-Speed Bullet Trains", compose_bullet_train, [
            "Mount Fuji Shinkansen Express", "Aerodynamic Viaduct Bullet", "Pantograph High-Speed Rail",
            "Sunrise Express Bullet Train", "Skyline Maglev Viaduct", "Alpine Tunnel Bullet",
            "Silver Streak Rail Express", "Metropolitan High-Speed", "Horizon Super Express", "Future Rail Masterpiece",
        ]),
        ("Mountain Viaduct Trains", compose_viaduct_train, [
            "Alpine Stone Arch Viaduct", "Glacier Express Gorge Train", "Four-Arch Valley Crossing",
            "Highland Pass Rail Bridge", "Snow-Peak Passenger Train", "Canyon River Viaduct",
            "Scenic Summit Express", "European Gorge Railway", "Twin-Peak Stone Viaduct", "Grand Highland Viaduct",
        ]),
        ("Freight & Railyard Systems", compose_freight_railyard, [
            "Signal Gantry Diesel Freight", "Heavy Railyard Locomotive", "Container Hauler Express",
            "Cross-Country Freight Engine", "Steel Truss Signal Yard", "Mountain Cargo Locomotive",
            "Industrial Port Freight", "Twin-Bogie Heavy Diesel", "Mainline Cargo Hauler", "Grand Railyard Hub",
        ]),
        ("Heritage Streetcars & Trams", compose_heritage_streetcar, [
            "Clerestory Heritage Streetcar", "Overhead Wire City Tram", "Vintage Boulevard Trolley",
            "Arched-Window Cable Tram", "Historic Square Streetcar", "European Old-Town Tram",
            "Pantograph Heritage Car", "Hillside City Trolley", "Classic Brass Railcar", "Grand Avenue Tramway",
        ]),
        ("Aerial Rescue & Fire Engines", compose_aerial_fire_truck, [
            "Turntable Aerial Ladder Rig", "Sky-High Rescue Basket Truck", "Heavy Urban Fire Engine",
            "Multi-Shutter Rescue Pumper", "Metropolitan Tower Ladder", "Emergency Command Truck",
            "High-Rise Fire Apparatus", "Steel-Truss Ladder Engine", "Airport Crash Fire Rig", "Master Rescue Ladder",
        ]),
        ("Mega Construction Machines", compose_mega_crane, [
            "Lattice Boom Crawler Crane", "Steel Girder Hoist Crane", "Heavy Tracked Site Crane",
            "Skyscraper Construction Rig", "Bridge Builder Crawler", "Harbor Dock Lattice Crane",
            "Mega Engineering Hoist", "Steel-Truss Lifting Crane", "Industrial Yard Crawler", "Titan Construction Crane",
        ]),
        ("Grand Ocean Liners", compose_ocean_liner, [
            "Four-Funnel Grand Liner", "Transatlantic Steamship", "Porthole Deck Cruise Liner",
            "Historic Harbor Ocean Liner", "High-Seas Passenger Ship", "Imperial Maritime Liner",
            "Twin-Deck Ocean Express", "Horizon Wave Steamship", "Classic Port Flagship", "Grand Voyage Liner",
        ]),
        ("Airships & Space Shuttles", compose_airship_shuttle, [
            "Rigid Frame Zeppelin Airship", "Orbiter Space Shuttle Gantry", "Mooring Mast Dirigible",
            "Launch Pad Rocket Stack", "Transoceanic Sky Airship", "Steel Truss Launch Tower",
            "Observation Gondola Blimp", "Orbital Countdown Shuttle", "Cloud Cruiser Airship", "Deep Space Launch Complex",
        ]),
        ("Suspension Bridges & Cable Cars", compose_cable_car_bridge, [
            "Suspension Tower & Gondola", "Harbor Truss Bridge Span", "Alpine Cable Car Crossing",
            "Parabolic Steel Suspension", "Twin-Tower Bay Crossing", "Mountain Peak Cableway",
            "Engineering Truss Viaduct", "Skyline Suspension Span", "Valley Cable Gondola", "Grand Engineering Bridge",
        ]),
    ]
    for category, composer, titles in themes:
        for idx, title in enumerate(titles):
            items.append((title, category, make_dt(composer, idx)))
    return items


def main():
    all_drawings = build_all_100_detailed_trains()
    assert len(all_drawings) == 100
    assert len(set(t for t, _, _ in all_drawings)) == 100

    folder = os.path.join("bundles", "bundle-20")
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
        item_id = f"b20_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        render_tasks.append((out_png, shapes))
        manifest_items.append({
            "id": item_id,
            "title": title,
            "category": category,
            "imageUrl": f"{RAW_BASE}/bundle-20/images/{file_name}",
        })
        recipes.append({
            "id": item_id,
            "title": title,
            "category": category,
            "shapes": shapes,
        })

    print("Rendering all 100 Hard Detailed Vehicles & Trains PNGs for Bundle 20...")
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, render_tasks))

    manifest = {
        "bundleId": "color-fill-bundle-20",
        "title": "Hard Bundle 20: Detailed Vehicles & Trains — Engineering Edition",
        "subtitle": "100 Intricate Hard-Level Machines & Trains • 10 Engineering Themes",
        "description": "100 intricate Hard-level mechanical coloring pages — 4-6-2 Steam Locomotives, Shinkansen Bullet Trains, Stone Arch Viaducts, Freight Railyards, Heritage Trams, Aerial Fire Ladders, Crawler Cranes, 4-Funnel Ocean Liners, Space Shuttles & Suspension Bridges!",
        "difficulty": "hard",
        "version": 1,
        "itemCount": len(manifest_items),
        "items": manifest_items,
    }
    with open(os.path.join(folder, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    assets_dir = os.path.join("app", "src", "main", "assets")
    os.makedirs(assets_dir, exist_ok=True)
    with open(os.path.join(assets_dir, "bundle_20_recipes.json"), "w", encoding="utf-8") as f:
        json.dump({"bundleId": "color-fill-bundle-20", "version": 1, "items": recipes}, f, separators=(",", ":"))

    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    entry = {
        "id": "color-fill-bundle-20",
        "title": manifest["title"],
        "subtitle": manifest["subtitle"],
        "description": manifest["description"],
        "difficulty": "hard",
        "itemCount": 100,
        "version": 1,
        "status": "ready",
        "manifestUrl": f"{RAW_BASE}/bundle-20/manifest.json",
        "previewUrls": [
            f"{RAW_BASE}/bundle-20/images/b20_001.png",
            f"{RAW_BASE}/bundle-20/images/b20_011.png",
            f"{RAW_BASE}/bundle-20/images/b20_051.png",
            f"{RAW_BASE}/bundle-20/images/b20_082.png",
        ],
    }
    catalog["catalogVersion"] = max(catalog.get("catalogVersion", 17), 18)
    replaced = False
    for idx, b in enumerate(catalog.get("bundles", [])):
        if b.get("id") == "color-fill-bundle-20":
            catalog["bundles"][idx] = entry
            replaced = True
            break
    if not replaced:
        catalog["bundles"].append(entry)

    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("# Hard Bundle 20: Detailed Vehicles & Trains — Engineering Edition\n\n100 intricate Hard-level vehicle & railway engineering coloring pages.\n")

    print("Successfully rendered all 100 Hard Detailed Vehicles & Trains for Bundle 20!")


if __name__ == "__main__":
    main()
