#!/usr/bin/env python3
"""
Modular Assembler & Uniqueness Verifier for Hard Bundle 18: Mythical Creatures & Legends.

Loads all completed bespoke 20-drawing parts (`bundle18_part1` .. `bundle18_part5`),
runs the strict automated visual + structural uniqueness gate so ZERO duplicate or
near-duplicate drawings can ever ship, renders crisp 600x800 PNGs, and updates:
  - bundles/bundle-18/images/b18_001.png .. b18_XXX.png
  - bundles/bundle-18/manifest.json
  - bundles/bundle-18/README.md
  - app/src/main/assets/bundle_18_recipes.json
  - bundles/catalog.json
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
    for part_num in range(1, 6):
        mod_name = f"bundle18_part{part_num}"
        try:
            mod = importlib.import_module(mod_name)
        except ModuleNotFoundError:
            break
        attr = f"PART_{part_num}_ITEMS"
        part_items = getattr(mod, attr)
        if len(part_items) != 20:
            raise ValueError(f"{mod_name}.{attr} must have exactly 20 items, found {len(part_items)}")
        all_items.extend(part_items)
        parts_loaded += 1
    return parts_loaded, all_items


def main():
    parts_loaded, all_drawings = load_all_available_parts()
    if parts_loaded == 0:
        raise RuntimeError("No bundle18_partN modules found!")

    total = len(all_drawings)
    titles = [t for t, _, _ in all_drawings]
    if len(set(titles)) != total:
        raise ValueError("Duplicate titles detected across Bundle 18 parts!")

    folder = os.path.join("bundles", "bundle-18")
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
        item_id = f"b18_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        verify_payload.append((item_id, title, shapes))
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

    # Enforce mathematical zero-duplicate check BEFORE writing files!
    verify_unique_drawings(verify_payload, min_visual_diff=0.35)

    print(f"Rendering {total} bespoke Hard Mythical Creatures PNGs (Parts 1..{parts_loaded}/5)...", flush=True)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, render_tasks))

    version = 1 + parts_loaded  # v2 for Part 1 .. v6 when all 100 complete
    if parts_loaded < 5:
        subtitle = f"{total} Unique Bespoke Mythical Drawings • Part {parts_loaded} of 5"
        description = (
            f"{total} hand-crafted Hard-level mythical creature coloring pages with zero duplicates "
            f"(Parts 1–{parts_loaded} of 5 complete; rebuilding to 100 unique legends!)."
        )
    else:
        subtitle = "100 Truly Unique Bespoke Mythical Drawings • 10 Mythic Realms"
        description = (
            "100 genuinely unique, hand-crafted Hard-level mythical creature coloring pages — "
            "Dragons & Drakes, Phoenixes & Solar Birds, Griffins & Winged Guardians, Pegasus & Unicorns, "
            "Ocean Legends, Asian Folklore Spirits, Forest & Ancient Guardians, Celestial Beasts & Mythic Realms! Zero repeats."
        )

    # Pick 4 visually diverse preview thumbnails from the available drawings
    preview_indices = [1, min(5, total), min(11, total), min(15, total)]
    if total >= 40:
        preview_indices = [1, 11, 21, 31]
    if total >= 60:
        preview_indices = [1, 11, 21, 51]
    if total >= 100:
        preview_indices = [1, 11, 41, 99]
    preview_ids = [f"b18_{idx:03d}" for idx in preview_indices]
    preview_urls = [f"{RAW_BASE}/bundle-18/images/{pid}.png" for pid in preview_ids]

    manifest = {
        "bundleId": "color-fill-bundle-18",
        "title": "Hard Bundle 18: Mythical Creatures & Legends",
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
    with open(os.path.join(assets_dir, "bundle_18_recipes.json"), "w", encoding="utf-8") as f:
        json.dump({"bundleId": "color-fill-bundle-18", "version": version, "items": recipes}, f, separators=(",", ":"))

    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    entry = {
        "id": "color-fill-bundle-18",
        "title": manifest["title"],
        "subtitle": subtitle,
        "description": description,
        "difficulty": "hard",
        "itemCount": total,
        "version": version,
        "status": "ready",
        "manifestUrl": f"{RAW_BASE}/bundle-18/manifest.json",
        "previewUrls": preview_urls,
    }
    catalog["catalogVersion"] = max(catalog.get("catalogVersion", 18), 18 + parts_loaded)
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

    readme_lines = [
        f"# {manifest['title']}",
        "",
        description,
        "",
        f"## Included Mythical Drawings ({total} Truly Unique Illustrations)",
        "",
    ]
    for item in manifest_items:
        readme_lines.append(f"- `{item['id']}` — **{item['title']}** ({item['category']})")
    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines) + "\n")

    from update_bundle_inventory import generate_inventory
    generate_inventory()

    print(f"Successfully assembled Bundle 18 ({total} unique bespoke drawings, v{version}, previews={preview_ids})!", flush=True)


if __name__ == "__main__":
    main()
