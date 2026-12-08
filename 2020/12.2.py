from sys import stdin
instructions = [(x[0], int(x[1:])) for x in stdin.readlines()]

from math import cos, sin, radians, atan, degrees

def MHdist(x, y):
    return abs(round(x)) + abs(round(y))

heading_x, heading_y = 10, 1
x, y = 0, 0

def w_a():
    return degrees(atan(heading_y/heading_x))

def apply(amount):
    my_angle_to_waypoint = w_a()
    print(my_angle_to_waypoint)
    new_angle = my_angle_to_waypoint + amount
    new_angle %= 360
    print(new_angle)
    temp_x = heading_x / cos(radians(my_angle_to_waypoint)) * cos(radians(new_angle))
    temp_y = heading_y / sin(radians(my_angle_to_waypoint)) * sin(radians(new_angle))
    return temp_x, temp_y
for a, amnt in instructions:
    match a:
        case 'L':
            heading_x, heading_y = apply(amnt)
        case 'R':
            heading_x, heading_y = apply(-amnt)
        case 'N':
            heading_y += amnt
        case 'S':
            heading_y -= amnt
        case 'W':
            heading_x -= amnt
        case 'E':
            heading_x += amnt

        case 'F':
            x += heading_x * amnt
            y += heading_y * amnt
print(MHdist(x, y))