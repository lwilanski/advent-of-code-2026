from itertools import combinations
from math import comb
from tqdm import tqdm

with open("input.txt") as f:
    grid = [[c == '#' for c in line.strip()] for line in f if line.strip()]

result = 0

def is_square(p1, p2, p3, p4):
    points = [p1, p2, p3, p4]
    d = []
    for i in range(4):
        for j in range(i + 1, 4):
            dx = points[i][0] - points[j][0]
            dy = points[i][1] - points[j][1]
            d.append(dx*dx + dy*dy)
    d.sort()
    return d[0] > 0 and d[0] == d[1] == d[2] == d[3] and 2*d[0] == d[4] and d[4] == d[5]

def is_square2(p1, p2, p3, grd):
    points = [p1, p2, p3]
    d = []
    hypotenuse = (0, None, None)
    for i in range(3):
        for j in range(i + 1, 3):
            dx = points[i][0] - points[j][0]
            dy = points[i][1] - points[j][1]
            distance = dx*dx + dy*dy
            if distance > hypotenuse[0]:
                hypotenuse = (distance, i, j)
            d.append(distance)
    d.sort()

    if d[0] > 0 and d[0] == d[1] and d[2] == 2 * d[0]:
        a, b = points[hypotenuse[1]], points[hypotenuse[2]]
        (idx,) = {0, 1, 2} - {hypotenuse[1], hypotenuse[2]}
        r = points[idx]
        x, y = a[0] + b[0] - r[0], a[1] + b[1] - r[1]

        return 0 <= x < len(grd) and 0 <= y < len(grd[0]) and grd[x][y]

    return False

def in_bounds(p, grd):
    return 0 <= p[0] < len(grd) and 0 <= p[1] < len(grd[0])

def is_square3(p1, p2, grd):
    v = (p2[0] - p1[0], p2[1] - p1[1])
    per = [(-v[1], v[0]), (v[1], -v[0])]
    total_squares = 0
    for u in per:
        np1 = (p1[0] + u[0], p1[1] + u[1])
        np2 = (p2[0] + u[0], p2[1] + u[1])
        if not in_bounds(np1, grd) or not in_bounds(np2, grd):
            continue

        if grd[np1[0]][np1[1]] and grd[np2[0]][np2[1]]:
            total_squares += 1

    return total_squares


# [middle[0], middle[1]] = [(remainder[0] + opposite[0])/2, (remainder[1] + opposite[1])/2]

# opposite[0] = 2*middle[0] - remainder[0]

trees = []
height, width = len(grid), len(grid[0])

for i in range(width):
    for j in range(height):
        if grid[i][j]:
            trees.append((i, j))

c = comb(len(trees), 2)

for comb in tqdm(combinations(trees, 2), total=c):
    result += is_square3(comb[0], comb[1], grid)

print(result, result / 4)