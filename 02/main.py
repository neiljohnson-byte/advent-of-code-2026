filename = "input.txt"
instructions = open(filename, 'r').read()

m = {c:i for i, c in enumerate("roygbv")}
def get_distance(insts):
    result = 0
    curr = 'r'
    for instruction in insts:
        dist = (m[instruction]-m[curr]) % 6
        result += 6 if not dist else dist
        curr = instruction
    return result
print(f"result to part 1: {get_distance(instructions)}")

m_sort_order = {c:i for i, c in enumerate("rvbgyo")}
sorted_instructions = sorted(instructions, key=lambda x: m_sort_order[x])
print(f"result to part 2: {get_distance(sorted_instructions)}")