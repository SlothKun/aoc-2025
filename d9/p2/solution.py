#!/usr/bin/env python3
import itertools

redTiles=[]
contiLine = {'v':[],'h':[]}

biggestArea=0
with open("testinput", "r") as iFile:
    for l in iFile:
        redTiles.append(tuple(int(c) for c in l.strip().split(",")))

# Get mat line and col by sorting and getting the last value
redTiles = sorted(redTiles, key=lambda x: (x[0], x[1]))
maxLine = redTiles[-1][0]
maxCol = redTiles[-1][1]

# Generate continuous line
for tilePair in itertools.combinations(redTiles, 2):
    if (tilePair[0][0] == tilePair[1][0]) ^ (tilePair[0][1] == tilePair[1][1]): # If Coor on the same line OR Column (NOT both)
        if (tilePair[0][0] == tilePair[1][0]):
            contiLine['v'].append(tilePair) # Register it as vertical line
        else:
            contiLine['h'].append(tilePair) # Register it as horizontal line

print(contiLine)

for tilePair in itertools.combinations(redTiles, 2):
    pairArea = abs((tilePair[0][0]-tilePair[1][0])+1)*abs((tilePair[0][1]-tilePair[1][1])+1)
    if pairArea > biggestArea: # Check only if it's worth checking
        biggestArea = pairArea

print(biggestArea)
