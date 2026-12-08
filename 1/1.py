from collections import Counter
import math

with open("input.txt") as f:
    values = [int(line) for line in f]

counter = Counter(values)

product = 1

for _ in range(3):
    k = min(counter, key=counter.get)   # klucz z najmniejszą liczbą wystąpień
    product *= k
    del counter[k]

print(product)