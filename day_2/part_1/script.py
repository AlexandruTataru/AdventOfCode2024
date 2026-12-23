def are_reports_safe(reports):
    if len(reports) < 2:
        return True

    increasing_sort = sorted(reports)
    decreasing_sort = sorted(reports, reverse=True)
    if reports != increasing_sort and reports != decreasing_sort:
        return False

    for previous, current in zip(reports, reports[1:]):
        difference = abs(current - previous)
        if difference < 1 or difference > 3:
            return False

    return True


def count_safe_reports(lines):
    safe_reports_count = 0
    for line in lines:
        line = line.strip()
        if not line:
            continue
        reports = [int(value) for value in line.split()]
        if are_reports_safe(reports):
            safe_reports_count += 1

    return safe_reports_count


def main():
    with open('input.txt', 'r') as file:
        print(count_safe_reports(file))


if __name__ == '__main__':
    main()