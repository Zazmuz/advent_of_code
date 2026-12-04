with open("input.txt", "r") as f:
    grid = f.readlines()
grid = [list(row.strip()) for row in grid]
h = len(grid)
w = len(grid[0])
grid = [[0 if grid[y][x] == '.' else 1 for x in range(w)] for y in range(h)]

def inside(x, y):
    return 0 <= x and x < w and 0<=y and y<h

s = 0
for y in range(h):
    for x in range(w):
        if grid[y][x] == 0: continue
        for dist_X in range(1, w - x):
            for dist_Y in range(0, h - y):
                corner_pos = ((x, y), 
                              (x+dist_X, y+dist_Y), 
                              (x+dist_X-dist_Y, y+dist_Y+dist_X), 
                              (x-dist_Y, y+dist_X))

                if any(not inside(a, b) for a,b in corner_pos): continue
                if all(grid[b][a] == 1 for a, b in corner_pos):
                    s += 1
print(s)