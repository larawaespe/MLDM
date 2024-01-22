from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import numpy as np
from matplotlib import pyplot as plt

N = 80
D = 3

N_class = int(N/2)

rng = np.random.default_rng(0)

mu_vec1 = np.array([0, 0, 0])
cov_mat1 = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 0.1]])
class1_samples = rng.multivariate_normal(mu_vec1, cov_mat1, N_class)

mu_vec2 = np.array([1, 1, 1])
cov_mat2 = np.array([[1, 0, 0],[0, 1, 0], [0, 0, 0.1]])
class2_samples = rng.multivariate_normal(mu_vec2, cov_mat2, N_class)

np.concatenate((class1_samples, class2_samples), axis=0).shape
X = np.concatenate((class1_samples, class2_samples), axis=0)

X_scaled = StandardScaler().fit_transform(X)
X_scaled.shape
X_scaled.mean(axis=0)
X_scaled.std(axis=0)
sklearn_pca = PCA(n_components=2, svd_solver='full')
sklearn_transf = sklearn_pca.fit_transform(X_scaled)

fig, ax = plt.subplots(figsize=(6, 4))

ax.plot(sklearn_transf[0:N_class, 0],sklearn_transf[0:N_class, 1], 
         'o', markersize=7, color='blue', alpha=0.5, label='class1')
ax.plot(sklearn_transf[N_class:N, 0], sklearn_transf[N_class:N, 1], 
         '^', markersize=7, color='red', alpha=0.5, label='class2')

ax.set_xlabel('$e_0$')
ax.set_ylabel('$e_1$')

plt.legend()
plt.title('Transformed samples using sklearn PCA()')

plt.show()