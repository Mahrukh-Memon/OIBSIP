import pandas as pd
import matplotlib.pyplot as plt
import csv
import tkinter as tk
from datetime import datetime
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("BMI CALCULATOR")
root.geometry("650x650")
root.config(bg="#E3F2FD")

main_frame = tk.Frame(root, bg="white", padx=20, pady=20, highlightbackground="#90CAF9", highlightthickness=2)
main_frame.pack(expand=True, fill="both", padx=30, pady=30)

tk.Label(main_frame, text="BMI CALCULATOR", font=("Helvetica", 20, "bold"), bg="white", fg="#1565C0").pack(pady=10)

font_style = ("Arial", 12, "bold")
btn_style = {"bg": "#64B5F6", "fg": "black", "font": ("Arial", 11, "bold"), "width": 15, "relief": "raised", "bd": 3}

input_frame = tk.Frame(main_frame, bg="white")
input_frame.pack(pady=15)

tk.Label(input_frame, text="Name:", bg="white", fg="#0D47A1", font=font_style).grid(row=0, column=0, sticky="w", pady=5)
name_entry = tk.Entry(input_frame, width=25, bd=2, relief="groove")
name_entry.grid(row=0, column=1, pady=5)

tk.Label(input_frame, text="Weight (kg):", bg="white", fg="#0D47A1", font=font_style).grid(row=1, column=0, sticky="w", pady=5)
weight_entry = tk.Entry(input_frame, width=25, bd=2, relief="groove")
weight_entry.grid(row=1, column=1, pady=5)

tk.Label(input_frame, text="Height (m):", bg="white", fg="#0D47A1", font=font_style).grid(row=2, column=0, sticky="w", pady=5)
height_entry = tk.Entry(input_frame, width=25, bd=2, relief="groove")
height_entry.grid(row=2, column=1, pady=5)

def BMI_calc():
    name = name_entry.get()
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())
        bmi = round(weight / (height ** 2), 2)
        if bmi < 18.5:
            category = "Underweight"
            color = "#FFA726"
        elif bmi < 25:
            category = "Normal"
            color = "#43A047"
        elif bmi < 30:
            category = "Overweight"
            color = "#FB8C00"
        else:
            category = "Obese"
            color = "#E53935"
        result_Label.config(text=f"BMI: {bmi} ({category})", fg=color)
        with open("bmi_data.csv", mode="a", newline="") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow([name, datetime.now().strftime("%d/%m/%Y %H:%M:%S"), weight, height, bmi, category])
    except ValueError:
        messagebox.showerror("Invalid Entry", "Please enter numeric values for weight and height.")

button_frame = tk.Frame(main_frame, bg="white")
button_frame.pack(pady=20)

tk.Button(button_frame, text="Calculate", command=BMI_calc, **btn_style).grid(row=0, column=0, padx=6)
tk.Button(button_frame, text="View History", **btn_style).grid(row=0, column=1, padx=6)
tk.Button(button_frame, text="View Trend", **btn_style).grid(row=0, column=2, padx=6)

result_frame = tk.Frame(main_frame, bg="white")
result_frame.pack(pady=10)

result_Label = tk.Label(result_frame, text="", bg="white", fg="#2E7D32", font=("Arial", 14, "bold"))
result_Label.pack()

def view_history():
    try:
        df = pd.read_csv("bmi_data.csv", header=None, names=["Name", "Date", "Weight", "Height", "BMI", "Category"])
    except FileNotFoundError:
        messagebox.showerror("Error", "No data found yet!")
        return
    history_win = tk.Toplevel(root)
    history_win.title("BMI History")
    history_win.geometry("600x300")
    tree = ttk.Treeview(history_win, columns=list(df.columns), show="headings")
    for column in df.columns:
        tree.heading(column, text=column)
        tree.column(column, width=100)
    for row in df.itertuples(index=False):
        tree.insert("", tk.END, values=list(row))
    tree.pack(fill="both", expand=True)

def plot_trend():
    try:
        df = pd.read_csv("bmi_data.csv", header=None, names=["Name", "Date", "Weight", "Height", "BMI", "Category"])
    except FileNotFoundError:
        messagebox.showerror("Error", "No data found yet!")
        return
    name = name_entry.get()
    user_data = df[df["Name"] == name]
    if user_data.empty:
        messagebox.showinfo("Error", "No data found for this name!")
        return
    plt.figure(figsize=(8, 4))
    plt.plot(user_data["Date"], user_data["BMI"], marker="o", color="#1565C0", linewidth=2)
    plt.title(f"BMI Trend for {name}", fontsize=14, color="#0D47A1")
    plt.xlabel("Date")
    plt.ylabel("BMI")
    plt.xticks(rotation=45)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.show()

for child in button_frame.winfo_children():
    if child.cget("text") == "View History":
        child.config(command=view_history)
    elif child.cget("text") == "View Trend":
        child.config(command=plot_trend)

root.mainloop()
