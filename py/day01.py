import math
from collections import Counter

# https://adventofcode.com/2026/day/1

counter = Counter()
with open(f'../input/day01-input', 'r') as file:
    ids = [int(a) for a in [line.strip() for line in file.readlines()]]

for a in ids:
    counter[a] += 1

print("Day 1, Part 1:", math.prod([x[0] for x in counter.most_common(3)]))
#print("Day 1, Part 2:", math.prod([x[0] for x in list(reversed(counter.most_common()))[:3]]))
print("Day 1, Part 2:", math.prod([x[0] for x in counter.most_common()[:-4:-1]]))
