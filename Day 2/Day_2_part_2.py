colours = "roygbv"
n = len(colours)
order = ['r', 'v', 'b', 'g', 'y', 'o']

def distance(program):
    pos = 0 
    total = 0
    for ch in program:
        new_pos = colours.index(ch)
        total += ((new_pos - pos) % n) or n
        pos = new_pos
    return total

with open ("input.txt") as f:
    data = f.read().strip()

best = sorted(data, key=order.index)
print(distance(best))