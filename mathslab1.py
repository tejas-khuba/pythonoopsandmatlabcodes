from matplotlib import pyplot as plt
import numpy as np
rads=np.arange(0,2*np.pi,0.01)
r=2*(np.abs(np.cos(2*rads)))
plt.axes(projection="polar")
plt.polar(rads,r,"g")
plt.show()


