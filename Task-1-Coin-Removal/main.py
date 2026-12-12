"""
EED461 - Task 1: Coin Removal
Required technique: Greedy

Move:
Remove any heads-up coin, then flip its ORIGINAL immediate neighbors
(if they are still on the table). Removing a coin does not close the gap.

The greedy algorithm constructs a valid removal order in O(n) time.
"""

import sys
from itertools import product
from functools import lru_cache


def removeCoins(n, coins):
    """
    Returns (possible, flips)
      possible : True if the whole row can be cleared
      flips    : removal order (0-based indices of the ORIGINAL positions)
    """
    if n == 0:
        return (True, [])
    if coins[:n].count('H') % 2 == 0:
        return (False, [])

    order, stack, got = [], [], 0
    for i in range(n):
        need = 1 if coins[i] == 'T' else 0
        stack.append(i)

        if i == n - 1:
            break

        if need == got:
            # i is removed before i+1: flush the current chain
            while stack:
                order.append(stack.pop())
            got = 1  # i+1 gets flipped by i
        else:
            # i+1 is removed before i
            got = 0

    while stack:
        order.append(stack.pop())

    return (True, order)


def simulate(n, coins, order):
    """Apply the removal order and check that every move is legal."""
    state = list(coins[:n])
    removed = [False] * n

    for i in order:
        if i < 0 or i >= n or removed[i] or state[i] != 'H':
            return False

        removed[i] = True

        for j in (i - 1, i + 1):
            if 0 <= j < n and not removed[j]:
                state[j] = 'T' if state[j] == 'H' else 'H'

    return all(removed)


def brute_force_possible(n, coins):
    """Exhaustive search over all states (intended only for small n)."""

    @lru_cache(maxsize=None)
    def solve(state, removed_mask):
        if removed_mask == (1 << n) - 1:
            return True

        for i in range(n):
            if removed_mask >> i & 1 or state[i] != 'H':
                continue

            new_state = list(state)

            for j in (i - 1, i + 1):
                if 0 <= j < n and not (removed_mask >> j & 1):
                    new_state[j] = 'T' if new_state[j] == 'H' else 'H'

            if solve(tuple(new_state), removed_mask | (1 << i)):
                return True

        return False

    return solve(tuple(coins[:n]), 0)


def run_tests(max_n=8):
    """Compare Greedy with Brute Force for every H/T sequence up to max_n."""
    for n in range(1, max_n + 1):
        for combo in product('HT', repeat=n):
            coins = list(combo)
            possible, order = removeCoins(n, coins)
            expected = brute_force_possible(n, coins)

            assert possible == expected, f"Mismatch on {''.join(coins)}"

            if possible:
                assert simulate(n, coins, order), (
                    f"Invalid sequence on {''.join(coins)}: {order}"
                )

    print(f"All exhaustive tests passed for n = 1..{max_n}")


if __name__ == "__main__":
    run_tests()

    # Demo: one solvable row (odd heads) and one impossible row (even heads)
    for demo in ("HHTHT", "THHTHH"):
        coins = list(demo)
        possible, order = removeCoins(len(coins), coins)
        print("Coins   :", demo)
        print("Possible:", possible)
        print("Order   :", order)
        print()

    # Interactive use (skipped when stdin is not a terminal)
    s = "" if not sys.stdin.isatty() else input("\nEnter coins (e.g. HHTHT), or press Enter to quit: ").strip().upper()
    if s:
        if any(c not in "HT" for c in s):
            print("Invalid input: use only H and T.")
        else:
            possible, order = removeCoins(len(s), list(s))
            print("Possible:", possible)
            if possible:
                print("Order   :", order)
