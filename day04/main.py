TEST_FILE = "test.txt"
INPUT_FILE = "input.txt"
MISSING = "?"


def find_pattern(instruction):
    for k in range(1, len(instruction) + 1):
        pattern = [MISSING] * k
        valid = True

        for i, color in enumerate(instruction):
            if color == MISSING:
                continue

            idx = i % k
            if pattern[idx] == MISSING:
                pattern[idx] = color
            elif pattern[idx] != color:
                valid = False
                break

        if valid:
            return ''.join(pattern)

    return instruction


def solve(input_file):
    instructions = []
    with open(input_file, "r") as f:
        for line in f:
            instructions.append(line.strip())

    answer1 = sum(map(lambda pattern: len(pattern), [find_pattern(instruction) for instruction in instructions]))
    answer2 = len(find_pattern("".join(instructions)))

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
