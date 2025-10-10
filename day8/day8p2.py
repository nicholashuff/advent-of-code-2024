def getDistance(a1, a2):
    x1, y1 = a1 # (41, 11)
    x2, y2 = a2 # (47, 6)
    distance = (x2 - x1, y2 - y1) # (, 1)
    return distance

def getUniqueLocs(grid):
    rows = len(grid)
    cols = len(grid[0])
    antiNodeLocs = set()
    nodeMap = {}
    for x in range(rows):
        for y in range(cols):
            current = grid[x][y]
            if current.isalnum():
                nodeMap.setdefault(current, []).append((x, y))

    for antennae in nodeMap.values():
        numAntennae = len(antennae)
        if (numAntennae) < 2:
            continue
        for i, cur in enumerate(antennae):
            antiNodeLocs.add((cur[0], cur[1]))
            for j in range(i + 1, numAntennae):
                next = antennae[j]
                dx, dy = getDistance(cur, next)
                node1 = (cur[0] - dx, cur[1] - dy)
                node2 = (next[0] + dx, next[1] + dy)
                
                while ((0 <= node1[0] < cols) and (0 <= node1[1] < rows)):
                    antiNodeLocs.add(node1)
                    x, y = node1
                    node1 = (x - dx, y - dy)
                    
                while ((0 <= node2[0] < cols) and (0 <= node2[1] < rows)):
                    antiNodeLocs.add(node2)
                    x, y = node2
                    node2 = (x + dx, y + dy)

    return antiNodeLocs

def writeGrid(grid):
    for pos in uniqueLocs:
        if not grid[pos[0]][pos[1]].isalnum():
            grid[pos[0]][pos[1]] = '#'

    file_path = "day8/day8_output.txt"

    with open(file_path, 'w') as file:
        for sublist in grid:
            line = "".join(item for item in sublist)
            file.write(line + '\n')
    

def load():
    with open("day8/day8.txt", "r") as file:
        lines = file.readlines()

    grid = []
    for line in lines:
        chars = list(line.strip())
        grid.append(chars)
    return grid

grid = load()
uniqueLocs = getUniqueLocs(grid)

writeGrid(grid)
print(len(uniqueLocs))
