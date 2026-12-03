with open("input.txt", "r") as f:
    grid = f.readlines()
grid = [list(row.strip()) for row in grid]


s = 0
for y in range(len(grid)):
    for x in range(len(grid[0])):
        for dist in range(1, min(len(grid[0]) - x, len(grid) - y)):
            corners = [grid[y][x], grid[y+dist][x], grid[y][x+dist], grid[y+dist][x+dist]]
            if all(a == "#" for a in corners):
                s += 1
print(s)