tp = 13
fp = 7
fn = 2
tn = 78

# precision
p = tp / (tp + fp)
print("precision:", p)

# recall
r = tp / (tp + fn)
print("recall:", r)

# f1
f1 = 2 * (p * r) / (p + r)
print("f1:", f1)

#accuracy
a = (tp + tn) / (tp + tn + fp + fn)
print("accuracy:", a)