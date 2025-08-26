import tkinter as tk
from tkinter import messagebox

# --- BMI calculation logic ---
def calculate_bmi():
    try:
        weight = float(entry_weight.get())
        height = float(entry_height.get())

        if weight <= 0 or height <= 0:
            messagebox.showerror("Error", "please enter the grater than zero values")
            return

        bmi = weight / (height ** 2)
        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi < 24.9:
            category = "Normal weight"
        elif 25 <= bmi < 29.9:
            category = "Overweight"
        else:
            category = "Obese"

        # Show result in label
        label_result.config(text=f"bmi: {bmi:.2f}\nyou are in this category: {category}")

    except ValueError:
        messagebox.showerror("Error", "please enter valid numbers")

root = tk.Tk()
root.title("BMI Calculator")
root.geometry("400x250")
root.resizable(False, False)

# Weight
tk.Label(root, text="wight(kg):").pack(pady=5)
entry_weight = tk.Entry(root)
entry_weight.pack(pady=5)

# Height
tk.Label(root, text="height:").pack(pady=5)
entry_height = tk.Entry(root)
entry_height.pack(pady=5)

# calculate bmi
btn_calc = tk.Button(root, text="calculate bmi", command=calculate_bmi)
btn_calc.pack(pady=10)

label_result = tk.Label(root, text="", font=("Arial", 12), fg="blue")
label_result.pack(pady=10)

# Run GUI
root.mainloop()
