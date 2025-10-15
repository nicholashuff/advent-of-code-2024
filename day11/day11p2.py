from collections import Counter

def applyStoneRulesCounter(stoneCounts):
    nextCounts = Counter()
    for countType, count in stoneCounts.items():
        n = int(countType)
        if n == 0:
            nextCounts["1"] += count
        elif len(countType) % 2 == 0:
            mid = len(countType) // 2
            left = countType[:mid].lstrip("0") or "0"
            right = countType[mid:].lstrip("0") or "0"
            nextCounts[left] += count
            nextCounts[right] += count
        else:
            newN = str(n * 2024)
            nextCounts[newN] += count
    return nextCounts

def load():
    with open('day11/day11.txt', 'r') as file:
        stones = file.read().strip().split()
        return Counter(stones)

def countStonesAfterBlinks(stoneCounts, blinks):
    for x in range(blinks):
        stoneCounts = applyStoneRulesCounter(stoneCounts)
    return sum(stoneCounts.values())

stoneCounts = load()
total = countStonesAfterBlinks(stoneCounts, 75)
print(total)