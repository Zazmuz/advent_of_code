field = 'roygbv'

best_per_instruction = {field[x]: tuple(field[(x-i) % len(field)] for i in range(len(field))) for x in range(len(field))}

with open("input.txt", "r") as f:
    commands = f.read().strip()


pos = 0
on = 'r'
from collections import Counter
left = Counter(commands)

tot_commands = len(commands)

for _ in range(tot_commands):
    
    best_next = best_per_instruction[on]
    for i in range(len(field)):
        if left[best_next[i]]:
            left[best_next[i]] -= 1
            pos += len(field) - i
            on = best_next[i]
            break
print(pos)