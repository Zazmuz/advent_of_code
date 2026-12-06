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


corners = []
for i, edge in enumerate(edges):
    if len(edge) == 2:
        corners.append(i)

def all_equal(dists):
    g = groupby(dists)
    return next(g, True) and not next(g, False)


corner_dists = []
for i in range(4):
    visited = set()
    distance_to = {}
    q = [(corners[i], 0)]
    for node, dist in q:
        if node in visited: continue
        visited.add(node)
        for e in edges[node]:
            if e not in visited:
                q.append((e, dist+1))
                distance_to[e] = dist+1
    corner_dists.append(distance_to)

for ID in range(1, hi+1):
    if ID in corners: continue
    if all_equal(corner_dists[i][ID] for i in range(4)):
        print(ID)
        exit()