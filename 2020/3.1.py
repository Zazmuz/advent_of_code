import sys

grid = [[int(x) for x in l.strip().replace('#', '1').replace('.', '0')] for l in sys.stdin.readlines()]

w, h = len(grid[0]), len(grid) 

x = 0
y = 0

def inside(x, y):
    return 0 <= x and x < w and 0 <= y and y < h


s = 0
while inside(x, y):
    s += grid[y][x]
    for _ in range(3):
        x += 1
        x %= w
    y += 1
print(s)