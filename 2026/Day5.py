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





def part2(p):
    return

if __name__ == '__main__':
    with open("day5_input.txt") as f:
        commands = f.readline().strip().split(' ')

    print(part1(commands))
    print(part2(commands))
