# detecting squares

with open("./day03.txt") as file:
    grid = [list(line) for line in file.read().splitlines()]

rows = len(grid)
cols = len(grid[0])

def countSquares(i, j):
    if grid[i][j] == ".":
        return 0 
    print("NEW CALL for #")

    squaresFound = 0
    row = i + 1
    col = j + 1

    while row < rows and col < cols:
        print(i, j, ":", row, col, ":", rows, cols)
        if grid[i][col] == "#" and grid[row][j] == "#" and grid[row][col] == "#":
            squaresFound += 1
        row+=1
        col+=1
        

    return squaresFound


count = 0

for i in range(rows):

    for j in range(cols):
        # print(grid[i][j], end="")
        count += countSquares(i, j)

    # print()

print("\nResult:", count)

    
    