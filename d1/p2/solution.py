#!/usr/bin/env python3

solution=0
dial=50
dialDiff=0
mod=100

with open("../input", 'r') as inputFile:
    for l in inputFile:
        l = l.strip()
        direction, nb = l[0],int(l[1:])
        nb = nb*-1 if direction == "L" else nb
        if direction == "L":
            result = abs((dial+nb)//mod)
            solution += result-1 if result > 0 and dial == 0 else result
            dial = (dial+nb)%mod
            solution += 1 if dial == 0 else 0
        else:
            solution += (dial+nb)//mod
            dial = (dial+nb)%mod

print("solution :", solution)
