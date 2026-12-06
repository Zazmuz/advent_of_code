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
        if amnt == 'no':
            continue
        bag = ' '.join(to[1:-1])
        real_to.append((bag, amnt))
        #amnt[bag] = amnt
    for real, real_val in real_to:
        edges[froms].append((real, int(real_val)))


DP = {}
def dfs(node):
    if node in DP: return DP[node]
    ret = 1
    for edge, mult in edges[node]:
        ret += dfs(edge) * mult
    DP[node] = ret
    return ret

print(dfs('shiny gold')-1)