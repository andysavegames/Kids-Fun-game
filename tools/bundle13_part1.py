#!/usr/bin/env python3
"""Medium Bundle 13: World Landmarks & Architecture — Part 1 Combined (Drawings 1-50)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle13_part1a import PART_1A_ITEMS
from bundle13_part1b import PART_1B_ITEMS

PART_1_ITEMS = PART_1A_ITEMS + PART_1B_ITEMS
assert len(PART_1_ITEMS) == 50
