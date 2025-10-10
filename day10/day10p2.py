def getTrailheadRating(heightMap):
    yMax = len(heightMap)
    xMax = len(heightMap[0])
    trailhead = 0
    summit = 9
    directions = {
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1),
    }

    def isValidMove(pos, currentHeight, visited):
        return ((0 <= pos[0] < yMax and 0 <= pos[1] < xMax) and
                (pos not in visited) and
                (heightMap[pos[0]][pos[1]] == currentHeight + 1))
    
    def search(pos, visited):
        currentHeight = heightMap[pos[0]][pos[1]]

        if currentHeight == summit:
            return 1
        
        visited.add(pos)
        total = 0
        
        for direction in directions:
            newPos = pos[0] + direction[0], pos[1] + direction[1]
            if isValidMove(newPos, currentHeight, visited):
                total += search(newPos, visited.copy())
        
        return total

    trailheads = []
    for y in range(yMax):
        for x in range(xMax):
            if heightMap[y][x] == trailhead:
                trailheads.append((y, x))

    totalScore = 0
    for pos in trailheads:
        visited = set()
        totalScore += search(pos, visited)

    return totalScore


def load():
    with open("day10/day10.txt", "r") as file:
        lines = file.readlines()

    topMap = []
    for line in lines:
        heights = list(map(int, [i for i in line.strip()]))
        topMap.append(heights)
    return topMap

topMap = load()
trailheadScore = getTrailheadRating(topMap)
print(trailheadScore)