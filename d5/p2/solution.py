#!/usr/bin/env python3

freshRange = []
freshIDSum = 0
# Parse Input
with open("input", 'r') as iFile:
    for line in iFile:
        line = line.strip()
        if line == "":
            break
        else:
            nbRange = line.split("-")
            freshRange.append((int(nbRange[0]), int(nbRange[1])))

# Sort ingredient and freshrange
freshRange.sort()

print(freshRange)

rIdx = 0
while rIdx != len(freshRange)-1:
    rangeModified = False
    cRange = freshRange[rIdx]
    nRange = freshRange[rIdx+1]
    print(cRange)
    print(nRange)
    if cRange[0] <= nRange[0] <=cRange[1] and nRange[1] >= cRange[1]: # [ < ] >
        newRange = (cRange[0], nRange[1])
        rangeModified = True
    elif nRange[0] <= cRange[0] and cRange[0] <= nRange[1] <=cRange[1]: # < [ > ]
        newRange = (nRange[0], cRange[1])
        rangeModified = True
    elif nRange[0] <= cRange[0] and nRange[1] >= cRange[1]: # < [  ] >
        newRange = (nRange[0], nRange[1])
        rangeModified = True
    elif nRange[0] >= cRange[0] and nRange[1] <= cRange[1]: # [ < > ]
        newRange = (cRange[0], cRange[1])
        rangeModified = True

    if rangeModified:
        freshRange.pop(rIdx) # remove cRange
        freshRange.pop(rIdx) # remove nRange (same ID because all the list shifted after the first deletion)
        freshRange.insert(rIdx, newRange) # Add newRange at the beginning
    else:
        rIdx += 1 # go to the next id

for r in freshRange:
    freshIDSum += r[1]-r[0]+1

print(freshRange)

print(f"Solution : {freshIDSum}")
