import datetime
import webbrowser
import os
import subprocess
import platform

def jarvis():
    print("🤖 Jarvis Activated. Type 'exit' to quit.")
    while True:
        command = input("\nYou: ").lower()

        if "exit" in command or "quit" in command:
            print("Jarvis: Shutting down. Goodbye!")
            break

        elif "time" in command:
            now = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"Jarvis: The time is {now}")

        elif "date" in command:
            today = datetime.date.today().strftime("%B %d, %Y")
            print(f"Jarvis: Today is {today}")

        elif "open youtube" in command:
            webbrowser.open("https://www.youtube.com")
            print("Jarvis: Opening YouTube")

        elif "open github" in command:
            webbrowser.open("https://github.com")
            print("Jarvis: Opening GitHub")

        elif "open soundcloud" in command:
            webbrowser.open("https://soundcloud.com")
            print("Jarvis: Opening SoundCloud")

        elif "search google" in command:
            query = command.replace("search google", "").strip()
            if query:
                webbrowser.open(f"https://www.google.com/search?q={query}")
                print(f"Jarvis: Searching Google for '{query}'")
            else:
                print("Jarvis: What should I search for?")

        elif "calculator" in command:
            if platform.system() == "Windows":
                subprocess.Popen("calc.exe")
            elif platform.system() == "Darwin":  # Mac
                subprocess.Popen(["open", "-a", "Calculator"])
            else:  # Linux
                subprocess.Popen(["gnome-calculator"])
            print("Jarvis: Opening Calculator")

        elif "paint" in command:
            if platform.system() == "Windows":
                subprocess.Popen("mspaint.exe")
            else:
                print("Jarvis: Paint is only supported on Windows.")
            print("Jarvis: Opening Paint")

        elif "file explorer" in command:
            if platform.system() == "Windows":
                subprocess.Popen("explorer.exe")
            elif platform.system() == "Darwin":
                subprocess.Popen(["open", "."])
            else:
                subprocess.Popen(["xdg-open", "."])
            print("Jarvis: Opening File Explorer")

        elif "open file" in command:
            file_path = input("Jarvis: Enter file path: ")
            if os.path.exists(file_path):
                os.startfile(file_path)
                print(f"Jarvis: Opening {file_path}")
            else:
                print("Jarvis: File not found.")

        elif "joke" in command:
             print("Jarvis: Why did the programmer quit his job? Because he didn't get arrays. 😂")

        else:
            print("Jarvis: Sorry, I don't understand that command yet.")

if __name__ == "__main__":
    jarvis()