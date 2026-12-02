from collections import Counter


TEST_FILE = "test.txt"
INPUT_FILE = "input.txt"
WAYPOINTS = ['r', 'o', 'y', 'g', 'b', 'v']
BEST_WAYPOINTS_ORDER = ['r', 'v', 'b', 'g', 'y', 'o']
TOTAL_COMMANDS = len(WAYPOINTS)


def solve(input_file):
    with open(input_file) as f:
        command = f.read().strip()

    total_commands = Counter(command)
    sequences = (
        [(c, 0) for c in command],
        [(c, total_commands[c] - 1) for c in BEST_WAYPOINTS_ORDER if c in total_commands],
    )

    answers = []
    for sequence in sequences:
        current_idx, traveled = 0, 0
        for instruction, extra_laps in sequence:
            instruction_idx = WAYPOINTS.index(instruction)
            traveled += ((instruction_idx - current_idx - 1) % TOTAL_COMMANDS + 1) + (extra_laps * TOTAL_COMMANDS)
            current_idx = instruction_idx
        answers.append(traveled)

    return answers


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
