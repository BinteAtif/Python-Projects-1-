import tkinter as tk

count = 0

def increment():
    global count
    count += 1
    label.config(text=str(count))

def decrement():
    global count
    count -= 1
    label.config(text=str(count))

def reset():
    global count
    count = 0
    label.config(text=str(count))

# GUI
root = tk.Tk()
root.title("Counter App")

label = tk.Label(root, text=str(count), font=("Helvetica", 50))
label.pack(pady=20)

frame = tk.Frame(root)
frame.pack()

tk.Button(frame, text="+", width=5, command=increment).grid(row=0, column=0, padx=5)
tk.Button(frame, text="-", width=5, command=decrement).grid(row=0, column=1, padx=5)
tk.Button(frame, text="Reset", width=5, command=reset).grid(row=0, column=2, padx=5)

root.mainloop()
