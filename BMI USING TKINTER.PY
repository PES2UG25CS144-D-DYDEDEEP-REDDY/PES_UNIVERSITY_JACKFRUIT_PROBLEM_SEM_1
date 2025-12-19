import tkinter as tk
from tkinter import messagebox
import csv
import os

DATA_FILE = "bmi_data.csv"

#  BMI data from CSV
user_bmi_history = {}

if os.path.exists(DATA_FILE):
    with open(DATA_FILE, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader, None)  # skip header
        for name, bmi in reader:
            user_bmi_history.setdefault(name, []).append(float(bmi))


def save_to_csv(name, bmi):
    file_exists = os.path.exists(DATA_FILE)
    with open(DATA_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["name", "bmi"])  # header
        writer.writerow([name, bmi])


def calculate_bmi():
    try:
        name = name_entry.get().strip()
        weight = float(weight_entry.get())
        height_cm = float(height_entry.get())

        if name == "":
            messagebox.showerror("Error", "Please enter your name")
            return

        if weight <= 0 or height_cm <= 0:
            messagebox.showerror("Error", "Height and weight must be positive")
            return

        height = height_cm / 100
        bmi = round(weight / (height ** 2), 2)

        #  Category 
        if bmi < 18.5:
            category = "Underweight"
            advice = "You should take fruits, nuts, milk and balanced meals."
        elif bmi < 24.9:
            category = "Normal Weight"
            advice = "Good job! Maintain a healthy lifestyle."
        elif bmi < 29.9:
            category = "Overweight"
            advice = "Reduce junk food and exercise regularly."
        else:
            category = "Obesity"
            advice = "Consult a doctor and follow a strict plan."

        #  Previous BMI comparison 
        if name in user_bmi_history:
            previous_bmi = user_bmi_history[name][-1]
            if bmi > previous_bmi:
                trend = "Your BMI has increased compared to last time."
            elif bmi < previous_bmi:
                trend = "Your BMI has decreased compared to last time."
            else:
                trend = "Your BMI is the same as last time."
        else:
            trend = "This is your first BMI record."

        # Save data
        user_bmi_history.setdefault(name, []).append(bmi)
        save_to_csv(name, bmi)

        # Display
        bmi_label.config(text=str(bmi))
        category_label.config(text=category)
        remarks_label.config(text=f"{name}, {advice}\n{trend}")

        # Clear inputs
        name_entry.delete(0, tk.END)
        weight_entry.delete(0, tk.END)
        height_entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Enter valid numeric values")


# GUI 
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("520x380")
root.resizable(False, False)

tk.Label(root, text="BMI Calculator", font=("Arial", 16, "bold")).pack(pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="Name:").grid(row=0, column=0, sticky="w")
name_entry = tk.Entry(frame, width=25)
name_entry.grid(row=0, column=1)

tk.Label(frame, text="Weight (kg):").grid(row=1, column=0, sticky="w")
weight_entry = tk.Entry(frame, width=25)
weight_entry.grid(row=1, column=1)

tk.Label(frame, text="Height (cm):").grid(row=2, column=0, sticky="w")
height_entry = tk.Entry(frame, width=25)
height_entry.grid(row=2, column=1)

tk.Button(root, text="Calculate BMI", command=calculate_bmi).pack(pady=10)

result_frame = tk.Frame(root)
result_frame.pack()

tk.Label(result_frame, text="BMI:").grid(row=0, column=0, sticky="w")
bmi_label = tk.Label(result_frame, text="0.00")
bmi_label.grid(row=0, column=1, sticky="w")

tk.Label(result_frame, text="Category:").grid(row=1, column=0, sticky="w")
category_label = tk.Label(result_frame, text="")
category_label.grid(row=1, column=1, sticky="w")

tk.Label(result_frame, text="Remarks:").grid(row=2, column=0, sticky="nw")
remarks_label = tk.Label(result_frame, text="", wraplength=350, justify="left")
remarks_label.grid(row=2, column=1, sticky="w")

root.mainloop()
