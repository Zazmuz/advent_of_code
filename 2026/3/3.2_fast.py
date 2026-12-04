def main():
    with open("input.txt", "r") as f:lines = f.read().split()

    h = len(lines)
    w = len(lines[0])

    grid = bytearray(w * h)

    for y in range(h):
        row = lines[y]
        offset = y * w
        for x in range(w):
            if row[x] != '.':grid[offset + x] = 1

    s = 0
    for y in range(h):
        y_w = y * w
        for x in range(w):
            if not grid[y_w + x]:continue

            max_dx = w - x
            if h - y < max_dx:
                max_dx = h - y

            dx_w = w
            for dx in range(1, max_dx):
                max_dy = x + 1
                limit = h - y - dx
                if limit < max_dy:
                    max_dy = limit


                idx4 = y_w + dx_w + x
                idx2 = y_w + x + dx
                idx3 = idx4 + dx

                for _ in range(max_dy):
                    if grid[idx4] and grid[idx2] and grid[idx3]:
                        s += 1

                    idx4 -= 1
                    idx2 += w
                    idx3 += w - 1

                dx_w += w

    print(s)

main()