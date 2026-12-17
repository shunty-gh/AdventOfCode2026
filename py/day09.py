
# https://adventofcode.com/2026/day/9

DIRS = [(0,-1),(1,0),(0,1),(-1,0)]

traces = ['|','-','F','7','L','J']
trace_base_time = [2,3,5,7,11,13]
above_trace = ['|','F','7']
right_trace = ['-','7','J']
below_trace = ['|','L','J']
left_trace = ['-','F','L']

trace_steps = dict()
trace_steps['|'] = [(0,-1),  None, (0,1),   None]
trace_steps['-'] = [  None, (1,0),  None, (-1,0)]
trace_steps['F'] = [  None, (1,0), (0,1),   None]
trace_steps['7'] = [  None,  None, (0,1), (-1,0)]
trace_steps['L'] = [(0,-1), (1,0),  None,   None]
trace_steps['J'] = [(0,-1),  None,  None, (-1,0)]

def find_first_empty_tile_on_path(start: tuple[int,int], come_from: int, board: list[str]) -> tuple[int,int]:
    """ Walk the trace path from a given starting point and stop when you reach the first empty tile ('.') """

    cx,cy = start
    dir_from = come_from
    while True:
        trace = board[cy][cx]
        if trace == '.':
            return (cx,cy)
        if trace == '#':
            raise ValueError(f"Encountered wall at position {(cx,cy)}. It shouldn't be there!")
        # Otherwwise, move on
        # 'come_from == 0' => we reached here from above, ie we came down from above :-)
        steps = trace_steps[trace]
        dir_to,(dx,dy) = [(i,s) for i,s in enumerate(steps) if i != dir_from and s is not None][0]
        # dir_from is the opposite of dir_to
        dir_from = (dir_to + 2) % 4
        nx,ny = cx + dx, cy + dy
        cx,cy = nx,ny
        if (cx,cy) == start:
            raise ValueError(f"Trace leads back to start at position {(cx,cy)}. Infinite loop detected!")

def get_free_tiles(neighbours: list[tuple[int,int,tuple[int,int],str]|None]) -> list[tuple[int,int,tuple[int,int],str]]:
    return [n for n in neighbours if n is not None and n[3] == '.']

def get_open_traces(neighbours: list[tuple[int,int,tuple[int,int],str]|None]) -> list[tuple[int,int,tuple[int,int],str]]:
    result = []
    for i,n in enumerate(neighbours):
        if n is None:
            continue
        _,_,_,c = n
        if (i == 0 and c in above_trace) \
        or (i == 1 and c in right_trace) \
        or (i == 2 and c in below_trace) \
        or (i == 3 and c in left_trace):
            result.append(n)
    return result

def determine_trace(x: int, y: int, board:list[str], part2: bool) -> str:
    result = '.' # '.' if we can't be specific

    neighbours: list[tuple[int,int,tuple[int,int],str]|None] = [None, None, None, None]
    for i,(dx,dy) in enumerate(DIRS):
        nx, ny = x + dx, y + dy
        if 0 <= ny < len(board) and 0 <= nx < len(board[0]) and board[ny][nx] != '#':
            neighbours[i] = (i, (i+2)%4, (nx,ny), board[ny][nx])

    assert len(neighbours) == 4, "Neighbours list must have exactly 4 elements"

    # For each '.' tile the neighbours must follow the rules:
    # 0 <= obstructions <= 2    can't be 3 otherwise the trace would be isolated
    # 0 <= open_traces <= 2     there can only be two connnections per tile
    open_traces = get_open_traces(neighbours)
    free_tiles = get_free_tiles(neighbours)
    obstructions = 4 - len(free_tiles) - len(open_traces)

    if len(open_traces) == 2:
        # Exactly 2 'open' traces need to be joined together
        # new_trace = get_joining_trace(open_traces)
        t0 = open_traces[0]
        t1 = open_traces[1]
        result = get_connecting_trace(t0[0], t1[0])
    elif obstructions == 2:
        # To avoid two obstructions (walls or un-connectable traces) there
        # can only be one choice of trace that will fit
        n = open_traces + free_tiles
        assert len(n) == 2, "If there are 2 obstructions, there must be 2 open or free tiles"
        result = get_connecting_trace(n[0][0], n[1][0])
    elif part2 and len(open_traces) == 1 and obstructions == 1 and len(free_tiles) == 2:
        # More complicated...
        # If there is exactly (1 open trace, 1 obstruction and 2 empty tiles) then we
        # 'track back' by following the trace back until we hit an empty tile. If
        # that tile is either of these original 2 empty tiles then this shows there is
        # a closed loop - which can't happen. Therefore treat that tile as an
        # obstruction, which then gives us exactly 2 in/out connections and, hence
        # we can determine the correct trace for this tile.
        _,come_from,start,_ = open_traces[0]
        empty_tile = find_first_empty_tile_on_path(start, come_from, board)
        if empty_tile in [ft[2] for ft in free_tiles]:
            # Treat the empty tile as an obstruction - so filter it out from free_tiles
            new_free_tiles = [ft for ft in free_tiles if ft[2] != empty_tile]
            assert len(new_free_tiles) == 1, "After filtering the empty tile as an obstruction, there must be exactly 1 free tile left"
            t0 = open_traces[0]
            f0 = new_free_tiles[0]
            result = get_connecting_trace(t0[0], f0[0])

    return result

def get_connecting_trace(from_dir: int, to_dir: int) -> str:
    if from_dir == 0 and to_dir == 1 or from_dir == 1 and to_dir == 0:
        return 'L'
    elif from_dir == 0 and to_dir == 2 or from_dir == 2 and to_dir == 0:
        return '|'
    elif from_dir == 0 and to_dir == 3 or from_dir == 3 and to_dir == 0:
        return 'J'
    elif from_dir == 1 and to_dir == 2 or from_dir == 2 and to_dir == 1:
        return 'F'
    elif from_dir == 1 and to_dir == 3 or from_dir == 3 and to_dir == 1:
        return '-'
    elif from_dir == 2 and to_dir == 3 or from_dir == 3 and to_dir == 2:
        return '7'
    return '.'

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

def repair_board(board: list[str], is_part2: bool) -> list[str]:
    fixes = True
    this_board = board[:]
    while fixes:
        fixes = False
        new_board = []
        for y,this_row in enumerate(this_board):
            new_row = []
            for x,this_trace in enumerate(this_row):
                new_trace = this_trace
                if this_trace != '.':
                    new_row.append(new_trace)
                    continue

                new_trace = determine_trace(x, y, this_board, is_part2)
                if new_trace != this_trace:
                    fixes = True
                new_row.append(new_trace)

            new_board.append(''.join(new_row))
        this_board = new_board[:]

    return this_board

#####

# with open(f'../input/day09-test2', 'r') as file:
with open(f'../input/day09-input', 'r') as file:
    lines = [line.strip() for line in file.readlines()]

# test_board = ['F-7','|#|','L-J']
# test_time = board_print_time(test_board)
# assert test_time == 50104, f"Expected 50104 but got {test_time}"

p1board = repair_board(lines, False)
print("Day 9, part 1:", board_print_time(p1board))
p2board = repair_board(p1board, True)
print("Day 9, part 2:", board_print_time(p2board))
