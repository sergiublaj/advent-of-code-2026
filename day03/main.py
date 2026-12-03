TEST_FILE = "test.txt"
INPUT_FILE = "input.txt"
TREE = "#"


def solve(input_file):
    forest = []
    with open(input_file, "r") as f:
        lines = f.readlines()
        for line in lines:
            forest.append(list(line.strip()))

    squares, squares2 = 0, 0
    n, m = len(forest), len(forest[0])
    for i in range(n):
        for j in range(m):
            if forest[i][j] != TREE:
                continue

            length = min(n - i, m - j)
            for k in range(1, length):
                for r in range(n):
                    q2 = (i + r, j + k)
                    q3 = (i + k + r, j + k - r)
                    q4 = (i + k, j - r)

                    if not (0 <= q2[0] < n and 0 <= q2[1] < m \
                        and 0 <= q3[0] < n and 0 <= q3[1] < m \
                        and 0 <= q4[0] < n and 0 <= q4[1] < m):
                        continue

                    if forest[q2[0]][q2[1]] == forest[q3[0]][q3[1]] == forest[q4[0]][q4[1]] == TREE:
                        squares += 1 if r == 0 else 0
                        squares2 += 1

    return squares, squares2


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
