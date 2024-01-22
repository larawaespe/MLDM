import numpy as np
import scipy.stats
import matplotlib.pyplot as plt

x = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
y = np.array([2, 3, 4, 5, 6, 7, 8, 9, 10])


print("median:", np.mean(x))
print("Standard Abweichung", np.std(x))
print("Varianz", np.var(x))
print("Quantile-0.25:", np.quantile(x, 0.25, axis=0))
print("Quantile-0.5:", np.quantile(x, 0.5, axis=0))
print("Quantile-0.75:", np.quantile(x, 0.75, axis=0))
print("IQR:", np.percentile(x, 75) - np.percentile(x, 25))
print("Pearson: ", scipy.stats.pearsonr(x, y))
print("Spearmanr: ", scipy.stats.spearmanr(x, y))

plt.boxplot(x) 
plt.show()
