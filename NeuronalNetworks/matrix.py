import numpy as np


def relu(z):
    return np.maximum(0, z)

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

input = np.array([3, -2]).T
W1 = np.array([[1, 0.9], [0.1, 0.3], [1.1, 0.7]])
bias = np.array([0.2, 0.2, 0.2])

h1 = relu(bias + W1@input)
print("h1:", h1)

W2 = np.array([0.4, 0.4, 1.1])
biasOut = np.array([0.2])
output = sigmoid(biasOut + W2@h1)
print("output:", output)