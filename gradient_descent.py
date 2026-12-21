
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Read dataset
data = pd.read_csv("study_data.csv")

X = data["Study_Hours"].to_numpy()
y = data["Quiz_Marks"].to_numpy()

# Normalize the input and output
X_mean = np.mean(X)
X_std = np.std(X)

y_mean = np.mean(y)
y_std = np.std(y)

X_scaled = (X - X_mean) / X_std
y_scaled = (y - y_mean) / y_std

# Gradient Descent function
def gradient_descent(X, y, learning_rate, iterations):

    w = 0.0
    b = 0.0

    losses = []

    n = len(y)

    for i in range(iterations):

        # Prediction
        predictions = w * X + b

        # Calculate loss
        error = predictions - y
        loss = np.mean(error ** 2) / 2

        losses.append(loss)

        # Calculate gradients
        dw = np.mean(error * X)
        db = np.mean(error)

        # Update parameters
        w = w - learning_rate * dw
        b = b - learning_rate * db

    return w, b, losses


# Number of iterations
iterations = 1000

# Run with learning rate 0.01
w1, b1, loss1 = gradient_descent(
    X_scaled, y_scaled, 0.01, iterations
)

# Run with learning rate 0.1
w2, b2, loss2 = gradient_descent(
    X_scaled, y_scaled, 0.1, iterations
)

# Display results
print("GRADIENT DESCENT RESULTS")
print("-----------------------------")

print("Learning Rate: 0.01")
print("Final Loss:", loss1[-1])

print("\nLearning Rate: 0.1")
print("Final Loss:", loss2[-1])

# Plot loss against iterations
plt.figure(figsize=(9, 5))

plt.plot(loss1, label="Learning Rate 0.01")
plt.plot(loss2, label="Learning Rate 0.1")

plt.xlabel("Iterations")
plt.ylabel("Loss")
plt.title("Gradient Descent: Loss vs Iterations")

plt.legend()
plt.grid(True)

plt.savefig("loss_vs_iterations.png")
plt.show()

print("\nLoss graph saved successfully!")

