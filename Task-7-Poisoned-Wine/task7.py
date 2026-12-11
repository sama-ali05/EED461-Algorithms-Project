
BARRELS = 1000


# ==================================================
# 1. DIVIDE AND CONQUER
# ==================================================

def designWineTests(testers: int):

    # Select the suitable base
    if testers >= 10:
        base = 2
    elif testers >= 7:
        base = 3
    else:
        return False, {}, {}

    if base ** testers < BARRELS:
        return False, {}, {}

    # Divide and Conquer
    def divideAndConquer(barrels, index, prefix):

        # Base Case
        if len(barrels) == 1:
            code = prefix + (0,) * (testers - index)
            return {code: barrels[0]}

        if index == testers:
            return {}

        # Divide
        group_size, remainder = divmod(len(barrels), base)

        combined = {}
        start = 0

        for branch in range(base):

            size = group_size + (1 if branch < remainder else 0)

            if size == 0:
                continue

            subgroup = barrels[start:start + size]
            start += size

            # Conquer
            result = divideAndConquer(
                subgroup,
                index + 1,
                prefix + (branch,)
            )

            # Combine
            combined.update(result)

        return combined

    decoder = divideAndConquer(
        list(range(1, BARRELS + 1)),
        0,
        ()
    )

    if len(decoder) != BARRELS:
        return False, {}, {}

    # Build Testing Schedule
    schedule = {}

    for i in range(testers):
        schedule[i + 1] = {
            "day_0": [],
            "day_4": []
        }

    for code, barrel in decoder.items():

        for i, result in enumerate(code):

            if result == 1:
                schedule[i + 1]["day_0"].append(barrel)

            elif result == 2:
                schedule[i + 1]["day_4"].append(barrel)

    return True, schedule, decoder


# ==================================================
# 2. DISPLAY FUNCTIONS
# ==================================================

def printLine(char="=", width=58):
    print(char * width)


def displaySchedule(schedule, testers, base):

    width = 58

    print("\n")
    printLine("=", width)
    print("              WINE TESTING SCHEDULE")
    printLine("=", width)

    print(f"  Total Barrels : {BARRELS}")
    print(f"  Testers       : {testers}")
    print(f"  Testing Base  : {base}")
    print(f"  Status        : VALID")

    printLine("-", width)

    # Table Header
    print(
        f"{'TESTER':<18}"
        f"{'DAY 0':>13}"
        f"{'DAY 4':>13}"
    )

    printLine("-", width)

    # Table Rows
    for tester, plan in schedule.items():

        day0_count = len(plan["day_0"])
        day4_count = len(plan["day_4"])

        print(
            f"{'Tester ' + str(tester):<18}"
            f"{day0_count:>13}"
            f"{day4_count:>13}"
        )

    printLine("-", width)

    print("Schedule generated successfully!")

    printLine("=", width)


# ==================================================
# 3. DECODER
# ==================================================

def identifyBarrel(results, decoder):

    code = tuple(results)

    return decoder.get(code)


# ==================================================
# 4. MAIN PROGRAM
# ==================================================

def main():

    print("\n")
    printLine()
    print("              POISONED WINE PROBLEM")
    printLine()

    # Display total barrels at the beginning
    print(f"\n  TOTAL NUMBER OF BARRELS: {BARRELS}")

    printLine("-")

    # Input number of testers
    while True:

        try:
            testers = int(input("\nEnter number of testers: "))

            if testers <= 0:
                print("Please enter a positive number.")
                continue

            break

        except ValueError:
            print("INVALID INPUT: Enter an integer.")

    # Generate testing plan
    possible, schedule, decoder = designWineTests(testers)

    print("\n")
    printLine()

    print("1. POSSIBLE:", possible)

    if not possible:

        print("\nSTATUS: INVALID")
        print("Not enough testers.")
        print("At least 7 testers are required.")

        print("\nSchedule: {}")
        print("Decoder: {}")

        printLine()
        return

    # Select base
    base = 2 if testers >= 10 else 3

    print("\nSTATUS: VALID")
    print("Testing Base:", base)

    # Display schedule
    print("\n2. TESTING SCHEDULE")

    displaySchedule(schedule, testers, base)

    # Decoder information
    print("\n3. DECODER")

    printLine()

    print("  Total Decoder Entries:", len(decoder))
    print("  Each code identifies one barrel.")

    printLine()

    # Explain result values
    print("\n              ENTER TEST RESULTS")

    printLine()

    if base == 2:

        print("\nBase 2:")
        print("0 = Alive")
        print("1 = Died after 30 days")

    else:

        print("\nBase 3:")
        print("0 = Alive")
        print("1 = Died after 30 days (Day 0)")
        print("2 = Died after 34 days (Day 4)")

    print("\nEnter one result for each tester.")
    print("Separate results with commas or spaces.")

    # Input and validate results
    while True:

        raw = input("\nResults: ")

        try:
            results = [
                int(x) for x in raw.replace(",", " ").split()
            ]

        except ValueError:
            print("INVALID INPUT: Results must be numbers.")
            continue

        if len(results) != testers:
            print(f"Please enter exactly {testers} results.")
            continue

        if any(x < 0 or x >= base for x in results):
            print(f"Allowed values are from 0 to {base - 1}.")
            continue

        break

    # Decode results
    poisoned_barrel = identifyBarrel(results, decoder)

    print("\n")
    printLine()
    print("                 FINAL ANSWER")
    printLine()

    if poisoned_barrel is not None:

        print(f"\n  Poisoned Barrel: {poisoned_barrel}")
        print("\n  Identification: SUCCESS")

    else:

        print("\n  No matching barrel found.")
        print("  Identification: FAILED")

    printLine()


# ==================================================
# 5. RUN PROGRAM
# ==================================================

if __name__ == "__main__":
    main()
