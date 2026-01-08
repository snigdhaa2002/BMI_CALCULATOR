import tkinter as tk
from tkinter import messagebox

def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            raise ValueError

        bmi = round(weight / (height ** 2), 2)

        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

        result_label.config(text=f"BMI: {bmi}\nCategory: {category}")

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid positive numbers"
        )

# ---------- GUI ----------
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("300x250")   # ✅ NO SPACES

tk.Label(root, text="Weight (kg)").pack(pady=5)
weight_entry = tk.Entry(root)
weight_entry.pack()

tk.Label(root, text="Height (meters)").pack(pady=5)
height_entry = tk.Entry(root)
height_entry.pack()

tk.Button(
    root,
    text="Calculate BMI",
    command=calculate_bmi
).pack(pady=15)

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()
