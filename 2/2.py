from collections import Counter

with open("input.txt") as f:
    p = f.readlines()[0].strip()

seq = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

cnt = Counter(p)

order = 'rvbgyo'

result = 0

present = ''

print(cnt)

for c in order:
    print(c)
    result += 6*(max(cnt[c] - 1, 0))
    if c in cnt.keys():
        present += c

if 'r' in cnt.keys():
    result += 6

for i in range(0, len(present) - 1):
    f, t = present[i], present[i+1]
    if seq[f] < seq[t]:
        result += seq[t] - seq[f]
    else:
        result += 6 - (seq[f] - seq[t])

print(result)

