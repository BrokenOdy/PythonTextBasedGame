#Kristofer Sheckels

# welcome message and start or exit input
user_input = input(f"Welcome adventurer: Start/Exit\n").title()

# introduction to game theme if Start is input
if user_input == "Start":
    print("-" * 80)
    print("Deep within the ancient dwarven delve of Dor'dalin,"
          "\na shadow older than memory has awakened.\n"
          "A Balrog,\n"
          "A demon of living flame has claimed the delve\n"
          "and driven the dwarves from their ancestral halls.\n\n"
          "By command of the Fifth Heir of Dor'dalin,\n"
          "you are summoned to reclaim the lost delve in the name of the Mountain King.\n")
    print("-" * 80)
    print("The creature’s last known lair lies in the Deep Mine, but no hero may face such a demon unprepared.\n"
          "Spread throughout the halls are the sacred relics of the First King his armor, his weapon, his shield, and his ring.\n"
          "Only with this legendary arsenal can the Balrog be challenged.\n"
          "Search every chamber, every forgotten forge, every echoing corridor. The delve is vast, and danger is just a room away.")

else:
    print(f"You live to fight another day.\n")
    quit()

# game commands
main_menu = ("Settings")
commands = ("Go North, Go East, Go South, Go West, Get Item")
exit_game = ("Exit")

# printed commands w/ variable settings
print("-" * 80),
print("<Commands>"),
print(f"Main Menu: {main_menu}"),
print(f"Directions/Item Pickup: {commands}"),
print("Quit game: Exit"),
print("-" * 80),

# print objective
print("<Objective>"),
print("Collect all six items before facing the Balrog to WIN!")

# room directions
rooms = {
    "Entrance to Dor'dalin" : {"Go East" : "Smithy", "Go North" : "Grand Hall"}, # no item
    "Grand Hall" : {"Go West" : "Artifact room", "Go East" : "Throne room", "Go North" : "Treasury"}, # Helmet
    "Artifact room" : {"Go East" : "Grand Hall"}, # Boots
    "Throne room" : {"Go West" : "Grand Hall", "Go North" : "Burial grounds"}, # ring of fire protection
    "Treasury" : {"Go South" : "Grand Hall", "Go East" : "Deep mine"}, # Shield
    "Burial grounds" : {"Go South" : "Throne room"}, # Scale mail
    "Smithy" : {"Go West" : "Entrance to Dor'dalin"}, # Hammer
    "Deep mine" : {"Go West" : "Treasury"} # villan
}

# room items
items = {
    "Grand Hall": "Helmet",
    "Artifact room": "Boots",
    "Throne room": "Ring",
    "Treasury": "Shield",
    "Burial grounds": "Scale Mail",
    "Smithy": "Hammer"
}

# main game loop
print("-" * 80)

current_room = "Entrance to Dor'dalin"
arsenal = []

while True:
     print("-" * 80)
     print(f"You have entered the {current_room}")

     # show arsenal
     if arsenal:
        print("Arsenal:", ", ".join(arsenal))
     else:
         print("Arsenal: (empty)")

     # show item in current room
     if current_room in items and items[current_room] not in arsenal:
         print(f"You feel something calling to you: {items[current_room]}")

     command = input("Enter a direction: ").title().strip()

      # exit command
     if command == "Exit":
        break

     elif command == "Settings":
         print("-" * 80)
         print("<Commands>")
         print(f"Main Menu: {main_menu}")
         print(f"Directions/Item Pickup: {commands}")
         print("Quit game: Exit")
         print("-" * 80)

     # Movement command - must start with go.
     elif command.startswith("Go "):
        direction = command

        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]

            if current_room == "Deep mine":
                print("\nThe air trembles… a roar shakes the stone…")
                print("A Demon of living flame rises before you.... the Balrog, wreathed in flame with a sword in one hand and a whip of fire in the other.")

                if len(arsenal) == 6:
                    print("\nWith the full arsenal of the First King, you stand your ground.")
                    print("Your shield deflects its sword, your armor resists its whip,")
                    print("and with the Hammer of the First King you strike the Balrog, killing it where it stands!")
                    print("\nYOU HAVE DEFEATED THE BALROG AND RECLAIMED THE DELVE!\n")
                    break
                else:
                    print("\nYou are not prepared… the Balrog burns you alive.")
                    print("Your bones will decorate this hall for all eternity.\n")
                    print("GAME OVER\n")
                    break

        else:
            print("Invalid direction: You hit a wall.\n")

        # item pick up
     elif command == "Get Item":
            if current_room in items:
                item = items[current_room]
            if item not in arsenal:
                arsenal.append(item)
                print(f"You picked up the {item}!\n")
                print("Arsenal:", ", ".join(arsenal))

                if len(arsenal) == 6:
                    print("You adorne the full arsenal the of the first king!")
                    print("You are now fully equipped to face the Balrog in the Deep Mine\n")

        # Anything that is not a valid command.
     else:
        print("Invalid command.\n")

print("Thank you for playing my game!")
