colours = "roygbv"
n = len(colours)    # length of colours
order = ['r', 'v', 'b', 'g', 'y', 'o']  # The order the list needs to be in so that the longest distance is achieved every time

#   If there is no comment on a line check part 1, the explanation will be there

def distance(program):
    pos = 0 
    total = 0
    for char in program:
        new_pos = colours.index(char)
        total += ((new_pos - pos) % n) or n
        pos = new_pos
    return total

with open ("input.txt") as f:
    data = f.read().strip()

sorted_txt = sorted(data, key=order.index)  # Sorted function will sort the list 'data' key=order.index orders it by the index of the list order
print(f'The distance travelled is: {distance(sorted_txt)}')