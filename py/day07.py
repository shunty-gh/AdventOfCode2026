from collections import deque

# https://adventofcode.com/2026/day/7

with open(f'../input/day07-input', 'r') as file:
    lines = [line.strip() for line in file.readlines()]

def solve_location(loc: str, all: dict[str, list[str]], solved: dict[str, tuple[int,int]]) -> tuple[int,int]:
    if loc in solved and solved[loc] is not None:
        return solved[loc]

    lines = all[loc]
    if len(lines) > 0:
        line = lines[0]
    parts = line.split()
    if 'between' in line:
        l1 = parts[3]
        l2 = parts[5]
        x1,y1 = solve_location(l1, all, solved)
        x2,y2 = solve_location(l2, all, solved)
        solved[loc] = ((x1+x2)//2, (y1+y2)//2)
        return solved[loc]
    elif 'from' in line:
        from_loc = parts[4]
        from_x,from_y = solve_location(from_loc, all, solved)
        fx,fy = [int(p) for p in parts[2].split(',')]
        solved[loc] = (fx+from_x, fy+from_y)
        return solved[loc]

    return (0,0)

points = dict()
locations: dict[str, tuple[int,int]] = dict()
unresolved: dict[str, list[str]] = dict()
froms = []
for line in lines:
    parts = line.split()
    loc = parts[0]
    if 'is at' in line:
        pX,pY = [int(p) for p in parts[3].split(',')]
        locations[loc] = (pX,pY)
        points[(pX,pY)] = loc

    else:
        if loc not in unresolved:
            unresolved[loc] = []
        unresolved[loc].append(line)

        if 'from' in line:
            # dx,dy = [int(p) for p in parts[2].split(',')]
            # if parts[4] not in unresolved:
            #     unresolved[parts[4]] = []
            # unresolved[parts[4]].append(parts[4] + ' is ' + str(-dx) + ',' + str(-dy) + ' from ' + parts[0])
            if parts[4] not in locations:
                locations[parts[4]] = None

        else: # between
            if parts[3] not in locations:
                locations[parts[3]] = None
            if parts[5] not in locations:
                locations[parts[5]] = None

    if loc not in locations:
        locations[loc] = None


parts1 = solve_location("SHOVEL", unresolved, locations)
print("Day 7, part 1: {},{}".format(parts1[0], parts1[1]))
