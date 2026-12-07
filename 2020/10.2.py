from sys import stdin
from functools import cache
nums = [int(x) for x in stdin.readlines()]
nums.append(0)
n = len(nums)
ours = max(nums)+3

nums.sort()
from collections import defaultdict
d = defaultdict(int)
at = 0

DP = {}

def brute(indx):
    if indx in DP: return DP[indx]
    if ours - nums[indx] <= 3:
        return True
    if indx == n:
        return False

    ret = 0

    for i in range(indx+1, n):
        diff = nums[i] - nums[indx]
        if diff <= 3:
            ret += brute(i)
        else:
            break
    DP[indx] = ret
    return ret


print(brute(0))