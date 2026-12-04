from itertools import product
def check_validity(created, real):
    valid = True
    for i in range(len(real)):
        if real[i] == '?': continue
        if created[i % len(created)] != real[i]:
            valid = False
            break
    return valid
def deduplicate(s):
  n = len(s)

  for length in range(1, n + 1):
    if all(s[i] == s[i % length] for i in range(length, n)):
      return s[:length]

  return s

def solve(code):
    if '?' not in code:
        return len(deduplicate(code))
    for small_len in range(1, len(code)+1):
        forced = [set() for _ in range(small_len)]
        for i, x in enumerate(code):
            if x != '?':
                forced[i%small_len].add(x)
        if all(len(s)<=1 for s in forced):
            break
    return len(forced)


with open('input.txt', 'r') as f:
    bar_codes = [''.join([x.strip() for x in f.readlines()])]


s = 0
for bar_code in bar_codes:
    smallest = solve(bar_code)
    s += smallest
    print(smallest)
print(s)