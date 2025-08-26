import secrets 
# better than random library for generating secure random numbers
import string
import pyperclip
# hum easily generated password ko copy kar paye is liye
import tkinter as tk
from tkinter import messagebox
def generate_password():
    try:
        length = int(length_entry.get())
        if length <= 0:
            messagebox.showerror("Error", "Length must be greater than 0")
            return
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for length")
        return

    letters = letters_var.get()
    numbers = numbers_var.get()
    symbols = symbols_var.get()

    charset = ""
    if letters:
        charset += string.ascii_letters
    if numbers:
        charset += string.digits
    if symbols:
        charset += string.punctuation

    if not charset:
        messagebox.showerror("Error", "Select at least one character set")
        return

    password = ''.join(secrets.choice(charset) for _ in range(length))
    result_var.set(password)


def copy_password():
    password = result_var.get()
    if password:
        pyperclip.copy(password)
        messagebox.showinfo("Copied", "Password copied to clipboard!")
    else:
        messagebox.showwarning("Warning", "No password to copy")


# Create main window
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x300")
root.resizable(False, False)

# Password length
tk.Label(root, text="Password Length:").pack(pady=5)
length_entry = tk.Entry(root, justify="center")
length_entry.insert(0, "12")
# default value 12 set kardi
length_entry.pack()

# Options
letters_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

tk.Checkbutton(root, text="Include Letters", variable=letters_var).pack(anchor="w", padx=20)
tk.Checkbutton(root, text="Include Numbers", variable=numbers_var).pack(anchor="w", padx=20)
tk.Checkbutton(root, text="Include Symbols", variable=symbols_var).pack(anchor="w", padx=20)

# Generate Button
tk.Button(root, text="Generate Password", command=generate_password, bg="green", fg="white").pack(pady=10)

# Result
result_var = tk.StringVar()
result_entry = tk.Entry(root, textvariable=result_var, justify="center", font=("Arial", 14), state="readonly")
result_entry.pack(pady=10, fill="x", padx=20)

# Copy Button
tk.Button(root, text="Copy to Clipboard", command=copy_password, bg="blue", fg="white").pack(pady=5)

# Run the GUI loop
root.mainloop()
