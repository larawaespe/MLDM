inputNodes = 3
hiddenNodes = 25
outputNodes = 12

params = (inputNodes * hiddenNodes) + (hiddenNodes * outputNodes) + hiddenNodes + outputNodes
print("params:", params)

# if we have 3 hidden layers and at each layer 4 neurons inclusive input and output layer
k = 3 # number of hidden layers
p = 4 # neurons at each layer

params = p**2 * (k+1) + p * (k+1)
print("params:", params)