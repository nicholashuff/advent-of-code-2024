def applyStoneRules(stones):
    nextStones = []
    for n in stones:
        if n == 0:
            nextStones.append(1)
        elif len(str(n)) % 2 == 0:
            s = str(n)
            mid = len(s) // 2
            left = int(s[:mid])
            right = int(s[mid:])
            nextStones.extend([left, right])
        else:
            nextStones.append(n * 2024)
    return nextStones

def load():
    with open('day11/day11.txt', 'r') as file:
        return list(map(int, file.read().strip().split()))

def countStonesAfterBlinks(stones, blinks):
    for x in range(blinks):
        stones = applyStoneRules(stones)
    return len(stones)

stones = load()
total = countStonesAfterBlinks(stones, 25)
print(total)