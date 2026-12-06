import sys

passwords = [l.strip() for l in sys.stdin.readlines()]

def check(password):
    ruleset, passw = password.split(': ')
    other, char = ruleset.split()
    indx = [int(x)-1 for x in other.split('-')]
    vals = list(len(passw) >= indx[i] and passw[indx[i]]==char for i in range(len(indx)))
    return any(vals) and not all(vals)

s = sum(check(pas) for pas in passwords)
print(s)