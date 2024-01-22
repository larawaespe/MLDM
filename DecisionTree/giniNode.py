import numpy as np
class1 = [2, 2] 
class2 = [3, 1]

leaf1 = 1 - (class1[0] / sum(class1))**2 - (class1[1] / sum(class1))**2
leaf2 = 1 - (class2[0] / sum(class2))**2 - (class2[1] / sum(class2))**2

print("leaf1:", leaf1)
print("leaf2:", leaf2)

impurity = (sum(class1) / sum(class1 + class2)) * leaf1 + (sum(class2) / sum(class1 + class2)) * leaf2
print("impurity:", impurity)


classManyDesicions = [15, 0, 23]
leaf = 1
for i in classManyDesicions:
    leaf -= (i / sum(classManyDesicions))**2
#leaf = 1 - (classManyDesicions[0] / sum(classManyDesicions))**2 - (classManyDesicions[1] / sum(classManyDesicions))**2 - (classManyDesicions[2] / sum(classManyDesicions))**2
print("leaf1:", leaf) 

classProbOfMajority = [42, 5]
probOfMajorityClass = max(classProbOfMajority) / sum(classProbOfMajority)
print("probOfMajorityClass:", probOfMajorityClass)