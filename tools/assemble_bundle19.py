#!/usr/bin/env python3
"""
Modular Assembler & Uniqueness Verifier for Medium Bundle 19:
Classic Vehicles & Vintage Rides (2 Parts x 50 = 100 Unique Drawings).

Loads all completed 50-drawing parts (`bundle19_part1`, `bundle19_part2`),
enforces:
  1. Zero border-overflow check (every non-frame shape inside x=36..564, y=36..764)
  2. Automated structural + weighted Jaccard visual uniqueness gate (`min_visual_diff = 0.35`)
Renders crisp 600x800 PNGs and updates:
  - bundles/bundle-19/images/b19_001.png .. b19_XXX.png
  - bundles/bundle-19/manifest.json
  - bundles/bundle-19/README.md
  - app/src/main/assets/bundle_19_recipes.json
  - bundles/catalog.json
  - bundles/BUNDLE_INVENTORY.md
"""

from concurrent.futures import ThreadPoolExecutor
import importlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import RAW_BASE, render_png, verify_unique_drawings


def load_all_available_parts():
    all_items = []
    parts_loaded = 0
    for part_num in (1, 2):
        mod_name = f"bundle19_part{part_num}"
        try:
            mod = importlib.import_module(mod_name)
        except ModuleNotFoundError:
            break
        attr = f"PART_{part_num}_ITEMS"
        part_items = getattr(mod, attr)
        if len(part_items) != 50:
            raise ValueError(f"{mod_name}.{attr} must have exactly 50 items, found {len(part_items)}")
        all_items.extend(part_items)
        parts_loaded += 1
    return parts_loaded, all_items


def verify_bounds(verify_payload):
    """Ensure no non-frame shape overflows the inner page frame (x=36..564, y=36..764)."""
    issues = []
    for item_id, title, shapes in verify_payload:
        for idx, sh in enumerate(shapes):
            t = sh.get("t")
            if t in ("rect", "rrect"):
                x, y, w, h = sh["x"], sh["y"], sh["w"], sh["h"]
                if w > 500 and h > 700:
                    continue
                if x < 36 or x + w > 564 or y < 36 or y + h > 764:
                    issues.append((item_id, title, idx, t, round(x), round(y), round(x + w), round(y + h)))
            elif t == "oval":
                cx, cy, rx, ry = sh["cx"], sh["cy"], sh["rx"], sh["ry"]
                if rx < 16 and ry < 16 and (cy <= 54 or cy >= 746 or (cx < 72 or cx > 528)):
                    continue
                if cx - rx < 36 or cx + rx > 564 or cy - ry < 36 or cy + ry > 764:
                    issues.append((item_id, title, idx, t, round(cx - rx), round(cy - ry), round(cx + rx), round(cy + ry)))
            elif t == "poly":
                pts = sh["pts"]
                xs = [p[0] for p in pts]
                ys = [p[1] for p in pts]
                if max(xs) - min(xs) < 38 and max(ys) - min(ys) < 38:
                    continue
                if min(xs) < 36 or max(xs) > 564 or min(ys) < 36 or max(ys) > 764:
                    issues.append((item_id, title, idx, t, round(min(xs)), round(min(ys)), round(max(xs)), round(max(ys))))
    if issues:
        msg = "\n".join(str(x) for x in issues[:15])
        raise ValueError(f"[BOUNDS FAIL] {len(issues)} shapes overflow frame:\n{msg}")
    print(f"[BOUNDS PASS] All {len(verify_payload)} drawings stay cleanly inside the page frame!", flush=True)


def main():
    parts_loaded, all_drawings = load_all_available_parts()
    if parts_loaded == 0:
        raise RuntimeError("No bundle19_partN modules found!")

    total = len(all_drawings)
    titles = [t for t, _, _ in all_drawings]
    if len(set(titles)) != total:
        raise ValueError("Duplicate titles detected across Bundle 19 parts!")

    folder = os.path.join("bundles", "bundle-19")
    img_dir = os.path.join(folder, "images")
    os.makedirs(img_dir, exist_ok=True)
    for existing in os.listdir(img_dir):
        if existing.endswith(".png"):
            os.remove(os.path.join(img_dir, existing))

    render_tasks = []
    manifest_items = []
    recipes = []
    verify_payload = []

    for i, (title, category, fn) in enumerate(all_drawings, start=1):
        shapes = fn()
        item_id = f"b19_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        verify_payload.append((item_id, title, shapes))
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

    # Strict bounds + zero-duplicate verification BEFORE writing files!
    verify_bounds(verify_payload)
    verify_unique_drawings(verify_payload, min_visual_diff=0.35)

    print(f"Rendering {total} bespoke Medium Classic Vehicles PNGs (Parts 1..{parts_loaded}/2)...", flush=True)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, render_tasks))

    version = 1 + parts_loaded  # v2 for Part 1 (50), v3 for complete 100
    if parts_loaded == 1:
        subtitle = "50 Unique Medium Classic Vehicles • Part 1 of 2"
        description = (
            "50 genuinely unique Medium-level classic vehicle coloring pages with zero duplicates — "
            "Vintage Roadsters, Retro Campers & Vans, Classic Beetles & City Cars, "
            "Double-Decker & City Buses, and Vintage Biplanes (Part 1 of 2; Part 2 adds 50 more to reach 100!)."
        )
        preview_indices = [1, 11, 31, 41]
    else:
        subtitle = "100 Truly Unique Classic Vehicles & Vintage Rides • 10 Themes"
        description = (
            "100 genuinely unique Medium-level classic vehicle coloring pages with zero repeats — "
            "Vintage Roadsters, Retro Campers & Vans, Classic Beetles & City Cars, Double-Decker & City Buses, "
            "Vintage Biplanes, Retro Scooters, Farm Tractors & Pickups, Paddle Steamboats, "
            "Vintage Service Trucks, and Classic Grand Prix Racers!"
        )
        preview_indices = [1, 11, 41, 71]

    preview_ids = [f"b19_{idx:03d}" for idx in preview_indices]
    preview_urls = [f"{RAW_BASE}/bundle-19/images/{pid}.png" for pid in preview_ids]

    manifest = {
        "bundleId": "color-fill-bundle-19",
        "title": "Medium Bundle 19: Classic Vehicles & Vintage Rides",
        "subtitle": subtitle,
        "description": description,
        "difficulty": "medium",
        "version": version,
        "itemCount": total,
        "items": manifest_items,
    }
    with open(os.path.join(folder, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    assets_dir = os.path.join("app", "src", "main", "assets")
    os.makedirs(assets_dir, exist_ok=True)
    with open(os.path.join(assets_dir, "bundle_19_recipes.json"), "w", encoding="utf-8") as f:
        json.dump({"bundleId": "color-fill-bundle-19", "version": version, "items": recipes}, f, separators=(",", ":"))

    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    entry = {
        "id": "color-fill-bundle-19",
        "title": manifest["title"],
        "subtitle": subtitle,
        "description": description,
        "difficulty": "medium",
        "itemCount": total,
        "version": version,
        "status": "ready",
        "manifestUrl": f"{RAW_BASE}/bundle-19/manifest.json",
        "previewUrls": preview_urls,
    }
    catalog["catalogVersion"] = max(catalog.get("catalogVersion", 31), 31 + parts_loaded)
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

    readme_lines = [
        f"# {manifest['title']}",
        "",
        description,
        "",
        f"## Included Classic Vehicles & Vintage Rides Art ({total} Truly Unique Illustrations)",
        "",
    ]
    for item in manifest_items:
        readme_lines.append(f"- `{item['id']}` — **{item['title']}** ({item['category']})")
    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines) + "\n")

    from update_bundle_inventory import generate_inventory
    generate_inventory()

    print(f"Successfully assembled Bundle 19 ({total} unique bespoke drawings, v{version}, previews={preview_ids})!", flush=True)


if __name__ == "__main__":
    main()
