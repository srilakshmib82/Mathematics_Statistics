
import numpy as np

# Original study hours
normal_data = np.array([
    1, 1.5, 2, 2.5, 3, 3.5, 4, 5
])

# Modified data with an outlier
outlier_data = np.array([
    1, 1.5, 2, 2.5, 3, 3.5, 4, 25
])

print("ORIGINAL DATA")
print("--------------------")
print("Mean:", np.mean(normal_data))
print("Median:", np.median(normal_data))
print("Variance:", np.var(normal_data))

print("\nDATA WITH OUTLIER")
print("--------------------")
print("Mean:", np.mean(outlier_data))
print("Median:", np.median(outlier_data))
print("Variance:", np.var(outlier_data))

print("\nOBSERVATION:")
print("The outlier increases the mean and variance significantly.")
print("The median changes much less.")
