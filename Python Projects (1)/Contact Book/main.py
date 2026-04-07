import tkinter as tk
from tkinter import messagebox

contacts = {}  # Store contacts as dictionary

# Functions
def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()
    if not name or not phone:
        messagebox.showwarning("Input Error", "Please fill both fields")
        return
    contacts[name] = phone
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    update_listbox()

def update_listbox():
    contact_listbox.delete(0, tk.END)
    for name, phone in contacts.items():
        contact_listbox.insert(tk.END, f"{name}: {phone}")

def delete_contact():
    selected = contact_listbox.curselection()
    if selected:
        item = contact_listbox.get(selected)
        name = item.split(":")[0]
        contacts.pop(name)
        update_listbox()
    else:
        messagebox.showwarning("Select Contact", "Please select a contact to delete")

# GUI
root = tk.Tk()
root.title("Contact Book")

tk.Label(root, text="Name:").grid(row=0, column=0, padx=5, pady=5)
name_entry = tk.Entry(root)
name_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(root, text="Phone:").grid(row=1, column=0, padx=5, pady=5)
phone_entry = tk.Entry(root)
phone_entry.grid(row=1, column=1, padx=5, pady=5)

tk.Button(root, text="Add Contact", command=add_contact).grid(row=2, column=0, columnspan=2, pady=5)
tk.Button(root, text="Delete Selected", command=delete_contact).grid(row=3, column=0, columnspan=2, pady=5)

contact_listbox = tk.Listbox(root, width=30)
contact_listbox.grid(row=4, column=0, columnspan=2, padx=5, pady=5)

root.mainloop()
