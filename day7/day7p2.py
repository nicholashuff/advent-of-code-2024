def evaluate(numbers, target, current, depth):
    if depth == len(numbers):
        return current == target
    
    if current > target:
        return False
    
    if evaluate(numbers, target, current + numbers[depth], depth + 1):
        return True
    
    if evaluate(numbers, target, current * numbers[depth], depth + 1):
        return True
    
    if evaluate(numbers, target, int(str(current) + str(numbers[depth])), depth + 1):
        return True
    
    return False

def doesEvaluate(target, numbers):
    return evaluate(numbers, target, numbers[0], 1)

def getTotal(equations):
    total = 0
    
    for target, numbers in equations:
        if doesEvaluate(target, numbers):
            total += target

    return total

def load():
    with open("day7/day7.txt", "r") as file:
        lines = file.readlines()

    equations = []
    for line in lines:
        target, numbers = line.strip().split(":")
        target = int(target.strip())
        numbers = list(map(int, numbers.strip().split()))
        equations.append((target, numbers))
    return equations

equations = load()
total = getTotal(equations)
print(total)