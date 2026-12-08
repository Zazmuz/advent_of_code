from sys import stdin
instructions = [(x[0], int(x[1:])) for x in stdin.readlines()]

from math import cos, sin, radians

from decimal import Decimal, getcontext

getcontext().prec = 20

def MHdist(x, y):
    return abs(round(x)) + abs(round(y))

heading = 0
x, y = Decimal(0), Decimal(0)

for a, amnt in instructions:
    match a:
        case 'L':
            heading += amnt
        case 'R':
            heading -= amnt
        
        case 'N':
            y += amnt
        case 'S':
            y -= amnt
        case 'W':
            x -= amnt
        case 'E':
            x += amnt

        case 'F':
            heading %= 360
            x += Decimal(cos(radians(heading))) * amnt
            y += Decimal(sin(radians(heading))) * amnt
    print(x, y, heading)
print(MHdist(x, y))