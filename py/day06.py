import math

# https://adventofcode.com/2026/day/6

with open(f'../input/day06-input', 'r') as file:
    lines = [line.strip() for line in file.readlines()]

def first_row(corner_index: int, neighbour_index: int, lights: dict[int, list[int]], corners: list[tuple[int,int]], placed):
    row = []
    # Add one of the corners and then either of the corner neighbours
    row.append(corners[corner_index])
    row.append(lights[corners[corner_index]][neighbour_index])
    placed[corners[corner_index]] = (0,0)
    placed[lights[corners[corner_index]][neighbour_index]] = (1,0)
    # Add rest of first row
    for x in range(2, int(edgelen)):
        prev = row[x-1]
        neighbours = [n for n in lights[prev] if n not in placed and len(lights[n]) <= 3]
        row.append(neighbours[0])
        placed[neighbours[0]] = (x,0)
    return row

lights: dict[int, list[int]] = dict()
for line in lines:
    ll,rest = line.split('-')
    l1 = int(ll)
    if l1 not in lights:
        lights[l1] = []
    for l2 in [int(r) for r in rest.split(',')]:
        lights[l1].append(l2)
        if l2 not in lights:
            lights[l2] = []
        lights[l2].append(l1)

edgelen = math.sqrt(len(lights))
mid = int(edgelen//2)
# Corners of the grid will have exactly 2 connections and, obviously, there should be 4 of them
corners = [l for l in lights if len(lights[l]) == 2]
assert len(corners) == 4, "There should be exactly 4 corners"
#print(corners)

# Part 2 targets: (47,30), (29,59), (56,35)
# Diffs: 1->2 = (-18,29); 1->3 = (9,5)
t1,t2,t3 = (47,30), (29,59), (56,35)
d1_2 = (t2[0]-t1[0], t2[1]-t1[1])
d1_3 = (t3[0]-t1[0], t3[1]-t1[1])
# print(d1_2, d1_3)

# Build the grid for each possible orientation.
# This just involves creating the *first* row in each possible rotation and direction
# and then build the other rows based on that first row
# We probably should use coordinate rotation instead, but this involves less thinking
for ci in range(4):
    for ni in range(2):
        grid = []
        placed = dict()
        row = first_row(ci, ni, lights, corners, placed)
        grid.append(row)

        # Next rows
        for y in range(1, int(edgelen)):
            row = []
            for x in range(int(edgelen)):
                above = grid[y-1][x]
                if x == 0:
                    # First in row should be an edge - ie only 3 neigbours
                    neighbours = [n for n in lights[above] if n not in placed and len(lights[n]) <= 3]
                    row.append(neighbours[0])
                    placed[neighbours[0]] = (x,y)
                else:
                    prev = row[x-1]
                    neighbours = [n for n in lights[prev] if n not in placed and n in lights[above]]
                    row.append(neighbours[0])
                    placed[neighbours[0]] = (x,y)
            grid.append(row)

        # print(grid)
        if ci == 0 and ni == 0:
            print("Day 6, part 1:", grid[mid][mid])
        # print(placed[1], placed[2], placed[3], placed[2026])
        # Part 2 - find locations of Ids 1,2,3 and see if their offset match the desired offsets
        if placed[2][0] - placed[1][0] == d1_2[0] \
           and placed[2][1] - placed[1][1] == d1_2[1] \
           and placed[3][0] - placed[1][0] == d1_3[0] \
           and placed[3][1] - placed[1][1] == d1_3[1]:
            # Shift the points to match the instructions
            dx,dy = t1[0] - placed[1][0], t1[1] - placed[1][1]
            part2 = (placed[2026][0] + dx, placed[2026][1] + dy)
            print("Day 6, part 2: {},{}".format(part2[0], part2[1]))
            break
