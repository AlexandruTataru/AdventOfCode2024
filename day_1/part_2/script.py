def parse_location_lists(lines):
    first_list = []
    second_list = []

    for line in lines:
        line = line.strip()
        if not line:
            continue
        first, second = line.split()
        first_list.append(int(first))
        second_list.append(int(second))

    return first_list, second_list


def calculate_total_similarity(lines):
    first_list, second_list = parse_location_lists(lines)
    return sum(first * second_list.count(first) for first in first_list)


def main():
    with open('input.txt', 'r') as file:
        print(calculate_total_similarity(file))


if __name__ == '__main__':
    main()