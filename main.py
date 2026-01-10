from event import Events
from item import Items
from player import Player


def main():
    user_name = input("Enter your nickname: ")
    user_name = user_name.title()
    if user_name == "":
        user = user_name_empty()
    elif len(user_name) > 10:
        user = user_name_long()
    else:
        print(f"Hello {user_name}!")
    print(f"Welcome to the game (game name)!")

    print(f"{user_name} which characther do you want to play as? (warrior/mage/archer/witch/): ")
   
    user_input = input()

def user_name_long():
    while user_name <= 10:
        user_name = input("Enter your nickname again: ")
        if user_name <= 10:
            print(f"Hello {user_name}!")
            return user_name
        else:
            print("Nickname too long, maximum symbols is 10.")
            continue

def user_name_empty():
    user_input = input("If your nickname is empty. It will be set as 'Guest' by default. Are you sure with that? (yes/no): ")
    if user_input.lower() == 'yes':
        user_name = "Guest"
        print(f"Hello {user_name}!")
        return user_name
    elif user_input.lower() == 'no':
        user_name = user_name_long()
    else:
        print("Invalid input. Please respond with 'yes' or 'no'.")

event = Events()
item = Items()
player = Player("Hero", 100, "Start Village")