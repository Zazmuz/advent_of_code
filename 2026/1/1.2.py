with open("input.txt") as f:
    nums = [int(x.strip()) for x in f.readlines()]

from collections import Counter

count = Counter(nums)

s = 1
for item in count.most_common()[-3:]:
    s *= item[0]
print(s)