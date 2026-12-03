# Dec 03 2025 - part 2
import time

start_time = time.perf_counter()

file = open('2026/03-1/input.txt', 'r')

map = file.read().split('\n')

rows = len(map)
cols = len(map[0])

cells = set()
for r in range(rows):
    for c in range(cols):
        if map[r][c] == '#':
            cells.add((r, c))

count = 0
for r in range(rows):
    for c in range(cols):
        if (r, c) in cells:
            for d1 in range(rows - r - 1):
                for d2 in range(1, cols - c):
                    pos2 = (r + d1, c + d2)
                    pos3 = (pos2[0] + d2, pos2[1] - d1)
                    pos4 = (pos3[0] - d1, pos3[1] - d2)

                    if (pos2 in cells and pos3 in cells and pos4 in cells):
                        count += 1

print(count)

end_time = time.perf_counter()
print(f"Took {end_time - start_time:.4f} seconds")