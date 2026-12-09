#!/usr/bin/env python3
"""
Bundle 20 (Hard: Detailed Vehicles & Trains — Engineering Edition)
Part 1 of 2 (50 Truly Unique Bespoke Drawings: 01–50).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bundle20_part1a import PART_1A_ITEMS
from bundle20_part1b import PART_1B_ITEMS

PART_1_ITEMS = PART_1A_ITEMS + PART_1B_ITEMS
