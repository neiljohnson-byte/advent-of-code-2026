filename = "input.txt"
grid = []
with open(filename, 'r') as file:
    for line in file:
        grid.append([c for c in line.strip()])

def find(x, y):
    result = 0
    s_len = 1
    while x - s_len >= 0 and y - s_len >= 0:
        if '.' not in [grid[x-s_len][y], grid[x-s_len][y-s_len], grid[x][y-s_len]]:
            result += 1
        s_len += 1 
    return result

result1 = 0
for i in range(len(grid)):
    for j in range(len(grid[0])):
        result1 += find(i, j) if grid[i][j] == '#' else 0
print(f"result to part 1: {result1}")