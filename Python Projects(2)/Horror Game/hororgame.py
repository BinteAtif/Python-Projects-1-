import time
import random

# Game variables
health = 100
inventory = []
player_name = ""

def slow_print(text, delay=0.04):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def jump_scare():
    slow_print("...You feel something touch your neck...")
    time.sleep(0.5)
    slow_print("S C R E E E E E E C H ! ! !", 0.02)
    global health
    health -= 30
    slow_print(f"You lost 30 health! Current health: {health}")

def intro():
    global player_name
    slow_print("🩸 Welcome to the House of Shadows 🩸")
    player_name = input("What is your name, brave one? ").strip()
    slow_print(f"\nHello {player_name}, you wake up in a cold, dark room.")
    slow_print("You find a dimly lit candle on the floor.")
    inventory.append("candle")
    slow_print("There are two doors in front of you: one LEFT, one RIGHT.")
    choice = input("Which one do you take? ").lower()
    if choice == "left":
        creepy_room()
    elif choice == "right":
        haunted_hallway()
    else:
        slow_print("You stand there... the candle blows out... GAME OVER.")

def creepy_room():
    slow_print("You enter a room full of old dolls staring at you.")
    jump = random.choice([True, False])
    if jump:
        jump_scare()
        if health <= 0:
            slow_print("You fainted from fear... GAME OVER.")
            return
    slow_print("One doll blinks. Another moves.")
    action = input("Do you RUN or INSPECT the room? ").lower()
    if action == "run":
        slow_print("You rush out and return to the hallway.")
        haunted_hallway()
    elif action == "inspect":
        slow_print("You find a RUSTY KEY under a doll.")
        inventory.append("rusty key")
        slow_print("Suddenly all dolls scream. You run out!")
        haunted_hallway()
    else:
        slow_print("Frozen in fear... the dolls surround you. GAME OVER.")

def haunted_hallway():
    slow_print("The hallway stretches forever. Whispers echo.")
    slow_print("You feel watched.")
    if "candle" in inventory:
        slow_print("The candle flickers but keeps the darkness away.")
    action = input("Do you FOLLOW the whispers or KNOCK on a nearby door? ").lower()
    if action == "follow":
        final_room()
    elif action == "knock":
        slow_print("The door creaks open... it's a trap!")
        jump_scare()
        slow_print("You stumble back and fall into the final chamber...")
        final_room()
    else:
        slow_print("You wander into the dark. Shadows consume you. GAME OVER.")

def final_room():
    slow_print("You enter a chamber with symbols glowing on the wall.")
    if "rusty key" in inventory:
        slow_print("You use the rusty key to open a hidden box.")
        slow_print("Inside is a note: 'Say her name to escape: Elvira'")
    slow_print("A ghostly voice whispers: 'Who haunts you, child?'")
    name = input("Enter the name: ").strip().lower()
    if name == "elvira":
        slow_print("The room shakes... A hidden door opens!")
        slow_print("You escape into the moonlight. YOU SURVIVED!")
    else:
        slow_print(f"'{name}' is not the name... The ghost screeches...")
        jump_scare()
        slow_print("You drop to your knees as the darkness takes you. GAME OVER.")

# Start the game
intro()


