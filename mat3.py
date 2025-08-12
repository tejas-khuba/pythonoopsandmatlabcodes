from numpy import*
from matplotlib.pyplot import *

theta = linspace (0 , 2*np .pi , 1000 )
r1=5+5*cos ( theta )
print(type(theta))
print(type(r1))
polar ( theta , r1 ,'r')
show ()