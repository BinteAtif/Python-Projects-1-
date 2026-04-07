import tkinter as tk
from plyer import notification
from tkinter import messagebox

def send_notification():
    title = title_entry.get()
    message = message_entry.get()
    
    if not title or not message:
        messagebox.showwarning("Input Error", "Please fill both fields")
        return
    
    notification.notify(
        title=title,
        message=message,
        timeout=10  # seconds
    )
    messagebox.showinfo("Notification Sent", "Your desktop notification was sent!")

# GUI
root = tk.Tk()
root.title("Desktop Notifier App")

tk.Label(root, text="Title:").pack(pady=5)
title_entry = tk.Entry(root, width=40)
title_entry.pack(pady=5)

tk.Label(root, text="Message:").pack(pady=5)
message_entry = tk.Entry(root, width=40)
message_entry.pack(pady=5)

tk.Button(root, text="Send Notification", command=send_notification).pack(pady=10)

root.mainloop()
