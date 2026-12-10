#!/usr/bin/env python3
"""
Medium Bundle 17: Rainforest Life & Jungle Canopy — Part 2A (Drawings 51-75)
Categories:
  51-60: Waterfalls & Canopy Bridges
  61-70: Amazon River Life
  71-75: Chameleons & Reptiles (first 5)

Every drawing is hand-crafted with unique silhouette, pose, and clean flood-fill regions.
All non-frame shapes stay cleanly inside x=36..564, y=36..764.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle17_part1a import _bird_eye, _fern_frond, _frog_eye, _hibiscus, _jungle_leaf
from bundle_uniqueness import (
    arc,
    cloud_scroll,
    crescent_moon_poly,
    line,
    lotus_blossom,
    open_curve,
    oval,
    page_frame,
    poly,
    reg_poly,
    ribbon,
    rot_oval,
    rrect,
    smooth_poly,
    star_pts,
)


def _chameleon_spiral_tail(s, bx, by, dir_x=-1, r0=44, sw=3.2):
    """Distinctive multi-turn chameleon coiled spiral tail (flood-fillable outer disc + spiral line)."""
    cx = bx + dir_x * (r0 + 10)
    cy = by + 18
    s.append(oval(cx, cy, r0, r0, fill="white", sw=sw))
    pts = []
    for k in range(34):
        t = k / 33.0
        ang = t * 4.2 * math.pi
        rad = r0 * (1.0 - t * 0.85)
        pts.append((cx + dir_x * math.cos(ang) * rad, cy + math.sin(ang) * rad))
    for i in range(len(pts) - 1):
        s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=max(2.2, sw - 0.6)))


def _river_wave_band(s, y, amp=14, crests=4, sw=2.8):
    """Horizontal undulating Amazon river wave line."""
    pts = []
    steps = crests * 4
    for i in range(steps + 1):
        x = 54 + (492.0 * i / steps)
        wy = y + math.sin(i * math.pi * 0.5) * amp
        pts.append((x, wy))
    s.extend(open_curve(pts, sw=sw, steps=3))


# ===========================================================================
# CATEGORY 6: WATERFALLS & CANOPY BRIDGES (51 - 60)
# ===========================================================================

def draw_51_emerald_jungle_waterfall():
    s = []
    page_frame(s, "double")
    # Rising sun & fluffy rainforest sky clouds at top
    s.append(oval(300, 118, 46, 46, fill="white", sw=3.2))
    cloud_scroll(s, 142, 134, scale=0.82, sw=2.6)
    cloud_scroll(s, 458, 134, scale=0.82, sw=2.6)
    # Stepped mossy cliffs left & right framing the central twin-tier waterfall
    s.append(poly([(48, 636), (48, 224), (174, 214), (218, 266), (196, 396), (226, 454), (186, 616)], fill="white", sw=3.8))
    s.append(poly([(552, 636), (552, 224), (426, 214), (382, 266), (404, 396), (374, 454), (414, 616)], fill="white", sw=3.8))
    # Upper waterfall curtain
    s.append(rrect(218, 224, 164, 174, 8, fill="white", sw=3.4))
    for x in (248, 282, 318, 352):
        s.append(line(x, 236, x, 384, sw=2.2))
    # Mid-cliff mossy ledge & splash cloud
    s.append(oval(300, 404, 108, 34, fill="white", sw=3.4))
    # Lower wider waterfall curtain
    s.append(rrect(204, 424, 192, 196, 8, fill="white", sw=3.6))
    for x in (234, 266, 300, 334, 366):
        s.append(line(x, 438, x, 604, sw=2.4))
    # Foaming splash pool clouds at base
    for cx, cy, rx, ry in ((224, 616, 48, 28), (300, 622, 62, 34), (376, 616, 48, 28)):
        s.append(oval(cx, cy, rx, ry, fill="white", sw=3.2))
    # Turquoise pool ripples
    s.append(oval(300, 686, 218, 44, fill="white", sw=3.4))
    s.append(oval(300, 686, 134, 22, fill="white", sw=2.2))
    # Broad tropical fronds framing cliff edges
    _jungle_leaf(s, 72, 214, 186, 152, width=26, veins=2)
    _jungle_leaf(s, 528, 214, 414, 152, width=26, veins=2)
    _jungle_leaf(s, 72, 666, 174, 586, width=28, veins=3)
    _jungle_leaf(s, 528, 666, 426, 586, width=28, veins=3)
    return s


def draw_52_lotus_pool_cascade():
    s = []
    page_frame(s, "arch")
    # Wide gentle curtain waterfall spanning upper half
    s.append(poly([(56, 386), (56, 196), (544, 196), (544, 386)], fill="white", sw=3.6))
    for x in range(96, 514, 42):
        s.append(line(x, 206, x, 376, sw=2.2))
    # Overhanging lush foliage bush canopy along top waterfall rim
    for cx, cy, r in ((118, 174, 56), (218, 156, 64), (324, 156, 64), (424, 166, 62), (496, 184, 46)):
        s.append(oval(cx, cy, r, r * 0.72, fill="white", sw=3.2))
    # Splash foam line at cascade base
    for x in range(92, 518, 52):
        s.append(oval(x, 392, 36, 20, fill="white", sw=2.8))
    # Foreground tranquil pond with stepping stones & 3 blooming Lotus flowers!
    s.append(oval(156, 514, 88, 34, fill="white", sw=3.2))
    s.append(oval(444, 504, 88, 34, fill="white", sw=3.2))
    s.append(oval(300, 626, 118, 42, fill="white", sw=3.4))
    lotus_blossom(s, 156, 496, scale=0.88, sw=3.0)
    lotus_blossom(s, 444, 486, scale=0.88, sw=3.0)
    lotus_blossom(s, 300, 604, scale=1.12, sw=3.4)
    # Smooth mossy stepping stones on bottom corners
    s.append(oval(118, 696, 56, 28, fill="white", sw=3.4))
    s.append(oval(482, 696, 56, 28, fill="white", sw=3.4))
    _fern_frond(s, 66, 636, 174, 678, pairs=4, span=20)
    _fern_frond(s, 534, 636, 426, 678, pairs=4, span=20)
    return s


def draw_53_sunlit_canopy_falls():
    s = []
    page_frame(s, "clean")
    # Background rainbow arc spanning behind a sunlit jungle waterfall!
    for r in (212, 186, 160):
        s.append(arc(300, 294, r, r * 0.82, 180, 180, sw=2.8))
    # Sparkling central waterfall ribbon dropping into ravine
    s.append(rrect(246, 214, 108, 496, 8, fill="white", sw=3.4))
    for x in (272, 300, 328):
        s.append(line(x, 228, x, 694, sw=2.2))
    # Left & right steep canyon cliffs
    s.append(poly([(48, 738), (48, 256), (174, 296), (226, 536), (196, 738)], fill="white", sw=3.8))
    s.append(poly([(552, 738), (552, 256), (426, 296), (374, 536), (404, 738)], fill="white", sw=3.8))
    # Iconic SWINGING ROPE CANOPY SUSPENSION BRIDGE arching across the ravine!
    # Wooden anchor posts left & right
    s.append(rrect(76, 306, 26, 136, 6, fill="white", sw=3.6))
    s.append(rrect(498, 306, 26, 136, 6, fill="white", sw=3.6))
    # Top hand-rope & lower deck cable (graceful catenary sag!)
    s.extend(open_curve([(98, 326), (218, 386), (300, 404), (382, 386), (502, 326)], sw=3.4))
    s.append(ribbon([(98, 412), (218, 474), (300, 492), (382, 474), (502, 412)], [11, 12, 12, 12, 11], fill="white", sw=3.6))
    # Vertical rope hangers & wooden bridge planks
    for k in range(1, 10):
        t = k / 10.0
        x = 98 + (404.0 * t)
        sag = 4.0 * t * (1.0 - t) * 78.0
        s.append(line(x, 326 + sag, x, 412 + sag, sw=2.4))
        s.append(rrect(x - 10, 404 + sag, 20, 16, 3, fill="white", sw=2.4))
    # Splash mist at bottom of ravine
    for cx in (244, 300, 356):
        s.append(oval(cx, 696, 48, 28, fill="white", sw=3.2))
    # Hanging vines & palm fronds at top corners
    _jungle_leaf(s, 68, 246, 166, 186, width=24, veins=2)
    _jungle_leaf(s, 532, 246, 434, 186, width=24, veins=2)
    return s


def draw_54_hidden_lagoon_waterfall():
    s = []
    page_frame(s, "double")
    # Dramatic stone cave-grotto archway framing a secret sunlit jungle lagoon!
    # Secret sunlit sky & central slender waterfall seen through cave opening
    s.append(oval(300, 186, 44, 44, fill="white", sw=3.0))
    s.append(rrect(264, 246, 72, 306, 8, fill="white", sw=3.4))
    for x in (284, 300, 316):
        s.append(line(x, 256, x, 544, sw=2.0))
    # Circular crystal lagoon inside the cave
    s.append(oval(300, 616, 204, 78, fill="white", sw=3.4))
    s.append(oval(300, 616, 134, 44, fill="white", sw=2.4))
    s.append(oval(300, 562, 58, 24, fill="white", sw=3.0))
    # Left cave wall & rocky arch curving over top
    left_cave = [
        (48, 738), (48, 62), (300, 62), (300, 118),
        (196, 146), (138, 246), (126, 412), (168, 566), (118, 738),
    ]
    s.append(poly(left_cave, fill="white", sw=3.8))
    right_cave = [
        (552, 738), (552, 62), (300, 62), (300, 118),
        (404, 146), (462, 246), (474, 412), (432, 566), (482, 738),
    ]
    s.append(poly(right_cave, fill="white", sw=3.8))
    # Hanging stalactite vines dripping from upper cave arch
    for vx, vy, length in ((194, 146, 98), (242, 126, 72), (358, 126, 76), (406, 146, 102)):
        s.extend(open_curve([(vx, vy), (vx - 6, vy + length * 0.5), (vx + 4, vy + length)], sw=2.6))
        _jungle_leaf(s, vx, vy + length * 0.6, vx + (24 if vx < 300 else -24), vy + length * 0.85, width=14, veins=1, sw=2.2)
    # Glowing lagoon blossoms framing bottom foreground
    _hibiscus(s, 118, 666, r=36)
    _hibiscus(s, 482, 666, r=36)
    return s


def draw_55_misty_rainforest_gorge():
    s = []
    page_frame(s, "corners")
    # Deep V-shaped misty rainforest gorge with zigzagging multi-step cascade!
    # Distant misty mountains & drifting cloud puffs
    s.append(poly([(48, 276), (174, 156), (300, 224), (426, 144), (552, 276)], fill="white", sw=3.2))
    cloud_scroll(s, 298, 126, scale=0.88, sw=2.6)
    # Left & right steep V-gorge canyon cliffs
    s.append(poly([(48, 738), (48, 236), (264, 314), (176, 486), (288, 626), (174, 738)], fill="white", sw=3.8))
    s.append(poly([(552, 738), (552, 236), (336, 314), (424, 486), (312, 626), (426, 738)], fill="white", sw=3.8))
    # Zigzagging 3-tier waterfall cascade flowing through the gorge!
    s.append(poly([(264, 306), (336, 306), (384, 444), (218, 444)], fill="white", sw=3.4))
    s.append(poly([(204, 474), (396, 474), (324, 608), (274, 608)], fill="white", sw=3.4))
    s.append(poly([(246, 636), (354, 636), (414, 736), (186, 736)], fill="white", sw=3.4))
    for x in (284, 316):
        s.append(line(x, 318, x, 434, sw=2.0))
        s.append(line(x, 488, x, 594, sw=2.0))
        s.append(line(x, 650, x, 726, sw=2.0))
    # Misty gorge clouds billowing between cascade ledges
    cloud_scroll(s, 174, 456, scale=0.72, sw=2.6)
    cloud_scroll(s, 426, 456, scale=0.72, sw=2.6)
    cloud_scroll(s, 300, 626, scale=0.85, sw=2.8)
    # Lush cliff-edge palm fronds & small perched rainforest bird on upper-left ledge
    _jungle_leaf(s, 86, 256, 176, 196, width=22, veins=2)
    _jungle_leaf(s, 514, 256, 424, 196, width=22, veins=2)
    s.append(oval(144, 254, 18, 26, fill="white", sw=3.0))
    s.append(smooth_poly([(156, 240), (192, 236), (186, 254), (156, 254)], fill="white", sw=2.8))
    return s


def draw_56_twin_palm_cascade():
    s = []
    page_frame(s, "scroll")
    # Bubbling lower forest waterfall brook with round mossy boulders
    s.append(poly([(186, 366), (414, 366), (446, 636), (154, 636)], fill="white", sw=3.4))
    for x in (232, 276, 324, 368):
        s.append(line(x, 382, x, 614, sw=2.2))
    # Round mossy boulders flanking brook base
    for bx, by, rx, ry in ((128, 636, 72, 46), (472, 636, 72, 46), (224, 678, 56, 32), (376, 678, 56, 32)):
        s.append(oval(bx, by, rx, ry, fill="white", sw=3.6))
    # TWO TALL LEANING TROPICAL PALM TREES curving inward & crossing gracefully overhead!
    s.append(ribbon([(104, 616), (138, 444), (218, 286), (344, 186)], [22, 18, 15, 11], fill="white", sw=3.8))
    s.append(ribbon([(496, 616), (462, 444), (382, 286), (256, 186)], [22, 18, 15, 11], fill="white", sw=3.8))
    # Palm trunk ring segments
    for k in range(1, 6):
        t = k / 6.0
        s.append(line(104 + 210 * t - 12, 616 - 410 * t - 6, 104 + 210 * t + 14, 616 - 410 * t + 8, sw=2.2))
        s.append(line(496 - 210 * t - 14, 616 - 410 * t + 8, 496 - 210 * t + 12, 616 - 410 * t - 6, sw=2.2))
    # Coconuts & radiating palm frond crowns at top of both trees!
    for cx, cy in ((344, 186), (256, 186)):
        for ang_deg in (-155, -110, -65, -20, 25, 155):
            rad = math.radians(ang_deg)
            tx = max(56, min(544, cx + math.cos(rad) * 116))
            ty = max(56, min(744, cy + math.sin(rad) * 96))
            _jungle_leaf(s, cx, cy, tx, ty, width=18, veins=1, sw=2.6)
        s.append(oval(cx - 10, cy + 16, 12, 12, fill="white", sw=2.6))
        s.append(oval(cx + 10, cy + 16, 12, 12, fill="white", sw=2.6))
    # Stream ripples at bottom center
    s.append(oval(300, 712, 92, 16, fill="white", sw=2.6))
    return s


def draw_57_orchid_cliff_falls():
    s = []
    page_frame(s, "double")
    # Diagonal terraced waterfall flowing from upper-left to lower-right!
    s.append(poly([(56, 176), (218, 176), (242, 336), (78, 336)], fill="white", sw=3.4))
    s.append(poly([(164, 366), (344, 366), (376, 526), (196, 526)], fill="white", sw=3.4))
    s.append(poly([(284, 556), (484, 556), (526, 718), (244, 718)], fill="white", sw=3.4))
    for x in (114, 156, 194):
        s.append(line(x, 192, x + 14, 324, sw=2.2))
    for x in (224, 266, 308):
        s.append(line(x, 382, x + 14, 514, sw=2.2))
    for x in (334, 386, 438):
        s.append(line(x, 572, x + 14, 704, sw=2.2))
    # Splash foam ledges between terraces
    s.append(oval(178, 352, 86, 26, fill="white", sw=3.2))
    s.append(oval(296, 542, 96, 28, fill="white", sw=3.2))
    # Overhanging right-side orchid cliff & lush orchid sprays!
    s.append(poly([(336, 72), (546, 72), (546, 466), (434, 424), (366, 286)], fill="white", sw=3.8))
    # Three giant cascading tropical cliff orchids
    for ox, oy, sc in ((412, 166, 1.1), (476, 286, 1.0), (414, 386, 0.92)):
        for ang_deg in (-90, -18, 54, 126, 198):
            rad = math.radians(ang_deg)
            s.append(rot_oval(ox + math.cos(rad) * 28 * sc, oy + math.sin(rad) * 28 * sc,
                              26 * sc, 15 * sc, ang_deg, fill="white", sw=2.8))
        s.append(oval(ox, oy + 4, 15 * sc, 15 * sc, fill="white", sw=2.8))
    # Lower-left cliff bank & jungle fern
    s.append(poly([(54, 444), (166, 486), (226, 728), (54, 728)], fill="white", sw=3.8))
    _fern_frond(s, 72, 686, 196, 566, pairs=5, span=24)
    return s


def draw_58_sacred_jungle_spring():
    s = []
    page_frame(s, "medallion")
    # Ancient carved Mayan mossy stone temple fountain wall!
    s.append(rrect(126, 156, 348, 314, 14, fill="white", sw=4.0))
    # Carved geometric stone cornice border & sun medallion face spout!
    s.append(rrect(146, 174, 308, 42, 6, fill="white", sw=3.0))
    for x0 in (164, 224, 284, 344, 404):
        s.append(poly(reg_poly(x0, 195, 14, 4, 0), fill="white", sw=2.4))
    # Central carved stone jaguar-sun mask pouring crystal spring water!
    s.append(oval(300, 314, 78, 76, fill="white", sw=3.8))
    s.append(oval(272, 294, 16, 14, fill="white", sw=2.8))
    s.append(oval(328, 294, 16, 14, fill="white", sw=2.8))
    s.append(rrect(274, 336, 52, 34, 10, fill="white", sw=3.2))
    # Sparkling spring water jet arcing straight down from stone mouth into basin!
    s.append(ribbon([(300, 366), (300, 566)], [22, 32], fill="white", sw=3.4))
    for x in (288, 300, 312):
        s.append(line(x, 376, x, 556, sw=2.0))
    # Stepped circular sacred stone water basin below!
    s.append(oval(300, 586, 186, 56, fill="white", sw=3.8))
    s.append(oval(300, 586, 144, 38, fill="white", sw=2.8))
    s.append(oval(300, 566, 56, 22, fill="white", sw=2.8))
    s.append(rrect(134, 616, 332, 64, 14, fill="white", sw=3.8))
    # Hanging jungle vines & ferns reclaiming the ancient sacred spring
    _jungle_leaf(s, 146, 156, 86, 246, width=22, veins=2)
    _jungle_leaf(s, 454, 156, 514, 246, width=22, veins=2)
    _hibiscus(s, 146, 466, r=32)
    _hibiscus(s, 454, 466, r=32)
    return s


def draw_59_crystal_canopy_stream():
    s = []
    page_frame(s, "clean")
    # Tall segmented jungle bamboo stalks framing left & right
    for bx in (86, 126, 474, 514):
        s.append(rrect(bx - 12, 74, 24, 654, 6, fill="white", sw=3.2))
        for y in range(154, 694, 96):
            s.append(line(bx - 14, y, bx + 14, y, sw=3.2))
        _jungle_leaf(s, bx, 174, bx + (54 if bx < 300 else -54), 126, width=16, veins=1, sw=2.4)
        _jungle_leaf(s, bx, 316, bx + (56 if bx < 300 else -56), 274, width=16, veins=1, sw=2.4)
    # Winding S-curve rainforest stream meandering from horizon down to foreground!
    stream = [
        (256, 176), (344, 176), (394, 306), (336, 466),
        (446, 616), (434, 738), (166, 738), (224, 594),
        (174, 454), (276, 314),
    ]
    s.append(smooth_poly(stream, fill="white", sw=3.6))
    # Sparkling S-curve water flow lines
    s.extend(open_curve([(300, 196), (334, 306), (246, 456), (334, 616), (300, 722)], sw=2.2))
    # Charming ARCHED BAMBOO FOOTBRIDGE crossing right over the stream mid-page!
    s.append(ribbon([(136, 444), (224, 376), (300, 358), (376, 376), (464, 444)], [16, 18, 18, 18, 16], fill="white", sw=3.8))
    s.extend(open_curve([(136, 374), (224, 312), (300, 294), (376, 312), (464, 374)], sw=3.4))
    for x, y_top, y_bot in ((156, 364, 434), (226, 312, 376), (300, 294, 358), (374, 312, 376), (444, 364, 434)):
        s.append(line(x, y_top, x, y_bot, sw=3.0))
    # Smooth mossy river stepping stones in foreground stream
    for sx, sy, rx, ry in ((256, 636, 36, 20), (356, 666, 42, 22), (242, 704, 32, 16)):
        s.append(oval(sx, sy, rx, ry, fill="white", sw=3.0))
    return s


def draw_60_amazon_mist_waterfall():
    s = []
    page_frame(s, "double")
    # Dramatic flat-topped South American Tepui plateau mesa (Angel Falls style!)
    mesa = [(64, 306), (118, 166), (482, 166), (536, 306), (546, 566), (54, 566)]
    s.append(poly(mesa, fill="white", sw=3.8))
    # Distant sky sun & soaring birds above mesa
    s.append(oval(300, 108, 42, 42, fill="white", sw=3.0))
    for bx, by in ((166, 106), (434, 114)):
        s.append(arc(bx - 16, by, 16, 10, 180, 180, sw=2.4))
        s.append(arc(bx + 16, by, 16, 10, 180, 180, sw=2.4))
    # FOUR PARALLEL SILVERY WATERFALL RIBBONS plummeting off the flat mesa!
    for x, w in ((154, 42), (236, 54), (326, 48), (414, 38)):
        s.append(rrect(x, 174, w, 404, 6, fill="white", sw=3.2))
        s.append(line(x + w * 0.5, 186, x + w * 0.5, 566, sw=2.0))
    # Billowing rainforest mist cloud bank across the base of the falls!
    for cx, cy, sc in ((146, 566, 0.96), (300, 586, 1.15), (454, 566, 0.96)):
        cloud_scroll(s, cx, cy, scale=sc, sw=3.2)
    # Lush Amazon canopy palm treetops emerging across the bottom foreground!
    for cx, cy in ((118, 706), (236, 696), (364, 696), (482, 706)):
        for ang_deg in (-145, -110, -70, -35):
            rad = math.radians(ang_deg)
            _jungle_leaf(s, cx, cy, cx + math.cos(rad) * 78, cy + math.sin(rad) * 72, width=16, veins=1, sw=2.6)
    return s


# ===========================================================================
# CATEGORY 7: AMAZON RIVER LIFE (61 - 70)
# ===========================================================================

def draw_61_pink_river_dolphin_leap():
    s = []
    page_frame(s, "double")
    # Rolling Amazon river waves across bottom third
    _river_wave_band(s, 578, amp=16, crests=4, sw=3.4)
    _river_wave_band(s, 646, amp=14, crests=4, sw=3.0)
    _river_wave_band(s, 706, amp=12, crests=4, sw=2.6)
    # Rising sun & tropical sky clouds
    s.append(oval(134, 146, 46, 46, fill="white", sw=3.2))
    cloud_scroll(s, 434, 144, scale=0.88, sw=2.6)
    # Graceful Amazon Pink River Dolphin (Boto) leaping dynamically in a high arch!
    # Tail flukes splashing up from waves on left
    flukes = [
        (146, 486), (86, 476), (68, 526), (132, 536),
        (114, 594), (166, 584), (186, 514),
    ]
    s.append(smooth_poly(flukes, fill="white", sw=3.6))
    # Arched sleek dolphin torso with distinctive bulbous melon forehead & long slender beak!
    body = [
        (156, 486), (166, 366), (242, 266), (346, 254),
        (434, 306), (464, 356), (528, 412), (512, 434),
        (434, 396), (376, 386), (294, 396), (226, 444), (184, 504),
    ]
    s.append(smooth_poly(body, fill="white", sw=4.0))
    # Subtle belly stripe & dorsal ridge fin
    s.extend(open_curve([(236, 414), (324, 362), (424, 376)], sw=2.4))
    s.append(smooth_poly([(276, 256), (318, 224), (356, 256)], fill="white", sw=3.2))
    # Broad paddle pectoral flippers (signature of Amazon River Dolphins!)
    s.append(rot_oval(364, 418, 54, 24, 44, fill="white", sw=3.4))
    s.append(rot_oval(414, 424, 44, 20, 62, fill="white", sw=3.2))
    # Friendly smiling mouth & expressive dolphin eye
    s.extend(open_curve([(434, 366), (484, 396), (516, 418)], sw=2.4))
    _bird_eye(s, 418, 336, r=9)
    # Sparkling splash water droplets orbiting the leap!
    for dx, dy in ((128, 386), (218, 214), (398, 218), (496, 314), (476, 504)):
        s.append(smooth_poly([(dx, dy - 14), (dx + 9, dy + 4), (dx, dy + 14), (dx - 9, dy + 4)], fill="white", sw=2.4))
    return s


def draw_62_resting_river_caiman():
    s = []
    page_frame(s, "clean")
    # Muddy Amazon riverbank & lapping water below
    s.append(ribbon([(52, 578), (284, 546), (548, 578)], [42, 46, 42], fill="white", sw=3.8))
    _river_wave_band(s, 666, amp=12, crests=4, sw=2.8)
    _river_wave_band(s, 712, amp=10, crests=4, sw=2.4)
    # Overhanging tropical palm fronds framing top
    _jungle_leaf(s, 68, 86, 224, 174, width=30, veins=3)
    _jungle_leaf(s, 532, 86, 376, 174, width=30, veins=3)
    # Side-profile Spectacled Caiman resting proudly facing right!
    # Long ridged sweeping tail curving on left
    tail = [(218, 496), (118, 486), (68, 424), (104, 366), (138, 424), (218, 444)]
    s.append(smooth_poly(tail, fill="white", sw=3.8))
    # Heavy armored torso
    body = [(196, 486), (218, 412), (344, 404), (404, 444), (386, 514), (236, 524)]
    s.append(smooth_poly(body, fill="white", sw=4.0))
    # Row of serrated armored dorsal scute ridges along back & tail!
    for sx, sy in ((136, 424), (176, 434), (226, 408), (266, 402), (306, 402), (346, 408)):
        s.append(poly([(sx - 14, sy + 6), (sx, sy - 16), (sx + 14, sy + 6)], fill="white", sw=2.8))
    # Checkered belly scale ribs for fun flood-fill coloring!
    for x in (236, 276, 316, 356):
        s.append(line(x, 456, x, 514, sw=2.2))
    s.append(line(214, 466, 384, 466, sw=2.4))
    # Sturdy clawed legs resting on bank
    for lx in (236, 356):
        s.append(ribbon([(lx, 496), (lx + 12, 546)], [16, 14], fill="white", sw=3.4))
        s.append(oval(lx + 18, 554, 22, 11, fill="white", sw=3.0))
    # Iconic long toothy caiman head & snout facing right!
    head = [(376, 444), (414, 396), (484, 412), (534, 434), (528, 474), (446, 496), (386, 494)]
    s.append(smooth_poly(head, fill="white", sw=3.8))
    # Zigzag toothy grin!
    s.extend(open_curve([(414, 466), (474, 464), (528, 456)], sw=2.8))
    for tx in (436, 462, 488, 512):
        s.append(poly([(tx - 6, 464), (tx, 480), (tx + 6, 464)], fill="white", sw=2.2))
    # Raised spectacled eye ridge!
    s.append(oval(426, 404, 18, 18, fill="white", sw=3.2))
    s.append(oval(428, 404, 7, 11, fill="#111111", sw=0))
    return s


def draw_63_amazon_dolphin_waves():
    s = []
    page_frame(s, "scroll")
    # Radiant Amazon sun overhead
    s.append(oval(300, 126, 52, 52, fill="white", sw=3.4))
    for i in range(10):
        a = math.radians(i * 36)
        s.append(line(300 + math.cos(a) * 62, 126 + math.sin(a) * 62,
                      300 + math.cos(a) * 86, 126 + math.sin(a) * 86, sw=2.4))
    # PAIR of two joyful Pink River Dolphins swimming side-by-side in arched waves!
    # Upper Dolphin leaping left-to-right
    d1 = [
        (114, 396), (146, 304), (242, 246), (344, 256),
        (414, 314), (464, 356), (452, 376), (376, 354),
        (286, 344), (196, 376), (144, 424),
    ]
    s.append(smooth_poly(d1, fill="white", sw=3.8))
    s.append(rot_oval(318, 366, 36, 16, 48, fill="white", sw=3.0))
    _bird_eye(s, 376, 306, r=8)
    s.append(poly([(114, 396), (72, 396), (86, 434), (144, 424)], fill="white", sw=3.2))
    # Lower Dolphin leaping right-to-left below!
    d2 = [
        (486, 566), (454, 474), (358, 424), (256, 434),
        (186, 488), (136, 526), (148, 546), (224, 526),
        (314, 514), (404, 544), (456, 586),
    ]
    s.append(smooth_poly(d2, fill="white", sw=3.8))
    s.append(rot_oval(282, 536, 36, 16, -48, fill="white", sw=3.0))
    _bird_eye(s, 224, 478, r=8)
    s.append(poly([(486, 566), (528, 566), (514, 604), (456, 586)], fill="white", sw=3.2))
    # Rolling concentric Amazon river waves below
    _river_wave_band(s, 616, amp=16, crests=4, sw=3.4)
    _river_wave_band(s, 676, amp=14, crests=4, sw=3.0)
    _river_wave_band(s, 724, amp=10, crests=4, sw=2.6)
    return s


def draw_64_sunbathing_jungle_gator():
    s = []
    page_frame(s, "double")
    # Smooth oval river sandbar island seen from TOP-DOWN bird's-eye view!
    s.append(oval(300, 412, 212, 296, fill="white", sw=3.6))
    s.append(oval(300, 412, 178, 256, fill="white", sw=2.2))
    # Floating water hyacinth leaves & blossoms in river corners
    _hibiscus(s, 104, 118, r=32)
    _hibiscus(s, 496, 686, r=32)
    _jungle_leaf(s, 496, 118, 434, 186, width=22, veins=2)
    _jungle_leaf(s, 104, 686, 166, 616, width=22, veins=2)
    # TOP-DOWN S-curved Black Caiman basking lengthwise on the sandbar!
    # Four splayed crocodile legs left & right
    for side in (-1, 1):
        s.append(ribbon([(300 + side * 44, 306), (300 + side * 112, 276), (300 + side * 134, 246)], [16, 13, 10], fill="white", sw=3.4))
        s.append(ribbon([(300 + side * 48, 466), (300 + side * 118, 476), (300 + side * 138, 514)], [17, 13, 10], fill="white", sw=3.4))
    # S-curved armored spine, body & sweeping tail!
    caiman_body = [
        (300, 118), (336, 156), (344, 236), (366, 336), (356, 466),
        (326, 566), (364, 646), (326, 696), (284, 636), (254, 536),
        (234, 412), (244, 286), (264, 214), (264, 156),
    ]
    s.append(smooth_poly(caiman_body, fill="white", sw=4.0))
    # Symmetrical rows of rectangular dorsal armor plates down the back!
    for y in range(256, 546, 38):
        s.append(rrect(266, y, 30, 26, 5, fill="white", sw=2.4))
        s.append(rrect(304, y, 30, 26, 5, fill="white", sw=2.4))
    # Tail chevron bands
    for y in (586, 626, 662):
        s.append(line(284, y, 344, y - 10, sw=2.4))
    # Top-down bumpy eyes & nostrils on snout
    s.append(oval(276, 214, 14, 14, fill="white", sw=3.0))
    s.append(oval(324, 214, 14, 14, fill="white", sw=3.0))
    s.append(oval(276, 214, 5, 8, fill="#111111", sw=0))
    s.append(oval(324, 214, 5, 8, fill="#111111", sw=0))
    s.append(oval(288, 136, 6, 6, fill="white", sw=2.2))
    s.append(oval(312, 136, 6, 6, fill="white", sw=2.2))
    return s


def draw_65_lotus_pond_dolphin():
    s = []
    page_frame(s, "arch")
    # Giant Victoria Amazonica upturned-rim lily pads framing the Amazon river!
    for lx, ly, rx, ry in ((146, 586, 98, 44), (454, 586, 98, 44), (166, 686, 78, 32), (434, 686, 78, 32)):
        s.append(oval(lx, ly, rx, ry, fill="white", sw=3.4))
        s.append(oval(lx, ly - 4, rx * 0.84, ry * 0.72, fill="white", sw=2.4))
    lotus_blossom(s, 146, 558, scale=0.82, sw=2.8)
    lotus_blossom(s, 454, 558, scale=0.82, sw=2.8)
    # Friendly Pink River Dolphin poking straight UP vertically out of the river, smiling!
    # Concentric splash ring around torso base
    s.append(oval(300, 566, 128, 36, fill="white", sw=3.4))
    s.append(oval(300, 566, 92, 22, fill="white", sw=2.4))
    # Upright dolphin chest & head emerging straight upward!
    body = [
        (224, 556), (218, 434), (236, 306), (266, 236),
        (300, 156), (334, 236), (364, 306), (382, 434), (376, 556),
    ]
    s.append(smooth_poly(body, fill="white", sw=4.0))
    # Outstretched waving pectoral flippers left & right!
    s.append(rot_oval(184, 444, 68, 28, -24, fill="white", sw=3.6))
    s.append(rot_oval(416, 444, 68, 28, 24, fill="white", sw=3.6))
    # Cute rounded melon forehead, smiling beak & eyes!
    s.append(oval(300, 294, 54, 46, fill="white", sw=2.8))
    _bird_eye(s, 266, 306, r=11)
    _bird_eye(s, 334, 306, r=11)
    s.append(arc(300, 344, 38, 22, 15, 150, sw=3.0))
    # Water splash droplets bursting left & right of snout!
    for dx, dy in ((204, 224), (396, 224), (176, 314), (424, 314), (244, 156), (356, 156)):
        s.append(smooth_poly([(dx, dy - 14), (dx + 9, dy + 4), (dx, dy + 14), (dx - 9, dy + 4)], fill="white", sw=2.4))
    return s


def draw_66_lily_pad_caiman():
    s = []
    page_frame(s, "clean")
    # Stealthy Amazon Caiman floating partially submerged at mid-waterline!
    # Water surface horizon line
    s.append(line(52, 466, 548, 466, sw=3.6))
    # Bumpy ridged eyes, flat snout & serrated tail tip peeking ABOVE the waterline!
    snout = [(242, 466), (264, 412), (326, 396), (386, 418), (484, 424), (524, 444), (524, 466)]
    s.append(smooth_poly(snout, fill="white", sw=4.0))
    # Prominent bulging caiman eyes watching a hovering dragonfly!
    _frog_eye(s, 308, 392, r=22)
    _frog_eye(s, 356, 396, r=20)
    # Nostril bump at snout tip
    s.append(oval(496, 434, 14, 10, fill="white", sw=2.8))
    # Serrated armored back & tail ridges peeking above water on left
    for sx, h in ((92, 26), (134, 34), (178, 38), (218, 28)):
        s.append(poly([(sx - 20, 466), (sx, 466 - h), (sx + 20, 466)], fill="white", sw=3.4))
    # Underwater submerged ripples & floating giant lily pads below waterline!
    _river_wave_band(s, 526, amp=12, crests=4, sw=2.8)
    s.append(oval(166, 616, 98, 38, fill="white", sw=3.4))
    s.append(oval(434, 626, 106, 42, fill="white", sw=3.4))
    lotus_blossom(s, 434, 598, scale=0.88, sw=3.0)
    # Hovering dragonfly right in front of caiman's eyes!
    s.append(rot_oval(396, 214, 44, 12, -20, fill="white", sw=2.8))
    s.append(rot_oval(476, 214, 44, 12, 20, fill="white", sw=2.8))
    s.append(rot_oval(404, 236, 34, 10, 14, fill="white", sw=2.6))
    s.append(rot_oval(468, 236, 34, 10, -14, fill="white", sw=2.6))
    s.append(oval(436, 246, 8, 38, fill="white", sw=3.0))
    s.append(oval(436, 202, 12, 12, fill="white", sw=2.8))
    # Overhanging reeds left
    _jungle_leaf(s, 72, 466, 118, 186, width=18, veins=1, sw=2.8)
    _jungle_leaf(s, 104, 466, 174, 246, width=18, veins=1, sw=2.8)
    return s


def draw_67_playful_river_dolphin():
    s = []
    page_frame(s, "double")
    # Underwater Amazon river world! Wavy water surface at top & river pebbles at bottom
    _river_wave_band(s, 114, amp=14, crests=4, sw=3.2)
    for px, py, rx, ry in ((128, 706, 68, 26), (256, 712, 74, 24), (398, 708, 78, 26), (502, 714, 46, 22)):
        s.append(oval(px, py, rx, ry, fill="white", sw=3.2))
    # Tall undulating underwater river plants left & right
    _jungle_leaf(s, 96, 696, 74, 412, width=22, veins=2)
    _jungle_leaf(s, 504, 696, 526, 434, width=22, veins=2)
    # Playful Pink River Dolphin swimming gracefully underwater balancing a blossom on its nose!
    s.append(smooth_poly([(124, 344), (72, 306), (86, 366), (136, 384), (96, 424), (154, 412)], fill="white", sw=3.4))
    body = [
        (136, 384), (196, 344), (304, 336), (396, 366),
        (466, 336), (476, 356), (414, 414), (318, 456),
        (218, 444), (146, 404),
    ]
    s.append(smooth_poly(body, fill="white", sw=4.0))
    s.append(rot_oval(334, 456, 48, 22, 54, fill="white", sw=3.4))
    _bird_eye(s, 384, 376, r=10)
    # Blooming tropical river flower balanced right on the tip of the dolphin's nose!
    _hibiscus(s, 474, 286, r=42)
    # Swirling underwater air bubbles!
    for bx, by, r in ((218, 236, 16), (256, 186, 12), (314, 256, 14), (344, 196, 10), (166, 274, 11)):
        s.append(oval(bx, by, r, r, fill="white", sw=2.6))
        s.append(oval(bx - r * 0.3, by - r * 0.3, 3.5, 3.5, fill="white", sw=1.8))
    # Three cute striped neon Amazon tetras swimming below!
    for fx, fy in ((186, 566), (304, 606), (414, 554)):
        s.append(oval(fx, fy, 34, 18, fill="white", sw=3.0))
        s.append(poly([(fx - 34, fy), (fx - 54, fy - 18), (fx - 54, fy + 18)], fill="white", sw=2.8))
        s.append(line(fx - 18, fy, fx + 22, fy, sw=2.2))
        s.append(oval(fx + 18, fy - 4, 4, 4, fill="#111111", sw=0))
    return s


def draw_68_mangrove_bank_caiman():
    s = []
    page_frame(s, "corners")
    # Towering Amazon Mangrove tree trunk on left with arching tangled prop-roots dipping into water!
    s.append(ribbon([(144, 58), (156, 246), (174, 424)], [48, 44, 40], fill="white", sw=4.0))
    # Arching mangrove stilt prop-roots plunging into the river!
    s.append(ribbon([(136, 396), (92, 514), (72, 656)], [18, 15, 12], fill="white", sw=3.6))
    s.append(ribbon([(166, 404), (174, 526), (164, 666)], [18, 15, 12], fill="white", sw=3.6))
    s.append(ribbon([(196, 386), (266, 486), (294, 656)], [17, 14, 12], fill="white", sw=3.6))
    s.append(ribbon([(204, 344), (354, 434), (446, 646)], [16, 13, 11], fill="white", sw=3.6))
    # Lush mangrove canopy leaves across upper half
    for tx, ty in ((276, 118), (376, 136), (476, 186), (336, 224)):
        _jungle_leaf(s, 186, 196, tx, ty, width=28, veins=2)
    # Cute Baby Caiman perched right along the broad arching mangrove root!
    s.append(rot_oval(334, 404, 78, 30, 32, fill="white", sw=3.8))
    # Curled baby tail up-left
    s.append(ribbon([(274, 366), (234, 314), (256, 266)], [12, 10, 8], fill="white", sw=3.2))
    # Cute smiling baby caiman head facing down-right
    s.append(rot_oval(418, 456, 44, 24, 24, fill="white", sw=3.6))
    _bird_eye(s, 398, 434, r=10)
    s.extend(open_curve([(404, 466), (438, 474), (456, 466)], sw=2.4))
    # Baby claws gripping root
    for cx, cy in ((314, 434), (366, 466)):
        s.append(oval(cx, cy, 12, 16, fill="white", sw=3.0))
    # River surface & ripples across bottom
    _river_wave_band(s, 656, amp=14, crests=4, sw=3.4)
    _river_wave_band(s, 708, amp=10, crests=4, sw=2.8)
    return s


def draw_69_twilight_dolphin_arc():
    s = []
    page_frame(s, "medallion")
    # HUGE glowing full moon centered in the starry Amazon night sky!
    s.append(oval(300, 276, 126, 126, fill="white", sw=3.6))
    # Subtle moon craters
    for mx, my, r in ((256, 236, 18), (344, 224, 14), (356, 294, 20), (242, 314, 12)):
        s.append(oval(mx, my, r, r, fill="white", sw=2.2))
    # Twinkling stars in upper corners
    for sx, sy, sr in ((114, 126, 15), (176, 86, 12), (434, 92, 13), (492, 142, 15)):
        s.append(poly(star_pts(sx, sy, sr, sr * 0.42, 5), fill="white", sw=2.4))
    # Silhouetted Pink River Dolphin leaping majestically RIGHT ACROSS the glowing moon!
    flukes = [(146, 444), (96, 424), (88, 474), (144, 478), (132, 524), (176, 514), (186, 464)]
    s.append(smooth_poly(flukes, fill="white", sw=3.4))
    body = [
        (166, 444), (186, 336), (256, 266), (344, 266),
        (414, 316), (476, 366), (464, 386), (394, 364),
        (314, 364), (236, 404), (184, 466),
    ]
    s.append(smooth_poly(body, fill="white", sw=4.0))
    s.append(rot_oval(346, 384, 46, 20, 48, fill="white", sw=3.4))
    _bird_eye(s, 392, 318, r=9)
    # Calm shimmering river & moon-reflection stripes below!
    s.append(line(62, 544, 538, 544, sw=3.4))
    for w, y in ((156, 586), (124, 616), (92, 646), (64, 676)):
        s.append(rrect(300 - w * 0.5, y, w, 14, 7, fill="white", sw=2.6))
    # Silhouetted riverbank palms flanking left & right
    _jungle_leaf(s, 72, 544, 136, 474, width=20, veins=1)
    _jungle_leaf(s, 528, 544, 464, 474, width=20, veins=1)
    return s


def draw_70_rainforest_river_guardian():
    s = []
    page_frame(s, "double")
    # Giant Amazon River Turtle (Arrau) swimming peacefully through river reeds & angelfish!
    # Graceful tall river reeds on left & right
    _jungle_leaf(s, 84, 728, 62, 336, width=18, veins=1)
    _jungle_leaf(s, 118, 728, 146, 412, width=18, veins=1)
    _jungle_leaf(s, 516, 728, 538, 356, width=18, veins=1)
    # River turtle swimming diagonally up-right!
    # Four webbed paddle flippers
    s.append(rot_oval(356, 326, 62, 26, -42, fill="white", sw=3.4))
    s.append(rot_oval(334, 488, 66, 28, 48, fill="white", sw=3.4))
    s.append(rot_oval(196, 366, 46, 22, -62, fill="white", sw=3.4))
    s.append(rot_oval(184, 466, 48, 22, 54, fill="white", sw=3.4))
    # Domed geometric mosaic turtle carapace shell!
    s.append(rot_oval(274, 412, 118, 96, -14, fill="white", sw=4.0))
    # Central hexagonal mosaic scutes on turtle shell for awesome flood-fill coloring!
    s.append(poly(reg_poly(274, 412, 46, 6, 15), fill="white", sw=3.0))
    for i in range(6):
        ang = math.radians(i * 60 + 15)
        s.append(line(274 + math.cos(ang) * 46, 412 + math.sin(ang) * 46,
                      274 + math.cos(ang) * 98, 412 + math.sin(ang) * 86, sw=2.6))
    # Gentle extended river turtle head & smile facing right
    s.append(ribbon([(366, 386), (424, 366), (456, 366)], [22, 18, 18], fill="white", sw=3.6))
    s.append(oval(468, 362, 34, 24, fill="white", sw=3.6))
    _bird_eye(s, 474, 354, r=8)
    s.extend(open_curve([(468, 376), (488, 376), (498, 368)], sw=2.4))
    # Pair of iconic striped Amazon Angelfish swimming above & below!
    for fx, fy, sc in ((218, 186, 1.0), (414, 596, 0.92)):
        angel = [
            (fx + 44 * sc, fy), (fx + 4 * sc, fy - 76 * sc), (fx - 26 * sc, fy - 24 * sc),
            (fx - 54 * sc, fy - 34 * sc), (fx - 38 * sc, fy), (fx - 54 * sc, fy + 34 * sc),
            (fx - 26 * sc, fy + 24 * sc), (fx + 4 * sc, fy + 76 * sc),
        ]
        s.append(poly(angel, fill="white", sw=3.2))
        s.append(line(fx + 6 * sc, fy - 56 * sc, fx + 6 * sc, fy + 56 * sc, sw=2.4))
        s.append(line(fx - 14 * sc, fy - 32 * sc, fx - 14 * sc, fy + 32 * sc, sw=2.4))
        s.append(oval(fx + 22 * sc, fy - 6 * sc, 5, 5, fill="#111111", sw=0))
    return s


# ===========================================================================
# CATEGORY 8: CHAMELEONS & REPTILES (71 - 75)
# ===========================================================================

def draw_71_spiral_tail_chameleon():
    s = []
    page_frame(s, "double")
    # Horizontal knobby jungle twig across lower-middle
    s.append(ribbon([(52, 496), (242, 474), (434, 486), (548, 466)], [16, 18, 17, 14], fill="white", sw=3.8))
    _jungle_leaf(s, 118, 486, 62, 586, width=26, veins=3)
    _jungle_leaf(s, 476, 476, 536, 376, width=26, veins=3)
    # Iconic tight multi-turn SPIRAL TAIL curled beneath the branch on left!
    _chameleon_spiral_tail(s, 176, 496, dir_x=-1, r0=52, sw=3.6)
    # Gripping mitten-like chameleon feet hugging the branch!
    s.append(ribbon([(246, 434), (242, 486)], [16, 14], fill="white", sw=3.4))
    s.append(ribbon([(366, 434), (376, 486)], [16, 14], fill="white", sw=3.4))
    s.append(oval(242, 492, 18, 12, fill="white", sw=3.0))
    s.append(oval(376, 492, 18, 12, fill="white", sw=3.0))
    # High-arched Veiled Chameleon body with bold coloring bands!
    body = [
        (166, 476), (174, 376), (242, 294), (344, 294),
        (398, 356), (394, 434), (294, 456), (196, 474),
    ]
    s.append(smooth_poly(body, fill="white", sw=4.0))
    # Vertical chameleon color-shift tiger stripes across arched back!
    for x in (226, 266, 306, 346):
        s.extend(open_curve([(x, 306), (x - 10, 374), (x + 6, 444)], sw=2.6))
    # Scalloped dorsal crest bumps along spine
    for cx, cy in ((224, 296), (264, 286), (304, 286), (344, 296)):
        s.append(oval(cx, cy, 12, 10, fill="white", sw=2.4))
    # Tall pointed Veiled Chameleon helmet casque head facing right!
    head = [
        (376, 326), (404, 214), (444, 266), (496, 336),
        (488, 396), (424, 424), (376, 412),
    ]
    s.append(smooth_poly(head, fill="white", sw=4.0))
    # Signature concentric turret chameleon eye!
    s.append(oval(434, 344, 24, 24, fill="white", sw=3.4))
    s.append(oval(434, 344, 15, 15, fill="white", sw=2.6))
    s.append(oval(438, 344, 6, 6, fill="#111111", sw=0))
    s.extend(open_curve([(418, 394), (464, 386), (492, 372)], sw=2.8))
    # Decorative jungle hibiscus & fern at bottom
    _hibiscus(s, 366, 646, r=42)
    _fern_frond(s, 72, 724, 274, 666, pairs=5, span=24)
    return s


def draw_72_striped_panther_chameleon():
    s = []
    page_frame(s, "clean")
    # Perched branch on left side
    s.append(ribbon([(52, 544), (186, 514), (294, 526)], [18, 17, 14], fill="white", sw=3.8))
    _chameleon_spiral_tail(s, 134, 536, dir_x=-1, r0=38, sw=3.4)
    # Compact Panther Chameleon leaning forward on left branch!
    body = [(118, 496), (126, 386), (196, 336), (266, 356), (284, 444), (218, 486)]
    s.append(smooth_poly(body, fill="white", sw=3.8))
    # Bold geometric diamond-band Panther Chameleon stripes!
    for x in (164, 204, 244):
        s.append(poly([(x, 346), (x + 16, 412), (x, 476), (x - 16, 412)], fill="white", sw=2.6))
    s.append(ribbon([(166, 466), (164, 518)], [14, 12], fill="white", sw=3.2))
    s.append(ribbon([(246, 456), (256, 518)], [14, 12], fill="white", sw=3.2))
    # Open-mouthed Panther Chameleon head shooting its LONG STICKY TONGUE!
    s.append(smooth_poly([(256, 356), (308, 326), (344, 366), (318, 396), (264, 412)], fill="white", sw=3.8))
    s.append(smooth_poly([(264, 412), (324, 414), (336, 444), (274, 456)], fill="white", sw=3.4))
    s.append(oval(296, 366, 18, 18, fill="white", sw=3.0))
    s.append(oval(300, 366, 6, 6, fill="#111111", sw=0))
    # SUPER-LONG SHOOTING TONGUE zapping across the page to a hovering jungle beetle!
    s.append(ribbon([(318, 404), (396, 366), (464, 306)], [9, 7, 14], fill="white", sw=3.4))
    # Surprised flying jungle beetle on right!
    s.append(rot_oval(488, 286, 28, 18, -32, fill="white", sw=3.2))
    s.append(rot_oval(468, 254, 24, 11, -68, fill="white", sw=2.6))
    s.append(rot_oval(512, 266, 24, 11, -18, fill="white", sw=2.6))
    # Motion zap lines around target
    for ang_deg in (-60, 0, 60):
        rad = math.radians(ang_deg)
        s.append(line(488 + math.cos(rad) * 42, 286 + math.sin(rad) * 42,
                      488 + math.cos(rad) * 62, 286 + math.sin(rad) * 62, sw=2.4))
    # Canopy leaves framing top & bottom
    _jungle_leaf(s, 72, 118, 224, 186, width=28, veins=3)
    _hibiscus(s, 456, 656, r=42)
    _fern_frond(s, 72, 724, 344, 678, pairs=6, span=24)
    return s


def draw_73_blossom_branch_lizard():
    s = []
    page_frame(s, "arch")
    # Diagonal flowering branch from bottom-left to mid-right
    s.append(ribbon([(66, 626), (256, 544), (434, 466), (534, 434)], [20, 18, 16, 13], fill="white", sw=3.8))
    _hibiscus(s, 118, 656, r=36)
    _hibiscus(s, 484, 514, r=36)
    # Green Basilisk Lizard perched proudly along the branch with DRAMATIC DORSAL CRESTS!
    # Extra-long banded whip tail sweeping down-left
    s.append(ribbon([(196, 514), (118, 544), (72, 486), (96, 412)], [14, 11, 8, 5], fill="white", sw=3.4))
    # Sleek agile lizard torso & clawed legs
    s.append(rot_oval(286, 444, 96, 38, -24, fill="white", sw=3.8))
    s.append(ribbon([(236, 474), (218, 544), (242, 558)], [14, 11, 9], fill="white", sw=3.2))
    s.append(ribbon([(344, 424), (356, 486), (386, 496)], [14, 11, 9], fill="white", sw=3.2))
    # Dramatic tall scalloped Basilisk sail-fin crest running along back!
    sail = [(204, 456), (218, 366), (266, 344), (318, 336), (356, 366), (356, 412)]
    s.append(smooth_poly(sail, fill="white", sw=3.4))
    for x in (238, 274, 312, 342):
        s.append(line(x, 354, x + 8, 424, sw=2.2))
    # Crested helmet Basilisk head facing right with tall rear head crest!
    head = [(356, 396), (366, 306), (396, 266), (434, 326), (484, 356), (466, 396), (384, 412)]
    s.append(smooth_poly(head, fill="white", sw=3.8))
    _bird_eye(s, 418, 356, r=10)
    # Overhead tropical foliage
    _jungle_leaf(s, 72, 134, 218, 224, width=28, veins=3)
    _jungle_leaf(s, 528, 134, 386, 214, width=28, veins=3)
    return s


def draw_74_emerald_canopy_chameleon():
    s = []
    page_frame(s, "scroll")
    # Sweeping diagonal overhead jungle vine
    s.append(ribbon([(56, 246), (242, 214), (424, 256), (544, 314)], [16, 17, 16, 14], fill="white", sw=3.8))
    _jungle_leaf(s, 118, 236, 62, 146, width=24, veins=2)
    _jungle_leaf(s, 476, 284, 536, 196, width=24, veins=2)
    # Chameleon hanging UPSIDE-DOWN beneath the vine reaching one paw toward a blooming hibiscus!
    _chameleon_spiral_tail(s, 166, 256, dir_x=-1, r0=44, sw=3.4)
    # Three feet clinging up to the vine + one front arm reaching gracefully down!
    s.append(ribbon([(236, 316), (226, 236)], [14, 12], fill="white", sw=3.2))
    s.append(ribbon([(334, 326), (344, 252)], [14, 12], fill="white", sw=3.2))
    s.append(ribbon([(366, 386), (414, 456), (424, 504)], [14, 12, 10], fill="white", sw=3.4))
    # Upside-down arched chameleon body
    body = [(174, 266), (186, 366), (266, 412), (366, 396), (394, 326), (294, 286)]
    s.append(smooth_poly(body, fill="white", sw=4.0))
    for x in (232, 276, 322):
        s.append(line(x, 298, x, 396, sw=2.6))
    # Chameleon head tilted down-right admiring the flower!
    s.append(smooth_poly([(376, 336), (446, 314), (484, 386), (444, 434), (376, 404)], fill="white", sw=3.8))
    s.append(oval(434, 376, 20, 20, fill="white", sw=3.2))
    s.append(oval(438, 380, 7, 7, fill="#111111", sw=0))
    # Giant blooming jungle hibiscus rising from bottom-right!
    s.append(ribbon([(476, 736), (464, 626), (444, 556)], [12, 10, 9], fill="white", sw=3.2))
    _hibiscus(s, 434, 544, r=58, sw=3.4)
    _jungle_leaf(s, 464, 666, 344, 626, width=28, veins=3)
    _fern_frond(s, 72, 718, 286, 656, pairs=5, span=26)
    return s


def draw_75_curled_tail_jungle_gecko():
    s = []
    page_frame(s, "double")
    # Thick vertical mossy jungle tree trunk centered-left
    s.append(ribbon([(256, 54), (242, 396), (266, 742)], [74, 68, 78], fill="white", sw=4.0))
    s.extend(open_curve([(214, 96), (206, 366), (222, 686)], sw=2.2))
    # Side branches & leaves reaching right
    s.append(ribbon([(312, 214), (434, 174), (534, 156)], [14, 11, 8], fill="white", sw=3.4))
    _jungle_leaf(s, 412, 182, 496, 256, width=26, veins=2)
    _hibiscus(s, 456, 586, r=42)
    # Adorable WIDE-EYED CRESTED LEAF-TAIL GECKO clinging vertically head-up on the trunk!
    # Iconic leaf-shaped scalloped gecko tail curving down-right!
    leaf_tail = [
        (294, 514), (374, 544), (398, 626), (344, 696), (296, 646), (274, 546),
    ]
    s.append(smooth_poly(leaf_tail, fill="white", sw=3.6))
    s.extend(open_curve([(294, 526), (344, 606), (348, 676)], sw=2.2))
    # Four splayed gecko legs with wide sticky fan toe-pads!
    for lx, ly, tx, ty in (
        (224, 336, 156, 286), (324, 336, 396, 294),
        (226, 466, 154, 496), (324, 466, 396, 496),
    ):
        s.append(ribbon([(lx, ly), (tx, ty)], [14, 10], fill="white", sw=3.2))
        for ang in (-35, 0, 35):
            rad = math.radians(ang + (180 if tx < 250 else 0))
            s.append(oval(tx + math.cos(rad) * 14, ty + math.sin(rad) * 14, 8, 8, fill="white", sw=2.4))
    # Plump patterned gecko torso
    s.append(oval(276, 412, 64, 104, fill="white", sw=4.0))
    for y in (366, 406, 446):
        s.extend(open_curve([(232, y), (276, y + 18), (320, y)], sw=2.6))
    # Big charming triangular-rounded gecko head with HUGE sparkly eyes & cute smile!
    head = [(214, 286), (226, 206), (276, 174), (326, 206), (338, 286), (276, 314)]
    s.append(smooth_poly(head, fill="white", sw=4.0))
    _frog_eye(s, 238, 246, r=22)
    _frog_eye(s, 314, 246, r=22)
    s.append(arc(276, 214, 26, 14, 195, 150, sw=2.6))
    return s


PART_2A_ITEMS = [
    ("Emerald Jungle Waterfall", "Waterfalls & Canopy Bridges", draw_51_emerald_jungle_waterfall),
    ("Lotus Pool Cascade", "Waterfalls & Canopy Bridges", draw_52_lotus_pool_cascade),
    ("Sunlit Canopy Falls", "Waterfalls & Canopy Bridges", draw_53_sunlit_canopy_falls),
    ("Hidden Lagoon Waterfall", "Waterfalls & Canopy Bridges", draw_54_hidden_lagoon_waterfall),
    ("Misty Rainforest Gorge", "Waterfalls & Canopy Bridges", draw_55_misty_rainforest_gorge),
    ("Twin Palm Cascade", "Waterfalls & Canopy Bridges", draw_56_twin_palm_cascade),
    ("Orchid Cliff Falls", "Waterfalls & Canopy Bridges", draw_57_orchid_cliff_falls),
    ("Sacred Jungle Spring", "Waterfalls & Canopy Bridges", draw_58_sacred_jungle_spring),
    ("Crystal Canopy Stream", "Waterfalls & Canopy Bridges", draw_59_crystal_canopy_stream),
    ("Amazon Mist Waterfall", "Waterfalls & Canopy Bridges", draw_60_amazon_mist_waterfall),
    ("Pink River Dolphin Leap", "Amazon River Life", draw_61_pink_river_dolphin_leap),
    ("Resting River Caiman", "Amazon River Life", draw_62_resting_river_caiman),
    ("Amazon Dolphin Waves", "Amazon River Life", draw_63_amazon_dolphin_waves),
    ("Sunbathing Jungle Gator", "Amazon River Life", draw_64_sunbathing_jungle_gator),
    ("Lotus Pond Dolphin", "Amazon River Life", draw_65_lotus_pond_dolphin),
    ("Lily Pad Caiman", "Amazon River Life", draw_66_lily_pad_caiman),
    ("Playful River Dolphin", "Amazon River Life", draw_67_playful_river_dolphin),
    ("Mangrove Bank Caiman", "Amazon River Life", draw_68_mangrove_bank_caiman),
    ("Twilight Dolphin Arc", "Amazon River Life", draw_69_twilight_dolphin_arc),
    ("Rainforest River Guardian", "Amazon River Life", draw_70_rainforest_river_guardian),
    ("Spiral-Tail Chameleon", "Chameleons & Reptiles", draw_71_spiral_tail_chameleon),
    ("Striped Panther Chameleon", "Chameleons & Reptiles", draw_72_striped_panther_chameleon),
    ("Blossom Branch Lizard", "Chameleons & Reptiles", draw_73_blossom_branch_lizard),
    ("Emerald Canopy Chameleon", "Chameleons & Reptiles", draw_74_emerald_canopy_chameleon),
    ("Curled-Tail Jungle Gecko", "Chameleons & Reptiles", draw_75_curled_tail_jungle_gecko),
]
