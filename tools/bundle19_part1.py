#!/usr/bin/env python3
"""
Medium Bundle 19: Classic Vehicles & Vintage Rides — Part 1 (Drawings 1-50)
Combines Part 1A (1-25) and Part 1B (26-50) into 50 genuinely unique Medium drawings.
"""

from bundle19_part1a import PART_1A_ITEMS
from bundle19_part1b import PART_1B_ITEMS

PART_1_ITEMS = PART_1A_ITEMS + PART_1B_ITEMS
assert len(PART_1_ITEMS) == 50, f"Expected 50 items in Bundle 19 Part 1, got {len(PART_1_ITEMS)}"
