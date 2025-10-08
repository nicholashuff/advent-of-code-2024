import re

def mulToNums(str):
    new_list = str.split(",")
    if re.match(r"mul\([0-9]{1,3},[0-9]{1,3}\)", str):
        return list(map(lambda e: int(e), list(map(lambda e: re.sub("[^0-9]", "", e), new_list))))
    elif re.match(r"do\(\)", str):
        return [0]
    else:
        return [-1]

def day3(input):
    matches = re.findall(r"mul\([0-9]{1,3},[0-9]{1,3}\)|do\(\)|don't\(\)", input)
    list_to_mult = list(map(mulToNums, matches))
    print(list_to_mult)
    total = 0
    enabled = 0
    for sub_list in list_to_mult:
        if (enabled == 0 and len(sub_list) > 1):
            total += sub_list[0] * sub_list[1]
        else:
            enabled = sub_list[0]
    return total

with open('resources/day3.txt', 'r') as file:
    content = file.read()
    total = day3(content)
    print(total)