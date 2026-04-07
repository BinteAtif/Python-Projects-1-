import tkinter as tk
from tkinter import scrolledtext

responses = {
    "hi": "Hello! How can I help you?",
    "hello": "Hi there!",
    "how are you": "I'm good, thank you!",
    "what is your name": "I am a Python ChatBot",
    "bye": "Goodbye! Have a nice day!",
    "sick": "Hope you get well soon my friend"
}

def send_message():
    user_input = entry.get().lower()
    if not user_input.strip():
        return
    chat_window.config(state=tk.NORMAL)
    chat_window.insert(tk.END, "You: " + user_input + "\n")
    bot_response = responses.get(user_input, "Sorry, I didn't understand that.")
    chat_window.insert(tk.END, "Bot: " + bot_response + "\n\n")
    chat_window.config(state=tk.DISABLED)
    chat_window.yview(tk.END)
    entry.delete(0, tk.END)

# GUI
root = tk.Tk()
root.title("Simple ChatBot")
root.geometry("400x500")

chat_window = scrolledtext.ScrolledText(root, state=tk.DISABLED)
chat_window.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entry = tk.Entry(root, width=40)
entry.pack(padx=10, pady=5)
entry.bind("<Return>", lambda event: send_message())

send_btn = tk.Button(root, text="Send", command=send_message)
send_btn.pack(padx=10, pady=5)

root.mainloop()
