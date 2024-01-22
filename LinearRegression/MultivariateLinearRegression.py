import numpy as np

X = np.array([[1, 110, 40],
              [1, 120, 30],
              [1, 100, 20],
              [1, 90, 0],
              [1, 80, 10]])

y = np.array([[100],
              [90],
              [80],
              [70],
              [60]])


print(X)
print(X.T)
b = (np.linalg.inv(X.T@X)@X.T@y)
print("b:", b)
print("y=", b[0], " + ", b[1], "x1 + ", b[2], "x2")
