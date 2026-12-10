#!/usr/bin/env python3
"""
Hard Bundle 23: Computer Architecture & Circuit Engineering — Part 1A (Drawings 1–25)

25 genuinely unique, intricate Hard-level engineering & microarchitecture coloring pages:
  1. Silicon Chips & Microarchitecture Blueprints (1–10)
  2. Motherboards, Circuits & PCB Engineering (11–20)
  3. Extreme Cooling & Mechanical PC Cutaways (21–25)

Every non-frame shape stays cleanly inside x=44..556, y=44..756.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle_uniqueness import (
    line,
    open_curve,
    oval,
    page_frame as _raw_page_frame,
    poly,
    reg_poly as _raw_reg_poly,
    ribbon as _raw_ribbon,
    rot_oval,
    rrect,
    smooth_poly,
)


def _clamp(x, y):
    return (max(44.0, min(556.0, float(x))), max(44.0, min(756.0, float(y))))


def rect(x, y, w, h, fill="white", sw=2.6):
    x1, y1 = _clamp(x, y)
    x2, y2 = _clamp(x + w, y + h)
    return poly([(x1, y1), (x2, y1), (x2, y2), (x1, y2)], fill=fill, sw=sw)


def ribbon(centerline, width=12, fill="white", sw=2.6):
    hw = [width * 0.5] * len(centerline)
    return _raw_ribbon(centerline, hw, fill=fill, sw=sw)


def reg_poly(cx, cy, r, sides, rot_deg=0, fill="white", sw=2.4):
    return poly(_raw_reg_poly(cx, cy, r, sides, rot_deg), fill=fill, sw=sw)


def open_arc_curve(s, cx, cy, rx, ry, a_start, a_end, steps=12, sw=2.4):
    pts = []
    for i in range(steps + 1):
        a = math.radians(a_start + (a_end - a_start) * (i / float(steps)))
        pts.append((cx + math.cos(a) * rx, cy + math.sin(a) * ry))
    for i in range(len(pts) - 1):
        s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=sw))


def draft_frame(style="blueprint"):
    """Crisp Hard-level technical engineering border with precision corner ticks."""
    s = []
    if style == "blueprint":
        _raw_page_frame(s, "double")
        # Precision drafting tick marks along inner border
        for tx in (120, 210, 300, 390, 480):
            s.append(line(tx, 36, tx, 46, sw=1.8))
            s.append(line(tx, 754, tx, 764, sw=1.8))
        for ty in (140, 270, 400, 530, 660):
            s.append(line(36, ty, 46, ty, sw=1.8))
            s.append(line(554, ty, 564, ty, sw=1.8))
    elif style == "corners":
        _raw_page_frame(s, "corners")
    elif style == "medallion":
        _raw_page_frame(s, "medallion")
    elif style == "arch":
        _raw_page_frame(s, "arch")
    else:
        _raw_page_frame(s, "clean")
        s.append(rrect(36, 36, 528, 728, 10, fill="none", sw=2.0))
    return s


def fan_wheel(s, cx, cy, r, blades=9, hub_r=None, sw=2.2):
    if hub_r is None:
        hub_r = max(10.0, r * 0.28)
    s.append(oval(cx, cy, r, r, fill="white", sw=sw + 0.8))
    for k in range(blades):
        a0 = math.radians(k * (360.0 / blades))
        a1 = a0 + 0.36
        a2 = a0 + 0.58
        pts = [
            (cx + math.cos(a0) * hub_r, cy + math.sin(a0) * hub_r),
            (cx + math.cos(a0 + 0.14) * (r * 0.68), cy + math.sin(a0 + 0.14) * (r * 0.68)),
            (cx + math.cos(a1) * (r * 0.94), cy + math.sin(a1) * (r * 0.94)),
            (cx + math.cos(a2) * (r * 0.90), cy + math.sin(a2) * (r * 0.90)),
            (cx + math.cos(a1 + 0.10) * (r * 0.58), cy + math.sin(a1 + 0.10) * (r * 0.58)),
            (cx + math.cos(a1 - 0.08) * hub_r, cy + math.sin(a1 - 0.08) * hub_r),
        ]
        s.append(smooth_poly(pts, fill="white", sw=max(1.7, sw - 0.3)))
    s.append(oval(cx, cy, hub_r, hub_r, fill="white", sw=sw + 0.4))
    s.append(oval(cx, cy, hub_r * 0.44, hub_r * 0.44, fill="white", sw=max(1.6, sw - 0.5)))


def ic_chip(s, x, y, w, h, pins_x=6, pins_y=6, sw=2.4):
    """Detailed QFP surface-mount IC package with gull-wing pins on all 4 sides."""
    pin_len = 10
    for i in range(pins_x):
        px = x + (i + 0.5) * (w / pins_x)
        s.append(rect(px - 2.5, y - pin_len, 5, pin_len, fill="white", sw=1.6))
        s.append(rect(px - 2.5, y + h, 5, pin_len, fill="white", sw=1.6))
    for i in range(pins_y):
        py = y + (i + 0.5) * (h / pins_y)
        s.append(rect(x - pin_len, py - 2.5, pin_len, 5, fill="white", sw=1.6))
        s.append(rect(x + w, py - 2.5, pin_len, 5, fill="white", sw=1.6))
    s.append(rrect(x, y, w, h, 6, fill="white", sw=sw))
    s.append(rrect(x + 8, y + 8, w - 16, h - 16, 4, fill="white", sw=max(1.6, sw - 0.6)))
    s.append(oval(x + 16, y + 16, 4.5, 4.5, fill="white", sw=1.6))


# ===========================================================================
# 01–10: SILICON CHIPS & MICROARCHITECTURE BLUEPRINTS
# ===========================================================================

def draw_01_multicore_cpu_die_floorplan():
    s = draft_frame("blueprint")
    # Outer ceramic package substrate & gold bond-pad ring
    s.append(rrect(64, 114, 472, 572, 18, fill="white", sw=3.8))
    s.append(rrect(88, 138, 424, 524, 10, fill="white", sw=3.0))
    # Perimeter gold bond pads along all 4 sides
    for bx in range(106, 496, 22):
        s.append(rect(bx, 120, 12, 14, fill="white", sw=1.8))
        s.append(rect(bx, 666, 12, 14, fill="white", sw=1.8))
    for by in range(158, 646, 24):
        s.append(rect(70, by, 14, 12, fill="white", sw=1.8))
        s.append(rect(516, by, 14, 12, fill="white", sw=1.8))
    # Top DDR5 Dual-Channel Memory Controller PHY strip
    s.append(rrect(104, 152, 392, 56, 6, fill="white", sw=2.6))
    for mx in range(118, 480, 48):
        s.append(rect(mx, 162, 36, 36, fill="white", sw=1.8))
        s.append(line(mx, 180, mx + 36, 180, sw=1.5))
    # Bottom PCIe Gen5 I/O Hub & System Agent strip
    s.append(rrect(104, 592, 392, 56, 6, fill="white", sw=2.6))
    for ix in range(118, 480, 62):
        s.append(rrect(ix, 602, 50, 36, 4, fill="white", sw=1.8))
    # Central Vertical Ring-Bus & Shared L3 Cache Spine!
    s.append(rrect(256, 218, 88, 364, 6, fill="white", sw=2.8))
    for ly in range(230, 564, 44):
        s.append(rect(268, ly, 28, 34, fill="white", sw=1.8))
        s.append(rect(304, ly, 28, 34, fill="white", sw=1.8))
    # 8 Symmetrical High-Performance CPU Cores (4 Left + 4 Right) with sub-blocks!
    for side_x in (104, 356):
        for r in range(4):
            cy = 218 + r * 92
            s.append(rrect(side_x, cy, 140, 82, 6, fill="white", sw=2.6))
            # Core microarchitecture sub-units: Fetch/Decode, Execution ALU, Vector FPU, L2 Cache
            s.append(rect(side_x + 8, cy + 8, 56, 30, fill="white", sw=1.7))
            s.append(rect(side_x + 70, cy + 8, 62, 30, fill="white", sw=1.7))
            s.append(rect(side_x + 8, cy + 44, 82, 30, fill="white", sw=1.7))
            s.append(rect(side_x + 96, cy + 44, 36, 30, fill="white", sw=1.7))
            # Micro-SRAM stripes inside L2 block
            for sx in (side_x + 22, side_x + 38, side_x + 54, side_x + 70):
                s.append(line(sx, cy + 46, sx, cy + 72, sw=1.4))
    return s


def draw_02_silicon_wafer_300mm():
    s = draft_frame("medallion")
    # Giant 300mm monocrystalline silicon wafer disc centered on page
    cx, cy, R = 300, 386, 224
    s.append(oval(cx, cy, R, R, fill="white", sw=4.0))
    s.append(oval(cx, cy, R - 12, R - 12, fill="white", sw=2.4))
    # Bottom crystalline alignment notch
    s.append(poly([(288, cy + R), (300, cy + R - 18), (312, cy + R)], fill="white", sw=2.6))
    # Intricate orthogonal wafer die grid clipped cleanly inside inner wafer circle!
    dw, dh = 46, 34
    for row in range(-5, 6):
        for col in range(-4, 5):
            dx = cx + col * dw - dw * 0.5
            dy = cy + row * dh - dh * 0.5
            # Verify all 4 corners lie inside radius R - 20
            corners = [(dx, dy), (dx + dw, dy), (dx + dw, dy + dh), (dx, dy + dh)]
            if all(math.hypot(px - cx, py - cy) <= R - 20 for px, py in corners):
                s.append(rect(dx + 2, dy + 2, dw - 4, dh - 4, fill="white", sw=2.0))
                # Alternating detailed micro-reticle motifs inside dies
                if (row + col) % 2 == 0:
                    s.append(rect(dx + 8, dy + 7, 14, 20, fill="white", sw=1.4))
                    s.append(rect(dx + 26, dy + 7, 12, 9, fill="white", sw=1.4))
                    s.append(rect(dx + 26, dy + 18, 12, 9, fill="white", sw=1.4))
                else:
                    s.append(line(dx + 6, dy + 17, dx + dw - 6, dy + 17, sw=1.4))
                    s.append(rect(dx + 14, dy + 8, 18, 18, fill="white", sw=1.4))
    # Bottom technical inspection callout bar: Zoomed single-die reticle schematic + wafer carrier jaws!
    s.append(rrect(76, 636, 448, 86, 12, fill="white", sw=3.0))
    s.append(rrect(94, 650, 96, 58, 6, fill="white", sw=2.4))
    for k in range(3):
        s.append(rect(104 + k * 28, 660, 20, 38, fill="white", sw=1.6))
    for i, bw in enumerate((164, 124, 146)):
        s.append(rrect(212, 652 + i * 20, bw, 12, 4, fill="white", sw=1.8))
    s.append(oval(474, 679, 26, 26, fill="white", sw=2.4))
    s.append(line(450, 679, 498, 679, sw=1.8))
    s.append(line(474, 655, 474, 703, sw=1.8))
    return s


def draw_03_3d_hbm_chiplet_interposer():
    s = draft_frame("blueprint")
    # Exploded isometric 3D Chiplet Package with Silicon Interposer & Twin 4-High HBM Memory Stacks!
    # LAYER 1 (Bottom): Organic BGA Package Substrate + Solder Ball Array
    s.append(poly([(68, 524), (300, 408), (532, 524), (300, 640)], fill="white", sw=3.8))
    s.append(poly([(68, 524), (300, 640), (300, 668), (68, 552)], fill="white", sw=3.6))
    s.append(poly([(532, 524), (300, 640), (300, 668), (532, 552)], fill="white", sw=3.6))
    # Visible BGA micro-solder balls tucked neatly along bottom edge
    for k in range(7):
        t = (k + 1) / 8.0
        s.append(oval(68 + 232 * t, 560 + 116 * t, 7, 7, fill="white", sw=2.0))
        s.append(oval(532 - 232 * t, 560 + 116 * t, 7, 7, fill="white", sw=2.0))
    # LAYER 2 (Middle): Fine-Pitch Silicon Interposer Slab hovering over package
    s.append(poly([(104, 434), (300, 336), (496, 434), (300, 532)], fill="white", sw=3.6))
    s.append(poly([(104, 434), (300, 532), (300, 550), (104, 452)], fill="white", sw=3.2))
    s.append(poly([(496, 434), (300, 532), (300, 550), (496, 452)], fill="white", sw=3.2))
    # Interposer high-bandwidth copper bridge trace lines
    for k in range(5):
        off = k * 14
        s.append(line(184 + off, 434 - off * 0.5, 254 + off, 468 - off * 0.5, sw=1.6))
        s.append(line(416 - off, 434 - off * 0.5, 346 - off, 468 - off * 0.5, sw=1.6))
    # LAYER 3 (Center): Flagship Compute SoC Die on Interposer
    s.append(poly([(224, 392), (300, 354), (376, 392), (300, 430)], fill="white", sw=3.4))
    s.append(poly([(224, 392), (300, 430), (300, 454), (224, 416)], fill="white", sw=3.0))
    s.append(poly([(376, 392), (300, 430), (300, 454), (376, 416)], fill="white", sw=3.0))
    # Core sub-tile grid on top of central compute die
    s.append(line(262, 373, 338, 411, sw=1.8))
    s.append(line(338, 373, 262, 411, sw=1.8))
    # LAYER 4 (Left & Right): Twin 4-Layer Vertically Stacked HBM3 Memory Towers!
    for cx, base_y in ((162, 366), (438, 366)):
        for layer in range(4):
            ly = base_y - layer * 38
            s.append(poly([(cx - 56, ly), (cx, ly - 28), (cx + 56, ly), (cx, ly + 28)], fill="white", sw=2.8))
            s.append(poly([(cx - 56, ly), (cx, ly + 28), (cx, ly + 44), (cx - 56, ly + 16)], fill="white", sw=2.6))
            s.append(poly([(cx + 56, ly), (cx, ly + 28), (cx, ly + 44), (cx + 56, ly + 16)], fill="white", sw=2.6))
            # TSV vertical micro-pillar connectors between stacked DRAM dies
            if layer < 3:
                for tx in (cx - 28, cx, cx + 28):
                    s.append(line(tx, ly - 10, tx, ly - 24, sw=1.8))
    # LAYER 5 (Top Hovering): Exploded Nickel-Plated Copper Integrated Heat Spreader Lid!
    s.append(poly([(134, 152), (300, 88), (466, 152), (300, 216)], fill="white", sw=3.8))
    s.append(poly([(134, 152), (300, 216), (300, 236), (134, 172)], fill="white", sw=3.4))
    s.append(poly([(466, 152), (300, 216), (300, 236), (466, 172)], fill="white", sw=3.4))
    s.append(poly([(196, 152), (300, 112), (404, 152), (300, 192)], fill="white", sw=2.2))
    # Exploded vertical alignment guide lines
    for gx, y1, y2 in ((134, 178, 344), (466, 178, 344), (300, 240, 348)):
        s.append(line(gx, y1, gx, y2, sw=1.8))
    return s


def draw_04_gpu_shader_matrix_blueprint():
    s = draft_frame("corners")
    # Flagship GPU Silicon Package surrounded by 12 GDDR7 VRAM modules!
    s.append(rrect(64, 96, 472, 608, 16, fill="white", sw=3.8))
    # 12 perimeter GDDR7 memory channel modules (3 top, 3 bottom, 3 left, 3 right)
    for mx in (148, 260, 372):
        s.append(rrect(mx, 112, 80, 42, 5, fill="white", sw=2.4))
        s.append(rrect(mx, 646, 80, 42, 5, fill="white", sw=2.4))
    for my in (206, 360, 514):
        s.append(rrect(78, my, 42, 92, 5, fill="white", sw=2.4))
        s.append(rrect(480, my, 42, 92, 5, fill="white", sw=2.4))
    # Central Massive Monolithic GPU Die!
    s.append(rrect(136, 170, 328, 460, 10, fill="white", sw=3.6))
    # Horizontal GigaThread Scheduler & L2 Cache Crossbar dividing upper & lower GPC halves!
    s.append(rrect(150, 368, 300, 64, 6, fill="white", sw=2.8))
    for cx in range(162, 434, 34):
        s.append(rect(cx, 378, 24, 44, fill="white", sw=1.8))
    # 6 Graphics Processing Clusters (3 Top + 3 Bottom), each divided into SM shader tiles & RT/Tensor cores!
    for base_y in (184, 446):
        for col in range(3):
            gx = 150 + col * 102
            s.append(rrect(gx, base_y, 94, 170, 6, fill="white", sw=2.6))
            # Top Raster Engine strip
            s.append(rect(gx + 6, base_y + 8, 82, 20, fill="white", sw=1.7))
            # 2x4 Streaming Multiprocessor (SM) shader core tile array!
            for sr in range(4):
                for sc in range(2):
                    sx = gx + 6 + sc * 42
                    sy = base_y + 34 + sr * 32
                    s.append(rect(sx, sy, 38, 26, fill="white", sw=1.6))
                    s.append(line(sx + 19, sy, sx + 19, sy + 26, sw=1.3))
    return s


def draw_05_euv_lithography_optics():
    s = draft_frame("blueprint")
    # Technical Cross-Section of an EUV Semiconductor Lithography Stepper Machine!
    # Outer vacuum optics chamber enclosure
    s.append(rrect(74, 88, 452, 624, 18, fill="white", sw=3.8))
    # Top EUV Laser Plasma Source & Collector Dome (upper-left)
    s.append(rrect(98, 108, 146, 98, 12, fill="white", sw=3.0))
    s.append(oval(171, 157, 36, 26, fill="white", sw=2.4))
    s.append(oval(171, 157, 12, 12, fill="white", sw=2.2))
    # Reflective Photomask Reticle Stage holding circuit mask (upper-right)
    s.append(rrect(312, 114, 192, 66, 8, fill="white", sw=3.2))
    for rx in range(330, 488, 22):
        s.append(rect(rx, 128, 14, 38, fill="white", sw=1.8))
    # Multi-Layer Curved Bragg Projection Mirrors inside vacuum column!
    mirrors = [
        ([(118, 294), (218, 266), (226, 294), (126, 322)],),   # M1 mirror
        ([(378, 256), (484, 294), (474, 322), (368, 284)],),   # M2 mirror
        ([(116, 426), (234, 466), (224, 496), (106, 456)],),   # M3 mirror
        ([(346, 444), (476, 404), (486, 434), (356, 474)],),   # M4 focusing mirror
    ]
    for (pts,) in mirrors:
        s.append(poly(pts, fill="white", sw=3.2))
    # Precision optical focusing lens ring & aperture diaphragm
    s.append(oval(300, 514, 112, 22, fill="white", sw=3.0))
    s.append(oval(300, 514, 46, 10, fill="white", sw=2.2))
    # Crisp converging EUV laser beam path bouncing mirror-to-mirror down to wafer!
    beam_path = [(171, 206), (171, 286), (408, 180), (424, 284), (174, 456), (412, 434), (300, 514), (300, 594)]
    for i in range(len(beam_path) - 1):
        x1, y1 = beam_path[i]
        x2, y2 = beam_path[i + 1]
        s.append(line(x1, y1, x2, y2, sw=2.6))
        s.append(line(x1 + 10, y1, x2 + 10, y2, sw=1.5))
    # Precision Magnetic-Levitation Wafer Chuck & Linear Metrology Stage at bottom!
    s.append(oval(300, 602, 148, 26, fill="white", sw=3.4))
    s.append(rrect(128, 622, 344, 68, 10, fill="white", sw=3.4))
    for sx in (156, 244, 332, 412):
        s.append(rrect(sx, 636, 42, 40, 6, fill="white", sw=2.2))
    return s


def draw_06_lga_cpu_socket_mechanism():
    s = draft_frame("corners")
    # Open Precision LGA Motherboard CPU Socket with Hinged Retention Frame & Pin Matrix!
    # Surrounding motherboard PCB field with SMD capacitor arrays
    s.append(rrect(72, 92, 456, 616, 16, fill="white", sw=3.8))
    for sx in (96, 476):
        for sy in range(134, 650, 48):
            s.append(rrect(sx, sy, 28, 28, 5, fill="white", sw=2.2))
            s.append(oval(sx + 14, sy + 14, 7, 7, fill="white", sw=1.8))
    # Hinged Stainless-Steel Independent Loading Mechanism (ILM) frame propped open at top!
    s.append(poly([(154, 114), (446, 114), (464, 264), (136, 264)], fill="white", sw=3.6))
    s.append(poly([(188, 138), (412, 138), (424, 240), (176, 240)], fill="white", sw=2.6))
    # Heavy dual-knuckle socket hinge barrel
    s.append(rrect(168, 256, 264, 28, 8, fill="white", sw=3.4))
    # Main Recessed LGA Socket Housing
    s.append(rrect(136, 284, 328, 348, 14, fill="white", sw=4.0))
    s.append(rrect(160, 308, 280, 300, 8, fill="white", sw=2.8))
    # Dense LGA Micro-Pin Contact Grid split cleanly around central SMD capacitor cavity!
    for r in range(8):
        for c in range(7):
            if 2 <= r <= 5 and 2 <= c <= 4:
                continue  # Central SMD capacitor bay
            px = 174 + c * 38
            py = 322 + r * 35
            s.append(rect(px, py, 26, 24, fill="white", sw=1.7))
            s.append(line(px + 4, py + 12, px + 22, py + 12, sw=1.3))
    # Central recessed cavity packed with precision decoupling MLCC capacitors
    s.append(rrect(246, 392, 108, 132, 8, fill="white", sw=2.8))
    for r in range(4):
        for c in range(3):
            s.append(rect(260 + c * 30, 406 + r * 28, 20, 18, fill="white", sw=1.8))
    # Curved Spring-Steel Cam Retention Lever Arm along right flank!
    s.append(ribbon([(474, 294), (484, 484), (474, 654), (424, 668)], width=14, fill="white", sw=3.0))
    s.append(oval(420, 668, 18, 18, fill="white", sw=3.0))
    # Alignment key notches on socket edges
    s.append(oval(160, 356, 10, 10, fill="white", sw=2.4))
    s.append(oval(440, 356, 10, 10, fill="white", sw=2.4))
    return s


def draw_07_quantum_cryogenic_chandelier():
    s = draft_frame("arch")
    # Iconic Multi-Tiered Superconducting Quantum Computer Dilution Refrigerator Chandelier!
    # Vertical structural brass support rods spanning all 5 cryogenic temperature stages!
    for rx in (148, 224, 376, 452):
        s.append(rect(rx - 5, 114, 10, 444, fill="white", sw=2.4))
    # Coaxial microwave control waveguide bundles curving cleanly between plates!
    for sx in (184, 202, 262, 338, 398, 416):
        s.append(line(sx, 128, sx, 566, sw=2.0))
    # Sweeping looped microwave attenuator coils on lower cryogenic stages
    for side in (-1, 1):
        s.append(ribbon([(300 + side * 96, 344), (300 + side * 144, 398), (300 + side * 114, 452)], width=12, fill="white", sw=2.4))
        s.append(ribbon([(300 + side * 102, 454), (300 + side * 124, 508), (300 + side * 96, 562)], width=10, fill="white", sw=2.4))
        s.append(ribbon([(300 + side * 88, 566), (300 + side * 72, 592), (300 + side * 52, 608)], width=9, fill="white", sw=2.4))
    # 5 Descending Circular Gold-Plated Cryogenic Thermal Flanges (50K -> 4K -> Still -> Cold -> Mixing 15mK)!
    stages = [
        (114, 212, 26),
        (222, 192, 24),
        (332, 172, 24),
        (442, 152, 22),
        (552, 130, 22),
    ]
    for sy, hw, h in stages:
        s.append(rrect(300 - hw, sy, hw * 2, h, 10, fill="white", sw=3.6))
        # Cryogenic RF attenuator feedthrough ports along each flange face
        for fx in range(int(300 - hw + 24), int(300 + hw - 18), 32):
            s.append(rect(fx, sy + 5, 14, h - 10, fill="white", sw=1.8))
    # Cylindrical Cryo-Amplifier & Magnetic Shield Canisters mounted between flanges!
    for cx, cy in ((262, 166), (338, 166), (254, 276), (346, 276), (300, 386), (300, 496)):
        s.append(rrect(cx - 22, cy - 32, 44, 64, 10, fill="white", sw=2.6))
        s.append(line(cx - 22, cy - 12, cx + 22, cy - 12, sw=1.8))
        s.append(line(cx - 22, cy + 12, cx + 22, cy + 12, sw=1.8))
    # Bottom Crown Jewel: 15-MilliKelvin Quantum Processor (QPU) Puck Shield & Qubit Chip!
    s.append(rrect(246, 574, 108, 128, 20, fill="white", sw=3.8))
    s.append(reg_poly(300, 642, 38, 8, rot_deg=22.5, fill="white", sw=2.8))
    s.append(reg_poly(300, 642, 18, 4, rot_deg=0, fill="white", sw=2.2))
    return s


def draw_08_fpga_logic_array_fabric():
    s = draft_frame("blueprint")
    # Intricate Geometric FPGA Configurable Logic Fabric with Octagonal Switchboxes & Routing Channels!
    s.append(rrect(68, 92, 464, 616, 14, fill="white", sw=3.8))
    # 4 x 5 Matrix of Configurable Logic Blocks (CLBs) connected by orthogonal bus lanes!
    cols = [116, 224, 332, 440]
    rows = [148, 268, 388, 508, 628]
    # Vertical & horizontal multi-lane routing tracks running between logic tiles
    for x in cols:
        for off in (-12, 0, 12):
            s.append(line(x + off, 112, x + off, 686, sw=1.6))
    for y in rows:
        for off in (-10, 0, 10):
            s.append(line(86, y + off, 514, y + off, sw=1.6))
    # Programmable Octagonal Switchboxes at every intersection!
    for x in cols:
        for y in rows:
            s.append(reg_poly(x, y, 22, 8, rot_deg=22.5, fill="white", sw=2.4))
            s.append(oval(x, y, 8, 8, fill="white", sw=1.8))
    # Logic Blocks (LUTs + Flip-Flops + DSP Slices) nested cleanly inside the 3x4 interior cells!
    for r in range(4):
        for c in range(3):
            bx = 148 + c * 108
            by = 180 + r * 120
            s.append(rrect(bx, by, 58, 64, 6, fill="white", sw=2.6))
            if c == 1:
                # DSP Multiply-Accumulate column in center!
                s.append(oval(bx + 29, by + 32, 18, 18, fill="white", sw=2.0))
                s.append(line(bx + 20, by + 23, bx + 38, by + 41, sw=1.8))
                s.append(line(bx + 38, by + 23, bx + 20, by + 41, sw=1.8))
            else:
                # Dual 6-Input LUT + D-Flip-Flop tiles!
                s.append(rect(bx + 7, by + 8, 44, 20, fill="white", sw=1.7))
                s.append(rect(bx + 7, by + 34, 44, 22, fill="white", sw=1.7))
    return s


def draw_09_neuromorphic_ai_brain_chip():
    s = draft_frame("medallion")
    # Symmetrical Neuromorphic AI Spiking-Neuron Silicon Architecture!
    # 12 Radial Synaptic Bus Axons radiating outward from central neuromorphic hub
    for k in range(12):
        ang = math.radians(k * 30)
        x1, y1 = 300 + math.cos(ang) * 92, 400 + math.sin(ang) * 92
        x2, y2 = 300 + math.cos(ang) * 198, 400 + math.sin(ang) * 212
        s.append(ribbon([(x1, y1), (x2, y2)], width=12, fill="white", sw=2.2))
        # Outer hexagonal spiking-neuron cluster tiles
        s.append(reg_poly(x2, y2, 30, 6, rot_deg=k * 30, fill="white", sw=2.8))
        s.append(reg_poly(x2, y2, 15, 6, rot_deg=0, fill="white", sw=2.0))
    # Concentric Synaptic Crossbar Interconnect Ring linking all 12 clusters
    s.append(oval(300, 400, 156, 166, fill="white", sw=2.6))
    s.append(oval(300, 400, 138, 148, fill="white", sw=2.4))
    # Central Octagonal Neuromorphic Core Package with dual hemisphere circuit lobes!
    s.append(reg_poly(300, 400, 114, 8, rot_deg=22.5, fill="white", sw=4.0))
    s.append(reg_poly(300, 400, 92, 8, rot_deg=22.5, fill="white", sw=2.8))
    # Stylized geometric neural-circuit brain hemispheres inside central silicon core
    s.append(line(300, 326, 300, 474, sw=2.8))
    for side in (-1, 1):
        for ny, rx in ((356, 36), (400, 48), (444, 34)):
            s.append(rrect(300 + (8 if side > 0 else -8 - rx), ny - 14, rx, 28, 10, fill="white", sw=2.4))
            s.append(oval(300 + side * (rx * 0.55 + 6), ny, 6, 6, fill="white", sw=1.8))
    return s


def draw_10_finfet_transistor_cross_section():
    s = draft_frame("blueprint")
    # Nanoscale 3nm FinFET Semiconductor Transistor Physics & Metal Stack Cutaway!
    # Base monocrystalline silicon wafer substrate slab at bottom
    s.append(rect(68, 578, 464, 126, fill="white", sw=3.8))
    for sy in (604, 634, 664):
        s.append(line(86, sy, 514, sy, sw=1.8))
    # Shallow Trench Isolation (STI) oxide dielectric layer
    s.append(rect(68, 526, 464, 52, fill="white", sw=3.2))
    # 3 Towering Nanoscale Silicon Fin Channels rising vertically from substrate!
    fin_xs = [164, 300, 436]
    for fx in fin_xs:
        s.append(poly([(fx - 26, 578), (fx - 18, 396), (fx + 18, 396), (fx + 26, 578)], fill="white", sw=3.6))
        # High-K Gate Oxide wrap cap & Metal Tri-Gate Electrode wrapping each Fin!
        s.append(rrect(fx - 44, 356, 88, 170, 18, fill="white", sw=3.0))
        s.append(poly([(fx - 22, 526), (fx - 14, 396), (fx + 14, 396), (fx + 22, 526)], fill="white", sw=2.8))
        # Source/Drain epitaxial diamond caps & vertical Tungsten contact vias
        s.append(rect(fx - 12, 276, 24, 80, fill="white", sw=2.8))
    # 4 Layered Copper Back-End-of-Line (BEOL) Metal Interconnect Strata (M1 -> M2 -> M3 -> M4)!
    metal_levels = [
        (246, 32, [(96, 146), (256, 88), (358, 146)]),   # M1 local bus
        (194, 32, [(84, 206), (310, 206)]),              # M2 mid bus
        (142, 34, [(112, 376)]),                         # M3 power rail
        (92, 32, [(84, 126), (236, 128), (390, 126)]),   # M4 top redistribution pads
    ]
    for my, mh, bars in metal_levels:
        s.append(line(68, my + mh * 0.5, 532, my + mh * 0.5, sw=1.5))
        for bx, bw in bars:
            s.append(rrect(bx, my, bw, mh, 5, fill="white", sw=3.0))
    # Vertical copper inter-level via pillars bridging M1->M2->M3->M4!
    for vx, y1, y2 in ((158, 226, 246), (442, 226, 246), (204, 176, 194), (396, 176, 194), (156, 124, 142), (300, 124, 142), (444, 124, 142)):
        s.append(rect(vx - 10, y1, 20, y2 - y1, fill="white", sw=2.4))
    return s


# ===========================================================================
# 11–20: MOTHERBOARDS, CIRCUITS & PCB ENGINEERING
# ===========================================================================

def draw_11_dual_socket_server_motherboard():
    s = draft_frame("blueprint")
    # Ultra-Detailed E-ATX Dual-Socket Enterprise Workstation Motherboard Blueprint!
    s.append(rrect(64, 82, 472, 636, 14, fill="white", sw=4.0))
    # 9 Perimeter Mounting Holes
    for sx in (84, 300, 516):
        for sy in (102, 400, 698):
            s.append(oval(sx, sy, 8, 8, fill="white", sw=2.2))
    # Top Rear I/O Armor Block + 2x Dual-Phase Finned VRM Heatsinks
    s.append(rrect(98, 96, 134, 48, 6, fill="white", sw=2.8))
    s.append(rrect(256, 96, 242, 42, 6, fill="white", sw=2.8))
    for vx in range(272, 490, 16):
        s.append(line(vx, 102, vx, 132, sw=1.7))
    # TWIN CPU SOCKETS (CPU 0 on Left, CPU 1 on Right) each flanked by 4 DDR5 DIMM Slots!
    for cx in (198, 402):
        # 4 DIMM slots (2 left + 2 right of each CPU socket)
        for dx in (cx - 98, cx - 78, cx + 62, cx + 82):
            s.append(rrect(dx, 162, 14, 186, 4, fill="white", sw=2.2))
        # Large rectangular SP5/LGA Server CPU Socket!
        s.append(rrect(cx - 56, 174, 112, 162, 10, fill="white", sw=3.4))
        s.append(rrect(cx - 38, 194, 76, 122, 6, fill="white", sw=2.4))
        # Cross-braced socket torque screw indicators
        for kx, ky in ((cx - 46, 184), (cx + 46, 184), (cx - 46, 326), (cx + 46, 326)):
            s.append(oval(kx, ky, 5, 5, fill="white", sw=1.8))
    # Middle Inter-Socket UPI Bus Traces + Dual M.2 Enterprise SSD Shields
    s.append(rrect(96, 372, 184, 36, 6, fill="white", sw=2.6))
    s.append(rrect(320, 372, 184, 36, 6, fill="white", sw=2.6))
    # 4 Full-Length Steel-Armored PCIe 5.0 x16 Expansion Slots!
    for py in (436, 492, 548, 604):
        s.append(rrect(96, py, 276, 24, 4, fill="white", sw=2.8))
        s.append(line(108, py + 12, 360, py + 12, sw=1.8))
        s.append(rect(344, py + 4, 18, 16, fill="white", sw=1.8))
    # Right-side Chipset Heatsink, CMOS Battery & 8-Port SATA/MCIO Bank
    s.append(oval(426, 458, 24, 24, fill="white", sw=2.6))
    s.append(rrect(394, 504, 112, 124, 10, fill="white", sw=3.2))
    for dy in (526, 554, 582, 608):
        s.append(line(408, dy, 492, dy, sw=2.0))
    # Bottom 24-pin Power & Fan/Diagnostic LED Headers
    for hx in range(106, 480, 56):
        s.append(rrect(hx, 656, 44, 26, 4, fill="white", sw=2.2))
    return s


def draw_12_multilayer_pcb_via_cutaway():
    s = draft_frame("corners")
    # 6-Layer Printed Circuit Board Stackup & Plated Through-Hole / Blind Micro-Via Cross-Section!
    # Surface-Mount BGA Chip + Twin SMD Capacitors mounted on top surface!
    s.append(rrect(164, 118, 272, 92, 10, fill="white", sw=3.8))
    s.append(rrect(188, 136, 224, 56, 6, fill="white", sw=2.4))
    # Solder ball array beneath BGA chip
    for bx in range(186, 422, 32):
        s.append(oval(bx, 226, 12, 12, fill="white", sw=2.6))
    # Left & Right surface-mount MLCC ceramic capacitors
    for cx in (84, 466):
        s.append(rrect(cx, 174, 50, 56, 6, fill="white", sw=3.0))
        s.append(rect(cx, 174, 14, 56, fill="white", sw=2.2))
        s.append(rect(cx + 36, 174, 14, 56, fill="white", sw=2.2))
    # 6 Stacked Alternating Copper & FR-4 Fiberglass Dielectric PCB Layers!
    layer_ys = [240, 314, 388, 462, 536, 610]
    for idx, ly in enumerate(layer_ys):
        # Thin copper trace foil strip on top of each dielectric core
        s.append(rect(68, ly, 464, 16, fill="white", sw=2.6))
        # Thick FR-4 fiberglass substrate core below copper foil
        if idx < 5:
            s.append(rect(68, ly + 16, 464, 58, fill="white", sw=2.8))
            # Subtle fiberglass weave crosshatch ticks
            for gx in range(96, 512, 52):
                s.append(line(gx, ly + 45, gx + 22, ly + 45, sw=1.5))
    # Plated Through-Hole (PTH) Copper Via Barrel piercing all 6 layers on left!
    s.append(rect(118, 232, 44, 404, fill="white", sw=3.4))
    s.append(rect(130, 232, 20, 404, fill="white", sw=2.4))
    # Buried Internal Via connecting Layers 2 to 5 in center!
    s.append(rect(282, 314, 36, 238, fill="white", sw=3.2))
    s.append(rect(292, 314, 16, 238, fill="white", sw=2.2))
    # Blind Micro-Via connecting Top Layer 1 to Layer 3 on right!
    s.append(rect(438, 232, 38, 172, fill="white", sw=3.2))
    s.append(rect(448, 232, 18, 172, fill="white", sw=2.2))
    # Bottom Solder Mask & Copper Land Pads!
    for px in (110, 214, 314, 414):
        s.append(rrect(px, 630, 68, 26, 6, fill="white", sw=2.8))
    # Bottom Legend Key bar
    s.append(rrect(88, 682, 424, 36, 8, fill="white", sw=2.6))
    for lx in (172, 298, 424):
        s.append(line(lx, 684, lx, 716, sw=2.0))
    return s


def draw_13_digital_logic_gate_adder():
    s = draft_frame("blueprint")
    # Crisp IEEE Digital Logic Circuit Schematic: Cascading Full-Adder ALU with XOR, AND & OR Gates!
    # Left Input Register Switches (A, B, Carry-In)
    inputs = [(116, 206), (116, 266), (116, 476)]
    for ix, iy in inputs:
        s.append(rrect(68, iy - 24, 58, 48, 8, fill="white", sw=3.0))
        s.append(oval(97, iy, 12, 12, fill="white", sw=2.2))
    # Signal routing buses connecting inputs to Logic Gates
    s.append(line(126, 206, 198, 206, sw=2.6))
    s.append(line(126, 266, 198, 266, sw=2.6))
    s.append(line(156, 206, 156, 566, sw=2.4))
    s.append(line(156, 566, 206, 566, sw=2.4))
    s.append(line(174, 266, 174, 622, sw=2.4))
    s.append(line(174, 622, 206, 622, sw=2.4))
    s.append(oval(156, 206, 5, 5, fill="white", sw=2.2))
    s.append(oval(174, 266, 5, 5, fill="white", sw=2.2))
    # Helper to draw crisp IEEE Logic Gates (XOR, AND, OR)
    def xor_gate(gx, gy):
        open_arc_curve(s, gx - 26, gy, 24, 48, -62, 62, steps=10, sw=3.0)
        s.append(poly([
            (gx, gy - 44), (gx + 52, gy - 44), (gx + 96, gy),
            (gx + 52, gy + 44), (gx, gy + 44), (gx + 18, gy),
        ], fill="white", sw=3.2))
    def and_gate(gx, gy):
        pts = [(gx, gy - 40), (gx + 48, gy - 40)]
        for k in range(13):
            ang = math.radians(-90 + 180 * k / 12.0)
            pts.append((gx + 48 + math.cos(ang) * 40, gy + math.sin(ang) * 40))
        pts.append((gx, gy + 40))
        s.append(poly(pts, fill="white", sw=3.2))
    def or_gate(gx, gy):
        s.append(poly([
            (gx, gy - 44), (gx + 52, gy - 44), (gx + 96, gy),
            (gx + 52, gy + 44), (gx, gy + 44), (gx + 18, gy),
        ], fill="white", sw=3.2))
    # Stage 1: XOR1 (upper-left) & AND1 (lower-left)
    xor_gate(196, 236)
    and_gate(204, 594)
    # Inter-stage bus wiring to Stage 2
    s.append(line(292, 236, 354, 236, sw=2.6))
    s.append(line(322, 236, 322, 412, sw=2.4))
    s.append(line(322, 412, 354, 412, sw=2.4))
    s.append(line(126, 476, 354, 476, sw=2.6))
    s.append(line(338, 476, 338, 286, sw=2.4))
    s.append(line(338, 286, 354, 286, sw=2.4))
    s.append(oval(322, 236, 5, 5, fill="white", sw=2.2))
    s.append(oval(338, 476, 5, 5, fill="white", sw=2.2))
    # Stage 2: XOR2 (SUM output) & AND2 (intermediate carry)
    xor_gate(352, 260)
    and_gate(352, 444)
    # Stage 3: Final Carry OR Gate!
    s.append(line(440, 444, 458, 444, sw=2.4))
    s.append(line(458, 444, 458, 524, sw=2.4))
    s.append(line(458, 524, 378, 524, sw=2.4))
    s.append(line(292, 594, 378, 594, sw=2.4))
    or_gate(374, 560)
    # Output 7-Segment LED Display Boxes for SUM (top-right) & CARRY-OUT (bottom-right)!
    s.append(line(448, 260, 476, 260, sw=2.8))
    s.append(rrect(474, 212, 64, 96, 8, fill="white", sw=3.2))
    s.append(rrect(488, 228, 36, 64, 6, fill="white", sw=2.2))
    s.append(line(470, 560, 488, 560, sw=2.8))
    s.append(oval(512, 560, 26, 26, fill="white", sw=3.2))
    s.append(oval(512, 560, 12, 12, fill="white", sw=2.2))
    # Truth Table Grid across top banner!
    s.append(rrect(86, 72, 428, 66, 8, fill="white", sw=2.8))
    s.append(line(86, 105, 514, 105, sw=2.0))
    for tx in range(158, 480, 72):
        s.append(line(tx, 72, tx, 138, sw=2.0))
    return s


def draw_14_vrm_power_delivery_circuitry():
    s = draft_frame("corners")
    # Close-up Engineering Layout of a 16-Phase Motherboard VRM Power Delivery Bank!
    # Massive Sculpted Finned Aluminum VRM Heatsink with Copper Heatpipe across top!
    s.append(rrect(68, 92, 464, 174, 14, fill="white", sw=4.0))
    for fx in range(96, 514, 22):
        s.append(line(fx, 104, fx, 254, sw=2.2))
    s.append(rrect(68, 162, 464, 34, 10, fill="white", sw=3.4))
    # Row 1: 8 High-Current Smart Power Stage (DrMOS) MOSFET Packages!
    for i in range(8):
        mx = 80 + i * 56
        s.append(rrect(mx, 294, 44, 52, 5, fill="white", sw=2.6))
        s.append(rect(mx + 8, 304, 28, 32, fill="white", sw=1.8))
        s.append(line(mx + 22, 266, mx + 22, 294, sw=2.0))
        s.append(line(mx + 22, 346, mx + 22, 376, sw=2.0))
    # Row 2: 8 Heavy Cubic Molded-Alloy Ferrite Inductors (Chokes)!
    for i in range(8):
        cx = 76 + i * 56
        s.append(rrect(cx, 376, 52, 62, 7, fill="white", sw=3.2))
        s.append(rrect(cx + 9, 386, 34, 42, 4, fill="white", sw=2.0))
        s.append(line(cx + 26, 438, cx + 26, 474, sw=2.0))
    # Row 3: 8 Cylindrical Solid-Polymer Electrolytic Filter Capacitors!
    for i in range(8):
        kx = 102 + i * 56
        s.append(oval(kx, 502, 24, 24, fill="white", sw=3.0))
        s.append(oval(kx, 502, 16, 16, fill="white", sw=2.0))
        s.append(line(kx - 14, 502, kx + 14, 502, sw=1.8))
    # Bottom Digital Multi-Phase PWM Controller IC + Copper Bus Bars + 8-Pin EPS Power Plugs!
    ic_chip(s, 232, 586, 136, 98, pins_x=7, pins_y=5, sw=3.2)
    # Twin 8-Pin EPS12V Power Input Sockets flanking PWM controller!
    for ex in (76, 412):
        s.append(rrect(ex, 578, 112, 114, 10, fill="white", sw=3.4))
        for r in range(2):
            for c in range(4):
                s.append(rect(ex + 12 + c * 23, 598 + r * 42, 17, 30, fill="white", sw=2.0))
    return s


def draw_15_pcie5_expansion_bus_cutaway():
    s = draft_frame("blueprint")
    # High-Speed PCIe 5.0 x16 Expansion Slot with Serpentine Length-Matched Differential Traces!
    # Upper Add-In Card Gold Edge-Finger Tongue hovering ready to dock into slot!
    s.append(rrect(76, 92, 448, 152, 12, fill="white", sw=3.8))
    # Gold contact fingers descending from edge card (x1 + x16 divided by key notch)
    s.append(rect(98, 244, 86, 56, fill="white", sw=3.0))
    s.append(rect(206, 244, 296, 56, fill="white", sw=3.0))
    for px in range(106, 180, 10):
        s.append(line(px, 248, px, 296, sw=2.0))
    for px in range(216, 496, 10):
        s.append(line(px, 248, px, 296, sw=2.0))
    # Card SMD coupling capacitors above gold fingers
    for cx in range(104, 490, 26):
        s.append(rrect(cx, 198, 16, 30, 4, fill="white", sw=1.8))
    ic_chip(s, 242, 108, 116, 72, pins_x=6, pins_y=3, sw=2.6)
    # Center Steel-Armored PCIe 5.0 x16 Slot Housing with Locking Butterfly Retention Latch!
    s.append(rrect(76, 344, 434, 82, 10, fill="white", sw=4.2))
    s.append(rrect(94, 368, 86, 34, 4, fill="white", sw=2.8))
    s.append(rrect(202, 368, 288, 34, 4, fill="white", sw=2.8))
    # Hinged quick-release GPU locking latch on right end of slot
    s.append(poly([(510, 352), (546, 336), (546, 412), (510, 418)], fill="white", sw=3.4))
    # Lower PCB Zone: Intricate Length-Matched Serpentine Differential Trace Routing!
    s.append(rrect(76, 456, 448, 246, 12, fill="white", sw=3.4))
    for lane in range(6):
        lx = 104 + lane * 68
        # Serpentine squiggle trace path matching high-speed signal propagation delay!
        pts = [
            (lx, 426), (lx, 488), (lx + 24, 488), (lx + 24, 514),
            (lx, 514), (lx, 540), (lx + 24, 540), (lx + 24, 566),
            (lx, 566), (lx, 616), (lx + 18, 636), (lx + 18, 686),
        ]
        for i in range(len(pts) - 1):
            s.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], sw=2.2))
        s.append(oval(lx + 18, 686, 9, 9, fill="white", sw=2.2))
        s.append(oval(lx + 42, 660, 7, 7, fill="white", sw=2.0))
    return s


def draw_16_bga_chip_reballing_grid():
    s = draft_frame("medallion")
    # Isometric Macro Cutaway of a Ball Grid Array (BGA) Processor Solder-Ball Matrix!
    # Tilted square silicon package top face
    s.append(poly([(76, 286), (300, 152), (524, 286), (300, 420)], fill="white", sw=4.0))
    s.append(poly([(136, 286), (300, 188), (464, 286), (300, 384)], fill="white", sw=2.8))
    # Laser-etched silicon die quadrant lines on top face
    s.append(line(218, 237, 382, 335, sw=2.0))
    s.append(line(382, 237, 218, 335, sw=2.0))
    # Lower PCB Land-Pad Diamond Grid catching the spherical solder balls!
    s.append(poly([(76, 514), (300, 380), (524, 514), (300, 648)], fill="white", sw=4.0))
    s.append(poly([(76, 514), (300, 648), (300, 682), (76, 548)], fill="white", sw=3.6))
    s.append(poly([(524, 514), (300, 648), (300, 682), (524, 548)], fill="white", sw=3.6))
    # 5x5 Isometric Matrix of Gleaming Spherical BGA Solder Balls Suspended Between Chip & PCB!
    for r in range(5):
        for c in range(5):
            bx = 300 + (c - r) * 42
            by = 398 + (c + r) * 25
            # Land pad ring on PCB directly beneath ball
            s.append(oval(bx, by + 22, 13, 8, fill="white", sw=1.8))
            # Spherical solder ball
            s.append(oval(bx, by, 14, 14, fill="white", sw=2.6))
            s.append(oval(bx - 4, by - 4, 4, 4, fill="white", sw=1.6))
    # Top stencil alignment bracket floating neatly at crown
    s.append(rrect(198, 86, 204, 42, 8, fill="white", sw=2.8))
    for sx in range(218, 392, 28):
        s.append(oval(sx, 107, 7, 7, fill="white", sw=2.0))
    return s


def draw_17_open_source_microcontroller_pcb():
    s = draft_frame("blueprint")
    # Precision Engineering Blueprint of an Open-Source Maker Microcontroller Board (Arduino-class)!
    # Classic notched PCB silhouette
    s.append(poly([
        (98, 96), (484, 96), (506, 122), (506, 656),
        (480, 686), (98, 686),
    ], fill="white", sw=4.2))
    # Top-left USB-B Metallic Port + Top-right DC Barrel Power Jack!
    s.append(rrect(134, 72, 106, 114, 8, fill="white", sw=3.6))
    s.append(rrect(154, 98, 66, 66, 6, fill="white", sw=2.4))
    s.append(rrect(368, 72, 92, 114, 8, fill="white", sw=3.6))
    s.append(oval(414, 128, 22, 22, fill="white", sw=2.6))
    # Left 16-Pin Digital I/O Female Header Strip & Right 14-Pin Power/Analog Header Strip!
    s.append(rrect(112, 236, 36, 412, 5, fill="white", sw=3.0))
    for py in range(252, 636, 26):
        s.append(rect(122, py, 16, 14, fill="white", sw=1.8))
    s.append(rrect(452, 236, 36, 412, 5, fill="white", sw=3.0))
    for py in range(252, 636, 26):
        s.append(rect(462, py, 16, 14, fill="white", sw=1.8))
    # Main 28-Pin Dual-Inline (DIP) ATmega Microcontroller IC seated in socket!
    s.append(rrect(246, 312, 108, 266, 8, fill="white", sw=3.6))
    s.append(oval(300, 326, 14, 14, fill="white", sw=2.4))
    for py in range(334, 566, 24):
        s.append(rect(232, py, 14, 12, fill="white", sw=2.0))
        s.append(rect(354, py, 14, 12, fill="white", sw=2.0))
    # USB-to-Serial Interface IC, 16MHz Metallic Quartz Crystal Oscillator & Voltage Regulator!
    ic_chip(s, 176, 212, 62, 62, pins_x=4, pins_y=4, sw=2.4)
    s.append(rrect(268, 226, 76, 34, 14, fill="white", sw=2.8))
    s.append(rrect(368, 212, 62, 64, 6, fill="white", sw=2.8))
    # Cylindrical smoothing capacitors, Tactile Reset Switch & 6-Pin ICSP Programming Header!
    s.append(oval(400, 318, 22, 22, fill="white", sw=2.6))
    s.append(oval(400, 376, 22, 22, fill="white", sw=2.6))
    s.append(rrect(176, 594, 54, 54, 8, fill="white", sw=2.8))
    s.append(oval(203, 621, 14, 14, fill="white", sw=2.4))
    # 2x3 ICSP Pin Header at bottom-center
    s.append(rrect(264, 608, 76, 52, 6, fill="white", sw=2.8))
    for r in range(2):
        for c in range(3):
            s.append(oval(280 + c * 22, 624 + r * 20, 5, 5, fill="white", sw=1.8))
    return s


def draw_18_psu_internal_circuitry_cutaway():
    s = draft_frame("corners")
    # Open-Lid Top-Down Engineering Cutaway of a 1200W Switching Power Supply Internal PCB!
    s.append(rrect(68, 96, 464, 608, 16, fill="white", sw=4.2))
    s.append(rrect(88, 116, 424, 568, 10, fill="white", sw=2.8))
    # Top-Left: AC Input EMI Filter Stage with Y-Caps & Common-Mode Choke Coil!
    s.append(rrect(106, 134, 152, 126, 8, fill="white", sw=2.8))
    s.append(oval(156, 196, 34, 34, fill="white", sw=2.8))
    s.append(oval(156, 196, 16, 16, fill="white", sw=2.2))
    s.append(rrect(204, 154, 40, 82, 6, fill="white", sw=2.4))
    # Top-Right: Twin Giant 450V Primary Bulk Electrolytic Capacitors!
    for cx in (344, 444):
        s.append(oval(cx, 196, 44, 44, fill="white", sw=3.4))
        s.append(oval(cx, 196, 32, 32, fill="white", sw=2.2))
        s.append(line(cx - 24, 196, cx + 24, 196, sw=2.0))
        s.append(line(cx, 172, cx, 220, sw=2.0))
    # Center-Left & Center-Right: Extruded Aluminum Finned MOSFET Bridge Heatsinks!
    for hy in (294, 434):
        s.append(rrect(106, hy, 388, 42, 6, fill="white", sw=3.2))
        for fx in range(124, 480, 22):
            s.append(line(fx, hy + 4, fx, hy + 38, sw=1.8))
    # Central High-Frequency Switching Main Transformer & Twin Toroidal Copper Output Coils!
    s.append(rrect(224, 344, 152, 82, 8, fill="white", sw=3.4))
    for tx in range(244, 364, 18):
        s.append(line(tx, 352, tx, 418, sw=2.0))
    # Twin copper-wound toroid inductors flanking main transformer
    for tx in (152, 448):
        s.append(oval(tx, 385, 38, 38, fill="white", sw=3.2))
        s.append(oval(tx, 385, 16, 16, fill="white", sw=2.4))
        for ang in range(0, 360, 36):
            rad = math.radians(ang)
            s.append(line(tx + math.cos(rad) * 16, 385 + math.sin(rad) * 16,
                          tx + math.cos(rad) * 38, 385 + math.sin(rad) * 38, sw=1.8))
    # Secondary DC-DC Daughterboard + Row of Output Filter Capacitors + Modular Backplane!
    for cx in range(126, 486, 56):
        s.append(oval(cx, 524, 22, 22, fill="white", sw=2.6))
        s.append(oval(cx, 524, 10, 10, fill="white", sw=1.8))
    s.append(rrect(106, 576, 388, 88, 8, fill="white", sw=3.4))
    for px in range(122, 474, 62):
        s.append(rrect(px, 594, 48, 52, 5, fill="white", sw=2.4))
    return s


def draw_19_audio_dac_vacuum_tube_pcb():
    s = draft_frame("arch")
    # Audiophile PC Audio DAC & Dual Vacuum Tube Preamp Engineering Cutaway!
    # Twin Glowing Glass Triode Vacuum Tubes rising cleanly above the chassis!
    for tx in (206, 394):
        # Glass vacuum tube envelope with top exhaust pip!
        s.append(rrect(tx - 54, 134, 108, 224, 48, fill="white", sw=4.0))
        s.append(poly([(tx - 10, 134), (tx, 108), (tx + 10, 134)], fill="white", sw=3.0))
        # Internal mica spacers, metallic anode plate, control grid coil & glowing heater filament!
        s.append(line(tx - 44, 186, tx + 44, 186, sw=2.2))
        s.append(line(tx - 44, 304, tx + 44, 304, sw=2.2))
        s.append(rrect(tx - 32, 198, 64, 96, 8, fill="white", sw=2.8))
        for gy in (216, 234, 252, 270):
            s.append(line(tx - 24, gy, tx + 24, gy, sw=1.8))
        s.append(line(tx, 186, tx, 304, sw=2.2))
        # Ceramic 9-pin socket collar & gold tube pins
        s.append(rrect(tx - 60, 344, 120, 34, 8, fill="white", sw=3.4))
    # Main Brushed-Aluminum Audiophile DAC Open Chassis Revealing Internal Circuitry!
    s.append(rrect(68, 378, 464, 304, 16, fill="white", sw=4.4))
    # Left: Shielded Toroidal Audio Power Transformer
    s.append(oval(158, 530, 68, 68, fill="white", sw=3.6))
    s.append(oval(158, 530, 44, 44, fill="white", sw=2.4))
    s.append(oval(158, 530, 18, 18, fill="white", sw=2.6))
    # Center: High-Precision Reference Audio DAC Chip + Dual Master Clock Oscillators!
    ic_chip(s, 256, 434, 88, 88, pins_x=5, pins_y=5, sw=2.8)
    s.append(rrect(256, 566, 88, 34, 8, fill="white", sw=2.6))
    s.append(rrect(256, 616, 88, 34, 8, fill="white", sw=2.6))
    # Right: Quad Boutique Film Coupling Capacitors + Balanced XLR/RCA Output Stage!
    for r in range(2):
        for c in range(2):
            s.append(rrect(384 + c * 64, 414 + r * 72, 52, 56, 10, fill="white", sw=2.8))
    for rx in (404, 474):
        s.append(oval(rx, 614, 28, 28, fill="white", sw=3.2))
        s.append(oval(rx, 614, 12, 12, fill="white", sw=2.2))
    return s


def draw_20_rf_transceiver_trace_antenna():
    s = draft_frame("blueprint")
    # High-Frequency RF Wireless Transceiver PCB with Meandering Serpentine Trace Antenna!
    s.append(rrect(88, 92, 424, 616, 16, fill="white", sw=4.2))
    # TOP ZONE: Iconic Meandering 2.4GHz/5GHz Planar Inverted-F Copper Trace Antenna!
    s.append(rrect(112, 114, 376, 152, 8, fill="white", sw=2.8))
    ant_pts = [
        (134, 246), (134, 134), (174, 134), (174, 232),
        (214, 232), (214, 134), (254, 134), (254, 232),
        (294, 232), (294, 134), (334, 134), (334, 232),
        (374, 232), (374, 134), (414, 134), (414, 232),
        (454, 232), (454, 134),
    ]
    s.append(ribbon(ant_pts, width=14, fill="white", sw=2.6))
    # Via-Stitched RF Ground-Plane Fence separating antenna from digital circuitry!
    s.append(line(106, 286, 494, 286, sw=2.8))
    for vx in range(118, 488, 26):
        s.append(oval(vx, 286, 6, 6, fill="white", sw=2.0))
    # Impedance-Matching Pi-Network (Inductor + Twin Shunt Capacitors) + Twin Coaxial U.FL Connectors!
    for ux in (148, 452):
        s.append(oval(ux, 344, 26, 26, fill="white", sw=3.0))
        s.append(oval(ux, 344, 11, 11, fill="white", sw=2.2))
    s.append(rrect(224, 326, 44, 36, 5, fill="white", sw=2.4))
    s.append(rrect(280, 326, 40, 36, 5, fill="white", sw=2.4))
    s.append(rrect(332, 326, 44, 36, 5, fill="white", sw=2.4))
    # Center Stamped Stainless-Steel RF EMI Shield Can with Geometric Ventilation Cutouts!
    s.append(rrect(128, 396, 344, 204, 12, fill="white", sw=3.8))
    s.append(rrect(148, 416, 304, 164, 8, fill="white", sw=2.6))
    # Shield laser-cut symbol & radio wave icon
    s.append(oval(300, 498, 44, 44, fill="white", sw=2.8))
    open_arc_curve(s, 300, 498, 68, 68, -45, 45, steps=8, sw=2.4)
    open_arc_curve(s, 300, 498, 68, 68, 135, 225, steps=8, sw=2.4)
    open_arc_curve(s, 300, 498, 92, 92, -45, 45, steps=10, sw=2.2)
    open_arc_curve(s, 300, 498, 92, 92, 135, 225, steps=10, sw=2.2)
    # Bottom Castellated Gold Half-Moon Edge Solder Pads along bottom of RF module!
    for px in range(122, 486, 28):
        s.append(rrect(px, 656, 18, 44, 6, fill="white", sw=2.4))
    return s


# ===========================================================================
# 21–25: EXTREME COOLING & MECHANICAL PC CUTAWAYS (PART 1)
# ===========================================================================

def draw_21_dual_loop_watercooled_pc():
    s = draft_frame("corners")
    # Flagship Hard-Line Dual-Loop Custom Watercooled Showcase PC Full Engineering Cutaway!
    s.append(rrect(68, 86, 464, 616, 18, fill="white", sw=4.4))
    s.append(rrect(88, 106, 424, 576, 10, fill="white", sw=2.8))
    # Top 360mm Radiator + Triple Fans
    s.append(rrect(104, 118, 392, 54, 6, fill="white", sw=3.2))
    for fx in range(120, 484, 20):
        s.append(line(fx, 124, fx, 166, sw=1.6))
    # Right Front Vertical 360mm Radiator with 3 Side-Profile Fans
    s.append(rrect(448, 184, 52, 412, 6, fill="white", sw=3.2))
    for fy in range(202, 584, 24):
        s.append(line(454, fy, 494, fy, sw=1.6))
    # CPU Monoblock Waterblock + 4 RAM Sticks on Upper-Left Motherboard!
    s.append(rrect(152, 234, 104, 104, 10, fill="white", sw=3.4))
    s.append(reg_poly(204, 286, 30, 6, rot_deg=30, fill="white", sw=2.4))
    for rx in (272, 290, 308, 326):
        s.append(rrect(rx, 212, 12, 134, 4, fill="white", sw=2.2))
    # Full-Cover Acrylic GPU Waterblock mounted vertically in middle!
    s.append(rrect(112, 396, 224, 108, 10, fill="white", sw=3.6))
    s.append(rrect(132, 414, 144, 72, 6, fill="white", sw=2.4))
    for gx in range(148, 266, 18):
        s.append(line(gx, 420, gx, 480, sw=1.8))
    # Twin Cylindrical Acrylic Reservoir & D5 Pump Columns on Right!
    for rx in (368, 414):
        s.append(rrect(rx - 18, 286, 36, 232, 14, fill="white", sw=3.2))
        s.append(line(rx - 16, 336, rx + 16, 336, sw=2.2))
        s.append(rrect(rx - 20, 518, 40, 46, 6, fill="white", sw=3.0))
    # Crisp 90-Degree Hard-Line Rigid Coolant Tubes with Compression Fittings!
    s.append(ribbon([(204, 234), (204, 194), (368, 194), (368, 286)], width=12, fill="white", sw=2.6))
    s.append(ribbon([(204, 338), (204, 396)], width=12, fill="white", sw=2.6))
    s.append(ribbon([(336, 444), (368, 444)], width=12, fill="white", sw=2.6))
    s.append(ribbon([(174, 504), (174, 574), (414, 574), (414, 564)], width=12, fill="white", sw=2.6))
    # Bottom PSU Shroud with Digital Coolant Temperature & Flow Readout!
    s.append(rrect(104, 608, 392, 62, 8, fill="white", sw=3.4))
    s.append(rrect(134, 622, 134, 34, 6, fill="white", sw=2.4))
    s.append(oval(324, 639, 18, 18, fill="white", sw=2.4))
    return s


def draw_22_gpu_vapor_chamber_exploded():
    s = draft_frame("blueprint")
    # Exploded 3-Layer Isometric Graphics Card Blueprint: PCB + Vapor Chamber Fin Stack + Triple-Fan Shroud!
    # Vertical exploded assembly guide lines behind all 3 layers!
    for gx, y1, y2 in ((88, 204, 568), (512, 194, 564), (300, 224, 540)):
        s.append(line(gx, y1, gx, y2, sw=1.6))
    # LAYER 1 (Top): Sculpted Triple-Fan Shroud Hovering Above!
    s.append(poly([(68, 174), (464, 96), (532, 174), (136, 252)], fill="white", sw=3.8))
    for fx, fy in ((198, 194), (300, 174), (402, 154)):
        s.append(oval(fx, fy, 42, 26, fill="white", sw=2.8))
        s.append(oval(fx, fy, 14, 9, fill="white", sw=2.2))
        for ang in range(0, 360, 60):
            rad = math.radians(ang)
            s.append(line(fx + math.cos(rad) * 14, fy + math.sin(rad) * 9,
                          fx + math.cos(rad) * 40, fy + math.sin(rad) * 24, sw=1.8))
    # LAYER 2 (Middle): Dense Aluminum Fin Array + Copper Vapor-Chamber Coldplate & Heatpipes!
    s.append(poly([(68, 376), (464, 298), (532, 376), (136, 454)], fill="white", sw=3.8))
    s.append(poly([(68, 376), (136, 454), (136, 488), (68, 410)], fill="white", sw=3.2))
    s.append(poly([(136, 454), (532, 376), (532, 410), (136, 488)], fill="white", sw=3.2))
    # 16 dense parallel cooling fins slicing cleanly across the isometric heatsink block!
    for k in range(1, 16):
        t = k / 16.0
        x1 = 68 + 396 * t
        y1 = 376 - 78 * t
        s.append(line(x1, y1, x1 + 68, y1 + 78, sw=1.7))
    # LAYER 3 (Bottom): Detailed Graphics Card PCB with Central GPU Die, VRAM Chips & VRM Bank!
    s.append(poly([(68, 578), (464, 500), (532, 578), (136, 656)], fill="white", sw=4.0))
    # Central GPU Silicon Die on PCB
    s.append(poly([(224, 588), (296, 574), (324, 606), (252, 620)], fill="white", sw=3.2))
    # Surrounding VRAM chips & VRM chokes cleanly inset within PCB outline
    for vx, vy in ((198, 568), (244, 558), (290, 548), (336, 566), (344, 594), (210, 610), (392, 542), (416, 568)):
        s.append(rrect(vx, vy, 22, 16, 4, fill="white", sw=2.0))
    return s


def draw_23_dual_tower_heatpipe_cooler():
    s = draft_frame("corners")
    # Architectural Cross-Section of a Flagship Dual-Tower 6-Heatpipe Air CPU Cooler!
    # Precision Copper Cold-Plate Base Block at bottom center
    s.append(rrect(218, 618, 164, 48, 8, fill="white", sw=4.0))
    s.append(rrect(168, 658, 264, 22, 6, fill="white", sw=3.2))
    # 6 Symmetrical U-Shaped Copper Heatpipes sweeping from cold-plate up through BOTH fin towers!
    for side in (-1, 1):
        for idx, offset_x in enumerate((56, 108, 160)):
            tx = 300 + side * offset_x
            bx = 300 + side * (18 + idx * 24)
            s.append(ribbon([(bx, 622), (bx, 566), (tx, 524), (tx, 128)], width=14, fill="white", sw=2.6))
            # Soldered copper heatpipe end-cap domes protruding above top fin!
            s.append(oval(tx, 122, 9, 9, fill="white", sw=2.4))
    # LEFT & RIGHT Stacked Aluminum Fin Towers (14 crisp parallel horizontal fins each)!
    for tower_x in (92, 336):
        s.append(rrect(tower_x, 142, 172, 368, 8, fill="white", sw=3.6))
        for fy in range(164, 502, 24):
            s.append(line(tower_x + 4, fy, tower_x + 168, fy, sw=2.0))
    # Central Sandwiched High-Static-Pressure 140mm Fan between the twin towers!
    s.append(rrect(270, 174, 60, 316, 8, fill="white", sw=3.6))
    for by in range(194, 476, 36):
        s.append(poly([(276, by), (324, by + 16), (324, by + 28), (276, by + 12)], fill="white", sw=2.0))
    # Side-mounted front intake fan silhouette clipped cleanly to left tower
    s.append(rrect(58, 212, 34, 264, 8, fill="white", sw=3.2))
    for by in range(232, 464, 34):
        s.append(line(62, by, 88, by + 14, sw=1.8))
    return s


def draw_24_immersion_cooling_tank_rig():
    s = draft_frame("blueprint")
    # Cutaway Engineering View of a Dielectric-Fluid Immersion Cooling Server Bath Tank!
    # Main Stainless-Steel Insulated Immersion Bath Tank
    s.append(rrect(76, 264, 448, 376, 16, fill="white", sw=4.4))
    # Hinged hydraulic lid propped open above tank!
    s.append(poly([(98, 126), (502, 126), (524, 264), (76, 264)], fill="white", sw=3.8))
    s.append(line(124, 264, 156, 152, sw=3.0))
    s.append(line(476, 264, 444, 152, sw=3.0))
    # Clear cutaway front window showing dielectric coolant wave line & 6 submerged blade servers!
    s.append(rrect(104, 316, 392, 294, 10, fill="white", sw=3.2))
    # Wavy dielectric liquid fluid meniscus across upper window
    s.extend(open_curve([(106, 356), (176, 344), (248, 366), (324, 344), (402, 366), (494, 352)], sw=2.6))
    # 6 Vertical High-Density Immersion Server Blades standing submerged inside tank!
    for i in range(6):
        bx = 122 + i * 60
        s.append(rrect(bx, 386, 46, 206, 6, fill="white", sw=2.8))
        # Blade handle tab & vertical fin lines
        s.append(rrect(bx + 10, 368, 26, 18, 4, fill="white", sw=2.2))
        s.append(line(bx + 16, 404, bx + 16, 574, sw=1.6))
        s.append(line(bx + 30, 404, bx + 30, 574, sw=1.6))
    # Rising dielectric vapor bubbles above hot server blades!
    for bx, by, br in ((152, 336, 7), (218, 328, 9), (288, 338, 6), (356, 326, 8), (434, 336, 7)):
        s.append(oval(bx, by, br, br, fill="white", sw=2.0))
    # Under-tank External Heat Exchanger, Pump & Insulated Piping Manifold!
    s.append(rrect(112, 640, 148, 68, 10, fill="white", sw=3.4))
    fan_wheel(s, 186, 674, 26, blades=6, hub_r=8, sw=1.8)
    s.append(rrect(340, 640, 148, 68, 10, fill="white", sw=3.4))
    for gx in range(358, 474, 18):
        s.append(line(gx, 650, gx, 698, sw=1.8))
    s.append(ribbon([(260, 674), (340, 674)], width=16, fill="white", sw=2.8))
    return s


def draw_25_360mm_copper_radiator_cutaway():
    s = draft_frame("double")
    # Detailed Mechanical Cross-Section of a Thick 360mm Liquid-Cooling Radiator + 3 Pressure Fans!
    # Left & Right Brass End-Tank Coolant Chambers with G1/4 Threaded Ports!
    s.append(rrect(76, 114, 448, 66, 12, fill="white", sw=4.0))
    s.append(rrect(76, 624, 448, 66, 12, fill="white", sw=4.0))
    # Top threaded inlet & outlet compression port bungs
    for px in (164, 436):
        s.append(rrect(px - 26, 82, 52, 34, 6, fill="white", sw=3.4))
        s.append(oval(px, 147, 16, 16, fill="white", sw=2.6))
    # Main Radiator Core Shroud split cleanly down the middle: Left = Exposed Louver Fins & Tubes, Right = 3 Mounted Fans!
    s.append(rrect(88, 180, 424, 444, 10, fill="white", sw=4.0))
    # LEFT HALF (Exposed Internal Radiator Core): Vertical flat brass coolant tubes + zigzag corrugated louver fins!
    for tx in (116, 164, 212, 260):
        s.append(rect(tx, 180, 16, 444, fill="white", sw=2.6))
    for col_x in (132, 180, 228):
        for zy in range(192, 610, 22):
            s.append(line(col_x, zy, col_x + 32, zy + 11, sw=1.8))
            s.append(line(col_x + 32, zy + 11, col_x, zy + 22, sw=1.8))
    # RIGHT HALF: Triple 120mm High-Static-Pressure Cooling Fans mounted vertically!
    for fy in (254, 402, 550):
        s.append(rrect(306, fy - 68, 192, 136, 14, fill="white", sw=3.2))
        fan_wheel(s, 402, fy, 56, blades=9, hub_r=17, sw=2.2)
        for sx in (322, 482):
            for sy in (fy - 54, fy + 54):
                s.append(oval(sx, sy, 5, 5, fill="white", sw=1.8))
    return s


PART_1A_ITEMS = [
    # 1. Silicon Chips & Microarchitecture Blueprints (1–10)
    ("Multi-Core CPU Silicon Die Floorplan", "Silicon Chips & Microarchitecture Blueprints", draw_01_multicore_cpu_die_floorplan),
    ("300mm Photolithography Silicon Wafer", "Silicon Chips & Microarchitecture Blueprints", draw_02_silicon_wafer_300mm),
    ("3D Stacked HBM Chiplet Interposer", "Silicon Chips & Microarchitecture Blueprints", draw_03_3d_hbm_chiplet_interposer),
    ("Flagship GPU Shader Matrix Blueprint", "Silicon Chips & Microarchitecture Blueprints", draw_04_gpu_shader_matrix_blueprint),
    ("EUV Lithography Optics & Wafer Stage", "Silicon Chips & Microarchitecture Blueprints", draw_05_euv_lithography_optics),
    ("CPU LGA Pin Grid & Socket Retention", "Silicon Chips & Microarchitecture Blueprints", draw_06_lga_cpu_socket_mechanism),
    ("Quantum Computing Cryogenic Chandelier", "Silicon Chips & Microarchitecture Blueprints", draw_07_quantum_cryogenic_chandelier),
    ("FPGA Configurable Logic Array Fabric", "Silicon Chips & Microarchitecture Blueprints", draw_08_fpga_logic_array_fabric),
    ("Neuromorphic AI Brain-Chip Architecture", "Silicon Chips & Microarchitecture Blueprints", draw_09_neuromorphic_ai_brain_chip),
    ("FinFET Nanoscale Transistor Cross-Section", "Silicon Chips & Microarchitecture Blueprints", draw_10_finfet_transistor_cross_section),
    # 2. Motherboards, Circuits & PCB Engineering (11–20)
    ("E-ATX Flagship Server Motherboard Blueprint", "Motherboards, Circuits & PCB Engineering", draw_11_dual_socket_server_motherboard),
    ("Multi-Layer PCB Trace & Via Cross-Section", "Motherboards, Circuits & PCB Engineering", draw_12_multilayer_pcb_via_cutaway),
    ("Digital Logic Gate Adder Schematic", "Motherboards, Circuits & PCB Engineering", draw_13_digital_logic_gate_adder),
    ("16-Phase VRM Power Delivery Circuitry", "Motherboards, Circuits & PCB Engineering", draw_14_vrm_power_delivery_circuitry),
    ("High-Speed PCIe 5.0 Expansion Bus Cutaway", "Motherboards, Circuits & PCB Engineering", draw_15_pcie5_expansion_bus_cutaway),
    ("BGA Chip Soldering & Reballing Grid", "Motherboards, Circuits & PCB Engineering", draw_16_bga_chip_reballing_grid),
    ("Open-Source Microcontroller PCB Blueprint", "Motherboards, Circuits & PCB Engineering", draw_17_open_source_microcontroller_pcb),
    ("Modular Power Supply Internal Circuitry", "Motherboards, Circuits & PCB Engineering", draw_18_psu_internal_circuitry_cutaway),
    ("Audio DAC & Vacuum Tube Preamp PCB", "Motherboards, Circuits & PCB Engineering", draw_19_audio_dac_vacuum_tube_pcb),
    ("RF Wireless Transceiver & Trace Antenna", "Motherboards, Circuits & PCB Engineering", draw_20_rf_transceiver_trace_antenna),
    # 3. Extreme Cooling & Mechanical PC Cutaways (21–25)
    ("Hard-Line Dual-Loop Watercooled PC Cutaway", "Extreme Cooling & Mechanical PC Cutaways", draw_21_dual_loop_watercooled_pc),
    ("GPU Vapor Chamber & Triple-Fan Exploded", "Extreme Cooling & Mechanical PC Cutaways", draw_22_gpu_vapor_chamber_exploded),
    ("Dual-Tower 6-Heatpipe CPU Cooler Cutaway", "Extreme Cooling & Mechanical PC Cutaways", draw_23_dual_tower_heatpipe_cooler),
    ("Server-Grade Immersion Cooling Tank Rig", "Extreme Cooling & Mechanical PC Cutaways", draw_24_immersion_cooling_tank_rig),
    ("360mm Copper Radiator & Fan Cross-Section", "Extreme Cooling & Mechanical PC Cutaways", draw_25_360mm_copper_radiator_cutaway),
]
