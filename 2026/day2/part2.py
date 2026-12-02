
input_file = "/workspaces/AdventOfCode/2026/day2/input.txt"
#input_file = "/workspaces/AdventOfCode/2026/day2/test_input.txt"


BASE_STRING = "roygbv"

current_index = 0
distance = 0


with open(input_file, "r", encoding="utf-8") as file:
    commands = list(file.read())

r = ['r'] * commands.count("r")
o = ['o'] * commands.count("o")
y = ['y'] * commands.count("y")
g = ['g'] * commands.count("g")
b = ['b'] * commands.count("b")
v = ['v'] * commands.count("v")
cmds = [o, y, g, b, v]
desc = sorted(cmds, key=len)
commands = r + v + b + g + y + o
#print(commands.count("r"))
#print(commands.count("o"))
#print(commands.count("y"))
#print(commands.count("g"))
#print(commands.count("b"))
#print(commands.count("v"))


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
