import math

# https://adventofcode.com/2026/day/8

with open(f'../input/day08-input', 'r') as file:
    lines = [line.strip() for line in file.readlines()]

seed = lines[0].split()[1]
pstart = int(lines[1].split()[-1])
plen = int(lines[2].split()[-1])
# print(seed, pstart, plen)
# seed = 'abcde'
# pstart = 60
# plen = 8

# Original part 1 code
# pwd = seed
# i = 0
# while len(pwd) < pstart + plen:
#     i += 1
#     ext = pwd[i-1:i-1+i]
#     pwd = pwd + ext[::-1]
# print("Day 8, part 1:", pwd[pstart-1:pstart-1+plen])

# Part 1 and 2 combined
# Length of string increases by triangular number
# At each step N, N characters from index N in the original are copied to the end, reversed.
# Therefore the final character in the new string, will be the same as the one at
# position N and the one _before_ the end of the string is the same as pos N+1 etc.
# Then keep reducing until we reach an index within the original seed.
slen = len(seed)
for i, offset in enumerate([0, 100000000000000]):
    pwd = ''
    for pwd_index in range(offset + pstart, offset + pstart + plen):
        pi = pwd_index
        while pi > slen:
            req = pi - slen # Minimum number of chars we need to generate
            # Find the smallest number of steps such that the sum of 1..N is
            # at least req. ie the inverse of n(n+1)/2
            steps = math.ceil(math.sqrt((2 * req) + 0.25) - 0.5)
            sum_steps = int(steps * (steps+1) // 2)
            new_pi = steps + sum_steps + slen - pi
            pi = new_pi
        pwd += seed[pi-1]

    print("Day 8, part {}:".format(i+1), pwd)
