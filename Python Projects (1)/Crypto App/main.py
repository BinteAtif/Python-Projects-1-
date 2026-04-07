import tkinter as tk
from tkinter import messagebox
import requests

def get_crypto_price():
    crypto = crypto_entry.get().lower()
    try:
        url = f"https://api.coingecko.com/api/v3/simple/price?ids={crypto}&vs_currencies=usd"
        response = requests.get(url).json()
        if crypto in response:
            price = response[crypto]['usd']
            price_label.config(text=f"{crypto.capitalize()} Price: ${price}")
        else:
            messagebox.showerror("Error", "Invalid cryptocurrency name")
    except Exception as e:
        messagebox.showerror("Error", str(e))

# GUI
root = tk.Tk()
root.title("Crypto Price Checker")

tk.Label(root, text="Enter Cryptocurrency (e.g., bitcoin, ethereum):").pack(pady=5)
crypto_entry = tk.Entry(root, width=30)
crypto_entry.pack(pady=5)

tk.Button(root, text="Get Price", command=get_crypto_price).pack(pady=10)
price_label = tk.Label(root, text="")
price_label.pack(pady=5)

root.mainloop()
