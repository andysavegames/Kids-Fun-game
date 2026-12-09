#!/usr/bin/env python3
"""
Hard Bundle 16: Intricate Mandalas 2 — Master Collection
PART 2A (Drawings 51–75 of 100):
  - 51–60: Botanical Lace & Nature Wreaths
  - 61–70: Peacock Plumes & Butterfly Symmetry
  - 71–75: Ocean Shells & Wave Wheels (First 5)

Every drawing has a unique macro-silhouette, crisp enclosed flood-fillable regions,
and strictly stays inside the inner frame margins (x=44..556, y=44..756).
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
    arc,
    catmull_open,
    crescent_moon_poly,
    line,
    open_curve,
    oval,
    poly,
    reg_poly,
    ribbon,
    rot_oval,
    rrect,
    star_pts,
)
from bundle16_part1a import lotus_petal_curved, mandala_frame, petal_poly, pointed_arch_pts, pt


# =============================================================================
# 51–60: BOTANICAL LACE & NATURE WREATHS
# =============================================================================

def draw_51_laurel_victory_wreath():
    """51. Crown of Laurel Victory Wreath — horseshoe laurel leaf crown tied with ribbon bow."""
    s = []
    mandala_frame(s, 1)
    cx, cy = 300, 366

    # Grand Sweeping Horseshoe Laurel Wreath Branches (Left & Right curving up to open apex!)
    for side in (-1, 1):
        branch_pts = []
        for step in range(9):
            ang = 95 + side * (step * 18.5)
            branch_pts.append(pt(cx, cy, 188, ang))
        s.extend(open_curve(branch_pts, sw=3.6, steps=4))
        # Paired outward & inward laurel leaves along the branch!
        for step in range(1, 8):
            ang = 95 + side * (step * 18.5)
            bx, by = pt(cx, cy, 188, ang)
            tangent = ang + side * 90
            s.append(lotus_petal_curved(bx, by, 2, 58, tangent - 34 * side, 18, fill="white", sw=2.6))
            s.append(lotus_petal_curved(bx, by, 2, 54, tangent + 32 * side, 18, fill="white", sw=2.6))
            # Laurel berry cluster
            jx, jy = pt(bx, by, 26, tangent)
            s.append(oval(jx, jy, 7, 7, fill="white", sw=2.0))

    # Radiant Victory Star Floating in Open Apex Between Laurel Tips (300, 152)!
    s.append(poly(star_pts(cx, 148, 42, 18, 8, 0), fill="white", sw=3.2))
    s.append(oval(cx, 148, 14, 14, fill="white", sw=2.2))

    # Central Classical Heraldic Shield Medallion Cradled Inside Wreath (300, 366)!
    s.append(oval(cx, cy, 114, 114, fill="white", sw=3.8))
    s.append(oval(cx, cy, 92, 92, fill="white", sw=2.6))
    for k in range(12):
        s.append(petal_poly(cx, cy, 28, 88, k * 30, 11, bulge=0.55, fill="white", sw=2.4))
    s.append(oval(cx, cy, 30, 30, fill="white", sw=2.8))

    # Monumental Flowing Silk Ribbon Bow & Trailing Tails Tying Wreath at Bottom (y=548..728)!
    for side in (-1, 1):
        # Ribbon loop
        loop_ctrl = [
            (cx, 574), (cx + side * 66, 542), (cx + side * 144, 566),
            (cx + side * 134, 624), (cx + side * 56, 614), (cx, 584),
        ]
        s.append(poly(catmull_open(loop_ctrl, 4), fill="white", sw=3.6))
        # Flowing notched ribbon tail
        tail_ctrl = [(cx + side * 18, 594), (cx + side * 58, 654), (cx + side * 116, 718)]
        s.append(ribbon(tail_ctrl, [18, 22, 24], fill="white", sw=3.4))
    s.append(rrect(cx - 28, 554, 56, 48, 12, fill="white", sw=3.6))
    return s


def draw_52_art_nouveau_iris_archway():
    """52. Art Nouveau Iris Archway — whiplash botanical frame enclosing a tall royal garden iris."""
    s = []
    mandala_frame(s, 3)
    cx = 300

    # Classic Alphonse Mucha Art Nouveau Circular Halo Disc Behind Iris Crown (cy=244)!
    s.append(oval(cx, 244, 168, 168, fill="white", sw=3.8))
    s.append(oval(cx, 244, 144, 144, fill="white", sw=2.6))
    for k in range(16):
        s.append(line(*pt(cx, 244, 144, k * 22.5), *pt(cx, 244, 168, k * 22.5), sw=2.2))

    # Twin Tall Sinuous Art Nouveau Whiplash Stems Framing Left & Right Margins (y=198..718)!
    for side in (-1, 1):
        ctrl = [
            (cx + side * 176, 286), (cx + side * 214, 412),
            (cx + side * 176, 546), (cx + side * 212, 668), (cx + side * 134, 718),
        ]
        s.append(ribbon(ctrl, [12, 16, 14, 16, 10], fill="white", sw=3.4))
        # Flanking graceful sword-shaped iris leaves rising from base
        leaf_ctrl = [(cx + side * 34, 714), (cx + side * 124, 566), (cx + side * 154, 412)]
        s.append(ribbon(leaf_ctrl, [16, 22, 4], fill="white", sw=3.2))

    # Ornate Art Nouveau Base Pedestal Cartouche (y=676..728)
    s.append(rrect(126, 678, 348, 48, 14, fill="white", sw=3.8))
    s.append(oval(cx, 702, 42, 16, fill="white", sw=2.6))

    # Monumental Symmetrical Botanical Royal Iris Blossom Rising Centrally (y=114..678)!
    s.append(ribbon([(cx, 678), (cx, 336)], [14, 10], fill="white", sw=3.6))
    # 3 Tall Upright Standard Iris Petals Reaching Upper Halo
    for off, r_len in ((-28, 178), (0, 212), (28, 178)):
        s.append(lotus_petal_curved(cx, 334, 14, r_len, -90 + off, 18, fill="white", sw=3.4))
    # 2 Sweeping Drooping Fall Iris Petals + Central Lower Beard Petal!
    for side in (-1, 1):
        fall_ctrl = [
            (cx, 334), (cx + side * 78, 344), (cx + side * 132, 424),
            (cx + side * 98, 514), (cx + side * 44, 468), (cx, 366),
        ]
        s.append(poly(catmull_open(fall_ctrl, 4), fill="white", sw=3.6))
        s.append(oval(cx + side * 76, 424, 18, 28, fill="white", sw=2.4))
    s.append(lotus_petal_curved(cx, 344, 12, 186, 90, 22, fill="white", sw=3.4))
    s.append(oval(cx, 334, 34, 34, fill="white", sw=3.2))
    return s


def draw_53_four_seasons_tree_of_life():
    """53. Four-Seasons Tree of Life — circular canopy mandala divided into spring, summer, autumn & winter."""
    s = []
    mandala_frame(s, 0)
    cx, cy = 300, 400

    # Large Circular Medallion Frame Divided Into Earth Roots Below & 4-Season Canopy Above!
    s.append(oval(cx, cy, 240, 240, fill="white", sw=4.2))
    s.append(oval(cx, cy, 218, 218, fill="white", sw=2.8))

    # Ground Horizon Line Separating Deep Underground Root Network (y=508..618) From Canopy!
    s.append(line(106, 514, 494, 514, sw=3.4))
    # Symmetrical Intertwining Underground Tree Roots Reaching Lower Arc
    for dx1, dx2 in ((-112, -148), (-56, -78), (0, 0), (56, 78), (112, 148)):
        ctrl = [(cx + dx1 * 0.25, 514), (cx + dx1 * 0.65, 558), (cx + dx2, 602 if abs(dx2) < 100 else 576)]
        s.append(ribbon(ctrl, [12, 9, 4], fill="white", sw=2.8))

    # Sculpted Central Ancient Tree Trunk Dividing Canopy Symmetrically!
    s.append(poly([
        (264, 514), (278, 392), (242, 314), (272, 304), (300, 356),
        (328, 304), (358, 314), (322, 392), (336, 514),
    ], fill="white", sw=3.8))
    # Major radiating boughs into 4 canopy quadrants
    for bx, by in ((164, 296), (224, 214), (376, 214), (436, 296)):
        s.append(ribbon([(cx, 368), (bx, by)], [11, 5], fill="white", sw=2.8))

    # FOUR DISTINCT SEASONAL CANOPY CLUSTERS!
    # Top-Left (Spring Blossoms): 5-petal flowers
    for fx, fy in ((156, 304), (218, 232), (256, 286)):
        s.append(oval(fx, fy, 26, 26, fill="white", sw=2.6))
        s.append(poly(star_pts(fx, fy, 22, 10, 5, -18), fill="white", sw=2.2))
    # Top-Right (Summer Lush Leaves & Sun): bold radiating leaf fans
    for lx, ly in ((348, 286), (386, 232), (444, 304)):
        for off in (-35, 0, 35):
            s.append(lotus_petal_curved(lx, ly, 4, 38, -90 + off, 18, fill="white", sw=2.4))
    # Lower-Left (Autumn Apples & Acorn Fruits): plump orchard fruits
    for ax, ay in ((136, 404), (196, 386), (176, 456)):
        s.append(oval(ax, ay, 24, 24, fill="white", sw=2.8))
        s.append(lotus_petal_curved(ax, ay - 22, 2, 22, -45, 22, fill="white", sw=2.0))
    # Lower-Right (Winter Snowflakes): 6-point ice stars!
    for wx, wy in ((404, 386), (464, 404), (424, 456)):
        s.append(poly(star_pts(wx, wy, 26, 10, 6, 0), fill="white", sw=2.6))
        s.append(oval(wx, wy, 8, 8, fill="white", sw=2.0))

    # Central Sky-Sun Resting at Tree Crown Apex (300, 214)
    s.append(oval(cx, 222, 34, 34, fill="white", sw=3.0))
    s.append(poly(star_pts(cx, 222, 28, 14, 8, 0), fill="white", sw=2.2))
    return s


def draw_54_fern_frond_spiral():
    """54. Fern Frond Spiral Herbarium — 6 curling fiddlehead fern fronds inside an oval wreath."""
    s = []
    mandala_frame(s, 2)
    cx, cy = 300, 400

    # Tall Oval Botanical Herbarium Plaque Frame (rx=232, ry=322)
    s.append(oval(cx, cy, 234, 322, fill="white", sw=4.0))
    s.append(oval(cx, cy, 212, 298, fill="white", sw=2.6))

    # Six Sweeping Curling Fiddlehead Fern Fronds Unfolding Outward From Center!
    for k in range(6):
        base = k * 60 + 30
        # Curved fern rachis spine curling at tip
        ctrl = [
            pt(cx, cy, 34, base),
            pt(cx, cy, 102, base + 6),
            pt(cx, cy, 166, base + 18),
            pt(cx, cy, 206, base + 36),
        ]
        s.extend(open_curve(ctrl, sw=3.2, steps=4))
        # Paired fern pinnae leaflets stepping out along both sides of the spine!
        for r_leaf, sz, off_a in ((72, 34, 4), (108, 42, 8), (144, 38, 13), (174, 28, 20)):
            lx, ly = pt(cx, cy, r_leaf, base + off_a)
            s.append(lotus_petal_curved(lx, ly, 2, sz, base + off_a - 68, 18, fill="white", sw=2.4))
            s.append(lotus_petal_curved(lx, ly, 2, sz, base + off_a + 68, 18, fill="white", sw=2.4))
        # Coiled fiddlehead spiral bud at each frond tip!
        fx, fy = pt(cx, cy, 206, base + 36)
        s.append(oval(fx, fy, 18, 18, fill="white", sw=2.8))
        s.append(oval(fx, fy, 8, 8, fill="white", sw=2.0))

    # Central Botanical Spore-Star Medallion
    s.append(oval(cx, cy, 56, 56, fill="white", sw=3.6))
    s.append(poly(star_pts(cx, cy, 46, 22, 6, 0), fill="white", sw=2.6))
    s.append(oval(cx, cy, 18, 18, fill="white", sw=2.4))
    return s


def draw_55_pomegranate_royal_tapestry():
    """55. Pomegranate Royal Tapestry — 3 grand jeweled pomegranates on a symmetrical floral vine."""
    s = []
    mandala_frame(s, 1)
    cx = 300

    # Ornate Baroque Botanical Tapestry Border (Scalloped Vertical Medallion)
    s.append(rrect(76, 76, 448, 648, 36, fill="white", sw=4.0))
    s.append(rrect(96, 96, 408, 608, 28, fill="white", sw=2.4))

    # Symmetrical S-Curved Orchard Branch Spine Supporting All 3 Monumental Pomegranates!
    s.append(ribbon([(cx, 678), (cx, 152)], [12, 8], fill="white", sw=3.4))
    for side in (-1, 1):
        ctrl = [(cx, 544), (cx + side * 124, 496), (cx + side * 136, 368), (cx + side * 56, 294)]
        s.append(ribbon(ctrl, [10, 9, 8, 5], fill="white", sw=3.0))
        # Broad pomegranate orchard leaves flanking branches
        s.append(lotus_petal_curved(cx + side * 96, 554, 4, 86, 90 - side * 52, 22, fill="white", sw=2.8))
        s.append(lotus_petal_curved(cx + side * 96, 246, 4, 86, -90 + side * 52, 22, fill="white", sw=2.8))

    # 1. GRAND CENTRAL SLICED ROYAL POMEGRANATE (cx=300, cy=404, r=104) Showing Seed Chambers!
    s.append(poly([(264, 312), (274, 266), (300, 294), (326, 266), (336, 312)], fill="white", sw=3.4))  # Calyx crown
    s.append(oval(cx, 412, 102, 98, fill="white", sw=4.2))
    s.append(oval(cx, 412, 82, 78, fill="white", sw=2.8))
    # 6 Jewel-Seed Carpels Inside Sliced Pomegranate!
    for k in range(6):
        ang = k * 60
        s.append(line(cx, 412, *pt(cx, 412, 80, ang), sw=2.6))
        for r_s in (34, 58):
            sx, sy = pt(cx, 412, r_s, ang + 30)
            s.append(oval(sx, sy, 11, 11, fill="white", sw=2.2))
    s.append(oval(cx, 412, 16, 16, fill="white", sw=2.4))

    # 2 & 3. TOP & BOTTOM WHOLE CROWNED POMEGRANATES (cy=188 & cy=616)!
    for py, sign in ((194, -1), (612, 1)):
        s.append(poly([(cx - 26, py + sign * 52), (cx - 18, py + sign * 84), (cx, py + sign * 64), (cx + 18, py + sign * 84), (cx + 26, py + sign * 52)], fill="white", sw=3.0))
        s.append(oval(cx, py, 68, 64, fill="white", sw=3.8))
        s.append(poly(star_pts(cx, py, 46, 22, 8, 0), fill="white", sw=2.4))
        s.append(oval(cx, py, 16, 16, fill="white", sw=2.2))
    return s


def draw_56_pressed_sunflower_burst():
    """56. Pressed Sunflower Seed Burst — massive giant botanical sunflower with diamond seed matrix."""
    s = []
    mandala_frame(s, 3)
    cx, cy = 300, 356

    # Sturdy Ridged Botanical Sunflower Stem & Two Huge Heart-Shaped Leaves Below (y=548..732)!
    s.append(rrect(282, 534, 36, 196, 8, fill="white", sw=3.8))
    for side in (-1, 1):
        leaf = catmull_open([
            (cx + side * 18, 636), (cx + side * 88, 574), (cx + side * 196, 588),
            (cx + side * 212, 668), (cx + side * 124, 718), (cx + side * 18, 672),
        ], 4)
        s.append(poly(leaf, fill="white", sw=3.6))
        s.append(line(cx + side * 22, 654, cx + side * 188, 646, sw=2.4))

    # Back Layer of 18 Long Pointed Golden Sunflower Ray Petals (r=134..242)!
    for k in range(18):
        s.append(lotus_petal_curved(cx, cy, 118, 242, k * 20 + 10, 9.5, fill="white", sw=3.0))
    # Front Layer of 18 Overlapping Sunflower Petals (r=126..218)!
    for k in range(18):
        s.append(lotus_petal_curved(cx, cy, 118, 218, k * 20, 9.0, fill="white", sw=3.0))

    # Giant Cross-Hatched Botanical Sunflower Seed Disc (r=124)!
    s.append(oval(cx, cy, 126, 126, fill="white", sw=4.2))
    s.append(oval(cx, cy, 108, 108, fill="white", sw=2.8))
    # Crisp Fibonacci-style crisscrossing diamond seed grid inside circular head!
    for offset in range(-84, 85, 28):
        half_len = math.sqrt(max(0, 106 * 106 - offset * offset))
        if half_len > 14:
            # +45 deg diagonal chords
            p1 = (cx + (offset - half_len) * 0.707, cy + (offset + half_len) * 0.707)
            p2 = (cx + (offset + half_len) * 0.707, cy + (offset - half_len) * 0.707)
            s.append(line(p1[0], p1[1], p2[0], p2[1], sw=2.2))
            # -45 deg diagonal chords
            q1 = (cx + (offset - half_len) * 0.707, cy - (offset + half_len) * 0.707)
            q2 = (cx + (offset + half_len) * 0.707, cy - (offset - half_len) * 0.707)
            s.append(line(q1[0], q1[1], q2[0], q2[1], sw=2.2))
    return s


def draw_57_acorn_oak_leaf_crest():
    """57. Acorn & Oak Leaf Crest — symmetrical scalloped oak-leaf wreath crowned by 3 giant acorns."""
    s = []
    mandala_frame(s, 0)
    cx = 300

    # Three Sculptural Oversized Cross-Hatched Acorns Clustered at Upper Center (y=96..344)!
    for ax, ay, rot_ang in ((174, 246, -34), (300, 186, 0), (426, 246, 34)):
        # Acorn nut body
        s.append(rot_oval(ax, ay + 24, 44, 58, rot_ang, fill="white", sw=3.8))
        # Textured domed acorn cap sitting atop nut
        cap_x = ax + math.sin(math.radians(rot_ang)) * 34
        cap_y = ay - math.cos(math.radians(rot_ang)) * 28 + 16
        s.append(rot_oval(cap_x, cap_y, 52, 28, rot_ang, fill="white", sw=3.6))
        # Crosshatch lines inside acorn cap
        s.append(rot_oval(cap_x, cap_y, 32, 14, rot_ang, fill="none", sw=2.2))

    # Four Huge Scalloped Multi-Lobe Heraldic Oak Leaves Radiating Around Central Medallion!
    for side in (-1, 1):
        for ly, tilt in ((424, -18), (574, 22)):
            leaf_pts = [
                (cx + side * 32, ly),
                (cx + side * 78, ly - 58 + tilt),
                (cx + side * 124, ly - 32 + tilt),
                (cx + side * 168, ly - 64 + tilt),
                (cx + side * 224, ly - 8 + tilt),
                (cx + side * 176, ly + 46 + tilt),
                (cx + side * 128, ly + 24 + tilt),
                (cx + side * 86, ly + 56 + tilt),
            ]
            s.append(poly(leaf_pts, fill="white", sw=3.6))
            s.append(line(cx + side * 34, ly, cx + side * 204, ly - 6 + tilt, sw=2.4))

    # Central Woodland Shield Medallion & Lower Scroll Ribbon Banner (y=654..726)!
    s.append(oval(cx, 452, 86, 86, fill="white", sw=4.0))
    s.append(poly(star_pts(cx, 452, 72, 34, 8, 0), fill="white", sw=2.6))
    s.append(oval(cx, 452, 28, 28, fill="white", sw=2.8))
    s.append(rrect(108, 668, 384, 52, 12, fill="white", sw=3.8))
    for bx in (156, 228, 300, 372, 444):
        s.append(oval(bx, 694, 12, 12, fill="white", sw=2.2))
    return s


def draw_58_wisteria_hanging_bower():
    """58. Wisteria Hanging Bower Arch — weeping garden pergola draped with 5 cascading flower racemes."""
    s = []
    mandala_frame(s, 1)
    cx = 300

    # Classic Wooden Garden Pergola Trellis Columns & Curved Arched Lattice Overhead!
    for px in (94, 506):
        s.append(rrect(px - 22, 186, 44, 536, 4, fill="white", sw=3.8))
        for ry in range(236, 696, 56):
            s.append(line(px - 22, ry, px + 22, ry, sw=2.2))
    # Overhead Curved Pergola Lattice Arch Beam (y=70..236)
    arch_out = [pt(cx, 286, 216, ang) for ang in range(195, 346, 10)]
    arch_in = [pt(cx, 286, 172, ang) for ang in range(345, 194, -10)]
    s.append(poly(arch_out + arch_in, fill="white", sw=4.0))
    for ang in range(205, 340, 15):
        s.append(line(*pt(cx, 286, 172, ang), *pt(cx, 286, 216, ang), sw=2.2))

    # FIVE CASCADING SCALLOPED WISTERIA BLOSSOM RACEMES DRAPING GRACEFULLY DOWNWARD!
    racemes = [
        (158, 224, 340, 26),
        (228, 192, 434, 30),
        (300, 178, 496, 34),
        (372, 192, 434, 30),
        (442, 224, 340, 26),
    ]
    for rx, y_top, length, r_max in racemes:
        s.append(line(rx, y_top - 14, rx, y_top + length, sw=2.6))
        steps = 8
        for idx in range(steps):
            frac = idx / float(steps - 1)
            by = y_top + frac * length
            rad = r_max * (1.0 - frac * 0.65)
            # Paired weeping wisteria petals on left and right of central stem!
            s.append(oval(rx - rad * 0.52, by, rad * 0.68, rad * 0.85, fill="white", sw=2.4))
            s.append(oval(rx + rad * 0.52, by, rad * 0.68, rad * 0.85, fill="white", sw=2.4))
            s.append(oval(rx, by + rad * 0.35, rad * 0.58, rad * 0.72, fill="white", sw=2.4))

    # Calm Garden Reflecting Stepping-Stone Terrace at Bottom (y=678..728)
    s.append(rrect(72, 686, 456, 38, 8, fill="white", sw=3.6))
    return s


def draw_59_bonsai_cloud_medallion():
    """59. Bonsai Cloud-Canopy Medallion — ancient gnarled bonsai pine in ceramic pot inside moon window."""
    s = []
    mandala_frame(s, 2)
    cx, cy = 300, 386

    # Iconic Circular Japanese Moon-Window Frame (Marumado) with Wooden Lattice Sides!
    s.append(oval(cx, cy, 238, 238, fill="white", sw=4.4))
    s.append(oval(cx, cy, 214, 214, fill="white", sw=2.8))
    # Subtle rising sun disc high in upper-right moon window sky
    s.append(oval(406, 248, 38, 38, fill="white", sw=2.8))

    # Sculpted Hexagonal Japanese Ceramic Bonsai Pot Resting on Wooden Display Stand (y=514..646)!
    s.append(poly([(164, 526), (436, 526), (404, 608), (196, 608)], fill="white", sw=4.0))
    s.append(rrect(152, 514, 296, 24, 6, fill="white", sw=3.6))
    s.append(rrect(218, 552, 164, 34, 6, fill="white", sw=2.6))  # Carved pot relief panel
    s.append(rrect(134, 608, 332, 34, 6, fill="white", sw=3.8))  # Lacquered display table
    s.append(rrect(146, 642, 42, 48, 6, fill="white", sw=3.4))
    s.append(rrect(412, 642, 42, 48, 6, fill="white", sw=3.4))

    # Ancient Windswept S-Curved Gnarled Bonsai Trunk Sweeping Left Then Right!
    trunk_ctrl = [(286, 514), (242, 444), (324, 376), (256, 296), (312, 236)]
    s.append(ribbon(trunk_ctrl, [32, 24, 20, 14, 8], fill="white", sw=4.0))
    # Secondary spreading branches reaching left & right
    s.append(ribbon([(264, 412), (176, 376)], [14, 8], fill="white", sw=3.4))
    s.append(ribbon([(316, 356), (416, 326)], [14, 8], fill="white", sw=3.4))

    # FIVE LAYERED SCALLOPED CLOUD-PRUNED BONSAI PINE FOLIAGE PADS!
    pads = [
        (174, 364, 78, 34),
        (414, 324, 82, 36),
        (246, 276, 86, 36),
        (324, 224, 96, 40),
        (366, 404, 68, 30),
    ]
    for px, py, rx, ry in pads:
        s.append(oval(px, py, rx, ry, fill="white", sw=3.6))
        # Scalloped pine-needle tuft arcs inside each foliage cloud
        for off_x in (-rx * 0.45, 0, rx * 0.45):
            s.append(oval(px + off_x, py - ry * 0.25, rx * 0.34, ry * 0.56, fill="white", sw=2.4))
    return s


def draw_60_wildflower_herbarium_grid():
    """60. Pressed Wildflower Herbarium Grid — 2x2 botanical specimen frames united by a central bee seal."""
    s = []
    mandala_frame(s, 0)
    cx, cy = 300, 400

    # Four Distinct Rectangular Botanical Herbarium Specimen Plates (2x2 Grid)!
    panels = [
        (68, 76, 218, 308, "tulip"),
        (314, 76, 218, 308, "poppy"),
        (68, 416, 218, 308, "bell"),
        (314, 416, 218, 308, "daisy"),
    ]
    for px, py, pw, ph, kind in panels:
        s.append(rrect(px, py, pw, ph, 12, fill="white", sw=3.8))
        s.append(rrect(px + 14, py + 14, pw - 28, ph - 28, 8, fill="white", sw=2.2))
        mx, my = px + pw * 0.5, py + ph * 0.44
        # Botanical stem & twin leaves in every specimen panel
        s.append(line(mx, py + ph - 28, mx, my + 24, sw=3.2))
        s.append(lotus_petal_curved(mx, py + ph - 66, 4, 76, -135, 18, fill="white", sw=2.6))
        s.append(lotus_petal_curved(mx, py + ph - 66, 4, 76, -45, 18, fill="white", sw=2.6))
        if kind == "tulip":
            for off in (-24, 0, 24):
                s.append(lotus_petal_curved(mx, my + 34, 8, 108, -90 + off, 20, fill="white", sw=3.0))
        elif kind == "poppy":
            for k in range(4):
                bx, by = pt(mx, my, 38, k * 90 + 45)
                s.append(oval(bx, by, 42, 42, fill="white", sw=3.0))
            s.append(oval(mx, my, 24, 24, fill="white", sw=2.8))
        elif kind == "bell":
            for off_x, by in ((-38, my + 12), (38, my + 12), (0, my - 36)):
                s.append(poly([(mx + off_x - 28, by + 34), (mx + off_x - 16, by - 22), (mx + off_x + 16, by - 22), (mx + off_x + 28, by + 34)], fill="white", sw=2.8))
                s.append(oval(mx + off_x, by + 38, 10, 10, fill="white", sw=2.2))
        elif kind == "daisy":
            for k in range(12):
                s.append(petal_poly(mx, my, 20, 74, k * 30, 11, bulge=0.55, fill="white", sw=2.4))
            s.append(oval(mx, my, 24, 24, fill="white", sw=2.8))

    # Central Linking Botanical Wax Seal Medallion Joining All 4 Plates (300, 400)!
    s.append(oval(cx, cy, 62, 62, fill="white", sw=4.0))
    s.append(poly(star_pts(cx, cy, 50, 24, 8, 22.5), fill="white", sw=2.6))
    s.append(oval(cx, cy, 20, 20, fill="white", sw=2.6))
    return s


# =============================================================================
# 61–70: PEACOCK PLUMES & BUTTERFLY SYMMETRY
# =============================================================================

def draw_61_imperial_peacock_fan():
    """61. Imperial Peacock Tail Fan — wide semicircular fan of 11 eye-feathers behind regal peacock crest."""
    s = []
    mandala_frame(s, 1)
    cx, cy = 300, 566

    # OUTER ROW: 9 Towering Radiating Peacock Tail Plumes Fanning 160 Degrees Across Upper Page!
    for k in range(9):
        ang = -166 + k * 19
        r_tip = 372 if k == 4 else (344 if k in (3, 5) else (296 if k in (2, 6) else (246 if k in (1, 7) else 204)))
        s.append(line(cx, cy, *pt(cx, cy, r_tip - 24, ang), sw=2.6))
        ex, ey = pt(cx, cy, r_tip, ang)
        # Keep strictly inside frame bounds
        if 82 <= ex <= 518 and 92 <= ey <= 680:
            s.append(rot_oval(ex, ey, 30, 42, ang + 90, fill="white", sw=3.4))
            s.append(rot_oval(ex, ey, 19, 28, ang + 90, fill="white", sw=2.6))
            s.append(rot_oval(ex, ey, 10, 14, ang + 90, fill="white", sw=2.4))

    # INNER ROW: 7 Intermediate Peacock Eye-Feathers Filling Mid-Fan!
    for k in range(7):
        ang = -156 + k * 22
        r_mid = 216 if k == 3 else (206 if k in (2, 4) else 184)
        ex, ey = pt(cx, cy, r_mid, ang)
        s.append(rot_oval(ex, ey, 28, 38, ang + 90, fill="white", sw=3.2))
        s.append(rot_oval(ex, ey, 16, 22, ang + 90, fill="white", sw=2.4))
        s.append(oval(ex, ey, 8, 8, fill="white", sw=2.2))

    # Regal Sculpted Peacock Body, Graceful Curved Neck & Crowned Head Centered Below Fan!
    s.append(oval(cx, 584, 72, 92, fill="white", sw=4.2))
    # Layered breast scallop feathers
    for bx in (266, 300, 334):
        s.append(oval(bx, 594, 24, 28, fill="white", sw=2.4))
    s.append(oval(cx, 636, 34, 34, fill="white", sw=2.6))
    # Graceful upright peacock neck & royal head
    s.append(rrect(278, 434, 44, 108, 22, fill="white", sw=3.8))
    s.append(oval(cx, 424, 34, 34, fill="white", sw=3.8))
    # Crown aigrette plumes on peacock head
    for off in (-26, 0, 26):
        px, py = pt(cx, 396, 44, -90 + off)
        s.append(line(cx, 396, px, py, sw=2.4))
        s.append(oval(px, py, 8, 8, fill="white", sw=2.4))
    # Sculpted curved beak & twin peacock eyes
    s.append(poly([(cx, 428), (cx + 12, 456), (cx - 12, 456)], fill="white", sw=2.6))
    s.append(oval(cx - 14, 418, 6, 6, fill="white", sw=2.2))
    s.append(oval(cx + 14, 418, 6, 6, fill="white", sw=2.2))
    # Ornate pedestal perch bar below
    s.append(rrect(126, 682, 348, 34, 10, fill="white", sw=3.8))
    return s


def draw_62_swallowtail_monarch_mandala():
    """62. Swallowtail Monarch Mandala — gigantic spread-wing butterfly filled with stained-glass cells."""
    s = []
    mandala_frame(s, 3)
    cx = 300

    # MONUMENTAL SYMMETRICAL SPREAD-WING SWALLOWTAIL BUTTERFLY Filling Full Page (y=96..704)!
    for side in (-1, 1):
        # Sweeping Upper Forewing Reaching Outer Top Corners!
        fore_ctrl = [
            (cx + side * 14, 326), (cx + side * 124, 152), (cx + side * 238, 118),
            (cx + side * 246, 246), (cx + side * 192, 386), (cx + side * 16, 404),
        ]
        s.append(poly(catmull_open(fore_ctrl, 5), fill="white", sw=4.4))
        # Stained-glass monarch wing veins & scalloped margin cells inside forewing!
        for tx, ty in ((214, 168), (226, 238), (192, 316)):
            s.append(line(cx + side * 22, 344, cx + side * tx, ty, sw=2.8))
            s.append(oval(cx + side * (tx - 18), ty + 10, 18, 18, fill="white", sw=2.4))
        s.append(oval(cx + side * 116, 268, 44, 32, fill="white", sw=2.8))

        # Scalloped Lower Hindwing with Iconic Long Swallowtail Streamer Dropping to y=686!
        hind_ctrl = [
            (cx + side * 16, 408), (cx + side * 188, 418), (cx + side * 196, 544),
            (cx + side * 134, 608), (cx + side * 124, 696), (cx + side * 88, 692),
            (cx + side * 92, 602), (cx + side * 36, 566), (cx + side * 16, 466),
        ]
        s.append(poly(catmull_open(hind_ctrl, 4), fill="white", sw=4.4))
        # Glowing hindwing eyespot mandala + radial veins
        s.append(oval(cx + side * 114, 514, 42, 42, fill="white", sw=3.2))
        s.append(oval(cx + side * 114, 514, 22, 22, fill="white", sw=2.4))
        s.append(line(cx + side * 22, 434, cx + side * 156, 466, sw=2.6))

        # Graceful Curling Clubbed Butterfly Antennae Reaching Top!
        ant_ctrl = [(cx + side * 10, 266), (cx + side * 38, 178), (cx + side * 76, 124)]
        s.extend(open_curve(ant_ctrl, sw=3.2, steps=4))
        s.append(oval(cx + side * 78, 122, 10, 10, fill="white", sw=2.6))

    # Segmented Butterfly Head, Thorax & Tapered Striped Abdomen Down Center Spine!
    s.append(oval(cx, 286, 24, 24, fill="white", sw=3.8))
    s.append(oval(cx, 356, 28, 48, fill="white", sw=3.8))
    s.append(oval(cx, 486, 22, 96, fill="white", sw=3.8))
    for ay in (428, 462, 496, 530):
        s.append(line(cx - 18, ay, cx + 18, ay, sw=2.4))
    return s


def draw_63_twin_dragonflies_halo():
    """63. Twin Kissing Dragonflies Halo — 4 slender crystal-winged dragonflies in X-formation."""
    s = []
    mandala_frame(s, 0)
    cx, cy = 300, 400

    # Outer Water-Ripple Circle Connecting All Four Diagonal Dragonflies
    s.append(oval(cx, cy, 238, 238, fill="white", sw=3.8))
    s.append(oval(cx, cy, 214, 214, fill="white", sw=2.4))

    # FOUR SLENDER LONG-TAILED DRAGONFLIES FLYING INWARD ALONG THE 4 DIAGONALS (45/135/225/315)!
    for k in range(4):
        ang = k * 90 + 45
        # Segmented slender dragonfly abdomen stretching from outer rim r=212 -> thorax r=104
        for idx, (r_seg, w_seg) in enumerate(((196, 9), (168, 11), (140, 13), (112, 18))):
            sx, sy = pt(cx, cy, r_seg, ang)
            s.append(rot_oval(sx, sy, 16, w_seg, ang, fill="white", sw=2.8))
        # Large faceted dragonfly head facing inward toward central lotus
        hx, hy = pt(cx, cy, 86, ang)
        s.append(oval(hx, hy, 18, 18, fill="white", sw=3.2))
        # Pair of long diaphanous swept dragonfly wings spreading perpendicularly!
        tx, ty = pt(cx, cy, 112, ang)
        for side in (-1, 1):
            w_ang1 = ang + side * 72
            w_ang2 = ang + side * 104
            wx1, wy1 = pt(tx, ty, 64, w_ang1)
            wx2, wy2 = pt(tx, ty, 52, w_ang2)
            s.append(rot_oval(wx1, wy1, 56, 16, w_ang1, fill="white", sw=2.8))
            s.append(rot_oval(wx2, wy2, 46, 14, w_ang2, fill="white", sw=2.6))

    # Four Cardinal Water-Reed Blossoms Between the Dragonflies
    for k in range(4):
        ang = k * 90
        s.append(lotus_petal_curved(cx, cy, 108, 204, ang, 16, fill="white", sw=3.0))

    # Central Pond Jewel Blossom Where All 4 Dragonflies Meet!
    s.append(oval(cx, cy, 64, 64, fill="white", sw=3.8))
    s.append(poly(star_pts(cx, cy, 52, 24, 8, 0), fill="white", sw=2.6))
    s.append(oval(cx, cy, 20, 20, fill="white", sw=2.6))
    return s


def draw_64_luna_moth_crescent_totem():
    """64. Luna Moth Crescent Totem — nocturnal long-tailed luna moth between crescent crown & crystals."""
    s = []
    mandala_frame(s, 2)
    cx = 300

    # UPPER CELESTIAL CRESCENT CROWN & RADIANT STAR Floating Above Moth (y=72..224)!
    top_out = [pt(cx, 174, 126, ang) for ang in range(200, 341, 12)]
    top_in = [pt(cx, 204, 108, ang) for ang in range(334, 205, -12)]
    s.append(poly(top_out + top_in, fill="white", sw=3.8))
    s.append(poly(star_pts(cx, 134, 34, 14, 8, 0), fill="white", sw=2.8))

    # NOCTURNAL LUNA MOTH WITH BROAD LUNATE WINGS & LONG TWISTING STREAMER TAILS (y=224..646)!
    for side in (-1, 1):
        # Sweeping crescent-shaped luna forewing
        fore = catmull_open([
            (cx + side * 16, 266), (cx + side * 124, 212), (cx + side * 242, 232),
            (cx + side * 224, 348), (cx + side * 144, 404), (cx + side * 16, 376),
        ], 4)
        s.append(poly(fore, fill="white", sw=4.2))
        # Iconic circular luna-moth translucent eyespot on forewing!
        s.append(oval(cx + side * 142, 306, 34, 34, fill="white", sw=3.2))
        s.append(oval(cx + side * 142, 306, 16, 16, fill="white", sw=2.4))

        # Rounded hindwing tapering into iconic long curving luna moth ribbon tail!
        hind = catmull_open([
            (cx + side * 16, 382), (cx + side * 156, 396), (cx + side * 164, 512),
            (cx + side * 106, 566), (cx + side * 128, 668), (cx + side * 92, 662),
            (cx + side * 66, 554), (cx + side * 18, 488),
        ], 4)
        s.append(poly(hind, fill="white", sw=4.2))
        s.append(oval(cx + side * 98, 468, 24, 24, fill="white", sw=2.8))

        # Feathery fern-like moth antennae
        s.append(lotus_petal_curved(cx + side * 14, 244, 4, 64, -90 + side * 38, 16, fill="white", sw=2.6))

    # Plush Moth Body Down Center + Hanging Quartz Crystal Pendant Dropping to Bottom (y=564..732)!
    s.append(oval(cx, 266, 26, 22, fill="white", sw=3.6))
    s.append(oval(cx, 356, 34, 78, fill="white", sw=4.0))
    s.append(line(cx, 434, cx, 574, sw=3.0))
    s.append(poly([(cx, 574), (cx + 38, 646), (cx, 732), (cx - 38, 646)], fill="white", sw=3.6))
    s.append(line(cx, 574, cx, 732, sw=2.4))
    return s


def draw_65_scarab_winged_solar():
    """65. Scarab Winged Solar Medallion — royal Egyptian winged scarab holding solar disc aloft."""
    s = []
    mandala_frame(s, 1)
    cx = 300

    # Radiant Egyptian Solar Sun-Disc Held Aloft Between Scarab's Forelegs (cy=158)!
    s.append(oval(cx, 158, 78, 78, fill="white", sw=4.2))
    s.append(oval(cx, 158, 56, 56, fill="white", sw=2.8))
    s.append(poly(star_pts(cx, 158, 48, 22, 12, 0), fill="white", sw=2.4))
    # Twin protective uraeus rays cradling the solar orb
    for side in (-1, 1):
        s.append(ribbon([(cx + side * 32, 314), (cx + side * 88, 256), (cx + side * 86, 178)], [12, 10, 6], fill="white", sw=3.2))

    # MONUMENTAL HORIZONTAL MULTI-TIER EGYPTIAN FALCON WINGS Spanning x=56..544 (y=286..496)!
    for side in (-1, 1):
        # Upper primary wing shoulder bar
        wing_bar = [(cx + side * 56, 314), (cx + side * 246, 276), (cx + side * 242, 326), (cx + side * 56, 366)]
        s.append(poly(wing_bar, fill="white", sw=4.0))
        # Row of 6 crisp stepped Egyptian temple wing feathers beneath each wing bar!
        for k in range(6):
            fx = cx + side * (86 + k * 28)
            y_top = 356 - k * 8
            f_len = 134 - k * 8
            s.append(rrect(fx - 13, y_top, 26, f_len, 10, fill="white", sw=3.0))
            s.append(line(fx, y_top + 12, fx, y_top + f_len - 12, sw=1.8))

    # Sculpted Royal Egyptian Scarab Beetle Centered Between Wings (y=286..544)!
    s.append(oval(cx, 324, 58, 46, fill="white", sw=4.0))  # Pronotum collar
    s.append(oval(cx, 444, 68, 96, fill="white", sw=4.2))  # Ribbed elytra wing-shell
    s.append(line(cx, 356, cx, 540, sw=3.4))
    for side in (-1, 1):
        s.append(line(cx + side * 28, 368, cx + side * 28, 524, sw=2.4))

    # Lower Sacred Egyptian Shen Ring & Lotus Cartouche Below Scarab (y=566..724)!
    s.append(oval(cx, 636, 56, 56, fill="white", sw=4.0))
    s.append(oval(cx, 636, 32, 32, fill="white", sw=2.8))
    s.append(rrect(168, 686, 264, 34, 8, fill="white", sw=3.8))
    return s


def draw_66_honeycomb_queen_bee():
    """66. Honeycomb Queen Bee Crest — ornate geometric queen bee atop a vertical diamond honeycomb."""
    s = []
    mandala_frame(s, 0)
    cx = 300

    # Vertical Diamond-Arranged Honeycomb Matrix Behind Queen Bee (9 Crisp Hex Cells)!
    hex_coords = [
        (300, 128), (222, 174), (378, 174),
        (144, 220), (456, 220),
        (144, 580), (456, 580),
        (222, 626), (378, 626), (300, 672),
    ]
    for hx, hy in hex_coords:
        s.append(poly(reg_poly(hx, hy, 44, 6, 0), fill="white", sw=3.4))
        s.append(poly(reg_poly(hx, hy, 26, 6, 0), fill="white", sw=2.2))

    # Four Sweeping Veined Translucent Queen-Bee Wings Spreading Wide Left & Right!
    for side in (-1, 1):
        # Upper broad forewing
        s.append(rot_oval(cx + side * 144, 314, 118, 52, side * -22, fill="white", sw=4.0))
        s.append(line(cx + side * 38, 348, cx + side * 238, 276, sw=2.6))
        s.append(line(cx + side * 74, 336, cx + side * 198, 324, sw=2.2))
        # Lower companion hindwing
        s.append(rot_oval(cx + side * 116, 424, 86, 38, side * 18, fill="white", sw=3.8))
        s.append(line(cx + side * 38, 396, cx + side * 184, 444, sw=2.4))

    # Royal Geometric Queen Bee Head, Crowned Thorax & Bold Striped Abdomen!
    # Tiny golden royal crown atop bee head
    s.append(poly([(272, 226), (264, 186), (286, 206), (300, 176), (314, 206), (336, 186), (328, 226)], fill="white", sw=3.0))
    s.append(oval(cx, 256, 36, 32, fill="white", sw=3.8))
    s.append(oval(cx - 24, 252, 12, 18, fill="white", sw=2.8))
    s.append(oval(cx + 24, 252, 12, 18, fill="white", sw=2.8))
    # Plush geometric thorax with diamond emblem
    s.append(oval(cx, 356, 56, 64, fill="white", sw=4.2))
    s.append(poly([(cx, 318), (cx + 28, 356), (cx, 394), (cx - 28, 356)], fill="white", sw=2.6))
    # Bold horizontally striped teardrop bee abdomen (y=414..606)!
    s.append(oval(cx, 504, 62, 102, fill="white", sw=4.2))
    for sy, sw_half in ((448, 52), (484, 60), (520, 58), (556, 46)):
        s.append(line(cx - sw_half, sy, cx + sw_half, sy, sw=3.4))
    return s


def draw_67_phoenix_tail_plume():
    """67. Phoenix Tail Feather Plume — soaring vertical trio of flame-eye plumes in oval frame."""
    s = []
    mandala_frame(s, 2)
    cx = 300

    # Tall Decorative Scalloped Oval Frame Backing the Soaring Plumes
    s.append(oval(cx, 400, 232, 326, fill="white", sw=3.8))
    s.append(oval(cx, 400, 210, 304, fill="white", sw=2.4))

    # THREE MONUMENTAL LAYERED S-CURVED PHOENIX FLAME-EYE FEATHER PLUMES!
    # Left & Right curving side plumes + Central towering flame plume
    plumes = [
        ([(cx, 686), (218, 564), (168, 412), (176, 256)], 176, 236, -16),
        ([(cx, 686), (382, 564), (432, 412), (424, 256)], 424, 236, 16),
        ([(cx, 686), (274, 524), (326, 366), (300, 152)], 300, 152, 0),
    ]
    for ctrl, tx, ty, rot_ang in plumes:
        s.append(ribbon(ctrl, [14, 18, 14, 8], fill="white", sw=3.6))
        # Sweeping flame barbules fanning out along each plume shaft!
        for idx in (1, 2):
            px, py = ctrl[idx]
            for side in (-1, 1):
                s.append(lotus_petal_curved(px, py, 6, 78, -90 + side * 48 + rot_ang, 16, fill="white", sw=2.6))
        # Radiant flame-eye teardrop jewel at top of each phoenix plume!
        s.append(rot_oval(tx, ty, 44, 68, rot_ang, fill="white", sw=3.8))
        s.append(rot_oval(tx, ty, 28, 46, rot_ang, fill="white", sw=2.8))
        s.append(rot_oval(tx, ty, 13, 22, rot_ang, fill="white", sw=2.4))

    # Ornate Clasp Crest Tying All Three Phoenix Plumes at Base (300, 654)!
    s.append(poly([(226, 656), (300, 608), (374, 656), (300, 704)], fill="white", sw=3.8))
    s.append(oval(cx, 656, 24, 24, fill="white", sw=2.8))
    return s


def draw_68_hummingbird_nectar_mandala():
    """68. Hummingbird Nectar Mandala — two mirrored hovering hummingbirds sipping a central trumpet lily."""
    s = []
    mandala_frame(s, 1)
    cx = 300

    # Central Tall Ornate Trumpet-Lily Nectar Chalice Rising From Base (y=196..718)!
    s.append(ribbon([(cx, 718), (cx, 444)], [16, 12], fill="white", sw=3.6))
    for side in (-1, 1):
        s.append(lotus_petal_curved(cx, 626, 8, 128, -90 + side * 56, 20, fill="white", sw=3.0))
    # Flared trumpet blossom cup at (300, 344)
    s.append(poly([(272, 464), (218, 314), (300, 266), (382, 314), (328, 464)], fill="white", sw=4.0))
    for off in (-32, 0, 32):
        s.append(lotus_petal_curved(cx, 318, 14, 152 if off == 0 else 124, -90 + off, 18, fill="white", sw=3.2))
    s.append(oval(cx, 324, 34, 34, fill="white", sw=3.2))

    # TWO MIRRORED HOVERING HUMMINGBIRDS SIPPING NECTAR FROM LEFT & RIGHT!
    for side in (-1, 1):
        # Needle-thin hummingbird beak reaching straight into the central flower!
        s.append(poly([(cx + side * 52, 326), (cx + side * 124, 314), (cx + side * 124, 330)], fill="white", sw=3.0))
        # Rounded hummingbird head & glowing eye
        s.append(oval(cx + side * 144, 318, 28, 24, fill="white", sw=3.6))
        s.append(oval(cx + side * 136, 314, 7, 7, fill="white", sw=2.2))
        # Sleek curving hummingbird torso & fanned notched tail!
        body_ctrl = [(cx + side * 156, 336), (cx + side * 186, 404), (cx + side * 144, 496)]
        s.append(ribbon(body_ctrl, [26, 34, 18], fill="white", sw=3.8))
        # Fanned geometric tail feathers
        for t_off in (-22, 0, 22):
            s.append(lotus_petal_curved(cx + side * 144, 488, 6, 88, 90 + side * 26 + t_off, 12, fill="white", sw=2.8))
        # Sweeping upright humming-speed primary & secondary wings reaching top corners!
        w_ctrl1 = [(cx + side * 164, 348), (cx + side * 204, 228), (cx + side * 196, 124)]
        w_ctrl2 = [(cx + side * 170, 366), (cx + side * 212, 290), (cx + side * 208, 206)]
        s.append(ribbon(w_ctrl1, [22, 26, 8], fill="white", sw=3.6))
        s.append(ribbon(w_ctrl2, [18, 22, 6], fill="white", sw=3.2))
    return s


def draw_69_four_butterfly_kaleidoscope():
    """69. Four-Butterfly Kaleidoscope Cross — 4 ornate butterflies flying inward toward a jewel blossom."""
    s = []
    mandala_frame(s, 3)
    cx, cy = 300, 400

    # Four Ornate Butterflies Flying Inward From Top, Bottom, Left & Right!
    for k in range(4):
        ang = k * 90 - 90
        # Butterfly body axis pointing inward from r=224 -> r=104
        bx, by = pt(cx, cy, 162, ang)
        s.append(rot_oval(bx, by, 54, 14, ang, fill="white", sw=3.4))
        # Large sculpted paired forewings & hindwings spreading symmetrically around each butterfly!
        for side in (-1, 1):
            w1x, w1y = pt(bx, by, 56, ang + side * 74)
            w2x, w2y = pt(bx, by, 44, ang + side * 124)
            s.append(rot_oval(w1x, w1y, 58, 36, ang + side * 66, fill="white", sw=3.4))
            s.append(rot_oval(w1x, w1y, 32, 18, ang + side * 66, fill="white", sw=2.4))
            s.append(rot_oval(w2x, w2y, 44, 28, ang + side * 124, fill="white", sw=3.2))
            s.append(oval(w2x, w2y, 14, 14, fill="white", sw=2.2))

    # Four Diagonal Corner Floral Rosettes Filling the 4 Outer Corners!
    for qx, qy in ((114, 134), (486, 134), (114, 666), (486, 666)):
        s.append(oval(qx, qy, 46, 46, fill="white", sw=3.2))
        s.append(poly(star_pts(qx, qy, 38, 18, 6, 0), fill="white", sw=2.4))
        s.append(oval(qx, qy, 14, 14, fill="white", sw=2.2))

    # Central Radiant 8-Petal Garden Nectar Blossom Anchoring the Kaleidoscope!
    s.append(oval(cx, cy, 94, 94, fill="white", sw=4.0))
    for k in range(8):
        s.append(lotus_petal_curved(cx, cy, 26, 88, k * 45 + 22.5, 18, fill="white", sw=2.8))
    s.append(oval(cx, cy, 30, 30, fill="white", sw=3.0))
    return s


def draw_70_owl_wing_nocturnal_crest():
    """70. Owl-Wing Nocturnal Crest — symmetrical spread great-owl wings & wise geometric owl mask."""
    s = []
    mandala_frame(s, 0)
    cx = 300

    # Majestic Symmetrical Outspread Layered Owl Wings Sweeping Full Width (y=124..544)!
    for side in (-1, 1):
        # Sweeping wing silhouette
        wing = catmull_open([
            (cx + side * 44, 256), (cx + side * 138, 126), (cx + side * 244, 168),
            (cx + side * 246, 344), (cx + side * 184, 488), (cx + side * 66, 514), (cx + side * 44, 344),
        ], 4)
        s.append(poly(wing, fill="white", sw=4.4))
        # Individual layered primary flight feathers along lower wing edge!
        for k in range(5):
            fx = cx + side * (94 + k * 34)
            fy = 376 - k * 34
            s.append(rot_oval(fx, fy + 48, 20, 68, side * (-12 + k * 7), fill="white", sw=2.8))
        # Upper covert scalloped shoulder feathers
        for sx, sy in ((114, 246), (168, 224), (208, 268)):
            s.append(oval(cx + side * sx, sy, 26, 26, fill="white", sw=2.4))

    # Iconic Wise Geometric Great-Horned Owl Head & Scalloped Chest Shield Centered!
    # Pointed ear tufts crowning owl head (y=114..196)
    for side in (-1, 1):
        s.append(poly([(cx + side * 28, 198), (cx + side * 78, 114), (cx + side * 66, 214)], fill="white", sw=3.6))
    s.append(oval(cx, 256, 86, 76, fill="white", sw=4.2))
    # Huge Symmetrical Mandala Owl Spectacle Eye Discs!
    for side in (-1, 1):
        ex = cx + side * 38
        s.append(oval(ex, 254, 34, 34, fill="white", sw=3.4))
        s.append(oval(ex, 254, 18, 18, fill="white", sw=2.8))
        s.append(oval(ex, 254, 7, 7, fill="#111111", sw=0))
    # Crisp diamond beak
    s.append(poly([(cx, 268), (cx + 16, 298), (cx, 324), (cx - 16, 298)], fill="white", sw=3.2))

    # Scalloped Owl Breast Shield + Claws Gripping Carved Branch & Hanging Star!
    s.append(oval(cx, 444, 84, 124, fill="white", sw=4.2))
    for row_y in (386, 434, 482):
        for dx in (-36, 0, 36):
            s.append(oval(cx + dx, row_y, 22, 22, fill="white", sw=2.4))
    # Horizontal branch perch + fanned tail below
    s.append(rrect(74, 566, 452, 28, 12, fill="white", sw=3.8))
    for k in range(5):
        s.append(rrect(236 + k * 26, 594, 24, 114 if k == 2 else (96 if k in (1, 3) else 76), 10, fill="white", sw=3.0))
    return s


# =============================================================================
# 71–75: OCEAN SHELLS & WAVE WHEELS (PART 2A)
# =============================================================================

def draw_71_golden_ratio_nautilus():
    """71. Golden Ratio Nautilus Shell — monumental logarithmic chambered nautilus with curved septa."""
    s = []
    mandala_frame(s, 3)

    # Corner Coral & Wave Medallions Framing the Monumental Nautilus Shell
    for wy in (124, 686):
        s.extend(open_curve([(68, wy), (184, wy - 18), (300, wy + 16), (416, wy - 18), (532, wy)], sw=2.8, steps=5))
    for bx, by, br in ((104, 174, 22), (496, 174, 18), (104, 626, 20), (496, 626, 24)):
        s.append(oval(bx, by, br, br, fill="white", sw=2.8))
        s.append(oval(bx, by, br * 0.45, br * 0.45, fill="white", sw=2.0))

    # MONUMENTAL LOGARITHMIC CHAMBERED NAUTILUS SHELL SPIRAL Centered Boldly on Canvas!
    scx, scy = 286, 424
    outer_pts = []
    for step in range(46):
        deg = -25 + step * (390.0 / 45.0)
        rad = math.radians(deg)
        r = 56 * math.exp(0.0040 * (deg + 25))
        r = min(r, 236)
        outer_pts.append((scx + r * math.cos(rad), scy + r * math.sin(rad)))
    aperture_close = [(scx + 56 * math.cos(math.radians(-25)), scy + 56 * math.sin(math.radians(-25)))]
    s.append(poly(outer_pts + aperture_close, fill="white", sw=4.6))

    # Inner Logarithmic Spiral Whorl Continuing Into Deep Shell Eye!
    inner_spiral = []
    for step in range(36):
        deg = -25 + step * (360.0 / 35.0)
        rad = math.radians(deg)
        r = 22 * math.exp(0.0040 * (deg + 25))
        inner_spiral.append((scx + r * math.cos(rad), scy + r * math.sin(rad)))
    s.extend(open_curve(inner_spiral, sw=3.4, steps=3))

    # Curved Pearlescent Septa Chamber Walls Dividing the Nautilus Into Clean Flood-Fillable Chambers!
    for step in range(3, 44, 3):
        deg = -25 + step * (390.0 / 45.0)
        r_out = min(234, 56 * math.exp(0.0040 * (deg + 25)))
        r_in = 22 * math.exp(0.0040 * (deg + 25)) if deg < 335 else 56 * math.exp(0.0040 * (deg - 335))
        p_in = pt(scx, scy, r_in, deg)
        p_mid = pt(scx, scy, (r_in + r_out) * 0.52, deg - 9)
        p_out = pt(scx, scy, r_out, deg)
        s.extend(open_curve([p_in, p_mid, p_out], sw=3.0, steps=4))
        # Place pearl dot strictly midway between consecutive septa walls (deg - 13 deg back into prior chamber)
        if r_out - r_in > 64 and step <= 42:
            mx, my = pt(scx, scy, (r_in + r_out) * 0.54, deg - 17)
            if 76 <= mx <= 524 and 140 <= my <= 650:
                s.append(oval(mx, my, 12, 12, fill="white", sw=2.4))

    # Central Tight Nautilus Umbilicus Spiral Eye
    s.append(oval(scx, scy, 30, 30, fill="white", sw=3.4))
    s.append(oval(scx, scy, 13, 13, fill="white", sw=2.4))
    return s


def draw_72_great_wave_seigaiha():
    """72. Great Wave Seigaiha Medallion — curling Japanese tsunami crest over scalloped seigaiha tiers."""
    s = []
    mandala_frame(s, 0)
    cx, cy = 300, 396

    # Monumental Circular Japanese Woodblock Print Medallion (r=238)!
    s.append(oval(cx, cy, 238, 238, fill="white", sw=4.4))
    # Distant Sacred Snow-Capped Mount Fuji & Rising Red Sun Disc in Upper Right!
    s.append(oval(406, 256, 42, 42, fill="white", sw=3.2))
    s.append(poly([(256, 466), (366, 306), (414, 306), (514, 466)], fill="white", sw=3.4))
    s.append(poly([(338, 348), (366, 306), (414, 306), (442, 348), (414, 336), (390, 354), (366, 336)], fill="white", sw=2.8))

    # DRAMATIC HOKUSAI-STYLE CURLING GREAT WAVE CREST Arching High Over Left Side (y=176..524)!
    wave_pts = catmull_open([
        (74, 474), (96, 314), (176, 198), (318, 178), (374, 236),
        (336, 266), (274, 246), (218, 294), (206, 386), (296, 466), (496, 474), (496, 544), (74, 544),
    ], 5)
    s.append(poly(wave_pts, fill="white", sw=4.2))
    # Foaming clawed wave crest curls & swirling spray droplets!
    for fx, fy, fr in ((346, 206, 18), (384, 248, 15), (324, 274, 14), (276, 214, 16)):
        s.append(oval(fx, fy, fr, fr, fill="white", sw=2.6))
    # Sweeping wave-trough ribbon striations inside tsunami body
    s.extend(open_curve([(98, 456), (138, 326), (214, 224), (314, 206)], sw=2.4, steps=5))
    s.extend(open_curve([(132, 482), (176, 366), (242, 268)], sw=2.4, steps=5))

    # Iconic Layered Scalloped Japanese SEIGAIHA Ocean Wave Scales Across Lower Half!
    for row_y, xs in ((518, (132, 244, 356, 468)), (576, (188, 300, 412))):
        for sx in xs:
            for r_s in (54, 38, 22):
                s.append(oval(sx, row_y, r_s, r_s, fill="white", sw=2.8))

    # Outer Clean Ring Recutting Framing Margin + Top & Bottom Japanese Crest Bars
    s.append(oval(cx, cy, 238, 238, fill="none", sw=4.4))
    for by in (102, 696):
        s.append(rrect(156, by - 22, 288, 44, 18, fill="white", sw=3.4))
        s.append(oval(cx, by, 16, 16, fill="white", sw=2.4))
    return s


def draw_73_five_arm_crown_starfish():
    """73. Five-Arm Crown Starfish Reef — giant sculpted 5-armed embossed sea star over coral wheel."""
    s = []
    mandala_frame(s, 2)
    cx, cy = 300, 408

    # Radiating Branching Reef Coral Fan Backdrop Behind the Starfish!
    for k in range(10):
        ang = k * 36 + 18
        p1 = pt(cx, cy, 88, ang)
        p2 = pt(cx, cy, 174, ang)
        p3 = pt(cx, cy, 226, ang - 8)
        p4 = pt(cx, cy, 226, ang + 8)
        s.append(ribbon([p1, p2, p3], [10, 8, 5], fill="white", sw=2.8))
        s.append(ribbon([p2, p4], [8, 5], fill="white", sw=2.8))

    # GIANT SCULPTED FIVE-ARMED CROWN STARFISH Filling Canvas (r=238)!
    arm_pts = []
    for k in range(5):
        a_tip = k * 72 - 90
        a_val = a_tip + 36
        arm_pts.append(pt(cx, cy, 236, a_tip))
        arm_pts.append(pt(cx, cy, 134, a_tip + 16))
        arm_pts.append(pt(cx, cy, 86, a_val))
        arm_pts.append(pt(cx, cy, 134, a_val + 20))
    s.append(poly(arm_pts, fill="white", sw=4.4))

    # Embossed Raised Calcified Bead Ridges Running Down Every Starfish Arm!
    for k in range(5):
        ang = k * 72 - 90
        s.append(line(cx, cy, *pt(cx, cy, 218, ang), sw=3.2))
        for r_b, sz in ((74, 16), (118, 14), (156, 12), (188, 9)):
            bx, by = pt(cx, cy, r_b, ang)
            s.append(oval(bx, by, sz, sz, fill="white", sw=2.6))
        # Twin flanking pearl dots along each starfish arm shoulder
        for off in (-14, 14):
            fx, fy = pt(cx, cy, 118, ang + off)
            s.append(oval(fx, fy, 9, 9, fill="white", sw=2.2))

    # Central Pentagonal Reef Jewel Core
    s.append(poly(reg_poly(cx, cy, 48, 5, -90), fill="white", sw=3.6))
    s.append(oval(cx, cy, 22, 22, fill="white", sw=2.8))
    return s


def draw_74_twin_seahorse_coral_crest():
    """74. Twin Seahorse Coral Crest — two mirrored regal seahorses facing a central giant pearl shell."""
    s = []
    mandala_frame(s, 1)
    cx = 300

    # Symmetrical Tall Ocean Kelp & Coral Arch Framing Both Seahorses (y=86..716)!
    s.append(oval(cx, 400, 232, 316, fill="white", sw=3.6))
    s.append(oval(cx, 400, 212, 296, fill="white", sw=2.2))

    # TWO MIRRORED REGAL SEAHORSES FACING EACH OTHER WITH CURLED TAILS (Left & Right)!
    for side in (-1, 1):
        # Graceful S-curved seahorse body + tightly coiled lower tail!
        body_ctrl = [
            (cx + side * 78, 224), (cx + side * 124, 246), (cx + side * 168, 356),
            (cx + side * 144, 466), (cx + side * 98, 566), (cx + side * 148, 636), (cx + side * 188, 594),
        ]
        s.append(ribbon(body_ctrl, [26, 22, 42, 34, 20, 14, 8], fill="white", sw=4.0))
        # Iconic tubular seahorse snout reaching inward toward central pearl!
        s.append(rrect(cx + side * 26 - (44 if side < 0 else 0), 214, 44, 18, 6, fill="white", sw=3.2))
        # Crowned spiny crest & glowing seahorse eye
        s.append(oval(cx + side * 96, 218, 12, 12, fill="white", sw=2.4))
        for c_off in (-28, 0, 28):
            s.append(lotus_petal_curved(cx + side * 116, 202, 2, 34, -90 + side * 42 + c_off, 14, fill="white", sw=2.4))
        # Fluttering dorsal fin on seahorse back
        s.append(lotus_petal_curved(cx + side * 176, 368, 4, 58, 0 if side > 0 else 180, 28, fill="white", sw=2.8))
        # Armored horizontal belly rings
        for ry in (326, 366, 406, 446):
            s.append(line(cx + side * 124, ry, cx + side * 184, ry, sw=2.2))

    # Central Floating Giant Scallop Pearl Orb & Crown Trident Between Both Seahorses!
    s.append(oval(cx, 396, 62, 62, fill="white", sw=4.0))
    s.append(oval(cx, 396, 38, 38, fill="white", sw=2.8))
    s.append(poly(star_pts(cx, 396, 28, 12, 8, 0), fill="white", sw=2.2))
    # Lower fluted coral shell pedestal uniting both seahorse tails
    for k in range(5):
        s.append(lotus_petal_curved(cx, 676, 10, 118, -138 + k * 24, 12, fill="white", sw=2.8))
    return s


def draw_75_spiral_conch_seafoam():
    """75. Spiral Conch & Seafoam Scroll — tall architectural triton conch spire with Baroque waves."""
    s = []
    mandala_frame(s, 3)
    cx = 300

    # Symmetrical Baroque Curling Seafoam Wave Scrolls Flanking Both Sides of Tall Conch!
    for side in (-1, 1):
        for wy in (214, 412, 608):
            w_ctrl = [
                (cx + side * 88, wy + 24), (cx + side * 174, wy + 12),
                (cx + side * 224, wy - 28), (cx + side * 186, wy - 56), (cx + side * 156, wy - 26),
            ]
            s.append(ribbon(w_ctrl, [14, 18, 14, 10, 6], fill="white", sw=3.0))
            s.append(oval(cx + side * 174, wy - 24, 16, 16, fill="white", sw=2.4))

    # MONUMENTAL TALL VERTICAL TRITON CONCH SHELL SPIRE (y=76..724)!
    # Stepped tapering spiral whorls descending from pointed apex (300, 76) down to broad flaring lip!
    whorls = [
        (126, 34, 34),
        (178, 56, 42),
        (244, 82, 52),
        (324, 112, 64),
    ]
    # Sharp conch pinnacle tip
    s.append(poly([(cx, 72), (cx + 28, 124), (cx - 28, 124)], fill="white", sw=3.6))
    for wy, rx, ry in whorls:
        s.append(oval(cx, wy, rx, ry, fill="white", sw=4.0))
        # Diagonal sculpted shell ridges across each whorl
        for dx in (-rx * 0.45, 0, rx * 0.45):
            s.append(line(cx + dx, wy - ry * 0.72, cx + dx + 14, wy + ry * 0.72, sw=2.4))

    # Broad Flared Conch Body Whorl & Ornate Pearlescent Aperture Opening (y=366..722)!
    body = catmull_open([
        (184, 368), (134, 466), (176, 616), (272, 722),
        (328, 722), (424, 616), (466, 466), (416, 368),
    ], 5)
    s.append(poly(body, fill="white", sw=4.4))
    # Fluted scalloped lip teeth & inner pearlescent opening oval
    s.append(oval(cx, 534, 96, 134, fill="white", sw=3.6))
    s.append(oval(cx, 534, 64, 96, fill="white", sw=2.8))
    for k in range(8):
        s.append(petal_poly(cx, 534, 24, 62, k * 45, 16, bulge=0.55, fill="white", sw=2.2))
    s.append(oval(cx, 534, 22, 22, fill="white", sw=2.6))
    return s


PART_2A_ITEMS = [
    ("Crown of Laurel Victory Wreath", "Botanical Lace & Nature Wreaths", draw_51_laurel_victory_wreath),
    ("Art Nouveau Iris Archway", "Botanical Lace & Nature Wreaths", draw_52_art_nouveau_iris_archway),
    ("Four-Seasons Tree of Life", "Botanical Lace & Nature Wreaths", draw_53_four_seasons_tree_of_life),
    ("Fern Frond Spiral Herbarium", "Botanical Lace & Nature Wreaths", draw_54_fern_frond_spiral),
    ("Pomegranate Royal Tapestry", "Botanical Lace & Nature Wreaths", draw_55_pomegranate_royal_tapestry),
    ("Pressed Sunflower Seed Burst", "Botanical Lace & Nature Wreaths", draw_56_pressed_sunflower_burst),
    ("Acorn & Oak Leaf Crest", "Botanical Lace & Nature Wreaths", draw_57_acorn_oak_leaf_crest),
    ("Wisteria Hanging Bower Arch", "Botanical Lace & Nature Wreaths", draw_58_wisteria_hanging_bower),
    ("Bonsai Cloud-Canopy Medallion", "Botanical Lace & Nature Wreaths", draw_59_bonsai_cloud_medallion),
    ("Pressed Wildflower Herbarium Grid", "Botanical Lace & Nature Wreaths", draw_60_wildflower_herbarium_grid),
    ("Imperial Peacock Tail Fan", "Peacock Plumes & Butterfly Symmetry", draw_61_imperial_peacock_fan),
    ("Swallowtail Monarch Mandala", "Peacock Plumes & Butterfly Symmetry", draw_62_swallowtail_monarch_mandala),
    ("Twin Kissing Dragonflies Halo", "Peacock Plumes & Butterfly Symmetry", draw_63_twin_dragonflies_halo),
    ("Luna Moth Crescent Totem", "Peacock Plumes & Butterfly Symmetry", draw_64_luna_moth_crescent_totem),
    ("Scarab Winged Solar Medallion", "Peacock Plumes & Butterfly Symmetry", draw_65_scarab_winged_solar),
    ("Honeycomb Queen Bee Crest", "Peacock Plumes & Butterfly Symmetry", draw_66_honeycomb_queen_bee),
    ("Phoenix Tail Feather Plume", "Peacock Plumes & Butterfly Symmetry", draw_67_phoenix_tail_plume),
    ("Hummingbird Nectar Mandala", "Peacock Plumes & Butterfly Symmetry", draw_68_hummingbird_nectar_mandala),
    ("Four-Butterfly Kaleidoscope Cross", "Peacock Plumes & Butterfly Symmetry", draw_69_four_butterfly_kaleidoscope),
    ("Owl-Wing Nocturnal Crest", "Peacock Plumes & Butterfly Symmetry", draw_70_owl_wing_nocturnal_crest),
    ("Golden Ratio Nautilus Shell", "Ocean Shells & Wave Wheels", draw_71_golden_ratio_nautilus),
    ("Great Wave Seigaiha Medallion", "Ocean Shells & Wave Wheels", draw_72_great_wave_seigaiha),
    ("Five-Arm Crown Starfish Reef", "Ocean Shells & Wave Wheels", draw_73_five_arm_crown_starfish),
    ("Twin Seahorse Coral Crest", "Ocean Shells & Wave Wheels", draw_74_twin_seahorse_coral_crest),
    ("Spiral Conch & Seafoam Scroll", "Ocean Shells & Wave Wheels", draw_75_spiral_conch_seafoam),
]
