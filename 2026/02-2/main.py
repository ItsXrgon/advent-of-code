# Dec 02 2025 - part 2
from collections import defaultdict
from functools import cache
import time

start_time = time.perf_counter()

file = open('2026/02-2/input.txt', 'r')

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

letters = defaultdict(int)
for letter in file.read().split('\n')[0]:
    letters[letter] += 1

present_letters = list(letters.keys())

result = 0
current = 'r'
while len(present_letters) != 0:
    distances = [find_distance(current, letter) for letter in present_letters]
    max_index = distances.index(max(distances))

    target = present_letters[max_index]
    present_letters.remove(target)

    result += find_distance(current, target)
    result += (letters[target] - 1) * 6

    current = target

print(result)

end_time = time.perf_counter()
print(f"Took {end_time - start_time:.4f} seconds")