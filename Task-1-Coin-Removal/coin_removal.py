"""
EED461 - Task 1: Coin Removal
Required technique: Greedy

Input:
1. n: number of coins
2. coins: a sequence of n characters, H (Heads) or T (Tails)

Rule:
Remove a Heads coin, then flip its original immediate neighbors
if they are still on the table. Removing a coin does not close a gap.
"""


def remove_coins(n: int, coins: str):
    """Return (possible, removal_order), using 0-based original indices."""
    coins = coins.upper()

    if n <= 0:
        raise ValueError("The number of coins must be positive.")
    if len(coins) != n:
        raise ValueError(f"You entered {len(coins)} coin symbols, but n = {n}.")
    if any(side not in "HT" for side in coins):
        raise ValueError("Use only H (Heads) and T (Tails).")

    is_head = [side == "H" for side in coins]
    alive = [True] * n
    removal_order = []

    while True:
        # Greedy choice: remove the leftmost remaining Heads coin.
        current = next(
            (i for i in range(n) if alive[i] and is_head[i]),
            None
        )

        if current is None:
            break

        alive[current] = False
        removal_order.append(current)

        # Flip only the coin's original immediate neighbors.
        for neighbor in (current - 1, current + 1):
            if 0 <= neighbor < n and alive[neighbor]:
                is_head[neighbor] = not is_head[neighbor]

    return len(removal_order) == n, removal_order


def main():
    print("EED461 - Task 1: Coin Removal")
    print("H = Heads, T = Tails")

    try:
        n = int(input("Enter the number of coins: ").strip())
        coins = input(f"Enter the {n} coins (for example THHTHH): ").strip()

        possible, order = remove_coins(n, coins)

        if possible:
            print("\nIt IS possible to remove all coins.")
            print("Removal order (0-based indices):")
            print(" -> ".join(map(str, order)))
        else:
            print("\nIt is NOT possible to remove all coins.")
            print(f"Coins removed before getting stuck: {len(order)}")
            if order:
                print("Partial removal order (0-based indices):")
                print(" -> ".join(map(str, order)))

    except ValueError as error:
        print(f"Invalid input: {error}")


if __name__ == "__main__":
    main()
