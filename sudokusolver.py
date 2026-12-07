import numpy as np

def loadPuzzles(filename):
    puzzles = []
    euler = open("0096_sudoku.txt")
    with euler as file:
        rows = []
        for line in file:
            line = line.strip()
            if len(line) == 9 and line.isdigit():
                row = [int(digit) for digit in line]
                rows.append(row)
                if len(rows) == 9:
                    grid = np.array(rows)
                    puzzles.append(grid)
                    rows = []
    return puzzles

def empty(grid):
    for row in range(9):
        for col in range(9):
            if grid[row,col] == 0:
                return row, col
    return None

def valid(grid,number,row,col):
    for c in range(9):
        if grid[row,c] == number:
            return False
    for r in range(9):
        if grid[r,col] == number:
            return False
    bRow = (row//3)*3
    bCol = (col//3)*3
    for r in range(bRow,bRow + 3):
        for c in range(bCol,bCol+3):
            if grid[r,c] == number:
                return False
    return True

def solve(grid):
    position = empty(grid)
    if position is None:
        return True
    row, col = position
    for number in range(1,10):
        if valid(grid,number,row,col):
            grid[row,col] = number
            if solve(grid):
                return True
            grid[row,col] = 0
    return False

def TTL(grid):
    number = (grid[0,0]*100+grid[0,1]*10+grid[0,2])
    return number

def solveAll(puzzles):
    total = 0
    for i in range(len(puzzles)):
        grid = puzzles[i].copy()
        if solve(grid):
            number = TTL(grid)
            total += number
            print("Puzzle",i + 1,"has been solved.")
            print("3 top-left sum:",number)
            print()
        else:
            print("Puzzle",i + 1,"could not be solved.")
            return None
    return total

def mainSudoku():
    print("       TO SOLVE OR NOT TO SOLVE SUDOKU?")
    print("     BASED ON PROJECT EULER #96: 50 SUDOKU PUZZLES")
    puzzles = loadPuzzles("0096_sudoku.txt")
    print()
    total = solveAll(puzzles)
    if total is not None:
        print("Final sum:",total)
        if total == 24702:
            print("Correct sum!")
        else:
            print("Incorrect, please check your sum.")
mainSudoku()

