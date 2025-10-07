import itertools
import re
from preprocess import getLinesAsList, getSortedLists, parseString

def getDistance(num_list):
    left, right = getSortedLists(num_list)
    distance = 0
    for index, element in enumerate(left):
        distance += abs(element - right[index])
    return distance

def getSimilarityScore(num_list):
    left, right = getSortedLists(num_list)
    similarity = 0
    for element in left:
        similarity += element * right.count(element)
    return similarity

def checkDampen(input):
    combinations = list(itertools.combinations(input, len(input) - 1))
    for c in combinations:
        if listIsSafe(c):
            return True
    
    return False

def doesIncrement(input, check=None):
    for i, e in enumerate(input):
        if (i > 0 and input[i - 1] >= e):
            return False
        
    return True

def doesDecrement(input, check=None):
    for i, e in enumerate(input):
        if (i > 0 and input[i - 1] <= e):
            return False        
    return True

def adjacentSteps(input, check=None):
    for i, e in enumerate(input):
        if (i > 0 and abs(input[i - 1] - e) > 3 ):
            return False
                        
    return True

def listIsSafe(input):
    return (doesIncrement(input) or doesDecrement(input)) and adjacentSteps(input)

def day2(input):
    num_list = getLinesAsList(content)
    num_safe = 0
    for input in num_list:
        if (listIsSafe(input)):
            num_safe += 1
        elif (checkDampen(input)):
            num_safe += 1
    print(num_safe)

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
    print(total)

if __name__ == '__main__':
    try:
        with open('resources/day3.txt', 'r') as file:
            content = file.read()
            day3(content)
            
    except FileNotFoundError:
        print("Error: The file was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")