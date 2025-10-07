def parseString(input):
    input_list = input.split()
    return [int(s) for s in input_list]

def getLeftList(list):
    return list[0::2]

def getRightList(list):
    return list[1::2]

def getSortedLists(num_list):
    left = getLeftList(num_list)
    right = getRightList(num_list)
    left.sort()
    right.sort()
    return left, right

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

if __name__ == '__main__':
    try:
        with open('resources/day1.txt', 'r') as file:
            content = file.read()
            num_list = parseString(content)
            print(getSimilarityScore(num_list))
            
    except FileNotFoundError:
        print("Error: The file 'day1.txt' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")