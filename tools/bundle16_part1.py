#!/usr/bin/env python3
"""
Hard Bundle 16: Intricate Mandalas 2 — Master Collection
PART 1 (Drawings 1–50 of 100): combines Part 1A (1–25) + Part 1B (26–50).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle16_part1a import PART_1A_ITEMS
from bundle16_part1b import PART_1B_ITEMS

PART_1_ITEMS = PART_1A_ITEMS + PART_1B_ITEMS
