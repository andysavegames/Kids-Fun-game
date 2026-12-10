#!/usr/bin/env python3
"""Medium Bundle 17: Rainforest Life & Jungle Canopy — Part 1 (Drawings 1-50)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle17_part1a import PART_1A_ITEMS
from bundle17_part1b import PART_1B_ITEMS

PART_1_ITEMS = PART_1A_ITEMS + PART_1B_ITEMS
assert len(PART_1_ITEMS) == 50, f"Expected 50 items in Part 1, got {len(PART_1_ITEMS)}"
