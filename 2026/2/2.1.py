field = 'roygbv'

pos = 0

with open("input.txt", "r") as f:
    commands = f.read().strip()

for command in commands:
    pos += 1
    modpos = pos % len(field)
    for i in range(len(field)):
        if field[(modpos+i)%len(field)] == command:
            pos += i
            break
print(pos)