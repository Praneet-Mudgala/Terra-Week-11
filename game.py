import time

def pause():
    input("\n>>")

def get_age():
    while True:
        try:
            player_age = int(input("How old are you? "))
            return player_age
        except ValueError:
            print("Please enter a number!")

def get_player_info():
    player_name = input("What is your name? ")
    player_age = get_age()
    town_name = input("What is the name of this town? ")

    return player_name, player_age, town_name

def introduce_player(name, age, town):
    print(f"{name}, age {age}, has come to {town} to solve a crime.")
    time.sleep(0.2)
    if age > 18:
        print("You are old enough to take on this case.")
    elif age < 18:
        print("You are not old enough to take on this case, but you decided to do so anyways.")
    else:
        print("You are just old enough to take on this case.")
    pause()

locations = {
        "Police Station": {
            "description": "The local police station. You see a few officers inside.",
            "objects": {
                "Case Files": {
                    "description": "The files on this case.",
                    "clue": "There's a page on the possible suspects."
                },
                "Reception Desk": {
                    "description": "The reception desk at the front. The chief is standing behind it.",
                    "clue": "The chief investigated the case before. He probably knows something."
                }
            },
            "visited": False
        },

        "Library": {
            "description": "A quiet library full of old books. There are a few people reading or studying.",
            "objects": {
                "Old Book": {
                    "description": "An old book about the history of this town.",
                    "clue": "A loose piece of paper is tucked into the pages."
                },
                "Front Desk": {
                    "description": "The librarian's desk. She looks busy.",
                    "clue": None
                }
            },
            "visited": False
        },

        "Town Square": {
            "description": "The center of town. Several people are walking around.",
            "objects": {
                "Notice Board": {
                    "description": "The notice board is filled with posters and advertisements.",
                    "clue": None
                },
                "Bushes": {
                    "description": "You see something glittering in the bushes.",
                    "clue": "There is a key sitting in the leaves."
                }
            },
            "visited": False
        },

        "Abandoned House": {
            "description": "An old house on the outskirts of the town. No one has been around in years. The door is locked.",
            "objects": {
                "Front Door": {
                    "description": "The front door. You can't open it.",
                    "clue": "The door is barricaded from inside."
                },
                "Broken Window": {
                    "description": "There is a shattered window to the side of the house.",
                    "clue": "Looks like you can get into the house from here."
                }
            },
            "visited": False
        }
    }

visited_locations = []

obtained_clues = []

def enter_location(location_name):
    if location_name not in visited_locations:
        visited_locations.append(location_name)

    locations[location_name]["visited"] = True

    print("You visited the " + location_name)

    pause()

    print(locations[location_name]["description"])

    pause()

    print("A few things catch your eye:")

    pause()

    while True:
        for i, object in enumerate(locations[location_name]["objects"]):
            print(f"\n{i} - " + object)
            time.sleep(0.2)

        try:
            inspecting = int(input("WHich object will you inspect? Type the number or type -1 to leave. "))
        except ValueError:
            print("Please enter a valid number choice.")
            continue

        if inspecting == -1:
            print("You chose to stop exploring " + location_name)
            pause()
            break
        if inspecting < 0 or inspecting >= len(locations[location_name]["objects"]):
            print("Please enter a valid number choice.")
            pause()
            continue

        object_names = list(locations[location_name]["objects"].keys())
        object_name = object_names[inspecting]

        inspect_object(location_name, object_name)

        pause()

def explore_town(town):
    while True:
        print("\nLocations in " + town)
        time.sleep(0.2)
    
        for i, location in enumerate(locations):
            print(f"{i}. {location}")
            
        try:
            visiting = int(input("Which location will you go to? Type the number or type -1 to leave. "))
        except ValueError:
            print("Please enter a valid number choice..")
            continue
    
        if visiting == -1:
            print("You chose to stop exploring " + town)
            pause()
            break
    
        if visiting < 0 or visiting >= len(locations):
            print("That is not a valid location.")
            pause()
            continue

        location_names = list(locations.keys())
        
        chosen_location = location_names[visiting]
    
        enter_location(chosen_location)
    
    print("\nYou finished exploring")
    time.sleep(0.2)
    print("Locations visited: ", visited_locations)
    time.sleep(0.2)

def inspect_object(location_name, object_name):
    object_data = locations[location_name]["objects"][object_name]
    print("You inspected the " + object_name)
    pause()
    print(object_data["description"])
    pause()
    if object_data["clue"] is not None:
        print("You found a clue!")
        time.sleep(0.2)
        print(object_data["clue"])
        if object_data["clue"] not in obtained_clues:
            obtained_clues.append(object_data["clue"])
        pause()
    else:
        print("It does not seem to be important.")
        pause()
    

def main():
    player_name, player_age, town_name = get_player_info()
    time.sleep(0.2)
    introduce_player(player_name, player_age, town_name)
    time.sleep(0.2)
    explore_town(town_name)
    time.sleep(0.2)


main()