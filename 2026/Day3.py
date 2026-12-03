def part1(p):
    count = 0
    for n in range(1, len(p)):
        for i in range(0, len(p) - n):
            for j in range(0, len(p) - n):
                if p[i][j] == "#" \
                    and p[i + n][j] == "#" \
                    and p[i][j + n] == "#" \
                    and p[i + n][j + n] == "#":
                    count += 1

    return count





def part2(p):
    count = 0
    for n in range(1, len(p)):
        for i in range(0, len(p) - n):
            for j in range(0, len(p) - n):
                for r in range(0, n):
                    if p[i+r][j] == "#" \
                            and p[i + n][j + r] == "#" \
                            and p[i][j + n - r] == "#" \
                            and p[i + n - r][j + n] == "#":
                        count += 1

    return count

if __name__ == '__main__':
    with open("day3_input.txt") as f:
        trees = list()
        for line in f.readlines():
            trees.append(list(line.strip()))

    print(part1(trees))
    print(part2(trees))
