import re


def calculate_enabled_mul_total(memory):
    total = 0
    enabled = True

    for match in re.finditer(r"mul\((\d+),(\d+)\)|don't\(\)|do\(\)", memory):
        instruction = match.group(0)
        if instruction.startswith('mul('):
            if enabled:
                total += int(match.group(1)) * int(match.group(2))
        elif instruction == "don't()":
            enabled = False
        elif instruction == 'do()':
            enabled = True

    return total


def main():
    with open('input.txt', 'r') as file:
        print(calculate_enabled_mul_total(file.read()))


if __name__ == '__main__':
    main()