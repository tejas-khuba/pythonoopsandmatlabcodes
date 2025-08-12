from matplotlib import pyplot as plt
import numpy as np
x=np.arange(-10,10,0.0001)
y1=np.sin(x)
y2=np.cos(x)
plt.plot(x,y1,"g",label="sine curve")
plt.plot(x,y2,"r",label="cosine curve")
plt.title("sine and cosine curves")
plt.xlabel("values of x")
plt.ylabel("values of sin(x) and cos(x)")
plt.grid()
plt.legend()
plt.show()