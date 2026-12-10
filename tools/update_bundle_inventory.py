#!/usr/bin/env python3
"""
Generates & maintains `bundles/BUNDLE_INVENTORY.md` — a master catalog of EVERY
animal, creature, vehicle, tool, landmark, food, plant, and pattern generated
across all Drawable coloring bundles, organized by difficulty level
(Normal, Medium, Hard) -> Bundle -> Sub-Category -> Item Name.

Run automatically whenever a bundle or part is assembled so future bundle
planning always knows what already exists and avoids repeating subjects.
"""

from collections import OrderedDict
import json
import os


DIFFICULTY_ORDER = ["normal", "medium", "hard"]
DIFFICULTY_LABELS = {
    "normal": "Normal Level Bundles",
    "medium": "Medium Level Bundles",
    "hard": "Hard Level Bundles",
}

KNOWN_DIFFICULTY = {
    "color-fill-bundle-12": "medium",
    "color-fill-bundle-13": "medium",
    "color-fill-bundle-14": "medium",
    "color-fill-bundle-15": "medium",
    "color-fill-bundle-16": "hard",
    "color-fill-bundle-17": "medium",
    "color-fill-bundle-18": "hard",
    "color-fill-bundle-19": "medium",
    "color-fill-bundle-20": "hard",
    "color-fill-bundle-22": "medium",
    "color-fill-bundle-23": "hard",
}


def resolve_bundle_folder(bundle_id):
    if bundle_id.startswith("color-fill-bundle-"):
        num = bundle_id.replace("color-fill-bundle-", "")
        return os.path.join("bundles", f"bundle-{num}")
    return os.path.join("bundles", bundle_id)


def generate_inventory():
    catalog_path = os.path.join("bundles", "catalog.json")
    with open(catalog_path, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    grouped = {d: [] for d in DIFFICULTY_ORDER}

    for entry in catalog.get("bundles", []):
        bid = entry.get("id", "")
        diff = (entry.get("difficulty") or KNOWN_DIFFICULTY.get(bid, "normal")).lower()
        if diff not in grouped:
            diff = "normal"

        folder = resolve_bundle_folder(bid)
        manifest_path = os.path.join(folder, "manifest.json")
        items = []
        if os.path.exists(manifest_path):
            with open(manifest_path, "r", encoding="utf-8") as mf:
                manifest = json.load(mf)
                items = manifest.get("items", [])

        grouped[diff].append({
            "id": bid,
            "title": entry.get("title", bid),
            "subtitle": entry.get("subtitle", ""),
            "version": entry.get("version", 1),
            "itemCount": len(items) if items else entry.get("itemCount", 0),
            "items": items,
        })

    lines = [
        "# Drawable Master Bundle Inventory",
        "",
        "Complete registry of every animal, mythical creature, vehicle, train, tool, landmark, food, plant, and pattern generated across all coloring bundles — organized by **Difficulty Level (Normal, Medium, Hard)** so future bundles never repeat subjects.",
        "",
        "## Overview by Difficulty",
        "",
        "| Difficulty | Bundles | Total Generated Images |",
        "| :--- | :---: | :---: |",
    ]

    grand_bundles = 0
    grand_images = 0
    for diff in DIFFICULTY_ORDER:
        b_list = grouped[diff]
        img_total = sum(b["itemCount"] for b in b_list)
        grand_bundles += len(b_list)
        grand_images += img_total
        lines.append(f"| **{diff.capitalize()}** | {len(b_list)} | {img_total} |")
    lines.append(f"| **Total** | **{grand_bundles}** | **{grand_images}** |")
    lines.append("")

    # Quick table of contents by difficulty
    for diff in DIFFICULTY_ORDER:
        lines.append(f"---")
        lines.append("")
        lines.append(f"## {DIFFICULTY_LABELS[diff]}")
        lines.append("")
        for b in grouped[diff]:
            lines.append(
                f"### {b['title']} (`{b['id']}` — {b['itemCount']} drawings, v{b['version']})"
            )
            if b["subtitle"]:
                lines.append(f"*{b['subtitle']}*")
            lines.append("")

            if not b["items"]:
                lines.append("_No manifest items found._")
                lines.append("")
                continue

            by_cat = OrderedDict()
            for it in b["items"]:
                cat = it.get("category") or "General"
                by_cat.setdefault(cat, []).append((it.get("id", ""), it.get("title", "")))

            for cat, cat_items in by_cat.items():
                names = ", ".join(title for _, title in cat_items)
                lines.append(f"- **{cat} ({len(cat_items)})**: {names}")
            lines.append("")

    out_path = os.path.join("bundles", "BUNDLE_INVENTORY.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines).rstrip() + "\n")

    print(
        f"[INVENTORY UPDATED] Wrote {out_path} covering {grand_bundles} bundles "
        f"({grand_images} generated drawings across Normal, Medium & Hard).",
        flush=True,
    )


if __name__ == "__main__":
    generate_inventory()
