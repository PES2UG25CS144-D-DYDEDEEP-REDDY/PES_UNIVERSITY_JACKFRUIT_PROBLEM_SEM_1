import pandas as pd
import matplotlib.pyplot as plt

# Load CSV filepar
df = pd.read_csv("bmi_data.csv")

# Ask user to enter name
name = input("Enter name: ").strip()

# Filter BMI values for entered name
user_data = df[df["name"].str.lower() == name.lower()]

# Check if name exists
if user_data.empty:
    print("No BMI data found for this name.")
else:
    # Plot BMI graph
    plt.plot(range(1, len(user_data) + 1),
             user_data["bmi"],
             marker='o')

    plt.xlabel("Entry Number")
    plt.ylabel("BMI")
    plt.title(f"BMI Trend for {name}")
    plt.grid(True)
    plt.show()
