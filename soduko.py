import tkinter as tk
from tkinter import messagebox

# Backtracking Sudoku Solver
def is_valid(board, row, col, num):
    # Check row
    for x in range(9):
        if board[row][x] == num:
            return False

    # Check column
    for x in range(9):
        if board[x][col] == num:
            return False

    # Check 3x3 box
    start_row = row - row % 3
    start_col = col - col % 3

    for i in range(3):
        for j in range(3):
            if board[start_row + i][start_col + j] == num:
                return False

    return True

def solve(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                for num in range(1, 10):
                    if is_valid(board, row, col, num):
                        board[row][col] = num

                        if solve(board):
                            return True

                        board[row][col] = 0

                return False

    return True

def solve_sudoku():
    board = []

    try:
        for i in range(9):
            row = []
            for j in range(9):
                value = entries[i][j].get()

                if value == "":
                    row.append(0)
                else:
                    row.append(int(value))

            board.append(row)

        if solve(board):
            for i in range(9):
                for j in range(9):
                    entries[i][j].delete(0, tk.END)
                    entries[i][j].insert(0, str(board[i][j]))

            messagebox.showinfo("Success", "Sudoku Solved!")
        else:
            messagebox.showerror("Error", "No solution exists!")

    except ValueError:
        messagebox.showerror("Error", "Enter only numbers 1-9")

def clear_board():
    for i in range(9):
        for j in range(9):
            entries[i][j].delete(0, tk.END)

# GUI
root = tk.Tk()
root.title("Sudoku Solver")
root.geometry("500x600")

entries = []

for i in range(9):
    row_entries = []

    for j in range(9):
        e = tk.Entry(root, width=3, font=("Arial", 18), justify="center")
        e.grid(row=i, column=j, padx=2, pady=2)

        row_entries.append(e)

    entries.append(row_entries)

solve_btn = tk.Button(
    root,
    text="Solve Sudoku",
    command=solve_sudoku,
    bg="lightgreen",
    font=("Arial", 12)
)
solve_btn.grid(row=10, column=0, columnspan=4, pady=20)

clear_btn = tk.Button(
    root,
    text="Clear",
    command=clear_board,
    bg="lightcoral",
    font=("Arial", 12)
)
clear_btn.grid(row=10, column=5, columnspan=4, pady=20)

root.mainloop()