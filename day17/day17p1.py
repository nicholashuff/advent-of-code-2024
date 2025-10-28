def load():
    with open("day17/day17.txt") as file:
        lines = [line.rstrip('\n') for line in file]
    regA = regB = regC = 0
    program = []
    for line in lines:
        if line.startswith("Register A:"):
            regA = int(line.split(":")[1].strip())
        elif line.startswith("Register B:"):
            regB = int(line.split(":")[1].strip())
        elif line.startswith("Register C:"):
            regC = int(line.split(":")[1].strip())
        elif line.startswith("Program:"):
            program = [int(x) for x in line.split(":")[1].replace(",", " ").split()]
    return regA, regB, regC, program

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

def simulateProgram(regA, regB, regC, program):
    ip = 0
    output = []
    while ip < len(program):
        opcode = program[ip]
        operand = program[ip+1] if ip+1 < len(program) else 0
        if opcode == 0:  # adv
            denom = comboValue(operand, regA, regB, regC)
            denom = 2 ** denom
            regA = int(regA // denom)
            ip += 2
        elif opcode == 1:  # bxl
            regB = regB ^ operand
            ip += 2
        elif opcode == 2:  # bst
            regB = comboValue(operand, regA, regB, regC) % 8
            ip += 2
        elif opcode == 3:  # jnz
            if regA != 0:
                ip = operand
            else:
                ip += 2
        elif opcode == 4:  # bxc
            regB = regB ^ regC
            ip += 2
        elif opcode == 5:  # out
            val = comboValue(operand, regA, regB, regC) % 8
            output.append(str(val))
            ip += 2
        elif opcode == 6:  # bdv
            denom = comboValue(operand, regA, regB, regC)
            denom = 2 ** denom
            regB = int(regA // denom)
            ip += 2
        elif opcode == 7:  # cdv
            denom = comboValue(operand, regA, regB, regC)
            denom = 2 ** denom
            regC = int(regA // denom)
            ip += 2
        else:
            break
    return ",".join(output)

regA, regB, regC, program = load()
result = simulateProgram(regA, regB, regC, program)
print(result)