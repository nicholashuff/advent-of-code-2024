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
    dirs = [(1,0),(0,1),(-1,0),(0,-1)]
    heap = []
    heapq.heappush(heap, (0, start[0], start[1], 0))
    visited = {}
    while heap:
        score, x, y, d = heapq.heappop(heap)
        if (x, y) == end:
            return score, visited
        key = (x, y, d)
        if key in visited and visited[key] <= score:
            continue
        visited[key] = score
        dx, dy = dirs[d]
        nx, ny = x + dx, y + dy
        if 0 <= nx < width and 0 <= ny < height and mapLines[ny][nx] != '#':
            heapq.heappush(heap, (score + 1, nx, ny, d))
        nd = (d - 1) % 4
        heapq.heappush(heap, (score + 1000, x, y, nd))
        nd = (d + 1) % 4
        heapq.heappush(heap, (score + 1000, x, y, nd))
    return -1, visited

def findBestPathTiles(mapLines, minScore, visited):
    # print(visited)
    height = len(mapLines)
    width = len(mapLines[0])
    dirs = [(1,0),(0,1),(-1,0),(0,-1)]
    # Find all (x, y, d) with minScore
    endStates = [(x, y, d) for (x, y, d), s in visited.items() if s == minScore]
    queue = list(endStates)
    pathTiles = set()
    seen = set(queue)
    while queue:
        x, y, d = queue.pop()
        pathTiles.add((x, y))
        s = visited[(x, y, d)]
        # Try reverse moves
        # 1. Came from forward
        dx, dy = dirs[d]
        px, py = x - dx, y - dy
        if 0 <= px < width and 0 <= py < height and mapLines[py][px] != '#':
            prev = (px, py, d)
            if prev in visited and visited[prev] == s - 1 and prev not in seen:
                queue.append(prev)
                seen.add(prev)
        # 2. Came from rotate left
        pd = (d + 1) % 4
        prev = (x, y, pd)
        if prev in visited and visited[prev] == s - 1000 and prev not in seen:
            queue.append(prev)
            seen.add(prev)
        # 3. Came from rotate right
        pd = (d - 1) % 4
        prev = (x, y, pd)
        if prev in visited and visited[prev] == s - 1000 and prev not in seen:
            queue.append(prev)
            seen.add(prev)
    return pathTiles

mapLines = load()
minScore, visited = simulateMaze(mapLines)
pathTiles = findBestPathTiles(mapLines, minScore, visited)
print(len(pathTiles))