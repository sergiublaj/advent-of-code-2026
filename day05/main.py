TEST_FILE = "test.txt"
INPUT_FILE = "input.txt"


def press(total, c):
    if c.isdigit():
        return total * 10 + int(c)
    if c.startswith('*'):
        return total * int(c[1:])
    if c.startswith('/'):
        return total // int(c[1:])
    if '->' in c:
        return int(str(total).replace(c[0], c[3]))
    if c == 'oct':
        return int(format(total, "o"))
    if c == 'bksp':
        return total // 10
    return total


def reachable(commands, presses=float("inf"), limit=float("inf")):
    current = {0}
    seen = {0}

    while current and presses > 0:
        results = set()

        for total in current:
            for command in commands:
                result = press(total, command)
                if result <= limit:
                    results.add(result)

        current = results - seen
        seen |= current
        presses -= 1

    return seen


def solve(input_file):
    with open(input_file, "r") as f:
        commands = f.readline().split()
    commands = [c.strip("[]") for c in commands]

    answer1 = sum(reachable(commands, presses=3))
    answer2 = sum(reachable(commands, limit=9999))

    return answer1, answer2


def main():
    print("--- Test ---")
    answer1, answer2 = solve(TEST_FILE)
    print(f"Answer #1: {answer1}")
    print(f"Answer #2: {answer2}")

    print()

    print("--- Real ---")
    answer1, answer2 = solve(INPUT_FILE)
    print(f"Answer #1: {answer1}")
    print(f"Answer #2: {answer2}")


if __name__ == "__main__":
	main()
