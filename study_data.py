
import numpy as np
import pandas as pd

# Daily study hours
study_hours = [1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0]

# Corresponding quiz marks
quiz_marks = [42, 48, 55, 62, 68, 74, 81, 88]

# Create a DataFrame
data = pd.DataFrame({
    "Study_Hours": study_hours,
    "Quiz_Marks": quiz_marks
})

print("Student Study Data:")
print(data)

# Save dataset
data.to_csv("study_data.csv", index=False)

print("\nDataset saved successfully!")
