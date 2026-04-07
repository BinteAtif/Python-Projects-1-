import tkinter as tk
import random

word = random.choice(["python","coding","developer"])
guessed = ["_"]*len(word)

def guess():
    ch = entry.get()
    for i,l in enumerate(word):
        if l == ch:
            guessed[i] = ch
    label.config(text=" ".join(guessed))
    entry.delete(0,tk.END)

root = tk.Tk()
label = tk.Label(root,text=" ".join(guessed),font=("Arial",20))
label.pack()
entry = tk.Entry(root)
entry.pack()
tk.Button(root,text="Guess",command=guess).pack()
root.mainloop()
