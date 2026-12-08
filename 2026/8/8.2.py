from sys import stdin
seed, start, leng = [x.strip() for x in stdin.readlines()]

seed = seed.split()[-1]
start = int(start.split()[-1])
leng = int(leng.split()[-1])
start += 10**14

from itertools import count
from bisect import bisect_right

passw = list(seed)
siz = [len(seed)]

for i in count(0):
    if i <= 1000:
        add = passw[i:2*i+1][::-1]
        passw += add
    siz.append(siz[-1] + i + 1)

    if siz[-1] >= start + leng:break

ans = []
for pos in range(start - 1, start - 1 + leng):
    while pos >= len(passw):
        i = bisect_right(siz, pos) - 1
        pos = 2 * i - (pos - siz[i])

    ans.append(passw[pos])

print(''.join(ans))