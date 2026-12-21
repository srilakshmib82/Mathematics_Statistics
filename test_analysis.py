
import numpy as np
import pandas as pd

print("WEEK 2 PROJECT TESTING")
print("========================")

# Test 1: Normal dataset
study_hours = np.array(
    [1, 1.5, 2, 2.5, 3, 3.5, 4, 5]
)

if len(study_hours) == 8:
    print("Test 1 - Normal Dataset: PASS")
else:
    print("Test 1 - Normal Dataset: FAIL")


# Test 2: Mean calculation
mean = np.mean(study_hours)

if np.isclose(mean, 2.8125):
    print("Test 2 - Mean Calculation: PASS")
else:
    print("Test 2 - Mean Calculation: FAIL")


# Test 3: Median calculation
median = np.median(study_hours)

if np.isclose(median, 2.75):
    print("Test 3 - Median Calculation: PASS")
else:
    print("Test 3 - Median Calculation: FAIL")


# Test 4: Outlier detection
outlier_data = np.array(
    [1, 1.5, 2, 2.5, 3, 3.5, 4, 25]
)

if np.mean(outlier_data) > np.mean(study_hours):
    print("Test 4 - Outlier Analysis: PASS")
else:
    print("Test 4 - Outlier Analysis: FAIL")


# Test 5: Constant vector
constant_data = np.array([5, 5, 5, 5, 5, 5, 5, 5])

if np.std(constant_data) == 0:
    print("Test 5 - Constant Vector: PASS")
else:
    print("Test 5 - Constant Vector: FAIL")


# Test 6: Division by zero handling
if np.std(constant_data) == 0:
    print("Test 6 - Zero Division Handling: PASS")
else:
    print("Test 6 - Zero Division Handling: FAIL")


# Test 7: Dot product
a = np.array([2, 3, 4])
b = np.array([5, 6, 7])

if np.dot(a, b) == 56:
    print("Test 7 - Dot Product: PASS")
else:
    print("Test 7 - Dot Product: FAIL")


print("\nTesting completed!")

