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
                    "notebook_clue": "This seems important. The dispatch log shows that Chief Barnes signed out a vehicle Friday evening, but this contradicts with his statement."
                }
            },
            "visited": False
        },

        "Library": {
            "description": "A quiet library full of old books. There are a few people reading or studying.",
            "objects": {
                "Old Book": {
                    "description": "An old book about the history of this town.",
                    "clue": "Inside the book, a loose piece of paper is tucked between the pages. It is a handwritten note saying: 'I know what you're doing with the property records. Meet me at the old house Friday at 9. -E'",
                    "notebook_clue": "This seems important. A handwritten note signed '-E' was tucked in the old book. The writer knows what someone is doing with the property records and requests a meeting at the abandoned house on Friday at 9."
                },
                "Front Desk": {
                    "description": "The librarian's desk. She looks busy.",
                    "clue": "The library's checkout ledger shows that Chief Barnes borrowed the town's original property registry on Friday afternoon. The librarian Margaret Ellis confirms that he collected it himself.",
                    "notebook_clue": "This seems important. The librarian Margaret confirms that Chief Barnes came to borrow the original property registry of the town on Friday afternoon."
                }
            },
            "visited": False
        },

        "Town Square": {
            "description": "The center of town. Several people are walking around.",
            "objects": {
                "Notice Board": {
                    "description": "The notice board is filled with posters and advertisements.",
                    "clue": "A town council announcement reveals that a large property transfer involving several plots of land near the abandoned house is scheduled for the following Monday. The proposal was submitted by a company registered to Henry Barnes.",
                    "notebook_clue": "This seems important. A company registered to Henry Barnes submitted a proposal to acquire several pieces of land near the abandoned house. The transfer is scheduled for Monday."
                },
                "Bushes": {
                    "description": "You see something glittering in the bushes.",
                    "clue": "Between the leaves, you find a silver cufflink engraved with the letter 'B'. It sparkles in the light.",
                    "notebook_clue": "A shiny silver cufflink engraved with the letter 'B' was lying in the bushes. It sparkles in the light."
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
                    "description": "There is a shattered window to the side of the house. However, thick wooden boards are nailed tightly over the opening from the inside.",
                    "clue": "The window is shattered, but it's been boarded up, so you can't tell what is inside. You cannot get in through here. On closer inspection, however, you see a piece of dark blue fabric caught on the broken window. There is a small silver button attached to it.",
                    "notebook_clue": "This seems important. The window was broken and barricaded from the inside, preventing entry. A piece of dark blue fabric with a silver button was caught on the broken window."
                }
            },
            "visited": False
        },

        "House Interior": {
            "description": "You stand in the abandoned house. The furniture is old and dusty. David is nearby looking for Elias.",
            "objects": {
                "Living Room": {
                    "description": "An old living room. The furniture is rotting and a few belongings are scattered.",
                    "clue": "The floor is dusty, but you can make out footprints leading towards a hallway. Someone was in this house recently.",
                    "notebook_clue": "There are footprints into a hallway, showing that someone was in the house recently and may still be there."
                },
                "Old Floorboard": {
                    "description": "The floorboards are creaking and rotten. You see one near the back wall that looks slightly raised",
                    "clue": "You kneel down and examine the loose floorboard. You pull it up a bit more and feel a faint draft of air as you stare into the darkness below. There appears to be an empty space beneath the floor here, but you are unsure on how you could enter.",
                    "notebook_clue": "This seems important. There is a loose floorboard near the back wall that reveals a hollow space under the house. You are unsure where the entrance is, though."
                },
                "Basement": {
                    "description": "A section of the living room floor has been exposed. The couch had been hiding the basement entrance.",
                    "clue": None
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
                {"speaker": "Police Chief Henry Barnes", "text": "Good afternoon, detective. What can I do for you?"},
                {"speaker": "Police Chief Henry Barnes", "text": "I've already given my statement on Elias Ward."},
                {"speaker": "Police Chief Henry Barnes", "text": "I was at the station all Friday night working. I have nothing else to add." },
            ],
            "clue": "This seems important. Chief Barnes claims that he was at the police station all Friday night, which contradicts with the dispatch logs."
        }
    },

    "Library": {
        "Margaret Ellis": {
            "description": "The town librarian. She seems willing to help.",
            "dialogue": [
                {"speaker": "Librarian Margaret Ellis", "text": "Hello, detective. Are you here about Elias?"},
                {"speaker": "Librarian Margaret Ellis", "text": "He frequently visited the library before he disappeared."},
                {"speaker": "Librarian Margaret Ellis", "text": "Chief Barnes came here Friday afternoon to borrow the original property registry."},
            ],
            "clue": "This seems important. Margaret Ellis confirms that Chief Barnes borrowed the original property registry Friday afternoon."
        }
    },

    "Town Square": {
        "David Harris": {
            "description": "A groundskeeper taking a break near the town square.",
            "dialogue": [
                {"speaker": "Groundskeeper David Harris", "text": "Hey, you're investigating Elias, right?"},
                {"speaker": "Groundskeeper David Harris", "text": "I saw someone out leaving that abandoned house Friday night. "},
                {"speaker": "Groundskeeper David Harris", "text": "I couldn't see their face, but they were wearing a dark blue uniform. "},
                {"speaker": "Groundskeeper David Harris", "text": "There was something flashing silver on their sleeve as they ran. "},
                {"speaker": "Groundskeeper David Harris", "text": "Hope I could help you a bit. Elias was a nice guy. "},
            ],
            "clue": "This seems important. David Harris claims to have seen someone in a dark blue uniform with something silver on their sleeve leaving the abandoned house Friday night."
        }
    }
}

visited_locations = []

obtained_clues = []

presented_evidence = []

david_convinced = False

house_entered = False

basement_unlocked = False

required_evidence = [
    ("Police Station", "Reception Desk"),
    ("Library", "Old Book"),
    ("Library", "Front Desk"),
    ("Town Square", "Notice Board"),
    ("Abandoned House", "Broken Window"),

    ("Police Station", "Chief Barnes"),
    ("Library", "Margaret Ellis"),
    ("Town Square", "David Harris"),

    ("Police Station", "Barnes's Cufflink Admission"),
    ("Library", "Margaret's Old Book Testimony"),
    ("Library", "Margaret's Property Testimony")
]

evidence_reactions = {
    ("Police Station", "Reception Desk"):
        {"speaker": "Groundskeeper David Harris", "text": "I see, so the dispatch logs prove Barnes lied about staying at the station. (David was convinced a bit.)"},
    ("Library", "Old Book"):
        {"speaker": "Groundskeeper David Harris", "text": "So Elias arranged a meeting at the old house... He met someone there. (David was convinced a bit.)"},
    ("Library", "Front Desk"):
        {"speaker": "Groundskeeper David Harris", "text": "Barnes borrowed the original property registry just before Elias disappeared... That's suspicious. (David was convinced a bit.)"},
    ("Town Square", "Notice Board"):
        {"speaker": "Groundskeeper David Harris", "text": "So Barnes had a financial motive. His company would gain from those properties. (David was convinced a bit.)"},
    ("Abandoned House", "Broken Window"):
        {"speaker": "Groundskeeper David Harris", "text": "The dark blue fabric and silver button on the window... That matches who I saw and the police uniform! And you said the window was boarded, so there might be something in there, too. (David was convinced a bit.)"},
        
    ("Police Station", "Chief Barnes"):
        {"speaker": "Groundskeeper David Harris", "text": "So Barnes claims he was in the station all night, but the dispatch logs contradict him... (David was convinced a bit.)"},
    ("Library", "Margaret Ellis"):
        {"speaker": "Groundskeeper David Harris", "text": "Margaret confirmed that Barnes was interested in the original property boundaries right before the disappearance? (David was convinced a bit.)"},
    ("Town Square", "David Harris"):
        {"speaker": "Groundskeeper David Harris", "text": "I remember someone in a dark blue uniform with shining silver on their sleeve leaving the house at night... (David was convinced a bit.)"},

    ("Police Station", "Barnes's Cufflink Admission"):
        {"speaker": "Groundskeeper David Harris", "text": "Barnes admitted that the cufflink belongs to him and that he lost it Friday evening! (David was convinced a bit.)"},
    ("Library", "Margaret's Old Book Testimony"):
        {"speaker": "Groundskeeper David Harris", "text": "So Margaret recognized that the letter was written by Elias, and that he was suspicious of someone changing the property records... (David was convinced a bit.)"},
    ("Library", "Margaret's Property Testimony"):
        {"speaker": "Groundskeeper David Harris", "text": "Margaret confirmed that Barnes was interested in the original boundaries of the properties his company wanted... (David was convinced a bit.)"}
}

def game_action(action, data=None):
    global david_convinced, house_entered, obtained_clues, basement_unlocked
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
        available_locations = [
            location for location in locations
            if location != "House Interior"
        ]

        return {"locations": available_locations}

    elif action == "enter_location":
        location_name = data["location"]

        if location_name not in locations:
            return {"error": "Location not found."}

        if location_name == "House Interior":
            return {"error": "You must enter through the abandoned house."}

        location_data = locations[location_name]

        return {
            "name": location_name,
            "description": location_data["description"],
            "objects": list(location_data["objects"].keys()),
            "can_enter_house": location_name == "Abandoned House" and david_convinced,
            "house_entered": house_entered
        }

    elif action == "enter_house":
        if not david_convinced:
            return {"error": "You need David's help to enter the house."}

        if not house_entered:
            house_entered = True

            dialogue = [
                {"speaker": "Narrator", "text": "(David approaches the front door with you.)"},
                {"speaker": "Groundskeeper David Harris", "text": "Let's see if you're right. Help me get this door open."},
                {"speaker": "Narrator", "text": "(Together, you manage to break through the door.)"},
                {"speaker": "Narrator", "text": "(The inside of the house is dark and dusty.)"},
                {"speaker": "Groundskeeper David Harris", "text": "There's no sign of Elias... But he must be here somewhere."},
                {"speaker": "Groundskeeper David Harris", "text": "Let's look around."},
            ]
        else:
            dialogue = [
                {"speaker": "Narrator", "text": "(You and David return to the abandoned house and step inside.)"},
                {"speaker": "Groundskeeper David Harris", "text": "Let's find Elias. He must be around here somewhere..."}
            ]

        interior_objects = [
            object_name
            for object_name in locations["House Interior"]["objects"]
            if object_name != "Basement" or basement_unlocked
        ]

        return {
            "entered": True,
            "dialogue": dialogue,
            "name": "House Interior",
            "description": locations["House Interior"]["description"],
            "objects": interior_objects
        }

    elif action == "inspect_object":
        location_name = data["location"]
        object_name = data["object"]

        if location_name not in locations:
            return {"error": "Location not found."}

        if object_name not in locations[location_name]["objects"]:
            return {"error": "Object not found."}

        if location_name == "House Interior" and not house_entered:
            return {"error": "You must enter the house first."}

        if (
            location_name == "House Interior"
            and object_name == "Basement"
            and not basement_unlocked
        ):
            return {"error": "You have not discovered the basement entrance yet."}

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

        if location_name == "Town Square" and house_entered:
            return {"characters": []}

        if location_name == "House Interior" and house_entered:
            return {"characters": ["David Harris"]}

        if location_name not in characters:
            return {"characters": []}

        return {"characters": list(characters[location_name].keys())}

    elif action == "talk_to_character":
        location_name = data["location"]
        character_name = data["character"]

        if location_name == "House Interior" and house_entered:
            if character_name != "David Harris":
                return {"error": "Character not found."}

            character_data = characters["Town Square"]["David Harris"]

        else:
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

        if location_name == "House Interior" and house_entered:
            if character_name != "David Harris":
                return {"error": "Character not found."}

            character_data = characters["Town Square"]["David Harris"]

        else:
            if location_name not in characters:
                return {"error": "Location not found."}

            if character_name not in characters[location_name]:
                return {"error": "Character not found."}

            character_data = characters[location_name][character_name]

        clue = character_data["clue"]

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

    elif action == "present_evidence":
        character = data["character"]
        location = data["location"]
        evidence_location = data["evidence_location"]
        evidence_source = data["evidence_source"]

        has_evidence = any(
            entry["location"] == evidence_location
            and entry["source"] == evidence_source
            for entry in obtained_clues
        )

        if not has_evidence:
            return {"error": "You have not collected that evidence."}

        evidence_key = (
            location,
            character,
            evidence_location,
            evidence_source
        )

        if evidence_key in presented_evidence:
            return {
                "response": "(You already showed this evidence to them. They don't seem to care.)",
                "new_reaction": False
            }

        additional_clue = None

        # Chief Barnes Interactions

        if (
            location == "Police Station"
            and character == "Chief Barnes"
            and evidence_location == "Police Station"
            and evidence_source == "Reception Desk"
        ):
            response = [
                {"speaker": "Police Chief Henry Barnes", "text": "Yes, I did sign out a patrol vehicle."},
                {"speaker": "Police Chief Henry Barnes", "text": "I had important business to attend to."},
                {"speaker": "Police Chief Henry Barnes", "text": "I was working that whole night."},
                {"speaker": "Police Chief Henry Barnes", "text": "I've already explained myself, detective."}
            ]

        elif (
            location == "Police Station"
            and character == "Chief Barnes"
            and evidence_location == "Library"
            and evidence_source == "Front Desk"
        ):
            response = [
                {"speaker": "Police Chief Henry Barnes", "text": "Yes, I did borrow the registry."},
                {"speaker": "Police Chief Henry Barnes", "text": "I needed to review the boundaries of some properties."},
                {"speaker": "Police Chief Henry Barnes", "text": "I was just conducting business for my company."}
            ]

            additional_clue= {
                "location": "Police Station",
                "source": "Barnes's Registry Admission",
                "clue": "Barnes confirms that he borrowed the original property registry to review the boundaries of the properties that his company wanted to acquire around the abandoned house."
            }

        elif (
            location == "Police Station"
            and character == "Chief Barnes"
            and evidence_location == "Library"
            and evidence_source == "Old Book"
        ):
            response = [
                {"speaker": "Police Chief Henry Barnes", "text": "You found this note in the library?"},
                {"speaker": "Police Chief Henry Barnes", "text": "Elias seemed very interested in those property records..."},
                {"speaker": "Police Chief Henry Barnes", "text": "I kept telling him that there is nothing unusual about them."},
                {"speaker": "Police Chief Henry Barnes", "text": "I don't know why he would arrange a meeting with me."}
            ]

            additional_clue = {
                "location": "Police Station",
                "source": "Barnes's Reaction to Old Book Note",
                "clue": "Barnes admits he knew about Elias's investigation in the property records. He denies that the meeting arrangement was with him, but his response confirms that he knew about Elias's investigation."
            }

        elif (
            location == "Police Station"
            and character == "Chief Barnes"
            and evidence_location == "Town Square"
            and evidence_source == "Notice Board"
        ):
            response = [
                {"speaker": "Police Chief Henry Barnes", "text": "My company has every right to submit a property proposal."},
                {"speaker": "Police Chief Henry Barnes", "text": "The land near that house has been neglected for years."},
                {"speaker": "Police Chief Henry Barnes", "text": "The transfer is perfectly legal, and I just plan on developing the land."},
                {"speaker": "Police Chief Henry Barnes", "text": "I don't see how this relates to Elias."}
            ]

        elif (
            location == "Police Station"
            and character == "Chief Barnes"
            and evidence_location == "Abandoned House"
            and evidence_source == "Broken Window"
        ):
            response = [
                {"speaker": "Police Chief Henry Barnes", "text": "That looks like the fabric of a police uniform."},
                {"speaker": "Police Chief Henry Barnes", "text": "Our uniforms are dark blue and have silver buttons like that."},
                {"speaker": "Police Chief Henry Barnes", "text": "Every officer is issued the same uniform, though."},
                {"speaker": "Police Chief Henry Barnes", "text": "You could not identify anyone with that alone."}
            ]

        elif (
            location == "Police Station"
            and character == "Chief Barnes"
            and evidence_location == "Town Square"
            and evidence_source == "Bushes"
        ):
            response = [
                {"speaker": "Police Chief Henry Barnes", "text": "Where did you find that?"},
                {"speaker": "Police Chief Henry Barnes", "text": "That... is one of my cufflinks."},
                {"speaker": "Police Chief Henry Barnes", "text": "I must have lost it Friday evening."}
            ]

            additional_clue = {
                "location": "Police Station",
                "source": "Barnes's Cufflink Admission",
                "clue": "This seems important. Barnes recognizes the silver cufflink as his own and admits that he lost it Friday evening. The cufflink is bright silver and sparkles in the light."
            }

        # Margaret Ellis Interactions

        elif (
            location == "Library"
            and character == "Margaret Ellis"
            and evidence_location == "Library"
            and evidence_source == "Old Book"
        ):
            response = [
                {"speaker": "Librarian Margaret Ellis", "text": "Let me take a look at that note."},
                {"speaker": "Librarian Margaret Ellis", "text": "I recognize the handwriting, this was written by Elias."},
                {"speaker": "Librarian Margaret Ellis", "text": "He had been researching the town's property records before he disappeared."},
                {"speaker": "Librarian Margaret Ellis", "text": "He told me that some of the ownership entries didn't seem right."},
                {"speaker": "Librarian Margaret Ellis", "text": "He thought someone had been changing the records."}
            ]

            additional_clue = {
                "location": "Library",
                "source": "Margaret's Old Book Testimony",
                "clue": "This seems important. Margaret recognizes that the note was written by Elias. She recalls that Elias was researching the town's property records. He believed that some ownership entries had been altered."
            }

        elif (
            location == "Library"
            and character == "Margaret Ellis"
            and evidence_location == "Town Square"
            and evidence_source == "Notice Board"
        ):
            response = [
                {"speaker": "Librarian Margaret Ellis", "text": "Those properties? Chief Barnes asked me about their ownership records, actually."},
                {"speaker": "Librarian Margaret Ellis", "text": "He was interested in their original boundaries."},
                {"speaker": "Librarian Margaret Ellis", "text": "I assumed he was doing research for his company."},
                {"speaker": "Librarian Margaret Ellis", "text": "Now that you mention it, it is a bit odd."}
            ]

            additional_clue = {
                "location": "Library",
                "source": "Margaret's Property Testimony",
                "clue": "This seems important. Margaret recalls that Barnes asked her about the original boundaries of the properties his company proposed to acquire. He seemed very interested in the land and the property records."
            }

        elif (
            location == "Library"
            and character == "Margaret Ellis"
            and evidence_location == "House Interior"
            and evidence_source == "Old Floorboard"
        ):
            response = [
                {"speaker": "Librarian Margaret Ellis", "text": "An empty space beneath the floor?"},
                {"speaker": "Librarian Margaret Ellis", "text": "I do believe the house has a basement."},
                {"speaker": "Librarian Margaret Ellis", "text": "I can give you the schematics of the house, it might help you find the entrance."}
            ]

            additional_clue = {
                "location": "Library",
                "source": "House Schematic",
                "clue": "Margaret gave you the schematic of the abandoned house. It shows that the entrance is in the living room, but you can't seem to find it anywhere."
            }

        # David Harris Interactions

        elif (
            location == "Town Square"
            and character == "David Harris"
            and evidence_location == "Abandoned House"
            and evidence_source == "Front Door"
        ):
            response = [
                {"speaker": "Groundskeeper David Harris", "text": "Those scratches were fresh?"},
                {"speaker": "Groundskeeper David Harris", "text": "That makes sense. I told you about that person I saw running away from the house Friday night."}
            ]

            additional_clue = {
                "location": "Town Square",
                "source": "David's Front Door Testimony",
                "clue": "David recalls someone running away from the front door of the abandoned house Friday night. There are also signs of recent activity on the door."
            }

        elif (
            location == "Town Square"
            and character == "David Harris"
            and evidence_location == "Abandoned House"
            and evidence_source == "Broken Window"
        ):
            response = [
                {"speaker": "Groundskeeper David Harris", "text": "Wait, you found that at the house?"},
                {"speaker": "Groundskeeper David Harris", "text": "I recognize that dark blue fabric and silver buttons."},
                {"speaker": "Groundskeeper David Harris", "text": "I couldn't see their face, but I'm sure this is what they were wearing."}
            ]

        elif (
            location == "Town Square"
            and character == "David Harris"
            and evidence_location == "Town Square"
            and evidence_source == "Bushes"
        ):
            response = [
                {"speaker": "Groundskeeper David Harris", "text": "That cufflink was just lying around?"},
                {"speaker": "Groundskeeper David Harris", "text": "That must have been what was flashing on their sleeve!"}
            ]

        elif (
            location == "House Interior"
            and character == "David Harris"
            and evidence_location == "House Interior"
            and evidence_source == "Old Floorboard"
        ):
            response = [
                {"speaker": "Groundskeeper David Harris", "text": "There must be a basement in this house..."},
                {"speaker": "Groundskeeper David Harris", "text": "But I haven't seen an entrance anywhere."},
                {"speaker": "Groundskeeper David Harris", "text": "If only we had the schematic of this house..."}
            ]

        elif (
            location == "House Interior"
            and character == "David Harris"
            and evidence_location == "Library"
            and evidence_source == "House Schematic"
        ):
            if not house_entered:
                return {"error": "You must enter the house first."}

            response = [
                {"speaker": "Groundskeeper David Harris", "text": "A schematic of the house? I'll take a look."},
                {"speaker": "Groundskeeper David Harris", "text": "It says that the basement entrance is in this room, but I don't see it."},
                {"speaker": "Groundskeeper David Harris", "text": "Wait, look at that couch..."},
                {"speaker": "Groundskeeper David Harris", "text": "Someone must have dragged it over the entrance!"},
                {"speaker": "Groundskeeper David Harris", "text": "Come on, let's move it!"},
            ]

            additional_clue = {
                "location": "House Interior",
                "source": "David's Schematic Analysis",
                "clue": "David figured out that the couch had been dragged over the basement entrance, and now it's been revealed!"
            }

            basement_unlocked = True

        else:
            return {
                "response": "(They don't seem to care about this evidence.)",
                "new_reaction": False
            }

        presented_evidence.append(evidence_key)

        if additional_clue is not None:
            already_has_clue = any(
                entry["location"] == additional_clue["location"]
                and entry["source"] == additional_clue["source"]
                for entry in obtained_clues
            )

            if not already_has_clue:
                obtained_clues.append(additional_clue)

        return {
            "response": response,
            "new_reaction": True,
            "unlocked_clue": additional_clue,
            "basement_unlocked": basement_unlocked
        }

    elif action == "prove_it":
        selected_evidence = data.get("evidence", [])

        if david_convinced:
            return {
                "convinced": True,
                "responses": [{"speaker": "Groundskeeper David Harris", "text": "Let's go to the house."}]
            }

        responses = []
        selected_keys = set()

        for evidence in selected_evidence:
            evidence_location = evidence.get("location")
            evidence_source = evidence.get("source")

            has_evidence = any(
                entry["location"] == evidence_location
                and entry["source"] == evidence_source
                for entry in obtained_clues
            )

            if not has_evidence:
                return {"error": "You have not collected all of the selected evidence."}

            evidence_key = (evidence_location, evidence_source)

            if evidence_key in selected_keys:
                continue

            selected_keys.add(evidence_key)

            if evidence_key in evidence_reactions:
                responses.append(evidence_reactions[evidence_key])
            else:
                responses.append({"speaker": "Groundskeeper David Harris", "text": "I'm not sure how that helps. That doesn't prove anything... (David was doubtful. Pick evidence that supports your claim!)"})

        missing_evidence = [
            evidence
            for evidence in required_evidence
            if evidence not in selected_keys
        ]

        if not selected_keys:
            return {
                "convinced": False,
                "responses": [{"speaker": "Groundskeeper David Harris", "text": "Show me some evidence."}]
            }

        if missing_evidence:
            responses.append({"speaker": "Groundskeeper David Harris", "text": "You were on to something, but I'll need more evidence than that."})

            return {
                "convinced": False,
                "responses": responses
            }

        david_convinced = True
        responses.append({"speaker": "Groundskeeper David Harris", "text": "You're right. It's hard to believe, but Barnes must have done this. He must have trapped Elias in that house!"})
        responses.append({"speaker": "Groundskeeper David Harris", "text": "Come on, detective. I'll help you get inside."})

        return {
            "convinced": True,
            "responses": responses
        }

    elif action == "enter_basement":
        if not house_entered:
            return {"error": "You must enter the house first."}

        if not basement_unlocked:
            return {"error": "You haven't discovered the basement entrance yet."}

        dialogue = [
            {"speaker": "Narrator", "text": "(You and David slowly descend the basement stairs. The room is almost completely dark.)"},
            {"speaker": "Groundskeeper David Harris", "text": "Hello? Is anyone there?"},
            {"speaker": "Records Clerk Elias Ward", "text": "Who's there?!"},
            {"speaker": "Groundskeeper David Harris", "text": "Elias!"},
            {"speaker": "Narrator", "text": "(You two rush downstairs. A young man is tied up on a chair.)"},
            {"speaker": "Records Clerk Elias Ward", "text": "David! You found me!"},
            {"speaker": "Groundskeeper David Harris", "text": "We were afraid you were dead... What happened?"},
            {"speaker": "Narrator", "text": "(David unties Elias as he talks.)"},
            {"speaker": "Records Clerk Elias Ward", "text": "It was Barnes! I tried confronting him about the property records, and..."},
            {"speaker": "Detective", "text": "I thought so. All the evidence pointed to him, but we needed you to confirm it. Could you explain what happened?"},
            {"speaker": "Records Clerk Elias Ward", "text": "He was using his position to take control of properties around town. He changed records and falsified ownership documents. He was making it all look legal."},
            {"speaker": "Records Clerk Elias Ward", "text": "I looked into the original registry and realized what was happening. I left him a note to meet him so we could talk..."},
            {"speaker": "Groundskeeper David Harris", "text": "And he attacked you?"},
            {"speaker": "Records Clerk Elias Ward", "text": "Yeah. We started arguing, and when I threatened to expose him, he started attacking me."},
            {"speaker": "Records Clerk Elias Ward", "text": "I tried escaping into the basement, and I ended up cornering myself."},
            {"speaker": "Records Clerk Elias Ward", "text": "He knocked me out, and I woke up tied up down here."},
            {"speaker": "Detective", "text": "Do you have any proof we can use against him?"},
            {"speaker": "Records Clerk Elias Ward", "text": "Barnes already took the original property registry from the library..."},
            {"speaker": "Records Clerk Elias Ward", "text": "But he forgot that there are two official copies of the documents. Since I'm the records clerk, I have the second copy."},
            {"speaker": "Records Clerk Elias Ward", "text": "So I brought those documents with me to show him. They contain the original property records, unlike the copy that Barnes altered."},
            {"speaker": "Records Clerk Elias Ward", "text": "But when I got here, I realized that he would just take those from me as well..."},
            {"speaker": "Groundskeeper David Harris", "text": "So you hid them here!"},
            {"speaker": "Records Clerk Elias Ward", "text": "Yeah, they're upstairs. Follow me."},
            {"speaker": "Narrator", "text": "(Elias leads you upstairs and lifts the couch cushion.)"},
            {"speaker": "Narrator", "text": "(Underneath you find the folder full of documents.)"},
            {"speaker": "Detective", "text": "These are perfect. Barnes can't get out of this now."},
            {"speaker": "Groundskeeper David Harris", "text": "Looks like we have everything we need. Let's finish this."},
            {"speaker": "Narrator", "text": "(The three of you head for the police station. Elias waits outside while you and David step inside.)"},
            {"speaker": "Police Chief Henry Barnes", "text": "Oh, hello. Have you found anything on the case yet, or do you need some help?"},
            {"speaker": "Detective", "text": "No, chief. We've already found Elias."},
            {"speaker": "Police Chief Henry Barnes", "text": "No need to lie. Are you giving up on the case?"},
            {"speaker": "Narrator", "text": "(Elias walks into the station.)"},
            {"speaker": "Records Clerk Elias Ward", "text": "Stop playing dumb. They already know what you did."},
            {"speaker": "Detective", "text": "Elias has the second copy of the original property records. We have proof that you altered the copy in the library."},
            {"speaker": "Police Chief Henry Barnes", "text": "You... You don't understand..."},
            {"speaker": "Groundskeeper David Harris", "text": "There's nothing you can say. The evidence speaks for itself."},
            {"speaker": "Police Chief Henry Barnes", "text": "... Enough! I'm just doing what's best for this town."},
            {"speaker": "Police Chief Henry Barnes", "text": "I would have let you go after Monday once the property transfer went through."},
            {"speaker": "Police Chief Henry Barnes", "text": "I only got rid of you because you were getting in my way, even after I told you several times to let it go."},
            {"speaker": "Police Chief Henry Barnes", "text": "That property is being wasted. Once I own it, I'll develop it and expand the town!"},
            {"speaker": "Groundskeeper David Harris", "text": "You wanted the land for the money. You falsified records. You kidnapped a citizen."},
            {"speaker": "Records Clerk Elias Ward", "text": "You're finished, Barnes."},
            {"speaker": "Detective", "text": "Henry Barnes, you are under arrest."},
            {"speaker": "Narrator", "text": "(Barnes tries to run out of the back door, but the nearby police officers had been listening to the entire confrontation.)"},
            {"speaker": "Narrator", "text": "(They rush forward and stop Barnes before he reaches the door.)"},
            {"speaker": "Police Chief Henry Barnes", "text": "STOP! I'm your chief! You can't arrest me!"},
            {"speaker": "Narrator", "text": "(The officers cuff Barnes and lead him away as he keeps yelling.)"},
            {"speaker": "Records Clerk Elias Ward", "text": "Thank you both. I didn't think I'd make it out of that basement..."},
            {"speaker": "Records Clerk Elias Ward", "text": "And now we've brought Barnes to justice."},
            {"speaker": "Groundskeeper David Harris", "text": "I'm just glad we got there in time."},
            {"speaker": "Detective", "text": "This case is finally over. We can rest now."}
        ]

        return {"dialogue": dialogue}
    
    else:
        return {"error": "Unknown game action."}


#Read Me

# # Who Did It?
# ## A browser mystery game made by Praneet Mudgala for Terra Week 11
# ## Made with Python, HTML, CSS, JavaScript, JSON, and Flask in VSCode

# Investigate a missing-person case in a small town and uncover the truth behind Elias Ward's disappearance. You can travel
# between several locations, inspect objects and talk to characters to gain clues, and even present evidence to characters
# to get more clues on the missing person. In order to solve the case, you must find all the required evidence to persuade
# the groundskeeper to help you look for Elias and detain the culprit. You must figure out how Elias disappeared,
# who did it, and what their motive was. You need to pay attention to detail and spot any contradictions in what
# people say while connecting evidence.

# ## Controls and Mechanics
# You are able to travel (at first) between four locations: the police station, the library, the town square, and the
# abandoned house. You need evidence from all four locations and the three characters in order to solve the disappearance.
# Each location contains a description, a few objects you can investigate, and characters you can question and present
# evidence to learn more. All of your evidence is stored in your notebook, and you can use your notebook to interrogate
# characters and prove it to the groundskeeper.

# ## Characters
# The Detective:
# The protagonist investigating Elias Ward's disappearance.

# Elias Ward:
# The missing town records clerk who you need to find.

# Chief Henry Barnes:
# The police chief who can help you investigate the case.

# Margaret Ellis:
# The town librarian who holds information and documents.

# David Harris:
# The town groundskeeper. He can help you investigate as long as you provide enough evidence.

# ## How to Play