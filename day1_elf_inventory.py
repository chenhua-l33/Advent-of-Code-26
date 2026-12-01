import operator
counts = {}
with open('day1_input.txt') as f:
    content = f.read()
nums = content.split('\n')
for num in nums:
    counts[num] = counts.get(num, 0) + 1
counts_sorted = dict(sorted(counts.items(), key=operator.itemgetter(1)))
last_keys = {list(counts_sorted.items())[-1][0], list(counts_sorted.items())[-2][0], list(counts_sorted.items())[-3][0]}
first_keys = {list(counts_sorted.items())[0][0], list(counts_sorted.items())[1][0], list(counts_sorted.items())[2][0], list(counts_sorted.items())[3][0]}
res_fir = 1
res_sec = 1
for key in last_keys:
    res_fir *= int(key)
for key in first_keys:
    if key != '':
        res_sec *= int(key)
print(res_fir)
print(res_sec)
