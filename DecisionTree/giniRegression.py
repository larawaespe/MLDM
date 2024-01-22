# Target values in the leaf node
target_values = [25, 32, 25, 42, 27]

# The prediction of a regression tree leaf node is typically the mean of the target values
prediction = sum(target_values) / len(target_values)
prediction_rounded = round(prediction, 2)
print(prediction_rounded)
