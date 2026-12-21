
import numpy as np

# 2.1 Weighted score
x = np.array([2, 5, 1])
w = np.array([3, 0.5, -2])
b = 4
print("2.1 Weighted Score:", np.dot(x, w) + b)

# 2.2 Matrix multiplication
A = np.array([[1, 2], [0, 3]])
B = np.array([[4, 1], [2, 5]])
print("\n2.2 Matrix Product:\n", A @ B)
print("Reverse Product:\n", B @ A)

# 2.3 Conditional probability
print("\n2.3 Joint Probability:", 8 / 80)
print("Conditional Probability:", 8 / 20)
print("After 12 more mobile successes:", 8 / 32)

# 2.4 Sampling and inference
response_times = np.array([100, 110, 120, 130, 140])
print("\n2.4 Mean Response Time:", response_times.mean())
print("After adding peak-hour value:", np.append(response_times, 300).mean())

# 2.5 Measure spread
values = np.array([3, 3, 9, 9])
print("\n2.5 Mean:", values.mean())
print("Population Variance:", values.var())
print("Sample Variance:", values.var(ddof=1))
print("Population SD:", values.std())
shifted = values + 10
print("After adding 10, mean:", shifted.mean())
print("After adding 10, variance:", shifted.var())

# 2.6 Nonlinear association
x = np.array([-2, -1, 0, 1, 2])
y = np.array([4, 1, 0, 1, 4])
print("\n2.6 Correlation:", np.corrcoef(x, y)[0, 1])
y_linear = 3 * x
print("After replacing y with 3x:", np.corrcoef(x, y_linear)[0, 1])

# 2.7 Approximate a derivative
f = lambda w: w**3
finite_difference = (f(2.01) - f(2)) / 0.01
print("\n2.7 Finite Difference:", finite_difference)
print("Exact Derivative:", 3 * 2**2)
print("Using increment 0.1:", (f(2.1) - f(2)) / 0.1)

# 2.8 Track loss across updates
w = 8.0
rate = 0.25
print("\n2.8 Gradient Descent:")
for step in range(3):
    loss = w**2
    print("Step:", step, "Weight:", w, "Loss:", loss)
    gradient = 2 * w
    w = w - rate * gradient

# Change learning rate to 1.0
w = 8.0
rate = 1.0
print("\nWith learning rate 1.0:")
for step in range(3):
    loss = w**2
    print("Weight:", w, "Loss:", loss)
    w = w - rate * 2 * w
