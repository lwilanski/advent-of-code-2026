with open("input.txt") as f:
    p = f.readlines()[0].strip()

seq = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

result = 0
f = 'r'
for i in range(0, len(p)):
    t = p[i]
    if seq[f] < seq[t]:
        result += seq[t] - seq[f]
    else:
        result += 6 - (seq[f] - seq[t])
    f = t

print(result)