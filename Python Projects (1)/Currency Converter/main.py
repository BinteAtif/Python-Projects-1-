# Advanced Currency Converter with Tkinter and API

import tkinter as tk
from tkinter import ttk, messagebox
import requests

# ================= Fetch Live Exchange Rates =================
def get_exchange_rates():
    try:
        # Using free ExchangeRate API
        url = "https://api.exchangerate.host/latest?base=USD"
        response = requests.get(url)
        data = response.json()
        return data["rates"]
    except Exception as e:
        messagebox.showerror("Error", f"Unable to fetch rates.\n{e}")
        # Fallback rates if API fails
        return {
            "USD": 1.0, "EUR": 0.93, "GBP": 0.81, "INR": 83.0, "JPY": 144.0
        }

# ================= Convert Function =================
def convert_currency():
    try:
        amount = float(amount_entry.get())
        from_curr = from_currency.get()
        to_curr = to_currency.get()
        if from_curr not in rates or to_curr not in rates:
            messagebox.showerror("Error", "Invalid currency selected")
            return
        converted = amount * rates[to_curr] / rates[from_curr]
        result_var.set(f"{amount:.2f} {from_curr} = {converted:.2f} {to_curr}")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid amount")

# ================= GUI Setup =================
root = tk.Tk()
root.title("Advanced Currency Converter")
root.geometry("400x250")
root.resizable(False, False)

root.configure(bg="#02b9e5")

# Title
title_label = tk.Label(root, text="Currency Converter", font=("Arial", 18, "bold"),
                       bg="#02b9e5", fg="white")
title_label.pack(pady=10)

# Fetch rates
rates = get_exchange_rates()
currencies = sorted(rates.keys())

# Amount Entry
tk.Label(root, text="Amount:", bg="#02b9e5", fg="white").pack(pady=5)
amount_entry = tk.Entry(root, font=("Arial", 14))
amount_entry.pack(pady=5)

# From and To Currency Dropdowns
frame = tk.Frame(root, bg="#02b9e5")
frame.pack(pady=10)

tk.Label(frame, text="From:", bg="#02b9e5", fg="white").grid(row=0, column=0, padx=5)
from_currency = ttk.Combobox(frame, values=currencies, state="readonly")
from_currency.grid(row=0, column=1, padx=5)
from_currency.set("USD")

tk.Label(frame, text="To:", bg="#02b9e5", fg="white").grid(row=0, column=2, padx=5)
to_currency = ttk.Combobox(frame, values=currencies, state="readonly")
to_currency.grid(row=0, column=3, padx=5)
to_currency.set("EUR")

# Convert Button
convert_btn = tk.Button(root, text="Convert", command=convert_currency,
                        bg="white", fg="black", width=15)
convert_btn.pack(pady=10)

# Result Display
result_var = tk.StringVar()
result_label = tk.Label(root, textvariable=result_var, font=("Arial", 14),
                        bg="#02b9e5", fg="white")
result_label.pack(pady=10)

# Run GUI
root.mainloop()
