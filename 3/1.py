with open("input.txt") as f:
    grid = [[c == '#' for c in line.strip()] for line in f if line.strip()]

height, width = len(grid), len(grid[0])

result = 0

for i in range(width - 1):
    for j in range(height - 1):
        m = min(width - i, height - j)
        if grid[i][j]:
            for a in range(1, m):
                if grid[i + a][j] and grid[i][j + a] and grid[i + a][j + a]:
                    result += 1

print(result, (height*width)**4)
