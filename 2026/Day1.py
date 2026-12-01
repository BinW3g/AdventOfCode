import os
import math

def part1(numbers):
    counts = {}
    for number in numbers:
        if number not in counts:
            counts[number] = 1
        counts[number] += 1

    s = sorted(counts.items(), key=lambda x:x[1], reverse=True)
    return math.prod([x[0] for x in s[0:3]])




def part2(numbers):
    counts = {}
    for number in numbers:
        if number not in counts:
            counts[number] = 1
        counts[number] += 1

    s = sorted(counts.items(), key=lambda x: x[1], reverse=False)
    return math.prod([x[0] for x in s[0:3]])


if __name__ == '__main__':
    f = open('day1_input.txt', 'r')
    nums = []
    for l in f:
        nums.append(int(l.strip()))

    print(part1(nums))
    print(part2(nums))
