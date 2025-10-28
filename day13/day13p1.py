import re

def parseInput(filename):
    machines = []
    with open(filename) as f:
        lines = [line.strip() for line in f if line.strip()]
    for i in range(0, len(lines), 3):
        a = list(map(int, re.findall(r'X\+(\d+), Y\+(\d+)', lines[i])[0]))
        b = list(map(int, re.findall(r'X\+(\d+), Y\+(\d+)', lines[i+1])[0]))
        p = list(map(int, re.findall(r'X=(\d+), Y=(\d+)', lines[i+2])[0]))
        machines.append((a, b, p))
    return machines

def minTokens(machines):
    total = 0
    for (ax, ay), (bx, by), (px, py) in machines:
        min = None
        for a in range(0, 101):
            for b in range(0, 101):
                if a * ax + b * bx == px and a * ay + b * by == py:
                    cost = a * 3 + b * 1
                    if min is None or cost < min:
                        min = cost
        if min is not None:
            total += min
    return total

machines = parseInput("day13/day13.txt")
tokens = minTokens(machines)
print(tokens)