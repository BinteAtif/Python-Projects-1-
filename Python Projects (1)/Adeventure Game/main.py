def start():
    print("You are in a dark room. There is a door to your right and left.")
    choice = input("Which one do you take? (left/right): ").lower()
    if choice == "left":
        bear_room()
    elif choice == "right":
        monster_room()
    else:
        print("Invalid choice. You stay in the room forever.")
        game_over()

def bear_room():
    print("There is a bear here. It has a bunch of honey.")
    print("The fat bear is in front of another door.")
    choice = input("Do you take the honey? (yes/no): ").lower()
    if choice == "yes":
        print("The bear looks at you then slaps your face off.")
        game_over()
    else:
        print("Good, you avoid the bear and find the exit!")
        win()

def monster_room():
    print("There is a monster here. Run!")
    game_over()

def game_over():
    print("Game Over!")

def win():
    print("You win!")

if __name__ == "__main__":
    start()