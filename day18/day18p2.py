from collections import deque

def load():
    with open("day18/day18.txt") as file:
        lines = [line.rstrip('\n') for line in file]
    coords = []
    for line in lines:
        x, y = map(int, line.split(","))
        coords.append((x, y))
    return coords

def buildGrid(corrupted, size=71):
    grid = [[False for _ in range(size)] for _ in range(size)]
    for x, y in corrupted:
        if 0 <= x < size and 0 <= y < size:
            grid[y][x] = True
    return grid

def bfs(grid, size=71):
    queue = deque()
    visited = set()
    queue.append((0, 0, 0))  # x, y, steps
    visited.add((0, 0))
    while queue:
        x, y, steps = queue.popleft()
        if (x, y) == (size-1, size-1):
            return True
        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < size and 0 <= ny < size and not grid[ny][nx] and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append((nx, ny, steps+1))
    return False

def findCoords(corrupted):
    finalGrid = [['.' for _ in range(70 + 1)] for _ in range(70 + 1)]

    low = 0
    high = len(corrupted) - 1
    blockingIndex = -1

    while low <= high:
        mid = (low + high) // 2
        finalGrid = [[False for _ in range(70 + 1)] for _ in range(70 + 1)]

        for i in range(mid + 1):
            x, y = corrupted[i]
            finalGrid[y][x] = '#'

        if bfs(finalGrid):
            low = mid + 1
        else:
            blockingIndex = mid
            high = mid - 1

    if blockingIndex != -1:
        return corrupted[blockingIndex]

corrupted = load()
coords = findCoords(corrupted)
print(coords)