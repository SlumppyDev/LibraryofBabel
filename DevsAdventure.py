def show_room(room):
    print("\n" + room["description"])
    if "items" in room and room["items"]:
        print("You see:", ", ".join(room["items"]))


def move(direction, game_state, rooms):
    current = game_state["current_room"]
    room = rooms[current]

    if direction in room["exits"]:
        game_state["current_room"] = room["exits"][direction]
        print(f"----------You go {direction}.----------")
    else:
        print("You cannot go that way.")


def take_item(item, game_state, rooms):
    current = game_state["current_room"]
    room = rooms[current]

    if "items" not in room or item not in room["items"]:
        print("You can't take that.")
        return

    room["items"].remove(item)
    game_state["inventory"].append(item)
    print(f"You picked up the {item}!")


def show_inventory(game_state):
    inv = game_state["inventory"]
    if not inv:
        print("----------Your inventory is empty.----------")
    else:
        print("You are carrying:", ", ".join(inv))


def main():
    print("Welcome to the Adventure Game!")
    print("Rules: Enter text based commands such as; go east or go west, take [item], or quit!")

    player_name = input("Enter your name: ")
    print(f"Greetings, {player_name}!")

    # Game state
    game_state = {
        "current_room": "cave",
        "inventory": []
    }

    rooms = {
        "cave": {
            "description": "You are in a cold, damp cave. A light glows faintly to the east.",
            "exits": {"east": "forest"},
            "items": ["torch"]
        },
        "forest": {
            "description": "You step into a lush forest. Paths stretch north and south.",
            "exits": {"west": "cave", "north": "lake"},
            "items": []
        },
        "lake": {
            "description": "A serene lake reflects the sky. You hear distant chirping.",
            "exits": {"south": "forest"},
            "items": ["sword"]
        }
    }

    while True:
        current_room = rooms[game_state["current_room"]]
        show_room(current_room)

        command = input("> ").lower().strip().split()

        if not command:
            continue

        verb = command[0]

        if verb == "go" and len(command) > 1:
            move(command[1], game_state, rooms)
        elif verb == "take" and len(command) > 1:
            take_item(command[1], game_state, rooms)
        elif verb == "inventory":
            show_inventory(game_state)
        elif verb == "look":
            show_room(current_room)
        elif verb == "quit":
            print("Goodbye!")
            break
        else:
            print("I don't understand that command.")


main()
