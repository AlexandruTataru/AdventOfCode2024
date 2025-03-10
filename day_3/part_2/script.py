import re

total_sum = 0
state = True
with open('input.txt', 'r') as file:
    for line in file:
        for match in re.findall("mul\(\d+,\d+\)|don't\(\)|do\(\)", line):
            if match == "don't()":
                state = False
            elif match == 'do()':
                state = True
            else:
                groups = re.search('mul\((\d+),(\d+)\)', match)
                total_sum += ((int(groups.group(1)) * int(groups.group(2))) * state)

print(total_sum)