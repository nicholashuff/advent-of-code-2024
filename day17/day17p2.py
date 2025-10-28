def load():
    with open("day17/day17.txt") as file:
        lines = [line.rstrip('\n') for line in file]
    program = []
    for line in lines:
        if line.startswith("Program:"):
            program = [int(x) for x in line.split(":")[1].replace(",", " ").split()]
    return program

def comboValue(operand, regA, regB, regC):
    if operand <= 3:
        return operand
    elif operand == 4:
        return regA
    elif operand == 5:
        return regB
    elif operand == 6:
        return regC
    else:
        raise ValueError("Invalid combo operand")

def findSolution(target, answer, program):
    if not target:
        return answer
    for t in range(8):
        regA = (answer << 3) | t
        regB = 0
        regC = 0
        output = None
        for pointer in range(0, len(program) - 2, 2):
            opcode = program[pointer]
            operand = program[pointer + 1]
            if opcode == 1:
                regB ^= operand
            elif opcode == 2:
                regB = comboValue(operand, regA, regB, regC) % 8
            elif opcode == 4:
                regB ^= regC
            elif opcode == 5:
                output = comboValue(operand, regA, regB, regC) % 8
            elif opcode == 6:
                regB = regA >> comboValue(operand, regA, regB, regC)
            elif opcode == 7:
                regC = regA >> comboValue(operand, regA, regB, regC)

        if output == target[-1]:
            subResult = findSolution(target[:-1], regA, program)
            if subResult is not None:
                return subResult
    return None

program = load()
solution = findSolution(program, 0, program)
print(solution)
