const noteInput = document.getElementById("noteInput");
const notesList = document.getElementById("notesList");

async function loadNotes() {
    try {
        const response = await fetch("/notes");
        const notes = await response.json();

        notesList.innerHTML = "";

        if (notes.length === 0) {
            notesList.innerHTML = "<p>No notes saved yet.</p>";
            return;
        }

        notes.forEach(note => {
            const div = document.createElement("div");
            div.className = "note";
            div.textContent = note.content;
            notesList.appendChild(div);
        });
    } catch (error) {
        alert("Unable to load notes.");
    }
}

async function saveNote() {
    const content = noteInput.value.trim();

    if (!content) {
        alert("Please write a note!");
        return;
    }

    try {
        const response = await fetch("/notes", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ content: content })
        });

        if (!response.ok) {
            throw new Error("Failed to save note");
        }

        noteInput.value = "";
        await loadNotes();

        alert("Note saved successfully!");
    } catch (error) {
        alert("Something went wrong!");
    }
}

loadNotes();