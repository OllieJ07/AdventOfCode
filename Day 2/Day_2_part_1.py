colours = "roygbv"  # all of the colours in order
n = len(colours)    # length of the list of colours

def distance(known):
    pos = 0 # current position
    total = 0   # total distance travelled
    for char in known:  # looping through every character in known (which is data as given to the function in line 16)
        new_pos = colours.index(char)   # new_pos is the position of the character that the code is about to move to, index function finds the index of the char in colours
        total += ((new_pos - pos) % n) or n # new_pos - pos is the gap between the current position and the next position (can be negative), % n wraps it into the range
        #   0 to 5, in Python specifically % will always return a non negative integer. the bit 'or n' is incase the result is 0. so if the result is 0 then it defaults to 6 
        # The result is then added on to total
        pos = new_pos   # updates the current position to where you have just moved to 
    return total    # hands back the final distance

with open ("input.txt") as f:
    data = f.read().strip()                         

print(f'The distance travelled is: {distance(data)}')