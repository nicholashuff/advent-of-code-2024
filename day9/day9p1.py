def buildDeskRepresentation(disk):
    segments = []
    for i in range(0, len(disk), 2):
        file = int(disk[i]) 
        free = int(disk[i + 1]) if i + 1 < len(disk) else 0
        segments.append(("file", file))
        if free > 0:
            segments.append(("free", free))

    mem = []
    fileId = 0
    for type, length in segments:
        if type == "file":
            mem.extend([fileId] * length)
            fileId += 1
        else:
            mem.extend(["."] * length)

    # print(mem)
    return mem

def swap(disk, i, j):
    disk[i], disk[j] = disk[j], disk[i]

def compactDisk(disk):
    i = 0
    j = len(disk) - 1
    while i < j:
        while i < len(disk) and disk[i] != ".":
            i += 1
        while j >= 0 and disk[j] == ".":
            j -= 1
        if i < j:
            swap(disk, i, j)
    

def calcChecksum(disk):
    checksum = 0
    for i in range(len(disk)):
        if disk[i] != ".":
            checksum += i * disk[i]

    return checksum

def load():
    with open("day9/day9.txt", "r") as file:
        disk = file.read().strip()

    return disk

diskList = load()
disk = buildDeskRepresentation(diskList)
compactDisk(disk)
checksum = calcChecksum(disk)
print(checksum)
