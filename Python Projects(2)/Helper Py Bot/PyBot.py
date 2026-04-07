import random

# 💡 Knowledge Base
knowledge_base = {
    # 🐍 Python Basics
    "what is python": "Python is a popular, high-level programming language known for its readability and simplicity.",
    "who created python": "Python was created by Guido van Rossum and first released in 1991.",
    "what is a variable": "A variable is a name that stores a value in memory, like x = 10.",
    "what is a function": "A function is a block of reusable code that performs a specific task, defined using 'def' in Python.",
    "what is a list": "A list in Python is an ordered, mutable collection of items — for example: my_list = [1, 2, 3].",
    "what is a dictionary": "A dictionary is a key-value data structure, e.g. {'name': 'Alice', 'age': 25}.",
    "what is a loop": "A loop lets you repeat actions, e.g., for or while loops in Python.",
    "what is an if statement": "An if statement checks conditions and executes code accordingly.",
    "what is indentation": "Indentation in Python defines code blocks; it replaces curly braces used in other languages.",
    "what is a class": "A class is a blueprint for creating objects in object-oriented programming.",
    "what is object oriented programming": "OOP is a programming paradigm based on objects and classes.",
    "what is recursion": "Recursion is when a function calls itself to solve smaller subproblems.",
    "what is an exception": "An exception is an error that can be caught and handled using try-except blocks.",
    "what is pip": "pip is Python's package manager — it lets you install and manage external libraries.",
    "what is a module": "A module is a file containing Python code you can import and reuse.",
    "what is a library": "A library is a collection of modules offering pre-written code for common tasks.",

    # 💻 General Programming
    "what is programming": "Programming is the process of giving instructions to a computer to perform specific tasks.",
    "what is an algorithm": "An algorithm is a step-by-step process for solving a problem.",
    "what is a compiler": "A compiler converts code written in a high-level language into machine code.",
    "what is an interpreter": "An interpreter executes code line by line, translating it as it runs — Python uses one.",
    "what is debugging": "Debugging is the process of finding and fixing errors in code.",
    "what is syntax": "Syntax is the set of rules that define how code must be written.",
    "what is a variable scope": "Scope defines where in the program a variable can be accessed.",
    "what is an api": "An API is a set of rules for how software components can communicate.",
    "what is machine learning": "Machine learning is a branch of AI that allows computers to learn patterns from data.",
    "what is artificial intelligence": "AI is the simulation of human intelligence in machines.",

    # 🧠 Computer Science & Technology
    "what is a computer": "A computer is an electronic device that processes data and performs tasks based on instructions.",
    "what is hardware": "Hardware is the physical part of a computer — like CPU, RAM, and motherboard.",
    "what is software": "Software is the set of programs and data that run on a computer.",
    "what is an operating system": "An operating system manages computer hardware and software resources.",
    "what is a cpu": "The CPU (Central Processing Unit) is the brain of the computer that executes instructions.",
    "what is ram": "RAM (Random Access Memory) is the temporary memory that stores data while programs are running.",
    "what is storage": "Storage is where data is permanently saved — like SSDs or hard drives.",
    "what is networking": "Networking is the practice of connecting computers to share data and resources.",
    "what is the internet": "The internet is a global network of interconnected computers that exchange information.",
    "what is a programming language": "A programming language is a formal system for writing instructions a computer can understand.",
}

class OfflineAIBot:
    def __init__(self, name="PyBot"):
        self.name = name
        self.memory = []

    def find_best_match(self, user_input):
        """Find the closest match by keyword overlap"""
        user_input = user_input.lower()
        best_match = None
        best_score = 0

        for key in knowledge_base.keys():
            # Count overlapping words between question and input
            score = sum(word in user_input for word in key.split())
            if score > best_score:
                best_match = key
                best_score = score

        return best_match, best_score / len(user_input.split())

    def respond(self, user_input):
        user_input = user_input.lower().strip()
        self.memory.append(user_input)

        if user_input in ["bye", "exit", "quit"]:
            return "Goodbye! 👋"

        match, score = self.find_best_match(user_input)
        if match and score > 0.2:
            return knowledge_base[match]
        else:
            return self.generic_response(user_input)

    def generic_response(self, user_input):
        responses = [
            "That's an interesting question about programming!",
            "I’m not sure, but it sounds like a coding topic!",
            "Hmm, I’d have to research that further.",
            "Could you explain that differently?",
            "That's a deep question — what do you think?",
        ]
        return random.choice(responses)

    def chat(self):
        print(f"🤖 {self.name}: Hi! Ask me anything about programming, computers, or Python (type 'bye' to exit).")
        while True:
            user_input = input("You: ")
            response = self.respond(user_input)
            print(f"🤖 {self.name}: {response}")
            if user_input.lower() in ["bye", "exit", "quit"]:
                break


if __name__ == "__main__":
    bot = OfflineAIBot()
    bot.chat()
