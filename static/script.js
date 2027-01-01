// 12/31/26 8:06 am There's a big copy paste in here but it's all code that I already wrote that was deleted when I opened this for some
// reason, but I managed to find it and paste it back here.
const titleScreen = document.getElementById("title-screen");
const characterScreen = document.getElementById("character-screen");
const dialogueScreen = document.getElementById("dialogue-screen");

const beginButton = document.getElementById("begin-button");
const playerForm = document.getElementById("player-form");
const dialogueText = document.getElementById("dialogue-text");
const dialogueSpeaker = document.getElementById("dialogue-speaker")
const continueButton = document.getElementById("continue-button");

const locationScreen = document.getElementById("location-screen");
const explorationScreen = document.getElementById("exploration-screen");

const locationList = document.getElementById("location-list");
const locationName = document.getElementById("location-name");
const locationDescription = document.getElementById("location-description");
const objectList = document.getElementById("object-list");

const inspectionResult = document.getElementById("inspection-result");
const inspectedObject = document.getElementById("inspected-object");
const objectDescription = document.getElementById("object-description");
const clueText = document.getElementById("clue-text");
const closeInspectionButton = document.getElementById("close-inspection-button")

const notebookScreen = document.getElementById("notebook-screen");
const evidenceList = document.getElementById("evidence-list");
const notebookButton = document.getElementById("notebook-button");
const locationNotebookButton = document.getElementById("location-notebook-button");
const closeNotebookButton = document.getElementById("close-notebook-button");

const evidencePresentation = document.getElementById("evidence-presentation");
const presentationEvidenceList = document.getElementById("presentation-evidence-list");
const cancelPresentationButton = document.getElementById("cancel-presentation-button");

const proveItScreen = document.getElementById("prove-it-screen");
const proveItEvidenceList = document.getElementById("prove-it-evidence-list");
const proveItSubmitButton = document.getElementById("prove-it-submit-button");
const proveItCancelButton = document.getElementById("prove-it-cancel-button");

const endScreen = document.getElementById("end-screen");

const characterList = document.getElementById("character-list");

const backButton = document.getElementById("back-button");

const gameNotification = document.getElementById("game-notification");

let dialogueLines = [];
let currentLine = 0;
let typing = false;
let typeTimer = null;
let previousScreen = "location";
let clueTypeTimer = null;
let clueTypingToken = 0;
let dialogueOnComplete = null;
let notificationTimer = null;
let currentCharacter = null;
let currentLocation = null;
let houseEntered = false;

function showNotification(message) {
    gameNotification.textContent = message;
    gameNotification.classList.remove("hidden");

    clearTimeout(notificationTimer);

    notificationTimer = setTimeout(function() {
        gameNotification.classList.add("hidden");
    }, 3000);
}

beginButton.addEventListener("click", function() {
    titleScreen.classList.add("hidden");
    characterScreen.classList.remove("hidden");
});

playerForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const playerData = {
        name: document.getElementById("name").value,
        age: document.getElementById("age").value,
        town: document.getElementById("town").value
    };

    const response = await fetch("/start", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(playerData)
    });

    const result = await response.json();

    if (!response.ok) {
        alert(result.error);
        return;
    }

    characterScreen.classList.add("hidden");
    dialogueScreen.classList.remove("hidden");

    startDialogue(result.dialogue)
})

function startDialogue(lines, onComplete = loadLocations) {
    dialogueLines = lines;
    currentLine = 0;
    dialogueOnComplete = onComplete;

    continueButton.style.display = "block";
    showDialogue();
}

function showDialogue() {
    const line = dialogueLines[currentLine];

    const speaker = typeof line === "string"
        ? "Narrator"
        : line.speaker;
    
    const text = typeof line === "string"
        ? line
        : line.text;

    dialogueSpeaker.textContent = speaker;

    dialogueText.textContent = "";
    typing = true;

    let character = 0;

    clearInterval(typeTimer);

    typeTimer = setInterval(function () {
        dialogueText.textContent += text[character];
        character++;

        if (character >= text.length) {
            clearInterval(typeTimer);
            typing = false;
        }
    }, 35);
}

continueButton.addEventListener("click", function() {
    if (typing) {
        clearInterval(typeTimer);
        
        const line = dialogueLines[currentLine]

        dialogueText.textContent = typeof line === "string"
            ? line
            : line.text;

        typing = false;
        return;
    }

    currentLine++;

    if (currentLine < dialogueLines.length) {
        showDialogue();
    } else {
        dialogueScreen.classList.add("hidden");
        
        if (dialogueOnComplete) {
            dialogueOnComplete();
        }
    }

});

async function loadLocations() {
    const response = await fetch("/locations");
    const result = await response.json();

    if (!response.ok) {
        throw new Error(result.error || "Could not load locations.")
    }

    if (!result.locations) {
        throw new Error("The server did not return a location list.")
    }

    locationList.innerHTML = "";

    locationScreen.classList.remove("hidden");
    explorationScreen.classList.add("hidden");

    result.locations.forEach(function(location) {
        const button = document.createElement("button");

        button.textContent = location;

        button.addEventListener("click", function() {
            enterLocation(location)
        });

        locationList.appendChild(button);

    });
}

async function enterLocation(location) {
    const response = await fetch("/enter_location", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            location: location
        })
    });

    const result = await response.json();

    if (!response.ok) {
        alert(result.error);
        return;
    }

    locationScreen.classList.add("hidden");
    explorationScreen.classList.remove("hidden");

    clearInterval(clueTypeTimer);
    clueTypingToken++;

    inspectionResult.classList.add("hidden");
    inspectedObject.textContent = "";
    objectDescription.textContent = "";
    clueText.textContent = "";

    locationName.textContent = result.name;
    locationDescription.textContent = result.description;

    objectList.innerHTML = "";

    result.objects.forEach(function(object) {
        const button = document.createElement("button");

        button.textContent = object;

        button.addEventListener("click", function() {
            inspectObject(result.name, object);
        });

        objectList.appendChild(button);
    });

    const characterResponse = await fetch("/get_characters", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({location: result.name})
    });

    const characterResult = await characterResponse.json();

    characterList.innerHTML = "";

    characterResult.characters.forEach(function(character) {
        const button = document.createElement("button");

        button.textContent = "Talk to " + character;

        button.addEventListener("click", function() {
            talkToCharacter(result.name, character);
        });

        characterList.appendChild(button)
    });

    currentLocation = result.name;
    currentCharacter = null;
    houseEntered = result.house_entered

    showEvidenceButton();

    if (result.can_enter_house) {
        const enterHouseButton = document.createElement("button");

        enterHouseButton.textContent = "Enter House with David";

        enterHouseButton.addEventListener("click", function() {
            enterHouse();
        });

        enterHouseButton.classList.add("enter-house-button");

        characterList.appendChild(enterHouseButton)
    }
}

async function enterHouse() {
    const response = await fetch("/enter_house", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({})
    });

    const result = await response.json();

    if (!response.ok) {
        alert(result.error);
        return;
    }

    explorationScreen.classList.add("hidden");
    dialogueScreen.classList.remove("hidden");

    startDialogue(result.dialogue, async function() {
        locationName.textContent = result.name;
        locationDescription.textContent = result.description;
        
        objectList.innerHTML = "";
        characterList.innerHTML = "";

        currentLocation = "House Interior";
        currentCharacter = null;

        inspectionResult.classList.add("hidden");

        result.objects.forEach(function(object) {
            const button = document.createElement("button");

            button.textContent = object;

            button.addEventListener("click", function() {
                inspectObject("House Interior", object);
            });

            objectList.appendChild(button);
        });

        const characterResponse = await fetch("/get_characters", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({location: "House Interior"})
        });

        const characterResult = await characterResponse.json();

        characterResult.characters.forEach(function(character) {
            const button = document.createElement("button");

            button.textContent = "Talk to " + character;

            button.addEventListener("click", function() {
                talkToCharacter("House Interior", character);
            });

            characterList.appendChild(button);
        });

        showEvidenceButton();

        explorationScreen.classList.remove("hidden");

        showNotification("Search for Elias!")
    })
}

async function talkToCharacter(location, character) {
    const response = await fetch("/talk_to_character", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            location: location,
            character: character
        })
    });

    const result = await response.json();

    if (!response.ok) {
        alert(result.error);
        return;
    }

    currentCharacter = character;
    currentLocation = location;

    explorationScreen.classList.add("hidden");
    dialogueScreen.classList.remove("hidden");

    startDialogue(result.dialogue, async function() {
        const clueResponse = await fetch("/collect_character_clue", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({
                location: location,
                character: character
            })
        });

        const clueResult = await clueResponse.json();

        if (!clueResponse.ok) {
            alert(clueResult.error);
        } else if (clueResult.new_clue) {
            showNotification("You recorded some evidence in your notebook!");
        } else {
            showNotification("You already had this evidence recorded in your notebook...");
        }

        explorationScreen.classList.remove("hidden");

    });
}

function typeClueText(element, text, token) {
    return new Promise(function(resolve) {
        element.textContent = "";
        let character = 0;

        clueTypeTimer = setInterval(function() {
            if (token !== clueTypingToken) {
                clearInterval(clueTypeTimer);
                resolve();
                return;
            }

            element.textContent += text[character];
            character++;

            if (character >= text.length) {
                clearInterval(clueTypeTimer);
                resolve();
            }
        }, 25);
    });
}

function showEvidenceButton() {
    characterList.querySelectorAll(".present-evidence-button, .prove-it-button").forEach(function(button) {
        button.remove();
    });

    if (currentLocation === "Town Square" && houseEntered) {
        return;
    }

    const presentButton = document.createElement("button");

    presentButton.textContent = "Present Evidence";

    presentButton.addEventListener("click", function() {
        openEvidencePresentation();
    });

    presentButton.classList.add("present-evidence-button");

    characterList.appendChild(presentButton);

    if (currentLocation === "Town Square") {
        const proveButton = document.createElement("button");

        proveButton.textContent = "Prove It";

        proveButton.addEventListener("click", function() {
            openProveIt();
        });

        proveButton.classList.add("prove-it-button");

        characterList.appendChild(proveButton);
    }
}

async function inspectObject(location, object) {
    const response = await fetch("/inspect_object", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            location: location,
            object: object
        })
    });

    const result = await response.json();

    if (!response.ok) {
        alert(result.error);
        return;
    }

    clearInterval(clueTypeTimer);
    const token = ++clueTypingToken;

    inspectionResult.classList.remove("hidden");

    let evidenceMessage;

    if (result.clue_found) {
        if (result.new_clue) {
            evidenceMessage = "New evidence: " + result.clue;
            showNotification("You recorded some evidence in your notebook!");
        } else {
            evidenceMessage = "You already recorded this evidence. Maybe check somewhere else.";
            showNotification("You already had this evidence recorded in your notebook...");
        }
    } else {
        evidenceMessage = "This does not seem to be important to the case. Maybe check somewhere else.";
        showNotification("You don't write anything in your notebook.")
    }

    await typeClueText(inspectedObject, result.object, token);
    await typeClueText(objectDescription, result.description, token);
    await typeClueText(clueText, evidenceMessage, token);

}

closeInspectionButton.addEventListener("click", function() {
    clearInterval(clueTypeTimer);
    clueTypingToken++;

    inspectionResult.classList.add("hidden");

    inspectedObject.textContent = "";
    objectDescription.textContent = "";
    clueText.textContent = "";
})

notebookButton.addEventListener("click", function() {
    openNotebook();
})

locationNotebookButton.addEventListener("click", function() {
    openNotebook();
})

closeNotebookButton.addEventListener("click", function() {
    notebookScreen.classList.add("hidden");
    
    if (previousScreen === "exploration") {
        explorationScreen.classList.remove("hidden");
    } else {
        locationScreen.classList.remove("hidden");
    }
})

async function openNotebook() {
    previousScreen = !explorationScreen.classList.contains("hidden")
        ? "exploration"
        : "location";

    const response = await fetch("/get_clues");
    const result = await response.json();

    if (!response.ok) {
        alert("Could not load evidence.");
        return;
    }

    evidenceList.innerHTML = "";

    if (result.clues.length === 0) {
        evidenceList.textContent = "You have not discovered any clues yet.";
    } else {
        result.clues.forEach(function(clue, index) {
            const evidence = document.createElement("p");

            evidence.textContent = (index + 1) + ". " + clue.location + " - " + clue.source + ": " + clue.clue;

            evidenceList.appendChild(evidence);
        });
    }

    locationScreen.classList.add("hidden");
    explorationScreen.classList.add("hidden");
    notebookScreen.classList.remove("hidden");
}

async function openEvidencePresentation() {
    const response = await fetch("/get_clues");
    const result = await response.json()

    if (!response.ok) {
        alert("Could not load evidence.");
        return;
    }

    presentationEvidenceList.innerHTML = "";

    if (!result.clues || result.clues.length === 0) {
        presentationEvidenceList.textContent = "You have no evidence to present.";
    } else {
        result.clues.forEach(function(clue, index) {
            const button = document.createElement("button");

            button.textContent = (index + 1) + ". " + clue.location + " - " + clue.source + ": " + clue.clue;

            button.addEventListener("click", function () {
                presentEvidence(clue);
            });

            presentationEvidenceList.appendChild(button);
        });
    }

    evidencePresentation.classList.remove("hidden")

    objectList.classList.add("hidden");
    characterList.classList.add("hidden");
    inspectionResult.classList.add("hidden");
}

async function openProveIt() {
    const response = await fetch("/get_clues");
    const result = await response.json();

    if (!response.ok) {
        alert("Could not load evidence");
        return;
    }

    proveItEvidenceList.innerHTML = "";

    if (!result.clues || result.clues.length === 0) {
        proveItEvidenceList.textContent = "You have no evidence."
    } else {
        result.clues.forEach(function(clue, index) {
            const label = document.createElement("label");
            const checkbox = document.createElement("input");

            checkbox.type = "checkbox";

            checkbox.dataset.location = clue.location;
            checkbox.dataset.source = clue.source;

            checkbox.addEventListener("change", function() {
                label.classList.toggle("selected-evidence", checkbox.checked);
            });

            const description = document.createElement("span");

            description.textContent = (index + 1) + ". " + clue.location + " - " + clue.source + ": " + clue.clue;

            label.appendChild(checkbox);
            label.appendChild(description);

            proveItEvidenceList.appendChild(label);
        });
    }

    explorationScreen.classList.add("hidden");
    proveItScreen.classList.remove("hidden");
}

proveItSubmitButton.addEventListener("click", async function() {
    const selectedCheckboxes = proveItEvidenceList.querySelectorAll('input[type="checkbox"]:checked');

    const selectedEvidence = Array.from(selectedCheckboxes).map(function(checkbox) {
        return {
            location: checkbox.dataset.location,
            source: checkbox.dataset.source
        };
    });

    const response = await fetch("/prove_it", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({evidence: selectedEvidence})
    });

    const result = await response.json();

    if (!response.ok) {
        alert(result.error);
        return;
    }

    proveItScreen.classList.add("hidden");
    dialogueScreen.classList.remove("hidden");

    startDialogue(result.responses, function() {
        explorationScreen.classList.remove("hidden");

        if (result.convinced) {
            const proveButton = characterList.querySelector(".prove-it-button");

            if (proveButton) {
                proveButton.textContent = "David Agreed to Help!";
                proveButton.disabled = true;
            }

            showNotification("David has agreed to help you! Go to the abandoned house!")
        }
    })
})

proveItCancelButton.addEventListener("click", function() {
    proveItScreen.classList.add("hidden");
    explorationScreen.classList.remove("hidden");
})

async function presentEvidence(clue) {
    const characterLocations = {
        "Police Station": "Chief Barnes",
        "Library": "Margaret Ellis",
        "Town Square": "David Harris",
        "House Interior": "David Harris"
    };

    const character = characterLocations[currentLocation];

    if (!character) {
        showNotification("There is no one here to show evidence to.");
        return;
    }

    const response = await fetch("/present_evidence", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            location: currentLocation,
            character: character,
            evidence_location: clue.location,
            evidence_source: clue.source 
        })
    });

    const result = await response.json()

    if (!response.ok) {
        alert(result.error);
        return;
    }

    evidencePresentation.classList.add("hidden");

    objectList.classList.remove("hidden");
    characterList.classList.remove("hidden");

    explorationScreen.classList.add("hidden");
    dialogueScreen.classList.remove("hidden");

    const responseLines = Array.isArray(result.response)
        ? result.response
        : [result.response];
    
    startDialogue(responseLines, function() {
        explorationScreen.classList.remove("hidden");

        if (result.unlocked_clue) {
            showNotification("You recorded some evidence in your notebook!");
        }

        if (result.basement_unlocked) {
            const basementButton = document.createElement("button");

            basementButton.textContent = "Enter Basement";

            basementButton.addEventListener("click", async function() {
                    const response = await fetch("/enter_basement", {
                        method: "POST"
                    });

                    const result = await response.json();

                    if (!response.ok) {
                        alert(result.error);
                        return;
                    }

                    explorationScreen.classList.add("hidden");
                    dialogueScreen.classList.remove("hidden");

                    startDialogue(result.dialogue, showEndScreen);
                });

            objectList.appendChild(basementButton);

            showNotification("You discovered the basement entrance!");
        }
    });

}

cancelPresentationButton.addEventListener("click", function() {
    evidencePresentation.classList.add("hidden");
    explorationScreen.classList.remove("hidden");

    objectList.classList.remove("hidden");
    characterList.classList.remove("hidden");
})

backButton.addEventListener("click", function() {
    loadLocations();
})

function showEndScreen() {
    titleScreen.classList.add("hidden");
    characterScreen.classList.add("hidden");
    dialogueScreen.classList.add("hidden");
    locationScreen.classList.add("hidden");
    explorationScreen.classList.add("hidden");
    notebookScreen.classList.add("hidden");
    evidencePresentation.classList.add("hidden");
    proveItScreen.classList.add("hidden");

    endScreen.classList.remove("hidden");
}