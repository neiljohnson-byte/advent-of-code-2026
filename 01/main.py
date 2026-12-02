filename = "input.txt"
ids = []

with open(filename, 'r') as file:
    for line in file:
        ids.append(int(str(line)))

d = {}
for id in ids:
    d[id] = d.get(id, 0) + 1

ids_sorted_by_freq = sorted(list(set(ids)), key=lambda x: -d[x])
result1 = 1
for num in ids_sorted_by_freq[:3]:
    result1 *= num
print(f"result to part 1: {result1}")

result2 = 1
for num in ids_sorted_by_freq[len(ids_sorted_by_freq)-3:]:
    result2 *= num
print(f"result to part 2: {result2}")