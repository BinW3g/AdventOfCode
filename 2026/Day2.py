import os
import math

pattern = "roygbv"
pattern_order = {
    'r': 1,
    'o': 6,
    'y': 5,
    'g': 4,
    'b': 3,
    'v': 2,
}

def part1(p):
    steps = 0
    pattern_index = 0
    for next in p:
        if pattern[pattern_index] == next:
            steps += 6
            continue

        while pattern[pattern_index] != next:
            pattern_index = (pattern_index + 1) % len(pattern)
            steps += 1
    return steps



def part2(p):
    # first solve
    # p = list(p)
    # p.sort(key=lambda x: pattern_order[x])
    # print(part1(p))

    # improved solve
    # counts = {
    # 'r': 0,
    # 'o': 0,
    # 'y': 0,
    # 'g': 0,
    # 'b': 0,
    # 'v': 0,
    # }
    # for next in p:
    #     counts[next] += 1
    #
    # return (6                                               # first move
    #         + sum([(x-1) * 6 for x in counts.values()])     # all switches from same color 6 points per
    #         + 5 * (len(counts)-1))                          # all switches between color (assumption that every color exists)

    # well that was simple
    return 6 + (len(p) - len(pattern)) * 6 + 5 * (len(pattern) - 1)

if __name__ == '__main__':
    with open("day2_input.txt") as f:
        program = f.readline()

    print(part1(program))
    print(part2(program))
