from sys import stdin
instructions = [(line.strip().split()[0], int(line.strip().split()[1])) for line in stdin.readlines()]
maxx = len(instructions)
def execute(command, flip):
    action = command[0]
    if flip:
        action = 'nop' if action == 'jmp' else 'jmp'

    match action:
        case 'nop':
            val = 1, 0
        case 'jmp':
            val = command[1], 0
        case 'acc':
            val = command[1], 1
    return val

for weird_problem in range(len(instructions)):
    if instructions[weird_problem][0] == 'acc': continue
    visited = set()
    acc= 0
    i = 0



    while i not in visited and i < maxx:
        visited.add(i)
        value, action = execute(instructions[i], i==weird_problem)
        match action:
            case 0:
                i += value
            case 1:
                acc += value
                i += 1
    if i >= maxx:print(acc)
