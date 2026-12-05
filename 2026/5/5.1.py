from collections import deque
from sys import stdin
q = deque()

q.append((0, 0))

seen = set()

buttons = input().split()
print(buttons)
def apply_button(curr, button):
    button = button[1:-1]
    if '/' in button:
        _, d = button.split('/')
        return curr//int(d)
    elif '*' in button:
        _, d = button.split('*')
        return curr*int(d)
    elif button == 'bksp':
        currstr = str(curr)
        if len(currstr) <= 1: return 0
        
        return int(currstr[:-1])
    elif button == 'oct':
        return int(oct(curr)[2:])
    elif '->' in button:
        a, b = button.split('->')
        return int(str(curr).replace(a, b))
    else: # just the number
        return int(str(curr)+button)
while q:
    cur, used = q.popleft()
    if used > 3: continue
    if cur in seen: continue
    seen.add(cur)

    for but in buttons:
        new = apply_button(cur, but)
        if new not in seen:
            q.append((new, used+1))
print(len(seen))
print(seen)
print(sum(seen))