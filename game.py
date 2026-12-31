locations = {
        "Police Station": {
            "description": "The local police station. You see a few officers inside.",
            "objects": {
                "Case Files": {
                    "description": "The files on this case.",
                    "clue": "The missing-person report identifies Elias Ward, the town records clerk. He was last seen leaving the library on Friday evening. The report lists three people who had recently contacted him: Police Chief Henry Barnes, librarian Margaret Ellis, and groundskeeper David Harris.",
                    "notebook_clue": "Elias Ward, the town records clerk, was last seen leaving the library Friday evening. Police Chief Henry Barnes, Librarian Margaret Ellis, and groundskeeper David Harris had all recently been in contact with him."
                },
                "Reception Desk": {
                    "description": "The reception desk at the front. Chief Barnes is standing behind it.",
                    "clue": "A copy of the station's dispatch logs shows that Chief Barnes signed out a patrol vehicle on Friday evening. In his written statement, he claims that he remained at the station throughout the night.",
                    "notebook_clue": "The dispatch log shows that Chief Barnes signed out a vehicle Friday evening. This contradicts his statement that he was in the station throughout Friday night."
                }
            },
            "visited": False
        },

        "Library": {
            "description": "A quiet library full of old books. There are a few people reading or studying.",
            "objects": {
                "Old Book": {
                    "description": "An old book about the history of this town.",
                    "clue": "Inside the book, a loose piece of paper is tucked between the pages. It is a handwritten note saying: 'I know what you're doing with the property records. Meet me at the old house Friday at 9. -E",
                    "notebook_clue": "A handwritten note signed by 'E' directed to an unknown person was folded inside of the book. 'E' tells the reciever that they know what they are doing with the property records, and asks to meet at the abandonded house on Friday night at 9."
                },
                "Front Desk": {
                    "description": "The librarian's desk. She looks busy.",
                    "clue": "The library's checkout ledger shows that Chief Barnes borrowed the town's original property registry on Friday afternoon. The librarian Margaret Ellis confirms that he collected it himself.",
                    "notebook_clue": "The librarian Margaret confirms that Chief Barnes came to borrow the original property registry of the town on Friday afternoon."
                }
            },
            "visited": False
        },

        "Town Square": {
            "description": "The center of town. Several people are walking around.",
            "objects": {
                "Notice Board": {
                    "description": "The notice board is filled with posters and advertisements.",
                    "clue": "A town council announcement reveals that a large property transfer involving several plots of land near the abandonded house is scheduled for the following Monday. The proposal was submitted by a company registered to Henry Barnes.",
                    "notebook_clue": "A company registered to Henry Barnes submitted a proposal to acquire several pieces of land near the abandonded house. The transfer is scheduled for Monday."
                },
                "Bushes": {
                    "description": "You see something glittering in the bushes.",
                    "clue": "Between the leaves, you find a silver cufflink engraved with the letter 'B'. It has some dried mud and dirt on it.",
                    "notebook_clue": "A dirty silver cufflink engraved with the letter'B' was lying in the bushes."
                }
            },
            "visited": False
        },

        "Abandoned House": {
            "description": "An old house on the outskirts of the town. No one has been around in years. The door is locked.",
            "objects": {
                "Front Door": {
                    "description": "The front door. You can't open it.",
                    "clue": "The front door has fresh scratches around the lock. Someone likely tried tampering with the lock. There are also fresh footprints leading away from the door.",
                    "notebook_clue": "Fresh scratches on the door and footprints suggest that someone recently tampered with the front door and left."
                },
                "Broken Window": {
                    "description": "There is a shattered window to the side of the house.",
                    "clue": "A torn piece of dark blue fabric is caught on the broken glass. The fabric has a small silver button attached to it.",
                    "notebook_clue": "A piece of dark blue fabric with a silver button was caught on the broken window."
                }
            },
            "visited": False
        }
    }

characters = {
    "Police Station": {
        "Chief Barnes": {
            "description": "The police chief. He looks busy reviewing paperwork.",
            "dialogue": [
                "Good afternoon, detective. What can I do for you?",
                "I've already given my statement on Elias Ward.",
                "I was at the station all Friday night working. I have nothing else to add."
            ],
            "clue": "Chief Barnes claims that he was at the police station all Friday night."
        }
    },

    "Library": {
        "Margaret Ellis": {
            "description": "The town librarian. She seems willing to help.",
            "dialogue": [
                "Hello, detective. Are you here about Elias?",
                "He frequently visited the library before he disappeared.",
                "Chief Barnes came here Friday afternoon to borrow the original property registry."
            ],
            "clue": "Ellis Margaret confirms that Chief Barnes borrowed the original property registry Friday afternoon."
        }
    },

    "Town Square": {
        "David Harris": {
            "description": "A groundskeeper taking a break near the town square.",
            "dialogue": [
                "Hey, you're investigating Elias, right?",
                "I saw someone out near that abandonded house Friday night.",
                "I couldn't see their face, but they were wearing a dark blue uniform.",
                "Hope I could help you a bit, he was a nice guy."
            ],
            "clue": "David Harris claims to have seen someone in a dark blue uniform near the abandonded house Friday night."
        }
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

        notebook_clue = object_data.get("notebook_clue", clue)

        new_clue = not any(
            entry["location"] == location_name
            and entry.get("source") == object_name
            for entry in obtained_clues
        )

        if new_clue:
            obtained_clues.append({
                "location": location_name,
                "source": object_name,
                "clue": notebook_clue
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

    elif action == "get_characters":
        location_name = data["location"]

        if location_name not in characters:
            return {"characters": []}

        return {"characters": list(characters[location_name].keys())}

    elif action == "talk_to_character":
        location_name = data["location"]
        character_name = data["character"]

        if location_name not in characters:
            return {"error": "No characters found here."}

        if character_name not in characters[location_name]:
            return {"error": "Character not found."}

        character_data = characters[location_name][character_name]

        return {
            "name": character_name,
            "description": character_data["description"],
            "dialogue": character_data["dialogue"],
            "clue": character_data["clue"]
        }

    elif action == "collect_character_clue":
        location_name = data["location"]
        character_name = data["character"]

        if location_name not in characters:
            return {"error": "Location not found."}

        if character_name not in characters[location_name]:
            return {"error": "Character not found."}

        clue = characters[location_name][character_name]["clue"]

        new_clue = not any(
            entry["clue"] == clue and entry["location"] == location_name
            for entry in obtained_clues
        )

        if new_clue:
            obtained_clues.append({
                "location": location_name,
                "source": character_name,
                "clue": clue
            })

        return {
            "clue": clue,
            "new_clue": new_clue
        }
    
    else:
        return {"error": "Unknown game action."}

