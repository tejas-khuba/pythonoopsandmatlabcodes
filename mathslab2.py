from sympy import *
x,y=symbols("x y")
u=exp(x)*((x*cos(y))-(y*sin(y)))
print(f"U = {u}")
Uxx=diff(u,x,x)
# print(Uxx)
Uyy=diff(u,y,y)
# print(Uyy)
w=Uxx+Uyy
print(f"Uxx+Uyy = {float(simplify(w))}")