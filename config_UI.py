import tkinter as tk
import shelve
from tkinter import messagebox

# Path to the shelve database file that stores keyword-path mappings
DB_PATH = 'database'

def refresh():
    """Refresh the listbox display with current keyword-path mappings from database"""
    listbox.delete(0, tk.END)  # Clear current listbox contents
    with shelve.open(DB_PATH) as db:
        # Iterate through keyword-path pairs and display them
        for k, v in db.get('keywords', {}).items():
            listbox.insert(tk.END, f"{k} → {v}")

def add_keyword():
    """Add a new keyword-path mapping to the database"""
    # Get and clean input values
    key = key_entry.get().strip()
    path = path_entry.get().strip()
    
    # Validate inputs
    if not key or not path:
        messagebox.showerror("Error", "Keyword and path required")
        return
        
    # Save to database
    with shelve.open(DB_PATH, writeback=True) as db:
        db.setdefault('keywords', {})[key] = path
    
    # Clear input fields and refresh display
    key_entry.delete(0, tk.END)
    path_entry.delete(0, tk.END)
    refresh()

def delete_keyword():
    """Delete the selected keyword-path mapping from the database"""
    # Get selected item
    selection = listbox.curselection()
    if not selection:
        return
    
    # Extract keyword from selected item
    key = listbox.get(selection[0]).split(" → ")[0]
    
    # Remove from database
    with shelve.open(DB_PATH, writeback=True) as db:
        if 'keywords' in db and key in db['keywords']:
            del db['keywords'][key]
    refresh()

# Create main window
root = tk.Tk()
root.title("Download Watcher Setup")

# Create and pack UI elements
tk.Label(root, text="Keyword:").pack()
key_entry = tk.Entry(root, width=30)
key_entry.pack()

tk.Label(root, text="Destination Path:").pack()
path_entry = tk.Entry(root, width=50)
path_entry.pack()

tk.Button(root, text="Add Keyword", command=add_keyword).pack(pady=5)
tk.Button(root, text="Delete Selected", command=delete_keyword).pack(pady=5)

# Create listbox to display keyword-path mappings
listbox = tk.Listbox(root, width=60)
listbox.pack(pady=5)

# Initial population of the listbox
refresh()
root.mainloop()