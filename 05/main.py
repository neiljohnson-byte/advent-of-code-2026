from collections import deque

filename = "input.txt"
buttons = open(filename, 'r').read().strip().split()

def execute(num, button):
    if button == "[oct]":
        octal_representation = f"{num:o}"
        return int(octal_representation)
    elif button == "[bksp]":
        return num // 10
    elif button[1] == '/':
        return num // int(button[2])
    elif button[1] == '*':
        return num * int(button[2])
    elif '-' in button:
        A = button[1]
        B = button[4]
        str_num = [c for c in str(num)]
        for i in range(len(str_num)):
            if str_num[i] == A:
                str_num[i] = B
        return int("".join(str_num))
    else:
        return num * 10 + int(button[1])

destination_set1 = set()
def dfs1(level, curr):
    if level == 3:
        destination_set1.add(curr)
        return
    for button in buttons:
        next_curr = execute(curr, button)
        dfs1(level + 1, next_curr)
dfs1(0, 0)
result1 = sum(list(destination_set1))
print(f"result to part 1: {result1}")

result2 = 0
destination_set2 = set([0])
q = deque([0])
while q:
    curr = q.popleft()
    for button in buttons:
        next_curr = execute(curr, button)
        if next_curr in destination_set2 or next_curr > 9999:
            continue
        destination_set2.add(next_curr)
        q.append(next_curr)
        result2 += next_curr
print(f"result to part 2: {result2}")