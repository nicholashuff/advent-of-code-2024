def countWords(grid):
    rows = len(grid)
    cols = len(grid[0])

    def checkForXMas(x, y): 
        leftToRight = False
        rightToLeft = False

        if (((x - 1 >= 0) and (y - 1 >= 0)) and ((x + 1 < rows) and (y + 1 < cols))):
            if grid[x - 1][y - 1] == "M" and grid[x + 1][y + 1] == "S":
                leftToRight = True
            if grid[x - 1][y - 1] == "S" and grid[x + 1][y + 1] == "M":
                leftToRight = True
                
            if grid[x - 1][y + 1] == "M" and grid[x + 1][y - 1] == "S":
                rightToLeft = True
            if grid[x - 1][y + 1] == "S" and grid[x + 1][y - 1] == "M":
                rightToLeft = True

        return rightToLeft and leftToRight
    
    count = 0
    for x in range(rows):
        for y in range(cols):
            if grid[x][y] == "A":
                if checkForXMas(x, y):
                    count += 1

    return count


def load():
    grid = []
    with open('day4/day4.txt', 'r') as file:
        for line in file:
            grid.append(list(line.strip()))
    return grid

grid = load()
count = countWords(grid)
print(count)