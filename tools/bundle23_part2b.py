"""
Bundle 23 Part 2B — Drawings 76–100 (Hard Level: Computer Architecture & Circuit Engineering)
  76–80: Network, Telecom & Photonic Routing (Part 2)
  81–90: Precision Displays, Sensors & Audio/Video DSP
  91–100: Frontier & Future Computing Architectures
All coordinates strictly within x=[44..556], y=[44..756] on 600x800 canvas.
"""
import math
from bundle_uniqueness import poly, oval, rrect, line
from bundle23_part1a import (
    rect,
    ribbon,
    reg_poly,
    open_arc_curve,
    draft_frame,
    fan_wheel,
    ic_chip,
)
from bundle23_part2a import gear_wheel, open_curve


# ===========================================================================
# 76–80: NETWORK, TELECOM & PHOTONIC ROUTING (PART 2)
# ===========================================================================

def draw_76_sdr_spectrum_analyzer():
    s = draft_frame("blueprint")
    # Benchtop RF Software-Defined Radio & Real-Time FFT Waterfall Spectrum Analyzer Blueprint!
    s.append(rrect(64, 92, 472, 612, 16, fill="white", sw=4.2))
    # Upper-Half Graticule FFT RF Spectrum Plot Screen with Sharp Carrier Harmonic Spikes!
    s.append(rrect(88, 118, 424, 294, 10, fill="white", sw=3.4))
    # Precision RF decibel graticule grid lines
    for gx in range(138, 492, 54):
        s.append(line(gx, 122, gx, 408, sw=1.3))
    for gy in range(166, 392, 48):
        s.append(line(92, gy, 508, gy, sw=1.3))
    # Dramatic RF Carrier Peak & Modulated Sideband Waveform Trace across screen!
    wave = [
        (96, 366), (124, 354), (144, 368), (172, 266), (186, 362),
        (216, 348), (244, 312), (264, 358), (298, 148), (324, 356),
        (356, 302), (376, 354), (414, 212), (434, 358), (468, 344), (502, 364),
    ]
    for i in range(len(wave) - 1):
        s.append(line(wave[i][0], wave[i][1], wave[i + 1][0], wave[i + 1][1], sw=3.0))
    # Lower-Left Tactile Frequency-Entry Numeric Keypad & Function Softkeys
    for r in range(4):
        for c in range(4):
            s.append(rrect(94 + c * 46, 444 + r * 54, 36, 40, 6, fill="white", sw=2.4))
    # Lower-Center Large Precision Weighted Optical Rotary Tuning Encoder Wheel!
    s.append(oval(356, 544, 62, 62, fill="white", sw=3.8))
    s.append(oval(356, 544, 42, 42, fill="white", sw=2.4))
    s.append(oval(376, 526, 12, 12, fill="white", sw=2.2))  # Finger spinner dimple
    # Lower-Right Dual Precision Type-N / SMA Gold RF Coaxial Input Ports & Attenuator Indicators!
    for py in (476, 578):
        s.append(oval(468, py, 32, 32, fill="white", sw=3.2))
        s.append(reg_poly(468, py, 20, 6, rot_deg=30, fill="white", sw=2.2))
        s.append(oval(468, py, 8, 8, fill="white", sw=2.0))
    s.append(rrect(288, 636, 216, 44, 6, fill="white", sw=2.6))
    return s


def draw_77_fiber_patch_panel_crossconnect():
    s = draft_frame("corners")
    # High-Density 96-Port LC Duplex Optical Fiber Cross-Connect Patch Panel & Braided Cable Loom!
    # Left & Right Vertical Cable-Management Finger-Duct Channels
    for dx in (66, 488):
        s.append(rrect(dx, 92, 46, 616, 8, fill="white", sw=3.4))
        for fy in range(126, 686, 36):
            s.append(line(dx + 6, fy, dx + 40, fy, sw=2.0))
    # 3 Stacked 1U Rackmount LC Duplex Fiber Patch Cassette Bays (Top, Mid, Bottom)!
    bay_ys = [108, 318, 528]
    for by in bay_ys:
        s.append(rrect(122, by, 356, 118, 8, fill="white", sw=3.8))
        # 2 rows x 6 LC Duplex Fiber Couplers per bay
        for r in range(2):
            for c in range(6):
                px = 142 + c * 54
                py = by + 18 + r * 46
                s.append(rect(px, py, 44, 34, fill="white", sw=2.2))
                s.append(line(px + 22, py, px + 22, py + 34, sw=1.8))
    # Graceful Cascading Fiber-Optic Patch Cords Routing Cleanly Between Bays via Finger Ducts!
    cords = [
        [(164, 226), (118, 272), (164, 318)],
        [(218, 226), (164, 286), (272, 318)],
        [(380, 226), (434, 274), (434, 318)],
        [(326, 226), (484, 272), (484, 528)],
        [(218, 436), (144, 484), (218, 528)],
        [(272, 436), (300, 492), (380, 528)],
        [(434, 436), (482, 484), (434, 528)],
    ]
    for pts in cords:
        open_curve(s, pts, sw=3.4)
    # Bottom Horizontal Strain-Relief Lacing Bar & Optical Power Meter Probe!
    s.append(rrect(122, 662, 356, 34, 6, fill="white", sw=3.0))
    return s


def draw_78_microwave_backhaul_tower():
    s = draft_frame("arch")
    # Structural Steel Lattice Telecom Backhaul Tower with Twin Shrouded Microwave Horn Drums & Waveguides!
    # Tapered Cross-Braced Steel Truss Lattice Spire rising from concrete foundation!
    s.append(rrect(126, 668, 348, 34, 6, fill="white", sw=4.0))
    # Left & Right main tapered steel corner legs
    s.append(line(174, 668, 268, 128, sw=4.0))
    s.append(line(426, 668, 332, 128, sw=4.0))
    # Central vertical pressurized elliptical waveguide feeder trunk
    s.append(rect(288, 128, 24, 540, fill="white", sw=2.8))
    # Horizontal & X-braced diagonal steel lattice bays climbing the entire tower!
    levels = [668, 578, 488, 398, 308, 218, 128]
    for i in range(len(levels) - 1):
        y1, y2 = levels[i], levels[i + 1]
        t1 = (668 - y1) / 540.0
        t2 = (668 - y2) / 540.0
        xl1, xr1 = 174 + 94 * t1, 426 - 94 * t1
        xl2, xr2 = 174 + 94 * t2, 426 - 94 * t2
        s.append(line(xl2, y2, xr2, y2, sw=2.6))
        s.append(line(xl1, y1, xr2, y2, sw=2.2))
        s.append(line(xr1, y1, xl2, y2, sw=2.2))
    # Twin High-Gain Radome-Shrouded Point-to-Point Microwave Drum Dishes mounted Left & Right!
    # Left dish facing left
    s.append(poly([(106, 236), (224, 272), (224, 348), (106, 384)], fill="white", sw=3.6))
    s.append(oval(106, 310, 26, 74, fill="white", sw=3.8))
    s.append(oval(106, 310, 12, 46, fill="white", sw=2.2))
    # Right dish facing right (slightly lower for dual-band link!)
    s.append(poly([(494, 326), (376, 362), (376, 438), (494, 474)], fill="white", sw=3.6))
    s.append(oval(494, 400, 26, 74, fill="white", sw=3.8))
    s.append(oval(494, 400, 12, 46, fill="white", sw=2.2))
    # Top 3-Sector MIMO Cellular Antenna Array & Aircraft Beacon Spire!
    s.append(rrect(236, 108, 128, 32, 6, fill="white", sw=3.2))
    for ax in (244, 290, 336):
        s.append(rrect(ax, 124, 20, 74, 5, fill="white", sw=2.8))
    s.append(line(300, 68, 300, 108, sw=3.2))
    s.append(oval(300, 68, 10, 10, fill="white", sw=2.6))
    return s


def draw_79_silicon_photonics_modulator():
    s = draft_frame("blueprint")
    # Integrated Silicon Photonics (SiPh) Mach-Zehnder Interferometer Optical Modulator Die Blueprint!
    s.append(rrect(68, 108, 464, 584, 14, fill="white", sw=4.0))
    # Top & Bottom High-Speed Coplanar Ground-Signal-Ground (GSG) Traveling-Wave RF Gold Electrodes!
    for ey in (138, 608):
        s.append(rrect(96, ey, 408, 56, 8, fill="white", sw=3.2))
        for px in range(122, 478, 56):
            s.append(rrect(px, ey + 10, 38, 36, 5, fill="white", sw=2.2))
    # Left Input Grating Coupler + Right Output Grating Coupler (concentric curved Bragg arcs!)
    for side in (-1, 1):
        cx = 300 + side * 200
        s.append(rrect(cx - 24, 356, 48, 88, 6, fill="white", sw=3.2))
        for r_g in (14, 24, 34):
            a0, a1 = (-45, 45) if side < 0 else (135, 225)
            open_arc_curve(s, cx - side * 14, 400, r_g, r_g * 1.1, a0, a1, steps=8, sw=2.0)
    # Iconic Split Dual-Arm Mach-Zehnder Silicon Waveguide Interferometer Loop (Y-Splitter -> Phase Shifters -> Y-Combiner)!
    s.append(ribbon([(124, 400), (168, 400), (218, 286), (382, 286), (432, 400), (476, 400)], width=16, fill="white", sw=2.8))
    s.append(ribbon([(124, 400), (168, 400), (218, 514), (382, 514), (432, 400), (476, 400)], width=16, fill="white", sw=2.8))
    # Upper & Lower PN-Junction Electro-Optic Phase-Shifter Electrode Bars hugging both waveguide arms!
    for py in (264, 492):
        s.append(rrect(224, py, 152, 44, 6, fill="white", sw=3.0))
        for vx in range(242, 366, 20):
            s.append(line(vx, py + 8, vx, py + 36, sw=1.8))
    # Central Coupled Microring Resonator Wavelength-Filter Pair nested cleanly inside interferometer loop!
    for rx in (254, 346):
        s.append(oval(rx, 400, 42, 42, fill="white", sw=3.2))
        s.append(oval(rx, 400, 26, 26, fill="white", sw=2.4))
    return s


def draw_80_hardware_security_module():
    s = draft_frame("medallion")
    # Tamper-Resistant FIPS-140-3 Hardware Security Module (HSM) Cryptographic Vault & Faraday Cage Cutaway!
    # Outer Machined-Steel Faraday Armor Enclosure with Tamper-Mesh Corner Screws
    s.append(rrect(76, 92, 448, 616, 18, fill="white", sw=4.4))
    # Inner Diagonal Conductive Tamper-Detection Foil Mesh Border
    s.append(rrect(102, 118, 396, 564, 12, fill="white", sw=3.0))
    for i in range(0, 380, 32):
        s.append(line(108 + i, 122, 108 + i + 16, 146, sw=1.8))
        s.append(line(108 + i, 654, 108 + i + 16, 678, sw=1.8))
    # Central Octagonal Hardware Root-of-Trust Cryptographic Vault & Quantum-Safe Key Shield!
    s.append(reg_poly(300, 344, 136, 8, rot_deg=22.5, fill="white", sw=4.0))
    s.append(reg_poly(300, 344, 108, 8, rot_deg=22.5, fill="white", sw=2.8))
    # Precision Mechanical Padlock & Elliptic-Curve Key Core inside the octagonal vault!
    open_arc_curve(s, 300, 316, 42, 46, 180, 360, steps=12, sw=3.6)
    open_arc_curve(s, 300, 316, 26, 30, 180, 360, steps=10, sw=2.6)
    s.append(rrect(246, 316, 108, 86, 12, fill="white", sw=3.6))
    s.append(oval(300, 352, 15, 15, fill="white", sw=2.6))
    s.append(poly([(292, 364), (308, 364), (314, 388), (286, 388)], fill="white", sw=2.4))
    # 4 Dedicated Surrounding Entropy & Crypto Acceleration Dies (TRNG, AES-GCM, RSA/ECC, Zeroize Battery)!
    ic_chip(s, 134, 514, 106, 92, pins_x=4, pins_y=4, sw=2.6)
    ic_chip(s, 360, 514, 106, 92, pins_x=4, pins_y=4, sw=2.6)
    # Central Backup Lithium Zeroization Coin Cell & Dual Smart-Card Quorum Slots!
    s.append(oval(300, 560, 38, 38, fill="white", sw=3.0))
    s.append(oval(300, 560, 22, 22, fill="white", sw=2.0))
    s.append(rrect(154, 166, 292, 30, 6, fill="white", sw=2.8))
    return s


# ===========================================================================
# 81–90: PRECISION DISPLAYS, SENSORS & AUDIO/VIDEO DSP
# ===========================================================================

def draw_81_micro_oled_pixel_substructure():
    s = draft_frame("blueprint")
    # Exploded Isometric Cross-Section of a Tandem Micro-OLED Display Subpixel RGB Matrix & TFT Backplane!
    # 4 Vertically Exploded Functional Display Layers (Top Cover Glass -> Color Filter -> RGB OLED Emitters -> LTPO TFT)!
    layers = [138, 286, 444, 594]
    # Vertical guide rails behind layers
    for gx in (92, 508):
        s.append(line(gx, 162, gx, 620, sw=1.6))
    # Layer 1 (Top): Anti-Reflective Circular Polarizer & Optical Cover Glass
    s.append(poly([(72, 164), (300, 92), (528, 164), (300, 236)], fill="white", sw=3.8))
    s.append(poly([(136, 164), (300, 114), (464, 164), (300, 214)], fill="white", sw=2.2))
    # Layer 2: Precision Quantum-Dot RGB Subpixel Color-Filter Matrix (3x3 isometric cells!)
    s.append(poly([(72, 312), (300, 240), (528, 312), (300, 384)], fill="white", sw=3.8))
    for k in (1, 2):
        t = k / 3.0
        s.append(line(72 + 228 * t, 312 - 72 * t, 300 + 228 * t, 384 - 72 * t, sw=2.2))
        s.append(line(72 + 228 * t, 312 + 72 * t, 300 + 228 * t, 240 + 72 * t, sw=2.2))
    # Layer 3: Self-Emissive Organic Light-Emitting Diode Cathode/Anode Pixel Wells (with micro-domes)!
    s.append(poly([(72, 464), (300, 392), (528, 464), (300, 536)], fill="white", sw=3.8))
    for r in range(3):
        for c in range(3):
            px = 300 + (c - r) * 58
            py = 428 + (c + r) * 18
            s.append(oval(px, py, 16, 10, fill="white", sw=2.2))
    # Layer 4 (Bottom): Silicon LTPO Thin-Film Transistor Active-Matrix Driver Backplane!
    s.append(poly([(72, 616), (300, 544), (528, 616), (300, 688)], fill="white", sw=4.0))
    s.append(poly([(72, 616), (300, 688), (300, 712), (72, 640)], fill="white", sw=3.4))
    s.append(poly([(528, 616), (300, 688), (300, 712), (528, 640)], fill="white", sw=3.4))
    for k in range(1, 5):
        t = k / 5.0
        s.append(line(72 + 228 * t, 616 - 72 * t, 300 + 228 * t, 688 - 72 * t, sw=1.7))
        s.append(line(72 + 228 * t, 616 + 72 * t, 300 + 228 * t, 544 + 72 * t, sw=1.7))
    return s


def draw_82_cmos_image_sensor_microlens():
    s = draft_frame("corners")
    # Macro Engineering View of a Full-Frame Back-Illuminated CMOS Image Sensor with Bayer Microlens Array!
    # Gold Ceramic PGA Sensor Package Frame with 4-Sided Wire-Bond Gold Lead Pads!
    s.append(rrect(72, 104, 456, 592, 16, fill="white", sw=4.2))
    # Perimeter ceramic gold bonding fingers around all 4 edges
    for x in range(118, 490, 28):
        s.append(rect(x, 122, 16, 26, fill="white", sw=1.8))
        s.append(rect(x, 652, 16, 26, fill="white", sw=1.8))
    for y in range(168, 636, 28):
        s.append(rect(88, y, 26, 16, fill="white", sw=1.8))
        s.append(rect(486, y, 26, 16, fill="white", sw=1.8))
    # Recessed Optical Sensor Active Area Window
    s.append(rrect(128, 164, 344, 472, 10, fill="white", sw=3.6))
    # Upper 3/5: 5 x 4 Precision Hemispherical Bayer-Filter Microlens Photodiode Array!
    for r in range(4):
        for c in range(5):
            mx = 166 + c * 67
            my = 204 + r * 66
            s.append(rect(mx - 28, my - 28, 56, 56, fill="white", sw=2.0))
            s.append(oval(mx, my, 22, 22, fill="white", sw=2.4))
            # Different interior pattern for R / G / B Bayer filter pixels!
            if (r + c) % 2 == 0:
                s.append(oval(mx, my, 9, 9, fill="white", sw=1.8))
            elif r % 2 == 0:
                s.append(reg_poly(mx, my, 10, 4, rot_deg=0, fill="white", sw=1.8))
            else:
                s.append(reg_poly(mx, my, 10, 3, rot_deg=-90, fill="white", sw=1.8))
    # Lower 2/5: Column-Parallel 16-Bit ADC Readout Amplifiers & High-Speed MIPI Bus!
    s.append(rrect(144, 466, 312, 150, 8, fill="white", sw=3.0))
    for c in range(8):
        ax = 160 + c * 36
        s.append(rrect(ax, 484, 26, 72, 4, fill="white", sw=2.0))
        s.append(line(ax + 13, 556, ax + 13, 598, sw=1.8))
    s.append(rrect(160, 574, 280, 28, 5, fill="white", sw=2.4))
    return s


def draw_83_cinema_camera_prism_shutter():
    s = draft_frame("arch")
    # Precision Optical Side-Cutaway of a Cinema Camera Multi-Element Prime Lens, Rotary Mirror Shutter & Dichroic Prism!
    # Cinema Body Optical Cavity Housing on Right
    s.append(rrect(256, 174, 272, 444, 16, fill="white", sw=4.2))
    # Precision Multi-Element Cinema Prime Lens Barrel projecting Left!
    s.append(rrect(64, 236, 198, 320, 12, fill="white", sw=4.0))
    # 4 Internal Ground-Glass Aspheric Optical Lens Elements inside cutaway barrel!
    lens_specs = [(104, 22, 134), (154, 16, 118), (196, 18, 102), (234, 14, 92)]
    for lx, rx, ry in lens_specs:
        s.append(oval(lx, 396, rx, ry, fill="white", sw=2.8))
    # Converging Optical Light Cone entering lens, passing iris diaphragm, hitting 45-deg Beam-Splitter Prism!
    s.append(line(80, 288, 364, 396, sw=2.0))
    s.append(line(80, 504, 364, 396, sw=2.0))
    # Central 45-Degree Dichroic Optical Beam-Splitter Cube Prism + 3-Sensor RGB Block!
    s.append(rect(318, 336, 120, 120, fill="white", sw=3.6))
    s.append(line(318, 336, 438, 456, sw=2.6))
    s.append(line(438, 336, 318, 456, sw=2.6))
    # Rear Image Sensor Cold-Plate + Top Optical Viewfinder Pentaprism!
    s.append(rrect(456, 328, 44, 136, 6, fill="white", sw=3.2))
    s.append(poly([(338, 174), (338, 112), (434, 112), (468, 174)], fill="white", sw=3.6))
    s.append(oval(400, 142, 18, 18, fill="white", sw=2.4))
    # Bottom Internal Dual-Heatpipe Cooling Block & CFexpress Media Bay!
    s.append(rrect(288, 514, 208, 78, 8, fill="white", sw=3.0))
    for fx in range(308, 484, 22):
        s.append(line(fx, 526, fx, 580, sw=2.0))
    return s


def draw_84_modular_analog_synth_matrix():
    s = draft_frame("corners")
    # Eurorack Analog Modular Synthesizer DSP Chassis: VCO, VCF, Envelope ADSR, Oscilloscope & Patch Cables!
    s.append(rrect(68, 86, 464, 622, 12, fill="white", sw=4.2))
    # 3 Vertical Eurorack Synth Modules side-by-side!
    mod_xs = [88, 232, 376]
    for idx, mx in enumerate(mod_xs):
        s.append(rrect(mx, 108, 136, 578, 8, fill="white", sw=3.2))
        # Corner mounting rail screws
        for sy in (122, 672):
            s.append(oval(mx + 14, sy, 5, 5, fill="white", sw=1.8))
            s.append(oval(mx + 122, sy, 5, 5, fill="white", sw=1.8))
        if idx == 0:
            # Module 1: Dual VCO with 4 large rotary pitch/waveform knobs + waveform selector!
            for r in range(2):
                for c in range(2):
                    kx, ky = mx + 38 + c * 60, 186 + r * 86
                    s.append(oval(kx, ky, 24, 24, fill="white", sw=2.8))
                    s.append(line(kx, ky, kx + 14, ky - 14, sw=2.4))
            # Vertical FM slider fader
            s.append(rrect(mx + 56, 344, 24, 126, 5, fill="white", sw=2.4))
            s.append(rrect(mx + 44, 386, 48, 26, 4, fill="white", sw=2.8))
        elif idx == 1:
            # Module 2: Real-Time Sine/Saw Oscilloscope Display + Giant Resonant Cutoff Filter Dial!
            s.append(rrect(mx + 14, 144, 108, 92, 6, fill="white", sw=2.8))
            open_curve(s, [(mx + 22, 190), (mx + 48, 154), (mx + 88, 226), (mx + 114, 190)], sw=2.8)
            s.append(oval(mx + 68, 344, 44, 44, fill="white", sw=3.4))
            s.append(oval(mx + 68, 344, 26, 26, fill="white", sw=2.2))
            s.append(line(mx + 68, 344, mx + 92, 322, sw=2.8))
            for kx in (mx + 34, mx + 102):
                s.append(oval(kx, 442, 20, 20, fill="white", sw=2.6))
        else:
            # Module 3: 4-Channel ADSR Envelope Generator Sliders!
            for c in range(4):
                sx = mx + 22 + c * 28
                s.append(rrect(sx, 152, 12, 294, 4, fill="white", sw=2.0))
                ky = 184 + ((c * 72 + 40) % 210)
                s.append(rrect(sx - 6, ky, 24, 32, 4, fill="white", sw=2.6))
        # Bottom 3x3 3.5mm CV/Gate Patch Jack Matrix on every module!
        for r in range(3):
            for c in range(3):
                s.append(oval(mx + 30 + c * 38, 524 + r * 48, 12, 12, fill="white", sw=2.4))
                s.append(oval(mx + 30 + c * 38, 524 + r * 48, 5, 5, fill="white", sw=1.6))
    # Sweeping 3.5mm Patch Cables curving across modules!
    open_curve(s, [(118, 572), (218, 668), (338, 524)], sw=3.4)
    open_curve(s, [(262, 620), (358, 704), (482, 572)], sw=3.4)
    return s


def draw_85_planar_magnetic_headphone_driver():
    s = draft_frame("medallion")
    # Exploded Precision Cutaway of an Audiophile Planar-Magnetic Headphone Driver Transducer!
    # Outer CNC-Machined Circular Acoustic Open-Back Grille Ring
    s.append(oval(300, 400, 214, 214, fill="white", sw=4.4))
    s.append(oval(300, 400, 184, 184, fill="white", sw=3.2))
    # 8 Perimeter Acoustic Baffle Mounting Screws
    for k in range(8):
        ang = math.radians(k * 45 + 22.5)
        s.append(oval(300 + math.cos(ang) * 198, 400 + math.sin(ang) * 198, 9, 9, fill="white", sw=2.2))
    # 7 Vertical Double-Sided Neodymium Fluxor Bar Magnets spanning across the open acoustic aperture!
    for i in range(7):
        mx = 152 + i * 44
        half_h = math.sqrt(max(0, 174 * 174 - (mx + 12 - 300) ** 2))
        s.append(rrect(mx, 400 - half_h + 8, 24, max(36, 2 * half_h - 16), 5, fill="white", sw=2.8))
    # Ultra-Thin Serpentine Etched-Aluminum Voice-Coil Trace Diaphragm weaving cleanly between magnets!
    for row in range(7):
        ry = 268 + row * 44
        s.append(line(156, ry, 444, ry, sw=2.2))
        if row < 6:
            end_x = 444 if row % 2 == 0 else 156
            s.append(line(end_x, ry, end_x, ry + 44, sw=2.2))
    # Top & Bottom Balanced Mini-XLR Gold Terminal Lugs & Suspension Rings!
    s.append(rrect(254, 114, 92, 68, 10, fill="white", sw=3.6))
    s.append(rrect(254, 618, 92, 68, 10, fill="white", sw=3.6))
    for lx in (278, 322):
        s.append(oval(lx, 652, 12, 12, fill="white", sw=2.2))
    return s


def draw_86_digital_storage_oscilloscope():
    s = draft_frame("blueprint")
    # 4-Channel Mixed-Signal Digital Storage Oscilloscope (DSO) Lab Instrument with Dual Waveforms & Logic Probes!
    # Main Benchtop Instrument Chassis with Top Carry Handle!
    s.append(rrect(198, 86, 204, 34, 10, fill="white", sw=3.4))
    s.append(rrect(64, 118, 472, 434, 16, fill="white", sw=4.2))
    # Large Left Widescreen Graticule Display showing Dual Phase-Shifted Sine + Square Clock Waveforms!
    s.append(rrect(88, 146, 294, 286, 10, fill="white", sw=3.4))
    for gx in range(136, 368, 48):
        s.append(line(gx, 150, gx, 428, sw=1.3))
    for gy in range(194, 412, 48):
        s.append(line(92, gy, 378, gy, sw=1.3))
    # Channel 1: Smooth High-Amplitude Sine Wave (top half of screen)
    sine_pts = [(96 + i * 14, 236 - math.sin(i * 0.62) * 58) for i in range(20)]
    for i in range(len(sine_pts) - 1):
        s.append(line(sine_pts[i][0], sine_pts[i][1], sine_pts[i + 1][0], sine_pts[i + 1][1], sw=3.0))
    # Channel 2: Crisp Digital PWM Square Clock Pulse Train (bottom half of screen)
    sq_pts = [
        (96, 376), (132, 376), (132, 322), (178, 322), (178, 376),
        (224, 376), (224, 322), (270, 322), (270, 376), (316, 376),
        (316, 322), (362, 322), (362, 376), (376, 376),
    ]
    for i in range(len(sq_pts) - 1):
        s.append(line(sq_pts[i][0], sq_pts[i][1], sq_pts[i + 1][0], sq_pts[i + 1][1], sw=2.8))
    # Right Instrument Control Panel: Vertical/Horizontal Scale & Trigger Rotary Encoders!
    for r in range(3):
        for c in range(2):
            kx, ky = 424 + c * 68, 192 + r * 86
            s.append(oval(kx, ky, 24, 24, fill="white", sw=2.8))
            s.append(oval(kx, ky, 10, 10, fill="white", sw=1.8))
    # 4 Precision Bayonet BNC Coaxial Channel Input Connectors along bottom front bezel!
    for i in range(4):
        bx = 128 + i * 82
        s.append(oval(bx, 492, 24, 24, fill="white", sw=3.0))
        s.append(oval(bx, 492, 11, 11, fill="white", sw=2.2))
    # Detached 10x High-Voltage Oscilloscope Probe & Logic Analyzer Pod resting neatly below instrument!
    s.append(rrect(92, 608, 224, 52, 12, fill="white", sw=3.4))
    s.append(poly([(316, 620), (398, 634), (316, 648)], fill="white", sw=3.0))
    open_curve(s, [(128, 516), (96, 578), (92, 634)], sw=3.2)
    s.append(rrect(418, 594, 108, 86, 10, fill="white", sw=3.2))
    for px in range(436, 516, 20):
        s.append(line(px, 680, px, 706, sw=2.4))
    return s


def draw_87_vr_pancake_lens_stack():
    s = draft_frame("arch")
    # Precision Optical Ray-Tracing Cross-Section of a Spatial VR Headset Folded Pancake-Lens Stack!
    # Left High-DPI Micro-OLED Display Panel emitting polarized light rays rightward!
    s.append(rrect(76, 212, 54, 376, 8, fill="white", sw=4.0))
    for py in range(238, 572, 26):
        s.append(line(86, py, 120, py, sw=2.0))
    # Quarter-Wave Plate + Reflective Polarizer + Curved Half-Silvered Beam-Splitter Pancake Elements!
    # Element 1: Planar Quarter-Wave Retarder Plate
    s.append(rrect(164, 194, 28, 412, 6, fill="white", sw=3.2))
    # Element 2: Concave-Convex Half-Mirror Curved Pancake Meniscus Lens
    s.append(poly([
        (236, 174), (274, 174), (298, 400), (274, 626),
        (236, 626), (260, 400),
    ], fill="white", sw=3.6))
    # Element 3: Thick Aspheric Focusing Eyepiece Lens facing Human Eye on Right!
    s.append(oval(356, 400, 38, 224, fill="white", sw=3.8))
    # Signature Folded Z-Path Optical Ray-Tracing bouncing 3 times inside Pancake Cavity!
    for dy in (-108, 0, 108):
        s.append(line(130, 400 + dy, 356, 400 + dy, sw=2.2))
        # Folded bounce back & forth inside cavity
        s.append(line(356, 400 + dy, 268, 400 + dy * 0.55, sw=1.8))
        s.append(line(268, 400 + dy * 0.55, 356, 400 + dy * 0.35, sw=1.8))
        # Converging focus rays entering pupil on right!
        s.append(line(386, 400 + dy * 0.65, 488, 400, sw=2.4))
    # Stylized Technical Schematic Eye Optical Receiver on Right!
    s.append(oval(496, 400, 44, 64, fill="white", sw=3.6))
    s.append(oval(476, 400, 16, 36, fill="white", sw=2.8))
    # Top & Bottom Magnesium Lens Barrel Retaining Rings + Eye-Tracking IR LEDs!
    for by in (118, 636):
        s.append(rrect(136, by, 264, 48, 8, fill="white", sw=3.4))
        for lx in (176, 268, 360):
            s.append(oval(lx, by + 24, 10, 10, fill="white", sw=2.2))
    return s


def draw_88_mems_gyroscope_die():
    s = draft_frame("blueprint")
    # Microscopic Silicon MEMS 3-Axis Vibrating-Proof-Mass Gyroscope & Comb-Drive Capacitor Die!
    # Outer Anchored Silicon Micro-Machined Cavity Frame
    s.append(rrect(68, 92, 464, 616, 14, fill="white", sw=4.2))
    s.append(rrect(94, 118, 412, 564, 8, fill="white", sw=3.0))
    # 4 Folded Serpentine Silicon Flexure Suspension Springs anchoring inner gimbal at all 4 corners!
    for sx, sy in ((116, 140), (434, 140), (116, 586), (434, 586)):
        s.append(rrect(sx, sy, 50, 74, 6, fill="white", sw=2.6))
        for fy in range(sy + 14, sy + 64, 14):
            s.append(line(sx + 6, fy, sx + 44, fy, sw=1.8))
    # Suspended Outer Coriolis Gimbal Ring with Interdigitated Electrostatic Comb-Drive Fingers!
    s.append(rrect(164, 212, 272, 376, 12, fill="white", sw=3.6))
    # Top & Bottom Interdigitated Capacitive Sensing Comb Fingers!
    for cx in range(192, 414, 20):
        s.append(line(cx, 148, cx, 212, sw=2.2))
        s.append(line(cx + 10, 168, cx + 10, 212, sw=1.8))
        s.append(line(cx, 588, cx, 652, sw=2.2))
        s.append(line(cx + 10, 588, cx + 10, 632, sw=1.8))
    # Left & Right Electrostatic Drive Comb Fingers!
    for cy in range(248, 560, 22):
        s.append(line(104, cy, 164, cy, sw=2.2))
        s.append(line(436, cy, 496, cy, sw=2.2))
    # Central Perforated Etch-Hole Proof-Mass Resonator Block!
    s.append(rrect(204, 264, 192, 272, 10, fill="white", sw=3.4))
    for r in range(5):
        for c in range(4):
            s.append(rect(224 + c * 42, 286 + r * 48, 24, 28, fill="white", sw=2.0))
    return s


def draw_89_eink_microcapsule_crosssection():
    s = draft_frame("corners")
    # Microscopic Cross-Section of an Electrophoretic E-Ink Microcapsule Paper-Like Display!
    # Top Clear Protective Polymer Sheet & Transparent ITO Top Electrode Strata!
    s.append(rect(68, 108, 464, 48, fill="white", sw=3.6))
    s.append(rect(68, 156, 464, 34, fill="white", sw=3.0))
    # Optical Clear Fluid Binder Matrix housing 4 Giant Spherical Electrophoretic Microcapsules!
    s.append(rect(68, 190, 464, 286, fill="white", sw=3.6))
    caps = [142, 248, 352, 458]
    for idx, cx in enumerate(caps):
        s.append(oval(cx, 334, 52, 114, fill="white", sw=3.6))
        # Charged White Titanium-Dioxide & Dark Carbon-Black Pigment Micro-Particles drifting to +/- poles!
        top_mode = (idx % 2 == 0)
        for py_off in (-72, -46, -20, 20, 46, 72):
            for px_off in (-20, 0, 20):
                if abs(py_off) > 55 and px_off != 0:
                    continue
                rad = 8 if (py_off < 0) == top_mode else 6
                s.append(oval(cx + px_off, 334 + py_off, rad, rad, fill="white", sw=2.2))
                if (py_off < 0) != top_mode:
                    s.append(oval(cx + px_off, 334 + py_off, 3, 3, fill="white", sw=1.6))
    # Bottom Pixelated Segmented Electrode Pads (+V / -V) & TFT Active-Matrix Substrate!
    for idx, cx in enumerate(caps):
        s.append(rrect(cx - 46, 492, 92, 52, 6, fill="white", sw=3.2))
        # Crisp geometric + / - polarity symbol inside each pixel electrode!
        s.append(line(cx - 14, 518, cx + 14, 518, sw=2.6))
        if idx % 2 == 0:
            s.append(line(cx, 504, cx, 532, sw=2.6))
    # Bottom Flexible Polyimide TFT Backplane & Drive Traces
    s.append(rrect(68, 566, 464, 128, 10, fill="white", sw=4.0))
    for rx in range(106, 504, 62):
        s.append(rrect(rx, 594, 44, 72, 6, fill="white", sw=2.4))
    return s


def draw_90_broadcast_sdi_routing_console():
    s = draft_frame("blueprint")
    # Live Television Broadcast Engineering 4K/8K SDI Video Switcher & Multi-View Routing Desk!
    # Upper-Half: 6-Panel Multi-View Broadcast Confidence Monitor Wall!
    s.append(rrect(68, 86, 464, 266, 12, fill="white", sw=4.0))
    # 2 large Program/Preview monitors on top row + 4 camera feed monitors on bottom row
    for px in (88, 308):
        s.append(rrect(px, 108, 204, 114, 6, fill="white", sw=3.0))
        # Broadcast safe-title crosshair & waveform bar inside monitor
        s.append(rrect(px + 20, 124, 164, 82, 4, fill="white", sw=1.8))
    for i in range(4):
        mx = 88 + i * 108
        s.append(rrect(mx, 236, 98, 96, 6, fill="white", sw=2.6))
        s.append(oval(mx + 49, 284, 22, 22, fill="white", sw=2.0))
    # Lower-Half: Sloped Broadcast Vision-Mixer Control Surface with Illuminated Crosspoint Pushbuttons & T-Bar Fader!
    s.append(poly([(68, 376), (532, 376), (552, 704), (48, 704)], fill="white", sw=4.2))
    # 3 Rows of 8 Broadcast Crosspoint Source Selector Pushbuttons (Program, Preview, Keyer)!
    for r in range(3):
        by = 414 + r * 66
        for c in range(7):
            s.append(rrect(86 + c * 46, by, 36, 44, 5, fill="white", sw=2.4))
    # Signature Weighted T-Bar Transition Fader Handle & 3-Axis Color-Grading Trackball on Right!
    s.append(rrect(428, 412, 86, 144, 8, fill="white", sw=3.0))
    s.append(rect(462, 434, 18, 104, fill="white", sw=2.2))
    s.append(rrect(434, 466, 74, 30, 8, fill="white", sw=3.4))
    # Bottom Row: 3 Precision Color-Grading Trackballs + Rotary Trim Rings!
    for tx in (148, 274, 400):
        s.append(oval(tx, 642, 42, 42, fill="white", sw=3.2))
        s.append(oval(tx, 642, 26, 26, fill="white", sw=2.4))
    return s


# ===========================================================================
# 91–100: FRONTIER & FUTURE COMPUTING ARCHITECTURES
# ===========================================================================

def draw_91_photonic_optical_neural_chip():
    s = draft_frame("medallion")
    # Optical Tensor-Core Photonic AI Neural Network Mesh: Laser Comb Sources + Diamond Interferometer Matrix!
    # Left Multi-Wavelength Quantum-Dot Laser Comb Bank (5 optical fiber emitters)!
    for i in range(5):
        ly = 192 + i * 104
        s.append(rrect(68, ly - 24, 72, 48, 8, fill="white", sw=3.2))
        s.append(line(140, ly, 198, ly, sw=2.8))
    # Central Clements Triangular/Diamond Mesh of Tunable Optical Directional Couplers (3x4 photonic nodes)!
    for col in range(3):
        cx = 232 + col * 84
        for row in range(4):
            cy = 244 + row * 104
            # Diamond photonic interferometer mesh waveguide crossing!
            s.append(reg_poly(cx, cy, 34, 4, rot_deg=0, fill="white", sw=3.0))
            s.append(oval(cx, cy, 12, 12, fill="white", sw=2.2))
            if col < 2:
                s.append(line(cx + 34, cy, cx + 50, cy, sw=2.4))
    # Right High-Speed Germanium Photodetector Array & Optical Output Integrator!
    for i in range(5):
        ry = 192 + i * 104
        s.append(line(432, ry, 468, ry, sw=2.8))
        s.append(poly([(468, ry - 24), (532, ry - 16), (532, ry + 16), (468, ry + 24)], fill="white", sw=3.2))
    # Top & Bottom Thermal Phase-Tuning Control Bus Header
    s.append(rrect(158, 92, 284, 52, 8, fill="white", sw=3.4))
    s.append(rrect(158, 656, 284, 52, 8, fill="white", sw=3.4))
    return s


def draw_92_dna_molecular_storage_lab():
    s = draft_frame("arch")
    # Automated DNA Molecular Data Storage Microfluidic Lab-on-a-Chip & Nanopore Sequencer Blueprint!
    # Left & Right 4-Base Nucleotide Reagent Cartridge Tanks (A, T, C, G)!
    for i, rx in enumerate((88, 152, 448, 512)):
        s.append(rrect(rx - 22, 134, 44, 154, 12, fill="white", sw=3.2))
        s.append(line(rx - 18, 194, rx + 18, 194, sw=2.0))
        # Microfluidic capillary tubes feeding down into central glass synthesis chamber!
        s.append(ribbon([(rx, 288), (rx, 344), (300 + (-44 if i < 2 else 44), 344)], width=10, fill="white", sw=2.2))
    # Central Tall Cylindrical Glass Synthesis & Double-Helix Molecular Storage Column!
    s.append(rrect(218, 118, 164, 386, 24, fill="white", sw=4.0))
    # Iconic Precision Geometric DNA Double-Helix Ladder rising through glass column!
    pts_l, pts_r = [], []
    for k in range(15):
        y = 148 + k * 23
        phase = k * 0.65
        dx = math.sin(phase) * 52
        pts_l.append((300 - dx, y))
        pts_r.append((300 + dx, y))
        if abs(dx) > 14:
            s.append(line(300 - dx, y, 300 + dx, y, sw=2.2))
            s.append(oval(300, y, 6, 6, fill="white", sw=1.8))
    open_curve(s, pts_l, sw=3.4)
    open_curve(s, pts_r, sw=3.4)
    # Bottom Solid-State Nanopore Electronic Readout Chip & Microfluidic Capillary Channels!
    s.append(rrect(92, 534, 416, 162, 14, fill="white", sw=4.0))
    for i in range(6):
        nx = 132 + i * 68
        s.append(oval(nx, 616, 24, 24, fill="white", sw=2.8))
        s.append(oval(nx, 616, 8, 8, fill="white", sw=2.0))
        s.append(line(nx, 534, nx, 592, sw=2.0))
    return s


def draw_93_orbital_space_datacenter_satellite():
    s = draft_frame("blueprint")
    # Orbital Solar-Powered Space Data Center Satellite with Deployable Radiator Fins & Optical Laser Interlinks!
    # Central Octagonal Radiation-Hardened Compute Core Bus!
    s.append(reg_poly(300, 400, 96, 8, rot_deg=22.5, fill="white", sw=4.2))
    s.append(reg_poly(300, 400, 66, 8, rot_deg=22.5, fill="white", sw=2.8))
    s.append(rrect(266, 366, 68, 68, 8, fill="white", sw=2.6))
    # Massive Left & Right Segmented Photovoltaic Solar Wing Arrays!
    for side in (-1, 1):
        wx = 300 + side * 102 if side > 0 else 58
        s.append(rrect(wx, 294, 140, 212, 6, fill="white", sw=3.6))
        for cx in range(int(wx + 28), int(wx + 136), 28):
            s.append(line(cx, 296, cx, 504, sw=1.8))
        for cy in range(336, 496, 42):
            s.append(line(wx + 4, cy, wx + 136, cy, sw=1.8))
    # Top & Bottom Deep-Space Infrared Thermal Radiator Fin Wings radiating waste heat into vacuum!
    for ry in (92, 548):
        s.append(rrect(214, ry, 172, 158, 8, fill="white", sw=3.6))
        for fx in range(236, 376, 20):
            s.append(line(fx, ry + 10, fx, ry + 148, sw=2.0))
    # 4 Diagonal Free-Space Optical Laser Communication Gimbal Terminals on Satellite Corners!
    for sx, sy in ((218, 294), (382, 294), (218, 506), (382, 506)):
        s.append(oval(sx, sy, 22, 22, fill="white", sw=2.8))
        s.append(oval(sx, sy, 9, 9, fill="white", sw=2.0))
    return s


def draw_94_carbon_nanotube_gate_lattice():
    s = draft_frame("corners")
    # Atomic-Scale Carbon Nanotube Field-Effect Transistor (CNTFET) Hexagonal Cylindrical Lattice Blueprint!
    # Left Gold Source Electrode & Right Gold Drain Electrode Blocks!
    s.append(rrect(68, 178, 88, 444, 10, fill="white", sw=4.0))
    s.append(rrect(444, 178, 88, 444, 10, fill="white", sw=4.0))
    for sy in range(214, 594, 48):
        s.append(rrect(84, sy, 56, 30, 5, fill="white", sw=2.2))
        s.append(rrect(460, sy, 56, 30, 5, fill="white", sw=2.2))
    # 3 Parallel Horizontal Cylindrical Carbon-Nanotube Hexagonal Honeycomb Channels Bridging Source to Drain!
    for cy in (254, 400, 546):
        s.append(rect(156, cy - 38, 288, 76, fill="white", sw=3.4))
        # Crisp interlocking hexagonal graphene carbon rings wrapping each nanotube!
        for c in range(7):
            hx = 180 + c * 40
            s.append(reg_poly(hx, cy - 12, 18, 6, rot_deg=30, fill="white", sw=2.0))
            if c < 6:
                s.append(reg_poly(hx + 20, cy + 14, 18, 6, rot_deg=30, fill="white", sw=2.0))
    # Central High-K Dielectric Wrap-Around Gate Electrode Bridge straddling all 3 Carbon Nanotubes!
    s.append(rrect(256, 104, 88, 592, 12, fill="white", sw=4.0))
    s.append(rrect(274, 134, 52, 532, 6, fill="white", sw=2.6))
    for gy in (254, 400, 546):
        s.append(oval(300, gy, 18, 18, fill="white", sw=2.4))
    return s


def draw_95_trapped_ion_quantum_cavity():
    s = draft_frame("medallion")
    # Ultra-High-Vacuum Optical Trapped-Ion Quantum Processor Chamber with RF Paul Trap & Crossing Laser Beams!
    # Heavy Stainless-Steel Octagonal Ultra-High-Vacuum (UHV) ConFlat Viewport Chamber!
    s.append(reg_poly(300, 400, 224, 8, rot_deg=22.5, fill="white", sw=4.4))
    s.append(reg_poly(300, 400, 184, 8, rot_deg=22.5, fill="white", sw=3.0))
    # 8 Perimeter Vacuum Flange Viewport Bolt Rings
    for k in range(8):
        ang = math.radians(k * 45)
        bx, by = 300 + math.cos(ang) * 204, 400 + math.sin(ang) * 204
        s.append(oval(bx, by, 14, 14, fill="white", sw=2.4))
    # 4 Precision Gold-Plated Segmented RF Paul-Trap Blade Electrodes framing central vacuum axis!
    s.append(poly([(176, 308), (424, 308), (404, 352), (196, 352)], fill="white", sw=3.4))
    s.append(poly([(196, 448), (404, 448), (424, 492), (176, 492)], fill="white", sw=3.4))
    for ex in range(218, 396, 36):
        s.append(line(ex, 308, ex, 352, sw=2.0))
        s.append(line(ex, 448, ex, 492, sw=2.0))
    # Linear Chain of 7 Levitating Laser-Cooled Ytterbium Qubit Ions Suspended in Vacuum Gap!
    for i in range(7):
        ix = 216 + i * 28
        s.append(oval(ix, 400, 10, 10, fill="white", sw=2.4))
        s.append(oval(ix, 400, 4, 4, fill="white", sw=1.6))
    # Crossing Precision Laser-Cooling & Raman Entanglement Beams focused cleanly onto Ion Chain!
    s.append(line(142, 242, 458, 558, sw=2.2))
    s.append(line(458, 242, 142, 558, sw=2.2))
    s.append(line(122, 400, 478, 400, sw=1.8))
    # Top & Bottom High-NA Fluorescence Imaging Microscope Objective Domes!
    for my in (122, 678):
        s.append(rrect(246, my - 34, 108, 68, 10, fill="white", sw=3.6))
    return s


def draw_96_brain_computer_interface_array():
    s = draft_frame("arch")
    # Precision Bio-Engineering Blueprint: Circular Wireless Neural Implant & Micro-Electrode Utah Needle Array!
    # Upper-Half: Sealed Titanium-Encased Wireless Neural Telemetry Disk with Concentric Inductive Coil!
    s.append(oval(300, 256, 152, 152, fill="white", sw=4.2))
    s.append(oval(300, 256, 128, 128, fill="white", sw=2.6))
    s.append(oval(300, 256, 106, 106, fill="white", sw=2.4))
    # Low-Power Neural Signal ASIC Chip centered inside inductive charging ring!
    ic_chip(s, 244, 200, 112, 112, pins_x=5, pins_y=5, sw=2.8)
    # Flexible Polyimide Micro-Ribbon Flex Cable Descending to Cortical Micro-Electrode Needle Array!
    s.append(ribbon([(300, 408), (300, 494)], width=56, fill="white", sw=3.4))
    for tx in (284, 300, 316):
        s.append(line(tx, 408, tx, 494, sw=1.8))
    # Lower-Half: Isometric Perspective Cutaway of a 6x6 Precision Silicon Micro-Electrode Utah Needle Array!
    s.append(poly([(106, 548), (300, 488), (494, 548), (300, 608)], fill="white", sw=4.0))
    s.append(poly([(106, 548), (300, 608), (300, 636), (106, 576)], fill="white", sw=3.2))
    s.append(poly([(494, 548), (300, 608), (300, 636), (494, 576)], fill="white", sw=3.2))
    # 25 Fine Tapered Platinum-Tipped Micro-Needles projecting downward from base substrate!
    for r in range(4):
        for c in range(4):
            nx = 300 + (c - r) * 34
            ny = 576 + (c + r) * 16
            s.append(poly([(nx - 4, ny), (nx + 4, ny), (nx, ny + 76)], fill="white", sw=2.0))
    return s


def draw_97_wafer_scale_ai_superchip():
    s = draft_frame("blueprint")
    # Monumental Single-Wafer AI Engine Superchip (Cerebras-class Full-Wafer Square Die inside Circular 300mm Wafer)!
    # Outer Circular 300mm Silicon Wafer Rim with Precision Cold-Plate Cooling Manifold Ring!
    s.append(oval(300, 400, 224, 224, fill="white", sw=4.4))
    s.append(oval(300, 400, 206, 206, fill="white", sw=2.8))
    # Giant Monolithic Square Wafer-Scale Compute Die Inscribed Cleanly Inside the Circular Wafer!
    s.append(rrect(152, 252, 296, 296, 8, fill="white", sw=4.0))
    # 6 x 6 Interconnected Reticle Super-Tiles with Cross-Reticle Optical Interconnect Bridges!
    for r in range(6):
        for c in range(6):
            tx = 164 + c * 46
            ty = 264 + r * 46
            s.append(rect(tx, ty, 38, 38, fill="white", sw=2.0))
            # Inner SRAM / Tensor Compute Core Sub-Square
            s.append(rect(tx + 9, ty + 9, 20, 20, fill="white", sw=1.5))
    # Top & Bottom High-Current 48V Bus-Bar Power Delivery Plinths + Liquid Cooling Quick-Disconnect Couplers!
    for py in (96, 654):
        s.append(rrect(136, py, 328, 52, 10, fill="white", sw=3.6))
        for cx in (184, 260, 340, 416):
            s.append(oval(cx, py + 26, 16, 16, fill="white", sw=2.4))
    return s


def draw_98_graphene_spintronics_junction():
    s = draft_frame("corners")
    # Quantum Spintronics Magnetic Tunnel Junction (MTJ) & Electron Spin-Valve Architecture Cutaway!
    # 5 Vertically Stacked Nanoscale Quantum Spintronic Thin-Film Layers (Top Contact -> Free Ferromagnet -> MgO Barrier -> Pinned Layer -> Antiferromagnet)!
    strata = [
        (108, 62, 344),   # Top Gold Electrode
        (194, 84, 412),   # Free Ferromagnetic Layer (flippable spin!)
        (302, 54, 444),   # Ultra-Thin Magnesium Oxide (MgO) Quantum Tunnel Barrier
        (380, 84, 412),   # Pinned Reference Ferromagnetic Layer
        (488, 72, 444),   # Antiferromagnetic Pinning Substrate
        (584, 72, 344),   # Bottom Bit-Line Electrode
    ]
    for y, h, w in strata:
        s.append(rrect(300 - w * 0.5, y, w, h, 8, fill="white", sw=3.8))
    # Bold Geometric Electron Spin-Up / Spin-Down Magnetic Moment Vector Arrows inside Free & Pinned Layers!
    for ax in (168, 234, 300, 366, 432):
        # Upper Free Layer: Spin-Up Vectors pointing UP!
        s.append(line(ax, 262, ax, 214, sw=2.8))
        s.append(poly([(ax, 204), (ax - 11, 224), (ax + 11, 224)], fill="white", sw=2.4))
        # Lower Pinned Layer: Spin-Down Vectors pointing DOWN!
        s.append(line(ax, 396, ax, 444, sw=2.8))
        s.append(poly([(ax, 454), (ax - 11, 434), (ax + 11, 434)], fill="white", sw=2.4))
    # Quantum-Tunneling Electron Wave Packets Passing Vertically Through MgO Barrier!
    for wx in (198, 300, 402):
        s.append(oval(wx, 329, 16, 16, fill="white", sw=2.6))
        s.append(oval(wx, 329, 6, 6, fill="white", sw=1.8))
    # Lattice hatch marks in Antiferromagnet base
    for lx in range(118, 492, 36):
        s.append(line(lx, 504, lx + 18, 544, sw=2.0))
    return s


def draw_99_superconducting_josephson_array():
    s = draft_frame("arch")
    # Cryogenic Rapid Single-Flux-Quantum (RSFQ) Superconducting Josephson Resonator Chip in Cryo-Carrier!
    # Hexagonal Cryogenic Gold-Plated Oxygen-Free Copper Sample Holder Package!
    s.append(reg_poly(300, 400, 224, 6, rot_deg=30, fill="white", sw=4.4))
    s.append(reg_poly(300, 400, 194, 6, rot_deg=30, fill="white", sw=2.8))
    # 6 Perimeter Coaxial SMA Cryo-Feedthrough Launch Ports on all 6 hex faces!
    for k in range(6):
        ang = math.radians(k * 60)
        px, py = 300 + math.cos(ang) * 204, 400 + math.sin(ang) * 204
        s.append(oval(px, py, 20, 20, fill="white", sw=2.8))
        s.append(oval(px, py, 8, 8, fill="white", sw=2.0))
        s.append(line(300 + math.cos(ang) * 144, 400 + math.sin(ang) * 144, px, py, sw=2.6))
    # Central Rotated Diamond Silicon Superconducting Niobium Die!
    s.append(reg_poly(300, 400, 154, 4, rot_deg=0, fill="white", sw=3.8))
    # 4 Circular Concentric Coplanar Waveguide Spiral Inductors at N / S / E / W poles!
    for cx, cy in ((300, 294), (300, 506), (194, 400), (406, 400)):
        for rad in (44, 30, 16):
            s.append(oval(cx, cy, rad, rad, fill="white", sw=2.4))
        # Josephson Junction X-cross tunnel element at each resonator core
        s.append(line(cx - 10, cy - 10, cx + 10, cy + 10, sw=2.6))
        s.append(line(cx + 10, cy - 10, cx - 10, cy + 10, sw=2.6))
    # Central Octagonal Flux-Quantum SQUID Coupler Loop linking all 4 resonators!
    s.append(reg_poly(300, 400, 54, 8, rot_deg=22.5, fill="white", sw=3.4))
    s.append(reg_poly(300, 400, 32, 8, rot_deg=22.5, fill="white", sw=2.2))
    s.append(oval(300, 400, 12, 12, fill="white", sw=2.2))
    # Top & Bottom Cryogenic Clamp Bar Flanges
    for fy in (112, 656):
        s.append(rrect(176, fy, 248, 32, 8, fill="white", sw=3.2))
    return s


def draw_100_dyson_ring_compute_architecture():
    s = draft_frame("medallion")
    # Grand Finale #100: Megascale Matrioshka Dyson-Ring Stellar Compute Architecture Blueprint!
    # 1. Outer Circular Megastructure Compute Lattice Shell Ring (drawn first so interior shines clearly!)
    s.append(oval(300, 400, 214, 214, fill="white", sw=4.2))
    s.append(oval(300, 400, 192, 192, fill="white", sw=2.8))
    # Radial optical energy & telemetry conduit beams linking outer nodes inward!
    for k in range(12):
        ang = math.radians(k * 30)
        nx, ny = 300 + math.cos(ang) * 203, 400 + math.sin(ang) * 203
        s.append(line(
            300 + math.cos(ang) * 76, 400 + math.sin(ang) * 76,
            300 + math.cos(ang) * 190, 400 + math.sin(ang) * 190, sw=1.8,
        ))
        s.append(reg_poly(nx, ny, 22, 6, rot_deg=k * 30, fill="white", sw=2.6))
        s.append(oval(nx, ny, 8, 8, fill="white", sw=1.8))
    # 2. Nested Intersecting Orbital Compute Shells (Vertical Tensor Ring + Horizontal Collector Ring, transparent stroke!)
    s.append(oval(300, 400, 92, 174, fill="none", sw=3.6))
    s.append(oval(300, 400, 74, 152, fill="none", sw=2.2))
    s.append(oval(300, 400, 174, 92, fill="none", sw=3.6))
    s.append(oval(300, 400, 152, 74, fill="none", sw=2.2))
    # 4 Orbital Relay Nodes at the 4 cardinal intersections of the inner rings!
    for ix, iy in ((300, 226), (300, 574), (126, 400), (474, 400)):
        s.append(oval(ix, iy, 14, 14, fill="white", sw=2.6))
        s.append(oval(ix, iy, 5, 5, fill="white", sw=1.8))
    # 3. Central Radiant Star Energy Core with Geometric Corona Facets!
    s.append(oval(300, 400, 68, 68, fill="white", sw=4.0))
    s.append(reg_poly(300, 400, 50, 12, rot_deg=15, fill="white", sw=2.8))
    s.append(reg_poly(300, 400, 32, 6, rot_deg=0, fill="white", sw=2.4))
    s.append(oval(300, 400, 14, 14, fill="white", sw=2.2))
    # 4. Top & Bottom Deep-Space Quantum Relay Beacon Spires!
    for sy in (98, 702):
        s.append(rrect(246, sy - 22, 108, 44, 8, fill="white", sw=3.4))
        s.append(oval(300, sy, 12, 12, fill="white", sw=2.2))
    return s


PART_2B_ITEMS = [
    ("Software-Defined Radio Spectrum Analyzer", "Network & Telecom", draw_76_sdr_spectrum_analyzer),
    ("Enterprise Fiber Patch Panel Cross-Connect", "Network & Telecom", draw_77_fiber_patch_panel_crossconnect),
    ("Microwave Backhaul Horn & Waveguide Tower", "Network & Telecom", draw_78_microwave_backhaul_tower),
    ("Silicon Photonics Mach-Zehnder Modulator", "Network & Telecom", draw_79_silicon_photonics_modulator),
    ("Hardware Security Module Cryptographic Vault", "Network & Telecom", draw_80_hardware_security_module),
    ("Micro-OLED Stacked Pixel Substructure", "Displays & DSP", draw_81_micro_oled_pixel_substructure),
    ("Full-Frame CMOS Image Sensor Microlens Grid", "Displays & DSP", draw_82_cmos_image_sensor_microlens),
    ("Cinema Camera Optical Prism & Rolling Shutter", "Displays & DSP", draw_83_cinema_camera_prism_shutter),
    ("Modular Analog Synthesizer Patch Matrix", "Displays & DSP", draw_84_modular_analog_synth_matrix),
    ("Planar Magnetic Headphone Transducer Cutaway", "Displays & DSP", draw_85_planar_magnetic_headphone_driver),
    ("Digital Storage Oscilloscope Circuit Bench", "Displays & DSP", draw_86_digital_storage_oscilloscope),
    ("Spatial VR Pancake-Lens Optical Stack", "Displays & DSP", draw_87_vr_pancake_lens_stack),
    ("Precision MEMS Gyroscope & Accelerometer Die", "Displays & DSP", draw_88_mems_gyroscope_die),
    ("Electronic Ink Microcapsule Display Cross-Section", "Displays & DSP", draw_89_eink_microcapsule_crosssection),
    ("Broadcast Studio SDI Routing Matrix Console", "Displays & DSP", draw_90_broadcast_sdi_routing_console),
    ("Photonic Optical Neural Network Chip", "Future Computing", draw_91_photonic_optical_neural_chip),
    ("DNA Molecular Data Storage Microfluidic Lab", "Future Computing", draw_92_dna_molecular_storage_lab),
    ("Orbital Solar Space-Data-Center Satellite", "Future Computing", draw_93_orbital_space_datacenter_satellite),
    ("Carbon Nanotube Field-Effect Gate Lattice", "Future Computing", draw_94_carbon_nanotube_gate_lattice),
    ("Trapped-Ion Quantum Laser Cavity Processor", "Future Computing", draw_95_trapped_ion_quantum_cavity),
    ("Brain-Computer Interface Micro-Electrode Array", "Future Computing", draw_96_brain_computer_interface_array),
    ("Wafer-Scale Single-Die AI Superchip System", "Future Computing", draw_97_wafer_scale_ai_superchip),
    ("Graphene Spintronics Magnetic Logic Junction", "Future Computing", draw_98_graphene_spintronics_junction),
    ("Cryogenic Superconducting Josephson Array", "Future Computing", draw_99_superconducting_josephson_array),
    ("Dyson-Ring Autonomous Compute Architecture", "Future Computing", draw_100_dyson_ring_compute_architecture),
]
