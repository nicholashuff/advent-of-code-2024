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

with open('resources/day3.txt', 'r') as file:
    content = file.read()
    distance = getDistance(content)
    sim = getSimilarityScore(content)
    print(distance)
    print(sim)
