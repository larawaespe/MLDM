import numpy as np
from sklearn import linear_model
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

x = np.array([0.5, 0.75, 1.00, 1.25, 1.50, 1.75, 1.75, 2.00, 2.25, 2.50,
              2.75, 3.00, 3.25, 3.50, 4.00, 4.25, 4.50, 4.75, 5.00, 5.50], dtype=np.float64)
y = np.array([0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1], dtype=np.float64)
X = x.reshape((x.size, 1))
y = y.reshape((y.size, 1))

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=0)
clf = LogisticRegression(random_state=0)


clf.fit(X, y)
print(clf.coef_)

w = np.array([clf.intercept_[0], clf.coef_[0]])
print(w)
print("clf.intercept_", clf.intercept_[0])
input = 2
p = 1 / (1 + np.exp(-(clf.coef_[0]*input - clf.intercept_[0])))
p = 1 / (1 + np.exp(-(clf.coef_[0]*input - clf.intercept_[0])))
print("Wahrscheinlichkeit: ", p)

###!!!!! this seems not to work......
