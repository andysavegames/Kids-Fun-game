#!/usr/bin/env python3
"""
Medium Bundle 15: World Cultures & Global Traditions — PART 1 (Drawings 1–50 of 100)
Combines Part 1A (1–25) and Part 1B (26–50) into PART_1_ITEMS.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle15_part1a import PART_1A_ITEMS
from bundle15_part1b import PART_1B_ITEMS

PART_1_ITEMS = PART_1A_ITEMS + PART_1B_ITEMS
assert len(PART_1_ITEMS) == 50, f"Expected 50 items, got {len(PART_1_ITEMS)}"
