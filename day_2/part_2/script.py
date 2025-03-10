def are_reports_safe(reports):
    increasing_sort = sorted(reports)
    decreasing_sort = sorted(reports, reverse=True)

    if reports != increasing_sort and reports != decreasing_sort:
        return False

    good_diff = True
    last = reports[0]
    for i in range(1, len(reports)):
        if abs(reports[i] - last) > 3 or abs(reports[i] - last) < 1:
            good_diff = False
            break
        last = reports[i]

    return good_diff

safer_reports_count = 0
with open('input.txt', 'r') as file:
    for line in file:
        reports = [int(val) for val in line.split(' ')]

        safe_report = False
        for val in reports:
            reports_copy = list(reports)
            reports_copy.remove(val)
            if safe_report is False and are_reports_safe(reports_copy):
                safe_report = True

        if safe_report:
            safer_reports_count += 1

print(safer_reports_count)