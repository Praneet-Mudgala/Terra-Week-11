locations = {
        "Police Station": {
            "description": "The local police station. You see a few officers inside.",
            "objects": {
                "Case Files": {
                    "description": "The files on this case.",
                    "clue": "The missing-person report identifies Elias Ward, a town records clerk. He was last seen leaving the library on Friday evening. The report lists three people who had recently contacted him: Police Chief Barnes, librarian Margaret Ellis, and groundskeeper David Harris."
                },
                "Reception Desk": {
                    "description": "The reception desk at the front. Chief Barnes is standing behind it.",
                    "clue": "A copy of the station's dispatch logs shows that Chief Barnes signed out a patrol vehicle on Friday evening. However, in his written statement, he claims that he remained at the station throughout the night."
                }
            },
            "visited": False
        },

        "Library": {
            "description": "A quiet library full of old books. There are a few people reading or studying.",
            "objects": {
                "Old Book": {
                    "description": "An old book about the history of this town.",
                    "clue": "Inside the book, a loose piece of paper is tucked between the pages. It is a handwritten note saying: 'The original property records are missing. Barnes knows what happened to them. Meet me at the old house Friday at 9. -E'"
                },
                "Front Desk": {
                    "description": "The librarian's desk. She looks busy.",
                    "clue": "The library's checkout ledger shows that Chief Barnes borrowed the town's original property registry on Friday afternoon. The librarian Margaret Ellis confirms that he collected it himself."
                }
            },
            "visited": False
        },

        "Town Square": {
            "description": "The center of town. Several people are walking around.",
            "objects": {
                "Notice Board": {
                    "description": "The notice board is filled with posters and advertisements.",
                    "clue": "A town council announcement reveals that a large property transfer involving land near the abandonded house is scheduled for the following Monday. The proposal was submitted by a company registered to Police Chief Barnes."
                },
                "Bushes": {
                    "description": "You see something glittering in the bushes.",
                    "clue": "Between the leaves, you find a silver cufflink engraved with the letter 'B'. It has some dried mud and dirt on it."
                }
            },
            "visited": False
        },

        "Abandoned House": {
            "description": "An old house on the outskirts of the town. No one has been around in years. The door is locked.",
            "objects": {
                "Front Door": {
                    "description": "The front door. You can't open it.",
                    "clue": "The front door has fresh scratches around the lock. Someone appears to have tried to force it open from outside. There are also fresh footprints leading away from the door."
                },
                "Broken Window": {
                    "description": "There is a shattered window to the side of the house.",
                    "clue": "A torn piece of dark blue fabric is caught on the broken glass. The fabric has a small silver button attached to it."
                }
            },
            "visited": False
        }
    }

visited_locations = []

obtained_clues = []


def game_action(action, data=None):
    if data is None:
        data = {}

    if action == "start_game":
        name = data["name"]
        age = data["age"]
        town = data["town"]

        dialogue = []

        dialogue.append(f"{name}, age {age}, has come to {town} to solve a mystery.")
        dialogue.append("A person recently went missing in this town.")

        if age > 18:
            dialogue.append("You are a qualified detective and are determined to find out what happened. ")
        elif age < 18:
            dialogue.append("You are too young to be a detective... ")
            dialogue.append("But you are determined to find out what happened. ")
        else:
            dialogue.append("You are a new detective, and you are determined to find out what happened. ")
        
        return {"dialogue": dialogue}

    elif action == "get_locations":
        return {"locations": list(locations.keys())}

    elif action == "enter_location":
        location_name = data["location"]

        if location_name not in locations:
            return {"error": "Location not found."}

        location_data = locations[location_name]

        return {
            "name": location_name,
            "description": location_data["description"],
            "objects": list(location_data["objects"].keys())
        }

    elif action == "inspect_object":
        location_name = data["location"]
        object_name = data["object"]

        if location_name not in locations:
            return {"error": "Location not found."}

        if object_name not in locations[location_name]["objects"]:
            return {"error": "Object not found."}

        object_data = locations[location_name]["objects"][object_name]

        description = object_data["description"]
        clue = object_data["clue"]

        if clue is None:
            return {
                "object": object_name,
                "description": description,
                "clue_found": False
            }

        new_clue = not any(
            entry["clue"] == clue and entry["location"] == location_name
            for entry in obtained_clues
        )

        if new_clue:
            obtained_clues.append({
                "location": location_name,
                "clue": clue
            })

        return {
            "object": object_name,
            "description": description,
            "clue_found": True,
            "clue": clue,
            "new_clue": new_clue
        }
        
    elif action == "get_clues":
        return {
            "clues": obtained_clues
        }
    
    else:
        return {"error": "Unknown game action."}

