import csv

def count_squares(file, target='#'):
    with open (file, mode='r', newline='') as file:
        grid = [[cell.strip() for cell in row] for row in csv.reader(file) if row]
    """The line above: 
       'cell.strip() for cell in row' strips the whitespace off each cell
       for row in ... if row skips the empty rows
       result of this is a grid where grid[r][c] is the character at row r, column c"""
    rows = len(grid)
    if rows == 0:
        return 0    # counts the rows and if there are no rows then it ends the function by returning 0
    cols = len(grid[0]) # takes the width from the first row
    
    count = 0   # running total of squares
    max_size = min(rows, cols)  # largest square that can fit

    for size in range(2, max_size + 1): # tries every size square up to max_size + 1 as range is exclusive of the second parameter
        offset = size - 1   # the distance from one corner to the opposite corner 
        for r in range(rows - offset):  
            for c in range(cols - offset):  # tries every 'top left corner' - offset stops it from continuing off the page
                if (
                    grid[r][c] == target and
                    grid[r][c + offset] == target and
                    grid[r + offset][c] == target and
                    grid[r + offset][c + offset] == target
                ):  
                    count += 1  # checks that every corner of the square is a '#' and then adds 1 to the count if true
    #   loops until all characters are checked.
    return count    # returns the total number of squares

total = count_squares('input.csv')
print(f'Total squares found: {total}')