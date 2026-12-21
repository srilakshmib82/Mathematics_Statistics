
import numpy as np

# Constant vector
values = np.array([5, 5, 5, 5, 5, 5, 5, 5])

mean = np.mean(values)
std = np.std(values)

print("Constant Vector:", values)
print("Mean:", mean)
print("Standard Deviation:", std)

# Handle division by zero
if std == 0:
    print("Standardization is not possible.")
    print("Reason: Standard deviation is zero.")
else:
    standardized = (values - mean) / std
    print("Standardized Values:", standardized)

# Correlation with another vector
other = np.array([1, 2, 3, 4, 5, 6, 7, 8])

if np.std(values) == 0 or np.std(other) == 0:
    print("Correlation cannot be calculated.")
else:
    print("Correlation:", np.corrcoef(values, other)[0, 1])
