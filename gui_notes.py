import tkinter as tk
from notes import create_note, list_notes

def save_note():
    title = title_entry.get()
    content = content_entry.get("1.0", tk.END)
    create_note(title, content)
    title_entry.delete(0, tk.END)
    content_entry.delete("1.0", tk.END)

# Window setup
window = tk.Tk()
window.title("My Notes App")

# Title input
tk.Label(window, text="Title:").pack()
title_entry = tk.Entry(window, width=50)
title_entry.pack()

# Content input
tk.Label(window, text="Content:").pack()
content_entry = tk.Text(window, width=50, height=10)
content_entry.pack()

# Buttons
tk.Button(window, text="Save Note", command=save_note).pack(pady=10)

window.mainloop()
