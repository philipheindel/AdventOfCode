
input_file = "/workspaces/AdventOfCode/2026/day2/input.txt"
#input_file = "/workspaces/AdventOfCode/2026/day2/test_input.txt"


BASE_STRING = "roygbv"

current_index = 0
distance = 0


with open(input_file, "r", encoding="utf-8") as file:
    commands = list(file.read())

for command in commands:
    next_index = BASE_STRING.index(command)
    if next_index == current_index:
        distance += len(BASE_STRING)
    elif next_index > current_index:
        distance += next_index - current_index
    else:
        distance += ((len(BASE_STRING) - current_index) + next_index)
    current_index = next_index


print(distance)
