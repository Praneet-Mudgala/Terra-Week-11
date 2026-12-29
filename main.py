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
    if age > 18:
        print("You are old enough to take on this case.")
    elif age < 18:
        print("You are not old enough to take on this case, but you decided to do so anyways.")
    else:
        print("You are just old enough to take on this case.")

def explore_town(town):
    locations = ["Police Station", "Library", "Town Square", "Abandoned House"]
    visited_locations = []

    while True:
        print("\nLocations in " + town)
    
        for i in range(len(locations)):
            print(f"{i}. {locations[i]}")
            
        try:
            visiting = int(input("Which location will you go to? Type the number of the location or type 999 to leave. "))
        except ValueError:
            print("Please enter a number.")
            continue
    
        if visiting == 999:
            print("You chose to stop exploring " + town)
            break
    
        if visiting < 0 or visiting >= len(locations):
            print("That is not a valid location.")
            continue
    
        chosen_location = locations[visiting]
    
        if chosen_location in visited_locations:
            print("You have already visited this location.")
        else:
            visited_locations.append(chosen_location)
            print("You visited " + chosen_location)
    
    print("\nYou finished exploring")
    print("Locations visited: ", visited_locations)

def main():
    player_name, player_age, town_name = get_player_info()
    introduce_player(player_name, player_age, town_name)
    explore_town(town_name)


main()