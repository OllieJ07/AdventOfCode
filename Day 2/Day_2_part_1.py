colours = "roygbv"
n = len(colours)

def distance(known):
    pos = 0 
    total = 0
    for char in known:
        new_pos = colours.index(char)
        total += ((new_pos - pos) % n) or n
        pos = new_pos
    return total

with open ("input.txt") as f:
    data = f.read().strip()

print(distance(data))