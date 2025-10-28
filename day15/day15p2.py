import sys
import termios
import time
import tty

class Box:
    def __init__(self, x, y):
        self.spaces = {(x, y), (x + 1, y)}
    def move(self, dx, dy):
        self.spaces = {(x + dx, y + dy) for (x, y) in self.spaces}
    def left(self):
        return min(x for x, y in self.spaces)
    def top(self):
        return min(y for x, y in self.spaces)
    def __contains__(self, pos):
        return pos in self.spaces
    def __iter__(self):
        return iter(self.spaces)
    def __eq__(self, other):
        return self.spaces == other.spaces
    def __hash__(self):
        return hash(tuple(sorted(self.spaces)))

class Robot:
    def __init__(self, x, y):
        self.spaces = {(x, y)}
    def move(self, dx, dy):
        self.spaces = {(x + dx, y + dy) for (x, y) in self.spaces}
    def pos(self):
        return min(self.spaces)
    def __contains__(self, pos):
        return pos in self.spaces

def load():
    with open("day15/day15.txt") as file:
        lines = [line.rstrip('\n') for line in file]
    mapLines = []
    moves = ""
    for line in lines:
        if line and line[0] in '.O@#':
            mapLines.append(line)
        elif line and any(c in line for c in '^v<>'):
            moves += line.strip()
    return mapLines, moves

def scaleMap(mapLines):
    scaled = []
    for row in mapLines:
        newRow = ""
        for c in row:
            if c == "#":
                newRow += "##"
            elif c == "O":
                newRow += "[]"
            elif c == ".":
                newRow += ".."
            elif c == "@":
                newRow += "@."
        scaled.append(newRow)
    return scaled

def writeMap(mapLines, robot, boxes):
    output = []
    robotSpaces = set(robot.spaces)
    boxSpaces = set()
    for box in boxes:
        boxSpaces |= box.spaces
    for y, row in enumerate(mapLines):
        line = ""
        x = 0
        while x < len(row):
            if (x, y) in robotSpaces:
                line += "@"
                x += 1
            elif (x, y) in boxSpaces:
                line += "[]"
                x += 2
            else:
                if row[x] == "#":
                    line += "#"
                    x += 1
                else:
                    line += "."
                    x += 1
        output.append(line)
    with open("day15/day15p2output.txt", "w") as f:
        f.write("\n".join(output))

def collides(entity, others, dx, dy, mapLines):
    height = len(mapLines)
    width = len(mapLines[0])
    newSpaces = {(x + dx, y + dy) for (x, y) in entity.spaces}
    # Check wall
    for (x, y) in newSpaces:
        if not (0 <= x < width and 0 <= y < height):
            return True
        if mapLines[y][x] == "#":
            return True
    # Check other entities
    if others is not None:
        for other in others:
            if other is entity:
                continue
            if newSpaces & other.spaces:
                return True
    return False

def simulateWideWarehouse(mapLines, moves):
    height = len(mapLines)
    width = len(mapLines[0])
    boxes = set()
    robot = None
    for y, row in enumerate(mapLines):
        x = 0
        while x < width:
            if row[x:x+2] == "[]":
                boxes.add(Box(x, y))
                x += 2
            elif row[x] == "@":
                robot = Robot(x, y)
                x += 1
            else:
                x += 1
    dirMap = {'^': (0, -1), 'v': (0, 1), '<': (-1, 0), '>': (1, 0)}
    for move in moves:
        dx, dy = dirMap[move]
        # Try to move robot
        robotNext = Robot(min(x for x, y in robot.spaces) + dx, min(y for x, y in robot.spaces) + dy)
        robotCanMove = not collides(robotNext, boxes, 0, 0, mapLines)
        pushPositions = []
        # If robot collides with a box, try to push boxes
        if not robotCanMove:
            # Find which box is hit
            hitBoxes = [box for box in boxes if robotNext.spaces & box.spaces]
            if hitBoxes:
                # Build push chain in direction
                pushChain = []
                def collectPushChain(startBoxes, visited):
                    result = []
                    for box in startBoxes:
                        if box in visited:
                            continue
                        visited.add(box)
                        result.append(box)
                        nextPos = {(x + dx, y + dy) for (x, y) in box.spaces}
                        nextBoxes = [b for b in boxes if b is not box and nextPos & b.spaces]
                        result.extend(collectPushChain(nextBoxes, visited))
                    return result

                hitBoxes = [box for box in boxes if robotNext.spaces & box.spaces]
                pushChain = collectPushChain(hitBoxes, set())

                if any(collides(box, None, dx, dy, mapLines) for box in pushChain):
                    robotCanMove = False
                    pushPositions.clear()
                else:
                    robotCanMove = True
                    pushPositions = pushChain
        # Move all boxes forward in reverse order
        if robotCanMove and pushPositions:
            for box in reversed(pushPositions):
                boxes.remove(box)
                box.move(dx, dy)
                boxes.add(box)
        # Move robot
        if robotCanMove:
            robot.move(dx, dy)

    writeMap(mapLines, robot, boxes)
    gpsSum = sum(100 * min(y for x, y in box.spaces) + min(x for x, y in box.spaces) for box in boxes)
    return gpsSum

def interactiveWideWarehouse(mapLines):

    def get_arrow_key():
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch1 = sys.stdin.read(1)
            if ch1 == '\x1b':  # Arrow keys start with ESC
                ch2 = sys.stdin.read(1)
                if ch2 == '[':
                    ch3 = sys.stdin.read(1)
                    if ch3 == 'A':
                        return '^'  # Up
                    elif ch3 == 'B':
                        return 'v'  # Down
                    elif ch3 == 'C':
                        return '>'  # Right
                    elif ch3 == 'D':
                        return '<'  # Left
            return None
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

    height = len(mapLines)
    width = len(mapLines[0])
    boxes = set()
    robot = None
    for y, row in enumerate(mapLines):
        x = 0
        while x < width:
            if row[x:x+2] == "[]":
                boxes.add(Box(x, y))
                x += 2
            elif row[x] == "@":
                robot = Robot(x, y)
                x += 1
            else:
                x += 1
    dirMap = {'^': (0, -1), 'v': (0, 1), '<': (-1, 0), '>': (1, 0)}
    print("Use arrow keys to move. Press 'q' to quit.")
    while True:
        writeMap(mapLines, robot, boxes)
        move = get_arrow_key()
        if move is None:
            ch = sys.stdin.read(1)
            if ch == 'q':
                break
            else:
                continue
        dx, dy = dirMap[move]
        robotNext = Robot(min(x for x, y in robot.spaces) + dx, min(y for x, y in robot.spaces) + dy)
        robotCanMove = not collides(robotNext, boxes, 0, 0, mapLines)
        pushPositions = []
        if not robotCanMove:
            hitBoxes = [box for box in boxes if robotNext.spaces & box.spaces]
            if hitBoxes:
                # Build push chain in direction
                pushChain = []
                def collectPushChain(startBoxes, visited):
                    result = []
                    for box in startBoxes:
                        if box in visited:
                            continue
                        visited.add(box)
                        result.append(box)
                        nextPos = {(x + dx, y + dy) for (x, y) in box.spaces}
                        nextBoxes = [b for b in boxes if b is not box and nextPos & b.spaces]
                        result.extend(collectPushChain(nextBoxes, visited))
                    return result

                hitBoxes = [box for box in boxes if robotNext.spaces & box.spaces]
                pushChain = collectPushChain(hitBoxes, set())
                if any(collides(box, None, dx, dy, mapLines) for box in pushChain):
                    robotCanMove = False
                    pushPositions.clear()
                else:
                    robotCanMove = True
                    pushPositions = pushChain
        if robotCanMove and pushPositions:
            for box in reversed(pushPositions):
                boxes.remove(box)
                box.move(dx, dy)
                boxes.add(box)
        if robotCanMove:
            robot.move(dx, dy)

mapLines, moves = load()
scaledMap = scaleMap(mapLines)
gpsSum = simulateWideWarehouse(scaledMap, moves)
# interactiveWideWarehouse(scaledMap)
print(gpsSum)