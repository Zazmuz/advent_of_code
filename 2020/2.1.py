import sys

passwords = [l.strip() for l in sys.stdin.readlines()]

def check(password):
    ruleset, passw = password.split(': ')
    other, char = ruleset.split()
    appear_low, appear_hi = [int(x) for x in other.split('-')]
    appear_actual = passw.count(char)
    return appear_actual >= appear_low and appear_actual <= appear_hi

s = sum(check(pas) for pas in passwords)
print(s)