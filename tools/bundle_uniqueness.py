#!/usr/bin/env python3
"""
Shared high-detail black-and-white vector illustration primitives and an
automated visual + structural uniqueness verification gate for Drawable's
rebuilt Hard & Medium coloring bundles.

Every primitive emits only JSON shapes supported natively by Android's
BundleOneDrawingEngine (`oval`, `rrect`, `poly`, `line`, `arc`) so offline
on-device rendering and pre-rendered GitHub PNGs match 100%.
"""

import hashlib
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
    rot_oval_pts,
    catmull_closed,
    catmull_open,
    smooth_poly,
    ribbon_pts,
    star_pts,
    reg_poly,
    render_png,
)


def ribbon(centerline, half_widths, fill="white", sw=3.5):
    """Closed tapered smooth ribbon polygon along centerline."""
    return poly(ribbon_pts(centerline, half_widths), fill=fill, sw=sw)


def open_curve(ctrl, sw=3.0, steps=5):
    """Smooth open stroke broken into short connected line segments."""
    pts = catmull_open(ctrl, steps=steps)
    return [
        line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=sw)
        for i in range(len(pts) - 1)
    ]


def page_frame(s, style="clean"):
    """Subtle, varied decorative page framing so even borders vary across scenes."""
    s.append(rrect(22, 22, 556, 756, 18, fill="white", sw=4.0))
    if style == "double":
        s.append(rrect(36, 36, 528, 728, 12, fill="none", sw=2.5))
    elif style == "arch":
        s.append(rrect(38, 38, 524, 724, 14, fill="none", sw=2.5))
        s.append(arc(300, 210, 240, 155, 180, 180, sw=3.0))
        s.append(line(60, 210, 60, 742, sw=2.5))
        s.append(line(540, 210, 540, 742, sw=2.5))
    elif style == "corners":
        s.append(rrect(36, 36, 528, 728, 10, fill="none", sw=2.5))
        for cx, cy in ((56, 56), (544, 56), (56, 744), (544, 744)):
            s.append(poly(reg_poly(cx, cy, 16, 4, 0), sw=2.5))
            s.append(oval(cx, cy, 6, 6, sw=2.0))
    elif style == "medallion":
        s.append(rrect(36, 36, 528, 728, 14, fill="none", sw=2.5))
        s.append(oval(300, 400, 246, 312, fill="none", sw=3.0))
    elif style == "scroll":
        s.append(rrect(38, 38, 524, 724, 22, fill="none", sw=2.5))
        for cx, cy in ((66, 66), (534, 66), (66, 734), (534, 734)):
            s.append(oval(cx, cy, 18, 18, sw=2.5))
            s.append(oval(cx, cy, 9, 9, sw=2.0))


def mythic_eye(s, cx, cy, rx=14, ry=8, dir_x=1, sw=3.0):
    """Fierce almond mythic creature eye with slit pupil and catchlight."""
    pts = [
        (cx - rx, cy),
        (cx - rx * 0.35, cy - ry),
        (cx + rx * 0.35, cy - ry),
        (cx + rx, cy),
        (cx + rx * 0.35, cy + ry),
        (cx - rx * 0.35, cy + ry),
    ]
    s.append(smooth_poly(pts, fill="white", sw=sw))
    s.append(oval(cx + dir_x * rx * 0.15, cy, ry * 0.42, ry * 0.82, fill="#111111", sw=0))
    s.append(oval(cx - rx * 0.12, cy - ry * 0.25, max(2.2, ry * 0.24), max(2.2, ry * 0.24), fill="white", sw=0))


def crescent_moon_poly(cx, cy, r_out, r_in=None, offset_x=None, offset_y=None, sw=3.5):
    """Closed flood-fillable crescent moon polygon."""
    if r_in is None:
        r_in = r_out * 0.80
    if offset_x is None:
        offset_x = r_out * 0.42
    if offset_y is None:
        offset_y = -r_out * 0.12
    # Compute outer arc and inner carved arc as closed polygon
    pts = []
    for i in range(17):
        ang = math.radians(40 + i * (280.0 / 16.0))
        pts.append((cx + r_out * math.cos(ang), cy + r_out * math.sin(ang)))
    # Return along inner curve
    icx = cx + offset_x
    icy = cy + offset_y
    for i in range(16, -1, -1):
        ang = math.radians(60 + i * (240.0 / 16.0))
        pts.append((icx + r_in * math.cos(ang), icy + r_in * math.sin(ang)))
    return poly(pts, fill="white", sw=sw)


def bat_wing(s, ox, oy, side=1, span=210, lift=-110, fingers=4, sw=3.5):
    """Articulated leathery dragon/wyvern wing with distinct webbed panels."""
    # Wing shoulder -> elbow -> wrist -> finger tips
    elbow = (ox + side * span * 0.32, oy + lift * 0.65)
    wrist = (ox + side * span * 0.68, oy + lift * 1.05)
    tips = []
    for k in range(fingers):
        frac = k / float(max(1, fingers - 1))
        tx = ox + side * (span * (1.02 - frac * 0.36))
        ty = oy + lift * (0.95 - frac * 1.65) + frac * 115
        tips.append((tx, ty))
    # Outer membrane silhouette (closed polygon with scalloped bottom edge)
    outline = [(ox, oy), elbow, wrist, tips[0]]
    for k in range(len(tips) - 1):
        p1, p2 = tips[k], tips[k + 1]
        mid_x = (p1[0] + p2[0]) * 0.5 - side * 14
        mid_y = (p1[1] + p2[1]) * 0.5 - 16
        outline.append((mid_x, mid_y))
        outline.append(p2)
    outline.append((ox + side * span * 0.18, oy + 46))
    s.append(poly(outline, fill="white", sw=sw))
    # Wing arm bone strut
    s.append(ribbon([(ox, oy), elbow, wrist], [8, 6.5, 5], fill="white", sw=sw * 0.85))
    # Thumb claw at wrist
    s.append(poly([
        wrist,
        (wrist[0] + side * 10, wrist[1] - 24),
        (wrist[0] - side * 8, wrist[1] - 6),
    ], fill="white", sw=sw * 0.85))
    # Finger ribs separating flood-fill membrane cells
    for tip in tips:
        s.append(line(wrist[0], wrist[1], tip[0], tip[1], sw=sw * 0.85))


def feathered_wing_fan(s, ox, oy, side=1, span=215, lift=-95, primary=7, secondary=5, sw=3.0):
    """Layered bird/phoenix/pegasus wing with individual flood-fillable feathers."""
    # Draw primary flight feathers back-to-front
    for k in range(primary):
        frac = k / float(max(1, primary - 1))
        ang_deg = (-48 + frac * 102)
        if side < 0:
            ang_deg = 180 - ang_deg
        rad = math.radians(ang_deg)
        length = span * (1.0 - frac * 0.24)
        fx = ox + math.cos(rad) * (length * 0.56)
        fy = oy + math.sin(rad) * (length * 0.56)
        s.append(rot_oval(fx, fy, length * 0.48, 16 - frac * 2.5, ang_deg, fill="white", sw=sw))
        # Feather quill spine
        s.append(line(
            ox + math.cos(rad) * 26, oy + math.sin(rad) * 26,
            ox + math.cos(rad) * (length * 0.92), oy + math.sin(rad) * (length * 0.92),
            sw=max(2.0, sw - 0.8),
        ))
    # Secondary coverts layered over base
    for k in range(secondary):
        frac = k / float(max(1, secondary - 1))
        ang_deg = (-36 + frac * 82)
        if side < 0:
            ang_deg = 180 - ang_deg
        rad = math.radians(ang_deg)
        length = span * (0.56 - frac * 0.12)
        fx = ox + math.cos(rad) * (length * 0.52)
        fy = oy + math.sin(rad) * (length * 0.52)
        s.append(rot_oval(fx, fy, length * 0.44, 13, ang_deg, fill="white", sw=sw))
    # Shoulder covert cap
    cap_ang = -18 if side > 0 else 198
    s.append(rot_oval(ox + side * 34, oy - 6, 44, 24, cap_ang, fill="white", sw=sw + 0.5))


def cloud_scroll(s, cx, cy, scale=1.0, sw=3.0):
    """Ornate layered storybook / Eastern cloud puff."""
    r = scale
    pts = [
        (cx - 54 * r, cy + 14 * r),
        (cx - 60 * r, cy - 4 * r),
        (cx - 40 * r, cy - 22 * r),
        (cx - 18 * r, cy - 16 * r),
        (cx - 4 * r, cy - 34 * r),
        (cx + 22 * r, cy - 30 * r),
        (cx + 34 * r, cy - 12 * r),
        (cx + 56 * r, cy - 8 * r),
        (cx + 58 * r, cy + 14 * r),
    ]
    s.append(smooth_poly(pts, fill="white", sw=sw))
    s.append(arc(cx - 18 * r, cy + 2 * r, 14 * r, 10 * r, 180, 180, sw=max(2.0, sw - 0.5)))
    s.append(arc(cx + 16 * r, cy + 2 * r, 16 * r, 11 * r, 180, 180, sw=max(2.0, sw - 0.5)))


def flame_plume(s, bx, by, tx, ty, width=28, sw=3.0):
    """Closed flickering teardrop flame tongue with inner core cell."""
    dx, dy = tx - bx, ty - by
    L = math.hypot(dx, dy) or 1.0
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    outer = [
        (bx, by),
        (bx + ux * L * 0.28 + nx * width, by + uy * L * 0.28 + ny * width),
        (bx + ux * L * 0.62 + nx * width * 0.45, by + uy * L * 0.62 + ny * width * 0.45),
        (tx, ty),
        (bx + ux * L * 0.58 - nx * width * 0.55, by + uy * L * 0.58 - ny * width * 0.55),
        (bx + ux * L * 0.25 - nx * width * 0.9, by + uy * L * 0.25 - ny * width * 0.9),
    ]
    s.append(smooth_poly(outer, fill="white", sw=sw))
    inner = [
        (bx + ux * L * 0.14, by + uy * L * 0.14),
        (bx + ux * L * 0.36 + nx * width * 0.42, by + uy * L * 0.36 + ny * width * 0.42),
        (bx + ux * L * 0.68, by + uy * L * 0.68),
        (bx + ux * L * 0.36 - nx * width * 0.42, by + uy * L * 0.36 - ny * width * 0.42),
    ]
    s.append(smooth_poly(inner, fill="white", sw=max(2.0, sw - 0.7)))


def faceted_gem(s, cx, cy, rx=22, ry=30, sw=3.0):
    """Hexagonal faceted jewel with inner table & facet lines."""
    outer = [
        (cx, cy - ry),
        (cx + rx, cy - ry * 0.35),
        (cx + rx, cy + ry * 0.35),
        (cx, cy + ry),
        (cx - rx, cy + ry * 0.35),
        (cx - rx, cy - ry * 0.35),
    ]
    inner = [
        (cx, cy - ry * 0.52),
        (cx + rx * 0.5, cy - ry * 0.18),
        (cx + rx * 0.5, cy + ry * 0.18),
        (cx, cy + ry * 0.52),
        (cx - rx * 0.5, cy + ry * 0.18),
        (cx - rx * 0.5, cy - ry * 0.18),
    ]
    s.append(poly(outer, fill="white", sw=sw))
    s.append(poly(inner, fill="white", sw=max(2.0, sw - 0.8)))
    for p1, p2 in zip(outer, inner):
        s.append(line(p1[0], p1[1], p2[0], p2[1], sw=max(2.0, sw - 1.0)))


def scale_arcs_in_oval(s, cx, cy, rx, ry, rows=4, sw=2.5):
    """Layered semicircular dragon scales across a torso ellipse."""
    for row in range(rows):
        y = cy - ry * 0.55 + row * (ry * 1.15 / max(1, rows - 1))
        dy_norm = abs(y - cy) / max(1.0, ry)
        half_w = rx * math.sqrt(max(0.08, 1.0 - dy_norm * dy_norm)) * 0.84
        cols = 3 + (row % 2)
        step = (half_w * 2.0) / max(1, cols)
        for c in range(cols):
            sx = cx - half_w + (c + 0.5) * step
            s.append(arc(sx, y, step * 0.5, ry * 0.16, 0, 180, sw=sw))


def lotus_blossom(s, cx, cy, scale=1.0, sw=3.0):
    """Layered closed-petal lotus flower."""
    r = scale
    for ang_deg, rx, ry in (
        (-55, 16 * r, 38 * r),
        (55, 16 * r, 38 * r),
        (-28, 18 * r, 46 * r),
        (28, 18 * r, 46 * r),
        (0, 20 * r, 52 * r),
    ):
        rad = math.radians(ang_deg - 90)
        px = cx + math.cos(rad) * (ry * 0.52)
        py = cy + math.sin(rad) * (ry * 0.52)
        s.append(rot_oval(px, py, ry * 0.55, rx * 0.58, ang_deg - 90, fill="white", sw=sw))
    s.append(oval(cx, cy + 4 * r, 24 * r, 10 * r, fill="white", sw=sw))


def peacock_feather(s, bx, by, tx, ty, sw=2.8):
    """Stem + teardrop fan + double ocellus eye at tip."""
    s.append(line(bx, by, tx, ty, sw=sw))
    ang = math.degrees(math.atan2(ty - by, tx - bx))
    s.append(rot_oval(tx, ty, 30, 19, ang, fill="white", sw=sw))
    s.append(rot_oval(tx, ty, 19, 12, ang, fill="white", sw=max(2.0, sw - 0.5)))
    s.append(rot_oval(tx, ty, 9, 6, ang, fill="white", sw=max(2.0, sw - 0.8)))


# ---------------------------------------------------------------------------
# Automated Visual & Structural Uniqueness Gate
# ---------------------------------------------------------------------------

def _shape_structural_hash(shapes):
    canon = json.dumps(shapes, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()


def _raster_grid_from_shapes(shapes, gx=24, gy=32):
    """Fast pure-Python coarse occupancy grid of every shape's geometry (0..1 per cell)."""
    grid = [0.0] * (gx * gy)

    def mark_pt(x, y, weight=1.0):
        ix = int(max(0, min(gx - 1, (x / float(W)) * gx)))
        iy = int(max(0, min(gy - 1, (y / float(H)) * gy)))
        grid[iy * gx + ix] += weight

    def mark_seg(x1, y1, x2, y2, weight=1.0):
        dist = math.hypot(x2 - x1, y2 - y1)
        steps = max(2, int(dist / 16.0))
        for k in range(steps + 1):
            t = k / float(steps)
            mark_pt(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, weight)

    for sh in shapes:
        t = sh.get("t")
        if t == "oval":
            cx, cy, rx, ry = sh["cx"], sh["cy"], sh["rx"], sh["ry"]
            for k in range(16):
                a = 2.0 * math.pi * k / 16.0
                mark_pt(cx + rx * math.cos(a), cy + ry * math.sin(a), 0.7)
        elif t == "rrect":
            x, y, w, h = sh["x"], sh["y"], sh["w"], sh["h"]
            # Ignore outer page border rectangle so similarity focuses on the subject!
            if w > 500 and h > 700:
                continue
            mark_seg(x, y, x + w, y, 0.7)
            mark_seg(x + w, y, x + w, y + h, 0.7)
            mark_seg(x + w, y + h, x, y + h, 0.7)
            mark_seg(x, y + h, x, y, 0.7)
        elif t == "poly":
            pts = sh.get("pts", [])
            n = len(pts)
            for k in range(n):
                p1, p2 = pts[k], pts[(k + 1) % n]
                mark_seg(p1[0], p1[1], p2[0], p2[1], 0.6)
        elif t == "line":
            mark_seg(sh["x1"], sh["y1"], sh["x2"], sh["y2"], 0.8)
        elif t == "arc":
            cx, cy, rx, ry = sh["cx"], sh["cy"], sh["rx"], sh["ry"]
            sa, swp = sh["sa"], sh["swp"]
            for k in range(9):
                a = math.radians(sa + swp * (k / 8.0))
                mark_pt(cx + rx * math.cos(a), cy + ry * math.sin(a), 0.7)

    # Normalize to binary-clamped density vector
    mx = max(grid) or 1.0
    return [min(1.0, (v / mx) * 2.5) for v in grid]


def _grid_distance(g1, g2):
    """Weighted Jaccard distance in [0, 1] over occupied ink cells (0 = identical, 1 = disjoint)."""
    inter = sum(min(a, b) for a, b in zip(g1, g2))
    union = sum(max(a, b) for a, b in zip(g1, g2))
    if union <= 1e-9:
        return 0.0
    return 1.0 - (inter / union)


def verify_unique_drawings(items_with_shapes, min_visual_diff=0.35):
    """
    Verifies every drawing in `items_with_shapes` = [(id, title, shapes), ...]
    has:
      1. Unique exact structural hash
      2. Weighted Jaccard ink-geometry difference >= min_visual_diff from every other drawing
      3. Rich Hard-level shape density (>= 18 shapes)
    Raises ValueError if any duplicate or near-duplicate is detected.
    """
    seen_hashes = {}
    grids = []
    min_pair = (1.0, None, None)

    for item_id, title, shapes in items_with_shapes:
        if len(shapes) < 18:
            raise ValueError(f"{item_id} ({title}) has only {len(shapes)} shapes — too sparse for Hard level!")
        h = _shape_structural_hash(shapes)
        if h in seen_hashes:
            raise ValueError(f"DUPLICATE DRAWING DETECTED: {item_id} ({title}) == {seen_hashes[h]}")
        seen_hashes[h] = f"{item_id} ({title})"
        grids.append((item_id, title, _raster_grid_from_shapes(shapes)))

    for i in range(len(grids)):
        id1, t1, g1 = grids[i]
        for j in range(i + 1, len(grids)):
            id2, t2, g2 = grids[j]
            d = _grid_distance(g1, g2)
            if d < min_pair[0]:
                min_pair = (d, f"{id1}:{t1}", f"{id2}:{t2}")
            if d < min_visual_diff:
                raise ValueError(
                    f"NEAR-DUPLICATE DETECTED (jaccard_diff={d:.4f} < {min_visual_diff}): "
                    f"{id1} ({t1}) vs {id2} ({t2})"
                )

    print(
        f"[UNIQUENESS PASS] Verified {len(grids)} drawings: 0 duplicates! "
        f"Closest pair Jaccard diff = {min_pair[0]:.4f} ({min_pair[1]} vs {min_pair[2]})",
        flush=True,
    )
    return min_pair
