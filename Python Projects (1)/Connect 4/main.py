import tkinter as tk
from tkinter import messagebox

ROWS, COLS = 6, 7
turn = "Red"

board = [["" for _ in range(COLS)] for _ in range(ROWS)]

def drop_piece(col):
    global turn
    for row in reversed(range(ROWS)):
        if board[row][col] == "":
            board[row][col] = turn
            buttons[row][col].config(bg=turn.lower())
            if check_winner(row, col):
                messagebox.showinfo("Game Over", f"{turn} wins!")
                reset_board()
            turn = "Yellow" if turn == "Red" else "Red"
            break

def check_winner(r, c):
    color = board[r][c]
    # Check directions: horizontal, vertical, diagonals
    directions = [(0,1),(1,0),(1,1),(1,-1)]
    for dr, dc in directions:
        count = 1
        for i in [1,-1]:
            nr, nc = r, c
            while True:
                nr += dr*i
                nc += dc*i
                if 0 <= nr < ROWS and 0 <= nc < COLS and board[nr][nc] == color:
                    count += 1
                else:
                    break
        if count >= 4:
            return True
    return False

def reset_board():
    global board, turn
    board = [["" for _ in range(COLS)] for _ in range(ROWS)]
    for r in range(ROWS):
        for c in range(COLS):
            buttons[r][c].config(bg="SystemButtonFace")
    turn = "Red"

# GUI
root = tk.Tk()
root.title("Connect Four")

buttons = [[None for _ in range(COLS)] for _ in range(ROWS)]
for r in range(ROWS):
    for c in range(COLS):
        btn = tk.Button(root, width=6, height=3, command=lambda col=c: drop_piece(col))
        btn.grid(row=r, column=c)
        buttons[r][c] = btn

tk.Button(root, text="Reset Game", command=reset_board).grid(row=ROWS, column=0, columnspan=COLS, sticky="we")

root.mainloop()
