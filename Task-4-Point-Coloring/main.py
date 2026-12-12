
from collections import defaultdict, deque


def calculateBalance(points, directions):
    """
    Calculate outdegree - indegree for every vertex.

    True  = X -> Y (Black)
    False = Y -> X (White)
    """

    balance = defaultdict(int)

    for i, (x, y) in enumerate(points):

        X = ("X", x)
        Y = ("Y", y)

        if directions[i]:
            balance[X] += 1
            balance[Y] -= 1
        else:
            balance[Y] += 1
            balance[X] -= 1

    return balance


def findImprovingPath(points, directions, balance):
    """
    Find a directed path from a positive-balance vertex
    to a negative-balance vertex.

    The path must produce a strict improvement.
    """

    graph = defaultdict(list)

    # Build the current directed graph
    for i, (x, y) in enumerate(points):

        X = ("X", x)
        Y = ("Y", y)

        if directions[i]:
            graph[X].append((Y, i))
        else:
            graph[Y].append((X, i))

    # Search from every positive-balance vertex
    for start, start_balance in balance.items():

        if start_balance <= 0:
            continue

        queue = deque([start])

        visited = {start}

        parent = {start: None}

        target = None

        while queue:

            current = queue.popleft()

            # Find a negative-balance vertex
            # that guarantees improvement
            if (
                current != start
                and balance[current] < 0
                and start_balance - balance[current] > 2
            ):
                target = current
                break

            for neighbor, edge_id in graph[current]:

                if neighbor not in visited:

                    visited.add(neighbor)

                    parent[neighbor] = (current, edge_id)

                    queue.append(neighbor)

        if target is not None:

            # Reconstruct the path
            path_edges = []

            current = target

            while current != start:

                previous, edge_id = parent[current]

                path_edges.append(edge_id)

                current = previous

            path_edges.reverse()

            return path_edges

    return []


def colorPoints(n: int, points: list) -> list:
    """
    Point Coloring using Iterative Improvement.

    Repeatedly reverse directed paths to balance
    every horizontal and vertical line.
    """

    if n != len(points):
        raise ValueError("Number of points does not match n.")

    if len(set(points)) != n:
        raise ValueError("All points must be distinct.")

    if n == 0:
        return []

    # Step 1: Initial coloring
    # Initially, every edge points from X to Y.
    # Therefore, every point starts as Black.

    directions = [True] * n

    iterations = 0

    # Step 2: Iteratively improve the coloring
    while True:

        balance = calculateBalance(points, directions)

        # Check whether all vertices are balanced
        if all(abs(value) <= 1 for value in balance.values()):
            break

        # Step 3: Find an improving directed path
        path = findImprovingPath(
            points,
            directions,
            balance
        )

        if not path:
            raise RuntimeError(
                "No improving path found. "
                "Unable to continue optimization."
            )

        # Step 4: Reverse all edges on the path
        for edge_id in path:

            directions[edge_id] = not directions[edge_id]

        iterations += 1

    # Step 5: Convert directions into colors
    colors = []

    for direction in directions:

        if direction:
            colors.append("B")
        else:
            colors.append("W")

    print(f"\nImprovement iterations: {iterations}")

    return colors


def validateColoring(points, colors):
    """
    Check the horizontal and vertical balance conditions.
    """

    horizontal = defaultdict(lambda: {"B": 0, "W": 0})
    vertical = defaultdict(lambda: {"B": 0, "W": 0})

    for (x, y), color in zip(points, colors):

        horizontal[y][color] += 1
        vertical[x][color] += 1

    valid = True

    print("\nHorizontal Lines:")
    print("-" * 45)

    for y, counts in sorted(horizontal.items()):

        difference = abs(counts["B"] - counts["W"])

        status = "PASS" if difference <= 1 else "FAIL"

        print(
            f"Y={y}: Black={counts['B']}, "
            f"White={counts['W']} -> {status}"
        )

        if difference > 1:
            valid = False

    print("\nVertical Lines:")
    print("-" * 45)

    for x, counts in sorted(vertical.items()):

        difference = abs(counts["B"] - counts["W"])

        status = "PASS" if difference <= 1 else "FAIL"

        print(
            f"X={x}: Black={counts['B']}, "
            f"White={counts['W']} -> {status}"
        )

        if difference > 1:
            valid = False

    return valid


def main():

    print("=" * 50)
    print("             TASK 4 - POINT COLORING")
    print("             ITERATIVE IMPROVEMENT")
    print("=" * 50)

    try:

        n = int(input("\nEnter number of points: "))

        if n < 0:
            print("Number of points cannot be negative.")
            return

        points = []

        # Read points from the user
        for i in range(n):

            print(f"\nPoint P{i + 1}")

            x = int(input("Enter X: "))
            y = int(input("Enter Y: "))

            points.append((x, y))

        # Apply Iterative Improvement
        colors = colorPoints(n, points)

        # Display coloring results
        print("\n" + "=" * 50)
        print("                COLORING RESULTS")
        print("=" * 50)

        for i, ((x, y), color) in enumerate(
            zip(points, colors)
        ):

            color_name = "Black" if color == "B" else "White"

            print(
                f"P{i + 1} = ({x}, {y}) -> {color_name}"
            )

        # Validate the final solution
        print("\n" + "=" * 50)
        print("                  VALIDATION")
        print("=" * 50)

        if validateColoring(points, colors):

            print("\nSUCCESS!")
            print("All horizontal and vertical lines are balanced.")

        else:

            print("\nERROR!")
            print("Invalid coloring.")

    except ValueError as error:

        print(f"\nInput Error: {error}")

    except RuntimeError as error:

        print(f"\nAlgorithm Error: {error}")


if __name__ == "__main__":
    main()
