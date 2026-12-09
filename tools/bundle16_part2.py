#!/usr/bin/env python3
"""
Hard Bundle 16: Intricate Mandalas 2 — Master Collection
PART 2 (Drawings 51–100 of 100): combines Part 2A (51–75) + Part 2B (76–100).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle16_part2a import PART_2A_ITEMS
from bundle16_part2b import PART_2B_ITEMS

PART_2_ITEMS = PART_2A_ITEMS + PART_2B_ITEMS
