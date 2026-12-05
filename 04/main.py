filename = "input.txt"

barcodes = [line.strip() for line in open(filename, 'r')]

def check(barcode, attempt):
    required = [None for _ in range(attempt)]
    for i, c in enumerate(barcode):
        if c == '?' or required[i % attempt] == c:
            continue
        if required[i % attempt] is not None:
            return False
        required[i % attempt] = c
    return True

result1 = 0
for barcode in barcodes:
    attempt = 1
    while not check(barcode, attempt):
        attempt += 1
    result1 += attempt
print(f"result to part 1: {result1}")

barcode = "".join(barcodes)
attempt = 1
while not check(barcode, attempt):
    attempt += 1
print(f"result to part 2: {attempt}")