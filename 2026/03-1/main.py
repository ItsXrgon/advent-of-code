# Dec 03 2025 - part 1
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
        if map[r][c] == '#':
            for rr in range(r + 1, rows):
                if (rr, c) in cells:
                    dist = rr - r
                    if (r, c + dist) in cells and (rr, c + dist) in cells:
                        count += 1

print(count)

end_time = time.perf_counter()
print(f"Took {end_time - start_time:.4f} seconds")