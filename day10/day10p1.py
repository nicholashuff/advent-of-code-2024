def getTrailheadScore(heightMap):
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
        stack = [(pos, trailhead)]
        reachable = set()

        while stack:
            currentPosition, currentHeight = stack.pop()

            if currentPosition in visited:
                continue
            visited.add(currentPosition)

            if heightMap[currentPosition[0]][currentPosition[1]] == summit:
                reachable.add(currentPosition)

            for direction in directions:
                newPos = currentPosition[0] + direction[0], currentPosition[1] + direction[1]
                if isValidMove(newPos, currentHeight, visited):
                    newHeight = heightMap[newPos[0]][newPos[1]]
                    stack.append((newPos, newHeight))
        
        return len(reachable)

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
trailheadScore = getTrailheadScore(topMap)
print(trailheadScore)