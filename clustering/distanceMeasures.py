import numpy as np

x = np.array([1, 1])
y = np.array([5, 5])

# euclidean distance
def euclideanDistance(x, y):
    return np.sqrt(np.sum((x - y)**2))
# manhattan distance
def manhattanDistance(x, y):
    return np.sum(np.abs(x - y))
# cosine distance
def cosineDistance(x, y):
    return 1 - (x@y) / (np.sqrt(x@x) * np.sqrt(y@y))

print("euclideanDistance:", euclideanDistance(x, y))
print("manhattanDistance:", manhattanDistance(x, y))
print("cosineDistance:", cosineDistance(x, y))