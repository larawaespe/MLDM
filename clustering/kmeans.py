import numpy as np
point1 = np.array([2, 2])
point2 = np.array([4, 4])
point3 = np.array([5, 5])
point4 = np.array([6, 6])
point5 = np.array([9, 9])
point6 = np.array([0, 4])
point7 = np.array([4, 0])

c1 = np.array([0, 4])
c2 = np.array([5, 5])
c3 = np.array([6, 6])

listc1 = []
listc2 = []
listc3 = []

# euclidean distance
def euclideanDistance(x, y):
    return np.sqrt(np.sum((x - y)**2))
# manhattan distance
def manhattanDistance(x, y):
    return np.sum(np.abs(x - y))


#kmeans
def kmeans(point, distance):
    distance1 = distance(point, c1)
    distance2 = distance(point, c2)
    distance3 = distance(point, c3)
    if distance1 < distance2 and distance1 < distance3:
        listc1.append(point)
        return 1
    elif distance2 < distance1 and distance2 < distance3:
        listc2.append(point)
        return 2
    else:
        listc3.append(point)
        return 3
    
print("point1:", kmeans(point1, manhattanDistance))
print("point2:", kmeans(point2, manhattanDistance))
print("point3:", kmeans(point3, manhattanDistance))
print("point4:", kmeans(point4, manhattanDistance))
print("point5:", kmeans(point5, manhattanDistance))
print("point6:", kmeans(point6, manhattanDistance))
print("point7:", kmeans(point7, manhattanDistance))

print("c1: ", np.mean(listc1, axis=0))
print("c2: ", np.mean(listc2, axis=0))
print("c3: ", np.mean(listc3, axis=0))


