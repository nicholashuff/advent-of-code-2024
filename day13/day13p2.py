import re
from sympy import symbols, Eq, solve

def parseInput(filename):
    machines = []
    with open(filename) as f:
        lines = [line.strip() for line in f if line.strip()]
    for i in range(0, len(lines), 3):
        a = list(map(int, re.findall(r'X\+(\d+), Y\+(\d+)', lines[i])[0]))
        b = list(map(int, re.findall(r'X\+(\d+), Y\+(\d+)', lines[i+1])[0]))
        p = list(map(int, re.findall(r'X=(\d+), Y=(\d+)', lines[i+2])[0]))
        # Add the correction to prize coordinates
        p[0] += 10000000000000
        p[1] += 10000000000000
        machines.append((a, b, p))
    return machines

def minTokens(machines):
    total = 0
    for (ax, ay), (bx, by), (px, py) in machines:
        # Solve the system for integer solutions
        a, b = symbols('a b', integer=True)
        eq1 = Eq(a * ax + b * bx, px)
        eq2 = Eq(a * ay + b * by, py)
        sol = solve([eq1, eq2], (a, b), dict=True)
        min = None
        for s in sol:
            aval = s[a]
            bval = s[b]
            if aval >= 0 and bval >= 0:
                cost = aval * 3 + bval * 1
                if min is None or cost < min:
                    min = cost
        if min is not None:
            total += min
    return total

machines = parseInput("day13/day13.txt")
tokens = minTokens(machines)
print(tokens)