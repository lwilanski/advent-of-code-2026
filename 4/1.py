from tqdm import tqdm

with open("input.txt") as f:
    barcodes = [line.strip() for line in f]

def wildcard_merge(a: str, b: str, wildcard: str = "?") -> str | None:
    out = []
    for x, y in zip(a, b):
        if x == y or y == wildcard:
            out.append(x)
        elif x == wildcard:
            out.append(y)
        else:
            return None
    n = len(out)
    return "".join(out) + a[n:] + b[n:]

def solve(barcode):
    colors = set(barcode)
    colors.discard('?')
    a = len(colors)
    if a == 0:
        return 1
    b = len(barcode)
    for length in range(a, b):
        w1 = barcode[0:length]
        j = length
        while j < b:
            w2 = barcode[j:j+length]
            x = wildcard_merge(w1, w2)
            if x is None:
                break
            w1 = x
            j += length
        if x is not None:
            return length

    return b

# result = 0
# for i in tqdm(range(len(barcodes))):
#     result += solve(barcodes[i])

# print(result)

big = s = "".join(barcodes)

print(solve(big))