from sys import stdin
from collections import defaultdict
lines = [a.strip() for a in stdin.readlines()]

pos_conv = {}

dep = defaultdict(list)
indeg = defaultdict(int)
leaves = []
relative = defaultdict(list)
for l in lines:
    if 'is at' in l:
        ITEM, _, _, pos = l.split()
        x, y = map(int, pos.split(','))
        pos_conv[ITEM] = (x, y)
        leaves.append(ITEM)
        continue

    if 'between' in l:
        ITEM, _, _, a, _, b = l.split()
        #dep[ITEM].append(a)
        #dep[ITEM].append(b)
        dep[a].append((ITEM, 'b'))
        dep[b].append((ITEM, 'b'))
        indeg[ITEM] += 2
        relative[ITEM].append(('b',(a, b)))
        continue

    if 'from' in l:
        ITEM, _, pos, _, FROM = l.split()
        x, y = map(int, pos.split(','))
        dep[ITEM].append((FROM, 'r'))
        dep[FROM].append((ITEM, 'r'))
        relative[ITEM].append(('r', (FROM, x, y)))
        relative[FROM].append(('r', (ITEM, -x, -y)))




def topo_sort(gr):
    #[0] * len(gr)
    solved = set(leaves)
    #for li in gr:
    #    for x in gr[li]: indeg[x] += 1
    #q = [i for i in range(len(gr)) if indeg[i] == 0]
    q = leaves.copy()#[i for i in gr.keys() if indeg[i] == 0]
    for j in q:
        for x, v in gr[j]:
            if x in solved: continue
            if v == 'b':
                indeg[x] -= 1
                if indeg[x] == 0:
                    q.append(x)
                    solved.add(x)
            else:
                solved.add(x)
                q.append(x)
    return q

t = topo_sort(dep)
#print(t, dep)
#print(pos_conv)
for todo in t:
    if todo in pos_conv: continue
    for rel, data in relative[todo]:
        if rel == 'r':
            FROM, x, y = data
            if FROM not in pos_conv: continue
            their_x, their_y = pos_conv[FROM]
            pos_conv[todo] = (their_x+x, their_y+y)
        elif rel == 'b':
            a,b =data
            if a not in pos_conv or b not in pos_conv: continue
            ax, ay = pos_conv[a]
            bx, by = pos_conv[b]
            mx = (ax + bx) // 2
            my = (ay + by) // 2
            pos_conv[todo] = (mx, my)


print(pos_conv['SHOVEL'])
print(pos_conv['X'])