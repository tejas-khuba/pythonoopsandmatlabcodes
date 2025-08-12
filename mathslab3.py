import numpy as np
def normalize(x):
    lam=abs(x).max()
    X_n=x/lam
    return lam,X_n

x=np.array([1,1,1])
a=np.array([[1,1,3],[1,5,1],[3,1,1]])

for i in range(500):
    x=np.dot(a,x)
    lambda_n,x=normalize(x)

print("Eigen value: ",lambda_n)
print("Corresponding Eigen vector: ",x)
