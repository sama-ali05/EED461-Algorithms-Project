"""
Run the provided test cases.

Usage (from the project folder):
    python test.py
"""

from pathlib import Path
from main import removeCoins, simulate

ROOT = Path(__file__).resolve().parent
INPUT_FILE = ROOT / "test_cases" / "input.txt"
EXPECTED_FILE = ROOT / "test_cases" / "expected_output.txt"


def read_data_lines(path):
    """Return non-empty lines, ignoring comments."""
    with path.open("r", encoding="utf-8") as file:
        return [
            line.strip()
            for line in file
            if line.strip() and not line.lstrip().startswith("#")
        ]


def load_cases():
    lines = read_data_lines(INPUT_FILE)
    if len(lines) % 2:
        raise ValueError("input.txt must contain pairs of n and coin sequence.")

    cases = []
    for index in range(0, len(lines), 2):
        n = int(lines[index])
        coins = lines[index + 1].upper()

        if n < 0 or len(coins) != n:
            raise ValueError(f"Invalid test case: n={n}, coins={coins}")
        if any(char not in "HT" for char in coins):
            raise ValueError(f"Invalid coin sequence: {coins}")

        cases.append((n, coins))

    return cases


def main():
    cases = load_cases()
    expected_lines = read_data_lines(EXPECTED_FILE)
    expected = []

    for line in expected_lines:
        value = line.upper()
        if value not in ("TRUE", "FALSE"):
            raise ValueError(f"Expected TRUE or FALSE, got {line}")
        expected.append(value == "TRUE")

    if len(cases) != len(expected):
        raise ValueError("Input and expected-output files have different case counts.")

    passed = 0
    for number, ((n, coins), expected_result) in enumerate(zip(cases, expected), 1):
        possible, order = removeCoins(n, list(coins))
        correct_result = possible == expected_result
        valid_order = simulate(n, list(coins), order) if possible else order == []

        if correct_result and valid_order:
            passed += 1
            status = "PASS"
        else:
            status = "FAIL"

        print(
            f"Test {number:02}: {status} | Input={coins} | "
            f"Expected={expected_result} | Actual={possible} | Order={order}"
        )

    print(f"\nSummary: {passed}/{len(cases)} tests passed.")
    if passed != len(cases):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
