from sys import stdin
from collections import defaultdict
rules = [line.strip() for line in stdin.readlines()]

edges = defaultdict(list)

for edge in rules:
    froms, tos = edge.split(' contain ')
    froms = froms[:-5]
    tos = tos.split(', ')
    real_to = []
    for to in tos:
        to = to.split()
        amnt = to[0]
        bag = ' '.join(to[1:-1])
        real_to.append((bag, amnt))
    for real, real_val in real_to:
        edges[real].append(froms)


visited = set()
def dfs(node):
    if node in visited: return 0
    visited.add(node)
    ret = 1
    for edge in edges[node]:
        ret += dfs(edge)
    return ret

print(dfs('shiny gold')-1)