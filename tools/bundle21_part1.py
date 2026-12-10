#!/usr/bin/env python3
"""Combines Part 1A (1–25) and Part 1B (26–50) for Normal Bundle 21: Cute Computers & Tech Buddies."""

from bundle21_part1a import PART_1A_ITEMS
from bundle21_part1b import PART_1B_ITEMS

PART_1_ITEMS = PART_1A_ITEMS + PART_1B_ITEMS
assert len(PART_1_ITEMS) == 50, f"Expected 50 items, got {len(PART_1_ITEMS)}"
