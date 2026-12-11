
def ok_to_proceed(acc: int, parts: list[str]) -> bool:
    if len(parts) == 5:
        return True
    else:
        op = parts[7]
        val = int(parts[8])
        if op == ">":
            return acc > val
        elif op == "<":
            return acc < val
        else:
            print("Unknown operator", op)
            return False

def run_program(init: int, instructions: list[str]):
    acc = init
    for i,s in enumerate(instructions):
        parts = s.split()
        if not ok_to_proceed(acc, parts):
            continue
        if parts[2] == "acc":  # acc + num
            acc += int(parts[4])
        elif parts[4] == "acc":  # num - acc
            acc = int(parts[2]) - acc
        else:
            print("Unknown instruction in line", i)

    return acc

###

with open(f'../input/day11-input', 'r') as file:
    lines = [line.strip() for line in file.readlines()]

print("Day 11, part 1:", run_program(2026, lines))
