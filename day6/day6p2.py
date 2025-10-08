import copy

def writeOutput(data):
    file_path = "day6/day6p2_output.txt"

    with open(file_path, 'w') as file:
        for sublist in data:
            line = "".join(item for item in sublist)
            file.write(line + '\n')

def getNumPossibleInfiniteLoops(room, visited):
    rows = len(room)
    cols = len(room[0])
    guard = "^"
    obstacle = "#"

    def getInitialPos():
        for x in range(rows):
            for y in range(cols):
                if room[y][x] == guard:
                    return x, y
                
    initialPos = getInitialPos()
                
    def turnRight(dx, dy):
        newDx = dy * -1
        newDy = dx
        return newDx, newDy
    
    def causesLoop():
        guardStates = set()
        x, y = initialPos
        dy = -1
        dx = 0
        while True:
            state = ((x, y), (dx, dy))
            if state in guardStates:
                return True
            guardStates.add(state)

            if not ((0 <= x + dx < rows) and (0 <= y + dy < cols)):
                break
            nextSquare = room[y + dy][x + dx]
            if nextSquare == obstacle:
                dx, dy = turnRight(dx, dy)
            x += dx
            y += dy

        return False


    positions = []
    for pos in visited:
        if (room[pos[1]][pos[0]] == '#' or room[pos[1]][pos[0]] == '^'):
            continue
        room[pos[1]][pos[0]] = '#'
        if causesLoop():
            positions.append(pos)
        room[pos[1]][pos[0]] = '.'
        
    return positions
    

def load():
    room = []
    with open('day6/day6.txt', 'r') as file:
        for line in file:
            room.append(list(line.strip()))
    return room

def getVisited():
    room = []
    with open('day6/day6_output.txt', 'r') as file:
        for line in file:
            room.append(list(line.strip()))
    visited = set()
    for x in range(len(room)):
        for y in range(len(room[0])):
            if room[y][x] == 'X':
                visited.add((x, y))
    return visited

room = load()
visited = getVisited()
# print(visited)
positions = getNumPossibleInfiniteLoops(room, visited)
print(len(positions))