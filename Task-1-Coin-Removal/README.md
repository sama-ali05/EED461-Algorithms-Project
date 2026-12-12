# EED461 - Task 1: Coin Removal

A Python implementation of the Coin Removal problem using a Greedy algorithm.

## Project structure

```text
Coin-Removal/
├── main.py
├── test.py
├── README.md
└── test_cases/
    ├── input.txt
    └── expected_output.txt
```

## Requirements

- Python 3
- No third-party packages are required.

## Run the program

From this folder, run:

```bash
python main.py
```

The program runs a small exhaustive verification against the Brute Force
solver, prints the project example, and then accepts an optional H/T input.

## Run the provided test cases

```bash
python test.py
```

`test.py` reads the cases from `test_cases/input.txt`, compares the
possible/impossible result with `test_cases/expected_output.txt`, and checks
that each returned removal order is legal using `simulate()`.

## Input format

Each test case consists of two lines:

1. The number of coins (`n`).
2. A sequence of exactly `n` characters, each either `H` or `T`.

Blank lines and lines beginning with `#` are ignored.

## Important

The removal order uses zero-based indices of the original coin positions.
Removing a coin does not shift the positions of the remaining coins.
