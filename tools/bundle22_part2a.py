#!/usr/bin/env python3
"""
Medium Bundle 22: Computer Hardware & Digital Studio — Part 2A (Drawings 51–75)

25 genuinely unique, studio-grade Medium-level computer hardware & tech coloring pages:
  6. Audio, Microphones & Streaming Gear (51–60)
  7. Networking, Servers & Cloud Hardware (61–70)
  8. Printers, Scanners & 3D Makers (71–75)

Every non-frame shape stays cleanly inside x=44..556, y=44..756.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle22_part1a import (
    code_lines,
    fan_wheel,
    open_arc_curve,
    page_frame,
    rect,
)
from bundle22_part1b import reg_poly, ribbon
from bundle_uniqueness import (
    line,
    open_curve,
    oval,
    poly,
    rot_oval,
    rrect,
    smooth_poly,
)


# ===========================================================================
# 51–60: AUDIO, MICROPHONES & STREAMING GEAR
# ===========================================================================

def draw_51_studio_condenser_mic_boom():
    s = page_frame("double")
    # Desk edge & heavy C-clamp mount on bottom-right
    s.append(rect(56, 650, 488, 32, fill="white", sw=4.0))
    s.append(rrect(438, 616, 72, 92, 8, fill="white", sw=3.8))
    s.append(rrect(454, 656, 40, 26, 4, fill="white", sw=2.6))
    s.append(rect(468, 708, 12, 34, fill="white", sw=3.0))
    s.append(rrect(448, 734, 52, 14, 6, fill="white", sw=2.8))
    # Articulated lower scissor boom arm struts rising from desk clamp to elbow
    s.append(ribbon([(474, 616), (512, 412)], width=16, fill="white", sw=3.2))
    s.append(ribbon([(448, 616), (486, 412)], width=12, fill="white", sw=2.8))
    s.append(oval(498, 404, 24, 24, fill="white", sw=3.6))
    s.append(oval(498, 404, 10, 10, fill="white", sw=2.4))
    # Upper boom arm extending diagonally across to mic shock mount
    s.append(ribbon([(494, 392), (308, 168)], width=16, fill="white", sw=3.2))
    s.append(ribbon([(484, 416), (298, 192)], width=12, fill="white", sw=2.8))
    # Swivel tension knob & mic hanger bracket
    s.append(oval(298, 180, 22, 22, fill="white", sw=3.4))
    s.append(rect(288, 202, 20, 48, fill="white", sw=3.2))
    # Elastic spider shock-mount cradle rings
    s.append(rrect(218, 284, 164, 134, 32, fill="white", sw=3.4))
    s.append(line(226, 304, 374, 396, sw=2.2))
    s.append(line(374, 304, 226, 396, sw=2.2))
    # Large-diaphragm studio condenser microphone body & mesh grille
    s.append(rrect(248, 250, 104, 214, 46, fill="white", sw=4.4))
    s.append(line(248, 348, 352, 348, sw=3.4))
    # Acoustic mesh capsule cross-hatch inside upper head
    for my in (276, 298, 320):
        s.append(line(256, my, 344, my, sw=2.0))
    for mx in (274, 300, 326):
        s.append(line(mx, 256, mx, 346, sw=2.0))
    # Gain / mute switch badge on mic chassis
    s.append(rrect(280, 372, 40, 56, 8, fill="white", sw=2.6))
    s.append(oval(300, 392, 8, 8, fill="white", sw=2.2))
    # XLR connector & curved audio cable trailing down
    s.append(rrect(284, 464, 32, 34, 6, fill="white", sw=3.2))
    s.append(ribbon([(300, 498), (306, 562), (376, 586), (446, 536)], width=12, fill="white", sw=2.8))
    # Gooseneck mesh pop-filter disc hovering in front-left of mic!
    s.append(ribbon([(246, 408), (156, 444), (144, 366)], width=10, fill="white", sw=2.8))
    s.append(oval(144, 312, 62, 68, fill="white", sw=3.8))
    s.append(oval(144, 312, 48, 54, fill="white", sw=2.4))
    for py in (278, 300, 322, 344):
        s.append(line(104, py, 184, py, sw=1.8))
    return s


def draw_52_studio_monitor_headphones():
    s = page_frame("arch")
    # Weighted sculpted aluminum headphone desk stand
    s.append(rrect(164, 646, 272, 34, 14, fill="white", sw=4.0))
    s.append(poly([(284, 646), (290, 212), (310, 212), (316, 646)], fill="white", sw=3.4))
    s.append(rrect(246, 198, 108, 22, 10, fill="white", sw=3.2))
    # Cushioned leather headband arch spanning over stand
    s.append(smooth_poly([
        (106, 378), (124, 218), (218, 126), (300, 114),
        (382, 126), (476, 218), (494, 378),
        (456, 384), (438, 246), (366, 174), (300, 164),
        (234, 174), (162, 246), (144, 384),
    ], fill="white", sw=4.4))
    # Padded headband underside stitching segments
    for hx in (228, 264, 300, 336, 372):
        s.append(line(hx, 124, hx, 162, sw=2.2))
    # Sliding brushed-steel headband adjustment yokes
    s.append(rrect(108, 356, 36, 68, 8, fill="white", sw=3.4))
    s.append(rrect(456, 356, 36, 68, 8, fill="white", sw=3.4))
    # Left & Right open-back earcup shells + plush memory-foam cushions
    for side, cx in ((-1, 160), (1, 440)):
        # Plush inner earpad facing center
        s.append(rrect(cx + side * (-54) - 24, 412, 48, 186, 24, fill="white", sw=3.8))
        # Outer acoustic earcup housing
        s.append(rrect(cx - 46, 404, 92, 202, 42, fill="white", sw=4.2))
        # Open-back acoustic honeycomb grille oval
        s.append(oval(cx, 505, 32, 68, fill="white", sw=2.8))
        for gy in range(458, 560, 18):
            s.append(line(cx - 24, gy, cx + 24, gy, sw=2.0))
        s.append(oval(cx, 505, 14, 28, fill="white", sw=2.4))
    # Coiled studio 1/4-inch audio cable looping neatly from left earcup
    s.append(ribbon([(152, 606), (132, 696), (254, 722), (384, 712)], width=12, fill="white", sw=2.8))
    for cx in range(186, 324, 18):
        s.append(oval(cx, 714, 9, 18, fill="white", sw=2.2))
    # 6.35mm TRS stereo studio jack plug
    s.append(rrect(384, 700, 44, 24, 6, fill="white", sw=3.0))
    s.append(poly([(428, 706), (478, 706), (492, 712), (478, 718), (428, 718)], fill="white", sw=2.8))
    s.append(line(446, 706, 446, 718, sw=2.0))
    s.append(line(462, 706, 462, 718, sw=2.0))
    return s


def draw_53_usb_audio_interface():
    s = page_frame("double")
    # Perspective top shell of brushed-metal desktop USB audio interface
    s.append(poly([(98, 224), (502, 224), (538, 312), (62, 312)], fill="white", sw=4.2))
    # Front brushed faceplate with dual XLR combo jacks & precision dials
    s.append(rrect(62, 308, 476, 258, 18, fill="white", sw=4.4))
    s.append(rrect(80, 326, 440, 222, 10, fill="white", sw=3.0))
    # Rubber isolation feet underneath
    s.append(rrect(108, 566, 62, 20, 6, fill="white", sw=3.2))
    s.append(rrect(430, 566, 62, 20, 6, fill="white", sw=3.2))
    # Dual Neutrik XLR/TRS combo inputs on left side
    for jx in (148, 248):
        s.append(oval(jx, 412, 38, 38, fill="white", sw=3.4))
        s.append(oval(jx, 412, 24, 24, fill="white", sw=2.6))
        for px, py in ((jx - 11, 404), (jx + 11, 404), (jx, 424)):
            s.append(oval(px, py, 4, 4, fill="white", sw=2.0))
        # Input gain knob directly above combo jack
        s.append(oval(jx, 496, 24, 24, fill="white", sw=3.0))
        s.append(line(jx, 496, jx + 12, 484, sw=2.4))
    # Vertical dual-channel LED peak level meter bar in center
    s.append(rrect(306, 356, 52, 162, 8, fill="white", sw=2.8))
    for ly in range(370, 502, 22):
        s.append(rect(316, ly, 12, 12, fill="white", sw=2.0))
        s.append(rect(336, ly, 12, 12, fill="white", sw=2.0))
    # Large weighted main studio monitor volume dial on right!
    s.append(oval(440, 412, 54, 54, fill="white", sw=3.8))
    s.append(oval(440, 412, 36, 36, fill="white", sw=2.8))
    s.append(line(440, 412, 466, 386, sw=3.0))
    # 48V phantom power switch + direct monitor button + headphone jack
    s.append(rrect(384, 494, 48, 30, 6, fill="white", sw=2.6))
    s.append(oval(466, 508, 18, 18, fill="white", sw=2.8))
    s.append(oval(466, 508, 8, 8, fill="white", sw=2.2))
    # Acoustic waveform graphic floating cleanly above the interface
    s.append(rrect(112, 98, 376, 94, 14, fill="white", sw=3.2))
    s.append(line(128, 145, 472, 145, sw=2.0))
    heights = [14, 28, 44, 24, 56, 34, 62, 42, 26, 50, 30, 18]
    for i, bh in enumerate(heights):
        s.append(rrect(144 + i * 26, 145 - bh * 0.5, 14, bh, 4, fill="white", sw=2.2))
    # Braided USB-C + XLR cable tails peeking below
    s.append(ribbon([(184, 586), (176, 654), (274, 686)], width=12, fill="white", sw=2.8))
    s.append(ribbon([(416, 586), (424, 654), (332, 686)], width=12, fill="white", sw=2.8))
    return s


def draw_54_bookshelf_studio_monitors():
    s = page_frame("corners")
    # Desk surface baseline
    s.append(line(56, 678, 544, 678, sw=3.4))
    # Matched Left & Right Reference Studio Monitor Speakers on angled acoustic foam pads!
    for sx in (78, 326):
        # Acoustic isolation foam wedge base
        s.append(poly([(sx + 8, 628), (sx + 188, 628), (sx + 196, 674), (sx, 674)], fill="white", sw=3.6))
        s.append(line(sx + 18, 652, sx + 178, 652, sw=2.2))
        # Speaker cabinet body with inner chamfered baffle
        s.append(rrect(sx, 174, 196, 452, 18, fill="white", sw=4.4))
        s.append(rrect(sx + 16, 192, 164, 416, 12, fill="white", sw=3.0))
        cx = sx + 98
        # Top silk-dome tweeter inside sculpted waveguide flare
        s.append(rrect(cx - 56, 214, 112, 98, 22, fill="white", sw=3.0))
        s.append(oval(cx, 263, 36, 36, fill="white", sw=3.0))
        s.append(oval(cx, 263, 18, 18, fill="white", sw=2.4))
        # Lower 6.5-inch woven-kevlar woofer cone with surround & dust cap
        s.append(oval(cx, 444, 72, 72, fill="white", sw=3.8))
        s.append(oval(cx, 444, 58, 58, fill="white", sw=2.8))
        s.append(oval(cx, 444, 24, 24, fill="white", sw=3.0))
        # 4 perimeter mounting hex bolts around woofer ring
        for ang in (45, 135, 225, 315):
            rad = math.radians(ang)
            s.append(oval(cx + math.cos(rad) * 65, 444 + math.sin(rad) * 65, 4.5, 4.5, fill="white", sw=2.0))
        # Front-firing horizontal bass reflex port slot at bottom
        s.append(rrect(cx - 56, 552, 112, 26, 12, fill="white", sw=3.0))
        s.append(oval(cx, 594, 5, 5, fill="white", sw=2.2))
    # Crisp radiating acoustic stereo waves between tweeters
    open_arc_curve(s, 300, 263, 28, 48, -60, 60, steps=8, sw=2.4)
    open_arc_curve(s, 300, 263, 28, 48, 120, 240, steps=8, sw=2.4)
    # Floating audio EQ badge centered above speakers
    s.append(rrect(192, 92, 216, 52, 16, fill="white", sw=3.0))
    for i, bh in enumerate((16, 30, 22, 34, 24, 14)):
        s.append(rect(218 + i * 28, 136 - bh, 14, bh, fill="white", sw=2.2))
    return s


def draw_55_ring_light_streaming_webcam():
    s = page_frame("medallion")
    # Tripod legs spread wide at bottom
    s.append(poly([(284, 584), (316, 584), (138, 720), (104, 704)], fill="white", sw=3.8))
    s.append(poly([(284, 584), (316, 584), (496, 704), (462, 720)], fill="white", sw=3.8))
    s.append(rect(288, 584, 24, 146, fill="white", sw=3.8))
    # Telescoping center tripod mast & locking collars
    s.append(rect(284, 470, 32, 120, fill="white", sw=3.8))
    s.append(rrect(272, 514, 56, 24, 6, fill="white", sw=3.2))
    s.append(rrect(272, 568, 56, 26, 6, fill="white", sw=3.2))
    # Large circular LED studio key ring light!
    s.append(oval(300, 286, 184, 184, fill="white", sw=4.4))
    s.append(oval(300, 286, 132, 132, fill="white", sw=4.0))
    # Radial LED diffuser segment dividers around ring face
    for ang in range(0, 360, 30):
        rad = math.radians(ang)
        s.append(line(300 + math.cos(rad) * 134, 286 + math.sin(rad) * 134,
                      300 + math.cos(rad) * 182, 286 + math.sin(rad) * 182, sw=2.2))
    # Center 4K streaming webcam mounted on gooseneck inside the ring!
    s.append(rect(288, 352, 24, 66, fill="white", sw=3.2))
    s.append(rrect(218, 240, 164, 108, 20, fill="white", sw=4.0))
    # Multi-element glass camera lens barrel
    s.append(oval(300, 294, 42, 42, fill="white", sw=3.6))
    s.append(oval(300, 294, 28, 28, fill="white", sw=2.6))
    s.append(oval(300, 294, 14, 14, fill="white", sw=2.2))
    s.append(oval(292, 284, 5, 5, fill="white", sw=1.8))
    # Recording status tally light pill on top of webcam
    s.append(rrect(274, 224, 52, 18, 8, fill="white", sw=2.6))
    # Inline brightness & color-temperature remote controller hanging off power cord
    s.append(ribbon([(316, 536), (402, 548), (434, 594)], width=10, fill="white", sw=2.6))
    s.append(rrect(412, 588, 52, 92, 12, fill="white", sw=3.2))
    for by in (606, 628, 650):
        s.append(oval(438, by, 8, 8, fill="white", sw=2.2))
    return s


def draw_56_broadcast_audio_mixer():
    s = page_frame("double")
    # Sloped 6-channel broadcast podcast & streaming mixing console
    s.append(poly([(76, 126), (524, 126), (546, 676), (54, 676)], fill="white", sw=4.4))
    s.append(poly([(94, 146), (506, 146), (526, 654), (74, 654)], fill="white", sw=3.0))
    # Top row: 6 XLR/Line input jacks + LED stereo VU master bar on right
    for i in range(4):
        cx = 128 + i * 74
        s.append(oval(cx, 182, 18, 18, fill="white", sw=2.8))
        s.append(oval(cx, 182, 8, 8, fill="white", sw=2.0))
        # 3 vertical EQ rotary knobs per channel (High, Mid, Low)
        for ky in (238, 290, 342):
            s.append(oval(cx, ky, 16, 16, fill="white", sw=2.6))
            s.append(line(cx, ky, cx + 8, ky - 8, sw=2.0))
        # Illuminated channel mute & solo buttons
        s.append(rrect(cx - 18, 380, 36, 22, 5, fill="white", sw=2.4))
        # Precision vertical channel fader track & sculpted fader cap!
        s.append(rrect(cx - 5, 422, 10, 198, 4, fill="white", sw=2.4))
        fader_y = 468 + ((i * 37) % 106)
        s.append(rrect(cx - 20, fader_y, 40, 26, 5, fill="white", sw=3.0))
        s.append(line(cx - 16, fader_y + 13, cx + 16, fader_y + 13, sw=2.4))
    # Right master section: Dual VU meter display + 6 sound-effect trigger pads + master fader
    s.append(rrect(396, 166, 102, 124, 8, fill="white", sw=3.0))
    for vy in range(180, 276, 18):
        s.append(rect(412, vy, 28, 10, fill="white", sw=2.0))
        s.append(rect(454, vy, 28, 10, fill="white", sw=2.0))
    # 2x3 Podcast soundboard sampler pads
    for r in range(3):
        for c in range(2):
            s.append(rrect(400 + c * 50, 310 + r * 48, 42, 38, 8, fill="white", sw=2.6))
    # Master stereo fader & headphone knob at bottom-right
    s.append(rrect(442, 466, 12, 154, 4, fill="white", sw=2.4))
    s.append(rrect(424, 514, 48, 28, 6, fill="white", sw=3.2))
    s.append(line(428, 528, 468, 528, sw=2.4))
    return s


def draw_57_wireless_gaming_headset_dock():
    s = page_frame("corners")
    # Desk baseline
    s.append(line(56, 684, 544, 684, sw=3.2))
    # Angular esports wireless headset silhouette hovering above its OLED base dock
    # Outer geometric headband frame
    s.append(smooth_poly([
        (116, 332), (138, 176), (226, 104), (300, 94),
        (374, 104), (462, 176), (484, 332),
        (442, 338), (424, 206), (358, 152), (300, 144),
        (242, 152), (176, 206), (158, 338),
    ], fill="white", sw=4.4))
    # Suspended ski-goggle comfort strap stretched cleanly below inner headband
    s.append(ribbon([(166, 224), (300, 184), (434, 224)], width=18, fill="white", sw=3.0))
    # Left & right faceted angular esports earcups
    for side, cx in ((-1, 154), (1, 446)):
        s.append(rrect(cx - 48, 326, 96, 188, 30, fill="white", sw=4.2))
        # Inner plush oval earpads
        s.append(rrect(cx + side * (-52) - 22, 342, 44, 156, 20, fill="white", sw=3.4))
        # Geometric RGB accent polygon on outer shell
        s.append(reg_poly(cx, 420, 32, 6, rot_deg=30, fill="white", sw=2.8))
        s.append(reg_poly(cx, 420, 16, 6, rot_deg=0, fill="white", sw=2.2))
    # Detachable flexible flip-to-mute boom microphone curving from left earcup!
    s.append(ribbon([(144, 488), (196, 536), (282, 524)], width=12, fill="white", sw=3.0))
    s.append(rrect(276, 506, 52, 32, 14, fill="white", sw=3.2))
    for mx in (290, 302, 314):
        s.append(line(mx, 512, mx, 532, sw=2.0))
    # Sleek wireless DAC & OLED battery base station resting below
    s.append(rrect(126, 574, 348, 104, 16, fill="white", sw=4.2))
    s.append(rrect(148, 594, 204, 64, 8, fill="white", sw=3.0))
    # OLED battery icon + EQ bars on base station screen
    s.append(rrect(164, 610, 56, 30, 5, fill="white", sw=2.4))
    s.append(rect(220, 618, 8, 14, fill="white", sw=2.2))
    for i, bh in enumerate((18, 32, 24, 38, 28)):
        s.append(rect(246 + i * 18, 648 - bh, 10, bh, fill="white", sw=2.0))
    # Large clickable OLED control wheel & back button on right side of dock
    s.append(oval(418, 626, 32, 32, fill="white", sw=3.4))
    s.append(oval(418, 626, 16, 16, fill="white", sw=2.4))
    return s


def draw_58_desktop_soundbar_and_subwoofer():
    s = page_frame("clean")
    # Upper section: Sleek low-profile desktop monitor soundbar with angled grille
    s.append(rrect(64, 134, 472, 126, 34, fill="white", sw=4.4))
    s.append(rrect(86, 152, 428, 90, 22, fill="white", sw=3.0))
    # Left & Right visible acoustic drivers behind soundbar mesh
    for cx in (152, 448):
        s.append(oval(cx, 197, 36, 36, fill="white", sw=2.8))
        s.append(oval(cx, 197, 16, 16, fill="white", sw=2.4))
    # Center touch-control volume & Bluetooth pill bar
    s.append(rrect(224, 174, 152, 46, 16, fill="white", sw=2.8))
    for bx in (252, 284, 316, 348):
        s.append(oval(bx, 197, 9, 9, fill="white", sw=2.2))
    # Soundbar desktop feet
    s.append(rrect(128, 260, 54, 16, 5, fill="white", sw=3.0))
    s.append(rrect(418, 260, 54, 16, 5, fill="white", sw=3.0))
    # Lower section: Heavy ported cube desktop subwoofer with dramatic bass driver!
    s.append(rrect(128, 348, 344, 344, 24, fill="white", sw=4.4))
    s.append(rrect(148, 368, 304, 304, 16, fill="white", sw=3.0))
    # Massive central 8-inch subwoofer cone with concentric ribbed surround
    s.append(oval(300, 496, 118, 118, fill="white", sw=4.0))
    s.append(oval(300, 496, 94, 94, fill="white", sw=2.8))
    s.append(oval(300, 496, 68, 68, fill="white", sw=2.4))
    s.append(oval(300, 496, 36, 36, fill="white", sw=3.2))
    # Wide bottom bass-reflex port slot
    s.append(rrect(198, 628, 204, 28, 12, fill="white", sw=3.0))
    # Four isolation cone spikes/feet under subwoofer
    s.append(rrect(158, 692, 48, 24, 6, fill="white", sw=3.2))
    s.append(rrect(394, 692, 48, 24, 6, fill="white", sw=3.2))
    # Symmetrical bass vibration arcs flanking subwoofer
    open_arc_curve(s, 122, 496, 48, 86, 130, 230, steps=10, sw=2.6)
    open_arc_curve(s, 478, 496, 48, 86, -50, 50, steps=10, sw=2.6)
    return s


def draw_59_acoustic_vocal_booth_panels():
    s = page_frame("double")
    # Background studio wall with 3x2 geometric acoustic wedge foam tiles!
    for r in range(2):
        for c in range(3):
            tx = 92 + c * 144
            ty = 94 + r * 116
            s.append(rrect(tx, ty, 128, 102, 8, fill="white", sw=3.0))
            if (r + c) % 2 == 0:
                for lx in range(tx + 22, tx + 116, 22):
                    s.append(line(lx, ty + 8, lx, ty + 94, sw=2.0))
            else:
                for ly in range(ty + 22, ty + 90, 22):
                    s.append(line(tx + 8, ly, tx + 120, ly, sw=2.0))
    # Desk surface below
    s.append(rect(56, 646, 488, 34, fill="white", sw=4.0))
    # Curved 3-panel portable tabletop vocal isolation shield wrapping the mic!
    # Left angled wing
    s.append(poly([(106, 346), (206, 376), (206, 578), (106, 608)], fill="white", sw=4.0))
    # Center concave acoustic shield panel
    s.append(rect(206, 376, 188, 202, fill="white", sw=4.0))
    # Right angled wing
    s.append(poly([(394, 376), (494, 346), (494, 608), (394, 578)], fill="white", sw=4.0))
    # Vertical acoustic foam ridge flutes inside all three panels
    for fx in (132, 158, 184, 234, 266, 300, 334, 366, 416, 442, 468):
        s.append(line(fx, 386, fx, 568, sw=2.0))
    # Weighted round tabletop microphone stand rising inside booth
    s.append(oval(300, 636, 86, 22, fill="white", sw=3.8))
    s.append(rect(288, 514, 24, 122, fill="white", sw=3.4))
    # Broadcast dynamic vocal microphone centered in front of acoustic foam
    s.append(rrect(264, 404, 72, 118, 32, fill="white", sw=4.2))
    s.append(line(264, 464, 336, 464, sw=3.0))
    for gy in (424, 444):
        s.append(line(272, gy, 328, gy, sw=2.0))
    s.append(oval(300, 492, 10, 10, fill="white", sw=2.4))
    return s


def draw_60_portable_field_audio_recorder():
    s = page_frame("corners")
    # Iconic crossed XY stereo condenser microphone capsules at top!
    s.append(poly([(196, 212), (242, 118), (288, 142), (254, 232)], fill="white", sw=4.0))
    s.append(poly([(404, 212), (358, 118), (312, 142), (346, 232)], fill="white", sw=4.0))
    # Protective metal mic roll-bar guard brackets flanking capsules
    s.append(poly([(164, 256), (174, 134), (220, 104), (232, 120), (192, 146), (184, 256)], fill="white", sw=3.4))
    s.append(poly([(436, 256), (426, 134), (380, 104), (368, 120), (408, 146), (416, 256)], fill="white", sw=3.4))
    # Handheld recorder armored chassis
    s.append(rrect(164, 236, 272, 466, 30, fill="white", sw=4.4))
    s.append(rrect(184, 256, 232, 426, 18, fill="white", sw=3.0))
    # Backlit LCD stereo level meter & timecode screen
    s.append(rrect(204, 276, 192, 124, 10, fill="white", sw=3.4))
    s.append(rrect(218, 290, 164, 28, 5, fill="white", sw=2.2))
    # L & R horizontal peak level bars on screen
    for ry in (334, 366):
        s.append(rrect(218, ry, 164, 20, 4, fill="white", sw=2.2))
        for bx in range(228, 356, 18):
            s.append(line(bx, ry + 3, bx, ry + 17, sw=2.0))
    # Prominent circular Record button + Play/Pause/Stop transport cluster
    s.append(oval(300, 462, 34, 34, fill="white", sw=3.8))
    s.append(oval(300, 462, 16, 16, fill="white", sw=2.8))
    s.append(rrect(208, 444, 46, 36, 8, fill="white", sw=2.6))
    s.append(rrect(346, 444, 46, 36, 8, fill="white", sw=2.6))
    # 4 track-arm selector buttons (TR1-TR4)
    for i in range(4):
        s.append(rrect(206 + i * 48, 518, 40, 28, 6, fill="white", sw=2.4))
    # Perforated built-in playback speaker grille at bottom
    s.append(rrect(208, 568, 184, 92, 14, fill="white", sw=2.8))
    for gy in (586, 606, 626, 646):
        s.append(line(226, gy, 374, gy, sw=2.2))
    # Side rotary input gain wheel on right edge
    s.append(rrect(436, 356, 18, 76, 6, fill="white", sw=3.0))
    return s


# ===========================================================================
# 61–70: NETWORKING, SERVERS & CLOUD HARDWARE
# ===========================================================================

def draw_61_wifi7_gaming_router():
    s = page_frame("double")
    # Radiating Wi-Fi 7 high-speed signal waves arching cleanly across top
    for r in (56, 98, 140):
        open_arc_curve(s, 300, 276, r * 1.45, r, -155, -25, steps=14, sw=2.8)
    # 6 Bold sculpted external high-gain flat-blade antennas fanned outward!
    ant_specs = [
        ((134, 434), (72, 232), (104, 224), (160, 424)),
        ((204, 412), (168, 198), (200, 194), (232, 406)),
        ((268, 404), (260, 186), (288, 186), (294, 404)),
        ((332, 404), (340, 186), (312, 186), (306, 404)),
        ((396, 412), (432, 198), (400, 194), (368, 406)),
        ((466, 434), (528, 232), (496, 224), (440, 424)),
    ]
    for pts in ant_specs:
        s.append(poly(list(pts), fill="white", sw=3.6))
    # Faceted stealth-wing Wi-Fi 7 router chassis body
    s.append(poly([
        (114, 416), (486, 416), (542, 548), (476, 608),
        (124, 608), (58, 548),
    ], fill="white", sw=4.4))
    # Top aerodynamic cooling louver vents flanking center chevron crest
    for side in (-1, 1):
        for k in range(4):
            vx = 300 + side * (72 + k * 28)
            s.append(line(vx, 438, vx + side * 18, 514, sw=2.6))
    # Central armored status emblem & LED chevron bar
    s.append(poly([(300, 432), (356, 476), (300, 524), (244, 476)], fill="white", sw=3.2))
    s.append(poly([(300, 452), (332, 476), (300, 504), (268, 476)], fill="white", sw=2.4))
    # Front beveled LED status bar & 10GbE LAN port indicator strip
    s.append(poly([(124, 608), (476, 608), (464, 654), (136, 654)], fill="white", sw=4.0))
    for lx in range(178, 430, 40):
        s.append(rrect(lx, 622, 24, 18, 4, fill="white", sw=2.4))
    # Subtle desk reflection horizon
    s.append(line(72, 686, 528, 686, sw=2.8))
    return s


def draw_62_mesh_wifi_pod_trio():
    s = page_frame("clean")
    # Dashed triangular wireless mesh backhaul beams connecting all 3 nodes!
    s.append(line(300, 214, 162, 504, sw=2.8))
    s.append(line(300, 214, 438, 504, sw=2.8))
    s.append(line(162, 534, 438, 534, sw=2.8))
    # Center signal pulse badge at geometric heart of mesh triangle
    s.append(oval(300, 424, 48, 48, fill="white", sw=3.2))
    s.append(oval(300, 424, 22, 22, fill="white", sw=2.4))
    open_arc_curve(s, 300, 424, 34, 34, -145, -35, steps=8, sw=2.2)
    open_arc_curve(s, 300, 424, 34, 34, 35, 145, steps=8, sw=2.2)
    # Three sleek cylindrical smart-home Mesh Wi-Fi pillar nodes (1 top gateway + 2 lower satellites)
    pods = [
        (300, 224, 72, 162),   # Primary top gateway node
        (158, 524, 66, 152),   # Left room satellite node
        (442, 524, 66, 152),   # Right room satellite node
    ]
    for cx, cy, rx, h in pods:
        # Soft ellipse shadow base
        s.append(oval(cx, cy + h * 0.5 + 14, rx + 14, 22, fill="white", sw=2.8))
        # Cylindrical node body
        s.append(rrect(cx - rx, cy - h * 0.5, rx * 2, h, 34, fill="white", sw=4.2))
        # Recessed oval top ventilation rim
        s.append(oval(cx, cy - h * 0.5 + 26, rx - 10, 20, fill="white", sw=3.0))
        s.append(oval(cx, cy - h * 0.5 + 26, rx - 28, 10, fill="white", sw=2.2))
        # Subtle mid-body accent ring & status LED pill
        open_arc_curve(s, cx, cy + 18, rx - 2, 16, 10, 170, steps=10, sw=2.4)
        s.append(rrect(cx - 16, cy + 36, 32, 10, 5, fill="white", sw=2.4))
        # Signal halo arcs above each node
        open_arc_curve(s, cx, cy - h * 0.5 - 12, 32, 20, -150, -30, steps=8, sw=2.4)
        open_arc_curve(s, cx, cy - h * 0.5 - 12, 52, 32, -150, -30, steps=10, sw=2.4)
    return s


def draw_63_four_bay_nas_vault():
    s = page_frame("double")
    # 4-Bay Desktop NAS Storage Vault with one hot-swap drive caddy partially pulled out!
    # Main heavy matte-black cube chassis
    s.append(rrect(76, 154, 448, 474, 22, fill="white", sw=4.4))
    # Rubber feet
    s.append(rrect(108, 628, 68, 22, 6, fill="white", sw=3.4))
    s.append(rrect(424, 628, 68, 22, 6, fill="white", sw=3.4))
    # Right status strip (power button, status LEDs, front USB-A copy port)
    s.append(rrect(456, 184, 48, 414, 10, fill="white", sw=3.0))
    for ly in (212, 244, 276, 308):
        s.append(rrect(468, ly, 24, 14, 4, fill="white", sw=2.2))
    s.append(oval(480, 424, 14, 14, fill="white", sw=2.8))
    s.append(rrect(468, 524, 24, 44, 4, fill="white", sw=2.6))
    # Bays 1, 2, and 4 seated flush inside chassis
    bay_xs = [98, 186, 274, 362]
    for idx, bx in enumerate(bay_xs):
        if idx == 2:
            # Open recessed dark slot behind pulled-out Bay 3 caddy
            s.append(rrect(bx, 184, 78, 414, 8, fill="white", sw=3.0))
            s.append(rect(bx + 22, 244, 34, 294, fill="white", sw=2.2))
        else:
            s.append(rrect(bx, 184, 78, 414, 8, fill="white", sw=3.6))
            # Top latch handle & drive status LED
            s.append(rrect(bx + 12, 202, 54, 42, 6, fill="white", sw=2.6))
            s.append(oval(bx + 39, 223, 6, 6, fill="white", sw=2.0))
            # Vertical ventilation louvers down front of drive tray
            for ly in range(272, 540, 26):
                s.append(rrect(bx + 14, ly, 50, 12, 4, fill="white", sw=2.0))
            # Keyhole lock icon at bottom
            s.append(oval(bx + 39, 572, 9, 9, fill="white", sw=2.2))
    # Bay 3 hot-swap drive caddy sliding forward in dynamic perspective!
    s.append(poly([(284, 244), (368, 244), (394, 676), (258, 676)], fill="white", sw=4.2))
    s.append(rrect(278, 622, 96, 42, 8, fill="white", sw=3.2))
    s.append(rrect(294, 286, 64, 304, 8, fill="white", sw=2.8))
    s.append(oval(326, 404, 24, 24, fill="white", sw=2.4))
    return s


def draw_64_managed_ethernet_switch():
    s = page_frame("corners")
    # 24-Port Managed Enterprise Gigabit Switch with rack ears & color-coded patch cables
    # Left & right steel rack-mounting L-brackets with oval mounting holes
    s.append(rrect(54, 242, 34, 152, 6, fill="white", sw=3.6))
    s.append(rrect(512, 242, 34, 152, 6, fill="white", sw=3.6))
    for ex in (71, 529):
        for ey in (268, 318, 368):
            s.append(oval(ex, ey, 7, 10, fill="white", sw=2.4))
    # Main wide 1U switch metal front faceplate
    s.append(rrect(84, 226, 432, 184, 10, fill="white", sw=4.4))
    # Status LED cluster & console port on left
    s.append(rrect(100, 246, 54, 144, 8, fill="white", sw=2.8))
    for ly in (264, 288, 312, 336):
        s.append(oval(127, ly, 7, 7, fill="white", sw=2.2))
    s.append(rrect(112, 354, 30, 24, 4, fill="white", sw=2.4))
    # 16 RJ45 Ethernet ports arranged cleanly in 2 rows of 8 (grouped in 4s)
    for row in range(2):
        for col in range(8):
            gap = 12 if col >= 4 else 0
            px = 168 + col * 30 + gap
            py = 256 + row * 68
            s.append(rrect(px, py, 24, 46, 4, fill="white", sw=2.4))
            s.append(rect(px + 5, py + 12, 14, 22, fill="white", sw=1.8))
    # 4 SFP+ Fiber Uplink cages on far right
    for row in range(2):
        for col in range(2):
            sx = 432 + col * 38
            sy = 256 + row * 68
            s.append(rrect(sx, sy, 32, 46, 5, fill="white", sw=2.8))
    # 4 sweeping Ethernet patch cables plugged into front ports curving down gracefully!
    cables = [
        ([(180, 358), (168, 496), (118, 594), (118, 694)], 118),
        ([(240, 358), (236, 512), (242, 608), (242, 694)], 242),
        ([(342, 358), (356, 512), (362, 608), (362, 694)], 362),
        ([(448, 358), (476, 496), (482, 594), (482, 694)], 482),
    ]
    for pts, end_x in cables:
        s.append(ribbon(pts, width=14, fill="white", sw=3.0))
        # RJ45 modular plug boots at bottom ends
        s.append(rrect(end_x - 16, 686, 32, 36, 5, fill="white", sw=3.0))
    # Top perspective lid showing chassis depth & side ventilation slots
    s.append(poly([(84, 226), (132, 144), (468, 144), (516, 226)], fill="white", sw=3.8))
    for vx in range(164, 446, 28):
        s.append(line(vx, 162, vx, 208, sw=2.2))
    return s


def draw_65_data_center_server_rack():
    s = page_frame("double")
    # Tall 42U Data Center Server Rack Cabinet with casters & modular 1U/2U blades!
    # Heavy locking floor wheels at bottom
    s.append(oval(146, 712, 22, 22, fill="white", sw=3.4))
    s.append(oval(454, 712, 22, 22, fill="white", sw=3.4))
    # Outer steel cabinet enclosure
    s.append(rrect(104, 82, 392, 616, 16, fill="white", sw=4.4))
    # Left & right vertical cable-management raceways
    s.append(rect(122, 102, 28, 576, fill="white", sw=2.6))
    s.append(rect(450, 102, 28, 576, fill="white", sw=2.6))
    for cy in range(134, 650, 56):
        s.append(rrect(128, cy, 16, 26, 4, fill="white", sw=2.0))
        s.append(rrect(456, cy, 16, 26, 4, fill="white", sw=2.0))
    # 6 stacked modular rackmount server units inside the center bay
    # Unit 1 (Top): Core network patch switch
    s.append(rrect(158, 106, 284, 58, 6, fill="white", sw=3.2))
    for px in range(174, 424, 22):
        s.append(rect(px, 122, 14, 24, fill="white", sw=2.0))
    # Units 2–4: High-density 2U compute blades with storage drive bays & LEDs
    for uy in (178, 274, 370):
        s.append(rrect(158, uy, 284, 82, 6, fill="white", sw=3.4))
        for dx in range(172, 376, 42):
            s.append(rrect(dx, uy + 14, 34, 54, 4, fill="white", sw=2.2))
        s.append(oval(418, uy + 30, 8, 8, fill="white", sw=2.2))
        s.append(oval(418, uy + 54, 8, 8, fill="white", sw=2.2))
    # Unit 5: Rackmount LCD monitoring console drawer
    s.append(rrect(158, 466, 284, 86, 6, fill="white", sw=3.4))
    s.append(rrect(176, 480, 178, 58, 6, fill="white", sw=2.6))
    s.append(poly([(188, 526), (220, 496), (254, 514), (294, 488), (338, 506)], fill="white", sw=2.2))
    for ky in (488, 514):
        s.append(rrect(368, ky, 58, 18, 4, fill="white", sw=2.2))
    # Unit 6 (Bottom): Heavy rackmount redundant UPS power shelf
    s.append(rrect(158, 566, 284, 106, 8, fill="white", sw=3.6))
    for vx in range(178, 338, 22):
        s.append(line(vx, 584, vx, 654, sw=2.2))
    s.append(rrect(354, 584, 72, 70, 8, fill="white", sw=2.8))
    s.append(oval(390, 619, 18, 18, fill="white", sw=2.4))
    return s


def draw_66_fiber_optic_transceivers():
    s = page_frame("medallion")
    # Studio close-up of twin metallic SFP+ fiber-optic transceiver modules & LC duplex optical cables!
    # Left & Right metallic SFP+ transceiver cartridges positioned side-by-side
    for tx in (118, 336):
        # Gold edge-card PCB tongue at top
        s.append(rrect(tx + 24, 118, 98, 58, 6, fill="white", sw=3.4))
        for px in range(tx + 36, tx + 114, 14):
            s.append(line(px, 124, px, 170, sw=2.2))
        # Brushed aluminum SFP+ housing sleeve
        s.append(rrect(tx, 170, 146, 232, 12, fill="white", sw=4.4))
        s.append(rrect(tx + 18, 194, 110, 114, 8, fill="white", sw=2.8))
        # Optical laser schematic emblem on housing label
        s.append(oval(tx + 73, 251, 28, 28, fill="white", sw=2.6))
        s.append(line(tx + 32, 251, tx + 114, 251, sw=2.2))
        # Flip-down metallic extraction bail latch bar
        s.append(rrect(tx + 24, 332, 98, 24, 8, fill="white", sw=3.0))
        # Dual LC optical port barrels at bottom
        s.append(rrect(tx + 24, 402, 42, 46, 6, fill="white", sw=3.4))
        s.append(rrect(tx + 80, 402, 42, 46, 6, fill="white", sw=3.4))
    # Twin duplex fiber-optic patch cords looping gracefully & crossing into an infinity-style optical loop!
    s.append(ribbon([(163, 448), (160, 566), (254, 654), (366, 654), (437, 566), (437, 448)], width=16, fill="white", sw=3.2))
    s.append(ribbon([(219, 448), (224, 544), (300, 594), (376, 544), (381, 448)], width=16, fill="white", sw=3.2))
    # Protective strain-relief boot collars below LC connectors
    for bx in (163, 219, 381, 437):
        s.append(rrect(bx - 12, 448, 24, 44, 6, fill="white", sw=2.8))
    # Glowing light-pulse diamond packets traveling along the fiber lines
    for lx, ly in ((220, 622), (300, 654), (380, 622)):
        s.append(reg_poly(lx, ly, 16, 4, rot_deg=0, fill="white", sw=2.6))
    return s


def draw_67_hardware_firewall_appliance():
    s = page_frame("double")
    # Top shield security emblem floating cleanly above the firewall box!
    s.append(poly([
        (300, 96), (396, 134), (384, 234), (300, 294), (216, 234), (204, 134),
    ], fill="white", sw=4.2))
    s.append(poly([
        (300, 118), (374, 148), (364, 224), (300, 270), (236, 224), (226, 148),
    ], fill="white", sw=2.8))
    # Padlock icon inside the security shield
    s.append(rrect(278, 152, 44, 44, 20, fill="white", sw=3.0))
    s.append(rrect(268, 184, 64, 52, 10, fill="white", sw=3.4))
    s.append(oval(300, 208, 9, 9, fill="white", sw=2.4))
    # Brushed-metal Hardware Firewall & VPN Appliance desktop box
    s.append(poly([(98, 336), (502, 336), (538, 412), (62, 412)], fill="white", sw=4.0))
    s.append(rrect(62, 408, 476, 198, 16, fill="white", sw=4.4))
    s.append(rrect(80, 426, 440, 162, 10, fill="white", sw=3.0))
    # Left LED status strip (PWR, SYS, VPN, THREAT, HA)
    for i, ly in enumerate((446, 474, 502, 530, 558)):
        s.append(oval(104, ly, 7, 7, fill="white", sw=2.2))
        s.append(line(120, ly, 156, ly, sw=2.2))
    # Console RJ45 + 2 WAN + 4 LAN + 1 DMZ hardware port bank!
    for i in range(6):
        px = 178 + i * 54
        s.append(rrect(px, 456, 44, 56, 6, fill="white", sw=3.0))
        s.append(rect(px + 9, 472, 26, 24, fill="white", sw=2.2))
        s.append(rrect(px + 6, 526, 32, 18, 4, fill="white", sw=2.2))
    # Dual USB failover ports on bottom right
    s.append(rrect(178, 556, 64, 18, 4, fill="white", sw=2.4))
    s.append(rrect(256, 556, 64, 18, 4, fill="white", sw=2.4))
    # Feet & twin encrypted network lines exiting cleanly below
    s.append(rrect(108, 606, 64, 22, 6, fill="white", sw=3.2))
    s.append(rrect(428, 606, 64, 22, 6, fill="white", sw=3.2))
    s.append(rrect(144, 654, 312, 54, 14, fill="white", sw=3.2))
    for bx in (184, 244, 304, 364, 418):
        s.append(oval(bx, 681, 10, 10, fill="white", sw=2.4))
    return s


def draw_68_ups_battery_backup_tower():
    s = page_frame("corners")
    # Floor baseline
    s.append(line(56, 706, 544, 706, sw=3.4))
    # Tall floor-standing Uninterruptible Power Supply (UPS) tower (3/4 front-side showcase)
    # Main front face
    s.append(rrect(112, 114, 258, 584, 18, fill="white", sw=4.4))
    # Right side depth panel showing rear surge-protected outlet bank!
    s.append(poly([(370, 126), (488, 168), (488, 658), (370, 694)], fill="white", sw=4.2))
    # Top illuminated LCD battery-load diagnostic display on front face
    s.append(rrect(142, 148, 198, 144, 12, fill="white", sw=3.6))
    s.append(rrect(158, 164, 166, 112, 8, fill="white", sw=2.6))
    # Battery gauge & lightning bolt icon inside LCD
    s.append(rrect(174, 184, 68, 42, 6, fill="white", sw=2.6))
    s.append(rect(242, 196, 10, 18, fill="white", sw=2.4))
    for bx in (184, 202, 220):
        s.append(rect(bx, 194, 12, 22, fill="white", sw=2.0))
    # Lightning bolt power symbol
    s.append(poly([(288, 178), (268, 214), (288, 214), (274, 256), (312, 206), (292, 206)], fill="white", sw=2.6))
    # Load percentage bar at bottom of LCD
    s.append(rrect(174, 246, 134, 16, 5, fill="white", sw=2.2))
    # Control buttons below LCD (Power, Mute, Menu)
    s.append(oval(241, 336, 22, 22, fill="white", sw=3.2))
    s.append(rrect(156, 322, 46, 28, 8, fill="white", sw=2.6))
    s.append(rrect(280, 322, 46, 28, 8, fill="white", sw=2.6))
    # Lower horizontal cooling grille louvers across battery compartment
    s.append(rrect(142, 392, 198, 266, 12, fill="white", sw=3.0))
    for ly in range(418, 646, 26):
        s.append(rrect(162, ly, 158, 10, 4, fill="white", sw=2.2))
    # Side-panel vertical column of 4 surge-protected AC power outlets!
    for oy in (224, 328, 432, 536):
        s.append(poly([(392, oy), (466, oy + 14), (466, oy + 80), (392, oy + 66)], fill="white", sw=3.0))
        s.append(rect(412, oy + 20, 8, 18, fill="white", sw=2.0))
        s.append(rect(438, oy + 24, 8, 18, fill="white", sw=2.0))
        s.append(oval(428, oy + 54, 7, 7, fill="white", sw=2.0))
    return s


def draw_69_satellite_broadband_dish_kit():
    s = page_frame("arch")
    # Orbital signal rings & small satellite arc at top-right!
    for r in (44, 82, 120):
        open_arc_curve(s, 456, 146, r, r, 105, 190, steps=10, sw=2.6)
    s.append(rrect(442, 126, 34, 34, 6, fill="white", sw=3.0))
    s.append(rect(396, 134, 44, 18, fill="white", sw=2.4))
    s.append(rect(478, 134, 44, 18, fill="white", sw=2.4))
    # Sleek modern flat-panel phased-array satellite broadband dish angled skyward!
    # Tilted flat rectangular antenna face
    s.append(poly([(84, 246), (344, 142), (396, 356), (136, 460)], fill="white", sw=4.4))
    s.append(poly([(108, 258), (332, 168), (376, 344), (152, 434)], fill="white", sw=2.8))
    # Subtle geometric phased-array grid inside flat dish
    s.append(line(220, 213, 264, 389, sw=2.0))
    s.append(line(130, 346, 354, 256, sw=2.0))
    # Motorized articulated mast & 4-legged low-profile roof/ground tripod mount
    s.append(poly([(236, 418), (272, 404), (278, 578), (242, 578)], fill="white", sw=3.8))
    s.append(poly([(242, 566), (278, 566), (382, 658), (346, 672)], fill="white", sw=3.8))
    s.append(poly([(242, 566), (278, 566), (138, 672), (102, 658)], fill="white", sw=3.8))
    s.append(oval(260, 574, 24, 16, fill="white", sw=3.2))
    # Companion indoor vertical Wi-Fi modem router box connected by cable on bottom-right!
    s.append(ribbon([(274, 594), (356, 636), (404, 608)], width=10, fill="white", sw=2.8))
    s.append(rrect(404, 456, 118, 216, 18, fill="white", sw=4.2))
    s.append(rrect(422, 476, 82, 142, 10, fill="white", sw=2.8))
    # Orbit diagram emblem on indoor router front
    s.append(oval(463, 547, 26, 26, fill="white", sw=2.4))
    s.append(rot_oval(463, 547, 36, 12, -32, fill="white", sw=2.2))
    s.append(oval(463, 642, 8, 8, fill="white", sw=2.2))
    return s


def draw_70_smart_home_iot_hub_array():
    s = page_frame("medallion")
    # Central circular Smart-Home IoT Bridge Hub connected radially to 6 smart sensors!
    angles = [0, 60, 120, 180, 240, 300]
    for ang in angles:
        rad = math.radians(ang)
        sx = 300 + math.cos(rad) * 188
        sy = 400 + math.sin(rad) * 204
        # Wireless link spoke line
        s.append(line(300 + math.cos(rad) * 84, 400 + math.sin(rad) * 84,
                      300 + math.cos(rad) * 144, 400 + math.sin(rad) * 154, sw=2.6))
        # Outer sensor pod enclosure
        s.append(rrect(sx - 44, sy - 44, 88, 88, 22, fill="white", sw=3.6))
        if ang == 0:  # Smart wall plug
            s.append(oval(sx, sy, 24, 24, fill="white", sw=2.4))
            s.append(rect(sx - 10, sy - 8, 5, 12, fill="white", sw=2.0))
            s.append(rect(sx + 5, sy - 8, 5, 12, fill="white", sw=2.0))
        elif ang == 60:  # Smart security camera pod
            s.append(oval(sx, sy, 26, 26, fill="white", sw=2.6))
            s.append(oval(sx, sy, 12, 12, fill="white", sw=2.2))
        elif ang == 120:  # Temperature thermostat dial
            s.append(oval(sx, sy, 26, 26, fill="white", sw=2.4))
            s.append(line(sx, sy, sx + 14, sy - 14, sw=2.4))
        elif ang == 180:  # Smart light bulb sensor
            s.append(oval(sx, sy - 6, 18, 18, fill="white", sw=2.4))
            s.append(rrect(sx - 10, sy + 12, 20, 14, 4, fill="white", sw=2.2))
        elif ang == 240:  # Door/window contact sensor
            s.append(rrect(sx - 24, sy - 24, 22, 48, 6, fill="white", sw=2.4))
            s.append(rrect(sx + 6, sy - 18, 18, 36, 5, fill="white", sw=2.4))
        else:  # Motion / radar sensor dome
            s.append(oval(sx, sy, 24, 24, fill="white", sw=2.4))
            s.append(line(sx - 22, sy, sx + 22, sy, sw=2.0))
            s.append(line(sx, sy - 22, sx, sy + 22, sw=2.0))
    # Central multi-protocol Smart Home Hub disc
    s.append(oval(300, 400, 92, 92, fill="white", sw=4.4))
    s.append(oval(300, 400, 72, 72, fill="white", sw=3.0))
    # Stylized smart-house icon inside central hub
    s.append(poly([(300, 354), (344, 392), (332, 392), (332, 434), (268, 434), (268, 392), (256, 392)], fill="white", sw=3.0))
    s.append(rrect(288, 404, 24, 30, 5, fill="white", sw=2.4))
    return s


# ===========================================================================
# 71–75: PRINTERS, SCANNERS & 3D MAKERS (PART 1)
# ===========================================================================

def draw_71_corexy_3d_filament_printer():
    s = page_frame("double")
    # Side-mounted filament spool holder & coiled filament reel at top-right!
    s.append(oval(474, 174, 58, 58, fill="white", sw=3.8))
    s.append(oval(474, 174, 38, 38, fill="white", sw=2.6))
    s.append(oval(474, 174, 16, 16, fill="white", sw=2.6))
    # Filament strand curving smoothly into printhead extruder
    s.extend(open_curve([(424, 146), (342, 114), (292, 186)], sw=2.8))
    # Open aluminum-extrusion CoreXY cube gantry frame
    s.append(rrect(86, 152, 366, 514, 14, fill="white", sw=4.4))
    s.append(rrect(114, 180, 310, 378, 8, fill="white", sw=3.2))
    # Horizontal X-axis linear gantry rail + dual guide rods
    s.append(rect(114, 232, 310, 26, fill="white", sw=3.2))
    # Direct-drive 3D printhead extruder carriage + cooling duct & brass nozzle!
    s.append(rrect(248, 206, 86, 108, 10, fill="white", sw=3.8))
    fan_wheel(s, 291, 256, 26, blades=6, hub_r=8, sw=2.0)
    s.append(poly([(278, 314), (304, 314), (296, 342), (286, 342)], fill="white", sw=3.0))
    # Half-printed geometric low-poly vase taking shape directly beneath nozzle!
    s.append(poly([
        (238, 496), (222, 424), (254, 346), (328, 346), (360, 424), (344, 496),
    ], fill="white", sw=3.4))
    for ly in (372, 398, 424, 450, 474):
        s.append(line(240, ly, 342, ly, sw=2.0))
    # Perspective heated magnetic grid build plate on Z-axis bed risers
    s.append(poly([(136, 494), (402, 494), (424, 536), (114, 536)], fill="white", sw=3.8))
    for gx in range(158, 392, 44):
        s.append(line(gx, 496, gx - 10, 534, sw=1.8))
    # Lower electronics base housing with touchscreen UI & rotary encoder knob
    s.append(rrect(86, 558, 366, 108, 14, fill="white", sw=4.2))
    s.append(rrect(118, 578, 198, 68, 8, fill="white", sw=3.0))
    s.append(rrect(134, 592, 74, 40, 5, fill="white", sw=2.2))
    s.append(rrect(220, 592, 82, 16, 4, fill="white", sw=2.0))
    s.append(rrect(220, 616, 62, 16, 4, fill="white", sw=2.0))
    s.append(oval(386, 612, 26, 26, fill="white", sw=3.2))
    s.append(oval(386, 612, 12, 12, fill="white", sw=2.2))
    # Rubber leveling feet
    s.append(rrect(112, 666, 52, 22, 6, fill="white", sw=3.2))
    s.append(rrect(374, 666, 52, 22, 6, fill="white", sw=3.2))
    return s


def draw_72_resin_sla_3d_printer():
    s = page_frame("arch")
    # Desktop SLA Resin 3D Printer with tall translucent UV protective hood!
    # Tall UV acrylic hood enclosure
    s.append(rrect(134, 114, 332, 396, 24, fill="white", sw=4.4))
    s.append(rrect(152, 134, 296, 356, 14, fill="white", sw=2.8))
    # Top hood handle bar
    s.append(rrect(246, 94, 108, 24, 8, fill="white", sw=3.4))
    # Precision vertical Z-axis linear rail & threaded leadscrew inside hood
    s.append(rect(286, 152, 28, 326, fill="white", sw=3.0))
    for ty in range(166, 460, 18):
        s.append(line(290, ty, 310, ty + 6, sw=1.8))
    # Cantilevered Z-carriage arm holding inverted perforated build platform!
    s.append(rrect(254, 212, 92, 44, 8, fill="white", sw=3.4))
    s.append(poly([(198, 282), (402, 282), (384, 312), (216, 312)], fill="white", sw=3.6))
    s.append(rect(284, 256, 32, 26, fill="white", sw=3.0))
    # Inverted detailed miniature rocket / chess rook hanging from build plate with supports!
    s.append(poly([(264, 312), (336, 312), (324, 392), (300, 424), (276, 392)], fill="white", sw=3.0))
    for sx in (246, 272, 328, 354):
        s.append(line(sx, 312, sx + (300 - sx) * 0.25, 392, sw=2.0))
    # Anodized aluminum resin vat tray with clamping thumbscrews
    s.append(poly([(176, 434), (424, 434), (438, 488), (162, 488)], fill="white", sw=3.8))
    s.append(line(184, 456, 416, 456, sw=2.4))
    s.append(oval(184, 424, 11, 11, fill="white", sw=2.6))
    s.append(oval(416, 424, 11, 11, fill="white", sw=2.6))
    # Solid tapered printer base housing with slanted front touchscreen panel
    s.append(poly([(124, 510), (476, 510), (496, 686), (104, 686)], fill="white", sw=4.4))
    s.append(rrect(198, 548, 204, 98, 12, fill="white", sw=3.4))
    s.append(rrect(214, 564, 108, 66, 6, fill="white", sw=2.4))
    s.append(rrect(334, 564, 52, 28, 6, fill="white", sw=2.2))
    s.append(rrect(334, 602, 52, 28, 6, fill="white", sw=2.2))
    # Side USB stick plugged into right flank of base
    s.append(rrect(488, 594, 44, 24, 5, fill="white", sw=3.0))
    return s


def draw_73_desktop_laser_cutter_engraver():
    s = page_frame("double")
    # Enclosed desktop smart craft laser cutter & engraver with clear open top lid!
    # Hinged clear acrylic top lid propped open in perspective
    s.append(poly([(106, 124), (494, 124), (532, 276), (68, 276)], fill="white", sw=4.0))
    s.append(poly([(128, 144), (472, 144), (504, 258), (96, 258)], fill="white", sw=2.6))
    # Twin pneumatic lid lift struts
    s.append(line(122, 276, 152, 168, sw=3.0))
    s.append(line(478, 276, 448, 168, sw=3.0))
    # Main sleek desktop laser cutter bed chassis
    s.append(poly([(68, 276), (532, 276), (546, 544), (54, 544)], fill="white", sw=4.4))
    s.append(rrect(54, 544, 492, 92, 14, fill="white", sw=4.4))
    # Interior honeycomb cutting bed showing wooden gear workpiece being engraved!
    s.append(poly([(98, 298), (502, 298), (514, 518), (86, 518)], fill="white", sw=3.2))
    # Intricate carved wooden gear workpiece lying on cutting bed
    s.append(oval(292, 424, 68, 54, fill="white", sw=3.2))
    s.append(oval(292, 424, 28, 22, fill="white", sw=2.6))
    for ang in range(0, 360, 45):
        rad = math.radians(ang)
        s.append(oval(292 + math.cos(rad) * 68, 424 + math.sin(rad) * 54, 11, 9, fill="white", sw=2.4))
    # Moving horizontal X-axis laser gantry bar & optical laser carriage head
    s.append(rect(88, 344, 424, 34, fill="white", sw=3.6))
    s.append(rrect(256, 326, 72, 74, 10, fill="white", sw=3.8))
    s.append(poly([(282, 400), (302, 400), (296, 420), (288, 420)], fill="white", sw=2.8))
    # Crisp spark / engraving star flash at laser focal point
    for ang in range(0, 360, 60):
        rad = math.radians(ang)
        s.append(line(292 + math.cos(rad) * 8, 424 + math.sin(rad) * 8,
                      292 + math.cos(rad) * 20, 424 + math.sin(rad) * 20, sw=2.0))
    # Front panel glowing Start button, emergency stop button & pass-through slot
    s.append(rrect(128, 574, 244, 32, 8, fill="white", sw=2.8))
    s.append(oval(446, 590, 22, 22, fill="white", sw=3.2))
    s.append(oval(446, 590, 11, 11, fill="white", sw=2.4))
    s.append(oval(502, 590, 14, 14, fill="white", sw=2.8))
    # Exhaust ventilation hose curving neatly behind right side
    s.append(rrect(182, 654, 236, 46, 12, fill="white", sw=3.0))
    for vx in range(204, 404, 24):
        s.append(line(vx, 662, vx, 692, sw=2.2))
    return s


def draw_74_all_in_one_photo_printer():
    s = page_frame("clean")
    # Rear upright paper feed tray with crisp stack of blank photo sheets!
    s.append(poly([(168, 124), (432, 124), (446, 266), (154, 266)], fill="white", sw=3.8))
    s.append(poly([(188, 144), (412, 144), (420, 266), (180, 266)], fill="white", sw=2.8))
    # Main sculpted multifunction home-office printer chassis
    s.append(rrect(76, 260, 448, 256, 26, fill="white", sw=4.4))
    # Flatbed scanner top lid seam & handle lip
    s.append(line(78, 314, 522, 314, sw=3.4))
    s.append(rrect(256, 294, 88, 14, 6, fill="white", sw=2.4))
    # Tilted front color touchscreen control panel on upper-right
    s.append(rrect(368, 336, 128, 76, 10, fill="white", sw=3.2))
    s.append(rrect(382, 348, 68, 52, 6, fill="white", sw=2.4))
    for by in (356, 378):
        s.append(oval(472, by, 7, 7, fill="white", sw=2.2))
    # Four CMYK ink-tank level sight windows on front-left!
    s.append(rrect(104, 342, 118, 86, 10, fill="white", sw=3.0))
    for i, fill_h in enumerate((56, 44, 62, 50)):
        ix = 118 + i * 24
        s.append(rrect(ix, 354, 16, 62, 4, fill="white", sw=2.2))
        s.append(line(ix + 2, 416 - fill_h, ix + 14, 416 - fill_h, sw=2.2))
    # Front output slot & freshly printed mountain landscape photo sliding out!
    s.append(rrect(152, 448, 296, 36, 8, fill="white", sw=3.2))
    # Sliding printed sheet curving forward onto output catch tray
    s.append(poly([(176, 466), (424, 466), (452, 676), (148, 676)], fill="white", sw=4.0))
    s.append(poly([(196, 488), (404, 488), (426, 646), (174, 646)], fill="white", sw=2.8))
    # Mountain sunrise photograph printed on the page!
    s.append(poly([(186, 636), (254, 542), (312, 598), (358, 526), (416, 636)], fill="white", sw=2.6))
    s.append(oval(236, 524, 18, 18, fill="white", sw=2.4))
    # Output tray extension rails peeking below printed page
    s.append(line(112, 694, 488, 694, sw=3.4))
    return s


def draw_75_wide_format_architect_plotter():
    s = page_frame("corners")
    # Wide-format roll-feed CAD architectural blueprint plotter on wheeled studio stand!
    # Floor horizon
    s.append(line(56, 718, 544, 718, sw=3.2))
    # Sturdy A-frame tubular stand legs & locking casters
    s.append(rect(106, 326, 26, 364, fill="white", sw=3.8))
    s.append(rect(468, 326, 26, 364, fill="white", sw=3.8))
    s.append(rect(132, 626, 336, 22, fill="white", sw=3.4))
    s.append(oval(119, 696, 20, 20, fill="white", sw=3.4))
    s.append(oval(481, 696, 20, 20, fill="white", sw=3.4))
    # Hanging fabric blueprint catch-basket slung cleanly between stand legs
    s.append(poly([(134, 444), (466, 444), (446, 616), (154, 616)], fill="white", sw=3.4))
    # Wide overhead plotter printhead bridge chassis
    s.append(rrect(68, 134, 464, 198, 20, fill="white", sw=4.4))
    # Clear top viewing window revealing moving ink carriage & rail
    s.append(rrect(112, 162, 324, 96, 12, fill="white", sw=3.2))
    s.append(line(114, 206, 434, 206, sw=2.8))
    s.append(rrect(224, 180, 74, 56, 8, fill="white", sw=3.2))
    # Right-hand vertical plotter touchscreen & status strip
    s.append(rrect(452, 166, 62, 134, 10, fill="white", sw=3.0))
    s.append(rrect(462, 182, 42, 64, 6, fill="white", sw=2.2))
    s.append(oval(483, 272, 10, 10, fill="white", sw=2.2))
    # Unrolling wide architectural CAD blueprint sheet draping down into catch-basket!
    s.append(poly([(146, 294), (424, 294), (438, 568), (162, 568)], fill="white", sw=3.8))
    # Architectural building elevation drawing on the blueprint!
    s.append(rect(182, 324, 228, 214, fill="white", sw=2.4))
    s.append(poly([(204, 412), (296, 344), (388, 412), (388, 522), (204, 522)], fill="white", sw=2.8))
    for wx in (226, 274, 322):
        s.append(rect(wx, 434, 34, 42, fill="white", sw=2.2))
    s.append(rect(274, 488, 44, 34, fill="white", sw=2.2))
    # Curled bottom scroll lip of blueprint sheet
    s.append(rrect(158, 558, 284, 26, 12, fill="white", sw=3.4))
    return s


PART_2A_ITEMS = [
    # 6. Audio, Microphones & Streaming Gear (51–60)
    ("Studio Condenser Microphone on Boom Arm", "Audio, Microphones & Streaming Gear", draw_51_studio_condenser_mic_boom),
    ("Open-Back Studio Monitor Headphones", "Audio, Microphones & Streaming Gear", draw_52_studio_monitor_headphones),
    ("USB Audio Interface & Preamp Box", "Audio, Microphones & Streaming Gear", draw_53_usb_audio_interface),
    ("Dual-Speaker Bookshelf Studio Monitors", "Audio, Microphones & Streaming Gear", draw_54_bookshelf_studio_monitors),
    ("4K Ring-Light Streaming Webcam Rig", "Audio, Microphones & Streaming Gear", draw_55_ring_light_streaming_webcam),
    ("Broadcast Audio Mixer & Fader Deck", "Audio, Microphones & Streaming Gear", draw_56_broadcast_audio_mixer),
    ("Wireless Gaming Headset & Base Dock", "Audio, Microphones & Streaming Gear", draw_57_wireless_gaming_headset_dock),
    ("Desktop Soundbar & Under-Desk Subwoofer", "Audio, Microphones & Streaming Gear", draw_58_desktop_soundbar_and_subwoofer),
    ("Acoustic Studio Wall Panel & Pop Booth", "Audio, Microphones & Streaming Gear", draw_59_acoustic_vocal_booth_panels),
    ("Portable Digital Field Audio Recorder", "Audio, Microphones & Streaming Gear", draw_60_portable_field_audio_recorder),
    # 7. Networking, Servers & Cloud Hardware (61–70)
    ("Multi-Antenna Wi-Fi 7 Gaming Router", "Networking, Servers & Cloud Hardware", draw_61_wifi7_gaming_router),
    ("Mesh Wi-Fi Pod Trio Setup", "Networking, Servers & Cloud Hardware", draw_62_mesh_wifi_pod_trio),
    ("4-Bay Desktop NAS Storage Vault", "Networking, Servers & Cloud Hardware", draw_63_four_bay_nas_vault),
    ("24-Port Managed Ethernet Switch", "Networking, Servers & Cloud Hardware", draw_64_managed_ethernet_switch),
    ("Data Center 42U Server Rack Cabinet", "Networking, Servers & Cloud Hardware", draw_65_data_center_server_rack),
    ("Fiber-Optic Patch Panel & Transceivers", "Networking, Servers & Cloud Hardware", draw_66_fiber_optic_transceivers),
    ("Hardware Firewall & VPN Security Box", "Networking, Servers & Cloud Hardware", draw_67_hardware_firewall_appliance),
    ("Uninterruptible Power Supply (UPS) Tower", "Networking, Servers & Cloud Hardware", draw_68_ups_battery_backup_tower),
    ("Satellite Broadband Dish & Modem Kit", "Networking, Servers & Cloud Hardware", draw_69_satellite_broadband_dish_kit),
    ("Smart-Home IoT Hub & Sensor Array", "Networking, Servers & Cloud Hardware", draw_70_smart_home_iot_hub_array),
    # 8. Printers, Scanners & 3D Makers (71–75)
    ("CoreXY 3D Filament Printer", "Printers, Scanners & 3D Makers", draw_71_corexy_3d_filament_printer),
    ("Resin SLA 3D Printer with UV Hood", "Printers, Scanners & 3D Makers", draw_72_resin_sla_3d_printer),
    ("Desktop Laser Cutter & Engraver", "Printers, Scanners & 3D Makers", draw_73_desktop_laser_cutter_engraver),
    ("All-in-One Inkjet Photo Printer", "Printers, Scanners & 3D Makers", draw_74_all_in_one_photo_printer),
    ("Wide-Format Architect Plotter Printer", "Printers, Scanners & 3D Makers", draw_75_wide_format_architect_plotter),
]
