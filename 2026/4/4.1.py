from itertools import product
def check_validity(created, real):
    valid = True
    for i in range(len(real)):
        if real[i] == '?': continue
        if created[i % len(created)] != real[i]:
            valid = False
            break
    return valid

def gen_all(uncertain):
    for i in range(1, len(uncertain)+1):
        for possible in product('roygbv', repeat=i):
            yield possible

with open('sample.txt', 'r') as f:
    bar_codes = [x.strip() for x in f.readlines()]

print(bar_codes)

s = 0
for bar_code in bar_codes:
    smallest = min(len(code) for code in gen_all(bar_code) if check_validity(code, bar_code))
    s += smallest
    print(smallest)

print(s)