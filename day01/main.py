from math import prod


TEST_FILE = "test.txt"
INPUT_FILE = "input.txt"


def solve(input_file):
    ids = dict()
    with open(input_file, "r") as f:
        for line in f:
            id = int(line.strip())
            ids[id] = ids.get(id, 0) + 1

    sorted_ids = [ id[0] for id in sorted(ids.items(), key=lambda item: item[1]) ]

    return prod(sorted_ids[-3:]), prod(sorted_ids[:3])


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
