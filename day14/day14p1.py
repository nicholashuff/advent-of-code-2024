import re

def load():
    robots = []
    with open("day14/day14.txt") as f:
        for line in f:
            m = re.match(r"p=(-?\d+),(-?\d+) v=(-?\d+),(-?\d+)", line.strip())
            if m:
                px, py, vx, vy = map(int, m.groups())
                robots.append((px, py, vx, vy))
    return robots

def safetyFactor(robots, width=101, height=103, seconds=100):
    centerX = width // 2
    centerY = height // 2
    quadrants = [0, 0, 0, 0]
    for px, py, vx, vy in robots:
        nx = (px + vx * seconds) % width
        ny = (py + vy * seconds) % height
        if nx == centerX or ny == centerY:
            continue
        if nx < centerX and ny < centerY:
            quadrants[0] += 1  # top-left
        elif nx > centerX and ny < centerY:
            quadrants[1] += 1  # top-right
        elif nx < centerX and ny > centerY:
            quadrants[2] += 1  # bottom-left
        elif nx > centerX and ny > centerY:
            quadrants[3] += 1  # bottom-right
    return quadrants[0] * quadrants[1] * quadrants[2] * quadrants[3]

robots = load()
factor = safetyFactor(robots)
print(factor)