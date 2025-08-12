from sympy import *
from math import inf
x= Symbol("x")
l=Limit((1+1/x)**x,x,inf).doit()

print(l)

