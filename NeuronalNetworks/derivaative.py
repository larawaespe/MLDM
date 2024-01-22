import sympy as sp

x, t, c = sp.symbols('x,t,c', real=True)
#sigmoid
f = 1 / (1 + sp.exp(-c*(x)))

# partielles ableiten
print(sp.diff(f, x))
# zwei faches partielles ableiten
print(sp.diff(f, x, 2))