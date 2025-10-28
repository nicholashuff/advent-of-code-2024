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

def secondsToEasterEgg(robots, width=101, height=103, maxSeconds=9000):
    minProduct = 99999999999999999
    minSecond = None
    centerX = width // 2
    centerY = height // 2
    for second in range(maxSeconds + 1):
        quadrants = [0, 0, 0, 0]
        for px, py, vx, vy in robots:
            nx = (px + vx * second) % width
            ny = (py + vy * second) % height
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
        product = quadrants[0] * quadrants[1] * quadrants[2] * quadrants[3]
        if product < minProduct:
            minProduct = product
            minSecond = second
        
    return minSecond

robots = load()
second = secondsToEasterEgg(robots)
print(second)