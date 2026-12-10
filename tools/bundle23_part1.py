#!/usr/bin/env python3
"""
Hard Bundle 23: Computer Architecture & Circuit Engineering — Part 1 (Drawings 1–50)
Aggregates Part 1A (1–25) and Part 1B (26–50).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle23_part1a import PART_1A_ITEMS
from bundle23_part1b import PART_1B_ITEMS

PART_1_ITEMS = PART_1A_ITEMS + PART_1B_ITEMS
assert len(PART_1_ITEMS) == 50, f"Expected 50 items, got {len(PART_1_ITEMS)}"
