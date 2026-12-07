from sys import stdin
nums = [int(x) for x in stdin.readlines()]
n = len(nums)
ours = max(nums)+3
nums.append(ours)
nums.sort()
from collections import defaultdict
d = defaultdict(int)
at = 0

for adapter in nums:
    diff = adapter - at
    d[diff] += 1
    at = adapter
print(d[3]*d[1])