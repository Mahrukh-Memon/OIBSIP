import tkinter as tk
from tkinter import messagebox
import random, string, math

def estimate_entropy(pool_size, length):
    if pool_size <= 0 or length <= 0:
        return 0.0
    return round(math.log2(pool_size) * length, 2)

def password_strength(entropy):
    if entropy < 40:
        return "Weak"
    elif entropy < 60:
        return "Moderate"
    elif entropy < 80:
        return "Strong"
    else:
        return "Very Strong"

def generate_password():
    length = int(length_var.get())
    pool = ""
    if lowercase_var.get(): pool += string.ascii_lowercase
    if uppercase_var.get(): pool += string.ascii_uppercase
    if digits_var.get(): pool += string.digits
    if symbols_var.get(): pool += "!@#$%^&*()-_=+[]{};:,.<>?"
    if ambiguous_var.get():
        for ch in "O0Il1": pool = pool.replace(ch, "")
    if not pool:
        messagebox.showerror("Error", "Select at least one character set.")
        return
    password = "".join(random.choice(pool) for _ in range(length))
    if norepeat_var.get():
        while any(password[i] == password[i+1] for i in range(len(password)-1)):
            password = "".join(random.choice(pool) for _ in range(length))
    entry_password.delete(0, tk.END)
    entry_password.insert(0, password)
    entropy = estimate_entropy(len(pool), length)
    strength = password_strength(entropy)
    label_strength_value.config(text=strength, fg=strength_colors[strength])

def copy_to_clipboard():
    root.clipboard_clear()
    root.clipboard_append(entry_password.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")

root = tk.Tk()
root.title("Advanced Password Generator")
root.geometry("550x650")
root.config(bg="#FAEBD7")

strength_colors = {"Weak": "red", "Moderate": "orange", "Strong": "green", "Very Strong": "blue"}

tk.Label(root, text="Password Generator", font=("Arial", 20, "bold"), bg="#FAEBD7", fg="#3A1F5D").pack(pady=15)

frame = tk.Frame(root, bg="#FAEBD7")
frame.pack(pady=10)

length_var = tk.StringVar(value="12")
tk.Label(frame, text="Password Length:", bg="#FAEBD7").grid(row=0, column=0, sticky="w")
tk.Spinbox(frame, from_=4, to=64, textvariable=length_var, width=5).grid(row=0, column=1)

lowercase_var = tk.BooleanVar(value=True)
uppercase_var = tk.BooleanVar(value=True)
digits_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)
ambiguous_var = tk.BooleanVar(value=True)
norepeat_var = tk.BooleanVar(value=False)

options = [
    (lowercase_var, "Include Lowercase (a-z)"),
    (uppercase_var, "Include Uppercase (A-Z)"),
    (digits_var, "Include Digits (0-9)"),
    (symbols_var, "Include Symbols (!@#$...)"),
    (ambiguous_var, "Avoid Ambiguous (O,0,I,l,1)"),
    (norepeat_var, "No Repeated Neighbors")
]

for i, (var, text) in enumerate(options, 1):
    tk.Checkbutton(frame, text=text, variable=var, bg="#FAEBD7").grid(row=i, column=0, columnspan=2, sticky="w")

btn_style = {"font": ("Arial", 12, "bold"), "fg": "white", "bg": "#6B4FA0", "activebackground": "#543C88", "activeforeground": "white", "relief": "raised", "bd": 3}

btn_generate = tk.Button(root, text="Generate Password", command=generate_password, **btn_style)
btn_generate.pack(pady=15)

tk.Label(root, text="Generated Password:", font=("Arial", 12, "bold"), bg="#FAEBD7").pack()
entry_password = tk.Entry(root, width=45, font=("Arial", 12), relief="sunken", bd=2)
entry_password.pack(pady=5)

btn_copy = tk.Button(root, text="Copy to Clipboard", command=copy_to_clipboard, **btn_style)
btn_copy.pack(pady=10)

tk.Label(root, text="Password Strength:", font=("Arial", 12, "bold"), bg="#FAEBD7").pack()
label_strength_value = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#FAEBD7")
label_strength_value.pack()
root.lift()
root.attributes('-topmost', True)
root.after_idle(root.attributes, '-topmost', False)
root.mainloop()
