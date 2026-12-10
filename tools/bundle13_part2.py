#!/usr/bin/env python3
"""Medium Bundle 13: World Landmarks & Architecture — Part 2 Combined (Drawings 51-100)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle13_part2a import PART_2A_ITEMS
from bundle13_part2b import PART_2B_ITEMS

PART_2_ITEMS = PART_2A_ITEMS + PART_2B_ITEMS
assert len(PART_2_ITEMS) == 50
