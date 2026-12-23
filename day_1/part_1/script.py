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


def calculate_total_distance(lines):
    first_list, second_list = parse_location_lists(lines)
    first_list.sort()
    second_list.sort()
    return sum(abs(first - second) for first, second in zip(first_list, second_list))


def main():
    with open('input.txt', 'r') as file:
        print(calculate_total_distance(file))


if __name__ == '__main__':
    main()