from sys import stdin
from math import gcd, lcm
from itertools import combinations
from functools import reduce

_, rest = stdin.readlines()

busses = [(idx, int(x)) for idx, x in enumerate(rest.split(',')) if x != 'x']

def check(time):
    return all(time % ID == (ID-idx)%ID for idx, ID in busses)

def crt(a, m, b, n):
    g = gcd(m, n)
    if (a - b) % g: return None
    x = (b - a) // g * pow(m // g, -1, n // g) % (n // g)
    return (a + x * m) % (m // g * n)


mod_eqs = [((ID - idx) % ID, ID) for idx, ID in busses]

ans, _ = reduce(lambda acc, nxt: (crt(*acc, *nxt), lcm(acc[1], nxt[1])), mod_eqs)

print(ans, check(ans))
