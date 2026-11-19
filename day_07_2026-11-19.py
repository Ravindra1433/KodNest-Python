# === Day 07 (2026-11-19) - Shallow Copy ===

# --- shallowcpy.py ---
import copy
original = [[1,2],[3,4]]
s_copy = copy.copy(original)
original[1][0]=300
print(original)
print(s_copy)
