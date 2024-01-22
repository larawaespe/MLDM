import numpy as np

def softmax(z):
    return np.exp(z) / np.sum(np.exp(z))

x = np.array([1.3, -1.0, 3.2, 0.5])
print("softmax(x):", softmax(x))