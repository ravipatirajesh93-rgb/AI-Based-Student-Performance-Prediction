
import pandas as pd
import numpy as np

np.random.seed(42)

n = 500

data = {
    "Study_Hours": np.random.randint(1, 10, n),
    "Attendance": np.random.randint(40, 101, n),
    "Previous_Marks": np.random.randint(25, 101, n),
    "Assignments_Completed": np.random.randint(0, 11, n),
    "Sleep_Hours": np.random.randint(4, 10, n)
}

df = pd.DataFrame(data)

# Calculate performance score
score = (
    df["Study_Hours"] * 3 +
    df["Attendance"] * 0.25 +
    df["Previous_Marks"] * 0.35 +
    df["Assignments_Completed"] * 1.5 +
    df["Sleep_Hours"] * 1.0
)

df["Final_Marks"] = np.clip(
    score + np.random.normal(0, 5, n), 0, 100
).round(2)

df["Result"] = np.where(
    df["Final_Marks"] >= 40, "Pass", "Fail"
)

df.to_csv("students.csv", index=False)

print("Dataset generated successfully!")
print(df.head())
