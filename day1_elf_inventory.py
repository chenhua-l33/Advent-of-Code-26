from collections import Counter
counts = {}
with open('day1_input.txt') as f:
    nums = [line.strip() for line in f if line.strip()]
counts = Counter(nums)
sorted_items = counts.most_common()

top3 = [k for k, _ in sorted_items[:3]]
bottom3 = [k for k, _ in sorted_items[-3:]]
res_fir = 1
res_sec = 1
for key in top3:
    res_fir *= int(key)
for key in bottom3:
    res_sec *= int(key)
print(res_fir)
print(res_sec)
