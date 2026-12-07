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
        print(nums[i])
    i+=1