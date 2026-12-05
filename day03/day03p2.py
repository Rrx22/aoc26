# detecting diagonal squares

with open("./day03.txt") as file:
    grid = [list(line) for line in file.read().splitlines()]

rows = len(grid)
cols = len(grid[0])

def mapAllTrees():
    hashes = set()
    for row in range(rows):
        for col in range(cols):
            print(grid[row][col], end="")
            if grid[row][col] == "#":
                hashes.add((row, col))
        print()
    return hashes

trees = mapAllTrees()

squares = set()
def performTreeSquareAnalysis(tree, otherTree):
    rowDiff = otherTree[0] - tree[0]
    colDiff = otherTree[1] - tree[1]

    expectedPoint3Row = tree[0] + colDiff #tree row + colDiff. dont ask
    expectedPoint3Col = tree[1] - rowDiff #tree row - rowDiff. please dont ask
    expectedPoint3 = (expectedPoint3Row, expectedPoint3Col)

    expectedPoint4Row = otherTree[0] + colDiff #...
    expectedPoint4Col = otherTree[1] - rowDiff #... yeah yeah
    expectedPoint4 = (expectedPoint4Row, expectedPoint4Col)

    if expectedPoint3 in trees and expectedPoint4 in trees:
        squares.add(
            #frozenset ignores order, so the same four corners always make the same value
            frozenset((tree, otherTree, expectedPoint3, expectedPoint4))
            )
    
for tree in trees:
    for otherTree in trees:
        if tree == otherTree:
            continue
        performTreeSquareAnalysis(tree, otherTree)

        
print("Result:", len(squares))    