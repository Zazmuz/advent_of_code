from sys import stdin, setrecursionlimit

setrecursionlimit(10**8)
import threading; threading.stack_size(1 << 27)

grid = [list(x.strip()) for x in stdin.readlines() if x.strip()]
h, w = len(grid), len(grid[0])

offsets = [(1, 0), (-1, 0), (0, 1), (0, -1)]
def main():
    def inside(x, y):
        return 0 <= x < w and 0 <= y < h

    def get(x, y):
        if not inside(x, y): return '#'
        return grid[y][x]

    counts = {
        '|': ((0, -1), (0, 1)),
        '-': ((1, 0), (-1, 0)),
        'F': ((1, 0), (0, 1)),
        '7': ((-1, 0), (0, 1)),
        'L': ((1, 0), (0, -1)),
        'J': ((-1, 0), (0, -1)),
    }

    costs = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
    }
    def ufr_find(e, x):
        while e[x] >= 0: x = e[x]
        return x

    def ufr_rollback(st, t):
        while len(st) > t:
            X, i, v = st.pop(); X[i] = v

    def ufr_join(e, st, a, b):
        a = ufr_find(e, a); b = ufr_find(e, b)
        if a == b: return False
        if e[a] > e[b]: a, b = b, a
        st.append((e, a, e[a])); st.append((e, b, e[b]))
        e[a] += e[b]; e[b] = a
        return True

    def pos_cost(x, y):
        return 1 + y + 1000 * x

    cost = 0
    last_cost = -1
    while cost != last_cost:
        last_cost = cost
        for y in range(h):
            for x in range(w):
                now = get(x, y)
                if now != '.': continue
                s = 0
                for dx, dy in offsets:
                    tile = get(x+dx, y+dy)
                    match tile:
                        case '#':
                            s += 1
                            continue
                        case '.': continue
                    if (-dx, -dy) not in counts[tile]:
                        s += 1
                if s >= 2:
                    for place in counts.keys():
                        hits = 0
                        for ddx, ddy in counts[place]:
                            tiletile = get(x+ddx, y+ddy)
                            match tiletile:
                                case '#':
                                    hits += 1
                                    continue
                                case '.': continue
                            if (-ddx, -ddy) not in counts[tiletile]:
                                hits += 1
                        if hits == 0:
                            grid[y][x] = place
                            cost += costs[place] * pos_cost(x, y)
                now = get(x, y)
                if now != '.': continue
                s = 0
                for dx, dy in offsets:
                    tile = get(x+dx, y+dy)
                    match tile:
                        case '#':continue
                        case '.': continue
                    if (-dx, -dy) in counts[tile]:
                        s += 1
                if s == 2:
                    for place in counts.keys():
                        hits = 0
                        for ddx, ddy in counts[place]:
                            tiletile = get(x+ddx, y+ddy)
                            match tiletile:
                                case '#':continue
                                case '.': continue
                            if (-ddx, -ddy) in counts[tiletile]:
                                hits += 1
                        if hits == 2:
                            grid[y][x] = place

    tot_nodes = sum(cell != '#' for row in grid for cell in row)
    e_init = [-1] * (h * w)
    st = []

    for y in range(h):
        for x in range(w):
            tile = grid[y][x]
            if tile not in ('#', '.'):
                u = y * w + x
                for dx, dy in counts[tile]:
                    nx, ny = x + dx, y + dy
                    if (ny > y) or (ny == y and nx > x):
                        nb = get(nx, ny)
                        if nb not in ('#', '.') and (-dx, -dy) in counts[nb]:
                            v = ny * w + nx
                            ufr_join(e_init, st, u, v)

    def backtrack(idx, e):
        if idx == h * w:return True

        x, y = idx % w, idx // w

        if grid[y][x] != '.':return backtrack(idx + 1, e)

        for place, posssesss in counts.items():
            hits = 0
            for dx, dy in offsets:
                tile = get(x+dx, y+dy)
                match tile:
                    case '#':
                        if (dx, dy) in posssesss: hits += 1
                    case '.':
                        continue
                    case _:
                        if (-dx, -dy) in counts[tile]:
                            if (dx, dy) not in posssesss: hits += 1
                        else:
                            if (dx, dy) in posssesss: hits += 1

            if hits > 0:continue

            t = len(st)
            valid = True
            for dx, dy in posssesss:
                nx, ny = x + dx, y + dy
                nb = get(nx, ny)
                if nb not in ('#', '.'):
                    u = y * w + x
                    v = ny * w + nx
                    if not ufr_join(e_init, st, u, v):
                        if -e_init[ufr_find(e_init, u)] != tot_nodes:
                            valid = False
                            break

            if valid:
                grid[y][x] = place
                if backtrack(idx + 1, e_init):
                    return True
                grid[y][x] = '.'
            ufr_rollback(st, t)
        return False

    backtrack(0, e_init)

    cost = 0
    for y in range(h):
        for x in range(w):
            now = get(x, y)
            if now == '.' or now == '#': continue
            cost += costs[now] * pos_cost(x, y)
    print(cost)
threading.Thread(target=main).start()