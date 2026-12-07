from sys import stdin
nums = [int(x) for x in stdin.readlines()]

from itertools import combinations

def adds_to(nums, goal, amnt):
    for comb in combinations(nums, amnt):
        if sum(comb) == goal:
            return True
    return False

back = 25

i = back
while i < len(nums):
    prev = nums[i-back:i]
    if not adds_to(prev, nums[i], 2):
        looking_for = nums[i]
        break
    i+=1

from itertools import accumulate

pref = list(accumulate(nums, initial=0))

for start_i in range(len(nums)):
    for end_i in range(start_i+1, len(nums)):
        if pref[end_i+1] - pref[start_i] == looking_for:
            ran = nums[start_i:end_i+1]
            print(min(ran)+max(ran))