from sympy import Matrix

filename = "input.txt"
all_instructions = []

for line in open(filename, 'r'):
    all_instructions.append(line.strip())

# get all labels
labels = set()
for instruction in all_instructions:
    parsed = instruction.split()
    labels.add(parsed[0])
    if "from" in instruction:
        labels.add(parsed[4])
    elif "between" in instruction:
        labels.add(parsed[3])
        labels.add(parsed[5])
labels = list(labels)
label_to_idx = {label:i for i, label in enumerate(labels)}
xmatrix = []
ymatrix = []
num_columns = len(labels) + 1
for instruction in all_instructions:
    parsed = instruction.split()
    first_label = parsed[0]
    xrow = [0.0 for _ in range(num_columns)]
    yrow = [0.0 for _ in range(num_columns)]
    if "at" in instruction:
        x, y = map(int, parsed[3].split(','))
        xrow[label_to_idx[first_label]] = 1.0
        xrow[-1] = x
        yrow[label_to_idx[first_label]] = 1.0
        yrow[-1] = y
    elif "from" in instruction:
        x, y = map(int, parsed[2].split(','))
        other_label = parsed[4]
        xrow[label_to_idx[first_label]] = 1.0
        xrow[label_to_idx[other_label]] = -1.0
        xrow[-1] = x
        yrow[label_to_idx[first_label]] = 1.0
        yrow[label_to_idx[other_label]] = -1.0
        yrow[-1] = y
    else:
        other_label1 = parsed[3]
        other_label2 = parsed[5]
        xrow[label_to_idx[first_label]] = 2.0
        xrow[label_to_idx[other_label1]] = -1.0
        xrow[label_to_idx[other_label2]] = -1.0
        yrow[label_to_idx[first_label]] = 2.0
        yrow[label_to_idx[other_label1]] = -1.0
        yrow[label_to_idx[other_label2]] = -1.0
    xmatrix.append(xrow[:])
    ymatrix.append(yrow[:])

xmatrix = Matrix(xmatrix)
ymatrix = Matrix(ymatrix)
x_rref_matrix = xmatrix.rref()[0].tolist()
y_rref_matrix = ymatrix.rref()[0].tolist()

def float_equal(x, y):
    return abs(x - y) < 1e-5

def find(label):
    x, y = None, None
    for row in x_rref_matrix:
        if float_equal(row[label_to_idx[label]], 1) and float_equal(sum(row[:len(row)-1]), 1):
            x = int(row[-1])
    for row in y_rref_matrix:
        if float_equal(row[label_to_idx[label]], 1) and float_equal(sum(row[:len(row)-1]), 1):
            y = int(row[-1])
    return x, y

print(f"result to part 1: {find('SHOVEL')}")
print(f"result to part 2: {find('X')}")