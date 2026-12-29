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
            "objects": ["Case Files", "Reception Desk"],
            "visited": False
        },

        "Library": {
            "description": "A quiet library full of old books. There are a few people reading or studying.",
            "objects": ["Old Book", "Front Desk"],
            "visited": False
        },

        "Town Square": {
            "description": "The center of town. Several people are walking around.",
            "objects": ["Notice Board", "Bushes"],
            "visited": False
        },

        "Abandonded House": {
            "description": "An old house on the outskirts of the town. No one has been around in years.",
            "objects": ["Broken Window", "Old Photograph"],
            "visited": False
        }
    }

visited_locations = []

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

    for object in locations[location_name]["objects"]:
        print("\n- " + object)
        time.sleep(0.2)
    
    

def explore_town(town):
    while True:
        print("\nLocations in " + town)
        time.sleep(0.2)
    
        for i, location in enumerate(locations):
            print(f"{i}. {location}")
            
        try:
            visiting = int(input("Which location will you go to? Type the number of the location or type 999 to leave. "))
        except ValueError:
            print("Please enter a number.")
            continue
    
        if visiting == 999:
            print("You chose to stop exploring " + town)
            time.sleep(0.2)
            break
    
        if visiting < 0 or visiting >= len(locations):
            print("That is not a valid location.")
            time.sleep(0.2)
            continue

        location_names = list(locations.keys())
        
        chosen_location = location_names[visiting]
    
        enter_location(chosen_location)
    
    print("\nYou finished exploring")
    time.sleep(0.2)
    print("Locations visited: ", visited_locations)
    time.sleep(0.2)

def main():
    player_name, player_age, town_name = get_player_info()
    time.sleep(0.2)
    introduce_player(player_name, player_age, town_name)
    time.sleep(0.2)
    explore_town(town_name)
    time.sleep(0.2)


main()