import sys
vals = [int(row) for row in sys.stdin.readlines()]

for a in vals:
    for b in vals:
        if a+b == 2020:
            print(a*b)
            exit()