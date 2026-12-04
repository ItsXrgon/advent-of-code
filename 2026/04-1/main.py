# Dec 04 2025 - part 1
import time

start_time = time.perf_counter()

file = open('2026/04-1/input.txt', 'r')

barcodes = file.read().split('\n')

def find_cost(barcode):
    known = [(i, c) for i, c in enumerate(barcode) if c != '?']
    
    for n in range(1, len(barcode) + 1):
        instructions = {}

        for i, c in known:
            pos = i % n

            if pos in instructions and instructions[pos] != c:
                break

            instructions[pos] = c
        else:
            return n

cost = 0
for barcode in barcodes:
    barcode_cost = find_cost(barcode)

    cost += barcode_cost

print(cost)

end_time = time.perf_counter()
print(f"Took {end_time - start_time:.4f} seconds")