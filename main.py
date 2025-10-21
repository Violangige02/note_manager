from storage import load_notes, save_notes
from notes import create_note, list_notes

notes = load_notes()
print(notes)  # should print {}
notes["1"] = {"title": "Groceries", "body": "Buy milk", "created_at": "2025-10-17"}

while True:
    print("\n1. Create a new note")
    print("2. View all notes")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        title = input("Enter note title: ")
        content = input("Enter note content: ")
        create_note(title, content)

    elif choice == "2":
        list_notes()

    elif choice == "3":
        print("Goodbye 👋")
        break

    else:
        print("Invalid choice. Try again.")


