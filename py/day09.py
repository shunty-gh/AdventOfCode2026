
# https://adventofcode.com/2026/day/9

traces = ['|','-','F','7','L','J']
trace_base_time = [2,3,5,7,11,13]
above_trace = ['|','F','7']
right_trace = ['-','7','J']
below_trace = ['|','L','J']
left_trace = ['-','F','L']

def board_print_time(board: list[str]) -> int:
    result = 0
    for y,row in enumerate(board):
        for x,trace in enumerate(row):
            result += trace_print_time(trace, x, y)
    return result

def trace_print_time(trace: str, x: int, y: int) -> int:
    base_time = trace_base_time[traces.index(trace)] if trace in traces else 0
    if base_time == 0 and trace not in ['.','#']:
        raise ValueError(f"Unknown trace: {trace}")

    # Position factor
    # The position factor starts at 1;
    # it goes up by 1 for each tile *between* this tile and
    # the top edge of the board, and it goes up by 1000 for
    # each tile between this tile and the left edge of the
    # board.
    pf = 1 + (x * 1000) + y

    return base_time * pf if base_time > 0 else 0

# with open(f'../input/day09-test2', 'r') as file:
with open(f'../input/day09-input', 'r') as file:
    lines = [line.strip() for line in file.readlines()]
# print(lines)

# test_board = ['F-7','|#|','L-J']
# test_time = board_print_time(test_board)
# assert test_time == 50104, f"Expected 50104 but got {test_time}"

board = lines[:]
is_repaired = True
while is_repaired:
    is_repaired = False
    repaired = []
    for y,row in enumerate(board):
        repaired_row = []
        for x,trace in enumerate(row):
            new_trace = trace
            if trace == '.':
                valid_conn = set()
                conns = [None, None, None, None]
                for i,(dx,dy) in enumerate([(0,-1),(1,0),(0,1),(-1,0)]):
                    nx, ny = x + dx, y + dy
                    if 0 <= ny < len(board) and 0 <= nx < len(row) and board[ny][nx] != '#':
                        conns[i] = board[ny][nx]

                for i,conn in enumerate(conns):
                    if conn is None:
                        continue
                    if conn == '.':
                        valid_conn.add(i)
                    elif i == 0 and conn in above_trace:  # up
                        valid_conn.add(i)
                    elif i == 1 and conn in right_trace: # right
                        valid_conn.add(i)
                    elif i == 2 and conn in below_trace: # down
                        valid_conn.add(i)
                    elif i == 3 and conn in left_trace: # left
                        valid_conn.add(i)
                    else:
                        conns[i] = None

                if len(valid_conn) == 2:
                    if 0 in valid_conn and 1 in valid_conn:
                        new_trace = 'L'
                    elif 0 in valid_conn and 2 in valid_conn:
                        new_trace = '|'
                    elif 0 in valid_conn and 3 in valid_conn:
                        new_trace = 'J'
                    elif 1 in valid_conn and 2 in valid_conn:
                        new_trace = 'F'
                    elif 1 in valid_conn and 3 in valid_conn:
                        new_trace = '-'
                    elif 2 in valid_conn and 3 in valid_conn:
                        new_trace = '7'
                    is_repaired = True
                else:
                    possibilities = set(traces[:])
                    can_fit = []
                    if conns[0] is not None and conns[0] != '.': # up is defined
                        # this trace must be in the below_trace set
                        possibilities &= set(below_trace)
                    if conns[1] is not None and conns[1] != '.': # right is defined
                        # this trace must be in the left_trace set
                        possibilities &= set(left_trace)
                    if conns[2] is not None and conns[2] != '.': # down is defined
                        # this trace must be in the above_trace set
                        possibilities &= set(above_trace)
                    if conns[3] is not None and conns[3] != '.': # left is defined
                        # this trace must be in the right_trace set
                        possibilities &= set(right_trace)

                    if len(possibilities) == 1:
                        is_repaired = True
                        new_trace = possibilities.pop()

            repaired_row.append(new_trace)
        repaired.append(''.join(repaired_row))
    board = repaired[:]

# print(repaired)
part1 = board_print_time(repaired)
print("Day 9, part 1:", part1)
