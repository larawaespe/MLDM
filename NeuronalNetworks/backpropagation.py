import numpy as np

#preactivation
def z(L): return W(L) * a(L-1) + b(L)
def a