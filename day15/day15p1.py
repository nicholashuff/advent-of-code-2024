import time


def load():
    with open("day15/day15.txt") as file:
        lines = [line.rstrip('\n') for line in file]
    # Find map and moves
    mapLines = []
    moves = ""
    for line in lines:
        if line and line[0] in '.O@#':
            mapLines.append(line)
        elif line and any(c in line for c in '^v<>'):
            moves += line.strip()
    return mapLines, moves

def write_map(mapLines, robotX, robotY, boxes):
    output = []
    for y, row in enumerate(mapLines):
        line = ""
        for x, c in enumerate(row):
            if (x, y) == (robotX, robotY):
                line += "@"
            elif (x, y) in boxes:
                line += "O"
            else:
                line += c if c in ".#" else "."
        output.append(line)
    with open("day15/day15output.txt", "w") as f:
        f.write("\n".join(output))

def simulateWarehouse(mapLines, moves):
    height = len(mapLines)
    width = len(mapLines[0])
    # Find robot and box positions
    boxes = set()
    for y, row in enumerate(mapLines):
        for x, c in enumerate(row):
            if c == '@':
                robotX, robotY = x, y
            elif c == 'O':
                boxes.add((x, y))
    # Directions
    dirMap = {'^': (0, -1), 'v': (0, 1), '<': (-1, 0), '>': (1, 0)}
    for move in moves:
        dx, dy = dirMap[move]
        nx, ny = robotX + dx, robotY + dy
        robotCanMove = True
        # Check wall
        if mapLines[ny][nx] == '#':
            continue
        # Check box
        if (nx, ny) in boxes:
            # Try to push all boxes in a line until a free space or wall is found
            pushPositions = []
            bx, by = nx, ny
            while (bx, by) in boxes or mapLines[by][bx] == '#':
                # If the final position is a wall, can't push
                if (0 <= by < height and 0 <= bx < width) and mapLines[by][bx] == '#':
                    robotCanMove = False
                    pushPositions.clear()
                    break
                pushPositions.append((bx, by))
                bx, by = bx + dx, by + dy
            # Move all boxes forward in reverse order
            for px, py in reversed(pushPositions):
                boxes.remove((px, py))
                boxes.add((px + dx, py + dy))
        # Move robot
        if robotCanMove:
            robotX, robotY = nx, ny
        
    # writ final map
    write_map(mapLines, robotX, robotY, boxes)
    # GPS sum
    gpsSum = sum(100 * y + x for (x, y) in boxes)
    return gpsSum

mapLines, moves = load()
gpsSum = simulateWarehouse(mapLines, moves)
print(gpsSum)