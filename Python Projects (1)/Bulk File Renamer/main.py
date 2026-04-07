import tkinter as tk
from tkinter import filedialog, messagebox
import os

def select_folder():
    folder = filedialog.askdirectory()
    folder_entry.delete(0, tk.END)
    folder_entry.insert(0, folder)

def rename_files():
    folder = folder_entry.get()
    prefix = prefix_entry.get()
    
    if not folder or not prefix:
        messagebox.showwarning("Input Error", "Please provide both folder and prefix")
        return
    
    files = os.listdir(folder)
    for i, file in enumerate(files, 1):
        ext = os.path.splitext(file)[1]
        os.rename(os.path.join(folder, file), os.path.join(folder, f"{prefix}_{i}{ext}"))
    
    messagebox.showinfo("Success", "Files renamed successfully!")

# GUI
root = tk.Tk()
root.title("Bulk File Renamer")

tk.Label(root, text="Select Folder:").pack(pady=5)
folder_entry = tk.Entry(root, width=50)
folder_entry.pack(pady=5)
tk.Button(root, text="Browse", command=select_folder).pack(pady=5)

tk.Label(root, text="Enter Prefix for Files:").pack(pady=5)
prefix_entry = tk.Entry(root, width=20)
prefix_entry.pack(pady=5)

tk.Button(root, text="Rename Files", command=rename_files).pack(pady=10)

root.mainloop()
