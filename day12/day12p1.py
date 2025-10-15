from collections import deque

def load():
    with open("day12/day12.txt") as f:
        return [list(line.strip()) for line in f if line.strip()]

def neighbors(x, y, rows, cols):
    directions = {
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1),
    }

    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        if 0 <= nx < rows and 0 <= ny < cols:
            yield nx, ny

def regionAreaAndPerimeter(grid, x, y, visited):
    plant = grid[x][y]
    q = deque()
    q.append((x, y))
    visited.add((x, y))
    area = 0
    perimeter = 0
    rows, cols = len(grid), len(grid[0])
    while q:
        cx, cy = q.popleft()
        area += 1
        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < rows and 0 <= ny < cols:
                if grid[nx][ny] == plant:
                    if (nx, ny) not in visited:
                        visited.add((nx, ny))
                        q.append((nx, ny))
                else:
                    perimeter += 1
            else:
                perimeter += 1
    return area, perimeter

def totalFencePrice(grid):
    visited = set()
    total = 0
    rows, cols = len(grid), len(grid[0])
    for x in range(rows):
        for y in range(cols):
            if (x, y) not in visited:
                area, perimeter = regionAreaAndPerimeter(grid, x, y, visited)
                total += area * perimeter
    return total

grid = load()
total = totalFencePrice(grid)
print(total)