import sys
ss = 0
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
    ss = max(ss, s)
print(ss)