import json
import os

def load_notes(filename="notes.json"):
    if not os.path.exists(filename):
        #filename doesn't exit return empty string
        return {}
    try:
        with open(filename, "r") as f:
            data = json.load(f)
            return data
    except json.JSONDecodeError:
        print("Error:JSON file is corrupted.Returning Empty data.")
        return {}
    except Exception as e:
        print("Error reading file:",e)
        return {}
    
def save_notes(data, filename="notes.json"):
    #save notes dict to JSON file
    try:
        with open(filename, "w") as f:
            json.dump(data, f, indent=2)
        print("Note saved succesfully")
    except Exception as e:
        print("Error saving notes:", e)