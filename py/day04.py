import sys

# https://adventofcode.com/2026/day/4

def is_match(src, tgt):
    slen = len(src)
    fixed_colours = {i: c for i, c in enumerate(src) if c != '?'}
    for i, clr in enumerate(tgt):
        if clr == '?':
            continue

        pos = i % slen
        if pos in fixed_colours and fixed_colours[pos] != clr:
            return False
        fixed_colours[pos] = clr

    return True

with open(f'../input/day04-input', 'r') as file:
    lines = [line.strip() for line in file.readlines()]

colours = ['r', 'o', 'y', 'g', 'b', 'v']

def get_barcodes(lines: list[str]):
    result = 0
    for line in lines:
        # 0 or 1 non '?' character
        chars = [c for c in set(line) if c != '?']
        if len(chars) <= 1:
            result += 1
            continue

        minch = len(chars) # pattern has to be at least as long as the number of distinct letters
        matched = False
        for i in range(minch,len(line)):
            if is_match(line[:i], line):
                matched = True
                result += i
                break
        if not matched: # couldn't find a sub-pattern, so match the full length
            result += len(line)

    return result

print("Day 04, part 1:", get_barcodes(lines))
print("Day 04, part 2:", get_barcodes([''.join(lines)]))
