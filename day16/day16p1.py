import heapq

def load():
    with open("day16/day16.txt") as file:
        lines = [line.rstrip('\n') for line in file]
    return lines

def findStartEnd(mapLines):
    for y, row in enumerate(mapLines):
        for x, c in enumerate(row):
            if c == 'S':
                start = (x, y)
            if c == 'E':
                end = (x, y)
    return start, end

def simulateMaze(mapLines):
    height = len(mapLines)
    width = len(mapLines[0])
    start, end = findStartEnd(mapLines)
    # Directions: 0=E,1=S,2=W,3=N
    dirs = [(1,0),(0,1),(-1,0),(0,-1)]
    # Priority queue: (score, x, y, dir)
    heap = []
    heapq.heappush(heap, (0, start[0], start[1], 0))  # Start facing East
    visited = {}
    while heap:
        score, x, y, d = heapq.heappop(heap)
        if (x, y) == end:
            return score
        key = (x, y, d)
        if key in visited and visited[key] <= score:
            continue
        visited[key] = score
        # Move forward
        dx, dy = dirs[d]
        nx, ny = x + dx, y + dy
        if 0 <= nx < width and 0 <= ny < height and mapLines[ny][nx] != '#':
            heapq.heappush(heap, (score + 1, nx, ny, d))
        # Rotate left
        nd = (d - 1) % 4
        heapq.heappush(heap, (score + 1000, x, y, nd))
        # Rotate right
        nd = (d + 1) % 4
        heapq.heappush(heap, (score + 1000, x, y, nd))
    return -1

mapLines = load()
result = simulateMaze(mapLines)
print(result)