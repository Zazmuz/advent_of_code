from sys import stdin
instructions = [(line.strip().split()[0], int(line.strip().split()[1])) for line in stdin.readlines()]

visited = set()
acc= 0
i = 0

def execute(command):
    #print(command)
    match command[0]:
        case 'nop':
            val = 1, 0
        case 'jmp':
            val = command[1], 0
        case 'acc':
            val = command[1], 1
    return val

while i not in visited:
    visited.add(i)
    value, action = execute(instructions[i])
    match action:
        case 0:
            i += value
        case 1:
            acc += value
            i += 1
    #print(i)
print(acc)
