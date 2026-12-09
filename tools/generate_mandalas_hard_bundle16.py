#!/usr/bin/env python3
"""
Generates Hard Bundle 16: Intricate Mandalas 2 — Master Collection (100 Truly Unique Hard-Level Drawings).

Every single one of the 100 drawings (b16_001 .. b16_100) is engineered specifically for Hard difficulty:
crisp finer linework (sw=3..4), 4 to 6 nested concentric rings, 12/16/20/24-fold symmetry, stained-glass
rose windows, sacred lotus tiers, celestial astrolabes, Celtic star knots, paisley lace, Moroccan zellige
octagrams, and kaleidoscope crystal wheels with 45-95+ enclosed flood-fill cells!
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
from generate_wildlife_bundle12 import frame_border, crescent_moon


CX, CY = 300.0, 400.0


def hard_frame(s, style=0):
    frame_border(s)
    s.append(rrect(40, 40, 520, 720, 14, sw=3))
    # Corner mandala quarter-rosettes for rich Hard-level page composition
    m = style % 4
    if m == 0:
        for cx, cy in ((66, 66), (534, 66), (66, 734), (534, 734)):
            s.append(poly(star_pts(cx, cy, 24, 11, 8, 0), sw=3))
            s.append(oval(cx, cy, 8, 8, sw=3))
    elif m == 1:
        for cx, cy in ((66, 66), (534, 66), (66, 734), (534, 734)):
            s.append(oval(cx, cy, 22, 22, sw=3))
            s.append(poly(reg_poly(cx, cy, 20, 6, 0), sw=3))
    elif m == 2:
        # Top & bottom ornate filigree crests
        for ty in (84, 716):
            for dx in (-180, -90, 0, 90, 180):
                s.append(poly(reg_poly(CX + dx, ty, 18, 4, 0), sw=3))
                s.append(oval(CX + dx, ty, 7, 7, sw=3))
    else:
        for cx, cy in ((72, 72), (528, 72), (72, 728), (528, 728)):
            s.append(poly(reg_poly(cx, cy, 26, 8, 22.5), sw=3))
            s.append(oval(cx, cy, 13, 13, sw=3))


def petal_ring(s, n, r_mid, rx, ry, rot_offset=0.0, sw=3):
    for i in range(n):
        deg = i * (360.0 / n) + rot_offset
        rad = math.radians(deg)
        px = CX + math.cos(rad) * r_mid
        py = CY + math.sin(rad) * r_mid
        s.append(rot_oval(px, py, rx, ry, deg, sw=sw))


def diamond_ring(s, n, r_inner, r_outer, half_span_deg, rot_offset=0.0, sw=3):
    for i in range(n):
        deg = i * (360.0 / n) + rot_offset
        a0 = math.radians(deg)
        al = math.radians(deg - half_span_deg)
        ar = math.radians(deg + half_span_deg)
        rm = (r_inner + r_outer) * 0.5
        s.append(poly([
            (CX + math.cos(a0) * r_inner, CY + math.sin(a0) * r_inner),
            (CX + math.cos(al) * rm, CY + math.sin(al) * rm),
            (CX + math.cos(a0) * r_outer, CY + math.sin(a0) * r_outer),
            (CX + math.cos(ar) * rm, CY + math.sin(ar) * rm),
        ], sw=sw))


def bead_ring(s, n, radius, bead_r=10, rot_offset=0.0, sw=3):
    for i in range(n):
        rad = math.radians(i * (360.0 / n) + rot_offset)
        s.append(oval(CX + math.cos(rad) * radius, CY + math.sin(rad) * radius, bead_r, bead_r, sw=sw))


def spoke_ring(s, n, r_in, r_out, rot_offset=0.0, sw=3):
    for i in range(n):
        rad = math.radians(i * (360.0 / n) + rot_offset)
        s.append(line(CX + math.cos(rad) * r_in, CY + math.sin(rad) * r_in,
                      CX + math.cos(rad) * r_out, CY + math.sin(rad) * r_out, sw=sw))


def scallop_crown(s, n, radius, arch_r, rot_offset=0.0, sw=3):
    for i in range(n):
        deg = i * (360.0 / n) + rot_offset
        rad = math.radians(deg)
        px = CX + math.cos(rad) * radius
        py = CY + math.sin(rad) * radius
        s.append(oval(px, py, arch_r, arch_r, sw=sw))


def compose_rose_window(s, v):
    hard_frame(s, v)
    n = [12, 16, 12, 16, 20, 12, 16, 20, 16, 24][v]
    s.append(oval(CX, CY, 242, 242, sw=4))
    s.append(oval(CX, CY, 224, 224, sw=3))
    s.append(oval(CX, CY, 164, 164, sw=4))
    s.append(oval(CX, CY, 102, 102, sw=3))
    s.append(oval(CX, CY, 44, 44, sw=4))
    # Gothic lancet spoke mullions
    spoke_ring(s, n, 44, 224, sw=3)
    # Trefoil rosettes in outer ring
    bead_ring(s, n, 194, bead_r=18 if n <= 16 else 13, rot_offset=180.0 / n, sw=3)
    bead_ring(s, n, 194, bead_r=8 if n <= 16 else 6, rot_offset=180.0 / n, sw=3)
    # Middle pointed arches
    diamond_ring(s, n, 102, 164, half_span_deg=150.0 / n, rot_offset=180.0 / n, sw=3)
    # Inner stained-glass petals
    petal_ring(s, n // 2, 72, 28, 12, rot_offset=(v * 7.5), sw=3)
    s.append(poly(star_pts(CX, CY, 42, 20, 8 if v % 2 == 0 else 12, 0), sw=3))
    if v >= 5:
        s.append(poly(reg_poly(CX, CY, 242, n, 0), sw=3))


def compose_sacred_lotus(s, v):
    hard_frame(s, v)
    n = [12, 16, 10, 14, 18, 12, 16, 20, 14, 16][v]
    s.append(oval(CX, CY, 238, 238, sw=4))
    # 4 nested alternating lotus petal layers
    diamond_ring(s, n, 162, 236, half_span_deg=170.0 / n, rot_offset=0, sw=3)
    diamond_ring(s, n, 152, 218, half_span_deg=140.0 / n, rot_offset=180.0 / n, sw=3)
    s.append(oval(CX, CY, 158, 158, sw=4))
    petal_ring(s, n, 126, 36, 15, rot_offset=0, sw=3)
    bead_ring(s, n, 148, bead_r=9, rot_offset=180.0 / n, sw=3)
    s.append(oval(CX, CY, 92, 92, sw=3))
    petal_ring(s, n, 66, 26, 11, rot_offset=180.0 / n, sw=3)
    s.append(oval(CX, CY, 38, 38, sw=4))
    s.append(poly(star_pts(CX, CY, 34, 14, n // 2, 0), sw=3))
    s.append(oval(CX, CY, 12, 12, sw=3))


def compose_astrolabe(s, v):
    hard_frame(s, v)
    n = [12, 16, 24, 12, 16, 20, 12, 16, 24, 18][v]
    s.append(oval(CX, CY, 240, 240, sw=4))
    s.append(oval(CX, CY, 208, 208, sw=3))
    s.append(oval(CX, CY, 144, 144, sw=4))
    s.append(oval(CX, CY, 86, 86, sw=3))
    # Zodiac divisions
    spoke_ring(s, n, 144, 240, sw=3)
    # Starburst compass rays
    s.append(poly(star_pts(CX, CY, 206, 98, 8 if v % 2 == 0 else 12, v * 15), sw=4))
    s.append(poly(star_pts(CX, CY, 144, 62, 8 if v % 2 == 0 else 12, v * 15 + 22.5), sw=3))
    # Orbital planets & stars on outer ring
    for i in range(8):
        ang = math.radians(i * 45 + 22.5)
        px = CX + math.cos(ang) * 176
        py = CY + math.sin(ang) * 176
        if i % 2 == 0:
            s.append(poly(star_pts(px, py, 16, 7, 5, -90), sw=3))
        else:
            s.append(oval(px, py, 13, 13, sw=3))
            s.append(oval(px, py, 6, 6, sw=3))
    # Center sun or crescent
    if v % 3 == 0:
        s.append(crescent_moon(CX, CY, 44))
    else:
        s.append(oval(CX, CY, 42, 42, sw=4))
        s.append(poly(star_pts(CX, CY, 38, 16, 12, 0), sw=3))


def compose_celtic_knots(s, v):
    hard_frame(s, v)
    sides = [6, 8, 9, 10, 12, 8, 12, 10, 8, 12][v]
    s.append(oval(CX, CY, 240, 240, sw=4))
    # Overlapping rotated regular polygons create dense geometric stained-glass cells
    for step in range(3):
        ang = step * (360.0 / (sides * 3))
        s.append(poly(reg_poly(CX, CY, 232, sides, ang), sw=3))
        s.append(poly(reg_poly(CX, CY, 168, sides, ang + 15), sw=3))
    s.append(oval(CX, CY, 132, 132, sw=4))
    for step in range(2):
        s.append(poly(reg_poly(CX, CY, 126, sides, step * (180.0 / sides)), sw=3))
    s.append(oval(CX, CY, 72, 72, sw=4))
    s.append(poly(star_pts(CX, CY, 70, 30, sides, 0), sw=3))
    bead_ring(s, sides * 2, 212, bead_r=8, sw=3)
    s.append(oval(CX, CY, 22, 22, sw=3))


def compose_paisley_mehndi(s, v):
    hard_frame(s, v)
    n = [8, 10, 12, 8, 12, 10, 14, 12, 10, 16][v]
    s.append(oval(CX, CY, 236, 236, sw=4))
    # Outer lace scallops
    scallop_crown(s, n * 2, 218, 22 if n <= 10 else 16, sw=3)
    s.append(oval(CX, CY, 194, 194, sw=3))
    # Swirling paisley teardrops
    for i in range(n):
        deg = i * (360.0 / n)
        rad = math.radians(deg)
        px = CX + math.cos(rad) * 140
        py = CY + math.sin(rad) * 140
        s.append(rot_oval(px, py, 46, 26, deg + 24, sw=4))
        s.append(rot_oval(px, py, 28, 14, deg + 24, sw=3))
        s.append(oval(CX + math.cos(rad) * 165, CY + math.sin(rad) * 165, 9, 9, sw=3))
    s.append(oval(CX, CY, 94, 94, sw=4))
    petal_ring(s, n, 64, 28, 12, rot_offset=180.0 / n, sw=3)
    s.append(oval(CX, CY, 34, 34, sw=4))
    bead_ring(s, n, 180, bead_r=7, rot_offset=180.0 / n, sw=3)


def compose_zellige_stars(s, v):
    hard_frame(s, v)
    n = [8, 12, 16, 8, 12, 16, 10, 12, 16, 12][v]
    s.append(rrect(62, 162, 476, 476, 18, sw=4))
    s.append(poly(star_pts(CX, CY, 234, 162, n, 0), sw=4))
    s.append(poly(star_pts(CX, CY, 218, 134, n, 180.0 / n), sw=3))
    s.append(poly(reg_poly(CX, CY, 152, n, 0), sw=4))
    s.append(poly(star_pts(CX, CY, 148, 86, n, 0), sw=3))
    s.append(poly(star_pts(CX, CY, 104, 52, n, 180.0 / n), sw=3))
    s.append(oval(CX, CY, 56, 56, sw=4))
    s.append(poly(star_pts(CX, CY, 52, 22, n // 2 if n >= 12 else n, 0), sw=3))
    # Corner tile inlays inside square frame
    for cx, cy in ((116, 216), (484, 216), (116, 584), (484, 584)):
        s.append(poly(star_pts(cx, cy, 42, 18, 8, 0), sw=3))
        s.append(oval(cx, cy, 14, 14, sw=3))


def compose_botanical_lace(s, v):
    hard_frame(s, v)
    n = [10, 12, 14, 16, 12, 14, 16, 12, 18, 16][v]
    s.append(oval(CX, CY, 238, 238, sw=4))
    s.append(oval(CX, CY, 186, 186, sw=3))
    # Radial botanical leaves with center veins
    for i in range(n):
        deg = i * (360.0 / n)
        rad = math.radians(deg)
        lx = CX + math.cos(rad) * 142
        ly = CY + math.sin(rad) * 142
        s.append(rot_oval(lx, ly, 46, 18, deg, sw=4))
        s.append(line(CX + math.cos(rad) * 98, CY + math.sin(rad) * 98,
                      CX + math.cos(rad) * 184, CY + math.sin(rad) * 184, sw=3))
        # Outer twin leaflets
        for side in (-1, 1):
            a2 = deg + side * (120.0 / n)
            r2 = math.radians(a2)
            s.append(rot_oval(CX + math.cos(r2) * 212, CY + math.sin(r2) * 212, 22, 10, a2 + side * 30, sw=3))
    s.append(oval(CX, CY, 96, 96, sw=4))
    petal_ring(s, n, 66, 28, 12, rot_offset=180.0 / n, sw=3)
    bead_ring(s, n, 212, bead_r=10, sw=3)
    s.append(oval(CX, CY, 34, 34, sw=4))
    s.append(oval(CX, CY, 14, 14, sw=3))


def compose_butterfly_feather(s, v):
    hard_frame(s, v)
    n = [6, 8, 10, 12, 8, 10, 12, 8, 12, 10][v]
    s.append(oval(CX, CY, 238, 238, sw=4))
    for i in range(n):
        deg = i * (360.0 / n)
        rad = math.radians(deg)
        # Peacock eye-feather or butterfly wing motif around ring
        fx = CX + math.cos(rad) * 172
        fy = CY + math.sin(rad) * 172
        s.append(rot_oval(fx, fy, 62, 34 if n <= 8 else 24, deg, sw=4))
        s.append(rot_oval(fx, fy, 36, 18 if n <= 8 else 13, deg, sw=3))
        s.append(oval(CX + math.cos(rad) * 188, CY + math.sin(rad) * 188, 11, 11, sw=3))
        # Inner heart winglet
        a_mid = deg + 180.0 / n
        r_mid = math.radians(a_mid)
        s.append(rot_oval(CX + math.cos(r_mid) * 116, CY + math.sin(r_mid) * 116, 34, 18, a_mid, sw=3))
    s.append(oval(CX, CY, 88, 88, sw=4))
    diamond_ring(s, n * 2, 34, 88, half_span_deg=140.0 / (n * 2), sw=3)
    s.append(oval(CX, CY, 34, 34, sw=4))
    s.append(poly(star_pts(CX, CY, 30, 12, n, 0), sw=3))


def compose_ocean_wave_wheel(s, v):
    hard_frame(s, v)
    n = [12, 16, 12, 16, 20, 12, 16, 18, 16, 24][v]
    s.append(oval(CX, CY, 240, 240, sw=4))
    # Swirling nautilus wave arcs
    for i in range(n):
        deg = i * (360.0 / n)
        rad = math.radians(deg)
        rad2 = math.radians(deg + 360.0 / n)
        p1 = (CX + math.cos(rad) * 86, CY + math.sin(rad) * 86)
        p2 = (CX + math.cos(rad + 0.28) * 158, CY + math.sin(rad + 0.28) * 158)
        p3 = (CX + math.cos(rad2) * 224, CY + math.sin(rad2) * 224)
        s.append(poly([p1, p2, p3, (CX + math.cos(rad2) * 154, CY + math.sin(rad2) * 154)], sw=3))
    s.append(oval(CX, CY, 162, 162, sw=3))
    bead_ring(s, n, 198, bead_r=11 if n <= 16 else 8, sw=3)
    s.append(oval(CX, CY, 88, 88, sw=4))
    s.append(poly(star_pts(CX, CY, 86, 36, 5 if v % 2 == 0 else 8, -90), sw=4))
    s.append(poly(star_pts(CX, CY, 52, 22, 5 if v % 2 == 0 else 8, -90), sw=3))
    s.append(oval(CX, CY, 18, 18, sw=3))


def compose_kaleidoscope_grand(s, v):
    hard_frame(s, v)
    n = [16, 20, 24, 16, 20, 24, 18, 20, 24, 24][v]
    s.append(oval(CX, CY, 242, 242, sw=4))
    s.append(oval(CX, CY, 206, 206, sw=3))
    s.append(oval(CX, CY, 152, 152, sw=4))
    s.append(oval(CX, CY, 96, 96, sw=3))
    s.append(oval(CX, CY, 44, 44, sw=4))
    # 4 nested prismatic crystal diamond bands
    diamond_ring(s, n, 206, 242, half_span_deg=165.0 / n, rot_offset=0, sw=3)
    diamond_ring(s, n, 152, 206, half_span_deg=165.0 / n, rot_offset=180.0 / n, sw=3)
    diamond_ring(s, n // 2, 96, 152, half_span_deg=320.0 / n, rot_offset=0, sw=3)
    petal_ring(s, n // 2, 70, 25, 11, rot_offset=360.0 / n, sw=3)
    bead_ring(s, n // 2, 124, bead_r=9, rot_offset=360.0 / n, sw=3)
    s.append(poly(star_pts(CX, CY, 42, 18, n // 2, 0), sw=3))
    s.append(oval(CX, CY, 14, 14, sw=3))


def make_mandala(composer, variant):
    def _draw():
        s = []
        composer(s, variant)
        return s
    return _draw


def build_all_100_hard_mandalas():
    items = []
    themes = [
        ("Cathedral Rose Windows", compose_rose_window, [
            "Notre Dame Rose Window", "Gothic Lancet Rosette", "Trefoil Stained Glass",
            "Cathedral Sun Wheel", "Master Tracery Window", "Twelve-Arch Sanctuary",
            "Spires & Mullion Rose", "Grand Choir Rose Window", "Imperial Prism Window", "24-Ray Cathedral Crown",
        ]),
        ("Sacred Lotus Medallions", compose_sacred_lotus, [
            "Four-Tier Sacred Lotus", "Sixteen-Petal Temple Lotus", "Golden Heart Lotus",
            "Dewdrop Lotus Crown", "Monastery Blossom Wheel", "Imperial Lotus Bloom",
            "Layered Zen Lotus", "Twenty-Petal Lotus Star", "Sanctuary Jewel Lotus", "Grand Nirvana Lotus",
        ]),
        ("Celestial Astrolabes", compose_astrolabe, [
            "Zodiac Brass Astrolabe", "Equinox Star Compass", "Solar Eclipse Dial",
            "Lunar Crescent Astrolabe", "Navigator Sky Wheel", "Orbital Planetarium",
            "Solstice Sunburst Dial", "Constellation Medallion", "24-Hour Celestial Clock", "Astronomer Grand Wheel",
        ]),
        ("Celtic & Geometric Knots", compose_celtic_knots, [
            "Hexagonal Interlace Knot", "Octagram Weaver Mandala", "Nine-Fold Sacred Lattice",
            "Decagon Prism Web", "Dodecagon Grand Knot", "Celtic Shield Interlace",
            "Twelve-Point Star Lattice", "Geometric Tapestry Wheel", "Double Octagon Knot", "Master Polygon Mandala",
        ]),
        ("Royal Paisley & Mehndi", compose_paisley_mehndi, [
            "Bridal Mehndi Wheel", "Swirling Paisley Crown", "Twelve-Drop Filigree",
            "Scalloped Lace Medallion", "Jaipur Courtyard Mehndi", "Royal Teardrop Mandala",
            "Fourteen-Petal Filigree", "Henna Blossom Halo", "Palace Lace Paisley", "Grand Mehndi Rosette",
        ]),
        ("Moroccan Zellige Stars", compose_zellige_stars, [
            "Eight-Point Zellige Tile", "Twelve-Point Moorish Star", "Sixteen-Ray Atlas Mosaic",
            "Courtyard Octagram Tile", "Fez Palace Star Wheel", "Marrakech Grand Zellige",
            "Ten-Fold Geometric Tile", "Alhambra Jewel Mosaic", "Royal Cedarwood Star", "Master Zellige Frame",
        ]),
        ("Botanical Lace Wreaths", compose_botanical_lace, [
            "Fern Frond Halo Mandala", "Laurel Leaf Lace Wheel", "Garden Berry Medallion",
            "Sixteen-Leaf Herbarium", "Pressed Botanical Crown", "Woodland Leaf Filigree",
            "Meadow Wreath Mandala", "Vine & Blossom Wheel", "Eighteen-Frond Rosette", "Grand Greenhouse Mandala",
        ]),
        ("Butterfly & Feather Mandalas", compose_butterfly_feather, [
            "Peacock Plume Wheel", "Eight-Wing Butterfly Ring", "Monarch Symmetry Crown",
            "Twelve-Feather Halo", "Royal Plume Medallion", "Ten-Wing Meadow Mandala",
            "Emerald Eye-Feather Wheel", "Garden Wing Rosette", "Grand Peacock Kaleidoscope", "Swallowtail Symmetry",
        ]),
        ("Ocean Shell & Wave Wheels", compose_ocean_wave_wheel, [
            "Nautilus Swirl Mandala", "Sixteen-Wave Vortex", "Starfish Reef Medallion",
            "Coral Crest Tide Wheel", "Twenty-Wave Whirlpool", "Conch Spiral Rosette",
            "Ocean Pearl Symmetry", "Seafoam Lace Mandala", "Tidal Current Wheel", "24-Wave Tempest Crown",
        ]),
        ("Kaleidoscope Grand Finals", compose_kaleidoscope_grand, [
            "Diamond Prism Kaleidoscope", "Twenty-Facet Crystal Wheel", "24-Fold Master Mandala",
            "Faceted Ruby Medallion", "Prismatic Gear Wheel", "Royal Sapphire Crystal",
            "Eighteen-Point Jewel Star", "Mirror Glass Mandala", "Grand Imperial Kaleidoscope", "Masterpiece Crown 100",
        ]),
    ]
    for category, composer, titles in themes:
        for idx, title in enumerate(titles):
            items.append((title, category, make_mandala(composer, idx)))
    return items


def main():
    all_drawings = build_all_100_hard_mandalas()
    assert len(all_drawings) == 100
    assert len(set(t for t, _, _ in all_drawings)) == 100

    folder = os.path.join("bundles", "bundle-16")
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
        item_id = f"b16_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        render_tasks.append((out_png, shapes))
        manifest_items.append({
            "id": item_id,
            "title": title,
            "category": category,
            "imageUrl": f"{RAW_BASE}/bundle-16/images/{file_name}",
        })
        recipes.append({
            "id": item_id,
            "title": title,
            "category": category,
            "shapes": shapes,
        })

    print("Rendering all 100 Hard Intricate Mandalas 2 PNGs for Bundle 16...")
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, render_tasks))

    manifest = {
        "bundleId": "color-fill-bundle-16",
        "title": "Hard Bundle 16: Intricate Mandalas 2 — Master Collection",
        "subtitle": "100 Intricate Hard-Level Mandalas • 10 Sacred Geometry Themes",
        "description": "100 dense, intricate Hard-level coloring mandalas — Cathedral Rose Windows, Four-Tier Sacred Lotuses, Celestial Astrolabes, Celtic Star Knots, Royal Paisley Mehndi, Moroccan Zellige Stars, Botanical Lace, Peacock Feathers, Wave Wheels & 24-Fold Kaleidoscopes!",
        "difficulty": "hard",
        "version": 1,
        "itemCount": len(manifest_items),
        "items": manifest_items,
    }
    with open(os.path.join(folder, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    assets_dir = os.path.join("app", "src", "main", "assets")
    os.makedirs(assets_dir, exist_ok=True)
    with open(os.path.join(assets_dir, "bundle_16_recipes.json"), "w", encoding="utf-8") as f:
        json.dump({"bundleId": "color-fill-bundle-16", "version": 1, "items": recipes}, f, separators=(",", ":"))

    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    entry = {
        "id": "color-fill-bundle-16",
        "title": manifest["title"],
        "subtitle": manifest["subtitle"],
        "description": manifest["description"],
        "difficulty": "hard",
        "itemCount": 100,
        "version": 1,
        "status": "ready",
        "manifestUrl": f"{RAW_BASE}/bundle-16/manifest.json",
        "previewUrls": [
            f"{RAW_BASE}/bundle-16/images/b16_001.png",
            f"{RAW_BASE}/bundle-16/images/b16_021.png",
            f"{RAW_BASE}/bundle-16/images/b16_051.png",
            f"{RAW_BASE}/bundle-16/images/b16_091.png",
        ],
    }
    catalog["catalogVersion"] = max(catalog.get("catalogVersion", 13), 14)
    replaced = False
    for idx, b in enumerate(catalog.get("bundles", [])):
        if b.get("id") == "color-fill-bundle-16":
            catalog["bundles"][idx] = entry
            replaced = True
            break
    if not replaced:
        catalog["bundles"].append(entry)

    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("# Hard Bundle 16: Intricate Mandalas 2 — Master Collection\n\n100 intricate Hard-level mandalas & sacred geometry coloring pages.\n")

    print("Successfully rendered all 100 Hard Intricate Mandalas 2 for Bundle 16!")


if __name__ == "__main__":
    main()
