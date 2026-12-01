with open("12.txt", "r") as file:
    lines = file.readlines()

shapes = {}

curr_shape = []
curr_num = -1
shapes_mode = True

s = 0

for line in lines:
    size, ids = line.strip().split(": ")
    a, b = map(int, size.split("x"))
    size = a * b

    ids = list(map(int, ids.split()))

    req_area = 0

    for i, shape_amnt in enumerate(ids):
        shape = shapes[i]
        shape_area = sum(row.count("#") for row in shape)
        req_area += shape_area * shape_amnt

    if size >= req_area:
        s += 1

print(s)
