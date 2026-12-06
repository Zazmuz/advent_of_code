import sys

grid = [[int(x) for x in l.strip().replace('#', '1').replace('.', '0')] for l in sys.stdin.readlines()]

w, h = len(grid[0]), len(grid) 

def inside(x, y):
    return 0 <= x and x < w and 0 <= y and y < h


s = 1
for right, down in ((1,1), (3,1), (5,1), (7,1), (1,2)):
    x = 0
    y = 0
    tmp = grid[y][x]

    while inside(x, y):
        tmp += grid[y][x]
        x += right
        x %= w
        y += down
    s *= tmp
print(s)