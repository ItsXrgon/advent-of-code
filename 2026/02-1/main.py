# Dec 02 2025 - part 1
from functools import cache
import time

start_time = time.perf_counter()

file = open('2026/02-1/input.txt', 'r')

text = 'roygbv'

@cache
def find_distance(start: str, end: str):
    if start == end:
        return 6
 
    start_idx = text.find(start)
    end_idx = text.find(end)

    if start_idx > end_idx:
        return end_idx + (6 - start_idx)

    return end_idx - start_idx

result = 0
current = 'r'
for letter in file.read().split('\n')[0]:
    result += find_distance(current, letter)
    current = letter

print(result)

end_time = time.perf_counter()
print(f"Took {end_time - start_time:.4f} seconds")