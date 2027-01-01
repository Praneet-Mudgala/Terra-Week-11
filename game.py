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
                    "clue": "Inside the book, a loose piece of paper is tucked between the pages. It is a handwritten note saying: 'I know what you're doing with the property records. Meet me at the old house Friday at 9. -E'",
                    "notebook_clue": "A handwritten note signed '-E' was tucked in the old book. The writer knows what someone is doing with the property records and requests a meeting at the abandoned house on Friday at 9."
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
                    "clue": "A town council announcement reveals that a large property transfer involving several plots of land near the abandoned house is scheduled for the following Monday. The proposal was submitted by a company registered to Henry Barnes.",
                    "notebook_clue": "A company registered to Henry Barnes submitted a proposal to acquire several pieces of land near the abandoned house. The transfer is scheduled for Monday."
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
                    "notebook_clue": "The window was broken and barricaded from the inside, preventing entry. A piece of dark blue fabric with a silver button was caught on the broken window."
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
                    "notebook_clue": "There is a loose floorboard near the back wall that reveals a hollow space under the house. You are unsure where the entrance is, though."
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
            "clue": "Margaret Ellis confirms that Chief Barnes borrowed the original property registry Friday afternoon."
        }
    },

    "Town Square": {
        "David Harris": {
            "description": "A groundskeeper taking a break near the town square.",
            "dialogue": [
                "Hey, you're investigating Elias, right?",
                "I saw someone out leaving that abandoned house Friday night. ",
                "I couldn't see their face, but they were wearing a dark blue uniform. ",
                "There was something flashing silver on their sleeve as they ran. ",
                "Hope I could help you a bit. Elias was a nice guy. "
            ],
            "clue": "David Harris claims to have seen someone in a dark blue uniform with something silver on their sleeve leaving the abandoned house Friday night."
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
        "I see, so the dispatch logs prove Barnes lied about staying at the station. (David was convinced a bit.)",
    ("Library", "Old Book"):
        "So Elias arranged a meeting at the old house... He met someone there. (David was convinced a bit.)",
    ("Library", "Front Desk"):
        "Barnes borrowed the original property registry just before Elias disappeared... That's suspicious. (David was convinced a bit.)",
    ("Town Square", "Notice Board"):
        "So Barnes had a financial motive. His company would gain from those properties. (David was convinced a bit.)",
    ("Abandoned House", "Broken Window"):
        "The dark blue fabric and silver button on the window... That matches who I saw and the police uniform! And you said the window was boarded, so there might be something in there, too. (David was convinced a bit.)",
        
    ("Police Station", "Chief Barnes"):
        "So Barnes claims he was in the station all night, but the dispatch logs contradict him... (David was convinced a bit.)",
    ("Library", "Margaret Ellis"):
        "Margaret confirmed that Barnes was interested in the original property boundaries right before the disappearance? (David was convinced a bit.)",
    ("Town Square", "David Harris"):
        "I remember someone in a dark blue uniform with shining silver on their sleeve leaving the house at night... (David was convinced a bit.)",

    ("Police Station", "Barnes's Cufflink Admission"):
        "Barnes admitted that the cufflink belongs to him and that he lost it Friday evening! (David was convinced a bit.)",
    ("Library", "Margaret's Old Book Testimony"):
        "So Margaret recognized that the letter was written by Elias, and that he was suspicious of someone changing the property records... (David was convinced a bit.)",
    ("Library", "Margaret's Property Testimony"):
        "Margaret confirmed that Barnes was interested in the original boundaries of the properties his company wanted... (David was convinced a bit.)"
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
                "(David approaches the front door with you.)",
                "Let's see if you're right. Help me get this door open.",
                "(Together, you manage to break through the door.)",
                "(The inside of the house is dark and dusty.)",
                "There's no sign of Elias... But he must be here somewhere.",
                "Let's look around."
            ]
        else:
            dialogue = [
                "(You and David return to the abandoned house.)",
                "(The door is still open. You step inside.)",
                "Let's find Elias. He must be around here somewhere..."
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
                "response": "You already showed this to me.",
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
                "Yes, I did sign out a patrol vehicle.",
                "I had important business to attend to.",
                "I was working that whole night.",
                "I've already explained myself, detective."
            ]

        elif (
            location == "Police Station"
            and character == "Chief Barnes"
            and evidence_location == "Library"
            and evidence_source == "Front Desk"
        ):
            response = [
                "Yes, I did borrow the registry.",
                "I needed to review the boundaries of some properties.",
                "I was just conducting business for my company."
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
                "You found this note in the library?",
                "Elias seemed very interested in those property records...",
                "I kept telling him that there is nothing unusual about them.",
                "I don't know why he would arrange a meeting with me."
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
                "My company has every right to submit a property proposal.",
                "The land near that house has been neglected for years.",
                "The transfer is perfectly legal, and I just plan on developing the land.",
                "I don't see how this relates to Elias."
            ]

        elif (
            location == "Police Station"
            and character == "Chief Barnes"
            and evidence_location == "Abandoned House"
            and evidence_source == "Broken Window"
        ):
            response = [
                "That looks like the fabric of a police uniform.",
                "Our uniforms are dark blue and have silver buttons like that.",
                "Every officer is issued the same uniform, though.",
                "You could not identify anyone with that alone."
            ]

        elif (
            location == "Police Station"
            and character == "Chief Barnes"
            and evidence_location == "Town Square"
            and evidence_source == "Bushes"
        ):
            response = [
                "Where did you find that?",
                "That... is one of my cufflinks.",
                "I must have lost it Friday evening.",
            ]

            additional_clue = {
                "location": "Police Station",
                "source": "Barnes's Cufflink Admission",
                "clue": "Barnes recognizes the silver cufflink as his own and admits that he lost it Friday evening. The cufflink is bright silver and sparkles in the light."
            }

        # Margaret Ellis Interactions

        elif (
            location == "Library"
            and character == "Margaret Ellis"
            and evidence_location == "Library"
            and evidence_source == "Old Book"
        ):
            response = [
                "Let me take a look at that note.",
                "I recognize the handwriting, this was written by Elias.",
                "He had been researching the town's property records before he disappeared.",
                "He told me that some of the ownership entries didn't seem right.",
                "He thought someone had been changing the records."
            ]

            additional_clue = {
                "location": "Library",
                "source": "Margaret's Old Book Testimony",
                "clue": "Margaret recognizes that the note was written by Elias. She recalls that Elias was researching the town's property records. He believed that some ownership entries had been altered."
            }

        elif (
            location == "Library"
            and character == "Margaret Ellis"
            and evidence_location == "Town Square"
            and evidence_source == "Notice Board"
        ):
            response = [
                "Those properties? Chief Barnes asked me about their ownership records, actually.",
                "He was interested in their original boundaries.",
                "I assumed he was doing research for his company.",
                "Now that you mention it, it is a bit odd."
            ]

            additional_clue = {
                "location": "Library",
                "source": "Margaret's Property Testimony",
                "clue": "Margaret recalls that Barnes asked her about the original boundaries of the properties his company proposed to acquire. He seemed very interested in the land and the property records."
            }

        elif (
            location == "Library"
            and character == "Margaret Ellis"
            and evidence_location == "House Interior"
            and evidence_source == "Old Floorboard"
        ):
            response = [
                "An empty space beneath the floor?",
                "I do believe the house has a basement.",
                "I can give you the schematics of the house, it might help you find the entrance."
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
                "Those scratches were fresh?",
                "That makes sense. I told you about that person I saw running away from the house Friday night."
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
                "Wait, you found that at the house?",
                "I recognize that dark blue fabric and silver buttons.",
                "I couldn't see their face, but I'm sure this is what they were wearing."
            ]

        elif (
            location == "Town Square"
            and character == "David Harris"
            and evidence_location == "Town Square"
            and evidence_source == "Bushes"
        ):
            response = [
                "That cufflink was just lying around?",
                "That must have been what was flashing on their sleeve!",
            ]

        elif (
            location == "House Interior"
            and character == "David Harris"
            and evidence_location == "House Interior"
            and evidence_source == "Old Floorboard"
        ):
            response = [
                "There must be a basement in this house...",
                "But I haven't seen an entrance anywhere.",
                "If only we had the schematic of this house..."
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
                "A schematic of the house? I'll take a look.",
                "It says that the basement entrance is in this room, but I don't see it.",
                "Wait, look at that couch...",
                "Someone must have dragged it over the entrance!",
                "Come on, let's move it!"
            ]

            additional_clue = {
                "location": "House Interior",
                "source": "David's Schematic Analysis",
                "clue": "David figured out that the couch had been dragged over the basement entrance, and now it's been revealed!"
            }

            basement_unlocked = True

        else:
            return {
                "response": "Huh? What does that mean? (They don't seem to care about this evidence.)",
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
                "responses": ["Let's go to the house."]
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
                responses.append("I'm not sure how that helps. I don't see how that proves anything... (David was doubtful. Pick evidence that supports your claim!)")

        missing_evidence = [
            evidence
            for evidence in required_evidence
            if evidence not in selected_keys
        ]

        if not selected_keys:
            return {
                "convinced": False,
                "responses": ["Show me some evidence."]
            }

        if missing_evidence:
            responses.append("You were on to something, but I'll need more evidence than that.")

            return {
                "convinced": False,
                "responses": responses
            }

        david_convinced = True

        responses.append("You're right. It's hard to believe, but Barnes must have done this. He must have trapped Elias in that house!")
        responses.append("Come on, detective. I'll help you get inside.")

        return {
            "convinced": True,
            "responses": responses
        }
    
    else:
        return {"error": "Unknown game action."}

