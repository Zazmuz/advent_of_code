
from z3 import Int, Solver, Real
from sys import stdin
lines = [a.strip() for a in stdin.readlines()]


table = {}
def conv(name):
    if name in table: return table[name]
    table[name] = (Real(f'x_{name}'), Real(f'y_{name}'))
    return table[name]

equations = []
s = Solver()

for l in lines:
    if 'is at' in l:
        ITEM, _, _, pos = l.split()
        x, y = map(int, pos.split(','))
        var_x, var_y = conv(ITEM)
        s.add(x == var_x)
        s.add(y == var_y)
        #equations.append(([(conv(ITEM), 1)], x, y))
        continue

    if 'between' in l:
        ITEM, _, _, a, _, b = l.split()
        ITEM_x, ITEM_y = conv(ITEM)
        a_x, a_y = conv(a)
        b_x, b_y = conv(b)
        #s.add((a_x + b_x) / 2 == ITEM_x)
        #s.add((a_y + b_y) / 2 == ITEM_y)
        s.add(a_x + b_x == ITEM_x * 2)
        s.add(a_y + b_y == ITEM_y * 2)
        #equations.append(([(conv(a), 1), (conv(b), 1), (conv(ITEM), -2)], 0, 0))
        continue

    if 'from' in l:
        ITEM, _, pos, _, FROM = l.split()
        ITEM_x, ITEM_y = conv(ITEM)
        FROM_x, FROM_y = conv(FROM)
        x, y = map(int, pos.split(','))
        s.add(FROM_x + x == ITEM_x)
        s.add(FROM_y + y == ITEM_y)
        #equations.append(([(conv(ITEM), 1), (conv(FROM), -1)], x, y))


for c in s.unsat_core():
    print(" ", c)
m = s.model()

xid_x, xid_y = conv('X')
print(m[xid_x], m[xid_y])
