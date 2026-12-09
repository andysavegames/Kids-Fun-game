#!/usr/bin/env python3
"""
Modular Assembler & Uniqueness Verifier for Hard Bundle 20:
Detailed Vehicles & Trains — Engineering Edition (2 Parts x 50 = 100 Unique Drawings).

Loads all completed 50-drawing parts (`bundle20_part1`, `bundle20_part2`),
enforces the automated structural + weighted Jaccard visual uniqueness gate
(`min_visual_diff = 0.35`), renders crisp 600x800 PNGs, and updates:
  - bundles/bundle-20/images/b20_001.png .. b20_XXX.png
  - bundles/bundle-20/manifest.json
  - bundles/bundle-20/README.md
  - app/src/main/assets/bundle_20_recipes.json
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
        mod_name = f"bundle20_part{part_num}"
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


def main():
    parts_loaded, all_drawings = load_all_available_parts()
    if parts_loaded == 0:
        raise RuntimeError("No bundle20_partN modules found!")

    total = len(all_drawings)
    titles = [t for t, _, _ in all_drawings]
    if len(set(titles)) != total:
        raise ValueError("Duplicate titles detected across Bundle 20 parts!")

    folder = os.path.join("bundles", "bundle-20")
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
        item_id = f"b20_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        verify_payload.append((item_id, title, shapes))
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

    # Strict mathematical zero-duplicate check BEFORE writing files!
    verify_unique_drawings(verify_payload, min_visual_diff=0.35)

    print(f"Rendering {total} bespoke Hard Engineering Vehicles & Trains PNGs (Parts 1..{parts_loaded}/2)...", flush=True)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, render_tasks))

    version = 1 + parts_loaded  # v2 for Part 1 (50), v3 for complete 100
    if parts_loaded == 1:
        subtitle = "50 Unique Bespoke Engineering Trains & Vehicles • Part 1 of 2"
        description = (
            "50 hand-crafted Hard-level engineering drawings with zero duplicates — "
            "Classic Steam Locomotives, Shinkansen & Maglev High-Speed Rail, Industrial Freight, "
            "Heritage Trams & Heavy Rescue Vehicles (Part 1 of 2; Part 2 adds 50 more to reach 100!)."
        )
        preview_indices = [1, 11, 31, 41]
    else:
        subtitle = "100 Truly Unique Bespoke Engineering Machines & Trains • 10 Themes"
        description = (
            "100 genuinely unique, hand-crafted Hard-level mechanical coloring pages — "
            "Steam & High-Speed Trains, Heavy Freight, Heritage Trams, Emergency Rescue, "
            "Mega Construction, Ocean Liners, Heavy Aviation, Space Launchers & Iconic Bridges! Zero repeats."
        )
        preview_indices = [1, 11, 51, 81]

    preview_ids = [f"b20_{idx:03d}" for idx in preview_indices]
    preview_urls = [f"{RAW_BASE}/bundle-20/images/{pid}.png" for pid in preview_ids]

    manifest = {
        "bundleId": "color-fill-bundle-20",
        "title": "Hard Bundle 20: Detailed Vehicles & Trains — Engineering Edition",
        "subtitle": subtitle,
        "description": description,
        "difficulty": "hard",
        "version": version,
        "itemCount": total,
        "items": manifest_items,
    }
    with open(os.path.join(folder, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    assets_dir = os.path.join("app", "src", "main", "assets")
    os.makedirs(assets_dir, exist_ok=True)
    with open(os.path.join(assets_dir, "bundle_20_recipes.json"), "w", encoding="utf-8") as f:
        json.dump({"bundleId": "color-fill-bundle-20", "version": version, "items": recipes}, f, separators=(",", ":"))

    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    entry = {
        "id": "color-fill-bundle-20",
        "title": manifest["title"],
        "subtitle": subtitle,
        "description": description,
        "difficulty": "hard",
        "itemCount": total,
        "version": version,
        "status": "ready",
        "manifestUrl": f"{RAW_BASE}/bundle-20/manifest.json",
        "previewUrls": preview_urls,
    }
    catalog["catalogVersion"] = max(catalog.get("catalogVersion", 23), 23 + parts_loaded)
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

    readme_lines = [
        f"# {manifest['title']}",
        "",
        description,
        "",
        f"## Included Engineering Drawings ({total} Truly Unique Illustrations)",
        "",
    ]
    for item in manifest_items:
        readme_lines.append(f"- `{item['id']}` — **{item['title']}** ({item['category']})")
    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines) + "\n")

    from update_bundle_inventory import generate_inventory
    generate_inventory()

    print(f"Successfully assembled Bundle 20 ({total} unique bespoke drawings, v{version}, previews={preview_ids})!", flush=True)


if __name__ == "__main__":
    main()
