import sys
lines = [l.strip() for l in sys.stdin.readlines()]

needed = set('byr iyr eyr hgt hcl ecl pid'.split())#cid
i = 0
s = 0
all_fields = set()

def test_num(x, l, h):
    try:
        x = int(x)
        return l <= x <= h
    except Exception as e:
        print('what', e)
        return False

def validate(a, b):
    match a:
        case 'byr':
            return test_num(b, 1920, 2002)
        case 'iyr':
            return test_num(b, 2010, 2020)
        case 'eyr':
            return test_num(b, 2020, 2030)
        case 'hgt':
            if not (b.endswith('cm') or b.endswith('in')):return False
            if 'cm' in b:
                l, h = 150, 193
            else:
                l, h = 59, 76
            b = b[:-2]
            #print(b, l, h, test_num(b, l, h), l <= int(b) <= h)
            
            return test_num(b, l, h)
        case 'hcl':
            if b[0] != '#' or len(b) != 7: return False
            legal = set(list('0123456789abcdef'))
            for x in b[1:]:
                if x not in legal: return False
            return True
        case 'ecl':
            legal = set('amb blu brn gry grn hzl oth'.split())
            return b in legal
        case 'pid':
            if len(b) != 9: return False
            valid = set(list('0123456789'))
            for x in b:
                if x not in valid: return False
            return True

while i < len(lines):
    this_line = lines[i]
    i+=1
    if this_line == '':
        #print(needed - all_fields)
        s+= len(needed - all_fields) == 0
        all_fields = set()
        continue
    for l in this_line.split():
        a, b = l.split(':')
        if a not in needed: continue
        if validate(a, b):
            all_fields.add(a)
    #print(s)
s+= len(needed - all_fields) == 0
print(s)