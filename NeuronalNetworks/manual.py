import numpy as np


def act(z):
    if (z >= 0):
        return z
    else:
        return 0


bias = 0.2

inputValues = np.array([3, -2])
weights1 = np.array([1, 0.9, 0.1, 0.3, 1.1, 0.7])
weights2 = np.array([0.4, 0.4, 1.1])
n = 3
z = np.zeros(n)
index =0 

for i in range(n):
    z[i] = act(inputValues[0]*weights1[index] + inputValues[1]*weights1[index+1] + bias)
    index+= 2

#z[0] = act(inputValues[0]*weights1[0] + inputValues[1]*weights1[1] + bias)    
#z[1] = act(inputValues[0]*weights1[2] + inputValues[1]*weights1[3] + bias)
#z[2] = act(inputValues[0]*weights1[4] + inputValues[1]*weights1[5] + bias)

print("Z1:", z[0])
print("Z2:", z[1])
print("Z3:", z[2])
zOut = act(z[0] * weights2[0] + z[1] * weights2[1] + z[2] * weights2[2] + bias)
print("zOut:", round(zOut,2))
