from sys import stdin

group = set()
s = 0
for line in stdin.readlines():
    line = line.strip()
    if line == '':
        s += len(group)
        group = set()
        continue
    group = group.union(set(list(line)))
s += len(group)
print(s)
