import time
from functools import lru_cache

def breakAllSquares(n: int) -> list[tuple[int, int]]:
    if n <= 0:
        return []

    toothpicks, tp_to_id = [], {}
    for r in range(n + 1):
        for c in range(n):
            tp_to_id[(2 * r, 2 * c + 1)] = len(toothpicks)
            toothpicks.append((2 * r, 2 * c + 1))
    for r in range(n):
        for c in range(n + 1):
            tp_to_id[(2 * r + 1, 2 * c)] = len(toothpicks)
            toothpicks.append((2 * r + 1, 2 * c))

    square_boundaries = []
    tp_breaks = [0] * len(toothpicks)

    for size in range(1, n + 1):
        for r in range(n - size + 1):
            for c in range(n - size + 1):
                sq_id = len(square_boundaries)
                boundary = []
                for k in range(size):
                    edges = [
                        (2 * r, 2 * (c + k) + 1),
                        (2 * (r + size), 2 * (c + k) + 1),
                        (2 * (r + k) + 1, 2 * c),
                        (2 * (r + k) + 1, 2 * (c + size)),
                    ]
                    for edge in edges:
                        tid = tp_to_id[edge]
                        boundary.append(tid)
                        tp_breaks[tid] |= (1 << sq_id)
                square_boundaries.append(boundary)

    all_squares_mask = (1 << len(square_boundaries)) - 1
    choice = {}

    @lru_cache(maxsize=None)
    def dp(rem_mask: int) -> int:
        if rem_mask == 0:
            return 0
        lsb = rem_mask & -rem_mask
        sq_id = lsb.bit_length() - 1
        best_cost, best_tp = float('inf'), -1
        for tid in square_boundaries[sq_id]:
            cost = 1 + dp(rem_mask & ~tp_breaks[tid])
            if cost < best_cost:
                best_cost, best_tp = cost, tid
        choice[rem_mask] = best_tp
        return best_cost

    dp(all_squares_mask)

    removed, mask = [], all_squares_mask
    while mask:
        tid = choice[mask]
        removed.append(toothpicks[tid])
        mask &= ~tp_breaks[tid]
    return removed


def verify_all_broken(n: int, removed: list[tuple[int, int]]) -> int:
    """Returns count of remaining intact squares (should be 0)."""
    rem_set = set(removed)
    intact = 0
    for size in range(1, n + 1):
        for r in range(n - size + 1):
            for c in range(n - size + 1):
                edges = []
                for k in range(size):
                    edges.extend([
                        (2 * r, 2 * (c + k) + 1),
                        (2 * (r + size), 2 * (c + k) + 1),
                        (2 * (r + k) + 1, 2 * c),
                        (2 * (r + k) + 1, 2 * (c + size)),
                    ])
                if not any(e in rem_set for e in edges):
                    intact += 1
    return intact


if __name__ == "__main__":
    test_cases = [1, 2, 3]
    for idx, n in enumerate(test_cases, 1):
        total_sq = n * (n + 1) * (2 * n + 1) // 6
        start = time.perf_counter()
        result = breakAllSquares(n)
        elapsed_ms = (time.perf_counter() - start) * 1000
        intact = verify_all_broken(n, result)

        print(f"=== Test Case {idx}: n = {n} ===")
        print(f"Total Squares (1x1..{n}x{n}): {total_sq}")
        print(f"Minimum Toothpicks Removed : {len(result)}")
        print(f"Removed Coordinates        : {result}")
        print(f"Remaining Intact Squares   : {intact} ({'PASS' if intact == 0 else 'FAIL'})")
        print(f"Execution Time             : {elapsed_ms:.3f} ms\n")
