import sys
lines = [l.strip() for l in sys.stdin.readlines()]

needed = set('byr iyr eyr hgt hcl ecl pid'.split())#cid
i = 0
s = 0
all_fields = set()
while i < len(lines):
    this_line = lines[i]
    i+=1
    if this_line == '':
        print(needed - all_fields)
        s+= len(needed - all_fields) == 0
        all_fields = set()
        continue
    for l in this_line.split():
        a, b = l.split(':')
        all_fields.add(a)
s+= len(needed - all_fields) == 0
print(s)