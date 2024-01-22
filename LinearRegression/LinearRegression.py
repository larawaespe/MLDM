import numpy as np

x = np.array([14, 16, 18, 19, 25, 26, 28, 29])
y = np.array([111, 122, 131, 149, 211, 233, 300, 333])


class LinearRegression:
    def __init__(self):
        self.a = 0
        self.b = 1

    def predict(self, x):
        return self.a + self.b*x

    def fit(self, x, y):
        print("xMean:", x.mean())
        print("yMean:", y.mean())
        xmean = np.mean(x)
        ymean = np.mean(y)
        self.b = np.sum((x-xmean)*(y-ymean)) / np.sum((x-xmean)**2)
        self.a = ymean - self.b * xmean
        print("f =", self.a, " + ", self.b, "*x")


reg = LinearRegression()
reg.fit(x, y)
predict = reg.predict(22)
print("predict: ", predict)


MSE = np.square(np.subtract(y, reg.predict(x))).mean()
RMSE = np.sqrt(MSE)
print("Root Mean Square Error:", RMSE)
print("Mean Suqare Error:", MSE)
print('Coefficient of Determination', 1 - ((sum((y-reg.predict(x))**2)) / sum((y-y.mean())**2)))
