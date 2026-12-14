from math import ceil, sqrt

filename = "input.txt"

parts = open(filename, 'r').read().split()
seed, start, length = list(parts[1]), int(parts[4]), int(parts[7])

def which_batch(j):
    x = j - len(seed)
    return 1 if x == 1 else ceil((-1 + sqrt(1 + 8 * (x))) / 2)

def find_letter(j):
    if j <= len(seed):
        return seed[j-1]
    k = which_batch(j)
    pre_batch_len = len(seed) + (k - 1) * k // 2
    position_in_batch = k - (j - pre_batch_len) + 1
    new_position = k - 1 + position_in_batch
    return find_letter(new_position)


def decode(start, length):
    result = []
    for idx in range(start, start + length):
        result.append(find_letter(idx))
    return "".join(result)

print(f"result to part 1: {decode(start, length)}")
print(f"result to part 2: {decode(start + 100000000000000, length)}")