import tkinter as tk
from tkinter import messagebox

# Countdown function
def start_timer():
    try:
        total_seconds = int(time_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")
        return
    countdown(total_seconds)

def countdown(seconds):
    if seconds >= 0:
        mins, secs = divmod(seconds, 60)
        timer_label.config(text=f"{mins:02d}:{secs:02d}")
        root.after(1000, countdown, seconds-1)
    else:
        messagebox.showinfo("Time's Up!", "Countdown Finished!")

# GUI setup
root = tk.Tk()
root.title("Countdown Timer")

tk.Label(root, text="Enter time in seconds:").pack()
time_entry = tk.Entry(root)
time_entry.pack()

tk.Button(root, text="Start Countdown", command=start_timer).pack()
timer_label = tk.Label(root, text="00:00", font=("Helvetica", 30))
timer_label.pack()

root.mainloop()
