#!/usr/bin/env python3
"""
Medium Bundle 22: Computer Hardware & Digital Studio — Part 1 (Drawings 1–50)
Aggregates Part 1A (1–25) and Part 1B (26–50).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle22_part1a import PART_1A_ITEMS
from bundle22_part1b import PART_1B_ITEMS

PART_1_ITEMS = PART_1A_ITEMS + PART_1B_ITEMS
assert len(PART_1_ITEMS) == 50, f"Expected 50 items, got {len(PART_1_ITEMS)}"
