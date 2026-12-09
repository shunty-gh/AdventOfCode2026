from collections import Counter

# https://adventofcode.com/2026/day/2

waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
with open(f'../input/day02-input', 'r') as file:
    prog = file.read().strip()

# Build simple table of distances from point to point
steps = {}
for i,wp in enumerate(waypoints):
    for j,wp2 in enumerate(waypoints):
        if i == j:
            steps[(wp, wp2)] = 6
        else:
            steps[(wp, wp2)] = (j-i) % len(waypoints)

wpcounter = Counter(prog)
part1 = 0
cur = 'r'
for next in prog:
    part1 += steps[cur, next]
    cur = next

# Starts on 'r' - so add up all the r's
part2 = wpcounter['r'] * 6
cur = 'r'
# Reverse the waypoint list so that the next in the list is the furthest from the previous one
choices = list(reversed(waypoints[1:]))
while len(choices) > 0:
    wp = choices[0]
    if (wpcounter[wp] > 0):
        part2 += steps[cur, wp]
        part2 += (wpcounter[wp] - 1) * 6
        cur = wp
    choices = choices[1:]

print("Day 2, Part 1:", part1)
print("Day 2, Part 2:", part2)
