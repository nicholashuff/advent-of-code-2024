def parseString(input):
    input_list = input.split('\n')[0:-1]
    return input_list

def getSingleList(string_list):
    return [int(s) for s in string_list]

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

def getLinesAsList(num_list):
    lines = parseString(num_list)
    return list(map(lambda e: [int(s) for s in e.split()], lines))
    