def part1(barcodes):
    counter = 0
    for barcode in barcodes:
        for i in range(1, len(barcode)+1):
            if check_pattern(barcode, barcode[:i]):
                counter += i
                # print(f"Length: {len(barcode)} found: {i}")
                break
    return counter


def check_pattern(barcode, pattern):
    index = 0
    pattern = list(pattern)
    while index < len(barcode):
        curr_char = pattern[index % len(pattern)]
        if barcode[index] != curr_char \
                and barcode[index] != "?":
            if curr_char == "?":
                pattern[index % len(pattern)] = barcode[index]
            else:
                return False
        index += 1
    return True


def part2(barcodes):
    barcode = "".join(barcodes)
    for i in range(1, len(barcode) + 1):
        if check_pattern(barcode, barcode[:i]):
            return i
    return -1


if __name__ == '__main__':
    with open("day4_input.txt") as f:
        lines = list()
        for line in f.readlines():
            lines.append(line.strip())

    print(part1(lines))
    print(part2(lines))
