import sys
from collections import deque

# https://adventofcode.com/2026/day/10

def shortest_route(region: dict[tuple[int, int], str], startX: int, startY: int, targetX: int, targetY: int):
    # Shortest possible route is the manhattan distance
    mhdistance = abs(startX - targetX) + abs(startY - targetY)
    result = sys.maxsize

    (cx, cy) = (startX, startY)
    q: deque[tuple[int, int, int]] = deque()
    q.append((cx, cy, 0))
    visited = set()
    found = False
    while len(q) > 0:
        cx, cy, steps = q.popleft()
        if (cx, cy) in visited or (cx, cy) not in region or region[(cx, cy)] == '#':
            continue

        visited.add((cx, cy))

        # Are we there yet
        if (cx, cy) == (targetX, targetY):
            found = True
            if steps < result:
                result = steps
            continue

        for dx, dy in [(0,-1), (1,0), (0,1), (-1,0)]:
            nx, ny = cx + dx, cy + dy
            if (nx, ny) in region and region[(nx, ny)] != '#':
                q.append((nx, ny, steps+1))

    return result if found else 0

def solve_region(region, robots, shelters):
    # Find the shortest valid route for each robot to each shelter
    results = []
    for ri,robot in enumerate(robots):
        curr_results = []
        for si,shelter in enumerate(shelters):
            curr_results.append(shortest_route(region, robot[0], robot[1], shelter[0], shelter[1]))
        results.append(curr_results)
    print(results)
    return sum(r for row in results for r in row)

with open(f'../input/day10-input', 'r') as file:
    lines = [line.strip() for line in file.readlines()]

ymax = len(lines)

regions = []
curr_region = dict()
regionId = 0
allrobots = dict()
allshelters = dict()
allrobots[regionId] = []
allshelters[regionId] = []
for y in range(ymax):
    if lines[y] == '':
        # New region
        regions.append((regionId, curr_region))
        curr_region = dict()
        regionId += 1
        allrobots[regionId] = []
        allshelters[regionId] = []
        continue

    row = lines[y]
    for x,c in enumerate(row):
        if c == '@':
            allrobots[regionId].append((x, y))
        elif c == 'S':
            allshelters[regionId].append((x, y))

        curr_region[(x, y)] = c

# Don't forget the last region
regions.append((regionId, curr_region))

# print(regions)
# print(allrobots)
# print(allshelters)

part1 = 1
for i,r in regions:
    part1 *= solve_region(r, allrobots[i], allshelters[i])

print("Day 10 Part 1:", part1)