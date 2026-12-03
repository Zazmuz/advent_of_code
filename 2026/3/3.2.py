with open("input.txt", "r") as f:
    grid = f.readlines()
grid = [list(row.strip()) for row in grid]

def inside(x, y):
    return 0 <= x and x < len(grid[0]) and 0<=y and y<len(grid)

s = 0
for y in range(len(grid)):
    for x in range(len(grid[0])):
        for dist_X in range(1, len(grid[0]) - x):
            for dist_Y in range(0, len(grid) - y):
                corner_pos = [(x, y), 
                              (x+dist_X, y+dist_Y), 
                              (x+dist_X-dist_Y, y+dist_Y+dist_X), 
                              (x-dist_Y, y+dist_X)]

                if not all(inside(a, b) for a,b in corner_pos): continue
                if all(grid[b][a] == "#" for a, b in corner_pos):
                    s += 1
print(s)