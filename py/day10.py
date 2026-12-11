import sys
from collections import deque
from queue import PriorityQueue

# https://adventofcode.com/2026/day/10
# Messy, but it works. Move on...

def state_to_str(state: list[tuple[int, int]]) -> str:
    return '_'.join(f'{x}_{y}' for x, y in state)

def calculate_heuristics(region: dict[tuple[int, int], str], robots: list[tuple[int, int]], shelters: list[tuple[int, int]]):
    # Get shortest distances to target from every point in the region
    result: dict[tuple[int, int], int] = dict()
    for i, (sx, sy) in enumerate(shelters):
        q = deque()
        q.append((sx, sy, 0))
        while len(q) > 0:
            cx, cy, steps = q.popleft()

            if (cx, cy) in result:
                if result[(cx, cy)] <= steps:
                    continue
            result[(cx, cy)] = steps

            for dx, dy in [(0,-1), (1,0), (0,1), (-1,0)]:
                nx, ny = cx + dx, cy + dy
                if (nx, ny) in region and region[(nx, ny)] != '#':
                    q.append((nx, ny, steps + 1))

    return result

def get_priority(scores: dict[tuple[int, int], int], state: list[tuple[int, int]]):
    result = 0
    for r in state:
        if scores[r] > result:
            result = scores[r]
    return result

# Ugly implementation of A*
def broadcast_mode(region: dict[tuple[int, int], str], robots: list[tuple[int, int]], shelters: list[tuple[int, int]]):
    q = PriorityQueue()
    q.put((0,robots[:]))
    statestr = state_to_str(robots)
    targetstr = state_to_str(shelters)
    cost = dict()
    cost[statestr] = 0
    best = sys.maxsize
    scores = calculate_heuristics(region, robots, shelters)
    while not q.empty():
        _,current = q.get()
        statestr = state_to_str(current)
        if statestr == targetstr:
            # print("Found", cost[targetstr])
            break

        new_cost = cost[statestr] + 1
        if new_cost >= best:
            continue
        for dx, dy in [(0,-1), (1,0), (0,1), (-1,0)]:
            nextstate = []
            canmove = False
            for cx, cy in current:
                nx, ny = cx + dx, cy + dy
                if (nx, ny) in region and region[(nx, ny)] != '#':
                    canmove = True
                    nextstate.append((nx, ny))
                else:
                    # Can't move so stay where we are
                    nextstate.append((cx, cy))

            if canmove:
                nextstatestr = state_to_str(nextstate)
                if nextstatestr not in cost or new_cost < cost[nextstatestr]:
                    cost[nextstatestr] = new_cost
                    priority = new_cost + get_priority(scores, nextstate)
                    q.put((priority, nextstate[:]))

    return cost[targetstr]

def shortest_route(region: dict[tuple[int, int], str], startX: int, startY: int, targetX: int, targetY: int):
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
    # print(results)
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

part2 = 1
for i,r in regions:
    part2 *= broadcast_mode(r, allrobots[i], allshelters[i])

print("Day 10 Part 2:", part2)
