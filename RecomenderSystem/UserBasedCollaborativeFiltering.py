import numpy as np

# This is a comparision of the users --> calulating the similarity
user1ItemRatings = np.array([4, 3, 0, 0, 5, 0], dtype=np.float64)
user2ItemRatings = np.array([5, 0, 4, 0, 4, 0], dtype=np.float64)
user3ItemRatings = np.array([4, 0, 5, 3, 4, 0], dtype=np.float64)

similarity1 = (user1ItemRatings @ user2ItemRatings) / \
    (np.linalg.norm(user1ItemRatings) * np.linalg.norm(user2ItemRatings))
similarity2 = (user1ItemRatings @ user3ItemRatings) / \
    (np.linalg.norm(user1ItemRatings) * np.linalg.norm(user3ItemRatings))
print("similarity 1:", similarity1)
print("similarity 2:", similarity2)
print("new Ratings --> nur die für die user 1 keine Bewertung hat")
print("Product 1:", (similarity1 * 4 + similarity2*5)/(similarity1 + similarity2))
print("Product 2:", (similarity2*3)/(similarity2))


""" above = 0
AAmount = 0
BAmount = 0

for i in range(len(user1ItemRatings)):
    if ((user1ItemRatings[i] != 0) & (user2ItemRatings[i] != 0)):
        above += user1ItemRatings[i] * user2ItemRatings[i]


for i in range(len(user1ItemRatings)):
    if (user1ItemRatings[i] != 0):
        AAmount += user1ItemRatings[i]**2
    if (user2ItemRatings[i] != 0):
        BAmount += user2ItemRatings[i]**2

result = (above) / (np.sqrt(AAmount) * np.sqrt(BAmount))
 """
