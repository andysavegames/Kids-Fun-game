#!/usr/bin/env python3
"""Combines Part 2A (51–75) and Part 2B (76–100) for Normal Bundle 21: Cute Computers & Tech Buddies."""

from bundle21_part2a import PART_2A_ITEMS
from bundle21_part2b import PART_2B_ITEMS

PART_2_ITEMS = PART_2A_ITEMS + PART_2B_ITEMS
assert len(PART_2_ITEMS) == 50, f"Expected 50 items, got {len(PART_2_ITEMS)}"
