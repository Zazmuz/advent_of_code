from collections import Counter
from sys import stdin

group = Counter()
ppl = 0
s = 0
for line in list(stdin.readlines()) + ['']:
    line = line.strip()
    if line == '':
        for item in group.most_common():
            if item[1] == ppl:
                s += 1
            else:
                break
        group = Counter()
        ppl = 0
        continue
    ppl += 1
    group += Counter(list(line))
print(s)
