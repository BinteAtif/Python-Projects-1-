import tkinter as tk
import random

def predict():
    price = random.randint(2000, 10000)
    result.config(text=f"Predicted Price: ${price}")

root = tk.Tk()
root.title("Price Prediction Model")

tk.Button(root, text="Predict Price", command=predict).pack(pady=10)
result = tk.Label(root, text="", font=("Arial", 14))
result.pack()

root.mainloop()
