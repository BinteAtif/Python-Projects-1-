import tkinter as tk
from tkinter import messagebox

def search():
    try:
        target = int(target_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Enter a valid integer")
        return
    
    arr = sorted([int(x) for x in array_entry.get().split(",")])
    left, right = 0, len(arr) - 1
    found = False
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            found = True
            break
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    if found:
        result_label.config(text=f"{target} found at index {mid}")
    else:
        result_label.config(text=f"{target} not found")

root = tk.Tk()
root.title("Binary Search")

tk.Label(root, text="Enter sorted array (comma-separated):").pack()
array_entry = tk.Entry(root, width=40)
array_entry.pack()

tk.Label(root, text="Enter number to search:").pack()
target_entry = tk.Entry(root)
target_entry.pack()

tk.Button(root, text="Search", command=search).pack(pady=5)
result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()
