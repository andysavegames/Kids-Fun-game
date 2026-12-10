#!/usr/bin/env python3
"""
Medium Bundle 12: Wild Habitats & Wildlife Scenes — Part 2 of 2 (50 Unique Drawings: 51-100).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle12_part2a import PART_2A_ITEMS
from bundle12_part2b import PART_2B_ITEMS

PART_2_ITEMS = PART_2A_ITEMS + PART_2B_ITEMS

assert len(PART_2_ITEMS) == 50, f"Expected 50 items in Part 2, got {len(PART_2_ITEMS)}"
