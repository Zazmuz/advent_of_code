import sys
vals = [int(row) for row in sys.stdin.readlines()]

for a in vals:
    for b in vals:
        for c in vals:
            if a+b+c == 2020:
                print(a*b*c)
                exit()