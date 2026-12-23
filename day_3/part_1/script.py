import re


def calculate_mul_total(memory):
    total = 0
    for first, second in re.findall(r'mul\((\d+),(\d+)\)', memory):
        total += int(first) * int(second)
    return total


def main():
    with open('input.txt', 'r') as file:
        print(calculate_mul_total(file.read()))


if __name__ == '__main__':
    main()