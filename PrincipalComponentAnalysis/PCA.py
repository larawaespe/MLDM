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

X = np.concatenate((class1_samples, class2_samples), axis=0)

#Step 1
X_std = (X - np.mean(X, axis=0)) / np.std(X, axis=0)

#Step 2
mean_vec = np.mean(X_std, axis=0)
ones_vec = np.ones(shape=(X_std.shape[0]))
mean_mat = np.outer(ones_vec, mean_vec)
cov_mat = (X_std - mean_mat).T.dot(X_std - mean_mat) / (X_std.shape[0]-1)
np.cov(X_std.T)

#Step 3
eig_vals, eig_vecs = np.linalg.eig(cov_mat)
cov_mat.dot(eig_vecs[:,0])
eig_vecs[:,0] * eig_vals[0]
for i in range(len(eig_vals)):
    np.testing.assert_array_almost_equal(cov_mat.dot(eig_vecs[:,i]), eig_vecs[:,i] * eig_vals[i],
                                         decimal=6, err_msg='', verbose=True)

for ev in eig_vecs:
    print(np.linalg.norm(ev))                    

# Make a list of (eigenvalue, eigenvector) tuples
eig_pairs = [(np.abs(eig_vals[i]), eig_vecs[:, i]) for i in range(len(eig_vals))]

# Sort the (eigenvalue, eigenvector) tuples from high to low
eig_pairs.sort(key=lambda x: x[0], reverse=True)

# Visually confirm that the list is correctly sorted by decreasing eigenvalues
for pair in eig_pairs:
    print(pair[0])

tot = sum(eig_vals)
var_exp = [(pair[0]/ tot)*100 for pair in eig_pairs]
cum_var_exp = np.cumsum(var_exp) 

fig, ax = plt.subplots(figsize=(6, 4))

#Step 4
K = 2


W = np.zeros(shape=(D,K))

for k in range(K):
    W[:,k] = eig_pairs[k][1]

#Step 5
Y = X.dot(W)
print(Y.shape)
Y[0, :]