import numpy as np
import pandas as pd

values = np.array([24, 28, 29, 35, 41, 41, 44, 45, 46, 48, 49, 54])
N = 3  # Define by user
sizeOfBin = values.size / N

bins = []
bin = []

for i in range(values.size):
    bin.append(values[i])
    if len(bin) == sizeOfBin:
        bins.append(bin)
        bin = []

print(bins)

