# Dec 01 2025 - part 2
import time
from collections import defaultdict
import heapq

start_time = time.perf_counter()

file = open('2026/01-2/input.txt', 'r')


ids = defaultdict(int)
for num in file.read().split('\n'):
    ids[num]+=1

result = 1
for value in dict(heapq.nsmallest(3, ids.items(), key=lambda x: x[1])).keys():
    result *= int(value)
print(result)

end_time = time.perf_counter()
print(f"Took {end_time - start_time:.4f} seconds")