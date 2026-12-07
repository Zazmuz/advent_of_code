def solve_linear2(A, b, x):
    n = len(A); m = len(x); rank = 0; eps = 1e-12; col = list(range(m))
    for i in range(n):
        mx = [max(map(abs, A[r][i:]), default=0) for r in range(i, n)]; bv = max(mx)
        if bv <= eps:
            if any(abs(b[j]) > eps for j in range(i, n)): return -1
            break
        br = i + mx.index(bv); bc = i + [abs(v) for v in A[br][i:]].index(bv)
        A[i], A[br] = A[br], A[i]; b[i], b[br] = b[br], b[i]
        col[i], col[bc] = col[bc], col[i]
        for a in A: a[i], a[bc] = a[bc], a[i]
        bv = 1 / A[i][i]; ai = A[i][i + 1:]
        for j in range(n):
            if j != i:
                fac = A[j][i] * bv; b[j] -= fac * b[i]
                A[j][i + 1:] = [v - fac * w for v, w in zip(A[j][i + 1:], ai)]
        rank += 1
    x[:] = [None] * m
    for i in range(rank):
        if all(abs(A[i][j]) <= eps for j in range(rank, m)):
            x[col[i]] = b[i] / A[i][i]
    return rank

from sys import stdin
from collections import defaultdict
lines = [a.strip() for a in stdin.readlines()]

table = {}
def conv(name):
    if name in table: return table[name]
    table[name] = len(table)
    return table[name]

equations = []

for l in lines:
    if 'is at' in l:
        ITEM, _, _, pos = l.split()
        x, y = map(int, pos.split(','))
        #pos_conv(ITEM) = (x, y)
        equations.append(([(conv(ITEM), 1)], x, y))
        #leaves.append(ITEM)
        continue

    if 'between' in l:
        ITEM, _, _, a, _, b = l.split()
        #dep[ITEM].append(a)
        #dep[ITEM].append(b)
        #dep[a].append((ITEM, 'b'))
        #dep[b].append((ITEM, 'b'))
        #indeg[ITEM] += 2
        #relative[ITEM].append(('b',(a, b)))
        equations.append(([(conv(a), 1), (conv(b), 1), (conv(ITEM), -2)], 0, 0))
        continue

    if 'from' in l:
        ITEM, _, pos, _, FROM = l.split()
        x, y = map(int, pos.split(','))
        equations.append(([(conv(ITEM), 1), (conv(FROM), -1)], x, y))
        #dep[ITEM].append((FROM, 'r'))
        #dep[FROM].append((ITEM, 'r'))
        #relative[ITEM].append(('r', (FROM, x, y)))
        #relative[FROM].append(('r', (ITEM, -x, -y)))


m = len(table)
A = [[0]*m for _ in equations]

bx, by = [], []

for yy, (terms, x, y) in enumerate(equations):
    for xx, val in terms:
        A[yy][xx] = val
    bx.append(x)
    by.append(y)

xs, ys = [0] * m, [0] * m
solve_linear2([row[:] for row in A], bx, xs)
solve_linear2(A, by, ys)

xid = conv('X')
print(xs[xid], ys[xid])
