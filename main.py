import itertools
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

if __name__ == '__main__':
    try:
        with open('resources/day2.txt', 'r') as file:
            content = file.read()
            num_list = getLinesAsList(content)
            num_safe = 0
            for input in num_list:
                if (listIsSafe(input)):
                    num_safe += 1
                elif (checkDampen(input)):
                    num_safe += 1
            print(num_safe)
            
    except FileNotFoundError:
        print("Error: The file was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")