#!/usr/bin/env python3

freshRange = []
ingredients = []
freshIngredients = 0

# Parse Input
with open("input", 'r') as iFile:
    ingredientId = False
    for line in iFile:
        line = line.strip()
        if line == "":
            ingredientId = True
        elif not ingredientId:
            nbRange = line.split("-")
            freshRange.append((int(nbRange[0]), int(nbRange[1])))
        else:
            ingredients.append(int(line))

# Sort ingredient and freshrange
ingredients.sort()
freshRange.sort()

print(ingredients)
print(freshRange)

for i in ingredients:
    # Remove fresh check if range has been exhausted
    print(i)
    while i > freshRange[0][1]:
        if len(freshRange) == 1:
            break
        else:
            freshRange.pop(0)

    for rng in freshRange:
        if rng[0] <= i <= rng[1]:
            freshIngredients+=1
            break

print(f"Solution : {freshIngredients}")
