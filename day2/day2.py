import itertools

def parseString(input):
    input_list = input.split('\n')[0:-1]
    return input_list

def getLinesAsList(num_list):
    lines = parseString(num_list)
    return list(map(lambda e: [int(s) for s in e.split()], lines))


def checkDampen(input):
    combinations = list(itertools.combinations(input, len(input) - 1))
    for c in combinations:
        if listIsSafe(c):
            return True
    
    return False

def doesIncrement(input):
    for i, e in enumerate(input):
        if (i > 0 and input[i - 1] >= e):
            return False
        
    return True

def doesDecrement(input):
    for i, e in enumerate(input):
        if (i > 0 and input[i - 1] <= e):
            return False        
    return True


def adjacentSteps(input):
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
    return num_safe

with open('day2/day2.txt', 'r') as file:
    content = file.read()
    num_list = getLinesAsList(content)
    num_safe = day2(num_list)
    print(num_safe)