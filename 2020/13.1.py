from sys import stdin

start_time, rest = stdin.readlines()
start_time = int(start_time)

busses = [int(x) for x in rest.split(',') if x != 'x']

earliest, id = 10**18, -1
for bus in busses:
    can_take = -(-(start_time / bus)//1) * bus
    if can_take < earliest:
        earliest = can_take
        id = bus

print((earliest-start_time)*id)