import sys
found = set()
for boardingpass in sys.stdin.readlines():
    row = boardingpass.strip().replace('F', 'L').replace('B', 'U').replace('R', 'U')
    l = 0
    h = 127
    i = 0
    while l < h:
        m = (l+h)//2
        if row[i] == 'U':
            l = m+1
        else:
            h = m
        i += 1
    s = l*8

    l = 0
    h = 7
    while l < h:
        m = (l+h)//2
        if row[i] == 'U':
            l = m+1
        else:
            h = m
        i += 1
    s += l
    found.add(s)

for i in range(1, 127*8+7):
    if (i not in found) and (i-1 in found) and (i+1 in found):
        print(i)