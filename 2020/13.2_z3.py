from sys import stdin

start_time, rest = stdin.readlines()
start_time = int(start_time)

busses = [(idx, int(x)) for idx, x in enumerate(rest.split(',')) if x != 'x']

import z3

time_var = z3.Int('time')

S = z3.Solver()
for ii, (idx, ID) in enumerate(busses):
    S.add(time_var % ID  == (ID-idx)%ID)

if S.check() == z3.sat:
    m = S.model()
    print(m[time_var])

else:
    print("Solver status:", S.check())