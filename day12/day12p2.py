def load():
    with open("day12/day12.txt", "r") as file:
        return [list(line.strip()) for line in file if line.strip()]

def getArea(regionCells):
    return len(regionCells)

def getPerimeterSides(regionCells, gardenMap):
    fenceCoords = set()
    rows = len(gardenMap)
    cols = len(gardenMap[0]) if rows > 0 else 0
    for r, c in regionCells:
        if r == 0 or gardenMap[r-1][c] != gardenMap[r][c]:
            fenceCoords.add(((r, c), "U"))
        if r == rows-1 or gardenMap[r+1][c] != gardenMap[r][c]:
            fenceCoords.add(((r, c), "D"))
        if c == 0 or gardenMap[r][c-1] != gardenMap[r][c]:
            fenceCoords.add(((r, c), "L"))
        if c == cols-1 or gardenMap[r][c+1] != gardenMap[r][c]:
            fenceCoords.add(((r, c), "R"))
    return fenceCoords

def fenceToSides(fenceCoords):
    edges = {}
    for (row, col), direction in fenceCoords:
        if direction == "U":
            neighborRow, neighborCol = row - 1, col
        elif direction == "D":
            neighborRow, neighborCol = row + 1, col
        elif direction == "L":
            neighborRow, neighborCol = row, col - 1
        else:  # "R"
            neighborRow, neighborCol = row, col + 1
        edgeRow = (row + neighborRow) / 2
        edgeCol = (col + neighborCol) / 2
        edges[(edgeRow, edgeCol)] = (edgeRow - row, edgeCol - col)

    visitedEdges = set()
    sideCount = 0
    for edge, direction in edges.items():
        if edge in visitedEdges:
            continue
        visitedEdges.add(edge)
        sideCount += 1
        edgeRow, edgeCol = edge
        if edgeRow % 1 == 0:
            for deltaRow in [-1, 1]:
                currentRow = edgeRow + deltaRow
                nextEdge = (currentRow, edgeCol)
                while edges.get(nextEdge) == direction:
                    visitedEdges.add(nextEdge)
                    currentRow += deltaRow
                    nextEdge = (currentRow, edgeCol)
        else:
            for deltaCol in [-1, 1]:
                currentCol = edgeCol + deltaCol
                nextEdge = (edgeRow, currentCol)
                while edges.get(nextEdge) == direction:
                    visitedEdges.add(nextEdge)
                    currentCol += deltaCol
                    nextEdge = (edgeRow, currentCol)
    return sideCount

def findRegions(gardenMap):
    visitedCells = set()
    allRegions = []
    totalRows = len(gardenMap)
    totalCols = len(gardenMap[0]) if totalRows > 0 else 0

    def dfs(startRow, startCol, cropType):
        stack = [(startRow, startCol)]
        currentRegion = []
        while stack:
            row, col = stack.pop()
            if (row, col) in visitedCells:
                continue
            visitedCells.add((row, col))
            currentRegion.append((row, col))
            for deltaRow, deltaCol in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                neighborRow, neighborCol = row + deltaRow, col + deltaCol
                if 0 <= neighborRow < totalRows and 0 <= neighborCol < totalCols:
                    if (gardenMap[neighborRow][neighborCol] == cropType and
                            (neighborRow, neighborCol) not in visitedCells):
                        stack.append((neighborRow, neighborCol))
        return currentRegion

    for row in range(totalRows):
        for col in range(totalCols):
            if (row, col) not in visitedCells:
                newRegion = dfs(row, col, gardenMap[row][col])
                allRegions.append(newRegion)
    return allRegions

def totalFencePrice(gardenMap):
    regions = findRegions(gardenMap)
    total = 0
    for region in regions:
        area = getArea(region)
        fenceCoords = getPerimeterSides(region, gardenMap)
        sidesAmount = fenceToSides(fenceCoords)
        total += area * sidesAmount
    return total

gardenMap = load()
total = totalFencePrice(gardenMap)
print(total)