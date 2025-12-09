#!/usr/bin/env python3

solution=0
dial=50
mod=100

with open("../input", 'r') as inputFile:
    for l in inputFile:
        l = l.strip()
        direction, nb = l[0],int(l[1:])
        dial = ((dial-nb)%mod) if direction == "L" else ((dial+nb)%mod)
        solution += 1 if dial == 0 else 0

print("solution :", solution)
