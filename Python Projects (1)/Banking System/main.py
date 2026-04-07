import tkinter as tk
from tkinter import messagebox
import sqlite3

# ---------------- DATABASE ----------------
conn = sqlite3.connect("banking_system.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    account_no INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    username TEXT UNIQUE,
    password TEXT,
    balance REAL
)
""")
conn.commit()

# ---------------- APP ----------------
class BankingSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Banking System")
        self.root.geometry("420x380")
        self.current_user = None
        self.show_login()

    # ---------------- LOGIN ----------------
    def show_login(self):
        self.clear()

        tk.Label(self.root, text="Banking System Login", font=("Arial", 18)).pack(pady=10)

        self.user_entry = tk.Entry(self.root)
        self.user_entry.pack(pady=5)
        self.user_entry.insert(0, "Username")

        self.pass_entry = tk.Entry(self.root, show="*")
        self.pass_entry.pack(pady=5)
        self.pass_entry.insert(0, "Password")

        tk.Button(self.root, text="Login", width=20, command=self.login).pack(pady=5)
        tk.Button(self.root, text="Create New Account", width=20, command=self.create_account).pack(pady=5)

    def login(self):
        u = self.user_entry.get()
        p = self.pass_entry.get()

        cur.execute("SELECT account_no FROM accounts WHERE username=? AND password=?", (u, p))
        user = cur.fetchone()

        if user:
            self.current_user = u
            self.show_dashboard()
        else:
            messagebox.showerror("Error", "Invalid login credentials")

    # ---------------- CREATE ACCOUNT ----------------
    def create_account(self):
        self.clear()

        tk.Label(self.root, text="Create Bank Account", font=("Arial", 18)).pack(pady=10)

        self.name_entry = tk.Entry(self.root)
        self.name_entry.pack(pady=5)
        self.name_entry.insert(0, "Full Name")

        self.new_user = tk.Entry(self.root)
        self.new_user.pack(pady=5)
        self.new_user.insert(0, "Username")

        self.new_pass = tk.Entry(self.root, show="*")
        self.new_pass.pack(pady=5)
        self.new_pass.insert(0, "Password")

        tk.Button(self.root, text="Create Account", width=20, command=self.save_account).pack(pady=5)
        tk.Button(self.root, text="Back", width=20, command=self.show_login).pack(pady=5)

    def save_account(self):
        try:
            cur.execute(
                "INSERT INTO accounts (name, username, password, balance) VALUES (?,?,?,?)",
                (self.name_entry.get(), self.new_user.get(), self.new_pass.get(), 0.0)
            )
            conn.commit()
            messagebox.showinfo("Success", "Bank account created successfully")
            self.show_login()
        except:
            messagebox.showerror("Error", "Username already exists")

    # ---------------- DASHBOARD ----------------
    def show_dashboard(self):
        self.clear()

        tk.Label(self.root, text="Customer Dashboard", font=("Arial", 18)).pack(pady=10)

        tk.Button(self.root, text="View Account Details", width=25, command=self.view_account).pack(pady=5)
        tk.Button(self.root, text="Deposit Money", width=25, command=self.deposit_money).pack(pady=5)
        tk.Button(self.root, text="Withdraw Money", width=25, command=self.withdraw_money).pack(pady=5)
        tk.Button(self.root, text="Logout", width=25, command=self.show_login).pack(pady=10)

    # ---------------- ACCOUNT DETAILS ----------------
    def view_account(self):
        cur.execute("SELECT account_no, name, balance FROM accounts WHERE username=?", (self.current_user,))
        acc = cur.fetchone()
        messagebox.showinfo(
            "Account Details",
            f"Account No: {acc[0]}\nName: {acc[1]}\nBalance: {acc[2]}"
        )

    # ---------------- DEPOSIT ----------------
    def deposit_money(self):
        self.amount_screen("Deposit Money", True)

    # ---------------- WITHDRAW ----------------
    def withdraw_money(self):
        self.amount_screen("Withdraw Money", False)

    def amount_screen(self, title, is_deposit):
        self.clear()

        tk.Label(self.root, text=title, font=("Arial", 18)).pack(pady=10)

        amount_entry = tk.Entry(self.root)
        amount_entry.pack(pady=5)
        amount_entry.insert(0, "Amount")

        def process():
            try:
                amount = float(amount_entry.get())
                cur.execute("SELECT balance FROM accounts WHERE username=?", (self.current_user,))
                balance = cur.fetchone()[0]

                if not is_deposit and amount > balance:
                    messagebox.showerror("Error", "Insufficient balance")
                    return

                new_balance = balance + amount if is_deposit else balance - amount
                cur.execute("UPDATE accounts SET balance=? WHERE username=?", (new_balance, self.current_user))
                conn.commit()

                messagebox.showinfo("Success", f"Transaction completed.\nNew Balance: {new_balance}")
                self.show_dashboard()
            except:
                messagebox.showerror("Error", "Invalid amount")

        tk.Button(self.root, text="Submit", width=20, command=process).pack(pady=5)
        tk.Button(self.root, text="Back", width=20, command=self.show_dashboard).pack(pady=5)

    # ---------------- CLEAR SCREEN ----------------
    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

# ---------------- RUN ----------------
root = tk.Tk()
app = BankingSystem(root)
root.mainloop()
