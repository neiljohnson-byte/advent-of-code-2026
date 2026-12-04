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

marks = []
result1 = 0
for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] == '#':
            result1 += find(i, j)
            marks.append((i, j))
print(f"result to part 1: {result1}")

def get_next_corner(p1, p2, d):
    y_delta = p2[1]-p1[1]
    x_delta = p2[0]-p1[0]
    return (p2[0] - y_delta, p2[1] + x_delta) if d else (p2[0] + y_delta , p2[1] - x_delta)

marks_set = set(marks)
result2_set = set()
for i in range(len(marks)):
    for j in range(i+1, len(marks)):
        p1, p2 = marks[i], marks[j]
        # clockwise
        p3 = get_next_corner(p1, p2, True)
        p4 = get_next_corner(p2, p3, True)
        if p3 in marks_set and p4 in marks_set:
            result2_set.add((tuple(sorted([p1, p2, p3, p4]))))
        # counterclockwise
        p3 = get_next_corner(p1, p2, False)
        p4 = get_next_corner(p2, p3, False)
        if p3 in marks_set and p4 in marks_set:
            result2_set.add((tuple(sorted([p1, p2, p3, p4]))))
print(f"result to part 2: {len(result2_set)}")