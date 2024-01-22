from random import randrange

import numpy as np

x = np.array([19.5, 20.8, 22.4, 24.9, 27.4, 31.5, 33.6])
y = np.array([48, 72, 91, 104, 111, 173, 233])


class LinearRegressionGD:
    def __init__(self, a0=0, b0=1):
        self.a = a0
        self.b = b0

    def predict(self, x):
        # return a + b * x
        return self.a + self.b*x

    def fit(self, x, y, epochs=10000, learning_rate=0.0001):
        for _ in range(epochs):
            index = randrange(0, len(x))
            # a = a + (learning_rate * (y - y_pred))
            # b = b + (learning_rate * x * (y - y_pred))
            y_predict = self.predict(x[index])
            self.a += learning_rate * (y[index] - y_predict)
            self.b += learning_rate * x[index] * (y[index] - y_predict)
        print("f =", self.a, " + ", self.b, "*x")


reg = LinearRegressionGD(a0=0, b0=0)
reg.fit(x, y)
predict = reg.predict(29)
print("Predict: ", predict)
