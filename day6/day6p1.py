def writeOutput(data):
    file_path = "day6/day6_output.txt"

    with open(file_path, 'w') as file:
        for sublist in data:
            line = "".join(item for item in sublist)
            file.write(line + '\n')

def getTotalPositions(room):
    rows = len(room)
    cols = len(room[0])
    guard = "^"
    obstacle = "#"
    explored = "X"

    def getInitialPos():
        for x in range(rows):
            for y in range(cols):
                if room[y][x] == guard:
                    return x, y
                
    def turnRight(dx, dy):
        newDx = dy * -1
        newDy = dx
        return newDx, newDy
                
    x, y = getInitialPos()
    dy = -1
    dx = 0

    while True:
        room[y][x] = explored
        if not ((0 <= x + dx < rows) and (0 <= y + dy < cols)):
            break
        nextSquare = room[y + dy][x + dx]
        if nextSquare == obstacle:
            dx, dy = turnRight(dx, dy)
        x += dx
        y += dy

    writeOutput(room)
    flattend = [pos for row in room for pos in row]
    return flattend.count(explored)
    

def load():
    room = []
    with open('day6/day6.txt', 'r') as file:
        for line in file:
            room.append(list(line.strip()))
    return room

room = load()
totalPositions = getTotalPositions(room)
print(totalPositions)