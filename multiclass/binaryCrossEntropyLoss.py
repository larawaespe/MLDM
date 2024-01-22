import numpy as np
labels = np.array([0,0,1,1,0,1,0])
predictions = np.array([0.5,0.7,0.8,0.9,0.1,0.6,0.3])

def binaryCrossEntropyLoss(labels, predictions):
    loss = 0
    for i in range(len(labels)):
        loss += labels[i] * np.log(predictions[i]) + (1 - labels[i]) * np.log(1 - predictions[i])
    return -loss / len(labels)

print("binaryCrossEntropyLoss:", binaryCrossEntropyLoss(labels, predictions))