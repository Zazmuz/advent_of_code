from sys import stdin
seed, start, leng = [x.strip() for x in stdin.readlines()]

seed = seed.split()[-1]
start = int(start.split()[-1])
leng = int(leng.split()[-1])

from itertools import count

passw = list(seed)

for i in count(0):
    add = passw[i:2*i+1][::-1]
    passw += add
    if len(passw) > start+leng:break
print(''.join(passw[start-1:start-1+leng]))