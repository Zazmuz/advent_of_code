from sys import stdin
def rep(a, b, c):
    return c.replace(a, b)
def parse(row):
    row = row.strip()
    for a, b in (('#', '2'),
                 ('L', '1'),
                 ('.', '0')):
        row = rep(a, b, row)
    return row
grid = [[int(x)-1 for x in parse(row)] for row in stdin.readlines()]
h, w = len(grid), len(grid[0])
n = w*h
from copy import deepcopy

def inside(x, y):
    return 0<= x < w and 0<=y<h

def get(x, y, G):
    if not inside(x, y): return -1
    return G[y][x]

def gsum(G):
    return sum(G[y][x] == 1 for y in range(h) for x in range(w))

offsets = [(i, j) for i in range(-1, 2) for j in range(-1, 2) if not (i == 0 and j == 0)]

while True:
    old_grid = deepcopy(grid)
    c = 0
    for y in range(h):
        for x in range(w):
            state = get(x, y, old_grid)
            if state == -1: continue
            occ = 0
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    if dx or dy:
                        k = 1
                        while get(x + k*dx, y + k*dy, old_grid) == -1 and inside(x + k*dx, y + k*dy):
                            k += 1
                        occ += get(x + k*dx, y + k*dy, old_grid) == 1
            if state == 0 and occ == 0:
                grid[y][x] = 1
                c += 1
            elif state == 1 and occ >= 5:
                grid[y][x] = 0
                c += 1
    print(c)
    if c==0:break

print(gsum(grid))