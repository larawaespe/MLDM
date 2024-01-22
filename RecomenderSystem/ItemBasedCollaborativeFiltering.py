import numpy as np

# This is a comparision of the users --> calulating the similarity
item1Rating = np.array([4, 5, 4, 0, 0, 0], dtype=np.float64)
item2Rating = np.array([3, 0, 0, 3, 4, 0], dtype=np.float64)

similarity1 = (item1Rating @ item2Rating) / \
    (np.linalg.norm(item1Rating) * np.linalg.norm(item2Rating))

print("similarity 1:", similarity1)
#print("similarity 2:", similarity2)
print("new Ratings --> items die grösste ähnlichkeiten haben verechnen")
