const titleScreen = document.getElementById("title-screen");
const characterScreen = document.getElementById("character-screen");
const dialogueScreen = document.getElementById("dialogue-screen");

const beginButton = document.getElementById("begin-button");
const playerForm = document.getElementById("player-form");
const dialogueText = document.getElementById("dialogue-text");
const continueButton = document.getElementById("continue-button");

let dialogueLines = [];
let currentLine = 0;
let typing = false;
let typeTimer = null;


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

    dialogueLines = result.dialogue;
    currentLine = 0;

    characterScreen.classList.add("hidden");
    dialogueScreen.classList.remove("hidden");

    showDialogue();
})


function showDialogue() {
    const line = dialogueLines[currentLine];

    dialogueText.textContent = "";
    typing = true;

    let character = 0;

    clearInterval(typeTimer);

    typeTimer = setInterval(function () {
        dialogueText.textContent += line[character];
        character++;

        if (character >= line.length) {
            clearInterval(typeTimer);
            typing = false;
        }
    }, 35);
}


continueButton.addEventListener("click", function() {
    if (typing) {
        clearInterval(typeTimer);
        dialogueText.textContent = dialogueLines[currentLine];
        typing = false
        return
    }

    currentLine++;

    if (currentLine < dialogueLines.length) {
        showDialogue();
    } else {
        continueButton.style.display = "none";
        dialogueText.textContent = ">>"
    }

})