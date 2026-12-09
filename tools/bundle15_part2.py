#!/usr/bin/env python3
"""
Medium Bundle 15: World Cultures & Global Traditions — PART 2 (Drawings 51–100 of 100)
Combines Part 2A (51–75) and Part 2B (76–100) into PART_2_ITEMS.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle15_part2a import PART_2A_ITEMS
from bundle15_part2b import PART_2B_ITEMS

PART_2_ITEMS = PART_2A_ITEMS + PART_2B_ITEMS
assert len(PART_2_ITEMS) == 50, f"Expected 50 items, got {len(PART_2_ITEMS)}"
