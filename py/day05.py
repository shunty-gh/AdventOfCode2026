from collections import deque

# https://adventofcode.com/2026/day/5


with open(f'../input/day05-input', 'r') as file:
    buttons = [b[1:-1] for b in [line.strip() for line in file.readlines()][0].split()]

fA = lambda c,x: c * 10 + x
fMulA = lambda c,x: c * x
fDivA = lambda c,x: c // x
fSwapA = lambda c,a,b: int(str(c).replace(str(a), str(b)))
fOct = lambda c: int(format(c, 'o'))
fBksp = lambda c: int(str(c)[:-1]) if c > 9 else 0

def apply_button(curr, btn):
    result = curr
    if len(btn) == 1:
        result = fA(result, int(btn))
    elif len(btn) == 2:
        result = fMulA(result, int(btn[1])) if btn[0] == '*' else fDivA(result, int(btn[1]))
    elif btn[0] == 'o':
        result = fOct(result)
    elif btn[0] == 'b':
        result = fBksp(result)
    elif btn[1] == '-':
        result = fSwapA(result, int(btn[0]), int(btn[3]))

    return result

combos = set()
for btn in buttons:
    c1 = apply_button(0, btn)
    combos.add(c1)

    for btn2 in buttons:
        c2 = apply_button(c1, btn2)
        combos.add(c2)

        for btn3 in buttons:
            c3 = apply_button(c2, btn3)
            combos.add(c3)

print("Day 5, Part 1:", sum(combos))

# Part 2 - BFS for all possiblities below 10000
q = deque()
q.append(0)
seen = set()
while q:
    curr = q.popleft()
    if curr in seen:
        continue
    seen.add(curr)

    for btn in buttons:
        next = apply_button(curr, btn)
        if next not in seen and next < 10000:
            q.append(next)

print("Day 5, Part 2:", sum(seen))
