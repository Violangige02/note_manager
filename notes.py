from storage import save_notes, load_notes

# Function to create a new note
def create_note(title, content):
    notes = load_notes()  # Load existing notes
    notes[title] = content  # Add a new note (key = title, value = content)
    save_notes(notes)  # Save back to file
    print(f"Note '{title}' created successfully!")

def list_notes():
    notes = load_notes()
    if not notes:
        print("No notes found.")
        return

    print("\nYour Notes:")
    for title, content in notes.items():
        print(f"📝 {title}: {content}")
