"""
disclaimer: this is some of the sloppiest code i've ever written.
might be one of the least proud of a problem i solved.
in case it wasn't clear by the 2019 copilot level code, i did not use ai :(.
"""

filename = "input.txt"

d = {}
with open(filename, 'r') as file:
    for line in file:
        node, dests = line.strip().split('-')
        node = int(node)
        if node not in d:
            d[node] = []
        for dest in map(int, dests.split(',')):
            d[node].append(dest)
            if dest not in d:
                d[dest] = []
            d[dest].append(node)

edges = set()
for k, v in d.items():
    if len(v) < 4:
        edges.add(k)

# find corner to start on
start_node = None
for k in d:
    if len(d[k]) == 2:
        start_node = k
        break



# pick random neighbor for first column
next_node = d[start_node][0]
d[start_node].remove(next_node)
d[next_node].remove(start_node)
first_column = [start_node, next_node]
done = False
while not done:
    curr = next_node
    for neighbor in d[next_node]:
        if len(d[neighbor]) == 3:
            d[neighbor].remove(curr)
            d[curr].remove(neighbor)
            next_node = neighbor
            first_column.append(next_node)
            break
        elif len(d[neighbor]) == 2:
            d[neighbor].remove(curr)
            d[curr].remove(neighbor)
            first_column.append(neighbor)
            done = True
n = len(first_column)
grid = []

def build_row(start_node, last_row, first_row):
    next_node = d[start_node][0]
    result = [start_node, next_node]
    d[start_node].remove(next_node)
    d[next_node].remove(start_node)
    c1, c2 = (3, 2) if not last_row else (2, 1)
    while next_node:
        curr = next_node
        for neighbor in d[next_node]:
            if len(d[neighbor]) == c1 and not (not last_row and not first_row and neighbor in edges):
                d[neighbor].remove(curr)
                d[curr].remove(neighbor)
                next_node = neighbor
                result.append(neighbor)
                break
            elif len(d[neighbor]) == c2:
                d[neighbor].remove(curr)
                d[curr].remove(neighbor)
                result.append(neighbor)
                return result[:]
# print(first_column)
for i, start_node in enumerate(first_column):
    # print("building row")
    # print(start_node, d)
    row = build_row(start_node, i == n - 1, i == 0)
    for x in row:
        for neighbor in d[x]:
            d[neighbor].remove(x)
            d[x].remove(neighbor)
    grid.append(row)

print(f"result to part 1: {grid[n//2][n//2]}")

# part 2 using the following visualization and counting by hand :(
for row in reversed(grid):
    print([6 if (x if x in [1, 2, 3, 2026] else 0) == 2026 else (x if x in [1, 2, 3, 2026] else 0) for x in row])