"""
Bundle 23 Part 2 — Drawings 51–100 (Hard Level: Computer Architecture & Circuit Engineering)
Combines Part 2A (51–75) and Part 2B (76–100) into PART_2_ITEMS (50 items).
"""
from bundle23_part2a import PART_2A_ITEMS
from bundle23_part2b import PART_2B_ITEMS

PART_2_ITEMS = PART_2A_ITEMS + PART_2B_ITEMS
assert len(PART_2_ITEMS) == 50, f"Expected 50 items in Part 2, got {len(PART_2_ITEMS)}"
