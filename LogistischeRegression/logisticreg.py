import numpy as np

thetas = np.array([-0.05, 0.15, -0.05, -0.1])
x = np.array([1, 0, 1, 0]) # erster wert muss 1 sein für theta 0

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def logisticRegression(thetas, x):
    return sigmoid(thetas@x)

print("logisticRegression(thetas, x):", logisticRegression(thetas, x))