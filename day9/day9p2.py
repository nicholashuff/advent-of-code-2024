def buildDisk(diskList):
    segments = []
    for i in range(0, len(diskList), 2):
        file = int(diskList[i]) 
        free = int(diskList[i + 1]) if i + 1 < len(diskList) else 0
        segments.append(("file", file))
        if free > 0:
            segments.append(("free", free))

    disk = []
    files = []
    fileId = 0
    pos = 0
    for type, length in segments:
        if type == "file":
            disk.extend([fileId] * length)
            files.append((pos, length, fileId))
            pos += length
            fileId += 1
        else:
            disk.extend(["."] * length)
            pos += length

    freeSpace = []
    pos = 0
    while pos < len(disk):
        if disk[pos] == ".":
            start = pos
            while pos < len(disk) and disk[pos] == ".":
                pos += 1
            freeSpace.append((start, pos - start))
        pos += 1

    return disk, files, freeSpace

def swap(disk, i, j):
    disk[i], disk[j] = disk[j], disk[i]

def compactDisk(disk, files, freeSpace):
    numFiles = len(files)
    numSpace = len(freeSpace)
    for fileIndex in range((numFiles - 1), -1, -1):
        filePos, fileSize, id = files[fileIndex]
        for spaceIndex in range(numSpace):
            spacePos, spaceSize = freeSpace[spaceIndex]
            if spacePos < filePos and fileSize <= spaceSize:
                for i in range(fileSize):
                    disk[filePos + i] = "."
                    disk[spacePos + i] = id
                freeSpace[spaceIndex] = (spacePos + fileSize, spaceSize - fileSize)
                break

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
disk, files, freeSpace = buildDisk(diskList)
compactDisk(disk, files, freeSpace)
checksum = calcChecksum(disk)
print(checksum)
