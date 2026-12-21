
import numpy as np
import pandas as pd

# Read dataset
data = pd.read_csv("study_data.csv")

study_hours = data["Study_Hours"].to_numpy()
quiz_marks = data["Quiz_Marks"].to_numpy()

# 1. Dot Product
vector_a = np.array([2, 3, 4])
vector_b = np.array([5, 6, 7])

dot_product = np.dot(vector_a, vector_b)

# 2. Covariance
covariance = np.cov(study_hours, quiz_marks)

# 3. Correlation
correlation = np.corrcoef(study_hours, quiz_marks)

print("MATHEMATICAL OPERATIONS")
print("----------------------------")

print("Dot Product:", dot_product)

print("\nCovariance Matrix:")
print(covariance)

print("\nCorrelation Matrix:")
print(correlation)

print("\nStudy Hours and Quiz Marks Correlation:")
print(correlation[0, 1])
