# Task 2: Domino Tiling

## Problem Overview
Given an $n \times n$ chessboard ($2 \le n \le 8$) with two missing squares of different colors, determine whether the remaining squares can be completely covered using $2 \times 1$ dominoes without overlaps, and output a valid placement if one exists.

## Approach (Brute Force / Backtracking)
- Track occupied or missing squares using an $n \times n$ `visited` grid.
- Find the first empty cell in row-major order.
- Try placing a domino **horizontally** (`(r, c)` and `(r, c+1)`) or **vertically** (`(r, c)` and `(r+1, c)`) when valid.
- Recursively continue until no empty cells remain; backtrack (`pop` and unmark) if a branch leads to a dead end.

## Complexity
- **Time Complexity:** $O(2^{\frac{n^2 - 2}{2}})$ in the worst case due to exhaustive backtracking over valid placements (suitable for $n \le 8$).
- **Space Complexity:** $O(n^2)$ for the visited grid, recursion stack, and placed domino list.

## File Structure
- `domino_tiling.py` — Implementation of the Brute Force / Backtracking solver and sample test cases.
