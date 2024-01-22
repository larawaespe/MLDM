#Import libraries
#matplotlib inline
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns; sns.set()
#Generate 200 random points
rng = np.random.RandomState(1)
X = np.dot(rng.rand(2, 2), rng.randn(2, 200)).T
plt.scatter(X[:, 0], X[:, 1])
plt.axis('equal')
plt.show()
#Apply PCA
from sklearn.decomposition import PCA
pca = PCA(n_components=2)
pca.fit(X)
