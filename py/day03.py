# https://adventofcode.com/2026/day/3

with open(f'../input/day03-input', 'r') as file: # expect p2 = 6
    lines = [line.strip() for line in file.readlines()]

# lines = ['#..#..#','.......','.......','#..#..#','.......','.......','#..#..#']  # P2 expect 6
# lines = ['#######','#######','#######','#######','#######','#######','#######']  # P2 expect 196

xmax = len(lines[0])
ymax = len(lines)

# Part 1
part1 = 0
for y in range(ymax):
    row = lines[y]
    for x in range(xmax-1):
        t1 = row[x]
        if t1 == '#':
            # For each subsequent tree in this row...
            for x2 in range(x+1,len(row)):
                t2 = row[x2]
                if t2 == '#':
                    dx = x2 - x
                    # ...are there matching trees in the same x positions further down the list?
                    if y+dx < len(lines) and lines[y+dx][x] == '#' and lines[y+dx][x2] == '#':
                        # It's a square
                        part1 += 1

# Part 2
# Only look for rotated squares. Ignore those in part 1, add them in at the end
part2 = 0
for y1,row in enumerate(lines):
    for x1,c in enumerate(row):
        if c == '#':
            # Start by finding the potential second corner, but not on this row
            for y2 in range(y1+1, ymax):
                for x2 in range(xmax):
                    # Make sure to ignore the 'proper' squares from part 1
                    # ie trees on the same x or y axis
                    if x1 - x2 == 0 or y1 - y2 == 0:
                        continue
                    if lines[y2][x2] == '#':
                        dx = x2 - x1
                        dy = y2 - y1
                        # Check for the other two corners of the rotated square
                        x3 = x1 - dy
                        y3 = y1 + dx
                        x4 = x2 - dy
                        y4 = y2 + dx
                        if 0 <= x3 < xmax and 0 <= y3 < ymax and 0 <= x4 < xmax and 0 <= y4 < ymax \
                          and y3 > y1 and y4 > y1:  # prevent double counting - only look for trees further down the grid
                            if lines[y3][x3] == '#' and lines[y4][x4] == '#':
                                part2 += 1

# Don't forget the to include the 'proper' squares
part2 += part1
print("Day 3, Part 1:", part1)
print("Day 3, Part 2:", part2)
