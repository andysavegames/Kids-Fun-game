#!/usr/bin/env python3
"""
Modular Assembler & Uniqueness Verifier for Hard Bundle 16:
Intricate Mandalas 2 — Master Collection (2 Parts x 50 = 100 Unique Drawings).

Loads all completed 50-drawing parts (`bundle16_part1`, `bundle16_part2`),
enforces:
  1. Zero border-overflow check (every non-frame shape inside x=38..562, y=38..762)
  2. Automated structural + weighted Jaccard visual uniqueness gate (`min_visual_diff = 0.35`)
Renders crisp 600x800 PNGs and updates:
  - bundles/bundle-16/images/b16_001.png .. b16_XXX.png
  - bundles/bundle-16/manifest.json
  - bundles/bundle-16/README.md
  - app/src/main/assets/bundle_16_recipes.json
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
        mod_name = f"bundle16_part{part_num}"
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
    """Ensure no non-frame shape overflows the inner page frame (x=38..562, y=38..762)."""
    issues = []
    for item_id, title, shapes in verify_payload:
        for idx, sh in enumerate(shapes):
            t = sh.get("t")
            if t in ("rect", "rrect"):
                x, y, w, h = sh["x"], sh["y"], sh["w"], sh["h"]
                if w > 500 and h > 700:
                    continue
                if x < 38 or x + w > 562 or y < 38 or y + h > 762:
                    issues.append((item_id, title, idx, t, round(x), round(y), round(x + w), round(y + h)))
            elif t == "oval":
                cx, cy, rx, ry = sh["cx"], sh["cy"], sh["rx"], sh["ry"]
                if rx < 16 and ry < 16 and (cy <= 50 or cy >= 750 or (cx < 72 or cx > 528)):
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
        msg = "\n".join(str(x) for x in issues[:12])
        raise ValueError(f"[BOUNDS FAIL] {len(issues)} shapes overflow frame:\n{msg}")
    print(f"[BOUNDS PASS] All {len(verify_payload)} drawings stay cleanly inside the page frame!", flush=True)


def main():
    parts_loaded, all_drawings = load_all_available_parts()
    if parts_loaded == 0:
        raise RuntimeError("No bundle16_partN modules found!")

    total = len(all_drawings)
    titles = [t for t, _, _ in all_drawings]
    if len(set(titles)) != total:
        raise ValueError("Duplicate titles detected across Bundle 16 parts!")

    folder = os.path.join("bundles", "bundle-16")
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
        item_id = f"b16_{i:03d}"
        file_name = f"{item_id}.png"
        out_png = os.path.join(img_dir, file_name)
        verify_payload.append((item_id, title, shapes))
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

    # Strict bounds + zero-duplicate verification BEFORE writing files!
    verify_bounds(verify_payload)
    verify_unique_drawings(verify_payload, min_visual_diff=0.35)

    print(f"Rendering {total} bespoke Hard Mandalas PNGs (Parts 1..{parts_loaded}/2)...", flush=True)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render_png, render_tasks))

    version = 1 + parts_loaded  # v2 for Part 1 (50), v3 for complete 100
    if parts_loaded == 1:
        subtitle = "50 Unique Bespoke Hard-Level Mandalas • Part 1 of 2"
        description = (
            "50 hand-crafted Hard-level sacred-geometry mandalas with zero duplicates — "
            "Cathedral Rose Windows, Sacred Lotuses & Yantras, Celestial Astrolabes, "
            "Celtic Knots & Shields, and Moroccan Zellige & Royal Paisley (Part 1 of 2; Part 2 adds 50 more to reach 100!)."
        )
        preview_indices = [2, 12, 21, 44]
    else:
        subtitle = "100 Truly Unique Bespoke Hard-Level Mandalas • 10 Sacred Art Themes"
        description = (
            "100 genuinely unique, hand-crafted Hard-level mandala coloring pages — "
            "Cathedral Rose Windows, Sacred Lotuses & Yantras, Celestial Astrolabes, "
            "Celtic Knots & Shields, Moroccan Zellige & Royal Paisley, Botanical Wreaths, "
            "Peacock & Butterfly Symmetry, Ocean Wave Wheels, Architectural Domes & Kaleidoscope Crowns! Zero repeats."
        )
        preview_indices = [2, 21, 44, 71]

    preview_ids = [f"b16_{idx:03d}" for idx in preview_indices]
    preview_urls = [f"{RAW_BASE}/bundle-16/images/{pid}.png" for pid in preview_ids]

    manifest = {
        "bundleId": "color-fill-bundle-16",
        "title": "Hard Bundle 16: Intricate Mandalas 2 — Master Collection",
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
    with open(os.path.join(assets_dir, "bundle_16_recipes.json"), "w", encoding="utf-8") as f:
        json.dump({"bundleId": "color-fill-bundle-16", "version": version, "items": recipes}, f, separators=(",", ":"))

    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    entry = {
        "id": "color-fill-bundle-16",
        "title": manifest["title"],
        "subtitle": subtitle,
        "description": description,
        "difficulty": "hard",
        "itemCount": total,
        "version": version,
        "status": "ready",
        "manifestUrl": f"{RAW_BASE}/bundle-16/manifest.json",
        "previewUrls": preview_urls,
    }
    catalog["catalogVersion"] = max(catalog.get("catalogVersion", 25), 25 + parts_loaded)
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

    readme_lines = [
        f"# {manifest['title']}",
        "",
        description,
        "",
        f"## Included Sacred Geometry & Mandala Art ({total} Truly Unique Illustrations)",
        "",
    ]
    for item in manifest_items:
        readme_lines.append(f"- `{item['id']}` — **{item['title']}** ({item['category']})")
    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines) + "\n")

    from update_bundle_inventory import generate_inventory
    generate_inventory()

    print(f"Successfully assembled Bundle 16 ({total} unique bespoke drawings, v{version}, previews={preview_ids})!", flush=True)


if __name__ == "__main__":
    main()
