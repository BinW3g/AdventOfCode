def part1(cons):

    while len(cons) > 1:
        to_delete = list()
        for con in cons:
            if len(cons[con]) != 4:
                to_delete.append(con)

        for delete in to_delete:
            connected_to = cons.pop(delete)
            for connecty in connected_to:
                cons[connecty].remove(delete)

    return list(cons.keys()).pop()


def part2(p):
    return 0


if __name__ == '__main__':
    connections = dict()
    with open("day6_input.txt") as f:
        lines = list()
        for line in f.readlines():
            tokens = line.split('-')
            numbers = tokens[1].strip().split(',')
            numbers.append(tokens[0])

            for connector in numbers:
                if connector not in connections:
                    connections[connector] = set()
                if connector == tokens[0]:
                    for connecty in numbers:
                        if connector != connecty:
                            connections[connector].add(connecty)
                else:
                    connections[connector].add(tokens[0])

    print(part1(connections))
    print(part2(connections))
