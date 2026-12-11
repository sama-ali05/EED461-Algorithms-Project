# Task 6 - Killing Squares

## Description
Given an $n \times n$ board made of toothpicks, remove the minimum number of toothpicks so that the boundary of every square of every size ($1 \times 1$ up to $n \times n$) is broken.

The solution outputs the `(row, col)` positions of the removed toothpicks on a $(2n + 1) \times (2n + 1)$ grid:
- **Horizontal toothpicks:** `(2r, 2c + 1)`
- **Vertical toothpicks:** `(2r + 1, 2c)`

## Required Technique
Dynamic Programming (Top-Down Bitmask Memoization)

## Function
`breakAllSquares(n)`

## Approach
1. **Bitmask State:** All $S = \frac{n(n+1)(2n+1)}{6}$ squares are tracked in a bitmask `mask` (`1` = intact, `0` = broken).
2. **Base Case:** `dp[0] = 0` (no intact squares remain).
3. **Recurrence:** Pick the first intact square $s$ in `mask` and try removing each toothpick $t$ on its perimeter:
   $$\text{dp}[\text{mask}] = 1 + \min_{t \in \text{boundary}(s)} \text{dp}[\text{mask} \ \& \ \sim\text{breaks}[t]]$$
4. **Reconstruction:** Memoize solved states and backtrack via `choice[mask]` to return the removed toothpick coordinates.

## Complexity Analysis
Let $S = \frac{n(n + 1)(2n + 1)}{6} = \Theta(n^3)$ be the total number of squares of all sizes:

- **Time Complexity:** $O(S \cdot n \cdot 2^S)$ worst case
  - Up to $2^S$ bitmask states, each testing at most $4n$ boundary toothpicks of the first intact square.
  - In practice, memoization and lowest-set-bit branching visit only a small fraction of all states.
- **Space Complexity:** $O(2^S)$ worst case
  - Stores the memoization cache and `choice` table (plus $O(S)$ recursion stack depth).

## Test Cases

| Input (`n`) | Total Squares ($S$) | Min Removed | Output Coordinates | Status | Runtime |
| :---: | :---: | :---: | :--- | :---: | :---: |
| `1` | `1` | `1` | `[(0, 1)]` | PASS | `0.036 ms` |
| `2` | `5` | `3` | `[(0, 1), (0, 3), (3, 2)]` | PASS | `0.039 ms` |
| `3` | `14` | `6` | `[(0, 1), (0, 3), (2, 5), (4, 1), (2, 3), (5, 4)]` | PASS | `0.138 ms` |

## How to Run
```bash
python killing_squares.py
