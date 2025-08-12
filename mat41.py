import numpy as np
from matplotlib import pyplot as plt

rad=np.arange(0,2*np.pi,0.01)
a=3
r1=a+a*np.cos(rad)
r2=a-a*np.cos(rad)
plt.polar(rad,r1,"r")
plt.polar(rad,r2,"g")
plt.show()
