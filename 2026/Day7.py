def part1(lines):
    points = dict()
    while len(lines) != 0 and "SHOVEL" not in points:
        line = lines.pop(0)
        if len(line) == 4:
            numbers = line[-1].split(",")
            points[line[0]] = (int(numbers[0]), int(numbers[1]))
        elif len(line) == 5:
            numbers = line[2].split(",")
            from_point = line[-1]
            if from_point not in points:
                lines.append(line)
                continue
            x = points[from_point][0] + int(numbers[0])
            y = points[from_point][1] + int(numbers[1])
            points[line[0]] = (x, y)
        else:
            pointA = line[-1]
            pointB = line[3]
            if pointA not in points \
                or pointB not in points:
                lines.append(line)
                continue
            coordA = points[pointA]
            coordB = points[pointB]
            points[line[0]] = ((coordA[0] + coordB[0]) / 2, (coordA[1] + coordB[1]) / 2)
    return points["SHOVEL"]


def part2(lines):
    points = dict()
    while len(lines) != 0 and "X" not in points:
        line = lines.pop(0)
        if len(line) == 4:
            numbers = line[-1].split(",")
            points[line[0]] = (int(numbers[0]), int(numbers[1]))
        elif len(line) == 5:
            numbers = line[2].split(",")
            point = line[0]
            from_point = line[-1]
            if point in points:
                point, from_point = from_point, point
                numbers = (-int(numbers[0]), -int(numbers[1]))
            if from_point not in points:
                lines.append(line)
                continue
            x = points[from_point][0] + int(numbers[0])
            y = points[from_point][1] + int(numbers[1])
            points[point] = (x, y)
        else:
            pointA = line[-1]
            pointB = line[3]
            point = line[0]

            if point in points and pointA in points:
                point, pointA, pointB = pointB, pointA, point
            elif point in points and pointB in points:
                point, pointA, pointB = pointA, pointB, point

            if pointA not in points \
                    or pointB not in points:
                lines.append(line)
                continue
            coordA = points[pointA]
            coordB = points[pointB]
            points[point] = ((coordA[0] + coordB[0]) / 2, (coordA[1] + coordB[1]) / 2)
    return points["X"]


if __name__ == '__main__':
    with open("day7_input.txt") as f:
        lines = list()
        for line in f.readlines():
            lines.append(line.strip().split(" "))
    print(part1(lines.copy()))
    print(part2(lines.copy()))
