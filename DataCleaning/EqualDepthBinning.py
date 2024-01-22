import numpy as np
import pandas as pd

values = np.array([24, 28, 29, 35, 41, 41, 44, 45, 46, 48, 49, 54])
N = 3  # Define by user
width = (max(values) - min(values)) / N
print("width", width)
print("max", max(values))
print("min", min(values))

def getBin(min, max, values, iteration):
    newBin = []
    for i in range(len(values)):
        if ((values[i] > min) & (values[i] <= max)) | ((iteration == 0) & (values[i] >= min) & (values[i] <= max)):
            newBin.append(values[i])
    return np.array(newBin)


startVal = min(values)
bins = []
for i in range(N):
    print("Start Value", startVal, " EndVal:", startVal + width)
    bins.append(getBin(startVal, startVal + width, values, i))
    print("Bin: ", i+1, ": ", bins[i], " average=", sum(bins[i])/len(bins[i]))
    startVal += width
