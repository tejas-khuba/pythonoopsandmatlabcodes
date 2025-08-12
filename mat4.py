import numpy as np
import matplotlib . pyplot as plt
import math
plt.axes ( projection = 'polar')
a=3
rad = np.arange(0 , ( 2 * np .pi) , 0.01 )
# for i in rad:
#     r=a+a*(math.cos(i))
#     plt.polar(i,r,"r.")
#     r1=a-a*(math.cos(i))
#     plt.polar(i,r1,"g.")
# plt.show()
r1=a+a*np.cos(rad)
r2=a-a*np.cos(rad)
plt.polar(rad,r1,"r",label="R1")
plt.polar(rad,r2,"g",label="R2")
plt.legend()
plt.show()
