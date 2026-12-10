#!/usr/bin/env python3
"""
Medium Bundle 22: Computer Hardware & Digital Studio — Part 2 (Drawings 51–100)
Aggregates Part 2A (51–75) and Part 2B (76–100).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle22_part2a import PART_2A_ITEMS
from bundle22_part2b import PART_2B_ITEMS

PART_2_ITEMS = PART_2A_ITEMS + PART_2B_ITEMS
assert len(PART_2_ITEMS) == 50, f"Expected 50 items, got {len(PART_2_ITEMS)}"
