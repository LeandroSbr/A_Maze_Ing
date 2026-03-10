# This script does not check for errors or malformed files.
# It only validates that neighbooring cells sharing a wall have
#  both the correct encoding.
# Usage: python3 output_validator.py output_maze.txt

g = []
for line in open("Data/Result.txt", "r"):
    if line.strip() == "":
        break
    g.append([int(c, 16) for c in line.strip(" \t\n\r")])

try:
    for r in range(len(g)):
        for c in range(len(g[0])):
            v = g[r][c]
            if not all(
                [
                    (r < 1 or v & 1 == (g[r - 1][c] >> 2) & 1),
                    (c >= len(g[0]) - 1 or (v >> 1) & 1 == (g[r][c + 1] >> 3) & 1),
                    (r >= len(g) - 1 or (v >> 2) & 1 == g[r + 1][c] & 1),
                    (c < 1 or (v >> 3) & 1 == (g[r][c - 1] >> 1) & 1),
                ]
            ):
                print(f"Wrong encoding for ({c},{r})")
                raise Exception("Wrong encoding")
    print("Output is valid")
except Exception as e:
    pass
