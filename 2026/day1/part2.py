
input_file = "/workspaces/AdventOfCode/2026/day1/input.txt"
#input_file = "/workspaces/AdventOfCode/2026/day1/test_input.txt"


def get_least_frequent(lines: list, keys: list) -> int:
    smallest_count = 999999999
    smallest_id = 0
    for key in keys:
        current_count = lines.count(key)
        if current_count != 0 and current_count < smallest_count:
            smallest_count = current_count
            smallest_id = key
    print(smallest_count)
    print(smallest_id)
    return smallest_id


def remove_all_instances(lines: list, smallest_id: int) -> list:    
    return [key for key in lines if key != smallest_id]


with open(input_file, "r", encoding="utf-8") as file:
    lines = file.read().splitlines()
    keys = list(dict.fromkeys(lines))


id1 = get_least_frequent(lines, keys)
lines = remove_all_instances(lines, id1)

id2 = get_least_frequent(lines, keys)
lines = remove_all_instances(lines, id2)

id3 = get_least_frequent(lines, keys)
lines = remove_all_instances(lines, id3)


print(int(id1) * int(id2) * int(id3))
