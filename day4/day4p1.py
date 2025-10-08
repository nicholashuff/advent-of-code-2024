def countWords(grid):
    rows = len(grid)
    cols = len(grid[0])
    word = "XMAS"
    word_length = len(word)

    directions = [
        (0, 1), # up
        (-1, 1),# up left
        (-1, 0), # left
        (-1, -1),# down left
        (0, -1), # down
        (1, -1), # down right
        (1, 0), # right
        (1, 1) # up right
    ]

    def isValidWord(x, y, dx, dy):
        for i in range(word_length):
            newX = x + i * dx
            newY = y + i * dy

            if not (0 <= newX < rows and 0 <= newY < cols):
                return False
            
            if grid[newX][newY] != word[i]:
                return False
        return True
    
    count = 0
    for x in range(rows):
        for y in range(cols):
            for dx, dy in directions:
                if isValidWord(x, y, dx, dy):
                    count += 1

    return count


def load():
    processed = []
    with open('day4/day4.txt', 'r') as file:
        for line in file:
            processed.append(list(line.strip()))
    return processed

processed = load()
count = countWords(processed)
print(count)