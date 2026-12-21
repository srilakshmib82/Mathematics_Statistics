
import numpy as np
import pandas as pd

# Read the dataset
data = pd.read_csv("study_data.csv")

# Get study hours
study_hours = data["Study_Hours"].to_numpy()

# Calculate Mean
mean_value = np.mean(study_hours)

# Calculate Median
median_value = np.median(study_hours)

# Calculate Population Variance
population_variance = np.var(study_hours)

# Calculate Sample Variance
sample_variance = np.var(study_hours, ddof=1)

# Calculate Population Standard Deviation
standard_deviation = np.std(study_hours)

# Display results
print("STATISTICAL ANALYSIS")
print("----------------------------")

print("Study Hours:", study_hours)

print("Mean:", mean_value)
print("Median:", median_value)

print("Population Variance:", population_variance)

print("Sample Variance:", sample_variance)

print("Standard Deviation:", standard_deviation)
