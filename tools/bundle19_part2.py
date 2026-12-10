#!/usr/bin/env python3
"""
Medium Bundle 19: Classic Vehicles & Vintage Rides — Part 2 (Drawings 51-100)
Combines Part 2A (51-75) and Part 2B (76-100) into 50 genuinely unique Medium drawings.
"""

from bundle19_part2a import PART_2A_ITEMS
from bundle19_part2b import PART_2B_ITEMS

PART_2_ITEMS = PART_2A_ITEMS + PART_2B_ITEMS
assert len(PART_2_ITEMS) == 50, f"Expected 50 items in Bundle 19 Part 2, got {len(PART_2_ITEMS)}"
