import numpy as np

leftYes = 24
leftNo = 25

rightYes = 13
rightNo = 102

total = rightYes + rightNo + leftYes + leftNo

left = 1 - (leftYes / (leftNo + leftYes))**2 - (leftNo / (leftNo + leftYes))**2
right = 1 - (rightYes / (rightNo + rightYes))**2 - (rightNo / (rightNo + rightYes))**2

impurity = (leftYes + leftNo) / total * left + (rightYes + rightNo) / total * right
print("impurity:", impurity)
