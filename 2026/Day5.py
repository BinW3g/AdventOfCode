import math


def perform_action(number: int, action):
    if action.startswith('[*'):
        return number * int(action[2])
    elif action.startswith('[/'):
        return math.floor(number / int(action[2]))
    elif "->" in action:
        return int(str(number).replace(action[1], action[4])) if number > 0 \
            else int(action[4])
    elif action == "[bksp]":
        temp = str(number)[:-1]
        return int(temp) if len(temp) != 0 else 0
    elif action == "[oct]":
        return int(oct(number)[2:])
    else:
        return int(str(number) + action[1])



def part1(actions):
    numbers = set()
    for action1 in actions:
        num1 = perform_action(0, action1)
        numbers.add(num1)
        for action2 in actions:
            num2 = perform_action(num1, action2)
            numbers.add(num2)
            for action3 in actions:
                num3 = perform_action(num2, action3)
                numbers.add(num3)
    return sum(numbers)




numbers_part2 = set()
def part2_rec_start(actions):
    for action in actions:
        part2_rec(actions, 0, action)
    return sum(numbers_part2)

def part2_rec(actions, current_num, next_action, max_depth = 750):
    if max_depth == 0:
        print("Depth Death")
        return

    new_num = perform_action(current_num, next_action)
    if new_num in numbers_part2 or new_num >= 10000:
        return

    numbers_part2.add(new_num)
    for action in actions:
        part2_rec(actions, new_num, action, max_depth - 1)


def part2(actions):
    numbers_seen = set()
    new_numbers = set()
    new_numbers.add(0)

    while len(new_numbers) > 0:
        created_numbers = set()
        for new_num in new_numbers:
            for action in actions:
                created = perform_action(new_num, action)
                if (created < 10000
                        and created not in numbers_seen
                        and created not in new_numbers):
                    created_numbers.add(created)

        numbers_seen = numbers_seen.union(new_numbers)
        new_numbers = created_numbers

    return sum(numbers_seen)



if __name__ == '__main__':
    with open("day5_input.txt") as f:
        commands = f.readline().strip().split(' ')

    print(part1(commands))
    print(part2(commands))
