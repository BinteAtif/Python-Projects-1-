import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"],
}

def organize_files():
    folder_path = filedialog.askdirectory()
    if not folder_path:
        return

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if os.path.isfile(file_path):
            _, ext = os.path.splitext(filename)
            ext = ext.lower()

            for folder, extensions in FILE_TYPES.items():
                if ext in extensions:
                    target_folder = os.path.join(folder_path, folder)
                    os.makedirs(target_folder, exist_ok=True)
                    shutil.move(file_path, os.path.join(target_folder, filename))
                    break

    messagebox.showinfo("Success", "Files have been organized.")

# ---- Tkinter UI ----
root = tk.Tk()
root.title("File Organizer")
root.geometry("300x150")

label = tk.Label(root, text="Simple File Organizer", font=("Arial", 12))
label.pack(pady=10)

button = tk.Button(root, text="Select Folder & Organize", command=organize_files)
button.pack(pady=20)

root.mainloop()
