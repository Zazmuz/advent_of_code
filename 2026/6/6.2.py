from itertools import groupby

with open('input.txt', 'r') as f:
    connections = f.readlines()

raw = []
hi = 0
for row in connections:
    a, b = row.split('-')
    a = int(a)
    b = [int(x )for x in b.split(',')]
    hi = max(hi, max(b), a)
    raw.append((a, b))

edges = [[] for _ in range(hi+1)]
for froms, tos in raw:
    for to in tos:
        edges[froms].append(to)
        edges[to].append(froms)


DIST = []
for ID in range(1, 4):
    visited = set([ID])
    distance_to = {ID: 0}
    q = [(ID, 0)]
    for node, dist in q:
        for e in edges[node]:
            if e not in visited:
                q.append((e, dist+1))
                visited.add(e)
                distance_to[e] = dist+1
    DIST.append(distance_to)

coordinate = {1 : (47, 30),
              2 : (29, 59),
              3 : (56, 35)}

def get_valid(dis):

    maxx = 10**18
    minx = -10**18
    maxy = 10**18
    miny = -10**18

    points = []

    for i in range(1, 4):
        their_coord = coordinate[i]
        dist = dis[i-1]
        x = their_coord[0] + their_coord[1]
        y = their_coord[0] - their_coord[1]
        minx = max(minx, x-dist)
        maxx = min(maxx, x+dist)

        miny = max(miny, y-dist)
        maxy = min(maxy, y+dist)

        points.append((x, y, dist))

    valid = []

    for xx in range(minx, maxx+1):
        for yy in range(miny, maxy+1):
            all_good = True
            for x, y, dist in points:
                if max(abs(xx-x), abs(yy-y)) != dist:
                    all_good = False
                    break
            if not all_good: continue
            if (xx + yy) % 2 == 0:
                #print(f"{(xx + yy) // 2},{(xx - yy) // 2}")
                valid.append(((xx + yy) // 2, (xx - yy) // 2))
    return valid
#more_valid_nodes = {}
for new_node in range(4, hi+1):
    try:
        dis = [DIST[i][new_node] for i in range(3)]
    except:
        continue
    vals = get_valid(dis)
    if len(vals) == 1:
        #print(vals[0])
        coordinate[new_node] = vals[0]
visited = set([2026])
distance_to_2026 = {2026: 0}
q = [(2026, 0)]
for node, dist in q:
    for e in edges[node]:
        if e not in visited:
            q.append((e, dist+1))
            visited.add(e)
            distance_to_2026[e] = dist+1

# for offset in ((-1, 0),
#                (1, 0),
#                (0, 1),
#                (0, -1)):

for val_x, val_y in get_valid([distance_to_2026[i] for i in range(1, 4)]):
    if all(abs(coordinate[i][0] - val_x) + abs(coordinate[i][1] - val_y) == distance_to_2026[i] for i in coordinate.keys()):
        print(f"{val_x},{val_y}")
        
        #dist = distance_to_4[2026]
        #for val_x, val_y in valid:
        #    if abs(val_x - node4_x) + abs(val_y - node4_y) == dist: