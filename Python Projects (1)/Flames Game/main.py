import tkinter as tk
from tkinter import messagebox

def calculate_flames():
    name1 = entry1.get().lower().replace(" ", "")
    name2 = entry2.get().lower().replace(" ", "")

    for ch in name1[:]:
        if ch in name2:
            name1 = name1.replace(ch, "", 1)
            name2 = name2.replace(ch, "", 1)

    count = len(name1 + name2)
    flames = ["Friends", "Love", "Affection", "Marriage", "Enemy", "Siblings"]

    while len(flames) > 1:
        idx = (count % len(flames)) - 1
        flames = flames[idx+1:] + flames[:idx]

    result_label.config(text=f"Relationship: {flames[0]}")

root = tk.Tk()
root.title("FLAMES Game")

tk.Label(root, text="Name 1").pack()
entry1 = tk.Entry(root)
entry1.pack()

tk.Label(root, text="Name 2").pack()
entry2 = tk.Entry(root)
entry2.pack()

tk.Button(root, text="Calculate", command=calculate_flames).pack(pady=10)
result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()
