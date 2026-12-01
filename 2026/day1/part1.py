
input_file = "/workspaces/AdventOfCode/2026/day1/input.txt"
#input_file = "/workspaces/AdventOfCode/2026/day1/test_input.txt"


def get_most_frequent(lines: list, keys: list) -> int:
    largest_count = 0
    largest_id = 0
    for key in keys:
        current_count = lines.count(key)
        if current_count > largest_count:
            largest_count = current_count
            largest_id = key
    return largest_id


def remove_all_instances(lines: list, largest_id: int) -> list:    
    return [key for key in lines if key != largest_id]


with open(input_file, "r", encoding="utf-8") as file:
    lines = file.read().splitlines()
    keys = list(dict.fromkeys(lines))


id1 = get_most_frequent(lines, keys)
lines = remove_all_instances(lines, id1)

id2 = get_most_frequent(lines, keys)
lines = remove_all_instances(lines, id2)

id3 = get_most_frequent(lines, keys)
lines = remove_all_instances(lines, id3)


print(int(id1) * int(id2) * int(id3))
