from sys import stdin
grid = [list(x.strip()) for x in stdin.readlines()]
h, w = len(grid), len(grid[0])

offsets = [(1, 0), (-1, 0), (0, 1), (0, -1)]
def inside(x, y):
    return 0<= x < w and 0<=y<h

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
def pos_cost(x, y):
    ret = 1 + y + 1000 * x
    return ret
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
                    print(dx, dy)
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

cost = 0
for y in range(h):
    for x in range(w):
        now = get(x, y)
        if now == '.' or now == '#': continue
        cost += costs[now] * pos_cost(x, y)
print(cost)