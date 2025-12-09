#!/usr/bin/env python3
import itertools

allTiles=[]
biggestArea=0
with open("input", "r") as iFile:
    for l in iFile:
        allTiles.append(tuple(int(c) for c in l.strip().split(",")))

for tilePair in itertools.combinations(allTiles, 2):
    pairArea = abs((tilePair[0][0]-tilePair[1][0])+1)*abs((tilePair[0][1]-tilePair[1][1])+1)
    if pairArea > biggestArea:
        biggestArea = pairArea

print(biggestArea)
